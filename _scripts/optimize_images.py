"""Resize and compress website images. Requires Pillow.

1. Add the full size image to rjhsun-image-originals, next to this repo.
   Put full screen backgrounds in its backgrounds folder.
2. Run python _scripts/optimize_images.py
3. Set image in the project or publication page to the first file name printed.

Cards find the smaller copy in images/cards automatically.
Files in the unused folder are skipped.
"""
import argparse
import hashlib
import io
import json
import os
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

from PIL import Image, ImageCms, ImageOps

REPO = Path(__file__).resolve().parent.parent
IMAGES = REPO / "images"
ORIGINALS = REPO.parent / "rjhsun-image-originals"
EXTENSIONS = {".jpg", ".jpeg", ".png", ".webp"}

PAGE_SIZE = 1600
CARD_SIZE = 800
BACKGROUND_SIZES = [1920, 1280, 800]
QUALITY = 80
MIN_SAVING = 0.10  # Keep the original file unless WebP saves at least this much.
SETTINGS = [PAGE_SIZE, CARD_SIZE, BACKGROUND_SIZES, QUALITY, MIN_SAVING]


def load(path):
    """Open an image upright, in sRGB, without metadata."""
    with Image.open(path) as source:
        icc = source.info.get("icc_profile")
        image = ImageOps.exif_transpose(source)
        alpha = "A" in image.getbands() or "transparency" in image.info
        if icc and image.mode in ("RGB", "RGBA"):
            try:
                image = ImageCms.profileToProfile(
                    image, ImageCms.ImageCmsProfile(io.BytesIO(icc)),
                    ImageCms.createProfile("sRGB"))
            except ImageCms.PyCMSError:
                pass  # Unusable profile. Treat the pixels as sRGB.
        return image.convert("RGBA" if alpha else "RGB")


def encode(image, size):
    copy = image.copy()
    copy.thumbnail((size, size), Image.Resampling.LANCZOS)
    buffer = io.BytesIO()
    copy.save(buffer, "WEBP", quality=QUALITY, method=6)
    return buffer.getvalue()


def convert(path, background):
    """Write the optimized files. Return their paths relative to images/."""
    image = load(path)
    if background:
        # The largest size has the plain name. The others end in their size.
        outputs = {path.stem + ("" if size == BACKGROUND_SIZES[0] else f"-{size}") + ".webp":
                   encode(image, size) for size in BACKGROUND_SIZES}
    else:
        original = path.read_bytes()
        data = encode(image, PAGE_SIZE)
        keep = len(data) > len(original) * (1 - MIN_SAVING)
        name = path.name if keep else path.stem + ".webp"
        # Cards share the page image's file name, so templates can derive the path.
        outputs = {name: original if keep else data,
                   f"cards/{name}": original if keep else encode(image, CARD_SIZE)}
    for relative, content in outputs.items():
        target = IMAGES / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(content)
    return list(outputs)


def main():
    parser = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--originals", type=Path, default=ORIGINALS)
    parser.add_argument("--force", action="store_true", help="convert every image again")
    args = parser.parse_args()
    if not args.originals.is_dir():
        sys.exit(f"Folder not found {args.originals}")

    sources = [(p, folder.name == "backgrounds")
               for folder in (args.originals, args.originals / "backgrounds") if folder.is_dir()
               for p in sorted(folder.iterdir()) if p.suffix.lower() in EXTENSIONS]
    seen = {}
    for path, _ in sources:
        other = seen.setdefault(path.stem.lower(), path)
        if other != path:
            sys.exit(f"Rename one of these files, both produce the same name\n  {other}\n  {path}")

    record_file = args.originals / ".optimized.json"
    record = json.loads(record_file.read_text("utf-8")) if record_file.exists() else {}
    jobs = []
    for path, background in sources:
        key = path.relative_to(args.originals).as_posix()
        digest = hashlib.sha256(path.read_bytes()).hexdigest()
        done = record.get(key, {})
        current = (done.get("sha256") == digest and done.get("settings") == SETTINGS
                   and all((IMAGES / f).exists() for f in done["files"]))
        if args.force or not current:
            jobs.append((key, digest, path, background))

    failed = 0
    workers = max(1, min(4, (os.cpu_count() or 2) - 1))
    if jobs:
        with ProcessPoolExecutor(workers) as pool:
            futures = [(job, pool.submit(convert, job[2], job[3])) for job in jobs]
            for (key, digest, path, _), future in futures:
                try:
                    files = future.result()
                except Exception as error:
                    failed += 1
                    print(f"FAILED {key} ({error})")
                    continue
                record[key] = {"sha256": digest, "settings": SETTINGS, "files": files}
                sizes = ", ".join(f"images/{f} {(IMAGES / f).stat().st_size / 1024:.0f} KB"
                                  for f in files)
                print(f"{key} {path.stat().st_size / 1024:.0f} KB -> {sizes}")
        record_file.write_text(json.dumps(record, indent=2), "utf-8")
    print(f"{len(jobs) - failed} converted, {len(sources) - len(jobs)} unchanged, {failed} failed")
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
