# /// script
# requires-python = ">=3.10"
# dependencies = ["Pillow>=11"]
# ///
"""Extract editable text boxes or render reviewed translations."""
import argparse
import csv
import io
import json
import re
import subprocess
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageOps


def load(path):
    with Image.open(path) as src:
        if getattr(src, "is_animated", False):
            raise ValueError(f"Animated image unsupported: {path.name}")
        return ImageOps.exif_transpose(src).convert("RGBA")


def extract(path, lang):
    img = load(path)
    buffer = io.BytesIO()
    img.save(buffer, "PNG")
    proc = subprocess.run(
        ["tesseract", "stdin", "stdout", "-l", lang, "tsv"],
        input=buffer.getvalue(), check=True, stdout=subprocess.PIPE,
    )
    groups = {}
    for word in csv.DictReader(proc.stdout.decode().splitlines(), delimiter="\t", quoting=csv.QUOTE_NONE):
        if word["level"] == "5" and word["text"].strip():
            groups.setdefault((word["block_num"], word["par_num"]), []).append(word)
    boxes = []
    for words in groups.values():
        x, y = zip(*[(int(w["left"]), int(w["top"])) for w in words])
        right = max(a + int(w["width"]) for a, w in zip(x, words))
        bottom = max(b + int(w["height"]) for b, w in zip(y, words))
        h = max(int(w["height"]) for w in words)
        pad = max(2, round(h * 0.16))
        rect = [max(0, min(x)-pad), max(0, min(y)-pad),
                min(img.width, right+pad), min(img.height, bottom+pad)]
        sample = img.crop(tuple(rect)).convert("RGB").resize((64, 64), Image.Resampling.NEAREST)
        bg = max(sample.getcolors(4096))[1]
        boxes.append(dict(box=rect, source=" ".join(w["text"] for w in words),
                          target=None, size=round(1.25*h), bg="#%02x%02x%02x" % bg,
                          fg="#111111" if sum(bg) > 382 else "#ffffff"))
    return dict(file=path.name, dimensions=img.size, regions=boxes)


def fit(draw, region, font_path):
    left, top, right, bottom = region["box"]
    width, height = right-left, bottom-top
    start = region["size"]
    for size in range(start, region.get("min_size", max(8, int(start*.66)))-1, -1):
        font = ImageFont.truetype(region.get("font", font_path), size)
        lines = []
        for paragraph in region["target"].split("\n"):
            line = ""
            for word in paragraph.split(" "):
                trial = (line + " " + word) if line else word
                if line and draw.textlength(trial, font=font) > width:
                    lines.append(line)
                    line = word
                else:
                    line = trial
            lines.append(line)
        text = "\n".join(lines)
        align = region.get("align", "left")
        options = dict(font=font, spacing=round(size*.23), align=align)
        x, y, r, b = draw.multiline_textbbox((0, 0), text, **options)
        if r-x <= width and b-y <= height:
            offset = {"left": 0, "center": .5, "right": 1}[align]
            return (left-x+round((width-r+x)*offset), top-y+(height-b+y)//2), text, options
    raise ValueError("Text does not fit. Widen the box or shorten: " + region["target"][:60])


def render(root, page, font):
    name = page["file"]
    if Path(name).name != name or (root/name).resolve().parent != root.resolve():
        raise ValueError("Expected a filename inside the source folder")
    img = load(root/name)
    if list(img.size) != page["dimensions"]:
        raise ValueError(f"Dimensions changed for {name}")
    draw = ImageDraw.Draw(img)
    labels = []
    for region in page["regions"]:
        if region.get("skip"):
            continue
        if not (region.get("target") or "").strip():
            raise ValueError(f"Missing translation in {name}: {region['source'][:40]}")
        l, t, r, b = region["box"]
        if not (0 <= l < r <= img.width and 0 <= t < b <= img.height):
            raise ValueError(f"Invalid box in {name}")
        draw.rectangle((l, t, r-1, b-1), fill=region["bg"])
        labels.append((*fit(draw, region, font), region["fg"]))
    for point, text, options, color in labels:
        draw.multiline_text(point, text, fill=color, **options)
    return img


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=["scan", "render"])
    parser.add_argument("source", type=Path)
    parser.add_argument("manifest", type=Path)
    parser.add_argument("--lang", default="eng")
    parser.add_argument("--out", type=Path)
    parser.add_argument("--font", default="DejaVuSans.ttf")
    args = parser.parse_args()
    root = args.source if args.source.is_dir() else args.source.parent
    if args.mode == "scan":
        files = [args.source] if args.source.is_file() else sorted(
            (p for p in root.iterdir() if p.suffix.lower() in {".jpg",".jpeg",".png",".webp"} and p.is_file()),
            key=lambda p: [int(c) if c.isdigit() else c.lower() for c in re.split(r"(\d+)", p.name)])
        if not files:
            parser.error("No images found")
        pages = [extract(p, args.lang) for p in files]
        with args.manifest.open("x", encoding="utf8") as f:
            json.dump(pages, f, ensure_ascii=False, indent=2)
    else:
        if not args.out:
            parser.error("render requires --out")
        pages = json.loads(args.manifest.read_text(encoding="utf8"))
        args.out.mkdir(parents=True, exist_ok=False)
        for page in pages:
            img = render(root, page, args.font)
            with (args.out / (Path(page["file"]).stem + ".png")).open("xb") as f:
                img.save(f, "PNG")


if __name__ == "__main__":
    main()
