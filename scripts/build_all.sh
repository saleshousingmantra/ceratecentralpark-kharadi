#!/usr/bin/env bash
# Rebuilds all pages, then optimises the CSS and JS.
set -e
cd "$(dirname "$0")/.."
python3 scripts/make_cards.py
python3 scripts/build_site.py
bash scripts/optimize.sh
python3 scripts/qa.py | tail -4
