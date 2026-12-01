"""Review PDF: each slide plus a yellow comment box (problem / rewrite / include) in a right margin.

Usage: python -I annotate_deck_full.py <in.pdf> <out.pdf>
Comments come from notes_full_pt.NOTES. The box is a FreeText annotation (editable in any
reader); when a comment is taller than the slide, the page grows downward (slide stays on top).
Base-14 Helvetica covers Latin-1 only, so other symbols are transliterated (ASCII_SUBS).
"""
import sys
from pathlib import Path

import fitz

sys.path.insert(0, str(Path(__file__).parent))
from notes_full_pt import NOTES, REFS  # noqa: E402

MARGIN = 430           # width (pt) of the comment column
PAD = 6
FONT_SIZES = (7, 6.5, 6.2)
ASCII_SUBS = {"→": "->", "⇒": "=>", "≈": "~", "≥": ">=", "≤": "<=", "↑↑": "sobe muito",
              "↑": "sobe", "×": "x", "−": "-", "–": "-", "—": "-", "•": "-", "’": "'"}


def latin1(text):
    """Replace characters Helvetica (WinAnsi) cannot draw; raise if any unsupported one is left."""
    for k, v in ASCII_SUBS.items():
        text = text.replace(k, v)
    text.encode("latin-1")
    return text


def layout(width, max_h, text):
    """Pick the largest font in FONT_SIZES that fits `max_h`; else the smallest. Return (fs, height)."""
    for fs in FONT_SIZES:
        r = fitz.Rect(0, 0, width - 2 * PAD, 5000)
        spare = fitz.open().new_page(width=width + 50, height=5100).insert_textbox(
            r, text, fontsize=fs, fontname="helv")
        need = r.height - spare + 2 * PAD
        if need <= max_h or fs == FONT_SIZES[-1]:
            return fs, need


def main(src, dst):
    """Write `dst`: each page of `src` with its comment box in a right-hand column."""
    doc, out = fitz.open(src), fitz.open()
    assert len(doc) == len(NOTES) == 23
    for i, page in enumerate(doc):
        w, h = page.rect.width, page.rect.height
        anchor, problem, rewrite, include = NOTES[i + 1]
        text = latin1(f"SLIDE {i + 1}\n\nPROBLEMA: {problem}\n\nCOMO REESCREVER:\n{rewrite}"
                      f"\n\nO QUE INCLUIR: {include}\n\nONDE ESTÁ NO ARTIGO: {REFS[i + 1]}")
        fs, need = layout(MARGIN - 16, h - 16, text)
        page_h = max(h, need + 16)
        new = out.new_page(width=w + MARGIN, height=page_h)
        new.show_pdf_page(fitz.Rect(0, 0, w, h), doc, i)
        new.draw_line(fitz.Point(w, 0), fitz.Point(w, page_h), color=(0.7, 0.7, 0.7), width=0.5)
        box = fitz.Rect(w + 8, 8, w + MARGIN - 8, 8 + need)
        annot = new.add_freetext_annot(box, text, fontsize=fs, fontname="helv", text_color=(0, 0, 0),
                                       fill_color=(1, 0.95, 0.55), align=fitz.TEXT_ALIGN_LEFT)
        annot.set_border(width=0.8)
        annot.set_info(title="Revisão", subject=f"Slide {i + 1}")
        annot.update()
        hits = page.search_for(anchor)
        if hits:                                   # marker: which line the comment is about
            y = (hits[0].y0 + hits[0].y1) / 2
            new.draw_line(fitz.Point(w - 14, y), fitz.Point(w - 3, y), color=(0.9, 0.6, 0), width=2)
        else:
            print(f"slide {i + 1}: anchor not found, no marker")
        if page_h > h:
            print(f"slide {i + 1}: page extended to {page_h:.0f} pt (font {fs})")
    out.save(dst, garbage=3, deflate=True)
    print(f"wrote {dst}: {len(out)} pages")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
