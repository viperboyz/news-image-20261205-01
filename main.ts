// News-image entry (Node 22, standard library only): the front page in this
// repository is entry.png, and this program copies it to /output/entry.png.
// The picture is a whole PNG within the gate's limits (at most 1 MiB and
// 1024 by 1024 pixels), so a plain copy is all the run needs to do.
//
// Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for /output:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, statSync } from 'node:fs';
import { join } from 'node:path';

const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
const dest = join(outDir, 'entry.png');
copyFileSync(new URL('./entry.png', import.meta.url), dest);
console.error(`copied entry.png (${statSync(dest).size} bytes) to ${dest}`);
