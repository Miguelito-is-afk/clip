export interface WordTiming { word: string; startFrame: number; endFrame: number; color?: string; flash?: boolean }
export interface SceneConfig { id: string; videoStartSec: number; durationInFrames: number; cropX: number; crops?: [number, number][]; words: WordTiming[] }
