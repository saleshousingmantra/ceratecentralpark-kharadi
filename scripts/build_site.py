# -*- coding: utf-8 -*-
"""Builds every page of ceratecentralpark.com from scripts/content.py, using the United Athila layout and styles.
Run:  python3 scripts/build_site.py"""
import json, os, re, html
from PIL import Image
from content import *
from extra import EXTRA
import legal

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
E = html.escape
OG = DOMAIN + "/images/og-image.jpg"
SPRITE = open(os.path.join(ROOT, "scripts", "sprite.html"), encoding="utf8").read()
PHONE = "9022062585"
TEL = "tel:+91" + PHONE


def slim(text):
    """Drop unused sprite icons and indentation (HTML here has no <pre> or <textarea>)."""
    used = set(re.findall(r'href="#(i-[a-z0-9-]+)"', text))
    def keep(m):
        return m.group(0) if m.group(1) in used else ""
    text = re.sub(r'<symbol id="(i-[a-z0-9-]+)".*?</symbol>\s*', keep, text, flags=re.S)
    text = re.sub(r"\n[ \t]+", "\n", text)
    return re.sub(r"\n{2,}", "\n", text)


def drop_unpublished(text):
    """Guides that are not due yet have no page: drop their cards and list items and unwrap links to them."""
    for g in UNPUBLISHED:
        q = re.escape(f"/blog/{CATS[g['cat']][0]}/{g['slug']}/")
        href = r'href="%s(?:#[^"]*)?"' % q
        text = re.sub(r'<li class="gl-card">\s*<a [^>]*%s(?:(?!</li>).)*</li>' % href, "", text, flags=re.S)
        text = re.sub(r'<a class="gcard[^"]*"[^>]*%s.*?</a>' % href, "", text, flags=re.S)
        text = re.sub(r'<li>\s*<a %s>(?:(?!</li>).)*</li>' % href, "", text, flags=re.S)
        text = re.sub(r'<a [^>]*%s[^>]*>(.*?)</a>' % href, r"\1", text, flags=re.S)
    return text


def w(path, text):
    full = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    if path.endswith(".html") and UNPUBLISHED:
        text = drop_unpublished(text)
    open(full, "w", encoding="utf-8").write(slim(text) if path.endswith(".html") else text)


_dim = {}
def dims(src):
    if src not in _dim:
        _dim[src] = Image.open(os.path.join(ROOT, src.lstrip("/"))).size
    return _dim[src]


def img(src, alt, cls="", sizes="100vw", eager=False, extra=""):
    base = src[:-5]
    fw, h = dims(src)
    ss = [f"{base}-{v}.webp {v}w" for v in (480, 640, 800) if v < fw and os.path.exists(os.path.join(ROOT, f"{base}-{v}.webp".lstrip("/")))]
    ss.append(f"{src} {fw}w")
    load = 'fetchpriority="high" decoding="async"' if eager else 'loading="lazy" decoding="async"'
    c = f' class="{cls}"' if cls else ""
    return f'<img{c} src="{src}" srcset="{", ".join(ss)}" sizes="{sizes}" width="{fw}" height="{h}" alt="{E(alt, True)}" {load} {extra}>'.replace("  ", " ")


def A(desc):
    return f"{SHORT}, Pune: {desc}"


def ic(n, cls="ic"):
    return f'<svg class="{cls}" aria-hidden="true"><use href="#i-{n}"/></svg>'


EMBLEM = ('<svg class="emblem" viewBox="0 0 64 64" aria-hidden="true" focusable="false"><rect width="64" height="64" rx="15" fill="#8e0f1c"/>'
          '<path d="M44 22a15 15 0 1 0 0 20" fill="none" stroke="#e6bf68" stroke-width="6.5" stroke-linecap="round"/><rect x="29" y="29" width="6" height="6" rx="1" fill="#e6bf68" transform="rotate(45 32 32)"/></svg>')


def emblem(cls):
    return EMBLEM.replace('class="emblem"', f'class="{cls}"')


LOGO_RED = '<img class="brand-logo" src="/images/logo/ceratec-logo-red.webp" width="219" height="120" alt="Ceratec Central Park Greater Kharadi by Ceratec Group">'
LOGO_WHITE = '<img class="brand-logo" src="/images/logo/ceratec-logo-white.webp" width="219" height="120" alt="Ceratec Central Park Greater Kharadi by Ceratec Group">'


def brand(cls="brand", href="/"):
    if "footer" in cls:
        return f'<a href="{href}" class="{cls}">{LOGO_WHITE}<span class="bt"><small>Ceratec</small><b>Central Park Kharadi</b></span></a>'
    return f'<a href="{href}" class="{cls}" aria-label="{NAME} home">{LOGO_RED}<span class="bt"><b>Ceratec Central Park</b></span></a>'


# ------------------------------------------------------------------ head
def head(title, desc, path, jsonld, robots="index, follow, max-image-preview:large, max-snippet:-1, max-video-preview:-1", og_image=OG, type_="website", blog=False, preload="", keywords=None, og_alt=None):
    url = DOMAIN + path
    og_alt = og_alt or f"{SHORT}: 2, 3 and 4.5 BHK homes by {DEV}"
    assert len(title) <= 60, (len(title), title)
    assert len(desc) <= 160, (len(desc), desc)
    ld = "\n".join(f'<script type="application/ld+json">{json.dumps(j, ensure_ascii=False, separators=(",", ":"))}</script>' for j in jsonld)
    cssfile = "blog" if blog else "style"
    kw = keywords or ", ".join([re.sub(r"\s*\|.*$", "", title), "Ceratec Central Park Greater Kharadi", "Ceratec Central Park", "flats in Kharadi Pune", "Ceratec Group", "Awhalwadi Kharadi"])
    lat, lon = MAPQ.split(",")
    place_tags = f'<meta property="place:location:latitude" content="{lat}">\n<meta property="place:location:longitude" content="{lon}">\n' if path == "/" else ""
    return f"""<!DOCTYPE html>
<html lang="en-IN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{E(title)}</title>
<meta name="description" content="{E(desc, True)}">
<meta name="author" content="{DEV}">
<meta name="keywords" content="{E(kw, True)}">
<meta name="robots" content="{robots}">
<meta name="theme-color" content="#8e0f1c">
<meta name="format-detection" content="telephone=yes">
<link rel="canonical" href="{url}">
<link rel="alternate" hreflang="en-IN" href="{url}">
<link rel="alternate" hreflang="x-default" href="{url}">
<meta name="geo.region" content="IN-MH">
<meta name="geo.placename" content="Awhalwadi, Kharadi, Pune, Maharashtra">
<meta name="geo.position" content="{lat};{lon}">
<meta name="ICBM" content="{lat}, {lon}">
{place_tags}<meta property="og:type" content="{type_}">
<meta property="og:locale" content="en_IN">
<meta property="og:site_name" content="{NAME}">
<meta property="og:title" content="{E(title, True)}">
<meta property="og:description" content="{E(desc, True)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{og_image}">
<meta property="og:image:secure_url" content="{og_image}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{E(og_alt, True)}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{E(title, True)}">
<meta name="twitter:description" content="{E(desc, True)}">
<meta name="twitter:image" content="{og_image}">
<meta name="twitter:image:alt" content="{E(og_alt, True)}">
<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="icon" type="image/png" sizes="192x192" href="/images/icon-192.png">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="manifest" href="/manifest.webmanifest">
<link rel="preconnect" href="https://rgzpytocxhjzxsopkrmu.supabase.co" crossorigin>
{preload}<link rel="preload" as="font" type="font/woff2" crossorigin href="/fonts/montserrat-variable.woff2">
<link rel="preload" as="font" type="font/woff2" crossorigin href="/fonts/inter-variable.woff2">
<link rel="stylesheet" href="/css/{cssfile}.css?v={VER}">
<script>document.documentElement.classList.add("js");</script>
{ld}
</head>
"""


ORG_ID = DOMAIN + "/#organization"
def org():
    return {"@type": ["RealEstateAgent", "Organization"], "@id": ORG_ID, "name": f"{NAME} by {DEV}", "url": DOMAIN + "/",
            "logo": DOMAIN + "/images/icon-512.png", "image": OG, "priceRange": f"{PRICE_FROM} - {PRICE_TO}",
            "address": {"@type": "PostalAddress", "streetAddress": "Awhalwadi, Kharadi", "addressLocality": "Pune", "addressRegion": "Maharashtra", "addressCountry": "IN"},
            "areaServed": {"@type": "City", "name": "Pune"}, "geo": {"@type": "GeoCoordinates", "latitude": float(MAPQ.split(",")[0]), "longitude": float(MAPQ.split(",")[1])}, 
            "contactPoint": [{"@type": "ContactPoint", "telephone": "+91" + PHONE, "url": DOMAIN + "/#contact", "contactType": "sales", "areaServed": "IN", "availableLanguage": ["English", "Hindi", "Marathi"]}]}


def crumbs(items):
    return {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": DOMAIN + p} for i, (n, p) in enumerate(items)]}


# ------------------------------------------------------------------ shared blocks
def header(blog=False):
    if blog:
        items = [("Home", "/"), ("Guides", "/blog/"), ("Pricing", "/#configurations"), ("Offers", "/#offers"), ("Location", "/#location"), ("Contact", "/#contact")]
    else:
        items = [("Pricing", "#configurations"), ("Offers", "#offers"), ("Overview", "#overview"), ("Amenities", "#amenities"), ("Gallery", "#gallery"), ("Location", "#location"), ("Guides", "/blog/"), ("Contact", "#contact")]
    cur = ' aria-current="page"'
    lis = "".join(f'<li><a href="{h}"{cur if (blog and n == "Guides") else ""}>{n}</a></li>' for n, h in items)
    return f"""{SPRITE if blog else ""}<a class="skip-link" href="#main">Skip to content</a>
<header class="site-header nav" id="top">
  <div class="container header-inner">
    {brand("brand", "/" if blog else "#top")}
    <nav class="main-nav" id="mainNav" aria-label="Primary"><ul>{lis}</ul></nav>
    <button class="nav-toggle" id="navToggle" aria-label="Open menu" aria-expanded="false" aria-controls="mainNav"><span></span><span></span><span></span></button>
  </div>
</header>"""


def interest_select(sid):
    opts = '<option value="">Select type</option>' + "".join(f'<option value="{c["g"]}" data-sub="{c["sub"]}">{c["g"]}</option>' for c in GROUPS) + '<option value="Not sure yet" data-sub="We will help you choose">Not sure yet</option>'
    return f'<select id="{sid}" name="interest" required>{opts}</select>'


def form(p, form_id, button, title=None, consent='By submitting you agree to be contacted. See our <a href="/privacy-policy/">Privacy Policy</a>.'):
    t = f'<p class="ct" id="{p}FormTitle">{title}</p>' if title else ""
    meta = (f'<div class="form-meta"><span>{ic("building")}<span><small>Project</small><b data-config-text="PROJECT_NAME">{SHORT}</b></span></span>'
            f'<span>{ic("user")}<span><small>Relationship Manager</small><b data-config-text="DEFAULT_MANAGER_NAME">Ravindra Kagade</b></span></span></div>')
    fields = ""
    for nm, lab, extra in (("name", "Full name", 'type="text" autocomplete="name" required minlength="3" placeholder="Your full name"'),
                           ("phone", "Mobile number", 'type="tel" inputmode="numeric" autocomplete="tel" required maxlength="10" placeholder="10-digit mobile"'),
                           ("email", "Email", 'type="email" autocomplete="email" required placeholder="you@mail.com"')):
        fields += f'<div class="field"><label for="{p}-{nm}">{lab}</label><input id="{p}-{nm}" name="{nm}" {extra}><span class="field-error" id="{p}-{nm}-error" aria-live="polite"></span></div>'
    fields += f'<div class="field"><label for="{p}-interest">Interested in</label>{interest_select(p + "-interest")}<span class="field-error" id="{p}-interest-error" aria-live="polite"></span></div>'
    return (f'<form class="lead-form" id="{form_id}" novalidate>{t}{meta}<div class="field-grid">{fields}</div>'
            '<input type="hidden" name="project"><input type="hidden" name="developer"><input type="hidden" name="manager_name"><input type="hidden" name="manager_email">'
            '<input type="hidden" name="source"><input type="hidden" name="source_link">'
            f'<button type="submit" class="btn btn-gold btn-block">{button}{ic("arrow")}</button><p class="consent">{consent}</p><noscript><p class="consent">This form needs JavaScript. Please call or WhatsApp the sales team on the number in the buttons below, or enable JavaScript.</p></noscript></form>'
            '<div class="success-message" role="status"><strong>Thank you!</strong> Our sales team will call you shortly.</div>')


def footer(blog=False):
    nav = [("Home", "/"), ("Guides", "/blog/"), ("Site map", "/sitemap/"), ("About", "/about/"), ("Privacy", "/privacy-policy/"), ("Cookies", "/cookie-policy/"), ("Pricing", "/#configurations"), ("Offers", "/#offers"), ("Location", "/#location"), ("Contact", "/#contact")]
    links = "".join(f'<a href="{h}">{n}</a>' for n, h in nav)
    cta = ""
    if not blog:
        cta = f'''<div class="footer-cta"><a href="{TEL}" data-config-phone data-open-modal data-intent="call" class="btn btn-gold btn-sm">{ic("phone")}Call Now</a>
<button type="button" class="btn btn-outline-light btn-sm" data-open-modal data-intent="whatsapp">{ic("whatsapp")}WhatsApp</button>
<button type="button" class="btn btn-outline-light btn-sm" data-open-modal>{ic("file")}Brochure</button></div>'''
    disc = ("Images are for representation only. Plans, specifications, amenities and prices are indicative and subject to change as per approvals. "
            "Map links, distances and travel times are approximate. This website is marketing material for the project." if not blog else
            "Information in these guides is indicative and for general guidance only. Plans, specifications, amenities and prices are subject to change as per approvals. Map links and distances are approximate.")
    return f"""<footer class="site-footer"><div class="container footer-inner">
{brand("footer-brand")}
<p class="footer-tag">by {DEV}</p>
<p class="footer-loc">{ic("pin")}Awhalwadi, Kharadi, Pune</p>
<span class="footer-rule" aria-hidden="true"></span>
<nav class="footer-links" aria-label="Footer">{links}</nav>
{cta}
<a class="footer-rera txt" href="https://maharera.maharashtra.gov.in/" target="_blank" rel="noopener"><span><small>{ic("shield")}MahaRERA Reg. No.</small><strong>To be published once confirmed</strong><small class="rera-site">maharera.maharashtra.gov.in</small></span></a>
<p class="disclaimer"><strong>Disclaimer:</strong> {disc}</p>
<p class="copy">&copy; <span id="year">2026</span> {NAME}. All rights reserved.</p>
</div></footer>"""


def modal_block():
    return f"""<nav class="mobile-bar" aria-label="Quick actions">
  <a href="{TEL}" data-config-phone data-open-modal data-intent="call">{ic("phone")}Call</a>
  <button type="button" data-open-modal data-intent="whatsapp">{ic("whatsapp")}WhatsApp</button>
  <button type="button" class="primary" data-open-modal>{ic("edit")}Enquire</button>
</nav>
<button type="button" class="float-wa" data-open-modal data-intent="whatsapp" aria-label="Chat on WhatsApp">{ic("whatsapp")}</button>
<button class="to-top" id="toTop" aria-label="Back to top">{ic("up")}</button>
<div class="modal-overlay" id="modalOverlay" role="dialog" aria-modal="true" aria-labelledby="modalTitle">
  <div class="modal-box">
    <button class="modal-close" id="modalClose" type="button" aria-label="Close">&times;</button>
    <div class="modal-head"><img class="modal-logo" src="/images/logo/ceratec-logo-white.webp" width="219" height="120" alt="Ceratec Central Park Greater Kharadi by Ceratec Group"><div><p class="eyebrow">Token booking open</p><p class="ct" id="modalTitle">Get Price &amp; Brochure</p></div></div>
    {form("modal", "modalForm", "Get Details")}
  </div>
</div>
<div class="lightbox" id="lightbox" role="dialog" aria-modal="true" aria-label="Image viewer"><figure><img id="lbImg" alt=""><figcaption><span id="lbCap"></span><small>Tap anywhere to close</small></figcaption></figure></div>"""


def scripts_home():
    v = f"?v={VER}"
    return ("".join(f'<script src="/js/{f}.js{v}" defer></script>' for f in ("config", "form", "dropdown", "app", "extras")))


# ------------------------------------------------------------------ HOME
_AI = {"Jogging and cycling tracks": "run", "Family swimming pool": "pool", "Baby pool with slide": "pool", "Jacuzzi": "pool", "Poolside party area": "pool", "Gym and open gymnasium": "gym", "Yoga, Zumba and dance studio": "yoga", "Spa and massage room": "sparkle", "Mini theatre": "hall", "Amphitheatre": "sparkle", "Multipurpose hall": "hall", "Library and study area": "hall", "Rock climbing wall": "run", "Basketball, pickleball and badminton courts": "run", "Box cricket and football": "run", "Putting green and mini golf": "game", "Table tennis and board games": "game", "Children's and toddler's play areas": "kids", "Natural play area and sand pit": "tree", "Theme gardens": "tree", "Sky walk and forest walk": "tree", "Dog park": "tree", "Senior citizen sit-out and temple": "senior", "Day care centre": "shield", "Guest room": "bed", "Party lawn and barbecue deck": "sparkle", "Working cubicles": "briefcase"}
AMEN_ICONS = {a: _AI[a] for a in AMENITIES}

PROJ = [("towers-podium-garden-view", "Towers and podium garden", "towers rising above the podium garden and sky walk"),
        ("towers-garden-sunset-view", "Towers at sunset", "towers and landscaped podium garden at sunset"),
        ("tower-facade-view", "Tower facade", "tower facade"),
        ("podium-jogging-track", "Jogging track", "jogging track along the podium"),
        ("central-park-aerial-night", "Central park at night", "aerial night view of the central park and pool")]
PLAN_IMGS = [("2bhk-717-sqft", "2 BHK, 717 sq ft", "2 BHK floor plan of 717 sq ft carpet area"),
             ("2bhk-787-sqft", "2 BHK, 787 sq ft", "2 BHK floor plan of 787 sq ft carpet area"),
             ("2bhk-garden-884-sqft", "2 BHK Garden, 884 sq ft", "2 BHK Garden floor plan of 884 sq ft carpet area"),
             ("2-5bhk-858-sqft", "858 sq ft home", "858 sq ft floor plan"),
             ("3bhk-997-sqft", "3 BHK, 997 sq ft", "3 BHK floor plan of 997 sq ft carpet area"),
             ("3bhk-1056-sqft", "3 BHK, 1,056 sq ft", "3 BHK floor plan of 1,056 sq ft carpet area"),
             ("3bhk-garden-1219-sqft", "3 BHK Garden, 1,219 sq ft", "3 BHK Garden floor plan of 1,219 sq ft carpet area"),
             ("duplex-small-1358-sqft", "Duplex, smaller plan", "4.5 BHK duplex floor plan, smaller type"),
             ("duplex-large-1850-sqft", "Duplex, 1,850 sq ft", "4.5 BHK duplex floor plan of 1,850 sq ft carpet area")]
DISTANCES = [("Education", [("Sanskriti School", "3.3"), ("Lexicon International School", "4.1"), ("Podar International School", "6.1"), ("Vivero International School", "6.5"), ("Kothari International School", "7.3"), ("Victorious Kidss Educares", "7.5"), ("Orchid International School", "8.6"), ("The Bishop's School, Kalyani Nagar", "11.4")]),
             ("IT hubs", [("EON IT Park", "5.6"), ("WTC", "6.8"), ("Zensar", "6.8"), ("Panchshil Tech Park", "10.9"), ("Gigaspace", "11.2"), ("Magarpatta Cybercity", "11.5"), ("Commerzone", "15.5")]),
             ("Shopping", [("Reliance Mart", "7.1"), ("Amanora Mall", "10"), ("Seasons Mall", "10"), ("Phoenix Marketcity", "10.3")]),
             ("Healthcare", [("Lifeline Hospital", "4"), ("Motherhood Hospital", "7.5"), ("Manipal Hospital", "8.3"), ("Noble Hospital", "12.8")]),
             ("Hotels", [("Hyatt Regency", "11"), ("Marriott Suites", "11.7"), ("Westin", "12.6"), ("The Ritz-Carlton", "13.4")]),
             ("Connectivity", [("EON Helipad", "4.8"), ("Pune-Solapur Highway", "2.1"), ("Pune-Nagar Highway", "8.4"), ("Pune International Airport", "12.7"), ("Hadapsar Industrial Estate", "13.5")])]


def distances_table():
    cols = "".join(f'<tr class="grp"><th colspan="2">{g}</th></tr>' + "".join(f"<tr><td>{n}</td><td>{d} km</td></tr>" for n, d in rows) for g, rows in DISTANCES)
    return (f'<div class="tw"><table class="tbl dist"><thead><tr><th>Place</th><th>Approx. distance</th></tr></thead><tbody>{cols}</tbody></table></div>'
            "<p class=\"note\">Distances are approximate figures from the developer, not measured by us. Check the route and time on a live map for your own hour of travel.</p>")


def distance_tabs():
    tabs = "".join(f'<button type="button" role="tab" id="dt-tab-{i}" aria-controls="dt-panel-{i}" aria-selected="{"true" if i == 0 else "false"}" tabindex="{0 if i == 0 else -1}" class="dt-tab">{g}</button>' for i, (g, _) in enumerate(DISTANCES))
    panels = "".join(
        f'<div class="dt-panel" role="tabpanel" id="dt-panel-{i}" aria-labelledby="dt-tab-{i}" tabindex="0"><ul class="dt-rows">'
        + "".join(f"<li><span>{n}</span><b>{d} km</b></li>" for n, d in rows) + "</ul></div>"
        for i, (g, rows) in enumerate(DISTANCES))
    return (f'<div class="dtabs rv" data-tabs><div class="dt-list" role="tablist" aria-label="Distance categories">{tabs}</div>{panels}'
            "<p class=\"note\">Approximate distances as listed by the developer, not measured by us. Use Google Maps for travel time at your own hour.</p></div>")


def amen_list():
    return "".join(f"<h3>{g}</h3><ul>" + "".join(f"<li>{a}</li>" for a in items) + "</ul>" for g, items in AMEN_GROUPS)


def master_plan_fig(cls="mp"):
    f = "/images/project/ceratec-central-park-master-plan-and-amenities.webp"
    alt = A("master plan showing the central podium, Lifestyle Deck, Leisure Deck, Play Courts and numbered amenity list")
    return (f'<figure class="{cls}"><button type="button" class="zoom" data-zoom="{f}" data-alt="{E(alt, True)}" aria-label="Enlarge the master plan">'
            f'{img(f, alt, sizes="(min-width: 1024px) 900px, 94vw")}</button><figcaption>Master plan and amenity list supplied by the developer. Tap to enlarge.</figcaption></figure>')
CFG = {c[0]: c for c in CONFIGS}
CAT_LABEL = {"project": "Project page", "locality": "Locality guide", "buying": "Buying guide", "bhk": "Home type guide", "budget": "Budget guide", "topic": "Kharadi flat guide", "tool": "Calculator", "plans": "Floor plan guide", "amen": "Amenity guide"}


def guide_path(g_):
    return f"/blog/{CATS[g_['cat']][0]}/{g_['slug']}/"


def per_sqft_cfg(c):
    return ppsf(c[7], c[5], c[8], c[6])


def group_ppsf(grp):
    vals = []
    for k in grp["keys"]:
        c = CFG[k]
        vals += [round(c[7] / c[5], -1), round(c[8] / c[6], -1)]
    a, b = min(vals), max(vals)
    return f"₹{a:,.0f} – ₹{b:,.0f}"


def price_table(rows=None):
    rows = rows or CONFIGS
    trs = "".join(f"<tr><td>{c[2]}</td><td>{c[3]} sq ft</td><td>{c[4]}</td><td>{per_sqft_cfg(c)}</td></tr>" for c in rows)
    return f'<table class="tbl"><thead><tr><th>Home type</th><th>Carpet area</th><th>Price*</th><th>Approx. per sq ft of carpet</th></tr></thead><tbody>{trs}</tbody></table>'


def area_table():
    trs = "".join(f"<tr><td>{c[2]}</td><td>{c[3]} sq ft</td></tr>" for c in CONFIGS)
    return f'<table class="tbl"><thead><tr><th>Home type</th><th>Carpet area</th></tr></thead><tbody>{trs}</tbody></table>'


def group_table():
    trs = "".join(f"<tr><td>{x['g']}</td><td>{x['range']}</td><td>from {x['from']}</td><td>{group_ppsf(x)}</td></tr>" for x in GROUPS)
    return f'<table class="tbl"><thead><tr><th>Group</th><th>Carpet area</th><th>Price</th><th>Approx. per sq ft of carpet</th></tr></thead><tbody>{trs}</tbody></table>'


def token_table():
    rows = [("Token amount", "amount"), ("Token benefit", "benefit"), ("Early-bird benefit", "early"), ("Spot benefit", "spot"), ("Documentation benefit", "doc"), ("Total benefits", "total")]
    head = "".join(f"<th>{t['name']}</th>" for t in TOKENS)
    trs = "".join(f"<tr><th>{lab}</th>" + "".join(f"<td>{t[k]}</td>" for t in TOKENS) + "</tr>" for lab, k in rows)
    return f'<table class="tbl kv"><thead><tr><th><span class="sr-only">Benefit</span></th>{head}</tr></thead><tbody>{trs}</tbody></table>'


def snapshot_table():
    rows = [("Project", SHORT), ("Developer", DEV), ("Location", "Awhalwadi, Kharadi, Pune"), ("Development", "Greater Kharadi: 26 acres, 26 residential towers, 3,122 residences (as described by the developer)"),
            ("Home types", "2 BHK, 2 BHK Garden, 3 BHK Smart, 3 BHK Smart Garden, 3 BHK, 3 BHK Garden, 4.5 BHK Duplex"), ("Carpet areas", "717 to 1,850 sq ft"),
            ("Prices", f"{PRICE_FROM} to {PRICE_TO} (terms and conditions apply)"), ("Amenities", "50+ (as described by the developer)"), ("Booking", "Token booking open (Gold and Platinum)"), ("RERA", "To be published once confirmed by the developer")]
    return '<table class="tbl kv"><tbody>' + "".join(f"<tr><th>{a}</th><td>{b}</td></tr>" for a, b in rows) + "</tbody></table>"


SIZE_COPY = {
    "2 BHK": dict(
        intro="Ceratec Central Park offers two 2 BHK types at Awhalwadi, Kharadi: the 2 BHK of 717 to 787 sq ft and the 2 BHK Garden of 805 to 1,025 sq ft carpet area. The developer's launch material lists prices from ₹78.99 lakh to ₹91 lakh for the 2 BHK and ₹93 lakh to ₹1.25 crore for the 2 BHK Garden. Terms and conditions apply, and prices are subject to change.",
        suits="A 2 BHK suits first-time buyers, couples and small families who want a large community and the lowest entry price in the project. The Garden variant is for buyers who want more area; ask the sales team what the garden category includes and where those homes sit.",
        asks=["What does the Garden category add, and how large is the garden or terrace area?", "Which towers and floors have the 2 BHK units, and which way do they face?", "Is the quoted price all-inclusive, and how many parking spaces come with it?"]),
    "3 BHK": dict(
        intro="Ceratec Central Park offers four 3 BHK types: the 3 BHK Smart of 858 sq ft, the 3 BHK Smart Garden of 1,041 sq ft, the 3 BHK of 997 to 1,056 sq ft and the 3 BHK Garden of 1,159 to 1,219 sq ft carpet area. The developer's launch material lists prices from ₹93.44 lakh to ₹1.49 crore. Terms and conditions apply, and prices are subject to change.",
        suits="A 3 BHK suits growing families, households with children or elders, and buyers who work from home. The Smart types are the entry point; the larger 3 BHK and Garden types add area. Check which fits your furniture and your budget by studying the plan of the exact unit.",
        asks=["What separates the Smart, regular and Garden 3 BHK types besides area?", "Which towers and floors have each type, and what is the floor-wise price difference?", "Is the quoted price all-inclusive, and how many parking spaces come with it?"]),
    "4.5 BHK Duplex": dict(
        intro="Ceratec Central Park offers 4.5 BHK Duplex homes of 1,344 to 1,850 sq ft carpet area. The developer's launch material lists prices from ₹1.69 crore to ₹2.29 crore. Terms and conditions apply, and prices are subject to change.",
        suits="A duplex suits large or joint households, and buyers who want separate living and sleeping levels. It has the most space and the highest price in the project. Study the staircase position and how the two levels connect, and ask how many duplex units there are and where they sit.",
        asks=["Where do the duplex units sit, and how many are there?", "How are the two levels arranged, and what are the ceiling heights?", "Is the quoted price all-inclusive, and how many parking spaces come with it?"]),
}


def body_size(group):
    d = SIZE_COPY[group]
    grp = next(x for x in GROUPS if x["g"] == group)
    rows = [CFG[k] for k in grp["keys"]]
    asks = "".join(f"<li>{a}</li>" for a in d["asks"])
    return f"""
<h2 id="overview">{group} homes at a glance</h2>
<p>{d["intro"]}</p>
{price_table(rows)}
<p class="note">*Prices and carpet areas as given in the developer's launch material; terms and conditions apply and prices are subject to change. The per sq ft figure is our own arithmetic on the lowest and highest listed price and carpet area for each type, rounded, and is meant only for comparison.</p>
<h2 id="who">Who it suits</h2>
<p>{d["suits"]}</p>
<h2 id="ask">Questions to ask the sales team</h2>
<ul>{asks}</ul>
<h2 id="compare">How to compare with other projects</h2>
<p>Use carpet area, not saleable area, and compare the total payable rather than the base rate. Ask which charges sit outside the quoted price, and compare the promoter's delivery record and the declared completion date. Our <a href="/blog/buying-guides/2-bhk-vs-3-bhk-vs-duplex-at-ceratec-central-park/">home type comparison</a> and the <a href="/blog/ceratec-central-park/ceratec-central-park-price-list/">price list</a> walk through the sizes and costs.</p>
<h2 id="next">Next steps</h2>
<p>Verify the registration on the <a href="/blog/ceratec-central-park/ceratec-central-park-rera-details/">RERA page</a>, read <a href="/blog/buying-guides/ceratec-central-park-token-booking-explained/">token booking explained</a> and visit the site before you decide.</p>
""" + CTA


def emi(p, rate, years):
    r = rate / 1200.0
    n = years * 12
    return round(p * r * (1 + r) ** n / ((1 + r) ** n - 1))


def emi_table():
    yrs = (15, 20, 25)
    head = "".join(f"<th>{y} years</th>" for y in yrs)
    trs = "".join(f"<tr><th>{r}% a year</th>" + "".join(f"<td>₹{emi(1000000, r, y):,}</td>" for y in yrs) + "</tr>" for r in (8, 9, 10))
    return f'<table class="tbl kv"><thead><tr><th>Interest rate</th>{head}</tr></thead><tbody>{trs}</tbody></table>'


def ppsf_line():
    lows = sorted(((c[7] / c[5], c[2]) for c in CONFIGS))
    highs = sorted(((c[8] / c[6], c[2]) for c in CONFIGS))
    return (f"The lowest rate per sq ft on the list works out to about ₹{round(lows[0][0], -1):,.0f} for the {lows[0][1]}, and the highest to about ₹{round(highs[-1][0], -1):,.0f} for the {highs[-1][1]}.")


def plan_fig(f):
    t, d = next((t, d) for k, t, d in PLAN_IMGS if k == f)
    src = f"/images/plans/ceratec-central-park-plan-{f}.webp"
    return (f'<figure class="mp plan-one"><button type="button" class="zoom" data-zoom="{src}" data-alt="{E(A(d), True)}" aria-label="Enlarge {E(t, True)}">'
            f'{img(src, A(d), sizes="(min-width: 768px) 420px, 86vw")}</button><figcaption>{t}. Plan drawing supplied by the developer; tap to enlarge.</figcaption></figure>')


def plan_card(f):
    t, d = next((t, d) for k, t, d in PLAN_IMGS if k == f)
    src = f"/images/plans/ceratec-central-park-plan-{f}.webp"
    return (f'<figure class="plan"><button type="button" class="zoom" data-zoom="{src}" data-alt="{E(A(d), True)}" aria-label="Enlarge {E(t, True)}">'
            f'{img(src, A(d), sizes="(min-width: 1024px) 25vw, (min-width: 768px) 33vw, 46vw")}</button><figcaption>{t}</figcaption></figure>')


def project_fig(name):
    hit = next(((t, d) for k, t, d in PROJ if k == name), None)
    t, d = hit if hit else ("Master plan", "master plan showing the central podium, Lifestyle Deck, Leisure Deck, Play Courts and numbered amenity list")
    src = f"/images/project/ceratec-central-park-{name}.webp"
    return (f'<figure class="mp"><button type="button" class="zoom" data-zoom="{src}" data-alt="{E(A(d), True)}" aria-label="Enlarge {E(t, True)}">'
            f'{img(src, A(d), sizes="(min-width: 1024px) 900px, 94vw")}</button><figcaption>{t}. Images are supplied by the developer. The final design may differ.</figcaption></figure>')



def render_body(g_):
    b = g_["body"]
    m = re.match(r"@@SIZE:(.+)@@$", b)
    if m:
        b = body_size(m.group(1))
    ex = EXTRA.get(g_["slug"], "")
    if ex:
        i = b.rfind('<p class="soft-cta">')
        b = b[:i] + ex + b[i:] if i >= 0 else b + ex
    b = re.sub(r"@@SIZETABLE:(.+?)@@", lambda m: price_table([c for c in CONFIGS if c[1] != "4.5 BHK Duplex"] if m.group(1) == "ALL_SIMPLEX" else [CFG[k] for k in next(x for x in GROUPS if x["g"] == m.group(1))["keys"]]), b)
    b = re.sub(r"@@PLAN:(.+?)@@", lambda m: plan_fig(m.group(1)), b)
    b = re.sub(r"@@PLANCARD:(.+?)@@", lambda m: plan_card(m.group(1)), b)
    b = re.sub(r"@@IMG:(.+?)@@", lambda m: project_fig(m.group(1)), b)
    b = b.replace("@@MASTERPLAN@@", master_plan_fig()).replace("@@AMENLIST@@", amen_list()).replace("@@DISTANCES@@", distances_table()).replace("@@AMENGALLERY@@", amen_gallery()).replace("@@EMITABLE@@", emi_table()).replace("@@PPSFLINE@@", ppsf_line())
    b = (b.replace("@@PRICETABLE@@", price_table()).replace("@@AREATABLE@@", area_table()).replace("@@SNAPSHOT@@", snapshot_table())
          .replace("@@GROUPTABLE@@", group_table()).replace("@@TOKENTABLE@@", token_table()))
    return tables(b)


def read_min(g_):
    return max(2, round(len(re.sub(r"<[^>]+>", " ", render_body(g_)).split()) / 200))


def blog_alt(g_):
    t = g_["title"]
    return f"{t} (guide illustration)" if ("Ceratec Central Park" in t and "Kharadi" in t) else f"{SHORT}, Pune: {t} (guide illustration)"


def blog_img(g_, sizes, eager=False):
    return img(f"/images/blog/{g_['slug']}.webp", blog_alt(g_), sizes=sizes, eager=eager)


def amen_gallery():
    items = [PROJ[3], PROJ[4], PROJ[0]]
    figs = "".join(f'<figure>{img(f"/images/project/ceratec-central-park-{f}.webp", A(d), sizes="(min-width: 1024px) 240px, 33vw")}<figcaption>{t}</figcaption></figure>' for f, t, d in items)
    return f'<div class="agal">{figs}</div><p class="note">Images are supplied by the developer. The final design may differ.</p>'


def gcard(g_, tag="h3"):
    return (f'<a class="gcard" href="{guide_path(g_)}" data-title="{E(g_["title"], True)}" data-cat="{g_["cat"]}"><div class="im">{blog_img(g_, "(min-width: 1024px) 360px, (min-width: 600px) 45vw, 92vw")}</div>'
            f'<div class="tx"><small>{CAT_LABEL[g_["cat"]]}</small><{tag}>{E(g_["title"])}</{tag}><p>{E(g_["desc"])}</p><div class="ft"><span>{read_min(g_)} min read</span><em>Read guide &rarr;</em></div></div></a>')


def home():
    title = "Ceratec Central Park Greater Kharadi | 2, 3 & 4.5 BHK"
    desc = "Ceratec Central Park Greater Kharadi, Awhalwadi, Pune by Ceratec Group: 2, 3 & 4.5 BHK from ₹78.99 Lakh, 717–1,850 sq ft carpet, 50+ amenities."
    faq_ld = {"@type": "FAQPage", "@id": DOMAIN + "/#faq", "mainEntity": [{"@type": "Question", "name": f[0], "acceptedAnswer": {"@type": "Answer", "text": f[1] + (" " + f[3] if len(f) > 2 else "")}} for f in FAQ]}
    proj = DOMAIN + "/#residence"
    amen = list(AMEN_ICONS)
    apts = []
    prods = []
    for x in GROUPS:
        lo = min(CFG[k][5] for k in x["keys"]); hi = max(CFG[k][6] for k in x["keys"])
        aid = DOMAIN + "/#apt-" + x["g"].split()[0].replace(".", "-").lower() + "-" + ("duplex" if "Duplex" in x["g"] else "bhk")
        a = {"@type": "Apartment", "@id": aid, "name": f'{x["g"]} at {SHORT}', "floorSize": {"@type": "QuantitativeValue", "minValue": lo, "maxValue": hi, "unitCode": "FTK", "unitText": "sq ft (carpet area)"}}
        if x["beds"]:
            a["numberOfBedrooms"] = x["beds"]
        apts.append(a)
        prods.append({"@type": "Product", "@id": aid.replace("#apt-", "#offer-"), "name": f'{x["g"]} at {SHORT}', "description": f'{x["g"]} homes of {x["range"]} carpet area at {SHORT}.', "image": OG, "brand": {"@id": ORG_ID},
                      "offers": {"@type": "AggregateOffer", "priceCurrency": "INR", "lowPrice": x["low"], "highPrice": x["high"], "offerCount": len(x["keys"]), "seller": {"@id": ORG_ID}}})
    ld = [{"@context": "https://schema.org", "@graph": [
        org(),
        {"@type": "WebSite", "@id": DOMAIN + "/#website", "url": DOMAIN + "/", "name": NAME, "alternateName": [SHORT, "Ceratec Greater Kharadi"], "inLanguage": "en-IN", "publisher": {"@id": ORG_ID}},
        {"@type": ["WebPage", "RealEstateListing"], "@id": DOMAIN + "/#webpage", "url": DOMAIN + "/", "name": title, "isPartOf": {"@id": DOMAIN + "/#website"}, "about": {"@id": proj},
         "primaryImageOfPage": {"@id": DOMAIN + "/#img-hero"}, "inLanguage": "en-IN", "datePosted": TODAY},
        {"@type": ["ApartmentComplex", "Residence"], "@id": proj, "name": SHORT, "alternateName": [NAME, "Ceratec Central Park Awhalwadi", "Ceratec Central Park Pune", "Ceratec Greater Kharadi"],
         "description": f"{NAME} by {DEV}: a residential development at Awhalwadi, Kharadi, Pune with 2 BHK, 3 BHK and 4.5 BHK duplex homes, smart homes, garden residences and 50+ amenities, part of the 26-acre, 26-tower Greater Kharadi development.",
         "url": DOMAIN + "/", "image": [OG],
         "address": {"@type": "PostalAddress", "streetAddress": "Awhalwadi, Kharadi", "addressLocality": "Pune", "addressRegion": "Maharashtra", "addressCountry": "IN"},
         "geo": {"@type": "GeoCoordinates", "latitude": float(MAPQ.split(",")[0]), "longitude": float(MAPQ.split(",")[1])}, "hasMap": MAPLINK, "containedInPlace": {"@type": "Place", "name": "Kharadi, Pune"}, "tourBookingPage": DOMAIN + "/#contact",
         "keywords": "Ceratec Central Park, Ceratec Central Park Greater Kharadi, Ceratec Central Park Awhalwadi, Ceratec Greater Kharadi, flats in Kharadi, 2 BHK Kharadi, 3 BHK Kharadi, 4.5 BHK duplex Kharadi, Ceratec Group Pune",
         "amenityFeature": [{"@type": "LocationFeatureSpecification", "name": a, "value": True} for a in amen],
         "containsPlace": [{"@id": a["@id"]} for a in apts], "brand": {"@type": "Brand", "name": NAME}},
        *apts, *prods,
        {"@type": "ImageObject", "@id": DOMAIN + "/#img-hero", "contentUrl": OG, "url": OG, "caption": f"{SHORT}: 2, 3 and 4.5 BHK homes by {DEV}", "width": 1200, "height": 630},
        {"@type": "ItemList", "name": f"{NAME} project pages", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": g_["title"], "url": DOMAIN + guide_path(g_)} for i, g_ in enumerate([x for x in GUIDES if x["cat"] == "project"])]},
        crumbs([("Pune Real Estate", "/"), ("Kharadi", "/"), (NAME, "/")]),
        faq_ld]}]
    h = head(title, desc, "/", ld)
    chev = ic("chevron", "ic chev")

    cards = "".join(f"""<button type="button" class="price-card rv" data-open-modal data-plan="{c[1]}"><span class="pc-ic">{ic("bed")}</span>
<span class="pc-body"><strong>{c[2]}</strong><span>{c[3].replace("–", " – ")} sq.ft. carpet</span><em>{c[4].replace("–", "-")}*</em></span><span class="pc-go">{ic("arrow")}</span></button>""" for c in CONFIGS)

    offers = "".join(f"""<article class="offer rv"><p class="offer-t">{t["name"]}</p><p class="offer-amt"><small>Token amount</small><strong>{t["amount"]}</strong></p>
<ul><li><span>Token benefit</span><b>{t["benefit"]}</b></li><li><span>Early-bird benefit</span><b>{t["early"]}</b></li><li><span>Spot benefit</span><b>{t["spot"]}</b></li><li><span>Documentation benefit</span><b>{t["doc"]}</b></li></ul>
<p class="offer-tot"><span>Total benefits</span><strong>{t["total"]}</strong></p><button type="button" class="btn btn-gold btn-block" data-open-modal>Enquire about {t["name"]}{ic("arrow")}</button></article>""" for t in TOKENS)

    amg = "".join(f'<li>{ic(AMEN_ICONS[a])}{a}</li>' for a in AMEN_ICONS)
    faq = "".join(f'<details><summary>{E(f[0])}{chev}</summary><p>{E(f[1])}' + (f' <a href="{f[2]}">{E(f[3])}</a>' if len(f) > 2 else "") + '</p></details>' for f in FAQ)
    gl = [x for x in GUIDES if x["slug"] in ("living-in-awhalwadi-kharadi-pune", "2-bhk-vs-3-bhk-vs-duplex-at-ceratec-central-park", "ceratec-central-park-token-booking-explained")]
    g6 = "".join(f'<button type="button" class="g-item zoom" data-zoom="/images/project/ceratec-central-park-{f}.webp" data-alt="{E(A(d), True)}" aria-label="Enlarge {E(t, True)}">'
                 f'{img(f"/images/project/ceratec-central-park-{f}.webp", A(d), sizes="(min-width: 1024px) 33vw, (min-width: 768px) 45vw, 86vw")}<span class="g-cap">{t}</span></button>' for f, t, d in PROJ)
    plans_html = "".join(f'<figure class="plan"><button type="button" class="zoom" data-zoom="/images/plans/ceratec-central-park-plan-{f}.webp" data-alt="{E(A(d), True)}" aria-label="Enlarge {E(t, True)}">'
                         f'{img(f"/images/plans/ceratec-central-park-plan-{f}.webp", A(d), sizes="(min-width: 1024px) 25vw, (min-width: 768px) 33vw, 46vw")}</button><figcaption>{t}</figcaption></figure>' for f, t, d in PLAN_IMGS)
    locmap = "/images/map/ceratec-central-park-location-map.webp"
    locmap_alt = A("location map and connectivity")
    locmap_html = (f'<figure class="mp"><button type="button" class="zoom" data-zoom="{locmap}" data-alt="{E(locmap_alt, True)}" aria-label="Enlarge the location map">'
                   f'{img(locmap, locmap_alt, sizes="(min-width: 1024px) 900px, 94vw")}</button><figcaption>Location map supplied by the developer. Tap to enlarge.</figcaption></figure>')
    glc = "".join(f'<li class="gl-card"><a href="{guide_path(x)}"><span class="gl-im">{blog_img(x, "(min-width: 1024px) 360px, 90vw")}</span>'
                  f'<span class="gl-tx"><strong>{E(x["title"])}</strong><span>{E(x["desc"])}</span><span class="gl-foot"><small>{read_min(x)} min read</small><b>Read guide {ic("arrow")}</b></span></span></a></li>' for x in gl)
    def _glc(x):
        return (f'<li class="gl-card"><a href="{guide_path(x)}"><span class="gl-im">{blog_img(x, "(min-width: 1024px) 360px, 90vw")}</span>'
                f'<span class="gl-tx"><strong>{E(x["title"])}</strong><span>{E(x["desc"])}</span><span class="gl-foot"><small>{read_min(x)} min read</small><b>Read guide {ic("arrow")}</b></span></span></a></li>')
    glc_all = ""
    for _cat, _meta in CATS.items():
        _items = [x for x in GUIDES if x["cat"] == _cat]
        if _items:
            glc_all += (f'<div class="gl-group"><h3 class="gl-gh"><a href="/blog/{_meta[0]}/">{_meta[1]}</a><small>{len(_items)} guides</small></h3>'
                        f'<ul class="guide-links">{"".join(_glc(x) for x in _items)}</ul></div>')
    promos = [('ceratec-central-park-gold-token-offer', 'Ceratec Central Park Greater Kharadi: Gold Token booking is open, token amount ₹51,000, total benefits ₹3.5 lakh, by Ceratec Group'), ('ceratec-central-park-platinum-token-offer', 'Ceratec Central Park Greater Kharadi: Platinum Token booking is open, token amount ₹1.5 lakh, total benefits ₹4.5 lakh, by Ceratec Group'), ('ceratec-central-park-price-range-offer', 'Ceratec Central Park Greater Kharadi: launch advertisement listing the home types 2 BHK, 2 BHK Garden, 3 BHK Smart, 3 BHK Smart Garden, 3 BHK, 3 BHK Garden and 4.5 BHK Duplex, starting from ₹78.99 lakh to ₹2.29 crore, by Ceratec Group')]
    promo = "".join(f'<li><button type="button" class="promo-b zoom" data-zoom="/images/promo/{f}.webp" data-alt="{E(a, True)}" aria-label="Enlarge advertisement">{img("/images/promo/" + f + ".webp", a, sizes="(min-width: 1024px) 300px, (min-width: 768px) 30vw, 72vw")}</button></li>' for f, a in promos)
    gs = {x["slug"]: x for x in GUIDES}
    quick = "".join(f'<a href="{guide_path(gs[s])}">{n}</a>' for n, s in [x for x in [("Price list", "ceratec-central-park-price-list"), ("Home types", "ceratec-central-park-floor-plans"), ("RERA details", "ceratec-central-park-rera-details"), ("2 BHK", "2-bhk-flats-in-kharadi-awhalwadi"), ("3 BHK", "3-bhk-flats-in-kharadi-awhalwadi"), ("Duplex", "4-5-bhk-duplex-in-kharadi-awhalwadi"), ("Amenities", "ceratec-central-park-amenities-buyers-guide"), ("EMI calculator", "home-loan-emi-calculator"), ("Under ₹1 Cr", "flats-under-1-crore-in-kharadi"), ("Brochure", "ceratec-central-park-brochure")] if x[1] in gs])

    body = f"""<body>
{SPRITE}
{header()}
<div class="progress" id="progress" aria-hidden="true"></div>
<main id="main">
<section class="hero" aria-labelledby="heroTitle">
  <div class="hero-bg hero-pattern" aria-hidden="true"></div>
  <div class="container hero-grid">
    <div class="hero-copy">
      <p class="badge-pill"><span class="pulse" aria-hidden="true"></span>Token Booking Open &middot; Kharadi, Pune</p>
      <h1 id="heroTitle"><span class="h1-a">Ceratec Central Park,</span> <span class="h1-b">Greater Kharadi, Pune</span> <span class="h1-c">Smart, Garden &amp; Duplex Homes: 2, 3 &amp; 4.5 BHK</span></h1>
      <p class="tagline">at Awhalwadi, part of Greater Kharadi, by {DEV}</p>
      <ul class="hero-points">
        <li>{ic("building")}<span>2, 3 &amp; 4.5 BHK<br>7 Home Types</span></li>
        <li>{ic("sparkle")}<span>50+ Lifestyle<br>Amenities</span></li>
        <li>{ic("land")}<span>26 Acres<br>26 Towers</span></li>
      </ul>
      <div class="price-box"><small>Starting from</small><strong>₹ 78.99 Lakh*</strong></div>
      <div class="hero-actions">
        <button class="btn btn-gold" data-open-modal>Enquire Now{ic("arrow")}</button>
        <button class="btn btn-ghost" data-open-modal data-plan="2 BHK">{ic("file")}Get Cost Sheet</button>
      </div>
    </div>
    <div class="card form-card hero-form">{form("hero", "heroForm", "Request Call Back", title='Get <span class="hl">Price</span> &amp; Brochure')}</div>
  </div>
</section>

<div class="container"><ul class="trust-strip">
  <li>{ic("building")}<span><small>By</small>{DEV}</span></li>
  <li>{ic("pin")}<span><small>Location</small>Awhalwadi, Kharadi</span></li>
  <li class="hl-cell">{ic("calendar")}<span><small>Status</small>Booking Open</span></li>
</ul></div>

<section class="section tight promo" id="launch-offers" aria-label="Launch advertisements"><div class="container">
  <ul class="promo-row" aria-label="{NAME} launch advertisements">{promo}</ul>
  <p class="note promo-note">Developer's launch advertisements. Terms and conditions apply; prices and offers are subject to change.</p>
</div></section>

<section class="section tight" id="highlights" aria-labelledby="hlTitle"><div class="container">
  <h2 id="hlTitle" class="title-line rv"><span>Key <span class="hl">Highlights</span></span></h2>
  <ul class="stats rv">
    <li>{ic("land")}<strong data-count>26</strong><span>Acres</span></li>
    <li>{ic("towers")}<strong data-count>26</strong><span>Towers</span></li>
    <li>{ic("building")}<strong data-count>7</strong><span>Home Types</span></li>
    <li>{ic("sparkle")}<strong data-count>50+</strong><span>Amenities</span></li>
  </ul>
</div></section>

<section class="section band" id="configurations" aria-labelledby="configTitle"><div class="container">
  <h2 id="configTitle" class="section-title light rv">Configuration <span class="hl">&amp; Pricing in Kharadi</span></h2>
  <p class="lead light rv">Seven home types at Ceratec Central Park, Greater Kharadi, from 717 to 1,850 sq.ft. carpet, priced from {PRICE_FROM} to {PRICE_TO}.</p>
  <div class="price-list">{cards}</div>
  <p class="note light rv">*Prices and carpet areas as given in the developer's launch material. Terms and conditions apply; prices and offers are subject to change as per approvals. <a href="/blog/ceratec-central-park/ceratec-central-park-price-list/">Full price list</a> &middot; <a href="/blog/ceratec-central-park/2-bhk-flats-in-kharadi-awhalwadi/">2 BHK</a> &middot; <a href="/blog/ceratec-central-park/3-bhk-flats-in-kharadi-awhalwadi/">3 BHK</a> &middot; <a href="/blog/ceratec-central-park/4-5-bhk-duplex-in-kharadi-awhalwadi/">4.5 BHK duplex</a></p>
</div></section>

<section class="section" id="offers" aria-labelledby="offersTitle"><div class="container">
  <h2 id="offersTitle" class="section-title rv">Token Booking <span class="hl">Offers</span></h2>
  <p class="lead rv">The developer's launch offer has two token options. Terms and conditions apply, and offers are subject to change.</p>
  <div class="offers">{offers}</div>
  <p class="note rv">Before you pay any token, verify the RERA registration and read <a href="/blog/buying-guides/ceratec-central-park-token-booking-explained/">token booking explained</a>.</p>
</div></section>

<section class="section alt" id="overview" aria-labelledby="overviewTitle"><div class="container">
  <h2 id="overviewTitle" class="section-title rv">{NAME} <span class="hl">Project Overview</span></h2>
  <div class="overview single rv"><div class="ov-text">
    <p><strong>Ceratec Central Park, Greater Kharadi</strong> by <strong>{DEV}</strong> is at <strong>Awhalwadi, Kharadi, Pune</strong> and is part of the Greater Kharadi development, which the developer describes as a 26-acre development with 26 residential towers (B+G+P+21+ recreational storeys), 3,122 single and duplex residences, a 2.5 lakh sq ft central podium and 7 clubhouses.</p>
    <p>The developer also lists a school within the project, a grand retail avenue, dedicated senior living spaces, a water treatment plant, a 24-metre proposed road frontage and circular master planning for better light and ventilation. It describes the site as approximately 15 minutes from EON IT Park.</p>
    <p>The message is "More choices. More space. More lifestyle." The mix runs from compact smart 2 BHK homes to garden residences and 4.5 BHK luxury duplexes, so one community covers many household sizes. Read the full <a href="/blog/ceratec-central-park/ceratec-central-park-kharadi-overview/">project overview</a>.</p>
  </div></div>
  <ul class="feature-row rv">
    <li>{ic("building")}<strong>Smart Homes</strong><span>2 BHK &amp; 3 BHK</span></li>
    <li>{ic("tree")}<strong>Garden Residences</strong><span>2 BHK &amp; 3 BHK</span></li>
    <li>{ic("towers")}<strong>Luxury Duplexes</strong><span>4.5 BHK</span></li>
    <li>{ic("land")}<strong>26 Acres</strong><span>26 Towers</span></li>
  </ul>
</div></section>

<section class="section" id="plans" aria-labelledby="plansTitle"><div class="container">
  <h2 id="plansTitle" class="section-title rv">Floor <span class="hl">Plans</span></h2>
  <div class="plan-grid rv">{plans_html}</div>
  <p class="note rv">Plan drawings are supplied by the developer. Names and carpet areas can change in the final approved plans, so ask the sales team for the plan of the exact unit. See <a href="/blog/ceratec-central-park/ceratec-central-park-floor-plans/">home types and carpet areas</a>.</p>
</div></section>

<section class="section alt" id="masterplan" aria-labelledby="mpTitle"><div class="container">
  <h2 id="mpTitle" class="section-title rv">Master <span class="hl">Plan</span></h2>
  {master_plan_fig()}
</div></section>

<section class="section" id="amenities" aria-labelledby="amenTitle"><div class="container">
  <h2 id="amenTitle" class="section-title rv"><span class="hl">50+</span> Amenities at {NAME}</h2>
  <ul class="amenity-grid rv">{amg}</ul>
  <p class="note rv">The developer lists 50+ amenities; these are highlights. The final list follows the sanctioned plans. See the full list on the <a href="/blog/ceratec-central-park/ceratec-central-park-amenities/">amenities page</a>.</p>
</div></section>

<section class="section band" id="gallery" aria-labelledby="galleryTitle"><div class="container">
  <h2 id="galleryTitle" class="section-title light rv">Amenities <span class="hl">Gallery</span></h2>
  <div class="gallery-scroll rv">{g6}</div>
  <p class="note light rv">Images are supplied by the developer. The final design may differ. Tap any image to enlarge.</p>
</div></section>

<section class="section alt" id="location" aria-labelledby="locTitle"><div class="container">
  <h2 id="locTitle" class="section-title rv">Location &amp; <span class="hl">Connectivity</span></h2>
  <div class="loc-grid">
    <div class="rv">
      <p class="loc-head">{ic("pin")}Awhalwadi, Kharadi, Pune</p>
      <address class="loc-addr">East Pune, close to Kharadi's IT and business district and to Wagholi</address>
      <p class="note">Category-wise distances are below, as the developer lists them. Use Google Maps for current travel times. Read <a href="/blog/locality/getting-around-awhalwadi-kharadi/">getting around Awhalwadi and Kharadi</a>.</p>
      <a class="btn btn-outline btn-sm" href="{MAPLINK}" target="_blank" rel="noopener">{ic("map")}View on Google Maps</a>
    </div>
    <div class="map-wrap rv" id="mapWrap" data-src="https://www.google.com/maps?q={MAPQ}&amp;output=embed">
      <button class="map-placeholder" type="button" id="loadMap"><span class="ic-badge lg">{ic("map")}</span><strong>Awhalwadi, Kharadi</strong><small>Tap to load the map</small></button>
    </div>
  </div>
  <h3 class="dt-title rv">Distances from {NAME}</h3>
  {distance_tabs()}
  {locmap_html}
</div></section>

<section class="section tight" id="rera" aria-labelledby="devTitle"><div class="container">
  <h2 id="devTitle" class="section-title rv">About the <span class="hl">Developer</span></h2>
  <div class="dev-card rv">
    <div class="dev-brand"><img class="dev-logo" src="/images/logo/ceratec-logo-red.webp" width="219" height="120" alt="Ceratec Central Park Greater Kharadi, Pune developer: Ceratec Group logo" loading="lazy"><strong>{DEV}</strong></div>
    <p>{NAME} is developed by <a href="{DEV_URL}" target="_blank" rel="noopener">{DEV}</a>, which describes 26 years of trusted legacy in Pune real estate under the line "Exceeding Expectations", with 3M+ sq ft delivered, 13+ projects and 5,000+ happy families, as stated by the developer. Please ask the sales team for the project's RERA registration number in writing and verify it on the MahaRERA website before paying any token.</p>
    <p class="dev-rera">{ic("shield")}<span><small>MahaRERA Reg. No.</small><strong>To be published once confirmed</strong></span><a href="https://maharera.maharashtra.gov.in/" target="_blank" rel="noopener">Verify{ic("arrow")}</a></p>
  </div>
</div></section>

<section class="section guides" id="guides" aria-labelledby="guidesTitle"><div class="container">
  <p class="gl-eyebrow rv">Free Buyer Guides</p>
  <h2 id="guidesTitle" class="section-title rv">Kharadi <span class="hl">Buyer Guides</span></h2>
  <p class="gl-sub rv">Plain, practical reads on the home types, the token offers and the locality, so you can decide with confidence.</p>
  {glc_all}
  <p class="gl-quick rv">{quick}</p>
  <p class="guide-more rv"><a class="btn btn-gold" href="/blog/">Explore all guides {ic("arrow")}</a></p>
</div></section>

<section class="section tight" id="faq" aria-labelledby="faqTitle"><div class="container narrow">
  <h2 id="faqTitle" class="section-title rv">Frequently Asked <span class="hl">Questions</span></h2>
  <div class="faq">{faq}</div>
</div></section>

<section class="cta" id="contact" aria-labelledby="contactTitle"><div class="container"><div class="cta-box rv"><div class="cta-bg" aria-hidden="true"></div><div class="cta-inner">
  <h2 id="contactTitle">Book a <span class="hl">Site Visit Today</span></h2>
  <p class="cta-sub">Get the current cost sheet and token offers. Our sales team will call you back.</p>
  {form("contact", "contactForm", "Enquire Now")}
  <div class="cta-quick"><a href="{TEL}" data-config-phone data-open-modal data-intent="call">{ic("phone")}Call Now</a><button type="button" data-open-modal data-intent="whatsapp">{ic("whatsapp")}WhatsApp</button></div>
</div></div></div></section>
</main>
{footer()}
{modal_block()}
{scripts_home()}
</body></html>"""
    w("index.html", h + body)


def tables(b):
    n = [0]

    def wrap(_m):
        n[0] += 1
        return f'<div class="tw" tabindex="0" role="region" aria-label="Table {n[0]}, scrolls sideways on small screens"><table class="compare">'
    b = re.sub(r'<table class="tbl[^"]*">', wrap, b)
    return b.replace("</table>", "</table></div>")



def guide_page(i, g_):
    body = render_body(g_)
    path = guide_path(g_)
    cat_slug, cat_name, _ = CATS[g_["cat"]]
    heads = re.findall(r'<h2 id="([^"]+)">(.*?)</h2>', body)
    toc = "".join(f'<li><a href="#{a}">{t}</a></li>' for a, t in heads)
    tk = "".join(f"<li>{E(x)}</li>" for x in g_["takeaways"])
    others = [x for x in GUIDES if x["slug"] != g_["slug"]]
    rel = ([x for x in others if x["cat"] == g_["cat"]] + [x for x in others if x["cat"] != g_["cat"]])[:2]
    relh = "".join(gcard(x) for x in rel)
    prev = GUIDES[i - 1] if i > 0 else None
    nxt = GUIDES[i + 1] if i < len(GUIDES) - 1 else None
    pn = ""
    if prev:
        pn += f'<a class="prev" href="{guide_path(prev)}"><small>&larr; Previous guide</small><b>{E(prev["title"])}</b></a>'
    if nxt:
        pn += f'<a class="next" href="{guide_path(nxt)}"><small>Next guide &rarr;</small><b>{E(nxt["title"])}</b></a>'
    title = g_["title"]
    ld = [{"@context": "https://schema.org", "@graph": [
        org(),
        {"@type": "BlogPosting", "@id": DOMAIN + path + "#article", "headline": title[:110], "description": g_["desc"], "image": f"{DOMAIN}/images/blog/{g_['slug']}-og.jpg", "datePublished": TODAY, "dateModified": TODAY,
         "inLanguage": "en-IN", "mainEntityOfPage": DOMAIN + path, "author": {"@id": ORG_ID}, "publisher": {"@id": ORG_ID}, "about": {"@id": DOMAIN + "/#residence"}, "isPartOf": {"@id": DOMAIN + "/#website"}},
        crumbs([("Home", "/"), ("Guides", "/blog/"), (cat_name, f"/blog/{cat_slug}/"), (title, path)])]}]
    if g_.get("faq"):
        ld[0]["@graph"].append({"@type": "FAQPage", "@id": DOMAIN + path + "#faq", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in g_["faq"]]})
    if g_["cat"] == "tool":
        ld[0]["@graph"].append({"@type": "WebApplication", "@id": DOMAIN + path + "#app", "name": title, "url": DOMAIN + path, "applicationCategory": "FinanceApplication", "operatingSystem": "Any",
                                "browserRequirements": "Requires JavaScript", "offers": {"@type": "Offer", "price": "0", "priceCurrency": "INR"}, "inLanguage": "en-IN", "publisher": {"@id": ORG_ID}})
    brandspan = "" if ("Ceratec Central Park" in title) else f'<span class="h1-brand">{BRAND}</span> '
    h = head(title if len(title) <= 60 else title[:57] + "…", g_["desc"], path, ld, type_="article", blog=True, og_image=f"{DOMAIN}/images/blog/{g_['slug']}-og.jpg", og_alt=blog_alt(g_), **({"robots": "noindex, follow"} if g_.get("noindex") else {}))
    page = f"""<body class="blog">
<div id="rp" aria-hidden="true"></div>
{header(True)}
<main id="main">
<section class="bhero">
<div class="container"><p class="crumbs"><a href="/">Home</a> &rsaquo; <a href="/blog/">Guides</a> &rsaquo; <a href="/blog/{cat_slug}/">{cat_name}</a></p>
<span class="tag-pill">{CAT_LABEL[g_["cat"]]}</span><h1>{brandspan}{E(title)}</h1><p class="dek">{E(g_["desc"])}</p>
<div class="metarow"><span>{read_min(g_)} min read</span><span>Updated {TODAY}</span><span>{SHORT}</span><button type="button" class="copybtn" data-copy>Copy link</button></div></div></section>
<div class="post-layout container"><article class="post-body">
<figure class="feat">{blog_img(g_, "(min-width: 1024px) 760px, 100vw", eager=True)}</figure>
<div class="takeaways"><p class="kt">Key takeaways</p><ul>{tk}</ul></div>
{body}
<h2 class="relh">Related guides</h2><div class="gcards two">{relh}</div>
<div class="pn">{pn}</div>
</article>
<aside class="side"><details class="toc"><summary>On this page</summary><ol>{toc}</ol></details>
<div class="sidecta"><h3>Interested in {NAME}?</h3><p>Get the current price list, cost sheet and floor plans from the sales team.</p>
<a class="btn btn-gold" href="/#contact">Get price &amp; brochure</a><a class="btn btn-outline-light" href="{TEL}" data-config-phone>Call Now</a></div></aside></div>
</main>
<button id="toTop" type="button" aria-label="Back to top"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 19V5M5 12l7-7 7 7"/></svg></button><div id="toast" role="status"></div>
{footer(True)}
<script defer src="/js/config.js?v={VER}"></script><script defer src="/js/blog.js?v={VER}"></script>
</body></html>"""
    w(path.strip("/") + "/index.html", h + page)


def listing(path, title, desc, h1, dek, items, filt=False, crumb_name="Guides", parent=False):
    ld = [{"@context": "https://schema.org", "@graph": [org(), {"@type": "CollectionPage", "@id": DOMAIN + path + "#page", "url": DOMAIN + path, "name": title, "description": desc, "inLanguage": "en-IN", "isPartOf": {"@id": DOMAIN + "/#website"},
          "mainEntity": {"@type": "ItemList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "url": DOMAIN + guide_path(x), "name": x["title"]} for i, x in enumerate(items)]}},
          crumbs([("Home", "/")] + ([("Guides", "/blog/")] if parent else []) + [(crumb_name, path)])]}]
    chips = ""
    if filt:
        chips = ('<div class="chips2" role="group" aria-label="Filter guides"><button type="button" class="on" data-cat="all">All guides</button><button type="button" data-cat="project">Project pages</button>'
                 '<button type="button" data-cat="locality">Locality guides</button><button type="button" data-cat="buying">Buying guides</button><button type="button" data-cat="bhk">Home types by area</button><button type="button" data-cat="budget">By budget</button><button type="button" data-cat="topic">Kharadi flat guides</button><button type="button" data-cat="plans">Floor plans</button><button type="button" data-cat="amen">Amenity guides</button><button type="button" data-cat="tool">Calculators</button></div><p class="count" aria-live="polite"></p>')
    search = '<label class="search"><span class="sr-only">Search guides</span><input id="q" type="search" placeholder="Search guides, e.g. price, schools, metro" autocomplete="off"></label>' if filt else ""
    h = head(title, desc, path, ld, blog=True)
    crumbs_html = '<p class="crumbs"><a href="/">Home</a>' + (' &rsaquo; <a href="/blog/">Guides</a>' if parent else "") + f' &rsaquo; {crumb_name}</p>'
    page = f"""<body class="blog">
<div id="rp" aria-hidden="true"></div>
{header(True)}
<main id="main">
<section class="bhero">
<div class="container">{crumbs_html}<h1>{h1}</h1><p class="dek">{dek}</p>{search}</div></section>
<div class="container listing">
{chips}
<div class="gcards">{"".join(gcard(x, "h2") for x in items)}</div>
<div class="empty">No guides match your search. Try a different word.</div>
<div class="band"><div><h2>Interested in {NAME}?</h2><p>Get the current price list, cost sheet and floor plans.</p></div><div class="acts"><a class="btn btn-gold" href="/#contact">Get price &amp; brochure</a><a class="btn btn-outline-light" href="{TEL}" data-config-phone>Call Now</a></div></div>
</div></main><button id="toTop" type="button" aria-label="Back to top"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 19V5M5 12l7-7 7 7"/></svg></button><div id="toast" role="status"></div>
{footer(True)}
<script defer src="/js/config.js?v={VER}"></script><script defer src="/js/blog.js?v={VER}"></script>
</body></html>"""
    w(path.strip("/") + "/index.html", h + page)


def sitemap_html():
    path = "/sitemap/"
    sec = "".join(f'<h2>{CATS[c][1]}</h2><ul>' + "".join(f'<li><a href="{guide_path(x)}">{E(x["title"])}</a></li>' for x in GUIDES if x["cat"] == c) + "</ul>" for c in CATS)
    ld = [{"@context": "https://schema.org", "@graph": [org(), crumbs([("Home", "/"), ("Site map", path)])]}]
    h = head(f"Site Map | {NAME}", f"All pages of the {NAME} website: home, price list, home types, RERA details, amenities and locality guides.", path, ld, blog=True)
    page = f"""<body class="blog">
<div id="rp" aria-hidden="true"></div>
{header(True)}
<main id="main">
<section class="bhero"><div class="container"><p class="crumbs"><a href="/">Home</a> &rsaquo; Site map</p><h1>Site map: {BRAND}</h1><p class="dek">Every page on this website, in one place.</p></div></section>
<div class="container listing"><div class="post-body">
<h2>Main pages</h2><ul><li><a href="/">{BRAND}, home</a></li><li><a href="/blog/">All guides</a></li><li><a href="/blog/ceratec-central-park/">Project pages</a></li><li><a href="/blog/locality/">Locality guides</a></li><li><a href="/blog/buying-guides/">Buying guides</a></li></ul>
{sec}</div></div></main>
<button id="toTop" type="button" aria-label="Back to top"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 19V5M5 12l7-7 7 7"/></svg></button><div id="toast" role="status"></div>
{footer(True)}
<script defer src="/js/blog.js?v={VER}"></script>
</body></html>"""
    w("sitemap/index.html", h + page)


def utility_pages():
    ld = [{"@context": "https://schema.org", "@graph": [org()]}]
    for path, fn, t, d, h1, dek in (("/thank-you/", "thank-you/index.html", f"Thank You | {NAME}", "Thank you for your enquiry about Ceratec Central Park Greater Kharadi.", f"Thank you for your {SHORT} enquiry", f"We have received your enquiry for {SHORT}. The sales team will contact you shortly with the price list and brochure."),
                                     ("/404.html", "404.html", f"Page Not Found | {NAME}", "The page you are looking for could not be found.", f"Page not found at {SHORT}", "This page does not exist or has moved.")):
        hh = head(t, d, path, ld, robots="noindex, nofollow" if "thank" in path else "noindex, follow", blog=True)
        w(fn, hh + f"""<body class="blog"><div id="rp" aria-hidden="true"></div>{header(True)}
<main id="main"><section class="bhero"><div class="container"><h1>{h1}</h1><p class="dek">{dek}</p><p><a class="btn btn-gold" href="/">Back to the home page</a> <a class="btn btn-outline-light" href="/blog/">Browse guides</a></p></div></section></main>
{footer(True)}<script defer src="/js/blog.js?v={VER}"></script></body></html>""")


def legal_pages():
    ld = [{"@context": "https://schema.org", "@graph": [org()]}]
    for path, (t, d, body) in (("/about/", legal.ABOUT), ("/privacy-policy/", legal.PRIVACY), ("/cookie-policy/", legal.COOKIE)):
        title = f"{t} | {BRAND}"
        if len(title) > 60:
            title = f"{t} | Ceratec Central Park"
        hh = head(title, d[:160], path, ld, blog=True)
        heads = re.findall(r'<h2 id="([^"]+)">(.*?)</h2>', body)
        toc = "".join(f'<li><a href="#{a}">{x}</a></li>' for a, x in heads)
        w(path.strip("/") + "/index.html", hh + f"""<body class="blog"><div id="rp" aria-hidden="true"></div>{header(True)}
<main id="main"><section class="bhero"><div class="container"><p class="crumbs"><a href="/">Home</a> &rsaquo; {t}</p><h1>{t}: {BRAND}</h1><p class="dek">{E(d)}</p><div class="metarow"><span>Updated {TODAY}</span></div></div></section>
<div class="post-layout container"><article class="post-body">{body}</article>
<aside class="side"><details class="toc" open><summary>On this page</summary><ol>{toc}</ol></details></aside></div></main>
{footer(True)}<script defer src="/js/blog.js?v={VER}"></script></body></html>""")


def lastmods(urls):
    """Honest <lastmod>: a page's date changes only when its content changes (dates and ?v= versions are ignored in the hash).
    State lives in scripts/lastmod.json. The page's own dateModified and 'Updated' text are rewritten to match."""
    import hashlib
    mf = os.path.join(ROOT, "scripts", "lastmod.json")
    old = json.load(open(mf)) if os.path.exists(mf) else {}
    new, out = {}, {}
    for u in urls:
        fp = os.path.join(ROOT, u.strip("/"), "index.html") if u != "/" else os.path.join(ROOT, "index.html")
        h = open(fp, encoding="utf8").read()
        norm = re.sub(r"\?v=[0-9a-f]+", "", re.sub(r"20\d\d-\d\d-\d\d", "", h))
        dg = hashlib.md5(norm.encode()).hexdigest()
        prev = old.get(u)
        date = prev["date"] if prev and prev["hash"] == dg else TODAY
        new[u] = {"hash": dg, "date": date}
        out[u] = date
        if date != TODAY:
            h2 = re.sub(r"20\d\d-\d\d-\d\d", lambda m: date if m.group(0) == TODAY else m.group(0), h)
            if h2 != h:
                open(fp, "w", encoding="utf8").write(h2)
    json.dump(new, open(mf, "w"), indent=0, sort_keys=True)
    return out


def static_files():
    urls = ["/", "/blog/"] + [f"/blog/{CATS[c][0]}/" for c in CATS] + [guide_path(x) for x in GUIDES if not x.get("noindex")] + ["/sitemap/", "/about/", "/privacy-policy/", "/cookie-policy/"]
    lm = lastmods(urls)
    w("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"  <url><loc>{DOMAIN}{u}</loc><lastmod>{lm[u]}</lastmod></url>\n" for u in urls) + "</urlset>\n")
    ks = [("Home", "/"), ("Price list", "/blog/ceratec-central-park/ceratec-central-park-price-list/"), ("Home types and carpet areas", "/blog/ceratec-central-park/ceratec-central-park-floor-plans/"),
          ("RERA details", "/blog/ceratec-central-park/ceratec-central-park-rera-details/"), ("Amenities", "/blog/ceratec-central-park/ceratec-central-park-amenities/"),
          ("All guides", "/blog/"), ("Floor plans by type and area", "/blog/floor-plans/"), ("Amenity guides", "/blog/amenity-guides/"), ("Flats by budget", "/blog/flats-by-budget/"), ("Home types by area", "/blog/home-types-by-area/"), ("Kharadi flat guides", "/blog/kharadi-flat-guides/"), ("Calculators", "/blog/calculators/"), ("About this site", "/about/")]
    w("llms.txt", f"# {NAME}\n\n> {NAME} by {DEV}: 2, 3 and 4.5 BHK homes at Awhalwadi, Kharadi, Pune, from {PRICE_FROM} to {PRICE_TO}. Prices, areas and offers come from the developer's launch material and are subject to change; verify RERA on MahaRERA.\n\n## Key pages\n\n" + "\n".join(f"- [{n}]({DOMAIN}{p})" for n, p in ks) + "\n")
    w("robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: {DOMAIN}/sitemap.xml\n")
    w("manifest.webmanifest", json.dumps({"name": SHORT, "short_name": NAME, "start_url": "/", "display": "standalone", "background_color": "#ffffff", "theme_color": "#8e0f1c",
                                          "icons": [{"src": "/images/icon-192.png", "sizes": "192x192", "type": "image/png"}, {"src": "/images/icon-512.png", "sizes": "512x512", "type": "image/png"}]}, indent=2))
    w(".htaccess", open(os.path.join(ROOT, "scripts", "htaccess.tpl")).read().replace("@@HOST@@", "ceratecentralpark.com"))
    return len(urls)


if __name__ == "__main__":
    home()
    for i, g_ in enumerate(GUIDES):
        guide_page(i, g_)
    listing("/blog/", f"{NAME} Guides | Pune", f"Guides for {NAME}: price list, home types, RERA, amenities, commute, schools, hospitals and buying advice.", f"{NAME} guides", "Project pages, locality guides and buying advice for homes at Awhalwadi, Kharadi, Pune. Search or filter by topic.", GUIDES, filt=True)
    for c, (slug, name, d) in CATS.items():
        listing(f"/blog/{slug}/", f"{name} | {NAME}", d[:160], f"{name}: {BRAND}", d, [x for x in GUIDES if x["cat"] == c], crumb_name=name, parent=True)
    sitemap_html()
    utility_pages()
    legal_pages()
    import shutil
    for g_ in UNPUBLISHED:      # a guide that is not due yet has no page, even if an earlier build wrote one
        d = os.path.join(ROOT, "blog", CATS[g_["cat"]][0], g_["slug"])
        if os.path.isdir(d):
            shutil.rmtree(d)
    print("built; sitemap urls:", static_files(), "| scheduled, not yet live:", len(UNPUBLISHED))
