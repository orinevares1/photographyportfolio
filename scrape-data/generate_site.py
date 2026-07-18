#!/usr/bin/env python3
"""Generate the full static site from manifest.json + all_images.json."""
import html
import json
import os
import re

DATA_DIR = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(DATA_DIR)

with open(os.path.join(DATA_DIR, "manifest.json")) as f:
    manifest = json.load(f)
with open(os.path.join(DATA_DIR, "all_images.json")) as f:
    all_images = json.load(f)

IMG = "assets/img"

NAV = [
    ("Print Shop", "https://orinevaresstudio.etsy.com", True),
    ("Favourites", "favourites.html", False),
    ("Stories", "stories.html", False),
    ("Places", "places.html", False),
    ("Commercial", "commercial.html", False),
    ("About", "about.html", False),
]

SOCIAL_ICONS = {
    "instagram": '<svg viewBox="0 0 24 24"><path d="M12 2.2c3.2 0 3.58.01 4.85.07 1.17.05 1.97.24 2.43.4a4.9 4.9 0 0 1 1.77 1.15 4.9 4.9 0 0 1 1.15 1.77c.16.46.35 1.26.4 2.43.06 1.27.07 1.65.07 4.85s-.01 3.58-.07 4.85c-.05 1.17-.24 1.97-.4 2.43a4.9 4.9 0 0 1-1.15 1.77 4.9 4.9 0 0 1-1.77 1.15c-.46.16-1.26.35-2.43.4-1.27.06-1.65.07-4.85.07s-3.58-.01-4.85-.07c-1.17-.05-1.97-.24-2.43-.4a4.9 4.9 0 0 1-1.77-1.15 4.9 4.9 0 0 1-1.15-1.77c-.16-.46-.35-1.26-.4-2.43C2.21 15.58 2.2 15.2 2.2 12s.01-3.58.07-4.85c.05-1.17.24-1.97.4-2.43a4.9 4.9 0 0 1 1.15-1.77A4.9 4.9 0 0 1 5.6 1.8c.46-.16 1.26-.35 2.43-.4C9.3 1.34 9.68 1.33 12 1.33Zm0 1.98c-3.15 0-3.5.01-4.73.07-.96.04-1.48.2-1.82.34-.46.18-.78.39-1.13.74-.35.35-.56.67-.74 1.13-.14.34-.3.86-.34 1.82-.06 1.23-.07 1.58-.07 4.73s.01 3.5.07 4.73c.04.96.2 1.48.34 1.82.18.46.39.78.74 1.13.35.35.67.56 1.13.74.34.14.86.3 1.82.34 1.23.06 1.58.07 4.73.07s3.5-.01 4.73-.07c.96-.04 1.48-.2 1.82-.34.46-.18.78-.39 1.13-.74.35-.35.56-.67.74-1.13.14-.34.3-.86.34-1.82.06-1.23.07-1.58.07-4.73s-.01-3.5-.07-4.73c-.04-.96-.2-1.48-.34-1.82a3 3 0 0 0-.74-1.13 3 3 0 0 0-1.13-.74c-.34-.14-.86-.3-1.82-.34-1.23-.06-1.58-.07-4.73-.07Zm0 3.38a5.44 5.44 0 1 1 0 10.88 5.44 5.44 0 0 1 0-10.88Zm0 8.98a3.54 3.54 0 1 0 0-7.08 3.54 3.54 0 0 0 0 7.08Zm6.93-9.2a1.27 1.27 0 1 1-2.54 0 1.27 1.27 0 0 1 2.54 0Z"/></svg>',
    "mail": '<svg viewBox="0 0 24 24"><path d="M3 5.5A1.5 1.5 0 0 1 4.5 4h15A1.5 1.5 0 0 1 21 5.5v13a1.5 1.5 0 0 1-1.5 1.5h-15A1.5 1.5 0 0 1 3 18.5v-13Zm2.1.3 6.9 5.6 6.9-5.6H5.1ZM19 7.4l-6.53 5.3a.75.75 0 0 1-.94 0L5 7.4V18h14V7.4Z"/></svg>',
    "facebook": '<svg viewBox="0 0 24 24"><path d="M13.5 21v-8.1h2.72l.41-3.16h-3.13V7.75c0-.92.25-1.54 1.57-1.54h1.68V3.38C16.44 3.28 15.5 3.2 14.4 3.2c-2.3 0-3.87 1.4-3.87 3.98v2.56H7.8v3.16h2.73V21h2.97Z"/></svg>',
}


def nav_html(current_file):
    items = []
    for label, href, external in NAV:
        cur = "" if external else (' aria-current="page"' if href == current_file else "")
        target = ' target="_blank" rel="noopener"' if external else ""
        items.append(f'<li><a href="{href}"{cur}{target}>{label}</a></li>')
    return "\n      ".join(items)


def base_page(title, description, body, current_file, extra_head="", depth="", body_class=""):
    class_attr = f' class="{body_class}"' if body_class else ""
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{description}">
<link rel="stylesheet" href="{depth}assets/css/style.css">
{extra_head}</head>
<body{class_attr}>
<header class="site-header">
  <a class="wordmark" href="{depth}index.html">Ori Nevares<small>Photography + Videography</small></a>
  <button class="nav-toggle" aria-label="Toggle navigation" aria-expanded="false">Menu</button>
  <nav><ul class="nav-links">
      {nav_html(current_file)}
  </ul></nav>
</header>
{body}
<footer class="site-footer">
  <span>&copy; Ori Nevares</span>
  <span>Built with Claude</span>
</footer>
<script src="{depth}assets/js/main.js"></script>
</body>
</html>
"""


def dedupe_preserve_order(seq):
    seen = set()
    out = []
    for x in seq:
        if x not in seen:
            seen.add(x)
            out.append(x)
    return out


def gallery_grid(image_ids, group="gallery", captions=None):
    captions = captions or {}
    items = []
    for i, iid in enumerate(image_ids):
        thumb = f"{IMG}/{iid}-thumb.jpg"
        full = f"{IMG}/{iid}-full.jpg"
        caption = captions.get(iid, "")
        caption_attr = f' data-caption="{html.escape(caption, quote=True)}"' if caption else ""
        caption_html = f'<div class="gallery-caption"><p>{html.escape(caption)}</p></div>' if caption else ""
        items.append(
            f'<div class="gallery-item" data-full="{full}" data-group="{group}" data-index="{i}"{caption_attr}>'
            f'<img src="{thumb}" data-src="{thumb}" loading="lazy" alt="" onload="this.classList.add(\'loaded\')">'
            f'{caption_html}</div>'
        )
    return '<div class="gallery">\n' + "\n".join(items) + "\n</div>"


LIGHTBOX_HTML = """<div class="lightbox" id="lightbox">
  <button class="lightbox-close" aria-label="Close">&times;</button>
  <button class="lightbox-prev" aria-label="Previous">&#8249;</button>
  <img id="lightbox-img" src="" alt="">
  <p class="lightbox-caption" id="lightbox-caption"></p>
  <button class="lightbox-next" aria-label="Next">&#8250;</button>
  <div class="lightbox-counter" id="lightbox-counter"></div>
</div>"""


def write(path, content):
    full = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w") as f:
        f.write(content)


# ---------------- Home ----------------

with open(os.path.join(DATA_DIR, "sqsp_home.json")) as f:
    home_raw = json.load(f)
home = manifest["home"]
home["subtitle"] = home_raw.get("subtitle", "")
home["quote"] = home_raw.get("quote") or "Photography for me is not looking, it’s feeling. If you can’t feel what you’re looking at, then you’re never going to get others to feel anything when they look at your pictures."
home["quoteAuthor"] = home_raw.get("quoteAuthor", "")
home["socialLinks"] = home_raw.get("socialLinks", [])
slides = "\n  ".join(
    f'<div class="hero-slide{" active" if i == 0 else ""}" style="background-image:url(\'{IMG}/{iid}-full.jpg\')"></div>'
    for i, iid in enumerate(home["images"])
)
social_html = ""
icon_map = {"instagram.com": "instagram", "mailto:": "mail", "facebook.com": "facebook"}
for link in home.get("socialLinks", []):
    icon_key = next((v for k, v in icon_map.items() if k in link), None)
    if icon_key:
        social_html += f'<a href="{link}" target="_blank" rel="noopener" aria-label="{icon_key}">{SOCIAL_ICONS[icon_key]}</a>\n      '

home_body = f"""<section class="hero">
  <div class="hero-slides">
  {slides}
  </div>
  <div class="hero-content">
    <h1>{home['title']}</h1>
    <p class="hero-subtitle">{home['subtitle']}</p>
    <p class="hero-quote">&ldquo;{home['quote']}&rdquo;</p>
    <p class="hero-quote-author">&mdash; {home['quoteAuthor']}</p>
    <div class="hero-actions">
      <a class="btn" href="favourites.html">Enter</a>
      <div class="social-links">
      {social_html}</div>
    </div>
  </div>
</section>"""

write("index.html", base_page(
    "Ori Nevares — Travel, Adventure & Photojournalism",
    "Travel, adventure and photojournalism photography by Ori Nevares.",
    home_body, "index.html",
    extra_head='<script defer src="assets/js/hero.js"></script>\n',
    body_class="is-landing"
))

# ---------------- Favourites ----------------

fav = manifest["favourites"]
fav_body = f"""<div class="page-header">
  <h1>Favourites</h1>
</div>
{gallery_grid(fav["images"], "favourites")}
{LIGHTBOX_HTML}"""
write("favourites.html", base_page(
    "Favourites — Ori Nevares",
    "A curated selection of favourite travel and adventure photographs by Ori Nevares.",
    fav_body, "favourites.html"
))

# ---------------- Stories ----------------

STORY_PAGES = [
    ("generations-clashing", "Generations Clashing"),
    ("modern-tourism", "Modern Tourism"),
    ("sinterklaas", "Sinterklaas"),
    ("pamplonas-bullfights", "Pamplona's Bullfights"),
    ("off-the-grid", "Off The Grid"),
]

def clean_story_text(raw):
    lines = raw.split("\n")
    # drop the nav/wordmark boilerplate at the start
    try:
        idx = lines.index("ABOUT")
        lines = lines[idx + 1:]
    except ValueError:
        pass
    text = "\n".join(lines)
    text = text.replace("Powered by Squarespace", "").replace("\xa0", "").strip()
    # remove trailing stray whitespace lines
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip()

def split_title_subtitle_body(text, fallback_title):
    lines = [l for l in text.split("\n")]
    # first line is always the title
    title = lines[0].strip().title() if lines else fallback_title
    rest = "\n".join(lines[1:]).strip()
    subtitle = ""
    # second line, if short + all-caps, is a subtitle (not yet a body paragraph)
    rest_lines = rest.split("\n", 1)
    first_rest_line = rest_lines[0].strip()
    if first_rest_line and first_rest_line.upper() == first_rest_line and len(first_rest_line) < 90 and not first_rest_line.startswith(("-",)):
        subtitle = first_rest_line.title()
        rest = rest_lines[1] if len(rest_lines) > 1 else ""
    rest = re.sub(r"\n{2,}", "\n\n", rest).strip()
    return title, subtitle, rest

# Story galleries are Squarespace "slideshow" blocks: the scrape captured both the
# main slide image and its duplicate in the thumbnail strip. Dedupe, preserving order.
for slug, _ in STORY_PAGES:
    manifest[slug]["images"] = dedupe_preserve_order(manifest[slug]["images"])

# Per-photo hover captions (from the slideshow's alt text, captured separately).
STORY_CAPTIONS = {}
for slug, _ in STORY_PAGES:
    cap_path = os.path.join(DATA_DIR, f"fullcaptions_{slug}.json")
    caption_map = {}
    if os.path.exists(cap_path):
        with open(cap_path) as f:
            cap_data = json.load(f)
        for entry in cap_data.get("captions", []):
            if entry["id"] and entry["caption"]:
                caption_map[entry["id"]] = entry["caption"]
    STORY_CAPTIONS[slug] = caption_map

cards = []
for slug, label in STORY_PAGES:
    page = manifest[slug]
    cover = page["images"][0] if page["images"] else None
    cover_src = f"{IMG}/{cover}-thumb.jpg" if cover else ""
    cards.append(
        f'<a class="category-card" href="stories-{slug}.html"><img src="{cover_src}" loading="lazy" alt="{label}">'
        f'<span class="category-card-label">{label}</span></a>'
    )
stories_index_body = f"""<div class="page-header">
  <h1>Stories</h1>
  <p class="intro">Photo essays on culture, tradition and change around the world.</p>
</div>
<div class="category-grid">
  {''.join(cards)}
</div>"""
write("stories.html", base_page(
    "Stories — Ori Nevares",
    "Photojournalism stories by Ori Nevares.",
    stories_index_body, "stories.html"
))

for slug, label in STORY_PAGES:
    page = manifest[slug]
    title, subtitle, body_text = split_title_subtitle_body(clean_story_text(page["text"]), label)
    para_list = [p.strip() for p in body_text.split("\n\n") if p.strip()]
    # Squarespace's active slideshow slide renders its caption as real text too,
    # which leaks into the page's innerText as a trailing "intro" paragraph.
    # Drop it if it duplicates a photo caption we're already showing on hover.
    def _norm(s):
        return re.sub(r"\s+", " ", s.replace("\xa0", " ")).strip()
    caption_texts_norm = [_norm(c) for c in STORY_CAPTIONS[slug].values()]
    def _is_leaked_caption(p):
        pn = _norm(p)
        return any(pn == c or pn.startswith(c[:200]) or c.startswith(pn[:200]) for c in caption_texts_norm)
    while para_list and _is_leaked_caption(para_list[-1]):
        para_list.pop()
    paragraphs = "".join(f"<p>{p}</p>" for p in para_list)
    subtitle_html = f'<p class="subtitle">{subtitle}</p>' if subtitle else ""
    body = f"""<div class="page-header">
  <h1>{title}</h1>
  {subtitle_html}
  <div class="intro intro-article">{paragraphs}</div>
</div>
{gallery_grid(page["images"], slug, captions=STORY_CAPTIONS[slug])}
{LIGHTBOX_HTML}"""
    write(f"stories-{slug}.html", base_page(
        f"{title} — Ori Nevares",
        f"{title} — a photo story by Ori Nevares.",
        body, "stories.html"
    ))

# ---------------- Places ----------------

PLACE_PAGES = [
    ("north-america", "North America"),
    ("europe", "Europe"),
    ("middle-east", "Middle East"),
    ("africa", "North Africa"),
    ("central-america", "Central America"),
    ("asia", "Asia"),
]

cards = []
for slug, label in PLACE_PAGES:
    page = manifest[slug]
    cover = page["images"][0] if page["images"] else None
    cover_src = f"{IMG}/{cover}-thumb.jpg" if cover else ""
    cards.append(
        f'<a class="category-card" href="places-{slug}.html"><img src="{cover_src}" loading="lazy" alt="{label}">'
        f'<span class="category-card-label">{label}</span></a>'
    )
places_index_body = f"""<div class="page-header">
  <h1>Places</h1>
  <p class="intro">Photographs from travels across six regions of the world.</p>
</div>
<div class="category-grid">
  {''.join(cards)}
</div>"""
write("places.html", base_page(
    "Places — Ori Nevares",
    "Travel photography by region, by Ori Nevares.",
    places_index_body, "places.html"
))

for slug, label in PLACE_PAGES:
    page = manifest[slug]
    body = f"""<div class="page-header">
  <h1>{label}</h1>
</div>
{gallery_grid(page["images"], slug)}
{LIGHTBOX_HTML}"""
    write(f"places-{slug}.html", base_page(
        f"{label} — Ori Nevares",
        f"Travel photography from {label} by Ori Nevares.",
        body, "places.html"
    ))

# ---------------- Commercial ----------------

COMMERCIAL_PAGES = [
    ("portraits", "Portraits", "gallery"),
    ("events", "Events", "gallery"),
    ("video", "Video", "video"),
    ("product", "Product", "gallery"),
]

cards = []
for slug, label, kind in COMMERCIAL_PAGES:
    if kind == "video":
        cover_src = f"{IMG}/video-cover.jpg"
    else:
        page = manifest[slug]
        cover = page["images"][0] if page["images"] else None
        cover_src = f"{IMG}/{cover}-thumb.jpg" if cover else ""
    cards.append(
        f'<a class="category-card" href="commercial-{slug}.html"><img src="{cover_src}" loading="lazy" alt="{label}">'
        f'<span class="category-card-label">{label}</span></a>'
    )
commercial_index_body = f"""<div class="page-header">
  <h1>Commercial</h1>
  <p class="intro">Portrait, event, video and product work.</p>
</div>
<div class="category-grid">
  {''.join(cards)}
</div>"""
write("commercial.html", base_page(
    "Commercial — Ori Nevares",
    "Commercial photography and videography by Ori Nevares.",
    commercial_index_body, "commercial.html"
))

for slug, label, kind in COMMERCIAL_PAGES:
    if kind == "video":
        embeds = manifest.get("video", {}).get("vimeoEmbeds", [])
        cells = []
        for e in embeds:
            vid = e.split("/")[-1]
            cells.append(
                f'<div class="video-embed"><iframe src="https://player.vimeo.com/video/{vid}" '
                f'title="Vimeo video" loading="lazy" allow="autoplay; fullscreen; picture-in-picture" allowfullscreen></iframe></div>'
            )
        body = f"""<div class="page-header">
  <h1>{label}</h1>
</div>
<div class="video-grid">
  {''.join(cells)}
</div>"""
    else:
        page = manifest[slug]
        body = f"""<div class="page-header">
  <h1>{label}</h1>
</div>
{gallery_grid(page["images"], slug)}
{LIGHTBOX_HTML}"""
    write(f"commercial-{slug}.html", base_page(
        f"{label} — Ori Nevares",
        f"{label} by Ori Nevares.",
        body, "commercial.html"
    ))

# ---------------- About ----------------

about = manifest["about"]
raw = about["text"]
lines = raw.split("\n")
try:
    idx = lines.index("ABOUT")
    lines = lines[idx + 1:]
except ValueError:
    pass
text = "\n".join(lines).replace("Powered by Squarespace", "")
text = re.sub(r"\n{3,}", "\n\n", text).strip()

# split out the contact form boilerplate
contact_idx = text.find("CONTACT FORM")
if contact_idx != -1:
    text = text[:contact_idx].strip()

# split into named sections by ALL-CAPS headers
LIST_SECTIONS = {"Publications", "Exhibits", "Talks", "Featured On"}
section_re = re.compile(r"\n([A-Z][A-Z \-']{3,30})\n")
parts = section_re.split("\n" + text)
# parts[0] is the intro (before "ABOUT ME"); then alternating heading/body pairs
about_html_parts = []
sections = []
if parts[0].strip():
    sections.append(("About Me", parts[0].strip()))
i = 1
while i < len(parts) - 1:
    heading = parts[i].strip().title()
    body_chunk = parts[i + 1].strip()
    sections.append((heading, body_chunk))
    i += 2

for heading, body_chunk in sections:
    about_html_parts.append(f"<h2>{heading}</h2>")
    if heading in LIST_SECTIONS:
        items = [l.strip("- ").strip() for l in body_chunk.split("\n") if l.strip().startswith("-")]
        about_html_parts.append("<ul>" + "".join(f"<li>{it}</li>" for it in items) + "</ul>")
    else:
        for p in body_chunk.split("\n\n"):
            p = p.strip().lstrip("- ").strip()
            if p:
                about_html_parts.append(f"<p>{p}</p>")

about_img = about["images"][0] if about["images"] else None
about_img_src = f"{IMG}/{about_img}-full.jpg" if about_img else ""

about_body = f"""<div class="about-wrap">
  <div class="about-photo"><img src="{about_img_src}" alt="Ori Nevares"></div>
  <div class="about-copy">
    {''.join(about_html_parts)}
    <div class="about-contact">
      <h2>Get In Touch</h2>
      <p>Questions, prints, collaborations or travel ideas &mdash; feel free to reach out.</p>
      <a class="btn btn-outline" href="mailto:ori.nevares@gmail.com">Email Ori</a>
    </div>
  </div>
</div>"""

write("about.html", base_page(
    "About — Ori Nevares",
    "About Ori Nevares — travel, adventure and photojournalism photographer.",
    about_body, "about.html"
))

print("Site generated.")
