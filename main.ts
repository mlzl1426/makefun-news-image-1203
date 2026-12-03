// Entry program for the 3 December 2026 news-image bounty.
//
// The repository ships the finished front-page image as entry.png
// (drawn by make_image.py, also in this repo). This program copies
// those exact bytes to /output/entry.png, so both grading runs
// produce identical output. Node standard library only.

import { copyFileSync, mkdirSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";

mkdirSync(outDir, { recursive: true });
copyFileSync(join(here, "entry.png"), join(outDir, "entry.png"));
console.log("entry.png written to", outDir);
