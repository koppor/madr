#!/usr/bin/env bash
# This release has no docs/ folder for a homepage: README.md is the homepage.
# Assembles site-docs/ (docs_dir in mkdocs.yml); run it before "zensical serve" or "zensical build".
set -euo pipefail
rm -rf site-docs
mkdir site-docs
cp README.md site-docs/index.md
cp CHANGELOG.md site-docs/
cp -r docs template homepage/* site-docs/
