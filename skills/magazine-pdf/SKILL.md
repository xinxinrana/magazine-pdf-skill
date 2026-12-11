---
name: magazine-pdf
description: Make magazine-style PDFs, editorial guides, lookbooks, and illustrated case studies from supplied material or research. Use when the user wants an article-led publication with strong typography, visual storytelling, and a finished PDF.
---

# Magazine PDF

Build a publication around a question the reader cares about. Each spread should leave the reader with a concrete observation, a useful judgment, or a reason to turn the page. Use the user's language and preserve their design references and constraints.

1. **Find the editorial angle.** Identify the reader, the judgment they should be able to make afterwards, and the material that can support it. When the scope is open, inventory the known topics, then look for overlooked stages or perspectives. For research requests, develop each direction from a specific observation, a traceable example, and the conditions under which the idea transfers.
2. **Storyboard before typesetting.** Outline what each page needs to say and what the visual can show. Make a cover, an opening that sets up the question, several features, and a closing that earns its place. A case that reappears in several chapters helps readers connect choices across pages. Label hypothetical data, generated imagery, and illustrative mockups when their status matters.
3. **Give visuals specific work.** Use a photograph for atmosphere or material evidence, a comparison for a meaningful difference, and a sequence for a change over time. Make captions explain where to look. Use content the user supplied, appropriately sourced visual material, generated imagery if available, or original diagrams suited to the argument.
4. **Design pace across pages.** Use a coherent type system and vary page density. Alternate full-width visuals, columns, comparison pages, and quieter text pages as the content calls for them. Check actual long headings, multilingual text, captions, and links at reading size. For a starter with an embedded example, copy [the HTML and its image files](assets/) into the working document folder. Adapt its art direction to the brief. Read [the layout guide](references/editorial-layout.md) when planning the page sequence or exporting.
5. **Export and inspect.** For static local HTML, run `python3 scripts/render_pdf.py DOCUMENT.html OUTPUT.pdf --expect-pages N` from the skill folder, or use an equivalent PDF renderer. The bundled exporter needs Chrome or Chromium and Poppler's `pdfinfo`. Review every rendered page at thumbnail and reading size, check that Chinese and other non-Latin text renders and extracts correctly, and verify external links and internal jumps. Re-export after fixes and deliver the finished file.

Keep tooling proportionate. Reuse a suitable source layout if one exists. Add a contents page when it helps navigation, use sources when claims need evidence, and deliver additional files only when requested.
