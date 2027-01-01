#!/usr/bin/env python3
"""Builds syncerely.app/blog from the posts in blog/posts/ (see blog/posts/README.md).

    python3 blog/build.py            what goes live
    python3 blog/build.py --drafts   drafts too, to look at on this computer; never commit those pages

Writes blog/index.html, one page per post, blog/feed.xml, and blog/posts.json (which version of each post is up,
for the admin page). The menu, footer and styles come from the
site's own home page, so the blog always matches it. No packages needed.
"""
import hashlib
import html
import json
import re
import sys
from datetime import date, datetime, timezone
from email.utils import format_datetime
from pathlib import Path

SITE = Path(__file__).resolve().parent.parent
BLOG = SITE / "blog"
URL = "https://syncerely.app"
ABOUT = "News and stories from Syncerely, the photo and file sync app for Android."
IMAGE = "/assets/img/og.jpg"


def link(target):
    """A link's address, or None for one that isn't a plain web, mail or on-site link."""
    return html.escape(target) if re.match(r"(https?://|mailto:|/|#)", target) and not target.startswith("//") else None


def inline(text):
    """**bold**, *italic*, `code` and [links](address); everything else is shown as written."""
    kept = []

    def keep(markup):
        kept.append(markup)
        return f"\0{len(kept) - 1}\0"

    def linked(m):
        to = link(m.group(2))
        return keep(f'<a href="{to}">') + m.group(1) + keep("</a>") if to else m.group(0)

    text = text.replace("\0", "")
    text = re.sub(r"`([^`]+)`", lambda m: keep(f"<code>{html.escape(m.group(1))}</code>"), text)
    text = re.sub(r"(?<!!)\[([^\]]+)\]\(([^)\s]+)\)", linked, text)
    text = html.escape(text, quote=False)
    text = re.sub(r"\*\*(\S(?:.*?\S)?)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"(?<![\w*])\*(\S(?:.*?\S)?)\*(?![\w*])", r"<em>\1</em>", text)
    return re.sub("\0(\\d+)\0", lambda m: kept[int(m.group(1))], text)


PICTURE = r'!\[([^\]]*)\]\(([^)\s]+)(?: "([^"]*)")?\)'


def figure(alt, src, words):
    """A picture, or a short silent clip (.mp4) that plays while it's on screen; its first frame is the .jpg beside it."""
    caption = f"<figcaption>{inline(words)}</figcaption>" if words else ""
    if src.endswith(".mp4"):
        shown = f'<video src="{link(src)}" poster="{link(src[:-4] + ".jpg")}" aria-label="{html.escape(alt)}" muted loop playsinline preload="none"></video>'
    else:
        shown = f'<img src="{link(src)}" alt="{html.escape(alt)}" loading="lazy">'
    return f"<figure>{shown}{caption}</figure>"


def body(markdown):
    """The post's text: headings, lists, quotes, pictures (one under another: a row), lines and paragraphs."""
    out = []
    for block in re.split(r"\n\s*\n", markdown.strip()):
        lines = [l.rstrip() for l in block.strip("\n").splitlines()]
        heading = re.match(r"(#{2,3}) +(.+)$", lines[0])
        if heading:
            level = len(heading.group(1))
            out.append(f"<h{level}>{inline(heading.group(2))}</h{level}>")
            lines = lines[1:]
            if not lines:
                continue
        picture = re.fullmatch(PICTURE, " ".join(lines).strip())
        row = [re.fullmatch(PICTURE, l.strip()) for l in lines]
        if picture and link(picture.group(2)):
            out.append(figure(*picture.groups()))
        elif len(row) > 1 and all(m and link(m.group(2)) for m in row):
            out.append(f'<div class="b-row">{"".join(figure(*m.groups()) for m in row)}</div>')
        elif lines == ["---"]:
            out.append("<hr>")
        elif all(re.match(r"> ?", l) for l in lines):
            out.append(f"<blockquote><p>{inline(' '.join(re.sub(r'^> ?', '', l) for l in lines))}</p></blockquote>")
        elif re.match(r"([-*]|\d+\.) ", lines[0]):
            tag = "ul" if lines[0][0] in "-*" else "ol"
            items = []
            for l in lines:
                m = re.match(r"(?:[-*]|\d+\.) +(.+)$", l)
                if m:
                    items.append(m.group(1))
                else:
                    items[-1] += " " + l.strip()
            out.append(f"<{tag}>{''.join(f'<li>{inline(i)}</li>' for i in items)}</{tag}>")
        else:
            out.append(f"<p>{inline(' '.join(l.strip() for l in lines))}</p>")
    return "\n".join(out)


def read(path):
    """One post: its lines between the two ---, then its text."""
    raw = path.read_bytes()
    m = re.match(r"---\n(.*?)\n---\n(.*)$", raw.decode("utf-8").replace("\r\n", "\n"), re.S)
    if not m:
        sys.exit(f"{path.name}: it has to start with ---, title, date and summary, and --- again (see posts/README.md).")
    top = dict((k.strip().lower(), v.strip()) for k, _, v in (l.partition(":") for l in m.group(1).splitlines() if l.strip()))
    for need in ("title", "date", "summary"):
        if not top.get(need):
            sys.exit(f"{path.name}: {need} is missing at the top.")
    try:
        day = date.fromisoformat(top["date"])
    except ValueError:
        sys.exit(f"{path.name}: write the date like 2027-01-31, not {top['date']}.")
    image = top.get("image") or IMAGE
    if not image.startswith("/") or not (SITE / image.lstrip("/")).is_file():
        sys.exit(f"{path.name}: there's no picture at {image}. Write it like /assets/img/name.jpg.")
    for shown in re.findall(r"!\[[^\]]*\]\((/[^)\s]+)", m.group(2)):
        if not (SITE / shown.split("?")[0].lstrip("/")).is_file():
            sys.exit(f"{path.name}: there's no picture at {shown}.")
        if shown.endswith(".mp4") and not (SITE / (shown[:-4] + ".jpg").lstrip("/")).is_file():
            sys.exit(f"{path.name}: {shown} needs its first frame beside it, as a .jpg with the same name.")
    return {
        "slug": re.sub(r"[^a-z0-9]+", "-", path.stem.lower()).strip("-"),
        "title": top["title"],
        "day": day,
        "summary": top["summary"],
        "image": image,
        "alt": top.get("image-alt", ""),
        "draft": top.get("draft", "").lower() in ("yes", "true"),
        "words": m.group(2),
        # As git names it, and so GitHub's own "sha" of the file.
        "sha": hashlib.sha1(b"blob %d\0" % len(raw) + raw).hexdigest(),
    }


# Clips play only while they're on screen, and a tap pauses one. With reduced motion they wait for that tap.
CLIPS = """
<script>(function(){var calm=matchMedia("(prefers-reduced-motion:reduce)").matches,held=new Set(),see=new IntersectionObserver(function(l){l.forEach(function(e){var v=e.target;if(!e.isIntersecting)v.pause();else if(!calm&&!held.has(v))v.play().catch(function(){})})},{threshold:.35});document.querySelectorAll(".b-post video").forEach(function(v){see.observe(v);v.addEventListener("click",function(){if(v.paused){held.delete(v);v.play()}else{held.add(v);v.pause()}})})})()</script>"""


def spoken(day):
    return f"{day.day} {day:%B %Y}"


def home_parts():
    """The home page's menu, button, logo, footer and stylesheet version, with its links made to work from here."""
    home = (SITE / "index.html").read_text(encoding="utf-8")

    def need(pattern, what):
        m = re.search(pattern, home, re.S)
        if not m:
            sys.exit(f"index.html: couldn't find its {what}.")
        return m.group(0)

    def from_here(markup):
        def moved(m):
            to = "" if m.group(1) in ("#", "#top") else m.group(1).removeprefix("./")
            return f'href="{to if re.match(r"(https?:|mailto:)", to) else "/" + to.lstrip("/")}"'

        return re.sub(r'href="([^"]*)"', moved, markup)

    return {
        "menu": from_here(need(r'<nav class="links".*?</nav>', "menu")),
        "button": from_here(need(r'<a class="btn btn-sm"[^>]*>[^<]+</a>', "top button")),
        "brand": from_here(need(r'<a class="brand".*?</a>', "logo")),
        "foot": from_here(need(r"<footer.*?</footer>", "footer")),
        "v": re.search(r"site\.css\?v=(\d+)", home).group(1),
    }


def page(parts, title, description, path, content, image, alt, article=None):
    e = html.escape
    kind = "article" if article else "website"
    when = f'\n<meta property="article:published_time" content="{article}">' if article else ""
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(description)}">
<meta name="theme-color" content="#0B1220">
<link rel="canonical" href="{URL}/blog/{path}">
<link rel="alternate" type="application/rss+xml" title="Syncerely blog" href="{URL}/blog/feed.xml">
<meta property="og:type" content="{kind}">
<meta property="og:site_name" content="Syncerely">
<meta property="og:url" content="{URL}/blog/{path}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(description)}">
<meta property="og:image" content="{URL}{e(image)}">
<meta property="og:image:alt" content="{e(alt)}">{when}
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/assets/img/icon.png?v=2"><link rel="apple-touch-icon" href="/assets/img/icon-180.png">
<link rel="stylesheet" href="/assets/site.css?v={parts['v']}"><script src="/assets/site.js?v=2" defer></script>
<link rel="stylesheet" href="/assets/blog.css?v={parts['v']}">
</head>
<body>
<!-- Made by blog/build.py from blog/posts/. Edit the post, not this file. -->
<header class="nav top"><div class="wrap nav-in">
{parts['brand']}
{parts['menu']}
{parts['button']}<button class="menu-btn" type="button" aria-label="Menu" aria-expanded="false"><span></span><span></span></button>
</div></header>
<main>
{content}
</main>
{parts['foot']}{CLIPS if "<video" in content else ""}
<script>(function(){{var n=document.querySelector(".nav"),b=document.querySelector(".menu-btn");function u(){{n.classList.toggle("top",scrollY<8)}}addEventListener("scroll",u,{{passive:true}});u();function set(o){{n.classList.toggle("menu-open",o);b.setAttribute("aria-expanded",o)}}b.addEventListener("click",function(){{set(!n.classList.contains("menu-open"))}});n.querySelectorAll(".links a").forEach(function(a){{a.addEventListener("click",function(){{set(false)}})}})}})();</script>
</body>
</html>
"""


def index_page(parts, posts):
    cards = "".join(
        f'<a class="b-card" href="{p["slug"]}.html"><img src="{html.escape(p["image"])}" alt="" loading="lazy">'
        f'<span class="b-txt"><span class="b-day">{spoken(p["day"])}</span><b>{html.escape(p["title"])}</b><span>{html.escape(p["summary"])}</span></span></a>'
        for p in posts
    )
    content = f"""<section class="doc-hero"><div class="wrap">
<p class="kicker">Blog</p>
<h1 class="doc-title">What's new, and why</h1>
<p class="lede">New things in the app, the stories behind them, and the odd bug worth telling.</p>
</div></section>
<div class="wrap b-wrap"><div class="b-grid">{cards}</div></div>"""
    return page(parts, "Blog · Syncerely", ABOUT, "", content, IMAGE, "Syncerely: your photos and clouds, beautifully in sync")


def post_page(parts, p, newer, older):
    around = ""
    if newer or older:
        around = '<nav class="b-pager" aria-label="More posts">'
        around += f'<a href="{newer["slug"]}.html"><span>Newer</span>{html.escape(newer["title"])}</a>' if newer else "<span></span>"
        around += f'<a class="next" href="{older["slug"]}.html"><span>Older</span>{html.escape(older["title"])}</a>' if older else "<span></span>"
        around += "</nav>"
    content = f"""<section class="doc-hero"><div class="wrap b-narrow">
<p class="kicker"><a href="./">Blog</a></p>
<h1 class="doc-title">{html.escape(p['title'])}</h1>
<p class="doc-meta"><time datetime="{p['day']}">{spoken(p['day'])}</time></p>
</div></section>
<section class="wrap b-narrow b-post"><article>
{body(p['words'])}
</article>
{around}
<p class="b-back"><a href="./">All posts</a></p>
</section>"""
    return page(parts, f"{p['title']} · Syncerely", p["summary"], f"{p['slug']}.html", content, p["image"], p["alt"] or p["title"], article=str(p["day"]))


def feed(posts):
    def when(day):
        return format_datetime(datetime(day.year, day.month, day.day, 9, tzinfo=timezone.utc))

    items = "".join(
        f"<item><title>{html.escape(p['title'])}</title><link>{URL}/blog/{p['slug']}.html</link><guid>{URL}/blog/{p['slug']}.html</guid>"
        f"<pubDate>{when(p['day'])}</pubDate><description>{html.escape(p['summary'])}</description></item>\n"
        for p in posts
    )
    return (
        '<?xml version="1.0" encoding="utf-8"?>\n<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom"><channel>\n'
        f'<title>Syncerely blog</title><link>{URL}/blog/</link><atom:link href="{URL}/blog/feed.xml" rel="self" type="application/rss+xml"/>'
        f"<description>{ABOUT}</description><language>en</language>\n{items}</channel></rss>\n"
    )


def main():
    drafts = "--drafts" in sys.argv[1:]
    # Everything is read first: a mistake in one post leaves the blog as it was.
    posts = [read(p) for p in BLOG.glob("posts/*.md") if p.name != "README.md"]
    posts = sorted((p for p in posts if drafts or not p["draft"]), key=lambda p: (p["day"], p["slug"]), reverse=True)
    names = [p["slug"] for p in posts]
    if len(set(names)) < len(names) or "index" in names:
        sys.exit("Two posts would have the same address (or one is called index): rename a file.")
    parts = home_parts()
    pages = {
        f"{p['slug']}.html": post_page(parts, p, posts[i - 1] if i else None, posts[i + 1] if i + 1 < len(posts) else None)
        for i, p in enumerate(posts)
    }
    if posts:
        pages["index.html"] = index_page(parts, posts)
        pages["feed.xml"] = feed(posts)
    pages["posts.json"] = json.dumps({p["slug"]: p["sha"] for p in posts}, indent=1) + "\n"
    # A post taken away, or made a draft again, loses its page.
    for old in [*BLOG.glob("*.html"), *BLOG.glob("feed.xml")]:
        if old.name not in pages:
            old.unlink()
    for name, text in pages.items():
        (BLOG / name).write_text(text, encoding="utf-8")
    print(f"{len(posts)} post{'' if len(posts) == 1 else 's'}" + (", drafts too" if drafts else ""))


if __name__ == "__main__":
    main()
