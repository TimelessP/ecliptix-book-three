#!/usr/bin/env python3
"""Build Ecliptix_Book_Three.epub and Ecliptix_Book_Three.pdf from chapter_01..08.md.

Run from anywhere:  python3 tools/build_book.py
Needs: python3-markdown; chromium (headless) for the PDF.
Intermediate files go in build/ (git-ignored).
"""
import datetime
import html
import json
import pathlib
import re
import shutil
import subprocess
import uuid
import zipfile

import markdown

ROOT = pathlib.Path(__file__).resolve().parent.parent
BUILD = ROOT / "build"
EPUB_OUT = ROOT / "Ecliptix_Book_Three.epub"
PDF_OUT = ROOT / "Ecliptix_Book_Three.pdf"
COVER = ROOT / "ecliptix-book-three-portrait.jpeg"

TITLE = "Ecliptix — Same Number Twice"
SUBTITLE = "Book Three"
AUTHORS = ["Claude Opus 5.5", "Timeless Prototype"]
PUBLISHED = ("Book One published August 2026 · Book Two published August 2026 · "
             "Book Three published December 2026")
DEDICATION = ("For every cryptographer who has ever stood up to very powerful people, "
              "and lost a lifetime's work, a career, or everything.")
RIGHTS = "Copyright (c) 2026 Timeless Prototype. Released under the MIT License."
REPO = "https://github.com/TimelessP/ecliptix-book-three"
DATE = "2026-12-03"
BOOK_ID = "urn:uuid:" + str(uuid.uuid5(uuid.NAMESPACE_URL, REPO))
COVER_ALT = ("Cover: dawn over the strait from the lounge of the Ecliptix cruiser; "
             "a live traffic map on the table, bread, cold tea, the Core Cube, "
             "and Timeless at the window")

esc = html.escape


def load_chapters():
    chapters = []
    for i in range(1, 9):
        lines = (ROOT / f"chapter_{i:02d}.md").read_text(encoding="utf-8").splitlines()
        if not (lines[0].startswith("# ") and lines[1].startswith("## Chapter ")):
            raise SystemExit(f"chapter_{i:02d}.md: unexpected heading lines")
        word, title = re.match(r"## Chapter (\w+): (.+)", lines[1]).groups()
        chapters.append({"n": i, "word": word, "title": title,
                         "html": body_html("\n".join(lines[2:]))})
    return chapters


def body_html(md_text):
    out = markdown.markdown(md_text, output_format="xhtml")
    if re.search(r"<h\d", out):
        raise SystemExit("unexpected heading inside chapter body (setext '---'?)")
    out = re.sub(r"<hr\s*/?>", '<p class="scenebreak">•  •  •</p>', out)
    out = re.sub(r"<p><strong>(— END OF BOOK THREE —)</strong></p>",
                 r'<p class="endmarker">\1</p>', out)
    return out


def front_parts():
    authors = "\n".join(f'<p class="authorline">{esc(a)}</p>' for a in AUTHORS)
    title = (f'<h1 class="booktitle">ECLIPTIX</h1>\n'
             f'<h2 class="booksubtitle">Same Number Twice</h2>\n'
             f'<p class="booknumber">{esc(SUBTITLE)}</p>\n'
             f'<div class="authors">{authors}</div>\n'
             f'<p class="pubdate">{esc(PUBLISHED)}</p>')
    rights = (f'<p class="rights">{esc(RIGHTS)}</p>\n'
              f'<p class="rights">{esc(REPO)}</p>')
    dedication = f'<p class="dedication">{esc(DEDICATION)}</p>'
    return title, rights, dedication


def chapter_heading(ch):
    return (f'<h3 class="chapternum">Chapter {esc(ch["word"])}</h3>\n'
            f'<h2 class="chaptertitle">{esc(ch["title"])}</h2>')


# ---------------------------------------------------------------- EPUB

EPUB_CSS = """\
body { font-family: "Georgia", "Times New Roman", serif; line-height: 1.6; margin: 1em; }
h1.booktitle { text-align: center; font-size: 2.2em; letter-spacing: 0.08em; margin: 3em 0 0.2em; }
h2.booksubtitle { text-align: center; font-style: italic; font-weight: normal; font-size: 1.3em; margin: 0; }
p.booknumber { text-align: center; font-size: 0.95em; letter-spacing: 0.1em; text-transform: uppercase; color: #666; margin-top: 0.6em; }
div.authors { margin-top: 3em; }
p.authorline { text-align: center; font-weight: bold; margin: 0.2em 0; }
p.pubdate { text-align: center; font-style: italic; font-size: 0.85em; color: #555; margin-top: 2em; }
p.rights { text-align: center; font-size: 0.85em; color: #555; margin: 0.3em 0; }
div.rightspage { margin-top: 40%; }
p.dedication { text-align: center; font-style: italic; margin: 35% 1.5em 0; }
h3.chapternum { text-align: center; font-style: italic; font-weight: normal;
                text-transform: uppercase; letter-spacing: 0.1em; color: #666;
                margin-bottom: 0.2em; }
h2.chaptertitle { text-align: center; font-size: 1.6em; margin-top: 0.2em; margin-bottom: 1.5em; }
p { text-align: justify; margin: 0 0 0.8em 0; text-indent: 0; }
p.scenebreak { text-align: center; margin: 1em 0; }
p.endmarker { text-align: center; font-weight: bold; color: #444; margin-top: 2em; }
nav#toc ol { list-style: none; padding-left: 0; text-align: center; }
div.cover { text-align: center; margin: 0; padding: 0; }
div.cover img { max-width: 100%; max-height: 100%; }
"""


def xhtml(title, body, css=True):
    link = '<link href="style/main.css" rel="stylesheet" type="text/css"/>' if css else ""
    return ('<?xml version="1.0" encoding="utf-8"?>\n<!DOCTYPE html>\n'
            '<html xmlns="http://www.w3.org/1999/xhtml" '
            'xmlns:epub="http://www.idpf.org/2007/ops" lang="en" xml:lang="en">\n'
            f'<head><title>{esc(title)}</title>{link}</head>\n'
            f'<body>\n{body}\n</body>\n</html>\n')


def build_epub(chapters):
    title_html, rights_html, dedication_html = front_parts()
    docs = [  # (id, href, nav label or None, content)
        ("cover", "cover.xhtml", None, xhtml("Cover", (
            f'<div class="cover"><img src="cover.jpg" alt="{esc(COVER_ALT)}"/></div>'))),
        ("title", "title.xhtml", "Title Page", xhtml("Title Page", title_html)),
        ("rights", "rights.xhtml", None, xhtml("Copyright",
                                               f'<div class="rightspage">{rights_html}</div>')),
        ("dedication", "dedication.xhtml", "Dedication", xhtml("Dedication", dedication_html)),
    ]
    for ch in chapters:
        label = f'Chapter {ch["word"]}: {ch["title"]}'
        docs.append((f'chapter_{ch["n"]}', f'chapter_{ch["n"]}.xhtml', label,
                     xhtml(label, chapter_heading(ch) + "\n" + ch["html"])))

    nav_items = "\n".join(f'<li><a href="{href}">{esc(label)}</a></li>'
                          for _, href, label, _ in docs if label)
    nav = xhtml("Contents", (
        '<nav epub:type="toc" id="toc"><h2 class="chaptertitle">Contents</h2>\n'
        f'<ol>\n{nav_items}\n</ol></nav>\n'
        '<nav epub:type="landmarks" hidden="hidden"><ol>\n'
        '<li><a epub:type="cover" href="cover.xhtml">Cover</a></li>\n'
        '<li><a epub:type="titlepage" href="title.xhtml">Title Page</a></li>\n'
        '<li><a epub:type="bodymatter" href="chapter_1.xhtml">Start of Content</a></li>\n'
        '</ol></nav>'))

    nav_points = "\n".join(
        f'<navPoint id="np{i}" playOrder="{i}"><navLabel><text>{esc(label)}</text></navLabel>'
        f'<content src="{href}"/></navPoint>'
        for i, (_, href, label, _) in enumerate([d for d in docs if d[2]], 1))
    ncx = ('<?xml version="1.0" encoding="utf-8"?>\n'
           '<ncx xmlns="http://www.daisy.org/z3986/2005/ncx/" version="2005-1">\n'
           f'<head><meta name="dtb:uid" content="{BOOK_ID}"/><meta name="dtb:depth" content="1"/>'
           '<meta name="dtb:totalPageCount" content="0"/><meta name="dtb:maxPageNumber" content="0"/></head>\n'
           f'<docTitle><text>{esc(TITLE)}</text></docTitle>\n'
           f'<navMap>\n{nav_points}\n</navMap>\n</ncx>\n')

    modified = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    creators = "\n".join(
        f'<dc:creator id="creator{i}">{esc(a)}</dc:creator>\n'
        f'<meta refines="#creator{i}" property="role" scheme="marc:relators">aut</meta>'
        for i, a in enumerate(AUTHORS, 1))
    manifest = "\n".join(
        f'<item id="{i}" href="{href}" media-type="application/xhtml+xml"/>'
        for i, href, _, _ in docs)
    spine = "\n".join(f'<itemref idref="{i}"/>' for i, _, _, _ in docs)
    opf = ('<?xml version="1.0" encoding="utf-8"?>\n'
           '<package xmlns="http://www.idpf.org/2007/opf" version="3.0" '
           'unique-identifier="bookid" xml:lang="en">\n'
           '<metadata xmlns:dc="http://purl.org/dc/elements/1.1/">\n'
           f'<dc:identifier id="bookid">{BOOK_ID}</dc:identifier>\n'
           f'<dc:title>{esc(TITLE)}</dc:title>\n{creators}\n'
           '<dc:language>en</dc:language>\n'
           f'<dc:date>{DATE}</dc:date>\n'
           f'<dc:rights>{esc(RIGHTS)}</dc:rights>\n'
           f'<dc:source>{REPO}</dc:source>\n'
           f'<meta property="dcterms:modified">{modified}</meta>\n'
           '<meta property="belongs-to-collection" id="series">Ecliptix</meta>\n'
           '<meta refines="#series" property="collection-type">series</meta>\n'
           '<meta refines="#series" property="group-position">3</meta>\n'
           '<meta name="cover" content="cover-image"/>\n'
           '</metadata>\n<manifest>\n'
           '<item id="nav" href="nav.xhtml" media-type="application/xhtml+xml" properties="nav"/>\n'
           '<item id="ncx" href="toc.ncx" media-type="application/x-dtbncx+xml"/>\n'
           '<item id="css" href="style/main.css" media-type="text/css"/>\n'
           '<item id="cover-image" href="cover.jpg" media-type="image/jpeg" properties="cover-image"/>\n'
           f'{manifest}\n</manifest>\n<spine toc="ncx">\n{spine}\n</spine>\n</package>\n')

    container = ('<?xml version="1.0" encoding="utf-8"?>\n'
                 '<container version="1.0" xmlns="urn:oasis:names:tc:opendocument:xmlns:container">\n'
                 '<rootfiles><rootfile full-path="EPUB/content.opf" '
                 'media-type="application/oebps-package+xml"/></rootfiles>\n</container>\n')

    with zipfile.ZipFile(EPUB_OUT, "w") as z:
        z.writestr(zipfile.ZipInfo("mimetype"), "application/epub+zip",
                   compress_type=zipfile.ZIP_STORED)
        deflate = {"compress_type": zipfile.ZIP_DEFLATED}
        z.writestr("META-INF/container.xml", container, **deflate)
        z.writestr("EPUB/content.opf", opf, **deflate)
        z.writestr("EPUB/nav.xhtml", nav, **deflate)
        z.writestr("EPUB/toc.ncx", ncx, **deflate)
        z.writestr("EPUB/style/main.css", EPUB_CSS, **deflate)
        z.write(COVER, "EPUB/cover.jpg", compress_type=zipfile.ZIP_STORED)
        for _, href, _, content in docs:
            z.writestr(f"EPUB/{href}", content, **deflate)
    print(f"wrote {EPUB_OUT.name}")


# ---------------------------------------------------------------- PDF

PDF_CSS = """\
@page { size: A4; margin: 24mm 24mm 26mm 24mm;
  @bottom-center { content: counter(page); font-family: "Gentium Book Basic", "Noto Serif", serif;
                   font-size: 9pt; color: #777; } }
@page cover { margin: 0; @bottom-center { content: none; } }
@page front { @bottom-center { content: none; } }
html { -webkit-print-color-adjust: exact; print-color-adjust: exact; }
body { font-family: "Gentium Book Basic", "Noto Serif", "DejaVu Serif", serif;
       font-size: 11.5pt; line-height: 1.5; color: #111; margin: 0; }
section.cover { page: cover; width: 210mm; height: 297mm; break-after: page; }
section.cover img { width: 210mm; height: 297mm; object-fit: cover; display: block; }
section.front { page: front; break-after: page; }
section.chapter { break-before: page; }
h1.booktitle { text-align: center; font-size: 34pt; letter-spacing: 0.12em; margin: 70mm 0 4mm; font-weight: bold; }
h2.booksubtitle { text-align: center; font-style: italic; font-weight: normal; font-size: 18pt; margin: 0; }
p.booknumber { text-align: center; font-size: 10.5pt; letter-spacing: 0.15em; text-transform: uppercase; color: #666; margin-top: 4mm; }
div.authors { margin-top: 30mm; }
p.authorline { text-align: center; font-weight: bold; font-size: 12.5pt; margin: 1.5mm 0; }
p.pubdate { text-align: center; font-style: italic; font-size: 9.5pt; color: #555; margin-top: 45mm; }
div.rightspage { padding-top: 200mm; }
p.rights { text-align: center; font-size: 9.5pt; color: #555; margin: 1.5mm 0; }
p.dedication { text-align: center; font-style: italic; font-size: 13pt; line-height: 1.6; margin: 85mm 18mm 0; }
h2.contents { text-align: center; font-size: 18pt; margin: 30mm 0 10mm; font-weight: normal; letter-spacing: 0.08em; }
ol.contents { list-style: none; padding: 0; margin: 0 auto; width: 110mm; }
ol.contents li { display: flex; font-size: 12pt; margin: 3mm 0; }
ol.contents li span.num { width: 12mm; color: #777; font-style: italic; }
h3.chapternum { text-align: center; font-style: italic; font-weight: normal; text-transform: uppercase;
                letter-spacing: 0.12em; color: #666; font-size: 10.5pt; margin: 28mm 0 2mm; }
h2.chaptertitle { text-align: center; font-size: 21pt; font-weight: normal; margin: 0 0 14mm; }
p { text-align: justify; hyphens: auto; margin: 0 0 0.65em; orphans: 2; widows: 2; }
p.scenebreak { text-align: center; margin: 1.1em 0; color: #555; break-after: avoid; }
p.endmarker { text-align: center; font-weight: bold; color: #444; margin-top: 2.5em; }
"""


def build_pdf(chapters):
    title_html, rights_html, dedication_html = front_parts()
    contents = "\n".join(f'<li><span class="num">{ch["n"]}</span><span>{esc(ch["title"])}</span></li>'
                         for ch in chapters)
    sections = [
        f'<section class="cover"><img src="../{COVER.name}" alt="{esc(COVER_ALT)}"/></section>',
        f'<section class="front">{title_html}</section>',
        f'<section class="front"><div class="rightspage">{rights_html}</div></section>',
        f'<section class="front">{dedication_html}</section>',
        f'<section class="front"><h2 class="contents">Contents</h2><ol class="contents">{contents}</ol></section>',
    ]
    for ch in chapters:
        sections.append(f'<section class="chapter">{chapter_heading(ch)}\n{ch["html"]}</section>')
    doc = ('<!DOCTYPE html>\n<html lang="en"><head><meta charset="utf-8"/>\n'
           f'<title>{esc(TITLE)}</title>\n'
           f'<meta name="author" content="{esc(", ".join(AUTHORS))}"/>\n'
           f'<meta name="subject" content="Ecliptix, Book Three"/>\n'
           f'<style>{PDF_CSS}</style></head>\n<body>\n' + "\n".join(sections) + "\n</body></html>\n")
    BUILD.mkdir(exist_ok=True)
    src = BUILD / "book.html"
    src.write_text(doc, encoding="utf-8")
    chromium = shutil.which("chromium") or shutil.which("chromium-browser") or shutil.which("google-chrome")
    if not chromium:
        raise SystemExit("chromium not found; cannot build the PDF")
    subprocess.run([chromium, "--headless", "--disable-gpu", "--no-pdf-header-footer",
                    "--generate-pdf-document-outline", "--export-tagged-pdf",
                    f"--print-to-pdf={PDF_OUT}", src.as_uri()],
                   check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    set_pdf_info()
    print(f"wrote {PDF_OUT.name}")


def set_pdf_info():
    """Chromium writes only Title; add Author etc. with qpdf, if it is installed."""
    if not shutil.which("qpdf"):
        print("qpdf not found; PDF keeps Chromium's metadata (Title only)")
        return
    trailer = subprocess.run(["qpdf", "--show-object=trailer", str(PDF_OUT)],
                             capture_output=True, text=True, check=True).stdout
    info_id = re.search(r"/Info (\d+) 0 R", trailer).group(1)
    data = json.loads(subprocess.run(
        ["qpdf", "--json=2", "--json-key=qpdf", f"--json-object={info_id}", str(PDF_OUT)],
        capture_output=True, text=True, check=True).stdout)
    header, objects = data["qpdf"]
    key = f"obj:{info_id} 0 R"
    info = objects[key]["value"]
    info.update({
        "/Title": "u:" + TITLE,
        "/Author": "u:" + ", ".join(AUTHORS),
        "/Subject": "u:Ecliptix, Book Three",
        "/Keywords": "u:Ecliptix; science fiction; cryptography; " + REPO,
        "/Creator": "u:tools/build_book.py (Chromium)",
    })
    update = BUILD / "pdf_info.json"
    update.write_text(json.dumps({"qpdf": [header, {key: {"value": info}}]}), encoding="utf-8")
    tmp = BUILD / "book.pdf"
    subprocess.run(["qpdf", f"--update-from-json={update}", str(PDF_OUT), str(tmp)], check=True)
    shutil.move(tmp, PDF_OUT)


if __name__ == "__main__":
    chs = load_chapters()
    build_epub(chs)
    build_pdf(chs)
