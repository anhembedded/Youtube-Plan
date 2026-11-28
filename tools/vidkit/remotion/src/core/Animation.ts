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
  if (endAt <= startAt) {
    return normTime >= endAt ? 1 : 0;
  }
  return clamp01((normTime - startAt) / (endAt - startAt));
}

export interface SampledCurve {
  d: string;
  totalLength: number;
  samples: {x: number; y: number; s: number; angleDeg: number}[];
  pointAt: (u: number) => {x: number; y: number; angleDeg: number};
  partialPath: (u: number) => string;
}

/**
 * Deterministic Catmull-Rom spline sampler producing both full SVG cubic Bezier `d`
 * and an arc-length parameterized polyline for exact frame-driven progressive drawing,
 * tangent arrowheads, and traveling silhouettes without browser-dependent DOM measurement.
 */
export function buildSampledCurve(pts: [number, number][], tension = 0.5, stepsPerSeg = 28): SampledCurve {
  if (pts.length < 2) {
    const p0 = pts[0] ?? [0, 0];
    return {
      d: `M ${p0[0].toFixed(2)} ${p0[1].toFixed(2)}`,
      totalLength: 0,
      samples: [{x: p0[0], y: p0[1], s: 0, angleDeg: 0}],
      pointAt: () => ({x: p0[0], y: p0[1], angleDeg: 0}),
      partialPath: () => "",
    };
  }

  let bezierD = `M ${pts[0][0].toFixed(2)} ${pts[0][1].toFixed(2)}`;
  const raw: [number, number][] = [[pts[0][0], pts[0][1]]];

  for (let i = 0; i < pts.length - 1; i++) {
    const p0 = pts[Math.max(0, i - 1)];
    const p1 = pts[i];
    const p2 = pts[i + 1];
    const p3 = pts[Math.min(pts.length - 1, i + 2)];

    const k = tension / 3;
    const cp1x = p1[0] + (p2[0] - p0[0]) * k;
    const cp1y = p1[1] + (p2[1] - p0[1]) * k;
    const cp2x = p2[0] - (p3[0] - p1[0]) * k;
    const cp2y = p2[1] - (p3[1] - p1[1]) * k;

    bezierD += ` C ${cp1x.toFixed(2)} ${cp1y.toFixed(2)}, ${cp2x.toFixed(2)} ${cp2y.toFixed(2)}, ${p2[0].toFixed(2)} ${p2[1].toFixed(2)}`;

    for (let step = 1; step <= stepsPerSeg; step++) {
      const t = step / stepsPerSeg;
      const mt = 1 - t;
      const x =
        mt * mt * mt * p1[0] +
        3 * mt * mt * t * cp1x +
        3 * mt * t * t * cp2x +
        t * t * t * p2[0];
      const y =
        mt * mt * mt * p1[1] +
        3 * mt * mt * t * cp1y +
        3 * mt * t * t * cp2y +
        t * t * t * p2[1];
      raw.push([x, y]);
    }
  }

  const samples: {x: number; y: number; s: number; angleDeg: number}[] = [];
  let acc = 0;
  for (let i = 0; i < raw.length; i++) {
    if (i > 0) {
      acc += Math.hypot(raw[i][0] - raw[i - 1][0], raw[i][1] - raw[i - 1][1]);
    }
    const prev = raw[Math.max(0, i - 1)];
    const next = raw[Math.min(raw.length - 1, i + 1)];
    const angleDeg = (Math.atan2(next[1] - prev[1], next[0] - prev[0]) * 180) / Math.PI;
    samples.push({x: raw[i][0], y: raw[i][1], s: acc, angleDeg});
  }

  const totalLength = acc;

  const pointAt = (u: number) => {
    if (totalLength <= 0 || samples.length === 1) {
      return samples[0];
    }
    const target = clamp01(u) * totalLength;
    let lo = 0;
    let hi = samples.length - 1;
    while (lo < hi) {
      const mid = (lo + hi) >> 1;
      if (samples[mid].s < target) {
        lo = mid + 1;
      } else {
        hi = mid;
      }
    }
    const idx = Math.max(1, lo);
    const a = samples[idx - 1];
    const b = samples[idx];
    const span = Math.max(1e-6, b.s - a.s);
    const f = clamp01((target - a.s) / span);
    return {
      x: a.x + (b.x - a.x) * f,
      y: a.y + (b.y - a.y) * f,
      angleDeg: b.angleDeg,
    };
  };

  const partialPath = (u: number) => {
    const clamped = clamp01(u);
    if (clamped <= 0.001 || totalLength <= 0) {
      return "";
    }
    if (clamped >= 0.999) {
      return bezierD;
    }
    const target = clamped * totalLength;
    const parts = [`M ${samples[0].x.toFixed(2)} ${samples[0].y.toFixed(2)}`];
    for (let i = 1; i < samples.length; i++) {
      if (samples[i].s >= target) {
        const prev = samples[i - 1];
        const f = clamp01((target - prev.s) / Math.max(1e-6, samples[i].s - prev.s));
        const ex = prev.x + (samples[i].x - prev.x) * f;
        const ey = prev.y + (samples[i].y - prev.y) * f;
        parts.push(`L ${ex.toFixed(2)} ${ey.toFixed(2)}`);
        break;
      }
      parts.push(`L ${samples[i].x.toFixed(2)} ${samples[i].y.toFixed(2)}`);
    }
    return parts.join(" ");
  };

  return {d: bezierD, totalLength, samples, pointAt, partialPath};
}
