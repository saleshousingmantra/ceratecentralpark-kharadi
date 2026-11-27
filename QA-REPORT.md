# QA report (28 Nov 2026)

- 22 pages built: home, guides hub, 3 category pages, 15 guides, site map, thank-you, 404. `sitemap.xml` lists 20 indexable URLs; site map, thank-you and 404 are `noindex`.
- `scripts/qa.py`: 0 problems (titles at most 60, descriptions at most 160, unique, one H1 with brand or locality, canonical, `en-IN`, JSON-LD parses, FAQ schema equals visible FAQ, every link resolves, tags balanced).
- Accessibility (axe, WCAG A and AA plus best practice): 0 violations on the home page, hub, price list, 2 BHK page and token guide.
- Phone and desktop browser tests at 360, 390 and 1280 px: no horizontal scroll, no console errors, no failed requests. The popup stays closed until clicked; the dropdown shows carpet areas and the home-type buttons preselect it.
- Speed (phone, slow 4G, 4x slower CPU, local server): first paint 1.2 s, largest paint 2.0 s, layout shift 0, 233 KB over 10 requests.
- Not measured: a live submission to Supabase (no test lead sent), Lighthouse, real-user speed, Search Console data.
