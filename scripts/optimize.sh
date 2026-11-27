#!/usr/bin/env bash
# Minifies and trims the CSS and JS that the site serves. Sources live in scripts/src/.
# One-time setup:  npm i esbuild purgecss   (anywhere; set TOOLS to that folder, default /tmp/axe)
set -e
cd "$(dirname "$0")/.."
T="${TOOLS:-/tmp/axe}/node_modules/.bin"
mkdir -p css js
# Home page: the whole stylesheet, minified
$T/esbuild scripts/src/css/style.css --minify --log-level=error --outfile=css/style.css
# Guide pages: only the rules those pages use (PurgeCSS), plus the guide styles, minified
$T/purgecss --css scripts/src/css/style.css --content 'blog/**/*.html' 'sitemap/index.html' '404.html' 'thank-you/index.html' scripts/src/js/blog.js \
  --safelist show open hide on in active is-scrolled is-invalid empty --output /tmp/gte-purged >/dev/null
cat /tmp/gte-purged/style.css scripts/src/css/blog.css > /tmp/gte-blog-all.css
$T/esbuild /tmp/gte-blog-all.css --minify --log-level=error --outfile=css/blog.css
# JavaScript
for f in config form dropdown app extras blog; do $T/esbuild scripts/src/js/$f.js --minify --log-level=error --outfile=js/$f.js; done
echo "css: $(wc -c < css/style.css) / $(wc -c < css/blog.css) bytes; js: $(cat js/*.js | wc -c) bytes"
