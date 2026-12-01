"""MkDocs-only hook: warn when this site is previewed with `mkdocs serve`.

This site is built and deployed with Zensical (see the GitHub Actions
workflow under .github/workflows/docs.yml). MkDocs renders it differently --
most visibly it does not rewrite relative <iframe src> paths the way
Zensical does, which breaks embedded content on any page that uses one. This
site has no such pages today (its iframes are all absolute YouTube embeds in
docs/videos.md), but the warning is kept so the gap doesn't go unnoticed if
that changes, and for consistency with the other Zensical-migrated sites in
this fleet.

Zensical does not run `hooks:` from mkdocs.yml, so this only ever runs under
MkDocs. The warning is emitted for `serve` only, never for `build`, so that
`mkdocs build --strict` (the authoritative check) still passes cleanly.
"""

import logging
import sys

log = logging.getLogger("mkdocs.hooks.serve-warning")

# One logical line per sentence group, no manual padding: in a terminal MkDocs'
# log formatter wraps each line to the window width and indents continuation
# lines itself, so hand-aligned text would end up double-indented.
MESSAGE = (
    "You are running `mkdocs serve`, but this site is built and deployed "
    "with Zensical.\n"
    "MkDocs renders it differently: it does not rewrite relative <iframe src> "
    "paths the way Zensical does, which would break any embedded content "
    "that relies on it.\n"
    "Use `zensical serve` from the `zensical` conda env instead."
)


def _subcommand():
    """The mkdocs subcommand actually typed: the first non-option argument."""
    return next((arg for arg in sys.argv[1:] if not arg.startswith("-")), None)


def on_startup(command, dirty):
    # `mkdocs serve --clean` reports command == "build", so also check argv.
    if command == "serve" or _subcommand() == "serve":
        log.warning(MESSAGE)
