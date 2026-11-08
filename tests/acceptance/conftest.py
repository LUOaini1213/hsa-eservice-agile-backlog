"""Fixtures for the executable acceptance criteria.

The prototype is served from a local directory (default: prototype/, override
with PROTOTYPE_DIR, which the mutation check uses) by a throwaway HTTP server,
and driven with Playwright's Chromium. Nothing is fetched from the internet:
the prototype is static HTML, CSS and ES modules.
"""
from __future__ import annotations

import functools
import http.server
import os
import pathlib
import threading

import pytest
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parents[2]


class _QuietHandler(http.server.SimpleHTTPRequestHandler):
    extensions_map = {**http.server.SimpleHTTPRequestHandler.extensions_map, ".js": "text/javascript"}

    def log_message(self, *args):  # keep test output readable
        pass


@pytest.fixture(scope="session")
def prototype_url():
    root = pathlib.Path(os.environ.get("PROTOTYPE_DIR", ROOT / "prototype")).resolve()
    if not (root / "index.html").exists():
        raise FileNotFoundError(f"No prototype at {root}")
    handler = functools.partial(_QuietHandler, directory=str(root))
    server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    try:
        yield f"http://127.0.0.1:{server.server_address[1]}/index.html"
    finally:
        server.shutdown()
        server.server_close()


@pytest.fixture(scope="session")
def browser():
    with sync_playwright() as pw:
        b = pw.chromium.launch()
        try:
            yield b
        finally:
            b.close()


@pytest.fixture
def ctx():
    """Per-scenario scratch state shared between steps."""
    return {"questions_answered": 0}


@pytest.fixture
def page(browser, prototype_url):
    context = browser.new_context(base_url=prototype_url)
    context.grant_permissions(["clipboard-read", "clipboard-write"], origin=prototype_url.rsplit("/", 1)[0])
    # Record print requests instead of opening a dialog.
    context.add_init_script("window.__printRequests = 0; window.print = () => { window.__printRequests += 1; };")
    pg = context.new_page()
    errors: list[str] = []
    pg.on("pageerror", lambda e: errors.append(str(e)))
    pg.set_default_timeout(5000)
    yield pg
    context.close()
    assert not errors, f"JavaScript errors in the prototype: {errors}"
