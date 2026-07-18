#!/usr/bin/env python3
"""Consolidate all scraped sqsp_*.json files into one manifest with clean slugs."""
import json
import os
import re
import hashlib

DATA_DIR = os.path.dirname(os.path.abspath(__file__))

PAGES = [
    "home", "favourites",
    "generations-clashing", "modern-tourism", "sinterklaas", "pamplonas-bullfights", "off-the-grid",
    "north-america", "europe", "middle-east", "africa", "central-america", "asia",
    "portraits", "events", "product",
    "about",
]

def image_id(path):
    # path like "7408d0f8-1885-43a3-87d5-ea8601f8db58/_DSC6544.jpg"
    return path.split('/')[0]

manifest = {}
all_images = {}  # image_id -> path (first seen)

for page in PAGES:
    fp = os.path.join(DATA_DIR, f"sqsp_{page}.json")
    if not os.path.exists(fp):
        print("MISSING", fp)
        continue
    with open(fp) as f:
        d = json.load(f)
    if isinstance(d, list):
        d = {"title": "Favourites", "text": "", "images": d}
    key = "heroImages" if page == "home" else "images"
    imgs = d.get(key, [])
    entries = []
    for path in imgs:
        iid = image_id(path)
        all_images[iid] = path
        entries.append(iid)
    manifest[page] = {
        "title": d.get("title", page),
        "text": d.get("text", ""),
        "images": entries,
    }

# load full text overrides
for page, suffix in [("generations-clashing", "fulltext"), ("modern-tourism", "fulltext")]:
    fp = os.path.join(DATA_DIR, f"sqsp_{page}-{suffix}.json")
    if os.path.exists(fp):
        with open(fp) as f:
            d = json.load(f)
        manifest[page]["text"] = d["text"]

# video page special case
fp = os.path.join(DATA_DIR, "sqsp_video.json")
if os.path.exists(fp):
    with open(fp) as f:
        d = json.load(f)
    manifest["video"] = {"title": d.get("title", "video"), "text": d.get("text",""), "vimeoEmbeds": d.get("vimeoEmbeds", []), "images": []}

with open(os.path.join(DATA_DIR, "manifest.json"), "w") as f:
    json.dump(manifest, f, indent=2)

with open(os.path.join(DATA_DIR, "all_images.json"), "w") as f:
    json.dump(all_images, f, indent=2)

print(f"Pages: {len(manifest)}, Unique images: {len(all_images)}")
