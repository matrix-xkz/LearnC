"""Download every page + asset of the akaedu 'Linux C' DocBook site."""
import json
import os
import re
import sys
import threading
import time
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor

from lxml import html as LH

BASE = "https://akaedu.github.io/book/"
ROOT = r"C:\Works\akaedu"
RAW = os.path.join(ROOT, "raw")
ASSETS = os.path.join(ROOT, "assets")
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120 Safari/537.36"

os.makedirs(RAW, exist_ok=True)
os.makedirs(ASSETS, exist_ok=True)


def get(url, binary=False):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=60) as r:
        data = r.read()
    return data if binary else data.decode("utf-8", "replace")


def parse_html(s):
    """lxml refuses str containing an XML encoding declaration -> feed bytes."""
    return LH.fromstring(s.encode("utf-8") if isinstance(s, str) else s)


# ---------------------------------------------------------------- 1. TOC order
idx_path = os.path.join(RAW, "index.html")
if os.path.exists(idx_path):
    idx_html = open(idx_path, encoding="utf-8").read()
else:
    idx_html = get(urllib.parse.urljoin(BASE, "index.html"))
    open(idx_path, "w", encoding="utf-8").write(idx_html)

doc = parse_html(idx_html)
toc_div = doc.cssselect("div.toc") if False else None  # cssselect unavailable

# find the div with class 'toc'
toc_root = None
for el in doc.iter("div"):
    if "toc" in (el.get("class") or "").split():
        toc_root = el
        break
if toc_root is None:
    sys.exit("no TOC found")


def parse_dl(dl, depth, out):
    for child in dl:
        if child.tag == "dt":
            span = child.find("span")
            a = child.find(".//a")
            if a is None:
                continue
            cls = " ".join(span.get("class", "").split()) if span is not None else ""
            out.append({
                "level": depth,
                "kind": cls,
                "title": "".join(a.itertext()).strip(),
                "href": a.get("href"),
            })
        elif child.tag == "dd":
            sub = child.find(".//dl")
            if sub is not None:
                parse_dl(sub, depth + 1, out)


entries = []
top_dl = toc_root.find(".//dl")
parse_dl(top_dl, 0, entries)
print("TOC entries:", len(entries))

# ---------------------------------------------------------------- 2. page list
pages = []
seen = set()
for e in entries:
    href = e["href"]
    if not href or href.startswith(("http", "mailto:")):
        continue
    path = href.split("#")[0]
    if not path.endswith(".html"):
        continue
    if path in ("index.html",) or path in seen:
        continue
    seen.add(path)
    pages.append(path)

print("unique pages:", len(pages))

# ---------------------------------------------------------------- 3. fetch
lock = threading.Lock()
errors = []
asset_urls = set()


def fetch_page(path):
    url = urllib.parse.urljoin(BASE, path)
    dest = os.path.join(RAW, path)
    try:
        if not os.path.exists(dest):
            data = get(url)
            with open(dest, "w", encoding="utf-8") as f:
                f.write(data)
        else:
            data = open(dest, encoding="utf-8").read()
        d = parse_html(data)
        found = []
        for img in d.iter("img"):
            src = img.get("src")
            if src:
                found.append(urllib.parse.urljoin(url, src))
        for el in d.iter():
            st = el.get("style")
            if st and "url(" in st:
                for m in re.findall(r"url\(['\"]?([^'\")]+)", st):
                    found.append(urllib.parse.urljoin(url, m))
        with lock:
            asset_urls.update(found)
        return path, len(data), None
    except Exception as e:
        return path, 0, f"{type(e).__name__}: {e}"


t0 = time.time()
done = 0
with ThreadPoolExecutor(max_workers=8) as ex:
    for path, n, err in ex.map(fetch_page, pages):
        done += 1
        if err:
            errors.append((path, err))
        if done % 25 == 0:
            print(f"  {done}/{len(pages)}  ({time.time()-t0:.0f}s)")
print(f"pages fetched in {time.time()-t0:.0f}s, errors={len(errors)}")
for p, e in errors[:20]:
    print("   ERR", p, e)

# css + images referenced by the stylesheet too
css_url = urllib.parse.urljoin(BASE, "styles.css")
asset_urls.add(css_url)


def fetch_asset(url):
    parsed = urllib.parse.urlparse(url)
    if parsed.netloc and "akaedu.github.io" not in parsed.netloc:
        return url, 0, "external-skip"
    rel = parsed.path.lstrip("/").replace("book/", "", 1) if parsed.path.startswith("/book/") else parsed.path.lstrip("/")
    if not rel:
        rel = "index.bin"
    dest = os.path.join(ASSETS, rel.replace("/", os.sep))
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    try:
        if os.path.exists(dest):
            return url, os.path.getsize(dest), None
        data = get(url, binary=True)
        with open(dest, "wb") as f:
            f.write(data)
        return url, len(data), None
    except Exception as e:
        return url, 0, f"{type(e).__name__}: {e}"


aerr = []
total = 0
with ThreadPoolExecutor(max_workers=8) as ex:
    for url, n, err in ex.map(fetch_asset, sorted(asset_urls)):
        total += n
        if err and "external-skip" not in err:
            aerr.append((url, err))
print(f"assets: {len(asset_urls)} urls, {total/1024:.0f} KB, errors={len(aerr)}")
for u, e in aerr[:20]:
    print("   ERR", u, e)

manifest = {"base": BASE, "entries": entries, "pages": pages,
            "assets": sorted(asset_urls)}
with open(os.path.join(ROOT, "manifest.json"), "w", encoding="utf-8") as f:
    json.dump(manifest, f, ensure_ascii=False, indent=1)

html_files = [f for f in os.listdir(RAW) if f.endswith(".html")]
size = sum(os.path.getsize(os.path.join(RAW, f)) for f in html_files)
print(f"\nDONE  {len(html_files)} html files, {size/1024:.0f} KB total")
