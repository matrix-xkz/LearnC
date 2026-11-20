"""Rebuild the crawled DocBook site as one Material-Design-styled HTML document.

Usage:
    python build.py [pagenums.json]

pagenums.json maps TOC entry index -> printed page number (second render pass).
"""
import collections
import json
import os
import re
import shutil
import sys

from lxml import etree, html as LH

ROOT = r"C:\Works\akaedu"
RAW = os.path.join(ROOT, "raw")
ASSETS = os.path.join(ROOT, "assets")
BUILD = os.path.join(ROOT, "build")
WEB_OUT = r"C:\Works\LinuxC-一站式学习\网页版"


def parse_html(s):
    return LH.fromstring(s.encode("utf-8") if isinstance(s, str) else s)


def escape(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


manifest = json.load(open(os.path.join(ROOT, "manifest.json"), encoding="utf-8"))
ENTRIES = manifest["entries"]
PAGESET = {p[:-5] if p.endswith(".html") else p for p in manifest["pages"]}

WEB = "--web" in sys.argv
_cli = [a for a in sys.argv[1:] if not a.startswith("--")]

pagenums = {}
if _cli and os.path.exists(_cli[0]):
    pagenums = {int(k): v for k, v in json.load(open(_cli[0], encoding="utf-8")).items()}

def read_text(name):
    """Read a source file, dropping any BOM (a leading U+FEFF inside <style>
    makes Chrome drop the first rule)."""
    with open(os.path.join(ROOT, name), encoding="utf-8-sig") as f:
        return f.read().lstrip("\ufeff")


CSS = read_text("style.css")
WEB_JS = ""
if WEB:
    CSS += "\n" + read_text("web.css")
    WEB_JS = read_text("web.js")

HEADING_TAGS = {"h1", "h2", "h3", "h4", "h5", "h6"}
_links_out = []


# --------------------------------------------------------------------------- parsing
def load_content(slug):
    d = parse_html(open(os.path.join(RAW, slug + ".html"), encoding="utf-8").read())
    body = d.find("body")
    for el in list(body):
        if not isinstance(el.tag, str):
            body.remove(el)
            continue
        cls = (el.get("class") or "").split()
        if cls and cls[0] in ("navheader", "navfooter"):
            body.remove(el)
    kids = [e for e in body if isinstance(e.tag, str) and e.tag == "div"]
    if not kids:
        return None
    content = kids[0]
    for t in [e for e in content.iter("div") if "toc" in (e.get("class") or "").split()]:
        if t.getparent() is not None:
            t.getparent().remove(t)
    return content


def prefix_ids(content, slug):
    pre = slug + "__"
    out = set()
    for el in content.iter():
        if not isinstance(el.tag, str):
            continue
        i = el.get("id")
        if i:
            el.set("id", pre + i)
            out.add(pre + i)
    return out


def retag_headings(content, entry_level):
    for h in list(content.iter()):
        if not isinstance(h.tag, str) or h.tag not in HEADING_TAGS:
            continue
        cls = (h.get("class") or "").split()
        if "title" not in cls:
            continue
        orig = int(h.tag[1])
        new = max(1, min(6, entry_level + 1 + max(0, orig - 2)))
        h.tag = f"h{new}"
        h.set("class", " ".join(["title", f"level{new}"] + [c for c in cls if c != "title"]))
        for anc in h.iterancestors("div"):
            if "titlepage" in (anc.get("class") or "").split():
                anc.set("class", "tp")
                break


def rewrite_hrefs(content, slug, all_ids):
    for a in content.iter("a"):
        href = a.get("href")
        if not href:
            continue
        if href.startswith("#"):
            tgt = f"{slug}__{href[1:]}"
            a.set("href", f"#{tgt}" if tgt in all_ids else f"#sec-{slug}")
        elif href.startswith(("http://", "https://", "mailto:", "ftp:")):
            _links_out.append((slug, href, "external"))
        else:
            path, _, frag = href.partition("#")
            if not path.endswith(".html"):
                _links_out.append((slug, href, "other"))
                continue
            target = path[:-5]
            if target == "index":
                a.set("href", "#cover")
            elif target in PAGESET:
                if frag:
                    tgt = f"{target}__{frag}"
                    a.set("href", f"#{tgt}" if tgt in all_ids else f"#sec-{target}")
                else:
                    a.set("href", f"#sec-{target}")
            else:
                _links_out.append((slug, href, "missing-page"))
                del a.attrib["href"]


# --------------------------------------------------------------------------- phase 1
part_members = collections.defaultdict(list)
cur_part = None
for e in ENTRIES:
    if e["kind"] == "part":
        cur_part = e["href"]
    elif e["kind"] == "chapter" and cur_part:
        part_members[cur_part].append(e["title"])

emitted, sections, all_ids, warn = set(), [], set(), []

for idx, e in enumerate(ENTRIES):
    href = e["href"]
    if not href:
        continue
    path = href.partition("#")[0]
    if not path.endswith(".html") or path == "index.html":
        continue
    slug = path[:-5]
    if slug in emitted or slug not in PAGESET:
        continue
    emitted.add(slug)

    content = load_content(slug)
    if content is None:
        warn.append(f"empty:{slug}")
        continue
    ids = prefix_ids(content, slug)
    retag_headings(content, e["level"])
    all_ids |= ids
    sections.append({"slug": slug, "entry": e, "content": content, "index": idx})

print(f"loaded {len(sections)} sections, {len(all_ids)} anchors")

# --------------------------------------------------------------------------- phase 2
for s in sections:
    rewrite_hrefs(s["content"], s["slug"], all_ids)


def valid_target(slug, frag):
    if not frag:
        return f"#sec-{slug}"
    tgt = f"{slug}__{frag}"
    return f"#{tgt}" if tgt in all_ids else f"#sec-{slug}"


# --------------------------------------------------------------------------- web shell pieces
TWISTY_SVG = ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" '
              'stroke-linecap="round" stroke-linejoin="round"><polyline points="9 6 15 12 9 18"/></svg>')
BADGE = {"part": "PART", "appendix": "APP"}


def build_tree_nodes():
    nodes, stack = [], []
    for e in ENTRIES:
        href = e["href"]
        if not href:
            continue
        path, _, frag = href.partition("#")
        if not path.endswith(".html"):
            continue
        if path != "index.html" and path[:-5] not in PAGESET:
            continue
        target = "#cover" if path == "index.html" else valid_target(path[:-5], frag)
        node = {"title": e["title"], "kind": e["kind"], "target": target,
                "level": e["level"], "children": []}
        while stack and stack[-1]["level"] >= node["level"]:
            stack.pop()
        (stack[-1]["children"] if stack else nodes).append(node)
        stack.append(node)
    return nodes


def render_tree(nodes):
    parts = ['<ul class="tree-list">']
    for n in nodes:
        kids = n["children"]
        badge = BADGE.get(n["kind"], "")
        badge_html = f'<span class="badge">{badge}</span>' if badge else ""
        cls = "node part-node" if n["kind"] == "part" else "node"
        parts.append(f'<li class="{cls}">')
        if kids:
            parts.append(f'<button class="twisty" aria-expanded="true" aria-label="展开或收起">'
                         f'{TWISTY_SVG}</button>')
        else:
            parts.append('<span class="twisty-spacer"></span>')
        parts.append(f'<a class="link" href="{n["target"]}">{badge_html}{escape(n["title"])}</a>')
        if kids:
            parts.append("".join(render_tree(kids)))
        parts.append("</li>")
    parts.append("</ul>")
    return parts


TOPBAR = """<header class="topbar">
  <button class="menu-btn" id="menuBtn" aria-label="打开目录">
    <svg viewBox="0 0 24 24" fill="currentColor"><path d="M3 6h18v2H3zM3 11h18v2H3zM3 16h18v2H3z"/></svg>
  </button>
  <div class="brand">Linux C <span class="lite">编程一站式学习</span></div>
  <div class="crumb" id="crumb"></div>
  <button class="tool theme-btn" id="themeBtn" aria-label="切换深色 / 浅色模式" title="深色 / 浅色">
    <svg class="ic-moon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"
         stroke-linecap="round" stroke-linejoin="round">
      <path d="M21 12.8A8.5 8.5 0 1111.2 3a6.6 6.6 0 009.8 9.8z"/></svg>
    <svg class="ic-sun" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"
         stroke-linecap="round" stroke-linejoin="round">
      <circle cx="12" cy="12" r="4.2"/>
      <path d="M12 2.4v2.2M12 19.4v2.2M2.4 12h2.2M19.4 12h2.2M5.1 5.1l1.6 1.6M17.3 17.3l1.6 1.6M18.9 5.1l-1.6 1.6M6.7 17.3l-1.6 1.6"/></svg>
  </button>
  <a class="tool" href="../Linux-C编程一站式学习.pdf" title="打开 PDF 版">PDF</a>
</header>
<div id="progress"></div>"""

THEME_BOOT = """<script>
(function(){try{
  var t = localStorage.getItem('lc-theme');
  if (t !== 'light' && t !== 'dark') {
    t = window.matchMedia && window.matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : 'light';
  }
  document.documentElement.dataset.theme = t;
}catch(e){}})();
</script>"""

SIDEBAR_HEAD = """<div class="side-head">
  <div class="side-title"><span>目录</span>
    <div class="tools"><button id="expandAll">全部展开</button><button id="collapseAll">全部收起</button></div>
    <button class="drawer-close" id="drawerClose" aria-label="关闭目录">
      <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2"
           stroke-linecap="round"><path d="M6 6l12 12M18 6L6 18"/></svg>
    </button>
  </div>
  <div class="side-search">
    <svg class="ico" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"
         stroke-linecap="round"><circle cx="11" cy="11" r="7"/><path d="M20 20l-3.5-3.5"/></svg>
    <input id="filter" type="search" placeholder="搜索章节…" autocomplete="off" spellcheck="false">
    <kbd>/</kbd>
  </div>
</div>"""

TO_TOP = """<button id="toTop" aria-label="回到顶部">
  <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4"
       stroke-linecap="round" stroke-linejoin="round"><path d="M12 19V5M5 12l7-7 7 7"/></svg>
</button>"""


# --------------------------------------------------------------------------- phase 3
KIND_LABEL = {"part": "PART", "appendix": "APP"}

out = ['<!DOCTYPE html>\n<html lang="zh-CN"><head><meta charset="utf-8">']
if WEB:
    out.append('<meta name="viewport" content="width=device-width, initial-scale=1">')
    out.append('<meta name="theme-color" content="#1565C0">')
out.append("<title>Linux C 编程一站式学习</title>")
out.append(f"<style>{CSS}</style>")
if WEB:
    out.append(THEME_BOOT)
out.append("</head><body>")

n_tree = 0
if WEB:
    tree_nodes = build_tree_nodes()
    n_tree = len(re.findall(r'class="link"', "".join(render_tree(tree_nodes))))
    out.append(TOPBAR)
    out.append('<div class="shell">')
    out.append('<aside class="sidebar" id="sidebar">' + SIDEBAR_HEAD +
               '<div class="tree-scroll" id="treeScroll">' +
               "".join(render_tree(tree_nodes)) + '</div></aside>')
    out.append('<div class="scrim" id="scrim"></div>')
    out.append('<main class="main"><div class="content" id="content">')
    print("sidebar entries:", n_tree)

out.append("""
<section class="cover" id="cover">
  <div class="cover-hero">
    <div class="cover-kicker">Linux &middot; C Programming</div>
    <h1 class="cover-title">Linux C<br>编程一站式学习</h1>
    <div class="cover-rule"></div>
    <div class="cover-sub">从 C 语言入门到 Linux 系统编程的完整教程</div>
  </div>
  <div class="cover-card">
    <div class="cover-meta">
      <div><div class="k">Author</div><div class="v">宋劲杉</div></div>
      <div><div class="k">Organization</div><div class="v">北京亚嵌教育研究中心</div></div>
      <div><div class="k">Released</div><div class="v">2009.6.23</div></div>
    </div>
    <table class="rev">
      <thead><tr><th style="width:24%">修订</th><th style="width:20%">日期</th><th>说明</th></tr></thead>
      <tbody>
        <tr><td>修订 0.6</td><td>2009.2.27</td>
            <td>添加了GFDL许可证，正式网络发布。第三部分还很粗糙，错误也有不少，有待改进。
                第一部分和第二部分已经比较成熟，第二部分还差三章没写。</td></tr>
        <tr><td>修订 0.7</td><td>2009.4.24</td>
            <td>全书的章节基本完成，但有些章节还很不完善。</td></tr>
      </tbody>
    </table>
    <div class="cover-note">
      版权 &copy; 2008, 2009 宋劲杉, 北京亚嵌教育研究中心。<br>
      Permission is granted to copy, distribute and/or modify this document under the terms of the
      GNU Free Documentation License, Version 1.3 or any later version published by the Free Software
      Foundation; with the Invariant Sections being 前言, with no Front-Cover Texts, and with no
      Back-Cover Texts. 许可证全文见附录 B。<br>
      原文发布于 <b>https://akaedu.github.io/book/</b>；本版本为重新排版的可检索 PDF。
    </div>
  </div>
  <div class="cover-foot">
    <span>LINUX C 编程一站式学习</span>
    <span>MATERIAL EDITION &middot; akaedu.github.io/book</span>
  </div>
</section>
""")

if not WEB:
    out.append('<section class="toc-section" id="toc">')
    out.append('<div class="toc-head"><span class="bar"></span><h1>目录</h1><span class="hr"></span></div>')
    n_toc = 0
    for i, e in enumerate(ENTRIES):
        href = e["href"]
        if not href:
            continue
        path, _, frag = href.partition("#")
        if path == "index.html":
            target = "#cover"
        elif path.endswith(".html"):
            slug = path[:-5]
            if slug not in PAGESET:
                continue
            target = valid_target(slug, frag)
        else:
            continue
        num = pagenums.get(i, 0)
        label = KIND_LABEL.get(e["kind"], "")
        lab = f'<span class="kind">{label}</span>' if label else ""
        out.append(f'<div class="toc-entry lvl{e["level"]}"><a href="{target}">'
                   f'<span class="t">{lab}{escape(e["title"])}</span>'
                   f'<span class="dots"></span><span class="pg">{num if num else "&nbsp;"}</span></a></div>')
        n_toc += 1
    out.append("</section>")
    print("TOC entries:", n_toc)

for s in sections:
    slug, e = s["slug"], s["entry"]
    if e["kind"] == "part":
        members = part_members.get(e["href"], [])
        items = "".join(
            f'<li><span class="n">{k+1:02d}</span><span class="t">{escape(t)}</span></li>'
            for k, t in enumerate(members[:20]))
        out.append(f'<section class="sec lvl0 part" id="sec-{slug}">'
                   f'<div class="part-hero"><div class="p-kicker">Part</div>'
                   f'<h1 class="level1">{escape(e["title"])}</h1><div class="p-rule"></div></div>'
                   f'<div class="p-label">Contents</div>'
                   f'<ol class="p-list">{items}</ol></section>')
        continue
    body_html = etree.tostring(s["content"], encoding="unicode", method="html")
    out.append(f'<section class="sec lvl{e["level"]} {e["kind"]}" id="sec-{slug}">{body_html}</section>')

if WEB:
    out.append('</div></main></div>')
    out.append(TO_TOP)
    out.append(f"<script>{WEB_JS}</script>")
out.append("</body></html>")
joined = "\n".join(out)

declared = set(re.findall(r'id="([^"]+)"', joined))
targets = set(re.findall(r'href="#([^"]+)"', joined))
broken = sorted(t for t in targets if t and t not in declared)
print("anchor targets:", len(targets), "broken:", len(broken), broken[:8])

TARGET_DIR = WEB_OUT if WEB else BUILD
os.makedirs(TARGET_DIR, exist_ok=True)
if os.path.isdir(os.path.join(TARGET_DIR, "assets")):
    shutil.rmtree(os.path.join(TARGET_DIR, "assets"))
shutil.copytree(ASSETS, os.path.join(TARGET_DIR, "assets"))

joined = joined.replace('src="images/', 'src="assets/images/')
with open(os.path.join(TARGET_DIR, "index.html"), "w", encoding="utf-8") as f:
    f.write(joined)
print("written:", os.path.join(TARGET_DIR, "index.html"))

print("html: %.2f MB" % (len(joined.encode("utf-8")) / 1e6))
ext = [l for l in _links_out if l[2] == "external"]
miss = [l for l in _links_out if l[2] in ("missing-page", "other")]
print(f"external links: {len(ext)}  missing/other: {len(miss)}")
for m in miss[:6]:
    print("   ", m)
if warn:
    print("warn:", warn[:5])
