"""RSS/Atom feed generator."""

from __future__ import annotations

import html
from datetime import datetime
from xml.etree.ElementTree import Element, SubElement, tostring


def generate_feed(posts: list[dict], config: dict) -> str:
    """Generate an RSS 2.0 feed from blog posts."""
    rss = Element("rss", version="2.0")
    rss.set("xmlns:atom", "http://www.w3.org/2005/Atom")
    channel = SubElement(rss, "channel")

    SubElement(channel, "title").text = config.get("title", "Blog")
    SubElement(channel, "link").text = config.get("url", "")
    SubElement(channel, "description").text = config.get("description", "")
    SubElement(channel, "language").text = config.get("language", "en")
    SubElement(channel, "lastBuildDate").text = datetime.now().strftime("%a, %d %b %Y %H:%M:%S +0000")

    # Atom self link
    atom_link = SubElement(channel, "atom:link")
    atom_link.set("href", f"{config.get('url', '')}/feed.xml")
    atom_link.set("rel", "self")
    atom_link.set("type", "application/rss+xml")

    for post in posts[:20]:
        item = SubElement(channel, "item")
        SubElement(item, "title").text = post.get("title", "Untitled")
        slug = post.get("slug", "")
        SubElement(item, "link").text = f"{config.get('url', '')}/{slug}/"
        SubElement(item, "guid").text = f"{config.get('url', '')}/{slug}/"

        if post.get("date"):
            try:
                dt = datetime.strptime(str(post["date"]), "%Y-%m-%d")
                SubElement(item, "pubDate").text = dt.strftime("%a, %d %b %Y %H:%M:%S +0000")
            except ValueError:
                pass

        description = post.get("description", "")
        if not description:
            # Use first 200 chars of content
            content = post.get("content_html", "")
            description = html.unescape(content[:200]) + "..." if len(content) > 200 else content
        SubElement(item, "description").text = description

        for tag in post.get("tags", []):
            SubElement(item, "category").text = tag

    return '<?xml version="1.0" encoding="UTF-8"?>\n' + tostring(rss, encoding="unicode", short_empty_elements=False)
