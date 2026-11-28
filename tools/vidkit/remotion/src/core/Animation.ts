export function clamp01(v: number): number {
  return Math.max(0, Math.min(1, v));
}

export function smoothStep(v: number): number {
  const t = clamp01(v);
  return t * t * (3 - 2 * t);
}

export function easeOutCubic(v: number): number {
  const t = clamp01(v);
  return 1 - Math.pow(1 - t, 3);
}

export function easeInOutCubic(v: number): number {
  const t = clamp01(v);
  return t < 0.5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2;
}

export function segmentProgress(normTime: number, startAt = 0, endAt = 1): number {
  if (endAt <= startAt) return normTime >= endAt ? 1 : 0;
  return clamp01((normTime - startAt) / (endAt - startAt));
}

export interface CurveSample {
  x: number;
  y: number;
  s: number;
  angleDeg: number;
}

export interface SampledCurve {
  d: string;
  totalLength: number;
  samples: CurveSample[];
  pointAt: (u: number) => CurveSample;
  partialPath: (u: number) => string;
}

export function extendPolylineTangents(pts: [number, number][], padPx: number): [number, number][] {
  if (pts.length < 2 || padPx <= 0) return pts;
  const out = pts.map(([x, y]) => [x, y] as [number, number]);
  const [x0, y0] = out[0];
  const [x1, y1] = out[1];
  const len0 = Math.max(1e-6, Math.hypot(x1 - x0, y1 - y0));
  out[0] = [x0 - ((x1 - x0) / len0) * padPx, y0 - ((y1 - y0) / len0) * padPx];
  const n = out.length;
  const [xa, ya] = out[n - 2];
  const [xb, yb] = out[n - 1];
  const len1 = Math.max(1e-6, Math.hypot(xb - xa, yb - ya));
  out[n - 1] = [xb + ((xb - xa) / len1) * padPx, yb + ((yb - ya) / len1) * padPx];
  return out;
}

function buildBezierAndRaw(pts: [number, number][], tension: number, steps: number) {
  let bezierD = `M ${pts[0][0].toFixed(2)} ${pts[0][1].toFixed(2)}`;
  const raw: [number, number][] = [[pts[0][0], pts[0][1]]];
  const k = tension / 3;
  for (let i = 0; i < pts.length - 1; i++) {
    const p0 = pts[Math.max(0, i - 1)], p1 = pts[i], p2 = pts[i + 1], p3 = pts[Math.min(pts.length - 1, i + 2)];
    const cp1: [number, number] = [p1[0] + (p2[0] - p0[0]) * k, p1[1] + (p2[1] - p0[1]) * k];
    const cp2: [number, number] = [p2[0] - (p3[0] - p1[0]) * k, p2[1] - (p3[1] - p1[1]) * k];
    bezierD += ` C ${cp1[0].toFixed(2)} ${cp1[1].toFixed(2)}, ${cp2[0].toFixed(2)} ${cp2[1].toFixed(2)}, ${p2[0].toFixed(2)} ${p2[1].toFixed(2)}`;
    for (let s = 1; s <= steps; s++) {
      const t = s / steps, mt = 1 - t;
      raw.push([
        mt ** 3 * p1[0] + 3 * mt ** 2 * t * cp1[0] + 3 * mt * t ** 2 * cp2[0] + t ** 3 * p2[0],
        mt ** 3 * p1[1] + 3 * mt ** 2 * t * cp1[1] + 3 * mt * t ** 2 * cp2[1] + t ** 3 * p2[1],
      ]);
    }
  }
  return {bezierD, raw};
}

function indexArcSamples(raw: [number, number][]): {samples: CurveSample[]; totalLength: number} {
  const samples: CurveSample[] = [];
  let acc = 0;
  for (let i = 0; i < raw.length; i++) {
    if (i > 0) acc += Math.hypot(raw[i][0] - raw[i - 1][0], raw[i][1] - raw[i - 1][1]);
    const prev = raw[Math.max(0, i - 1)], next = raw[Math.min(raw.length - 1, i + 1)];
    const angleDeg = (Math.atan2(next[1] - prev[1], next[0] - prev[0]) * 180) / Math.PI;
    samples.push({x: raw[i][0], y: raw[i][1], s: acc, angleDeg});
  }
  return {samples, totalLength: acc};
}

function evaluatePointAt(samples: CurveSample[], totalLength: number, u: number): CurveSample {
  if (totalLength <= 0 || samples.length === 1) return samples[0];
  const target = clamp01(u) * totalLength;
  let lo = 0, hi = samples.length - 1;
  while (lo < hi) {
    const mid = (lo + hi) >> 1;
    if (samples[mid].s < target) lo = mid + 1;
    else hi = mid;
  }
  const idx = Math.max(1, lo), a = samples[idx - 1], b = samples[idx];
  const f = clamp01((target - a.s) / Math.max(1e-6, b.s - a.s));
  return {x: a.x + (b.x - a.x) * f, y: a.y + (b.y - a.y) * f, s: target, angleDeg: b.angleDeg};
}

function buildPartialPath(samples: CurveSample[], bezierD: string, totalLength: number, u: number): string {
  const c = clamp01(u);
  if (c <= 0.001 || totalLength <= 0) return "";
  if (c >= 0.999) return bezierD;
  const target = c * totalLength;
  const parts = [`M ${samples[0].x.toFixed(2)} ${samples[0].y.toFixed(2)}`];
  for (let i = 1; i < samples.length; i++) {
    if (samples[i].s >= target) {
      const prev = samples[i - 1], f = clamp01((target - prev.s) / Math.max(1e-6, samples[i].s - prev.s));
      parts.push(`L ${(prev.x + (samples[i].x - prev.x) * f).toFixed(2)} ${(prev.y + (samples[i].y - prev.y) * f).toFixed(2)}`);
      break;
    }
    parts.push(`L ${samples[i].x.toFixed(2)} ${samples[i].y.toFixed(2)}`);
  }
  return parts.join(" ");
}

export function buildSampledCurve(pts: [number, number][], tension = 0.5, stepsPerSeg = 28): SampledCurve {
  if (pts.length < 2) {
    const p0 = pts[0] ?? [0, 0];
    const single = {x: p0[0], y: p0[1], s: 0, angleDeg: 0};
    return {d: `M ${p0[0].toFixed(2)} ${p0[1].toFixed(2)}`, totalLength: 0, samples: [single], pointAt: () => single, partialPath: () => ""};
  }
  const {bezierD, raw} = buildBezierAndRaw(pts, tension, stepsPerSeg);
  const {samples, totalLength} = indexArcSamples(raw);
  return {
    d: bezierD,
    totalLength,
    samples,
    pointAt: (u: number) => evaluatePointAt(samples, totalLength, u),
    partialPath: (u: number) => buildPartialPath(samples, bezierD, totalLength, u),
  };
}
