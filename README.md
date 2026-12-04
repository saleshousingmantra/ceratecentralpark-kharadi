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
| Brochure PDF | Not available publicly; the site links to the brochure guide only |
| Permission to use the "Codename Greater Kharadi" presenter | Images in `images/project/`, `images/plans/`, `images/map/` and the amenity list, distances and project facts come from a 16-page presenter marked "INTERNAL TRAINING PURPOSES ONLY". Get the developer's written permission before the site goes live; otherwise remove those images and facts |
| Plan names and areas | The presenter labels the 858 sq ft plan "2.5 BHK" while the launch ads call it "3 BHK Smart"; its smaller duplex is 1,358 sq ft, inside the 1,344 to 1,850 range in the config. Captions avoid the conflicting labels; confirm with the developer |
| Plan figures that do not add up | The 3 BHK Garden plan (1,219 sq ft) prints a flat carpet of 87.27 sq m, but 87.27 + 10.42 balcony + 15.10 terrace is 112.79 sq m, not the printed 113.23 (87.71 would add up, as in the 1,056 sq ft plan). Pages show the printed figures and do not add them; ask the developer for a corrected drawing |
| Distances and project facts | `DISTANCES`, `AMEN_GROUPS` and the overview facts (3,122 residences, 2.5 lakh sq ft podium, 7 clubhouses, 24 m road frontage, school within the project, retail avenue, water treatment plant) are the developer's figures, labelled "approximate" or "as described by the developer" |
| Whether prices are all-inclusive, and what the token benefits mean in practice | Price list and token guides |
| Street address, pincode, verified map pin | Schema and location block (the map pin comes from the project's Google Maps listing) |
| Permission to publish the developer's launch material and prices | Developer |

## Scheduled release of guides
`scripts/blog_schedule.json` lists the guides that go live on a future date (UTC). Guides not listed are live from the start. Until its date a guide has no page, no hub card, no sitemap entry and no card image, and every link to it is dropped or unwrapped by `build_site.py`. The 33 core guides are live now; 13 more go live on each of 2026-12-05, 06 and 07 and the last 12 on 2026-12-08.
To release the day's guides: `bash scripts/build_all.sh` (needs `npm i esbuild purgecss` in `TOOLS`, default `/tmp/axe`), run `python3 scripts/audit_seo.py`, commit and push to `main` (Hostinger deploys on push). Dry run for another date: `BLOG_DATE=2026-12-08 bash scripts/build_all.sh`, then rebuild without it. To change the plan, edit the JSON and rebuild.

## Deploy
1. Create a GitHub repo, push `main`, connect it to the Hostinger website for ceratecentralpark.com (auto-deploy), or upload a zip of the site without `.git`, `scripts/` and `*.md`.
2. Check `/`, `/blog/`, `/sitemap.xml`, `/robots.txt` return 200 and the live title matches.
3. Search Console: add the Domain property (DNS TXT), submit `sitemap.xml`, request indexing for the home page and the project pages.

## Note on the launch advertisements
`images/promo/` holds the developer's three launch ads (pricing, Gold Token, Platinum Token), shown under the hero. The artwork itself contains spelling slips ("ACERS", "BENIFIT"); ask the developer for corrected files and replace the images (same file names) when they arrive. The "www.ceratecgroup.com" line at the bottom of each ad was edited out of the images (inpainted), and the files were renamed to `*-offer.webp` so cached copies are not served.

## Audit and policies
- Run `python3 scripts/audit_seo.py` after every build; it must print `AUDIT PASSED: 0 problems`.
- `/privacy-policy/` and `/cookie-policy/` (copy in `scripts/legal.py`) describe what the site does today. Update them, and add a consent banner, before adding analytics, ad pixels or a chat widget. Have a lawyer review before launch.
- CSS/JS `?v=` is a hash of the source files (`_ver()` in `content.py`). Sitemap `<lastmod>` comes from `scripts/lastmod.json` (content hashes); commit that file.
- Images are cached for a year: when you replace an image, give it a new file name.
- Also run `python3 scripts/audit_deep.py`. Add `public/` verification tags (Google Search Console TXT in DNS, Bing) after deploy.
- Speed check: Lighthouse against a gzip-enabled server; do not animate above-the-fold content.

## Guide depth (scripts/extra2.py)
`scripts/extra2.py` holds the later additions that bring every guide to 500+ words of article text; `extra.py` merges them into `EXTRA`, and `build_site.py` places them before each guide's closing call to action. Facts come only from the developer's launch material already on the site; the rest is buyer guidance and arithmetic on listed prices. With every scheduled guide released (`BLOG_DATE=2026-12-08`) the 84 guides range from 502 to about 1,100 words (average about 613).
