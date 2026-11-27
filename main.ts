// news-image-20261127 entrypoint.
//
// The entry is a single PNG, entry.png. This script proves the file is a
// complete 1024x1024 PNG under 1 MiB, then stages an exact copy where the
// grader looks for it. It writes nothing else and changes nothing in the
// repository. Node 22, standard library only.
import * as fs from "node:fs";
import * as path from "node:path";

const SOURCE_NAME = "entry.png";
const MAX_SIZE = 1024 * 1024;
const SIDE_LIMIT = 1024;

const PNG_MAGIC = Buffer.from("89504e470d0a1a0a", "hex");

function reject(reason: string): never {
  console.error(`entry.png rejected: ${reason}`);
  process.exit(1);
}

function pngSize(buf: Buffer): { width: number; height: number } {
  if (buf.length < 33 || !buf.subarray(0, 8).equals(PNG_MAGIC)) {
    reject("not a PNG file (bad signature)");
  }
  const firstChunk = buf.toString("latin1", 12, 16);
  if (firstChunk !== "IHDR") {
    reject("first chunk is not IHDR");
  }
  return {
    width: buf.readUInt32BE(16),
    height: buf.readUInt32BE(20),
  };
}

const bytes = fs.readFileSync(SOURCE_NAME);
if (bytes.length > MAX_SIZE) {
  reject(`file is ${bytes.length} bytes, over the ${MAX_SIZE} byte limit`);
}
const { width, height } = pngSize(bytes);
if (width > SIDE_LIMIT || height > SIDE_LIMIT) {
  reject(`dimensions are ${width}x${height}, over the ${SIDE_LIMIT}x${SIDE_LIMIT} limit`);
}
// A whole PNG ends with a 12-byte IEND chunk (zero length, "IEND" type).
// A truncated download fails here even when the header looks fine.
const tail = bytes.subarray(bytes.length - 12);
if (tail.readUInt32BE(0) !== 0 || tail.toString("latin1", 4, 8) !== "IEND") {
  reject("file is truncated (no IEND trailer)");
}

const destDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
fs.mkdirSync(destDir, { recursive: true });
const dest = path.join(destDir, SOURCE_NAME);
fs.copyFileSync(SOURCE_NAME, dest);
console.log(
  `entry.png ok: ${width}x${height}, ${bytes.length} bytes, staged at ${dest}`,
);
