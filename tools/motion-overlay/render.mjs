import { chromium } from "playwright";
import { spawn } from "node:child_process";
import fs from "node:fs";
import path from "node:path";
import { pathToFileURL } from "node:url";

function parseArgs(argv) {
  const args = { fps: 30, duration: 5.0, width: 1920, height: 1080, bg: null, out: null, template: null, samples: [] };
  for (let i = 2; i < argv.length; i++) {
    const k = argv[i];
    if (k === "--template") args.template = argv[++i];
    else if (k === "--out") args.out = argv[++i];
    else if (k === "--bg") args.bg = argv[++i];
    else if (k === "--duration") args.duration = parseFloat(argv[++i]);
    else if (k === "--fps") args.fps = parseInt(argv[++i], 10);
    else if (k === "--samples") args.samples = argv[++i].split(",").map(Number);
  }
  if (!args.template || !args.out) {
    throw new Error("Usage: node render.mjs --template <file.html> --out <out.mp4> [--bg <clip.mp4>] [--duration 5.0] [--fps 30] [--samples 0.5,2.5,4.8]");
  }
  return args;
}

async function run() {
  const opts = parseArgs(process.argv);
  const outPath = path.resolve(opts.out);
  fs.mkdirSync(path.dirname(outPath), { recursive: true });
  const framesDir = path.join(path.dirname(outPath), `${path.basename(outPath, path.extname(outPath))}_frames`);
  fs.mkdirSync(framesDir, { recursive: true });

  const browser = await chromium.launch({ headless: true });
  const page = await browser.newPage({ viewport: { width: opts.width, height: opts.height }, deviceScaleFactor: 1 });
  const url = pathToFileURL(path.resolve(opts.template)).href;
  await page.goto(url, { waitUntil: "networkidle" });
  await page.evaluate(() => {
    if (window.__TIMELINE__) window.__TIMELINE__.pause(0);
  });

  const totalFrames = Math.round(opts.duration * opts.fps);
  const sampleSet = new Set(opts.samples.map((s) => Math.min(totalFrames - 1, Math.max(0, Math.round(s * opts.fps)))));

  const ffArgs = opts.bg
    ? [
        "-y", "-loglevel", "error",
        "-stream_loop", "-1", "-i", path.resolve(opts.bg),
        "-f", "image2pipe", "-vcodec", "png", "-framerate", String(opts.fps), "-i", "-",
        "-filter_complex",
        `[0:v]scale=${opts.width}:${opts.height}:force_original_aspect_ratio=increase,crop=${opts.width}:${opts.height},eq=brightness=-0.22:saturation=0.75,setsar=1[bg];[bg][1:v]overlay=0:0:shortest=1[v]`,
        "-map", "[v]", "-t", String(opts.duration),
        "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18", "-movflags", "+faststart", outPath,
      ]
    : [
        "-y", "-loglevel", "error",
        "-f", "image2pipe", "-vcodec", "png", "-framerate", String(opts.fps), "-i", "-",
        "-c:v", "libvpx-vp9", "-pix_fmt", "yuva420p", "-b:v", "2M", outPath,
      ];

  const ff = spawn("ffmpeg", ffArgs, { stdio: ["pipe", "inherit", "inherit"] });
  const ffDone = new Promise((resolve, reject) => {
    ff.on("close", (code) => (code === 0 ? resolve() : reject(new Error(`ffmpeg exited ${code}`))));
  });

  const t0 = performance.now();
  for (let f = 0; f < totalFrames; f++) {
    const t = f / opts.fps;
    await page.evaluate((sec) => {
      if (window.__TIMELINE__) window.__TIMELINE__.seek(sec, false);
    }, t);
    const buf = await page.screenshot({ type: "png", omitBackground: true });
    if (sampleSet.has(f)) {
      fs.writeFileSync(path.join(framesDir, `overlay_${String(f).padStart(4, "0")}.png`), buf);
    }
    if (!ff.stdin.write(buf)) {
      await new Promise((r) => ff.stdin.once("drain", r));
    }
  }
  ff.stdin.end();
  await ffDone;
  await browser.close();

  if (opts.bg && opts.samples.length > 0) {
    for (const f of sampleSet) {
      const sec = (f / opts.fps).toFixed(3);
      const sampOut = path.join(framesDir, `composite_${String(f).padStart(4, "0")}.png`);
      await new Promise((resolve, reject) => {
        const p = spawn("ffmpeg", ["-y", "-loglevel", "error", "-ss", sec, "-i", outPath, "-frames:v", "1", sampOut]);
        p.on("close", (c) => (c === 0 ? resolve() : reject(new Error(`sample extract ${c}`))));
      });
    }
  }
  console.log(`Rendered ${totalFrames} frames -> ${outPath} in ${((performance.now() - t0) / 1000).toFixed(2)}s`);
}

run().catch((err) => {
  console.error(err);
  process.exit(1);
});
