"""Full build pipeline: HTML -> pass A -> page numbers -> pass B -> final PDF."""
import json
import os
import subprocess
import sys

ROOT = r"C:\Works\akaedu"
PY = sys.executable


def run(script, *args, label=""):
    cmd = [PY, os.path.join(ROOT, script)] + list(args)
    print(f"\n=== {label or script} ===")
    p = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    out = (p.stdout or "") + (p.stderr or "")
    for line in out.strip().splitlines():
        print("   ", line)
    if p.returncode != 0:
        raise SystemExit(f"{script} failed with {p.returncode}")
    return out


if __name__ == "__main__":
    pn = os.path.join(ROOT, "pagenums.json")
    if os.path.exists(pn):
        os.remove(pn)

    run("build.py", label="build (no page numbers)")
    run("render.py", os.path.join(ROOT, "passA.pdf"), label="render pass A")
    run("locate.py", os.path.join(ROOT, "passA.pdf"), pn, label="locate headings")
    run("verify_pages.py", label="verify pass A mapping")
    run("build.py", pn, label="build (with page numbers)")
    run("render.py", os.path.join(ROOT, "passB.pdf"), label="render pass B")
    run("verify_pages.py", label="verify pagination stable")
    run("postprocess.py", os.path.join(ROOT, "passB.pdf"),
        os.path.join(ROOT, "Linux-C编程一站式学习.pdf"), pn, label="post-process")
    print("\nDONE")
