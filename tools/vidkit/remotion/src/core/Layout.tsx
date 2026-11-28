import {GeoProjection} from "d3-geo";
import {
  computeHistoricalMapLayoutBoxes as computeBoxesRaw,
  createMapProjection as createProjRaw,
} from "./layoutMath.mjs";
import {BridgeInputProps} from "./schema";

export interface ExportedLayoutBox {
  id: string;
  role: string;
  box: [number, number, number, number];
}

export function createMapProjection(
  windowBounds: [number, number, number, number],
  width: number,
  height: number,
  margin: number
): GeoProjection {
  return createProjRaw(windowBounds, width, height, margin) as GeoProjection;
}

export function computeHistoricalMapLayoutBoxes(input: BridgeInputProps): ExportedLayoutBox[] {
  return computeBoxesRaw(input) as ExportedLayoutBox[];
}
