# MarkdownBlog

Zero-config Markdown blog engine. Drop your `.md` files into a folder, run one command, and get a fully styled blog with RSS feed, sitemap, and dark mode.

## Features

- **Zero configuration** — works out of the box with sensible defaults
- **YAML front matter** — title, date, tags, description in every post
- **Syntax highlighting** — fenced code blocks with Pygments
- **RSS & Atom feed** — auto-generated `feed.xml`
- **Sitemap** — auto-generated `sitemap.xml`
- **Dark mode** — built-in toggle with system preference detection
- **Live reload** — file watcher rebuilds on save
- **Table of contents** — auto-generated from headings
- **Reading time** — estimated per post
- **Tag pages** — posts grouped by tag on the archive page

## Installation

```bash
pip install markdownblog
```

Or from source:

```bash
git clone https://github.com/zhuchaojie/markdownblog.git
cd markdownblog
pip install -e .
```

## Quick Start

### Initialize a new blog

```bash
markdownblog init my-blog
cd my-blog
```

This creates:

```
my-blog/
├── config.yml
├── posts/
│   └── hello-world.md
├── static/
└── _site/
```

### Write a post

Create a new Markdown file in `posts/`:

```markdown
---
title: My Second Post
date: 2024-02-01
tags: [python, tutorial]
description: A short description for search engines.
---

# My Second Post

Write your content here using standard Markdown.
```

### Build the site

```bash
markdownblog build
```

Output goes to `_site/` by default. Customize with `--output`:

```bash
markdownblog build --output public
```

### Preview locally

```bash
markdownblog serve
```

Opens `http://localhost:8000` with live reload — edits to posts or config trigger an automatic rebuild.

## Project Structure

```
markdownblog/
├── markdownblog/
│   ├── __init__.py
│   ├── cli.py              # Click CLI (build, serve, init)
│   ├── builder.py          # Core build pipeline
│   ├── markdown_parser.py  # Front matter + Markdown → HTML
│   ├── feed.py             # RSS 2.0 feed generator
│   ├── sitemap.py          # sitemap.xml generator
│   ├── server.py           # Dev server with live reload
│   └── templates/          # Jinja2 HTML templates
├── example/                # Sample blog
├── pyproject.toml
├── requirements.txt
├── LICENSE
└── README.md
```

## Configuration

Edit `config.yml` in your blog root:

```yaml
title: My Blog
description: A blog about code
author: Your Name
url: https://yourblog.com
language: en
posts_per_page: 10
date_format: "%B %d, %Y"
syntax_theme: monokai
```

## CLI Reference

| Command                    | Description                        |
|----------------------------|------------------------------------|
| `markdownblog init [dir]`  | Initialize a new blog              |
| `markdownblog build`       | Build the site from Markdown files |
| `markdownblog serve`       | Start dev server with live reload  |

## License

MIT
