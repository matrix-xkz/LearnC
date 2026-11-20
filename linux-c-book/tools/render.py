"""Render build/index.html to PDF with headless Chrome."""
import os
import shutil
import subprocess
import sys
import time

ROOT = r"C:\Works\akaedu"
BUILD = os.path.join(ROOT, "build")
CHROME = r"C:\Program Files\Google\Chrome\Application\chrome.exe"


def render(out_pdf, html_path=None, timeout=900):
    html_path = html_path or os.path.join(BUILD, "index.html")
    url = "file:///" + html_path.replace("\\", "/")
    profile = os.path.join(ROOT, "_chrome_profile")
    os.makedirs(profile, exist_ok=True)

    args = [
        CHROME,
        "--headless=new",
        "--disable-gpu",
        "--no-first-run",
        "--no-default-browser-check",
        "--disable-extensions",
        "--disable-dev-shm-usage",
        f"--user-data-dir={profile}",
        "--no-pdf-header-footer",
        "--print-to-pdf-no-header",
        "--allow-file-access-from-files",
        "--virtual-time-budget=120000",
        "--run-all-compositor-stages-before-draw",
        "--disable-features=Translate,BackForwardCache",
        f"--print-to-pdf={out_pdf}",
        url,
    ]
    t0 = time.time()
    p = subprocess.run(args, capture_output=True, text=True, timeout=timeout)
    ok = os.path.exists(out_pdf) and os.path.getsize(out_pdf) > 10000
    print(f"chrome exit={p.returncode} in {time.time()-t0:.1f}s  pdf={'yes' if ok else 'NO'}")
    if p.stderr:
        interesting = [l for l in p.stderr.splitlines()
                       if any(k in l for k in ("error", "ERROR", "Fail", "fail"))]
        for l in interesting[:12]:
            print("   ", l[:200])
    if ok:
        print(f"   -> {out_pdf}  {os.path.getsize(out_pdf)/1e6:.2f} MB")
    return ok


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, "pass1.pdf")
    html = sys.argv[2] if len(sys.argv) > 2 else None
    sys.exit(0 if render(out, html) else 1)
