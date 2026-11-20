import os

ROOT = r"C:\Works\akaedu"
for name in ["style.css", "web.css", "web.js"]:
    p = os.path.join(ROOT, name)
    raw = open(p, "rb").read()
    had = raw.startswith(b"\xef\xbb\xbf")
    if had:
        raw = raw[3:]
    # also strip any stray U+FEFF sequence elsewhere
    text = raw.decode("utf-8")
    cleaned = text.replace("\ufeff", "")
    open(p, "w", encoding="utf-8", newline="\n").write(cleaned)
    print(f"{name}: BOM={had}  {len(raw)} -> {len(cleaned.encode('utf-8'))} bytes")
