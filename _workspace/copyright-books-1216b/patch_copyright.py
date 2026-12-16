"""Replace the old foot line in books/pitch-games.pdf and books/rhythm-activities-games.pdf
with her 16 Dec 00:10 line (claude/decision-copyright-line-2026-12-16.md).
Only the old words are removed (redaction: text only, no images or line art touched);
the new line is written in the same font (Atkinson Hyperlegible Regular), size and colour,
right-aligned on the old block's right edge, on the baseline of the block's last line."""
import sys, pymupdf
OLD_A = "Free for personal and classroom use. Share the link, not the file."
OLD_B = "© Piano Butler"
NEW = "© 2026 Piano Butler. All rights reserved."
FONT, ZERO = sys.argv[1], sys.argv[2]; src, dst = sys.argv[3], sys.argv[4]
font = pymupdf.Font(fontfile=FONT); zfont = pymupdf.Font(fontfile=ZERO)
# Atkinson's zero is slashed ("2\u00d826"); the zero comes from Figtree, as on the diaries and the weekly sheet (88fec4c, fonts-zero/)
PARTS = [("AtkR", font, "\u00a9 2"), ("Zero", zfont, "0"), ("AtkR", font, "26 Piano Butler. All rights reserved.")]
assert "".join(p[2] for p in PARTS) == NEW
doc = pymupdf.open(src); log = []
for pno, page in enumerate(doc):
    spans = [s for b in page.get_text("dict")["blocks"] for l in b.get("lines", []) for s in l["spans"]
             if s["text"].startswith(OLD_A) or s["text"] == OLD_B]
    if not spans:
        continue
    assert len(spans) in (1, 2), (pno, spans)
    size, color = spans[0]["size"], spans[0]["color"]
    assert all(abs(s["size"] - size) < .01 and s["color"] == color for s in spans)
    right = max(s["bbox"][2] for s in spans)
    base = max(s["origin"][1] for s in spans)
    joined = " ".join(s["text"] for s in spans)
    assert joined == OLD_A + " " + OLD_B, (pno, joined)
    for s in spans:
        page.add_redact_annot(pymupdf.Rect(s["bbox"]), fill=None)
    page.apply_redactions(images=pymupdf.PDF_REDACT_IMAGE_NONE,
                          graphics=pymupdf.PDF_REDACT_LINE_ART_NONE,
                          text=pymupdf.PDF_REDACT_TEXT_REMOVE)
    w = sum(f.text_length(t, fontsize=size) for _, f, t in PARTS)
    rgb = tuple(((color >> k) & 255) / 255 for k in (16, 8, 0))
    page.insert_font(fontname="AtkR", fontfile=FONT); page.insert_font(fontname="Zero", fontfile=ZERO)
    x = right - w
    for fn, f, t in PARTS:
        page.insert_text((x, base), t, fontname=fn, fontsize=size, color=rgb)
        x += f.text_length(t, fontsize=size)
    log.append((pno + 1, len(spans), round(right, 1), round(base, 2), round(w, 1)))
doc.subset_fonts()  # embed only the glyphs used
doc.save(dst, garbage=3, deflate=True)
for l in log: print("page %d: %d span(s) out, new line right edge %.1f baseline %.2f width %.1f" % l)
print(dst, len(log), "pages changed")
