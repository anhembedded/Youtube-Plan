#!/usr/bin/env node
/**
 * Headless Remotion -> vidkit PNG Sequence Bridge (PRO-009, D-171, VK-91, VK-92).
 *
 * - Serves local fonts, Natural Earth GIS/DEM, and video assets over an ephemeral
 *   loopback HTTP server (`127.0.0.1:0`) for 100% offline deterministic rendering.
 * - Caches the Webpack bundle under `.bundle_cache/<sha256>` so repeated renders
 *   skip bundling overhead.
 * - Exports 0-based lossless PNG frames (`000000.png`...) + `bridge-manifest.json`
 *   with `layout_boxes` and measured timing/memory telemetry.
 */
import crypto from "node:crypto";
import fs from "node:fs";
import http from "node:http";
import os from "node:os";
import path from "node:path";
import {fileURLToPath} from "node:url";
import {bundle} from "@remotion/bundler";
import {renderFrames, renderStill, selectComposition} from "@remotion/renderer";
import {geoProjection} from "d3-geo";

const __filename = fileURLToPath(import.meta.url);
const __dirname = path.dirname(__filename);
const REMOTION_ROOT = path.resolve(__dirname, "..");

const MIME_BY_EXT = {
  ".ttf": "font/ttf",
  ".otf": "font/otf",
  ".woff": "font/woff",
  ".woff2": "font/woff2",
  ".geojson": "application/geo+json",
  ".json": "application/json",
  ".png": "image/png",
  ".jpg": "image/jpeg",
  ".jpeg": "image/jpeg",
  ".svg": "image/svg+xml",
};

function parseArgs(argv) {
  const out = {mode: "sequence", request: "", out: "", frame: 0};
  for (let i = 2; i < argv.length; i++) {
    const k = argv[i];
    if (k === "--mode") out.mode = argv[++i];
    else if (k === "--request") out.request = argv[++i];
    else if (k === "--out") out.out = argv[++i];
    else if (k === "--frame") out.frame = Number(argv[++i] || 0);
  }
  if (!out.request || !out.out) {
    throw new Error("Usage: node render_bridge.mjs --mode sequence|still --request <req.json> --out <path> [--frame 0]");
  }
  return out;
}

function hashSourceTree() {
  const h = crypto.createHash("sha256");
  const walk = (dir) => {
    for (const entry of fs.readdirSync(dir, {withFileTypes: true}).sort((a, b) => a.name.localeCompare(b.name))) {
      const full = path.join(dir, entry.name);
      if (entry.isDirectory()) walk(full);
      else if (entry.isFile()) {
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
  const srcHash = hashSourceTree();
  const cacheDir = path.join(REMOTION_ROOT, ".bundle_cache", `bundle_${srcHash}`);
  if (fs.existsSync(path.join(cacheDir, "index.html"))) {
    return cacheDir;
  }
  fs.mkdirSync(path.dirname(cacheDir), {recursive: true});
  const tmpDir = `${cacheDir}_tmp_${process.pid}`;
  fs.rmSync(tmpDir, {recursive: true, force: true});
  await bundle({
    entryPoint: path.join(REMOTION_ROOT, "src", "index.ts"),
    outDir: tmpDir,
  });
  fs.rmSync(cacheDir, {recursive: true, force: true});
  fs.renameSync(tmpDir, cacheDir);
  return cacheDir;
}

function startLocalAssetServer(resourceDirs) {
  return new Promise((resolve, reject) => {
    const server = http.createServer((req, res) => {
      res.setHeader("Access-Control-Allow-Origin", "*");
      try {
        const urlObj = new URL(req.url || "/", "http://127.0.0.1");
        const parts = urlObj.pathname.split("/").filter(Boolean);
        if (parts.length < 2) {
          res.writeHead(404);
          res.end("Not found");
          return;
        }
        const mount = parts[0];
        const baseDir = resourceDirs[mount];
        if (!baseDir) {
          res.writeHead(404);
          res.end(`Unknown resource mount '${mount}'`);
          return;
        }
        const rel = parts.slice(1).map((p) => decodeURIComponent(p)).join(path.sep);
        const target = path.resolve(baseDir, rel);
        const resolvedBase = path.resolve(baseDir);
        if (!target.startsWith(resolvedBase + path.sep) && target !== resolvedBase) {
          res.writeHead(403);
          res.end("Forbidden");
          return;
        }
        if (!fs.existsSync(target) || !fs.statSync(target).isFile()) {
          res.writeHead(404);
          res.end("Missing file");
          return;
        }
        const ext = path.extname(target).toLowerCase();
        res.writeHead(200, {"Content-Type": MIME_BY_EXT[ext] || "application/octet-stream"});
        fs.createReadStream(target).pipe(res);
      } catch (err) {
        res.writeHead(500);
        res.end(String(err));
      }
    });
    server.on("error", reject);
    server.listen(0, "127.0.0.1", () => {
      const addr = server.address();
      resolve({server, baseUrl: `http://127.0.0.1:${addr.port}`});
    });
  });
}

function resolveLoc(val, lang) {
  if (!val) return "";
  if (typeof val === "string") return val;
  const short = String(lang || "en").toLowerCase().split("-")[0];
  return val[lang] ?? val[short] ?? val.en ?? Object.values(val)[0] ?? "";
}

function clampBox(x0, y0, x1, y1) {
  const cx0 = Math.max(0.005, Math.min(0.985, x0));
  const cy0 = Math.max(0.005, Math.min(0.985, y0));
  const cx1 = Math.max(cx0 + 0.01, Math.min(0.995, x1));
  const cy1 = Math.max(cy0 + 0.01, Math.min(0.995, y1));
  return [Number(cx0.toFixed(4)), Number(cy0.toFixed(4)), Number(cx1.toFixed(4)), Number(cy1.toFixed(4))];
}

function computeLayoutBoxes(inputProps) {
  if (inputProps.component !== "HistoricalMap") return [];
  const {width, height, props, lang} = inputProps;
  const boxes = [
    {id: "title_cartouche", role: "title", box: clampBox(0.055, 0.048, 0.395, 0.215)},
    {id: "compass_scale", role: "ornament", box: clampBox(0.825, 0.052, 0.968, 0.125)},
  ];
  const lb = props.legendBox || [0.695, 0.685, 0.966, 0.895];
  boxes.push({id: "legend_box", role: "legend", box: clampBox(lb[0], lb[1], lb[2], lb[3])});

  const [lon0, lon1, lat0, lat1] = props.window;
  const scale = width / 1920;
  const margin = Math.round(18 * scale);
  const innerW = width - margin * 2;
  const innerH = height - margin * 2;
  const midLon = (lon0 + lon1) / 2;
  const midLat = (lat0 + lat1) / 2;
  const cosPhi = Math.cos((midLat * Math.PI) / 180);
  const scaleX = innerW / (((lon1 - lon0) * Math.PI) / 180 * cosPhi);
  const scaleY = innerH / (((lat1 - lat0) * Math.PI) / 180);
  const proj = geoProjection((lambda, phi) => [lambda * cosPhi, phi])
    .center([midLon, midLat])
    .scale(Math.max(scaleX, scaleY))
    .translate([width / 2, height / 2]);
  for (const stop of props.stops || []) {
    const pt = proj([stop.lon, stop.lat]);
    if (!pt) continue;
    const [ox, oy] = stop.labelOffset || [0, -34];
    const cx = pt[0] + ox * scale;
    const cy = pt[1] + oy * scale;
    const str = resolveLoc(stop.name, lang);
    const halfW = Math.max(58, str.length * 6.5) * scale;
    const halfH = (stop.note ? 30 : 18) * scale;
    const align = stop.align || "center";
    const px0 = align === "left" ? cx : align === "right" ? cx - halfW * 2 : cx - halfW;
    boxes.push({
      id: `stop_${stop.id}`,
      role: "label",
      box: clampBox(px0 / width, (cy - halfH) / height, (px0 + halfW * 2) / width, (cy + halfH) / height),
    });
  }
  return boxes;
}

async function main() {
  const tStart = performance.now();
  const args = parseArgs(process.argv);
  const rawReq = JSON.parse(fs.readFileSync(args.request, "utf-8"));
  const componentsJson = JSON.parse(fs.readFileSync(path.join(REMOTION_ROOT, "components.json"), "utf-8"));
  const compVersion = rawReq.component_version || componentsJson.components[rawReq.component];
  if (!compVersion) {
    throw new Error(`Unknown component '${rawReq.component}'`);
  }

  const defaultFonts = path.resolve(REMOTION_ROOT, "..", "..", "..", "Docs", "Resources", "Fonts");
  const defaultGis = path.resolve(REMOTION_ROOT, "..", "cache", "natural_earth");
  const resourceDirs = {
    fonts: defaultFonts,
    gis: defaultGis,
    ...(rawReq.resource_dirs || {}),
  };

  const {server, baseUrl} = await startLocalAssetServer(resourceDirs);
  let peakRss = process.memoryUsage().rss;
  const memTimer = setInterval(() => {
    const cur = process.memoryUsage().rss;
    if (cur > peakRss) peakRss = cur;
  }, 100);

  try {
    const tBundle0 = performance.now();
    const serveUrl = await getCachedBundle();
    const bundleMs = performance.now() - tBundle0;

    const inputProps = {
      schemaVersion: 1,
      component: rawReq.component,
      componentVersion: compVersion,
      width: Number(rawReq.width),
      height: Number(rawReq.height),
      fps: Number(rawReq.fps),
      frames: Number(rawReq.frames),
      alpha: rawReq.alpha || "opaque",
      lang: rawReq.lang || "en",
      assetBaseUrl: baseUrl,
      themePack: rawReq.theme_pack,
      props: rawReq.props,
    };

    const composition = await selectComposition({
      serveUrl,
      id: rawReq.component,
      inputProps,
    });

    const concurrency = Math.max(1, Math.min(4, Math.floor(os.cpus().length / 2)));

    if (args.mode === "still") {
      const outFile = path.resolve(args.out);
      fs.mkdirSync(path.dirname(outFile), {recursive: true});
      await renderStill({
        composition,
        serveUrl,
        output: outFile,
        frame: Math.max(0, Math.min(composition.durationInFrames - 1, args.frame)),
        imageFormat: "png",
        inputProps,
      });
      return;
    }

    const outDir = path.resolve(args.out);
    fs.mkdirSync(outDir, {recursive: true});
    const rawFramesDir = path.join(outDir, "_raw_frames");
    fs.rmSync(rawFramesDir, {recursive: true, force: true});
    fs.mkdirSync(rawFramesDir, {recursive: true});

    const tRender0 = performance.now();
    await renderFrames({
      composition,
      serveUrl,
      outputDir: rawFramesDir,
      imageFormat: "png",
      inputProps,
      concurrency,
      onFrameUpdate: () => {
        const cur = process.memoryUsage().rss;
        if (cur > peakRss) peakRss = cur;
      },
    });
    const renderMs = performance.now() - tRender0;

    // Normalize Remotion's `element-0.png` / padded filenames strictly to 0-based `000000.png`..
    const generated = fs
      .readdirSync(rawFramesDir)
      .filter((n) => n.endsWith(".png"))
      .map((n) => {
        const m = n.match(/(\d+)\.png$/);
        return {name: n, idx: m ? Number(m[1]) : 0};
      })
      .sort((a, b) => a.idx - b.idx);

    if (generated.length !== composition.durationInFrames) {
      throw new Error(`Expected ${composition.durationInFrames} PNG frames, rendered ${generated.length}`);
    }

    let totalPngBytes = 0;
    for (let i = 0; i < generated.length; i++) {
      const src = path.join(rawFramesDir, generated[i].name);
      const dst = path.join(outDir, `${String(i).padStart(6, "0")}.png`);
      fs.renameSync(src, dst);
      totalPngBytes += fs.statSync(dst).size;
    }
    fs.rmSync(rawFramesDir, {recursive: true, force: true});

    const layoutBoxes = computeLayoutBoxes(inputProps);
    const manifest = {
      schema_version: 1,
      renderer: "remotion",
      remotion_version: "4.0.547",
      component: rawReq.component,
      component_version: compVersion,
      fps: composition.fps,
      width: composition.width,
      height: composition.height,
      frame_index_base: 0,
      frames: composition.durationInFrames,
      duration_seconds: composition.durationInFrames / composition.fps,
      alpha: inputProps.alpha,
      color_space: "srgb_bt709",
      assets: rawReq.assets_meta || [],
      layout_boxes: layoutBoxes,
    };

    const totalMs = performance.now() - tStart;
    const metrics = {
      total_ms: Math.round(totalMs),
      bundle_ms: Math.round(bundleMs),
      render_ms: Math.round(renderMs),
      ms_per_frame: Number((renderMs / composition.durationInFrames).toFixed(2)),
      node_peak_rss_mb: Number((peakRss / (1024 * 1024)).toFixed(2)),
      total_png_bytes: totalPngBytes,
      total_png_mib: Number((totalPngBytes / (1024 * 1024)).toFixed(2)),
      concurrency,
    };

    fs.writeFileSync(path.join(outDir, "bridge-manifest.json"), JSON.stringify(manifest, null, 2), "utf-8");
    fs.writeFileSync(path.join(outDir, "render-metrics.json"), JSON.stringify(metrics, null, 2), "utf-8");
  } finally {
    clearInterval(memTimer);
    server.close();
  }
}

main().catch((err) => {
  console.error(err && err.stack ? err.stack : String(err));
  process.exit(1);
});
