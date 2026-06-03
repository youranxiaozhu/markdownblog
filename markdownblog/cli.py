"""CLI entry point for MarkdownBlog."""

import os
import sys

import click
from rich.console import Console

console = Console()


@click.group()
@click.version_option(version="1.0.0", prog_name="markdownblog")
def main() -> None:
    """MarkdownBlog - Zero-config Markdown blog engine."""


@main.command()
@click.argument("directory", default=".")
def init(directory: str) -> None:
    """Initialize a new blog in the given directory."""
    from markdownblog.builder import init_blog

    try:
        init_blog(directory)
        console.print(f"[green]Blog initialized in {os.path.abspath(directory)}[/green]")
        console.print("  Edit config.yml and add posts to posts/")
        console.print("  Run 'markdownblog build' to generate, 'markdownblog serve' to preview")
    except Exception as exc:
        console.print(f"[red]Error:[/red] {exc}")
        sys.exit(1)


@main.command()
@click.option("--source", "-s", default=".", help="Source directory with config.yml")
@click.option("--output", "-o", default="_site", help="Output directory")
def build(source: str, output: str) -> None:
    """Build the blog from Markdown files."""
    from markdownblog.builder import build_blog

    try:
        count = build_blog(source, output)
        console.print(f"[green]Built {count} posts -> {output}/[/green]")
    except Exception as exc:
        console.print(f"[red]Build error:[/red] {exc}")
        sys.exit(1)


@main.command()
@click.option("--port", "-p", default=8000, help="Port to serve on")
@click.option("--source", "-s", default=".", help="Source directory")
def serve(port: int, source: str) -> None:
    """Start a development server with live reload."""
    from markdownblog.server import run_server

    try:
        run_server(source, port)
    except KeyboardInterrupt:
        console.print("\n[cyan]Server stopped.[/cyan]")
    except Exception as exc:
        console.print(f"[red]Server error:[/red] {exc}")
        sys.exit(1)


if __name__ == "__main__":
    main()
