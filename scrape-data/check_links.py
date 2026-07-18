#!/usr/bin/env python3
import os
import re
import glob

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

html_files = glob.glob(os.path.join(ROOT, "*.html"))
missing = []
checked_srcs = 0
checked_hrefs = 0

for hf in html_files:
    with open(hf) as f:
        content = f.read()
    # check local srcs
    for m in re.finditer(r'src="([^"]+)"', content):
        src = m.group(1)
        if src.startswith("http") or src.startswith("//"):
            continue
        checked_srcs += 1
        path = os.path.join(ROOT, src)
        if not os.path.exists(path):
            missing.append((hf, "src", src))
    # check local hrefs (skip external/mailto/anchors)
    for m in re.finditer(r'href="([^"]+)"', content):
        href = m.group(1)
        if href.startswith("http") or href.startswith("mailto:") or href.startswith("#"):
            continue
        checked_hrefs += 1
        path = os.path.join(ROOT, href)
        if not os.path.exists(path):
            missing.append((hf, "href", href))

print(f"HTML files: {len(html_files)}")
print(f"Checked srcs: {checked_srcs}, hrefs: {checked_hrefs}")
if missing:
    print(f"MISSING ({len(missing)}):")
    for m in missing:
        print(" ", m)
else:
    print("No missing references.")
