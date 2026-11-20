"""Final PDF assembly: page numbers, running header, outline (bookmarks), metadata."""
import json
import os
import sys

import pymupdf

ROOT = r"C:\Works\akaedu"
MAN = json.load(open(os.path.join(ROOT, "manifest.json"), encoding="utf-8"))
ENTRIES = MAN["entries"]

GREY = (0.42, 0.45, 0.48)
LIGHT = (0.60, 0.63, 0.66)
RULE = (0.85, 0.87, 0.89)
TITLE = "Linux C 编程一站式学习"


def build(src, dst, pagenums_path):
    pagenums = {}
    if os.path.exists(pagenums_path):
        pagenums = {int(k): v for k, v in json.load(open(pagenums_path, encoding="utf-8")).items()}

    doc = pymupdf.open(src)
    n = doc.page_count
    print(f"  pages: {n}")

    toc = [[1, "封面", 1]]
    for i, e in enumerate(ENTRIES):
        page = pagenums.get(i)
        if page:
            toc.append([min(4, e["level"] + 1), e["title"], page])
    doc.set_toc(toc)
    print(f"  outline entries: {len(toc)}")

    for pno in range(n):
        if pno == 0:
            continue
        page = doc[pno]
        w, h = page.rect.width, page.rect.height
        cx = w / 2

        # bottom rule + centred page number
        page.draw_line(pymupdf.Point(cx - 32, h - 30), pymupdf.Point(cx + 32, h - 30),
                       color=RULE, width=0.6, overlay=True)
        label = str(pno + 1)
        tw = pymupdf.get_text_length(label, fontname="helv", fontsize=8.5)
        page.insert_text(pymupdf.Point(cx - tw / 2, h - 16), label,
                         fontsize=8.5, fontname="helv", color=GREY, overlay=True)

        # running head: Latin in Helvetica, CJK in the built-in CJK face
        head = "Linux C "
        page.insert_text(pymupdf.Point(45, 30), head, fontsize=7.5,
                         fontname="helv", color=LIGHT, overlay=True)
        hw = pymupdf.get_text_length(head, fontname="helv", fontsize=7.5)
        page.insert_text(pymupdf.Point(45 + hw, 30), "编程一站式学习", fontsize=7.5,
                         fontname="china-s", color=LIGHT, overlay=True)

    doc.set_metadata({
        "title": TITLE,
        "author": "宋劲杉 (北京亚嵌教育研究中心)",
        "subject": "C 语言与 Linux 系统编程教程 —— Material Design 重排版",
        "keywords": "C, Linux, 编程, 教程, akaedu",
        "creator": "Material edition",
        "producer": "PyMuPDF",
    })
    doc.save(dst, garbage=4, deflate=True, clean=True)
    doc.close()
    print("  written %s  (%.1f MB)" % (dst, os.path.getsize(dst) / 1e6))


if __name__ == "__main__":
    src = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, "passB.pdf")
    dst = sys.argv[2] if len(sys.argv) > 2 else os.path.join(ROOT, "out.pdf")
    pn = sys.argv[3] if len(sys.argv) > 3 else os.path.join(ROOT, "pagenums.json")
    build(src, dst, pn)
