// news-image-20261203 entrypoint.
//
// The poster is drawn ahead of time by compose_poster.py and shipped as
// entry.png at this repository's root. This program's only job is to put
// that shipped image where the grader looks for it.
//
// Local run:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
// In the grading container MAKEFUN_OUTPUT_DIR is /output.
import { copyFileSync, existsSync, mkdirSync } from "node:fs";
import { join } from "node:path";

const here = new URL(".", import.meta.url).pathname;
const shipped = join(here, "entry.png");
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";

if (!existsSync(shipped)) {
  throw new Error("entry.png is missing from the repository root; run compose_poster.py first");
}

mkdirSync(outDir, { recursive: true });
const target = join(outDir, "entry.png");
copyFileSync(shipped, target);
console.log(`copied entry.png to ${target}`);
