# Illustrated slide series on macOS

Use this route only when a contact sheet confirms a matching layout. For other carousels use the editable boxes in the main guide. Keep originals unchanged. K points to the translate-images folder. SRC contains the original numbered PNGs. Work in a fresh scratch directory.

## Extract text

Apple Vision runs locally. The script uses English and French. For other source languages, adapt a scratch copy. Inspect small previews alongside OCR to catch names, dates, credits and captions inside illustrations.

    swift "$K/scripts/ocr.swift" "$SRC"/[0-9][0-9].png > source.txt
    magick montage "$SRC"/[0-9][0-9].png -tile 4x -geometry 280x350+2+2 source.jpg

ImageMagick is optional for previews. Tesseract or direct visual transcription can replace Vision.

## Match the template

The AppKit renderer expects consecutive 1080 × 1350 PNGs starting at 01.png. It replaces the cover band from y=515 to 855 in teal. On other slides it replaces the caption panel from y=745 to the bottom in cream. Do not mask credits or graphics. It uses Avenir Next and Georgia.

Translate consistently in one pass. Keep qualifications, references and distinctions between a word and its translation. Preserve the meaning of language-specific examples. Review before rendering.

Use a separate UTF-8 array called slides.json with one row per page in order. This format is specific to the Swift renderer.

```json
[
  ["Deux idées\npour le jardin", ""],
  ["Les graines", "Conservez les graines au sec."],
  ["Les espaces", "Les espaces séparent les mots.", "LISEZCETEXEMPLE"]
]
```

The first row is the cover. Other rows contain a heading without a number and a paragraph. A third string replaces the entire top illustration with text and a heading. Only include it for a text-only graphic. Omit the field to retain artwork.

    swiftc "$K/scripts/render.swift" -o render
    ./render "$SRC" slides.json proof
    magick montage proof/*.png -tile 4x -geometry 320x400+2+2 proof.jpg

Review every slide for clipping, source remnants, accents, contrast and order. Revise any overflow in a fresh output folder. Verify PNG count and dimensions. Provide the editable JSON separately from any archive of approved PNGs.
