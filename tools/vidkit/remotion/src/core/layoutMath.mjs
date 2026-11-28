import {geoProjection} from "d3-geo";

function assertFiniteNum(val, name) {
  if (typeof val !== "number" || !Number.isFinite(val)) {
    throw new Error(`Invalid numeric field '${name}': got ${JSON.stringify(val)}`);
  }
  return val;
}

function checkLonLat(lon, lat, ctx) {
  const x = assertFiniteNum(lon, `${ctx}.lon`);
  const y = assertFiniteNum(lat, `${ctx}.lat`);
  if (x < -180 || x > 180 || y < -90 || y > 90) {
    throw new Error(`${ctx} coordinates out of bounds: [${x}, ${y}]`);
  }
}

function validateBasicBridge(obj) {
  if (!obj || typeof obj !== "object" || obj.schemaVersion !== 1) {
    throw new Error("Bridge input must be an object with schemaVersion === 1");
  }
  if (typeof obj.component !== "string" || !obj.component.trim()) {
    throw new Error("Bridge input missing non-empty 'component'");
  }
  const width = assertFiniteNum(obj.width, "width");
  const height = assertFiniteNum(obj.height, "height");
  const fps = assertFiniteNum(obj.fps, "fps");
  const frames = assertFiniteNum(obj.frames, "frames");
  if (width < 2 || height < 2 || fps <= 0 || frames < 1) {
    throw new Error(`Invalid dimensions/rate: ${width}x${height} @ ${fps}fps (${frames} frames)`);
  }
  if (obj.alpha !== "opaque" && obj.alpha !== "straight_rgba") {
    throw new Error(`Invalid alpha mode '${String(obj.alpha)}'`);
  }
  if (!obj.themePack?.theme?.accent || !obj.themePack?.theme?.paper) {
    throw new Error("Bridge input missing NichePack theme tokens");
  }
}

function validateMapProps(p) {
  if (!p || !Array.isArray(p.window) || p.window.length !== 4) {
    throw new Error("HistoricalMap requires props.window = [lonMin, lonMax, latMin, latMax]");
  }
  const [lon0, lon1, lat0, lat1] = p.window.map((v, i) => assertFiniteNum(v, `window[${i}]`));
  if (lon0 >= lon1 || lat0 >= lat1 || lon0 < -180 || lon1 > 180 || lat0 < -90 || lat1 > 90) {
    throw new Error(`HistoricalMap window out of bounds: [${lon0}, ${lon1}, ${lat0}, ${lat1}]`);
  }
  if (!Array.isArray(p.routes) || p.routes.length === 0 || !Array.isArray(p.stops) || p.stops.length === 0) {
    throw new Error("HistoricalMap requires non-empty props.routes and props.stops");
  }
  for (const r of p.routes) {
    if (!Array.isArray(r.points) || r.points.length < 2) {
      throw new Error(`Route '${r.id}' requires at least 2 points`);
    }
    for (const pt of r.points) checkLonLat(pt[0], pt[1], `route.${r.id}`);
  }
  for (const s of p.stops) checkLonLat(s.lon, s.lat, `stop.${s.id}`);
  for (const z of p.zones || []) {
    assertFiniteNum(z.radiusDeg, `zone.${z.id}.radiusDeg`);
    if (z.radiusDeg <= 0) throw new Error(`Zone '${z.id}' requires radiusDeg > 0`);
    checkLonLat(z.lon, z.lat, `zone.${z.id}`);
  }
}

export function validateBridgeInput(raw) {
  validateBasicBridge(raw);
  if (raw.component === "HistoricalMap") validateMapProps(raw.props);
  return raw;
}

export function createMapProjection(windowBounds, width, height, margin) {
  const [lon0, lon1, lat0, lat1] = windowBounds;
  const innerW = width - margin * 2;
  const innerH = height - margin * 2;
  const midLon = (lon0 + lon1) / 2;
  const midLat = (lat0 + lat1) / 2;
  const cosPhi = Math.cos((midLat * Math.PI) / 180);
  const scaleX = innerW / (((lon1 - lon0) * Math.PI) / 180 * cosPhi);
  const scaleY = innerH / (((lat1 - lat0) * Math.PI) / 180);
  return geoProjection((lambda, phi) => [lambda * cosPhi, phi])
    .center([midLon, midLat])
    .scale(Math.min(scaleX, scaleY))
    .translate([width / 2, height / 2]);
}

function clampBox(x0, y0, x1, y1) {
  const cx0 = Math.max(0.005, Math.min(0.985, x0));
  const cy0 = Math.max(0.005, Math.min(0.985, y0));
  const cx1 = Math.max(cx0 + 0.01, Math.min(0.995, x1));
  const cy1 = Math.max(cy0 + 0.01, Math.min(0.995, y1));
  return [Number(cx0.toFixed(4)), Number(cy0.toFixed(4)), Number(cx1.toFixed(4)), Number(cy1.toFixed(4))];
}

function resolveLoc(val, lang) {
  if (!val) return "";
  if (typeof val === "string") return val;
  const short = String(lang || "en").toLowerCase().split("-")[0];
  return val[lang] ?? val[short] ?? val.en ?? Object.values(val)[0] ?? "";
}

export function computeHistoricalMapLayoutBoxes(input) {
  if (input.component !== "HistoricalMap") return [];
  const {width, height, props, lang} = input;
  const lb = props.legendBox || [0.695, 0.685, 0.966, 0.895];
  const boxes = [
    {id: "title_cartouche", role: "title", box: clampBox(0.036, 0.048, 0.375, 0.215)},
    {id: "compass_scale", role: "ornament", box: clampBox(0.825, 0.052, 0.968, 0.125)},
    {id: "legend_box", role: "legend", box: clampBox(lb[0], lb[1], lb[2], lb[3])},
  ];
  const scale = width / 1920;
  const proj = createMapProjection(props.window, width, height, Math.round(18 * scale));
  const zoom = 1 + (props.cameraPush ?? 0.028);
  for (const stop of props.stops || []) {
    const raw = proj([stop.lon, stop.lat]);
    if (!raw) continue;
    const px = (raw[0] - width * 0.54) * zoom + width * 0.54;
    const py = (raw[1] - height * 0.48) * zoom + height * 0.48;
    const [ox, oy] = stop.labelOffset || [0, -34];
    const cx = px + ox * scale;
    const ly = py + oy * scale;
    const halfW = Math.max(62, resolveLoc(stop.name, lang).length * 7.2) * scale;
    const x0 = stop.align === "left" ? cx : stop.align === "right" ? cx - halfW * 2 : cx - halfW;
    const noteLines = stop.note ? resolveLoc(stop.note, lang).split("\n").length : 0;
    const bottom = ly + (24 + (stop.subname ? 20 : 0) + noteLines * 18) * scale;
    boxes.push({
      id: `stop_${stop.id}`,
      role: "label",
      box: clampBox(x0 / width, (ly - 20 * scale) / height, (x0 + halfW * 2) / width, bottom / height),
    });
  }
  return boxes;
}
