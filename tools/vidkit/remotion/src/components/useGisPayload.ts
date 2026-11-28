import {geoPath, GeoProjection} from "d3-geo";
import {useEffect, useState} from "react";
import {cancelRender, continueRender, delayRender} from "remotion";
import {buildSampledCurve, extendPolylineTangents, SampledCurve} from "../core/Animation";
import {createMapProjection} from "../core/Layout";
import {HistoricalMapProps, MapRouteSpec, RegionArcLabelSpec} from "../core/schema";

const DEFAULT_DEM_ASSET = "ne_50m_sr_eurasia.png";
const DEFAULT_DEM_BOUNDS: [number, number, number, number] = [20, 155, -10, 65];

export interface GisPayload {
  land: GeoJSON.FeatureCollection;
  lakes: GeoJSON.FeatureCollection | null;
  rivers: GeoJSON.FeatureCollection | null;
  borders: GeoJSON.FeatureCollection | null;
  demLoaded: boolean;
}

export interface MapGeometryMemo {
  projection: GeoProjection;
  pxPer1000Km: number;
  degPxSample: number;
  demRect: {x: number; y: number; w: number; h: number};
  routeCurves: {spec: MapRouteSpec; curve: SampledCurve}[];
  arcLabels: {spec: RegionArcLabelSpec; curve: SampledCurve}[];
  landPath: string;
  lakePaths: string[];
  riverPaths: string[];
  borderPaths: string[];
}

function bboxIntersects(coords: unknown, win: [number, number, number, number]): boolean {
  let minLon = Infinity, maxLon = -Infinity, minLat = Infinity, maxLat = -Infinity;
  const visit = (node: unknown): void => {
    if (!Array.isArray(node) || node.length === 0) return;
    if (typeof node[0] === "number" && typeof node[1] === "number") {
      if (node[0] < minLon) minLon = node[0];
      if (node[0] > maxLon) maxLon = node[0];
      if (node[1] < minLat) minLat = node[1];
      if (node[1] > maxLat) maxLat = node[1];
      return;
    }
    for (const child of node) visit(child);
  };
  visit(coords);
  return !(maxLon < win[0] - 12 || minLon > win[1] + 12 || maxLat < win[2] - 12 || minLat > win[3] + 12);
}

async function fetchOptJson(url: string): Promise<GeoJSON.FeatureCollection | null> {
  const res = await fetch(url);
  return res.ok ? ((await res.json()) as GeoJSON.FeatureCollection) : null;
}

function loadRequiredDemImage(url: string): Promise<boolean> {
  return new Promise((resolve, reject) => {
    const img = new Image();
    img.crossOrigin = "anonymous";
    img.onload = () => resolve(true);
    img.onerror = () => reject(new Error(`Missing required DEM relief asset: ${url}`));
    img.src = url;
  });
}

export function useGisPayload(assetBaseUrl: string, props: HistoricalMapProps): GisPayload | null {
  const [gisHandle] = useState(() => delayRender("Load Natural Earth GIS & DEM relief"));
  const [gis, setGis] = useState<GisPayload | null>(null);
  const demUrl = `${assetBaseUrl}/gis/${encodeURIComponent(props.reliefAsset || DEFAULT_DEM_ASSET)}`;

  useEffect(() => {
    let cancelled = false;
    async function run() {
      const landRes = await fetch(`${assetBaseUrl}/gis/ne_50m_land.geojson`);
      if (!landRes.ok) throw new Error(`Missing required GIS land layer: HTTP ${landRes.status}`);
      const land = (await landRes.json()) as GeoJSON.FeatureCollection;
      const [lakes, rivers, borders, demLoaded] = await Promise.all([
        props.showLakes !== false ? fetchOptJson(`${assetBaseUrl}/gis/ne_50m_lakes.geojson`) : Promise.resolve(null),
        props.showRivers !== false ? fetchOptJson(`${assetBaseUrl}/gis/ne_50m_rivers_lake_centerlines.geojson`) : Promise.resolve(null),
        props.showBorders !== false ? fetchOptJson(`${assetBaseUrl}/gis/ne_50m_admin_0_boundary_lines_land.geojson`) : Promise.resolve(null),
        props.showRelief !== false ? loadRequiredDemImage(demUrl) : Promise.resolve(false),
      ]);
      if (!cancelled) {
        setGis({land, lakes, rivers, borders, demLoaded});
        continueRender(gisHandle);
      }
    }
    run().catch((err) => !cancelled && cancelRender(err instanceof Error ? err : new Error(String(err))));
    return () => {
      cancelled = true;
    };
  }, [assetBaseUrl, demUrl, gisHandle, props.showBorders, props.showLakes, props.showRelief, props.showRivers]);

  return gis;
}

function filterGeoPaths(col: GeoJSON.FeatureCollection | null, win: [number, number, number, number], pathGen: ReturnType<typeof geoPath>, checkProps?: (p: Record<string, unknown>) => boolean): string[] {
  if (!col) return [];
  return col.features
    .filter((f) => f.geometry && (!checkProps || checkProps((f.properties as Record<string, unknown>) ?? {})) && bboxIntersects((f.geometry as GeoJSON.Polygon).coordinates, win))
    .map((f) => pathGen(f) ?? "")
    .filter(Boolean);
}

export function buildMapGeometry(gis: GisPayload | null, props: HistoricalMapProps, width: number, height: number, margin: number): MapGeometryMemo {
  const [lon0, , lat0, lat1] = props.window;
  const projection = createMapProjection(props.window, width, height, margin);
  const pathGen = geoPath(projection);
  const midLat = (lat0 + lat1) / 2;
  const degPer1000Km = 1000 / (111.32 * Math.cos((midLat * Math.PI) / 180));
  const pxPer1000Km = Math.abs((projection([lon0 + 10 + degPer1000Km, midLat])?.[0] ?? 100) - (projection([lon0 + 10, midLat])?.[0] ?? 0));
  const degPxSample = Math.abs((projection([86, 36])?.[0] ?? 15) - (projection([85, 36])?.[0] ?? 0));
  const demBounds = props.reliefBounds ?? DEFAULT_DEM_BOUNDS;
  const tl = projection([demBounds[0], demBounds[3]]) ?? [0, 0];
  const br = projection([demBounds[1], demBounds[2]]) ?? [width, height];
  const scale = width / 1920;

  const routeCurves = props.routes.map((spec) => ({
    spec,
    curve: buildSampledCurve(spec.points.map((pt) => projection(pt)).filter((p): p is [number, number] => p !== null), 0.45, 64),
  }));
  const arcLabels = (props.regionLabels ?? []).map((spec) => ({
    spec,
    curve: buildSampledCurve(extendPolylineTangents(spec.points.map((pt) => projection(pt)).filter((p): p is [number, number] => p !== null), 120 * scale), 0.45, 20),
  }));

  return {
    projection,
    pxPer1000Km,
    degPxSample,
    demRect: {x: tl[0], y: tl[1], w: br[0] - tl[0], h: br[1] - tl[1]},
    routeCurves,
    arcLabels,
    landPath: filterGeoPaths(gis?.land ?? null, props.window, pathGen).join(" "),
    lakePaths: filterGeoPaths(gis?.lakes ?? null, props.window, pathGen, (p) => Number(p.scalerank ?? 2) <= 3),
    riverPaths: filterGeoPaths(gis?.rivers ?? null, props.window, pathGen, (p) => Number(p.scalerank ?? 9) <= 5 && String(p.featurecla ?? "River").includes("River")),
    borderPaths: filterGeoPaths(gis?.borders ?? null, props.window, pathGen),
  };
}
