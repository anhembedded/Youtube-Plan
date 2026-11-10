import {defineConfig} from 'vite';
import mcModule from '@motion-canvas/vite-plugin';
import ffModule from '@motion-canvas/ffmpeg';
const motionCanvas: any = (mcModule as any).default ?? mcModule;
const ffmpeg: any = (ffModule as any).default ?? ffModule;
export default defineConfig({plugins: [motionCanvas(), ffmpeg()]});
