#!/usr/bin/env node
/**
 * Headless Remotion -> vidkit PNG Sequence Bridge (PRO-009, D-171, VK-91, VK-92).
 */
import crypto from "node:crypto";
import fs from "node:fs";
import http from "node:http";
import os from "node:os";
import path from "node:path";
import {fileURLToPath} from "node:url";
import {bundle} from "@remotion/bundler";
import {renderFrames, renderStill, selectComposition} from "@remotion/renderer";
import {computeHistoricalMapLayoutBoxes, validateBridgeInput} from "../src/core/layoutMath.mjs";

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const REMOTION_ROOT = path.resolve(__dirname, "..");

const MIME_BY_EXT = {
  ".ttf": "font/ttf", ".otf": "font/otf", ".woff": "font/woff", ".woff2": "font/woff2",
  ".geojson": "application/geo+json", ".json": "application/json",
  ".png": "image/png", ".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".svg": "image/svg+xml",
};

function parseArgs(argv) {
  const out = {mode: "sequence", request: "", out: "", frame: 0, gl: "null"};
  for (let i = 2; i < argv.length; i++) {
    if (argv[i] === "--mode") out.mode = argv[++i];
    else if (argv[i] === "--request") out.request = argv[++i];
    else if (argv[i] === "--out") out.out = argv[++i];
    else if (argv[i] === "--frame") out.frame = Number(argv[++i] || 0);
    else if (argv[i] === "--gl") out.gl = argv[++i];
  }
  if (!out.request || !out.out) throw new Error("Usage: render_bridge.mjs --mode sequence|still --request <json> --out <path> [--frame n] [--gl backend|null]");
  return out;
}

function hashSourceTree() {
  const h = crypto.createHash("sha256");
  const walk = (dir) => {
    for (const e of fs.readdirSync(dir, {withFileTypes: true}).sort((a, b) => a.name.localeCompare(b.name))) {
      const full = path.join(dir, e.name);
      if (e.isDirectory()) walk(full);
      else if (e.isFile()) {
        h.update(path.relative(REMOTION_ROOT, full));
        h.update(fs.readFileSync(full));
      }
    }
  };
  h.update(fs.readFileSync(path.join(REMOTION_ROOT, "package.json")));
  walk(path.join(REMOTION_ROOT, "src"));
  return h.digest("hex").slice(0, 16);
}

async function getCachedBundle() {
  const cacheDir = path.join(REMOTION_ROOT, ".bundle_cache", `bundle_${hashSourceTree()}`);
  if (fs.existsSync(path.join(cacheDir, "index.html"))) return cacheDir;
  fs.mkdirSync(path.dirname(cacheDir), {recursive: true});
  const tmpDir = `${cacheDir}_tmp_${process.pid}`;
  fs.rmSync(tmpDir, {recursive: true, force: true});
  await bundle({entryPoint: path.join(REMOTION_ROOT, "src", "index.ts"), outDir: tmpDir});
  fs.rmSync(cacheDir, {recursive: true, force: true});
  fs.renameSync(tmpDir, cacheDir);
  return cacheDir;
}

function handleAssetRequest(req, res, resourceDirs) {
  res.setHeader("Access-Control-Allow-Origin", "*");
  const parts = new URL(req.url || "/", "http://127.0.0.1").pathname.split("/").filter(Boolean);
  const baseDir = parts.length >= 2 ? resourceDirs[parts[0]] : null;
  if (!baseDir) {
    res.writeHead(404);
    return res.end("Not found");
  }
  const rel = parts.slice(1).map((p) => decodeURIComponent(p)).join(path.sep);
  const target = path.resolve(baseDir, rel), resolvedBase = path.resolve(baseDir);
  if (!target.startsWith(resolvedBase + path.sep) && target !== resolvedBase) {
    res.writeHead(403);
    return res.end("Forbidden");
  }
  if (!fs.existsSync(target) || !fs.statSync(target).isFile()) {
    res.writeHead(404);
    return res.end("Missing file");
  }
  res.writeHead(200, {"Content-Type": MIME_BY_EXT[path.extname(target).toLowerCase()] || "application/octet-stream"});
  fs.createReadStream(target).pipe(res);
}

function startLocalAssetServer(resourceDirs) {
  return new Promise((resolve, reject) => {
    const server = http.createServer((req, res) => handleAssetRequest(req, res, resourceDirs));
    server.on("error", reject);
    server.listen(0, "127.0.0.1", () => resolve({server, baseUrl: `http://127.0.0.1:${server.address().port}`}));
  });
}

function finalizePngSequence(rawDir, outDir, expectedFrames) {
  const files = fs.readdirSync(rawDir).filter((n) => n.endsWith(".png")).map((n) => ({name: n, idx: Number(n.match(/(\d+)\.png$/)?.[1] || 0)})).sort((a, b) => a.idx - b.idx);
  if (files.length !== expectedFrames) throw new Error(`Expected ${expectedFrames} PNG frames, rendered ${files.length}`);
  let bytes = 0;
  for (let i = 0; i < files.length; i++) {
    const dst = path.join(outDir, `${String(i).padStart(6, "0")}.png`);
    fs.renameSync(path.join(rawDir, files[i].name), dst);
    bytes += fs.statSync(dst).size;
  }
  fs.rmSync(rawDir, {recursive: true, force: true});
  return bytes;
}

function writeBridgeOutputs(outDir, composition, inputProps, rawReq, metrics) {
  const manifest = {
    schema_version: 1, renderer: "remotion", remotion_version: "4.0.547",
    component: rawReq.component, component_version: inputProps.componentVersion,
    fps: composition.fps, width: composition.width, height: composition.height,
    frame_index_base: 0, frames: composition.durationInFrames, duration_seconds: composition.durationInFrames / composition.fps,
    alpha: inputProps.alpha, color_space: "srgb_bt709", assets: rawReq.assets_meta || [],
    layout_boxes: computeHistoricalMapLayoutBoxes(inputProps),
  };
  fs.writeFileSync(path.join(outDir, "bridge-manifest.json"), JSON.stringify(manifest, null, 2), "utf-8");
  fs.writeFileSync(path.join(outDir, "render-metrics.json"), JSON.stringify(metrics, null, 2), "utf-8");
}

function buildInputProps(rawReq, baseUrl, compVersion) {
  return {
    schemaVersion: 1, component: rawReq.component, componentVersion: compVersion,
    width: Number(rawReq.width), height: Number(rawReq.height), fps: Number(rawReq.fps),
    frames: Number(rawReq.frames), alpha: rawReq.alpha || "opaque", lang: rawReq.lang || "en",
    assetBaseUrl: baseUrl, themePack: rawReq.theme_pack, props: rawReq.props,
  };
}

async function main() {
  const tStart = performance.now(), args = parseArgs(process.argv);
  const rawReq = JSON.parse(fs.readFileSync(args.request, "utf-8"));
  const components = JSON.parse(fs.readFileSync(path.join(REMOTION_ROOT, "components.json"), "utf-8")).components;
  const compVersion = rawReq.component_version || components[rawReq.component];
  if (!compVersion) throw new Error(`Unknown component '${rawReq.component}'`);
  validateBridgeInput(buildInputProps(rawReq, "http://127.0.0.1:0", compVersion));

  const resDirs = {fonts: path.resolve(REMOTION_ROOT, "../../..", "Docs/Resources/Fonts"), gis: path.resolve(REMOTION_ROOT, "../cache/natural_earth"), ...(rawReq.resource_dirs || {})};
  const {server, baseUrl} = await startLocalAssetServer(resDirs);
  let peakRss = process.memoryUsage().rss;
  const timer = setInterval(() => { peakRss = Math.max(peakRss, process.memoryUsage().rss); }, 100);
  try {
    const t0 = performance.now(), serveUrl = await getCachedBundle(), bundleMs = performance.now() - t0;
    const inputProps = buildInputProps(rawReq, baseUrl, compVersion);
    const chromiumOptions = {gl: args.gl === "null" ? null : args.gl};
    const composition = await selectComposition({serveUrl, id: rawReq.component, inputProps, chromiumOptions});
    const concurrency = Math.max(1, Math.min(4, Math.floor(os.cpus().length / 2)));
    if (args.mode === "still") {
      const outFile = path.resolve(args.out);
      fs.mkdirSync(path.dirname(outFile), {recursive: true});
      await renderStill({composition, serveUrl, output: outFile, frame: Math.max(0, Math.min(composition.durationInFrames - 1, args.frame)), imageFormat: "png", inputProps, chromiumOptions});
      return;
    }
    const outDir = path.resolve(args.out), rawDir = path.join(outDir, "_raw_frames");
    fs.rmSync(rawDir, {recursive: true, force: true});
    fs.mkdirSync(rawDir, {recursive: true});
    const tr0 = performance.now();
    await renderFrames({composition, serveUrl, outputDir: rawDir, imageFormat: "png", inputProps, chromiumOptions, concurrency, onFrameUpdate: () => { peakRss = Math.max(peakRss, process.memoryUsage().rss); }});
    const renderMs = performance.now() - tr0, bytes = finalizePngSequence(rawDir, outDir, composition.durationInFrames);
    writeBridgeOutputs(outDir, composition, inputProps, rawReq, {total_ms: Math.round(performance.now() - tStart), bundle_ms: Math.round(bundleMs), render_ms: Math.round(renderMs), ms_per_frame: Number((renderMs / composition.durationInFrames).toFixed(2)), node_peak_rss_mb: Number((peakRss / 1048576).toFixed(2)), total_png_bytes: bytes, total_png_mib: Number((bytes / 1048576).toFixed(2)), concurrency, gl: args.gl});
  } finally {
    clearInterval(timer);
    server.close();
  }
}

main().catch((err) => { console.error(err?.stack || String(err)); process.exit(1); });
