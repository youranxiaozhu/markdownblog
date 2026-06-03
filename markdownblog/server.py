"""Development server with live reload."""

from __future__ import annotations

import http.server
import os
import threading
import time

from rich.console import Console

console = Console()

try:
    from watchdog.observers import Observer
    from watchdog.events import FileSystemEventHandler

    HAS_WATCHDOG = True
except ImportError:
    HAS_WATCHDOG = False


class _RebuildHandler(FileSystemEventHandler):
    """Watches for file changes and triggers a rebuild."""

    def __init__(self, source: str, output: str) -> None:
        self.source = source
        self.output = output
        self._last_build = 0.0

    def on_modified(self, event) -> None:
        if event.is_directory:
            return
        # Debounce: ignore if built less than 1 second ago
        if time.time() - self._last_build < 1.0:
            return
        if event.src_path.endswith((".md", ".yml", ".html", ".css", ".js")):
            self._last_build = time.time()
            self._rebuild()

    def _rebuild(self) -> None:
        from markdownblog.builder import build_blog

        try:
            console.print("[cyan]Rebuilding...[/cyan]")
            count = build_blog(self.source, self.output)
            console.print(f"[green]Rebuilt {count} posts[/green]")
        except Exception as exc:
            console.print(f"[red]Rebuild error:[/red] {exc}")


def run_server(source: str, port: int = 8000) -> None:
    """Run a development server with optional live reload."""
    source = os.path.abspath(source)
    output = os.path.join(source, "_site")

    # Initial build
    from markdownblog.builder import build_blog

    count = build_blog(source, output)
    console.print(f"[green]Built {count} posts[/green]")

    # Set up file watcher
    observer = None
    if HAS_WATCHDOG:
        handler = _RebuildHandler(source, output)
        observer = Observer()
        posts_dir = os.path.join(source, "posts")
        if os.path.isdir(posts_dir):
            observer.schedule(handler, posts_dir, recursive=True)
        observer.schedule(handler, source, recursive=False)
        observer.start()
        console.print("[cyan]Live reload enabled (watching for changes)[/cyan]")
    else:
        console.print("[yellow]Install 'watchdog' for live reload: pip install watchdog[/yellow]")

    # Start HTTP server
    os.chdir(output)
    handler = http.server.SimpleHTTPRequestHandler
    httpd = http.server.HTTPServer(("", port), handler)

    console.print(f"[green]Serving at http://localhost:{port}[/green]")
    console.print("Press Ctrl+C to stop")

    try:
        httpd.serve_forever()
    finally:
        if observer:
            observer.stop()
            observer.join()
        httpd.shutdown()
