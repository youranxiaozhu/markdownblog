"""Blog builder - converts Markdown posts to HTML."""

from __future__ import annotations

import os
import shutil
from datetime import datetime
from pathlib import Path

import yaml
from jinja2 import Environment, FileSystemLoader

from markdownblog.feed import generate_feed
from markdownblog.markdown_parser import parse_markdown_file
from markdownblog.sitemap import generate_sitemap

TEMPLATE_DIR = os.path.join(os.path.dirname(__file__), "templates")
STATIC_DIR = os.path.join(os.path.dirname(__file__), "static")

DEFAULT_CONFIG = {
    "title": "My Blog",
    "description": "A blog built with MarkdownBlog",
    "author": "Anonymous",
    "url": "http://localhost:8000",
    "language": "en",
    "posts_per_page": 10,
    "date_format": "%B %d, %Y",
    "syntax_theme": "monokai",
}


def init_blog(directory: str) -> None:
    """Initialize a new blog directory structure."""
    directory = os.path.abspath(directory)

    # Create directories
    for d in ("posts", "static", "_site"):
        os.makedirs(os.path.join(directory, d), exist_ok=True)

    # Create default config
    config_path = os.path.join(directory, "config.yml")
    if not os.path.exists(config_path):
        with open(config_path, "w", encoding="utf-8") as f:
            yaml.dump(DEFAULT_CONFIG, f, default_flow_style=False)

    # Create sample post
    sample_post = os.path.join(directory, "posts", "hello-world.md")
    if not os.path.exists(sample_post):
        with open(sample_post, "w", encoding="utf-8") as f:
            f.write(_SAMPLE_POST)


def build_blog(source: str, output: str) -> int:
    """Build the blog and return the number of posts generated."""
    source = os.path.abspath(source)
    output = os.path.abspath(output)

    # Load config
    config = _load_config(source)

    # Find posts
    posts_dir = os.path.join(source, "posts")
    if not os.path.isdir(posts_dir):
        raise FileNotFoundError(f"No 'posts' directory found in {source}")

    posts = []
    for fname in sorted(os.listdir(posts_dir)):
        if fname.endswith(".md"):
            filepath = os.path.join(posts_dir, fname)
            post = parse_markdown_file(filepath)
            if post:
                posts.append(post)

    # Sort by date descending
    posts.sort(key=lambda p: p.get("date", ""), reverse=True)

    # Set up Jinja2
    env = Environment(loader=FileSystemLoader(TEMPLATE_DIR))
    env.globals["site"] = config

    # Clean output
    if os.path.exists(output):
        shutil.rmtree(output)
    os.makedirs(output)

    # Copy static files
    _copy_static(output)

    # Generate post pages
    post_template = env.get_template("post.html")
    for post in posts:
        slug = post.get("slug", "untitled")
        post_dir = os.path.join(output, slug)
        os.makedirs(post_dir, exist_ok=True)
        html = post_template.render(post=post, site=config, posts=posts)
        with open(os.path.join(post_dir, "index.html"), "w", encoding="utf-8") as f:
            f.write(html)

    # Generate index
    index_template = env.get_template("index.html")
    html = index_template.render(posts=posts, site=config)
    with open(os.path.join(output, "index.html"), "w", encoding="utf-8") as f:
        f.write(html)

    # Generate archive
    archive_template = env.get_template("archive.html")
    tags = _collect_tags(posts)
    html = archive_template.render(posts=posts, tags=tags, site=config)
    with open(os.path.join(output, "archive.html"), "w", encoding="utf-8") as f:
        f.write(html)

    # Generate RSS feed
    feed_xml = generate_feed(posts, config)
    with open(os.path.join(output, "feed.xml"), "w", encoding="utf-8") as f:
        f.write(feed_xml)

    # Generate sitemap
    sitemap_xml = generate_sitemap(posts, config)
    with open(os.path.join(output, "sitemap.xml"), "w", encoding="utf-8") as f:
        f.write(sitemap_xml)

    return len(posts)


def _load_config(source: str) -> dict:
    """Load blog configuration from config.yml."""
    config = dict(DEFAULT_CONFIG)
    config_path = os.path.join(source, "config.yml")
    if os.path.exists(config_path):
        with open(config_path, encoding="utf-8") as f:
            user_config = yaml.safe_load(f) or {}
        config.update(user_config)
    return config


def _copy_static(output: str) -> None:
    """Copy static files to output directory."""
    dest = os.path.join(output, "static")
    if os.path.isdir(STATIC_DIR):
        shutil.copytree(STATIC_DIR, dest)
    # Also copy user static files
    user_static = os.path.join(os.path.dirname(output), "static")
    if os.path.isdir(user_static):
        for item in os.listdir(user_static):
            src = os.path.join(user_static, item)
            dst = os.path.join(dest, item)
            if os.path.isfile(src):
                shutil.copy2(src, dst)


def _collect_tags(posts: list[dict]) -> dict[str, list[dict]]:
    """Collect all tags and their associated posts."""
    tags: dict[str, list[dict]] = {}
    for post in posts:
        for tag in post.get("tags", []):
            tags.setdefault(tag, []).append(post)
    return dict(sorted(tags.items()))


_SAMPLE_POST = """---
title: Hello World
date: 2024-01-15
tags: [intro, markdown]
description: My first post with MarkdownBlog
---

# Hello World

Welcome to your new blog! This is a sample post to get you started.

## Writing in Markdown

You can use all standard Markdown features:

- **Bold text**
- *Italic text*
- [Links](https://example.com)
- `inline code`

### Code Blocks

```python
def greet(name: str) -> str:
    return f"Hello, {name}!"
```

### Lists

1. First item
2. Second item
3. Third item

> This is a blockquote. Use it for callouts and highlights.

Enjoy blogging with MarkdownBlog!
"""
