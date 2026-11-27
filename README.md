# Ceratec Central Park Kharadi (https://ceratecentralpark.com)

Static HTML/CSS/JS landing site and guide hub for Ceratec Central Park by Ceratec Group, Awhalwadi, Kharadi, Pune. Built from the master checklist in `Realestate-website-checklists`.

```bash
bash scripts/build_all.sh       # rebuild pages, minify/trim CSS and JS, run the QA checks
python3 scripts/build_site.py   # pages only
bash scripts/optimize.sh        # CSS and JS only (needs: npm i esbuild purgecss; set TOOLS to that folder)
python3 scripts/qa.py . "Ceratec|Kharadi"
```
Facts and copy live in `scripts/content.py`; layout in `scripts/build_site.py`; CSS and JS sources in `scripts/src/` (the files served from `css/` and `js/` are generated). After any change bump `VER` in `content.py`.

## TODO: facts we do not have yet (nothing was invented)
| Item | Where to add it |
|---|---|
| Relationship manager email (name Ravindra Kagade and phone 9022062585 are set) | `scripts/src/js/config.js` |
| MahaRERA registration number | FAQ, RERA guide and footer text in `content.py` / `build_site.py`; add `identifier` to the schema |
| Possession date | FAQ |
| Floor plans, master plan, renders, gallery, brochure PDF | Add images under `images/`, then add a gallery and floor-plan sections; the home page has no project images yet |
| Gallery images | The six amenity images in `images/gallery/*-placeholder*.webp` are Gateway to Europe renders used as placeholders. Replace them with Ceratec Central Park renders or photos (keep the captions truthful) before launch |
| Final amenity list (25) | The 25 amenities are copied from the Gateway to Europe project as a placeholder; replace with the real Ceratec list from the brochure (`AMENITIES` and `AMEN_ICONS`) |
| Whether "26 acres, 26 towers" is the whole Greater Kharadi development or Central Park alone | Overview and FAQ copy |
| Whether prices are all-inclusive, and what the token benefits mean in practice | Price list and token guides |
| Street address, pincode, verified map pin | Schema and location block (the map pin comes from the project's Google Maps listing) |
| Permission to publish the developer's launch material and prices | Developer |

## Deploy
1. Create a GitHub repo, push `main`, connect it to the Hostinger website for ceratecentralpark.com (auto-deploy), or upload a zip of the site without `.git`, `scripts/` and `*.md`.
2. Check `/`, `/blog/`, `/sitemap.xml`, `/robots.txt` return 200 and the live title matches.
3. Search Console: add the Domain property (DNS TXT), submit `sitemap.xml`, request indexing for the home page and the project pages.

## Note on the launch advertisements
`images/promo/` holds the developer's three launch ads (pricing, Gold Token, Platinum Token), shown under the hero. The artwork itself contains spelling slips ("ACERS", "BENIFIT"); ask the developer for corrected files and replace the images (same file names) when they arrive.

## Audit and policies
- Run `python3 scripts/audit_seo.py` after every build; it must print `AUDIT PASSED: 0 problems`.
- `/privacy-policy/` and `/cookie-policy/` (copy in `scripts/legal.py`) describe what the site does today. Update them, and add a consent banner, before adding analytics, ad pixels or a chat widget. Have a lawyer review before launch.
- CSS/JS `?v=` is a hash of the source files (`_ver()` in `content.py`). Sitemap `<lastmod>` comes from `scripts/lastmod.json` (content hashes); commit that file.
- Images are cached for a year: when you replace an image, give it a new file name.
- Also run `python3 scripts/audit_deep.py`. Add `public/` verification tags (Google Search Console TXT in DNS, Bing) after deploy.
- Speed check: Lighthouse against a gzip-enabled server; do not animate above-the-fold content.
