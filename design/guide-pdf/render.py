"""Macht aus einer Guide-HTML-Datei ein PDF mit echten Formularfeldern und Vorschaubildern.

Aufruf (Python mit playwright und pymupdf):  python render.py seite.html [weitere.html ...]
Ergebnis neben der HTML-Datei: seite.pdf und img/seite-1.png, img/seite-2.png …

Jedes Element mit data-field wird ein Feld. data-type="multi" ist mehrzeilig, data-type="check" ein Haken.
"""
import sys
from pathlib import Path

import fitz
from playwright.sync_api import sync_playwright

AUB = (45 / 255, 19 / 255, 48 / 255)
PX2PT = 72 / 96

JS = """() => [...document.querySelectorAll('.pg')].map(pg => {
  const r0 = pg.getBoundingClientRect();
  return [...pg.querySelectorAll('[data-field]')].map(el => {
    const r = el.getBoundingClientRect();
    return {name: el.dataset.field, type: el.dataset.type || 'text', x: r.left - r0.left, y: r.top - r0.top, w: r.width, h: r.height};
  });
})"""


def render(html_path, browser):
    html_path = Path(html_path).resolve()
    page = browser.new_page()
    page.goto(html_path.as_uri(), wait_until="networkidle")
    page.evaluate("document.fonts.ready")
    fields = page.evaluate(JS)
    raw = page.pdf(prefer_css_page_size=True, print_background=True)
    page.close()

    doc = fitz.open(stream=raw, filetype="pdf")
    for pno, flist in enumerate(fields):
        if pno >= len(doc):
            break
        pg = doc[pno]
        for f in flist:
            rect = fitz.Rect(f["x"] * PX2PT, f["y"] * PX2PT, (f["x"] + f["w"]) * PX2PT, (f["y"] + f["h"]) * PX2PT)
            w = fitz.Widget()
            w.field_name = f["name"]
            w.rect = rect
            w.border_width = 0
            w.border_color = None
            w.fill_color = None
            w.text_color = AUB
            if f["type"] == "check":
                w.field_type = fitz.PDF_WIDGET_TYPE_CHECKBOX
                w.text_color = (94 / 255, 19 / 255, 40 / 255)
            else:
                w.field_type = fitz.PDF_WIDGET_TYPE_TEXT
                w.text_font = "Helv"
                w.text_fontsize = 10 if f["type"] != "multi" else 9.5
                if f["type"] == "multi":
                    w.field_flags = fitz.PDF_TX_FIELD_IS_MULTILINE
            pg.add_widget(w)
    out = html_path.with_suffix(".pdf")
    doc.metadata = {**doc.metadata, "title": "Warum ich dir folge und buche", "author": "Katharina Niesche"}
    doc.save(out, garbage=3, deflate=True)

    img = html_path.parent / "img"
    img.mkdir(exist_ok=True)
    for i, pg in enumerate(fitz.open(out)):
        pg.get_pixmap(dpi=110).save(img / f"{html_path.stem}-{i + 1}.png")
    print(out.name, len(doc), "Seiten,", sum(len(x) for x in fields), "Felder")


if __name__ == "__main__":
    with sync_playwright() as p:
        b = p.chromium.launch()
        for h in sys.argv[1:]:
            render(h, b)
        b.close()
