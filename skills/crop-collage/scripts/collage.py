# /// script
# requires-python = ">=3.10"
# dependencies = ["Pillow>=11"]
# ///
"""Pack local image regions into review sheets. All coordinates use oriented pixels."""
import argparse
import csv
import json
import re
import subprocess
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageOps

WIDTH, HEIGHT, GAP, HEADER = 1500, 1600, 6, 22
# minimum context width, minimum height, scale, columns
MODES = {"word": (600, 80, .85, 2), "glyph": (340, 96, 1.4, 2),
         "region": (0, 0, 1, 2), "margin": (0, 0, .55, 6)}


def targets(args):
    if args.find:
        pattern = re.compile(args.find, re.I)
        for file in args.inputs:
            data = subprocess.check_output(["tesseract", str(file.resolve()), "stdout",
                                            "-l", args.lang, "tsv"]).decode()
            for word in csv.DictReader(data.splitlines(), delimiter="\t", quoting=csv.QUOTE_NONE):
                if word["level"] == "5" and pattern.search(word["text"]):
                    if int(word["page_num"]) != 1:
                        raise ValueError("Split multi-page files first")
                    x, y, w, h = [int(word[k]) for k in ("left","top","width","height")]
                    yield file, [x, y, x+w, y+h], word["text"]
        return
    for manifest in args.inputs:
        for record in json.loads(manifest.read_text(encoding="utf8")):
            for item in record.get("regions", [record]):
                if item.get("skip") or not item.get("box"):
                    continue
                box = item["box"]
                if len(box) == 2:  # Rhêmes markdiff
                    src, (x, y, w, h) = box
                    path = Path(src)
                    file = path.parent / "hires" / (path.name + ".jpg")
                    box = [x, y, x+w, y+h]
                else:
                    file = Path(record["file"])
                yield (args.root or manifest.parent)/file, box, item.get("label", item.get("token", ""))


def window(start, end, size, limit):
    span = min(limit, max(end-start+16, size))
    a = max(0, min((start+end-span)//2, limit-span))
    return a, a+span


def tile(img, box, mode, number):
    w, h, scale, cols = MODES[mode]
    left, top, right, bottom = box
    if not (0 <= left < right <= img.width and 0 <= top < bottom <= img.height):
        raise ValueError(f"Outside {img.size}: {box}")
    x, r = window(left, right, w, img.width)
    y, b = window(top, bottom, h, img.height)
    width = WIDTH//cols-GAP
    factor = min(scale, width/(r-x), (HEIGHT-HEADER-GAP)/(b-y))
    size = (max(1, round((r-x)*factor)), max(1, round((b-y)*factor)))
    crop = img.crop((x,y,r,b)).convert("RGB").resize(size, Image.Resampling.LANCZOS)
    card = Image.new("RGB", (max(88, crop.width), HEADER+crop.height), "#ecf1f5")
    card.paste(crop, (0,HEADER))
    draw = ImageDraw.Draw(card)
    draw.text((4,1), f"#{number:03d}", font=ImageFont.load_default(size=15), fill="#15354b")
    if mode in ("glyph", "word"):
        # Mark the target in the header without obscuring any source pixels.
        a = round((left-x)*crop.width/(r-x))
        z = round((right-x)*crop.width/(r-x))
        draw.line((a,HEADER-2,z,HEADER-2), fill="#d94225", width=3)
    return card, [x,y,r,b]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inputs", nargs="+", type=Path)
    parser.add_argument("--root", type=Path)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--mode", choices=MODES, default="word")
    parser.add_argument("--find", help="Match individual OCR tokens by regex in image inputs")
    parser.add_argument("--lang", default="eng")
    parser.add_argument("--only", help="Comma-separated original tile numbers")
    parser.add_argument("--seen", type=Path, action="append", default=[])
    args = parser.parse_args()
    only = set(map(int,args.only.split(","))) if args.only else None
    seen = {(v["file"],tuple(v["box"]),v["mode"]) for f in args.seen
            for v in json.loads(f.read_text(encoding="utf8"))}
    jobs = {}
    for path, box, label in targets(args):
        if len(box)!=4 or not all(isinstance(n,int) for n in box):
            raise ValueError(f"Expected four integer coordinates: {box}")
        key = (str(path.resolve()),tuple(box),args.mode)
        jobs.setdefault(key, []).append(label)
    args.out.mkdir(parents=True, exist_ok=False)
    index = []
    sheet = None
    page = 0
    current = None
    def flush():
        if sheet is not None:
            sheet.crop((0,0,used,y+row)).save(args.out/f"sheet-{page:03d}.png")
    for number, (key, labels) in enumerate(jobs.items(),1):
        if key in seen or (only is not None and number not in only):
            continue
        file, box, mode = key
        if current != file:
            with Image.open(file) as src:
                if getattr(src,"n_frames",1)>1:
                    raise ValueError("Split multi-frame images before review")
                img = ImageOps.exif_transpose(src)
            current = file
        card, rect = tile(img, box, mode, number)
        if sheet is not None and x + card.width > WIDTH:
            if y+row+GAP+card.height > HEIGHT:
                flush()
                sheet = None
            else:
                x,y,row = 0,y+row+GAP,0
        if sheet is not None and y+card.height > HEIGHT:
            flush()
            sheet = None
        if sheet is None:
            page += 1
            sheet = Image.new("RGB",(WIDTH,HEIGHT),"white")
            x=y=row=used=0
        sheet.paste(card,(x,y))
        index.append(dict(id=number, file=file, box=box, mode=mode, labels=labels,
                          crop=rect, sheet=page, position=[x,y]))
        used=max(used,x+card.width)
        x+=card.width+GAP
        row=max(row,card.height)
    flush()
    (args.out/"index.json").write_text(json.dumps(index,ensure_ascii=False,indent=2),encoding="utf8")
    print(f"{len(jobs)} distinct targets, {len(index)} rendered, {page} sheets")


if __name__ == "__main__":
    main()
