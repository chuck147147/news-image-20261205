// news-image-20261205: the entry program. It copies this repository's
// entry.png — The Daily Ledger front page for Saturday 5 December 2026 —
// into the directory the grader reads (/output, or MAKEFUN_OUTPUT_DIR on a
// local run). Before copying it checks the picture the way the gate does:
// the file must be there, be a whole PNG no bigger than 1 MiB, and measure
// at most 1024 by 1024 pixels. A bad picture stops the run with an error
// instead of handing the gate a file it would refuse.
// Node 22, standard library only.
//
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, existsSync, readFileSync } from 'node:fs';
import { join } from 'node:path';

const PICTURE = 'entry.png';
const MAX_BYTES = 1024 * 1024;
const MAX_SIDE = 1024;

const source = new URL(`./${PICTURE}`, import.meta.url);
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';

if (!existsSync(source)) {
  console.error(`main.ts: ${PICTURE} is missing next to main.ts — aborting.`);
  process.exit(1);
}

const faults = checkPicture(source);
if (faults.length > 0) {
  for (const fault of faults) console.error(fault);
  console.error(`main.ts: ${PICTURE} breaks the gate limits — aborting.`);
  process.exit(1);
}

copyFileSync(source, join(outDir, PICTURE));

// Every way the picture at `file` breaks the gate's limits, as readable
// lines; an empty list means it is inside every limit. The gate also
// verifies the whole file (every PNG chunk), which no local check can
// promise — passing here is necessary, not sufficient.
function checkPicture(file: URL): string[] {
  const bytes = readFileSync(file);
  const faults: string[] = [];
  const shown = (n: number): string => n.toLocaleString('en-US');
  if (bytes.length > MAX_BYTES) {
    faults.push(
      `picture cap: ${PICTURE} is ${shown(bytes.length)} bytes (max ${shown(MAX_BYTES)})`,
    );
  }
  const dims = pngDimensions(bytes);
  if (dims === null) {
    faults.push(`picture: ${PICTURE} is not a PNG whose size can be read`);
  } else if (dims.width > MAX_SIDE || dims.height > MAX_SIDE) {
    faults.push(
      `picture cap: ${PICTURE} is ${dims.width}x${dims.height} pixels (max ${MAX_SIDE}x${MAX_SIDE})`,
    );
  } else if (dims.width < 1 || dims.height < 1) {
    faults.push(
      `picture cap: ${PICTURE} is ${dims.width}x${dims.height} pixels (min 1x1)`,
    );
  }
  return faults;
}

// Width and height from a PNG's IHDR chunk, or null when the bytes are not
// a PNG with a readable header.
function pngDimensions(b: Buffer): { width: number; height: number } | null {
  const magic = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
  if (b.length < 24 || !magic.every((v, i) => b[i] === v)) return null;
  if (b.toString('ascii', 12, 16) !== 'IHDR') return null;
  return { width: b.readUInt32BE(16), height: b.readUInt32BE(20) };
}
