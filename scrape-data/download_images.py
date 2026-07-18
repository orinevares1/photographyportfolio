#!/usr/bin/env python3
"""Download all unique images from Squarespace CDN at two sizes (thumb + full)."""
import json
import os
import urllib.request
import urllib.parse
import concurrent.futures
import time

DATA_DIR = os.path.dirname(os.path.abspath(__file__))
OUT_DIR = os.path.join(os.path.dirname(DATA_DIR), "images", "source")
os.makedirs(OUT_DIR, exist_ok=True)

SITE_PREFIX = "https://images.squarespace-cdn.com/content/v1/5693f58ed8af106db4c76e4e/"

with open(os.path.join(DATA_DIR, "all_images.json")) as f:
    all_images = json.load(f)

SIZES = {"thumb": "750w", "full": "2000w"}

def fetch(iid, path, size_name, fmt):
    out_path = os.path.join(OUT_DIR, f"{iid}-{size_name}.jpg")
    if os.path.exists(out_path) and os.path.getsize(out_path) > 0:
        return (iid, size_name, "skip")
    url = SITE_PREFIX + urllib.parse.quote(path) + f"?format={fmt}"
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    for attempt in range(3):
        try:
            with urllib.request.urlopen(req, timeout=30) as resp:
                data = resp.read()
            with open(out_path, "wb") as f:
                f.write(data)
            return (iid, size_name, f"ok {len(data)}")
        except Exception as e:
            if attempt == 2:
                return (iid, size_name, f"FAIL {e}")
            time.sleep(1)

jobs = []
for iid, path in all_images.items():
    for size_name, fmt in SIZES.items():
        jobs.append((iid, path, size_name, fmt))

print(f"Total jobs: {len(jobs)}")

results = []
with concurrent.futures.ThreadPoolExecutor(max_workers=8) as ex:
    futures = [ex.submit(fetch, *j) for j in jobs]
    for i, fut in enumerate(concurrent.futures.as_completed(futures)):
        r = fut.result()
        results.append(r)
        if r[2].startswith("FAIL"):
            print("FAIL:", r)
        if (i+1) % 50 == 0:
            print(f"progress {i+1}/{len(jobs)}")

fails = [r for r in results if r[2].startswith("FAIL")]
print(f"Done. {len(results)-len(fails)} ok, {len(fails)} failed.")
if fails:
    with open(os.path.join(DATA_DIR, "failed_downloads.json"), "w") as f:
        json.dump(fails, f, indent=2)
