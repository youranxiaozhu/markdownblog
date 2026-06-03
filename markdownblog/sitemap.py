"""Sitemap.xml generator."""

from __future__ import annotations

from datetime import datetime
from xml.etree.ElementTree import Element, SubElement, tostring


def generate_sitemap(posts: list[dict], config: dict) -> str:
    """Generate a sitemap.xml from blog posts."""
    urlset = Element("urlset")
    urlset.set("xmlns", "http://www.sitemaps.org/schemas/sitemap/0.9")

    base_url = config.get("url", "").rstrip("/")

    # Homepage
    url_elem = SubElement(urlset, "url")
    SubElement(url_elem, "loc").text = f"{base_url}/"
    SubElement(url_elem, "changefreq").text = "daily"
    SubElement(url_elem, "priority").text = "1.0"

    # Archive page
    url_elem = SubElement(urlset, "url")
    SubElement(url_elem, "loc").text = f"{base_url}/archive.html"
    SubElement(url_elem, "changefreq").text = "weekly"
    SubElement(url_elem, "priority").text = "0.5"

    # Posts
    for post in posts:
        slug = post.get("slug", "")
        if not slug:
            continue

        url_elem = SubElement(urlset, "url")
        SubElement(url_elem, "loc").text = f"{base_url}/{slug}/"

        if post.get("date"):
            try:
                dt = datetime.strptime(str(post["date"]), "%Y-%m-%d")
                SubElement(url_elem, "lastmod").text = dt.strftime("%Y-%m-%d")
            except ValueError:
                pass

        SubElement(url_elem, "changefreq").text = "monthly"
        SubElement(url_elem, "priority").text = "0.7"

    return '<?xml version="1.0" encoding="UTF-8"?>\n' + tostring(urlset, encoding="unicode")
