// Entry program for make.fun news-image-20261203 (v2, full-day refresh).
//
// The picture of Thursday 3 December 2026 lives beside this file as
// entry.png (drawn by build_image.py, kept in the repo for reference).
// This program copies it to /output/entry.png, byte for byte, so both
// grading runs write identical output. Node standard library only.
//
// Local run:  mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, statSync } from 'node:fs';
import { join } from 'node:path';

const source = new URL('./entry.png', import.meta.url);
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
const dest = join(outDir, 'entry.png');

copyFileSync(source, dest);

const bytes = statSync(dest).size;
console.log(`entry.png copied: ${bytes} bytes (gate cap 1048576)`);
if (bytes > 1048576) {
  console.error('warning: picture is past the 1 MiB gate cap');
  process.exitCode = 1;
}
