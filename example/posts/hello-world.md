---
title: Hello World
date: 2024-01-15
tags: [intro, markdown, tutorial]
description: Getting started with MarkdownBlog — your zero-config blog engine.
---

# Hello World

Welcome to your new blog! This sample post demonstrates what MarkdownBlog can do.

## Why MarkdownBlog?

MarkdownBlog lets you write posts in plain Markdown with zero configuration:

- **No database** — just `.md` files in a `posts/` folder
- **No build setup** — run `markdownblog build` and you're done
- **Live reload** — `markdownblog serve` watches for changes automatically

## Markdown Features

All standard Markdown features are supported:

- **Bold** and *italic* text
- [Links](https://example.com)
- `inline code`
- Images: `![alt](url)`

### Code Blocks

```python
def greet(name: str) -> str:
    return f"Hello, {name}! Welcome to MarkdownBlog."
```

### Tables

| Feature       | Status |
|---------------|--------|
| RSS Feed      | Done   |
| Sitemap       | Done   |
| Dark Mode     | Done   |
| Syntax Highlight | Done |

### Blockquotes

> MarkdownBlog is the fastest way to go from Markdown files to a live blog.

## Getting Started

1. Edit `config.yml` with your blog details
2. Add new `.md` files to `posts/`
3. Run `markdownblog build` to generate the site
4. Run `markdownblog serve` to preview locally

Happy blogging!
