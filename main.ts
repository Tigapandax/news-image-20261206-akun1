// news-image-20261206 — Sunday 6 December 2026 world news in one image.
// Copies entry.png (next to this file) to /output/entry.png and verifies it.
import { readFileSync, writeFileSync, mkdirSync } from "node:fs";
import { createHash } from "node:crypto";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const src = join(here, "entry.png");
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const out = join(outDir, "entry.png");

const MAX_BYTES = 1024 * 1024; // 1 MiB
const MAX_DIM = 1024;

function fail(msg: string): never {
  console.error(`[news-image-20261206] ERROR: ${msg}`);
  process.exitCode = 1;
  throw new Error(msg);
}

let data: Buffer;
try {
  data = readFileSync(src);
} catch {
  fail(`entry.png not found next to main.ts (${src})`);
}

// PNG signature
const sig = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
for (let i = 0; i < sig.length; i++) {
  if (data[i] !== sig[i]) fail("entry.png is not a PNG (bad signature)");
}

// IHDR chunk must come first, with sane dimensions (bytes 12..24)
if (data.toString("ascii", 12, 16) !== "IHDR") {
  fail("entry.png has no IHDR chunk after the signature");
}
const width = data.readUInt32BE(16);
const height = data.readUInt32BE(20);
if (width === 0 || height === 0) fail(`invalid dimensions ${width}x${height}`);
if (width > MAX_DIM || height > MAX_DIM) {
  fail(`dimensions ${width}x${height} exceed ${MAX_DIM}x${MAX_DIM}`);
}
if (data.length > MAX_BYTES) {
  fail(`size ${data.length} bytes exceeds 1 MiB (${MAX_BYTES})`);
}

mkdirSync(outDir, { recursive: true });
writeFileSync(out, data);

const sha = createHash("sha256").update(data).digest("hex");
console.log(`[news-image-20261206] wrote ${out}`);
console.log(`[news-image-20261206] ${width}x${height}, ${data.length} bytes`);
console.log(`[news-image-20261206] sha256 ${sha}`);
