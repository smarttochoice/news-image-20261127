import { copyFileSync, mkdirSync, readFileSync } from "node:fs";
import { join } from "node:path";

const SOURCE_NAME = "entry.png";
const MAX_BYTES = 1024 * 1024;
const MAX_SIDE = 1024;
const PNG_MAGIC = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
const IHDR_CHUNK_BYTES = 25;
const IEND_CHUNK_BYTES = 12;

function reject(reason: string): never {
  console.error(`rejected: ${SOURCE_NAME} ${reason}`);
  process.exit(1);
}

function readImage(): Buffer {
  let bytes: Buffer;
  try {
    bytes = readFileSync(SOURCE_NAME);
  } catch {
    reject("could not be read from the current directory");
  }
  if (bytes!.length > MAX_BYTES) {
    reject(`is ${bytes!.length} bytes, over the ${MAX_BYTES} byte limit`);
  }
  if (bytes!.length < PNG_MAGIC.length + IHDR_CHUNK_BYTES + IEND_CHUNK_BYTES) {
    reject("is too short to be a complete PNG");
  }
  for (let i = 0; i < PNG_MAGIC.length; i++) {
    if (bytes![i] !== PNG_MAGIC[i]) {
      reject("does not start with the PNG signature");
    }
  }
  const firstLength = bytes!.readUInt32BE(8);
  const firstType = bytes!.subarray(12, 16).toString("ascii");
  if (firstLength !== 13 || firstType !== "IHDR") {
    reject("first chunk is not IHDR");
  }
  const width = bytes!.readUInt32BE(16);
  const height = bytes!.readUInt32BE(20);
  if (width < 1 || height < 1 || width > MAX_SIDE || height > MAX_SIDE) {
    reject(`is ${width}x${height}, outside the ${MAX_SIDE}x${MAX_SIDE} limit`);
  }
  const tail = bytes!.subarray(bytes!.length - IEND_CHUNK_BYTES);
  const tailLength = tail.readUInt32BE(0);
  const tailType = tail.subarray(4, 8).toString("ascii");
  if (tailLength !== 0 || tailType !== "IEND") {
    reject("does not end with a proper IEND trailer chunk");
  }
  return bytes!;
}

const image = readImage();
const width = image.readUInt32BE(16);
const height = image.readUInt32BE(20);
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const destination = join(outDir, SOURCE_NAME);
mkdirSync(outDir, { recursive: true });
copyFileSync(SOURCE_NAME, destination);
console.log(
  `ok: ${SOURCE_NAME} ${width}x${height}, ${image.length} bytes -> ${destination}`,
);
