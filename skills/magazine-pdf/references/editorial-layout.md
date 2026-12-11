# Editorial layout and PDF export

## Draw a page map

For each page, note the reader's question, the main claim, the supporting evidence, the main visual, and the intended exit into the next page. Combine pages that make the same point. Let the cover make a specific promise the opening can fulfill.

| Page type | Use it when | Design decision |
| --- | --- | --- |
| Cover | One visual can carry the publication's premise | Shoot or crop for the masthead and title. Check the composition at thumbnail size. |
| Opening | The reader needs the premise and a reason to keep reading | Place a short lead before the navigation. A small visual can introduce a case that returns later. |
| Feature | One question deserves a close look | Make the image and main argument readable before the side notes or source line. |
| Comparison | The reader needs to see a difference | Control crop, scale, labels, and order so the difference is visible. |
| Sequence | An interaction or process changes over time | Show before, transition, and outcome only if all three matter. Include an exception when it changes the decision. |
| Closing | The reader needs to apply or revisit the material | Offer a specific judgment to try. Group links by what they help the reader do. |

## Build the visual system

- Choose headline, reading text, and captions with distinct jobs. Start from the real longest heading and body copy. For Chinese, use fonts with adequate coverage such as Noto Serif CJK SC and Noto Sans CJK SC, or the corresponding system faces. Verify font selection on the rendering machine.
- Review thumbnails as a sequence. Alternate emphasis, pace, and density using page types. Use a recurring folio, caption position, or image treatment to hold visibly different layouts together.
- Check the crop in the final frame. A source image with plenty of room around the subject can lose its scale cue in a wide crop. Add a caption when it identifies an observed detail, a source, or a teaching example.
- Distinguish what a source shows from what you infer or recommend. An annotated original schematic can teach a pattern without copying a proprietary interface.
- The supplied starter uses 205 × 270 mm portrait, physical page wrappers, local images, and explicit folios. Update the page size and wrapper together when changing trim. Lengthen the issue, shorten copy, or change the design when content crowds the footer.

## Export and check

Export static local HTML with Chromium print CSS. Keep source images local to the HTML and use working relative paths. `@page` establishes the trim while each page wrapper creates one deliberate break. Use `--expect-pages` as a guard against surprise extra or missing pages. Page count alone cannot detect cropped content.

```sh
python3 scripts/render_pdf.py /path/to/issue.html /path/to/issue.pdf --expect-pages 4
mkdir -p review
pdftoppm -r 105 -png /path/to/issue.pdf review/page
pdffonts /path/to/issue.pdf
pdftotext -layout /path/to/issue.pdf review/text.txt
```

Look at every rendered page. Check margins, captions, image contrast, graphics at reading size, folio/contents alignment, and missing or clipped glyphs. Compare extracted text against a representative phrase from each script. Inspect PDF link annotations for expected destinations when the file includes navigation or citations. Verify in a PDF viewer when available.
