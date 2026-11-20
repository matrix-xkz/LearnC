"""Map every TOC entry to its printed page number.

Chrome writes a named destination for every internal anchor, so the PDF itself
tells us exactly which page each section starts on.  No text matching needed.
"""
import json
import os
import sys

import pymupdf

ROOT = r"C:\Works\akaedu"
MAN = json.load(open(os.path.join(ROOT, "manifest.json"), encoding="utf-8"))
ENTRIES = MAN["entries"]
PAGESET = {p[:-5] if p.endswith(".html") else p for p in MAN["pages"]}


def build_mapping(pdf):
    doc = pymupdf.open(pdf)
    names = doc.resolve_names()
    print(f"  named destinations: {len(names)}")

    def target_of(href):
        path, _, frag = href.partition("#")
        if path == "index.html":
            return "cover"
        slug = path[:-5]
        if frag:
            cand = f"{slug}__{frag}"
            if cand in names:
                return cand
        return f"sec-{slug}"

    mapping, unresolved = {}, []
    for i, e in enumerate(ENTRIES):
        href = e["href"]
        if not href:
            continue
        path = href.partition("#")[0]
        if not path.endswith(".html"):
            continue
        if path != "index.html" and path[:-5] not in PAGESET:
            continue
        name = target_of(href)
        rec = names.get(name)
        if rec and rec.get("page", 0) > 0:
            mapping[i] = rec["page"] + 1        # 1-based page number
        else:
            unresolved.append((i, e["title"], name))

    print(f"  mapped {len(mapping)}/{len(ENTRIES)}   unresolved {len(unresolved)}")
    for u in unresolved[:8]:
        print("     unresolved:", u)

    # sanity check: the destination page must actually contain the title
    bad = 0
    for i in list(mapping)[:40]:
        page = doc[mapping[i] - 1].get_text()
        title = ENTRIES[i]["title"]
        core = title.split(".")[-1].strip()[:8]
        if core and core not in page.replace("\xa0", " "):
            bad += 1
    print(f"  spot-check of first 40: {40 - bad}/40 contain the entry title on that page")
    doc.close()
    return mapping


if __name__ == "__main__":
    pdf = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, "passA.pdf")
    out = sys.argv[2] if len(sys.argv) > 2 else os.path.join(ROOT, "pagenums.json")
    m = build_mapping(pdf)
    json.dump(m, open(out, "w", encoding="utf-8"), indent=0)
    print("  written", out)
