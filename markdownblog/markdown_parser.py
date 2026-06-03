"""Markdown parser with front matter, code highlighting, and TOC."""

from __future__ import annotations

import os
import re
from datetime import datetime

import markdown
from markdown.extensions.toc import TocExtension


def parse_markdown_file(filepath: str) -> dict | None:
    """Parse a Markdown file with YAML front matter.

    Returns a dict with title, date, tags, content_html, toc, slug, etc.
    """
    try:
        with open(filepath, encoding="utf-8") as f:
            raw = f.read()
    except OSError:
        return None

    # Extract front matter
    front_matter, body = _extract_front_matter(raw)

    # Generate HTML
    md = markdown.Markdown(extensions=[
        "fenced_code",
        "codehilite",
        "tables",
        "footnotes",
        "attr_list",
        TocExtension(permalink=True, toc_depth="2-3"),
    ])
    content_html = md.convert(body)
    toc = md.toc

    # Extract metadata
    title = front_matter.get("title", _extract_title(body) or "Untitled")
    date_str = front_matter.get("date", "")
    date = _parse_date(date_str, filepath)
    tags = front_matter.get("tags", [])
    if isinstance(tags, str):
        tags = [t.strip() for t in tags.split(",")]
    description = front_matter.get("description", "")

    # Generate slug
    slug = front_matter.get("slug", _make_slug(title))

    # Estimate reading time
    word_count = len(body.split())
    reading_time = max(1, round(word_count / 200))

    return {
        "title": title,
        "date": date,
        "date_display": date.strftime("%B %d, %Y") if date else "",
        "tags": tags,
        "description": description,
        "slug": slug,
        "content_html": content_html,
        "toc": toc,
        "reading_time": reading_time,
        "word_count": word_count,
        "filename": os.path.basename(filepath),
    }


def _extract_front_matter(raw: str) -> tuple[dict, str]:
    """Extract YAML front matter from the beginning of a Markdown file."""
    front_matter = {}
    body = raw

    if raw.startswith("---"):
        parts = raw.split("---", 2)
        if len(parts) >= 3:
            try:
                import yaml

                front_matter = yaml.safe_load(parts[1]) or {}
            except Exception:
                pass
            body = parts[2].strip()

    return front_matter, body


def _extract_title(body: str) -> str | None:
    """Extract title from the first H1 heading in the body."""
    match = re.match(r"^#\s+(.+)$", body, re.MULTILINE)
    return match.group(1).strip() if match else None


def _parse_date(date_str: str | datetime, filepath: str) -> datetime | None:
    """Parse a date string or extract from filename."""
    if isinstance(date_str, datetime):
        return date_str
    if not date_str:
        # Try to extract from filename: YYYY-MM-DD-title.md
        basename = os.path.basename(filepath)
        match = re.match(r"(\d{4}-\d{2}-\d{2})", basename)
        if match:
            try:
                return datetime.strptime(match.group(1), "%Y-%m-%d")
            except ValueError:
                pass
        return None
    try:
        return datetime.strptime(str(date_str), "%Y-%m-%d")
    except ValueError:
        try:
            return datetime.strptime(str(date_str), "%Y-%m-%d %H:%M:%S")
        except ValueError:
            return None


def _make_slug(title: str) -> str:
    """Generate a URL-friendly slug from a title."""
    slug = title.lower()
    slug = re.sub(r"[^\w\s-]", "", slug)
    slug = re.sub(r"[\s_]+", "-", slug)
    slug = re.sub(r"-+", "-", slug)
    return slug.strip("-")
