# -*- coding: utf-8 -*-
"""Programmatic "home type x place" page builder.

Generates, for every BHK type the project really sells and every place in PLACES_SEO:
    /blog/home-types-by-area/<n>-bhk-flats-in-<place>/      (e.g. 2 BHK flats in Kharadi, in Awhalwadi, in Pune)
and one "flats in <place>" overview page per place.

Rules that keep this from becoming thin/doorway content:
  * A BHK page is only generated for a type the project actually lists (derived from content.GROUPS).
    Types it does not sell (2.5, 3.5, 4, 5, 5.5, 6 BHK here) are skipped by default; set UNLISTED = "noindex"
    to build honest "not offered, nearest option is ..." pages that are kept out of the sitemap and hubs.
  * Every page is filled from the project's own figures (area, price, per sq ft, EMI examples) plus
    place-specific and type-specific copy, so no two pages share a body.
  * Nothing about a place is invented: distances are never stated; readers get live map links instead.

To reuse on another project: edit the CONFIG block and the text dictionaries only.
"""
import content as C

# ------------------------------------------------------------------ CONFIG
ALL_BHK = ["2", "2.5", "3", "3.5", "4", "4.5", "5", "5.5", "6"]
# BHK label -> content.GROUPS "g" value for types the project sells. Everything else is "not listed".
LISTED = {"2": "2 BHK", "3": "3 BHK", "4.5": "4.5 BHK Duplex"}
UNLISTED = "skip"          # "skip" (default, recommended) or "noindex" (build pages, keep out of sitemap/hubs)
CAT = "bhk"
CAT_SLUG = "home-types-by-area"

# enabled=False places are written but not built. Turn on only with real, useful local copy.
PLACES_SEO = [
    dict(key="kharadi", name="Kharadi", kind="locality", enabled=True,
         about="Kharadi is an east Pune locality known for its IT parks. The project's listing names EON IT Park, World Trade Center Pune and Gera Commerzone among nearby workplaces, so buyers who work there often search for homes in Kharadi first.",
         why="Searching for a home in Kharadi usually means weighing the commute to those offices against price and size. Use the live map links below to check the route and travel time at your own commute hours, rather than relying on a quoted distance.",
         maps=["EON IT Park, Kharadi", "World Trade Center Pune, Kharadi", "Gera Commerzone, Kharadi"], scenario="income",
         extra=[("Plan the commute before you plan the budget", "Pick the office you would travel to most often, set the map to your usual leaving time and note the journey on three different weekdays. Repeat it for the school run and, if you fly often, for the airport. For many buyers the whole case for Kharadi is a shorter office commute, so measure it instead of assuming it."),
                ("Everyday needs around Kharadi", "Visit on a weekday evening and again on a weekend morning. Watch how the roads near the project handle traffic, find the nearest school and hospital on the map and time a grocery run. Our locality guides on <a href=\"/blog/locality/getting-around-awhalwadi-kharadi/\">getting around</a> and <a href=\"/blog/locality/schools-and-hospitals-near-awhalwadi-kharadi/\">schools and hospitals</a> list what to check.")]),
    dict(key="awhalwadi", name="Awhalwadi", kind="micro", enabled=True,
         about="Awhalwadi is the part of Kharadi where Ceratec Central Park stands, and it is where Ceratec Group describes its 26-acre, 26-tower Greater Kharadi development.",
         why="Awhalwadi is a smaller search area than Kharadi, so a buyer who types it in already knows the address. Check the access road on the map at peak hours and see how the entrance connects to the main Kharadi roads.",
         maps=["Awhalwadi Road, Kharadi", "Ceratec Central Park Awhalwadi Pune"], scenario="upfront",
         extra=[("Finding the project on the ground", "Search Ceratec Central Park Awhalwadi on the map and check which road the entrance faces and how you reach it from the main Kharadi roads. Try the approach in both directions at peak hours, because the last few hundred metres of an access road often decide how a commute feels."),
                ("Greater Kharadi and what it means for early residents", "Ceratec Group describes Greater Kharadi as 26 acres with 26 towers. Ask which towers belong to Central Park, which are completed first and how later construction phases will affect noise, dust and access for the first residents. Our <a href=\"/blog/ceratec-central-park/ceratec-central-park-kharadi-overview/\">project overview</a> has the questions to ask.")]),
    dict(key="pune", name="Pune", kind="city", enabled=True,
         about="Pune buyers often compare east Pune projects with the western IT belt and the city centre. Ceratec Central Park sits in Kharadi on the east side, with the airport at Lohegaon listed among its nearby landmarks.",
         why="If you are comparing across the city, start with your own commute: where you work, where family lives and where the children will study. Then compare total cost and carpet area, not just the headline rate.",
         maps=["Pune International Airport, Lohegaon", "Kharadi, Pune"], scenario="budget",
         extra=[("A simple way to compare across Pune", "Make a table with one row per project and these columns: carpet area, total price including all charges, price per sq ft of carpet, declared possession date, RERA number and your commute in minutes. Fill it from the cost sheet, not from advertisements. The cheapest headline rate is rarely the cheapest home once charges are added."),
                ("Where east Pune fits", "East Pune suits buyers who work in Kharadi or near the airport and want a shorter commute. Buyers who work in the western IT belt or in the old city should test that commute honestly before they shortlist Kharadi. A good home far from your workplace becomes an expensive daily decision.")]),
    dict(key="wagholi", name="Wagholi", kind="nearby", enabled=False,
         scenario="budget", extra=[], about="Wagholi is listed among the places near the project.", why="Check the route to Kharadi on the map.", maps=["Wagholi, Pune"]),
    dict(key="viman-nagar", name="Viman Nagar", kind="nearby", enabled=False,
         scenario="budget", extra=[], about="Viman Nagar is a neighbouring locality.", why="Check the route to Kharadi on the map.", maps=["Viman Nagar, Pune"]),
    dict(key="hadapsar", name="Hadapsar", kind="nearby", enabled=False,
         scenario="budget", extra=[], about="Hadapsar is a neighbouring locality.", why="Check the route to Kharadi on the map.", maps=["Hadapsar, Pune"]),
]

# ------------------------------------------------------------------ per-type copy (generic buyer advice, no project facts)
SUIT = {
    "2": "A 2 BHK suits a couple, a small family or a first-time buyer. It keeps the monthly instalment and the maintenance bill lower, and the second bedroom can double as a study or a home office.",
    "2.5": "A 2.5 BHK adds a small extra room to a 2 BHK, often used as a study, a prayer room or a nursery. It suits families that need one more room without moving to a full 3 BHK.",
    "3": "A 3 BHK suits a growing family, parents living with you or a household that works from home. The third bedroom gives you flexibility that a 2 BHK cannot.",
    "3.5": "A 3.5 BHK adds a flexible room to a 3 BHK. It suits larger families, or households that want a separate study or guest room.",
    "4": "A 4 BHK suits a large family or a joint household that wants a bedroom for every adult generation.",
    "4.5": "A 4.5 BHK duplex suits a large household that wants two levels, more privacy between living and sleeping areas, and the most space the project offers.",
    "5": "A 5 BHK suits a joint family or a household that needs separate suites for several generations.",
    "5.5": "A 5.5 BHK adds a flexible room to a 5 BHK, for a joint family that also needs a study or a staff room.",
    "6": "A 6 BHK is a very large home for a joint family and is rare in a typical apartment project.",
}
CHECK = {
    "2": ["Is the second bedroom big enough for a double bed and a wardrobe?", "Does the kitchen have room for a utility or washing area?", "Which way do the balconies face, and what do they overlook?"],
    "2.5": ["Is the extra room a proper room with a window, or an alcove?", "Can the extra room fit a desk and a bed, or only one of them?", "Which way do the balconies face?"],
    "3": ["Do all three bedrooms get a window and a usable wall for a bed?", "Is there a common bathroom and an attached bathroom for the master bedroom?", "Is there a separate utility area and a dry balcony?"],
    "3.5": ["Does the half room have a window and its own door?", "Is the layout open or does it waste area in passages?", "How many bathrooms come with it?"],
    "4": ["Are the bedrooms spread so that parents and children get privacy?", "Is there a separate utility and servant area?", "How many parking spaces come with the home?"],
    "4.5": ["Where do the stairs sit, and how much of the area do they take?", "What are the ceiling heights on each level, and is there a double-height space?", "Is the quoted price all-inclusive, and how many parking spaces come with it?"],
    "5": ["Are there enough bathrooms for the number of bedrooms?", "Is there a separate entrance or service area?", "How many parking spaces come with the home?"],
    "5.5": ["Does the extra room have a window and its own door?", "Are there enough bathrooms for the number of bedrooms?", "How many parking spaces come with the home?"],
    "6": ["How are the bedrooms grouped and how many bathrooms are there?", "Is there separate service access?", "How many parking spaces come with the home?"],
}


def emi(p, rate, years):
    r = rate / 1200.0
    n = years * 12
    return round(p * r * (1 + r) ** n / ((1 + r) ** n - 1))


def inr(v):
    return f"₹{v / 1e7:.2f} Cr" if v >= 1e7 else f"₹{v / 1e5:.2f} Lakh"


def slugn(b):
    return b.replace(".", "-")


def label(b):
    return f"{b} BHK Duplex" if b == "4.5" else f"{b} BHK"


def grp(b):
    return next(x for x in C.GROUPS if x["g"] == LISTED[b])


def page_slug(b, pk):
    return f"{slugn(b)}-bhk-duplex-in-{pk}" if b == "4.5" else f"{slugn(b)}-bhk-flats-in-{pk}"


def maps_links(pl):
    return "".join(f'<li><a href="{C.maps(q)}" target="_blank" rel="noopener">{q}</a> (live map, check route and time)</li>' for q in pl["maps"])


def other_links(b, pl, places):
    same_place = [f'<li><a href="/blog/{CAT_SLUG}/{page_slug(o, pl["key"])}/">{label(o)} in {pl["name"]}</a></li>' for o in LISTED if o != b]
    same_type = [f'<li><a href="/blog/{CAT_SLUG}/{page_slug(b, p["key"])}/">{label(b)} in {p["name"]}</a></li>' for p in places if p["key"] != pl["key"]]
    return ('<ul>' + "".join(same_place + same_type) +
            f'<li><a href="/blog/{CAT_SLUG}/flats-in-{pl["key"]}/">All flats in {pl["name"]}</a></li>'
            f'<li><a href="/blog/{CAT_SLUG}/simplex-flats-in-{pl["key"]}/">Simplex flats in {pl["name"]}</a></li><li><a href="/blog/{CAT_SLUG}/duplex-flats-in-{pl["key"]}/">Duplex flats in {pl["name"]}</a></li>'
            '<li><a href="/blog/ceratec-central-park/ceratec-central-park-price-list/">Full price list</a></li>'
            '<li><a href="/blog/ceratec-central-park/ceratec-central-park-floor-plans/">All home types and carpet areas</a></li></ul>')


def scenario(b, pl, G, lo, hi, lab):
    lo_pps = round(lo / min(c[5] for c in C.CONFIGS if c[0] in G["keys"]), -1)
    k = pl["scenario"]
    if k == "income":
        e = emi(int(lo * 0.8), 9, 20)
        need = round(e / 0.40, -3)
        return ("A rough affordability check", f"A common rule of thumb is to keep total loan EMIs below about 40% of monthly take-home income, though lenders differ. On that basis, an EMI of about ₹{e:,} (80% of the lowest listed {lab} price, 9% a year, 20 years) points to a household take-home income of roughly ₹{need:,.0f} a month. Treat this as a conversation starter with your bank, not an approval.")
    if k == "upfront":
        dp = int(lo * 0.2)
        tok = C.TOKENS[0]
        return ("Upfront cash to plan for", f"If you pay 20% of the lowest listed {lab} price ({inr(lo)}) as a down payment, that is about {inr(dp)}. The launch offer lets you reserve with a token, {tok['name']} at {tok['amount']}, before the rest is due. Stamp duty, registration, GST where applicable, maintenance deposits and parking are separate, so ask for them in writing on the cost sheet.")
    return ("What your budget buys", f"At the lowest listed rate of about ₹{lo_pps:,.0f} per sq ft of carpet area, a budget of ₹1 crore buys roughly {round(1e7 / lo_pps):,} sq ft of carpet area in this home type, and ₹1.5 crore buys roughly {round(1.5e7 / lo_pps):,} sq ft. Use the same sum on every project you compare, using carpet area and the full payable price.")


def bhk_page(b, pl, places):
    G = grp(b)
    lo, hi = G["low"], G["high"]
    cfgs = [c for c in C.CONFIGS if c[0] in G["keys"]]
    n_var = len(cfgs)
    pps = C.ppsf(cfgs[0][7], cfgs[0][5], cfgs[-1][8], cfgs[-1][6]) if n_var else ""
    area = G["range"]
    lab = label(b)
    place = pl["name"]
    loan = int(lo * 0.8)
    ex = [(r, emi(loan, r, 20)) for r in (8, 9, 10)]
    ex_txt = ", ".join(f"₹{v:,} a month at {r}%" for r, v in ex)
    where = place if pl["kind"] == "city" else f"{place}, Pune"
    title = f"4.5 BHK Duplex in {where} from {G['from']}" if b == "4.5" else f"{b} BHK Flats in {where} from {G['from']}"
    desc = (f"{lab} homes at Ceratec Central Park, {where} (Awhalwadi, Kharadi): {area} carpet, {inr(lo)} to {inr(hi)}, with price table and EMI examples.")[:160]
    pre = "in" if pl["kind"] != "city" else "in"
    intro = (f"<h2 id=\"overview\">{lab} homes at Ceratec Central Park</h2>"
             f"<p>If you are looking for a {lab} {pre} {place}, Ceratec Central Park Greater Kharadi by Ceratec Group offers {n_var} {lab} "
             f"{'variant' if n_var == 1 else 'variants'} at Awhalwadi, Kharadi, Pune. Carpet areas run {area}, and prices run from {inr(lo)} to {inr(hi)} (terms and conditions apply). "
             f"That works out to about {pps} per sq ft of carpet area on our own arithmetic.</p>"
             f"@@SIZETABLE:{G['g']}@@"
             f"<p class=\"note\">*Prices and carpet areas as given in the developer's launch material; prices are subject to change, so ask for the current cost sheet.</p>")
    sc = scenario(b, pl, G, lo, hi, lab)
    ex_secs = "".join(f"<h2 id=\"x{i}\">{h}</h2><p>{t}</p>" for i, (h, t) in enumerate(pl["extra"]))
    sect_place = (f"<h2 id=\"place\">Why look in {place}</h2><p>{pl['about']}</p><p>{pl['why']}</p><ul>{maps_links(pl)}</ul>" + ex_secs)
    sect_sc = f"<h2 id=\"scenario\">{sc[0]}</h2><p>{sc[1]}</p>"
    sect_suit = f"<h2 id=\"who\">Who a {lab} suits</h2><p>{SUIT[b]}</p>"
    sect_cost = (f"<h2 id=\"cost\">What a {lab} costs per month</h2>"
                 f"<p>As an illustration only, if you borrowed 80% of the lowest listed {lab} price ({inr(lo)}), the loan would be about {inr(loan)}. Over 20 years the EMI would be about {ex_txt}. "
                 "Your own rate, tenure and down payment will change this, so ask your bank for a quote. Maintenance and parking charges are extra.</p>@@EMITABLE@@")
    sect_check = f"<h2 id=\"check\">What to check inside a {lab}</h2><ul>" + "".join(f"<li>{x}</li>" for x in CHECK[b]) + "</ul>"
    tk = C.TOKENS[0]
    tp = C.TOKENS[1]
    sect_faq = (f"<h2 id=\"faq\">Quick answers</h2>"
                f"<p><strong>What is the price of a {lab} at Ceratec Central Park?</strong> From {inr(lo)} to {inr(hi)}, depending on the variant and floor. Terms and conditions apply.</p>"
                f"<p><strong>What is the carpet area?</strong> {area}.</p>"
                f"<p><strong>Is there a token offer?</strong> Yes, the launch material lists a {tk['name']} of {tk['amount']} with total benefits of {tk['total']} and a {tp['name']} of {tp['amount']} with total benefits of {tp['total']}. Terms and conditions apply.</p>"
                f"<p><strong>Is the project RERA registered?</strong> The number will be published here once the developer confirms it. Verify it on MahaRERA before paying any token.</p>")
    sect_more = f"<h2 id=\"more\">More in {place}</h2>" + other_links(b, pl, places) + "<p>Read the <a href=\"/blog/ceratec-central-park/" + ({"2": "2-bhk-flats-in-kharadi-awhalwadi", "3": "3-bhk-flats-in-kharadi-awhalwadi", "4.5": "4-5-bhk-duplex-in-kharadi-awhalwadi"}[b]) + f"/\">full {lab} guide</a> for questions to ask the sales team.</p>"
    body = intro + sect_place + sect_suit + sect_cost + sect_sc + sect_check + sect_faq + sect_more + C.CTA
    faq = [(f"What is the price of a {lab} at Ceratec Central Park?", f"From {inr(lo)} to {inr(hi)}, depending on the variant and floor. Terms and conditions apply."),
           ("What is the carpet area?", f"{area}."),
           ("Is there a token offer?", f"Yes, the launch material lists a {tk['name']} of {tk['amount']} with total benefits of {tk['total']} and a {tp['name']} of {tp['amount']} with total benefits of {tp['total']}. Terms and conditions apply."),
           ("Is the project RERA registered?", "The number will be published here once the developer confirms it. Verify it on MahaRERA before paying any token.")]
    return dict(slug=page_slug(b, pl["key"]), cat=CAT, title=title, desc=desc, faq=faq,
                takeaways=[f"{lab} homes at Ceratec Central Park run {area} carpet, from {inr(lo)} to {inr(hi)}.",
                           f"The project is at Awhalwadi, Kharadi, Pune: use the map links to check your {place} route.",
                           "Compare total cost and carpet area, and verify RERA before paying a token."], body=body)


def overview_page(pl, places):
    place = pl["name"]
    where = place if pl["kind"] == "city" else f"{place}, Pune"
    title = f"Flats in {where}: 2, 3 & 4.5 BHK from {C.PRICE_FROM}"
    if len(title) > 60:
        title = f"Flats in {where}: 2, 3 & 4.5 BHK Homes"
    desc = (f"New flats in {place}, Pune at Ceratec Central Park Greater Kharadi: 2, 3 and 4.5 BHK from {C.PRICE_FROM} to {C.PRICE_TO}, 50+ amenities and token booking offers.")[:160]
    types = "".join(f'<li><a href="/blog/{CAT_SLUG}/{page_slug(b, pl["key"])}/">{label(b)} flats in {place}</a>: {grp(b)["range"]} carpet, from {grp(b)["from"]}</li>' for b in LISTED)
    G2 = grp("2")
    ov_scn = scenario("2", pl, G2, G2["low"], G2["high"], "2 BHK")
    amen = ", ".join(a[0].lower() + a[1:] if not a.startswith(("Yoga",)) else a for a in C.AMENITIES[:8]) + " and more"
    body = (f"<h2 id=\"overview\">Flats in {place} at Ceratec Central Park</h2>"
            f"<p>Ceratec Central Park Greater Kharadi, by Ceratec Group, offers 2 BHK, 3 BHK and 4.5 BHK duplex homes at Awhalwadi, Kharadi, Pune, priced from {C.PRICE_FROM} to {C.PRICE_TO} (terms and conditions apply). "
            f"If you are searching for flats in {place}, this is how the home types compare. You can also browse <a href=\"/blog/{CAT_SLUG}/simplex-flats-in-{pl['key']}/\">simplex flats in {place}</a> (single-level 2 and 3 BHK) and <a href=\"/blog/{CAT_SLUG}/duplex-flats-in-{pl['key']}/\">duplex flats in {place}</a>.</p><ul>{types}</ul>"
            f"<h2 id=\"place\">About {place}</h2><p>{pl['about']}</p><p>{pl['why']}</p><ul>{maps_links(pl)}</ul>"
            + "".join(f"<h2 id=\"x{i}\">{h}</h2><p>{t}</p>" for i, (h, t) in enumerate(pl["extra"])) +
            f"<h2 id=\"scenario\">{ov_scn[0]}</h2><p>{ov_scn[1]}</p>"
            f"<h2 id=\"price\">Prices by home type</h2><p>The table lists every variant with its carpet area and price. Our per sq ft figure is arithmetic on the listed price and carpet area.</p>@@PRICETABLE@@"
            f"<h2 id=\"offers\">Token booking offers</h2><p>The launch material lists two token offers. Terms and conditions apply.</p>@@TOKENTABLE@@"
            f"<h2 id=\"amenities\">50+ amenities</h2><p>Highlights include {amen}. The amenity list is indicative and follows the sanctioned plans. See the <a href=\"/blog/buying-guides/ceratec-central-park-amenities-buyers-guide/\">guide to which amenities you will use</a>.</p>"
            "<h2 id=\"next\">Before you decide</h2><p>Verify the RERA registration on MahaRERA, ask for the current cost sheet and visit the site. Read <a href=\"/blog/buying-guides/ceratec-central-park-token-booking-explained/\">token booking explained</a> before you pay anything.</p>"
            + C.CTA)
    return dict(slug=f"flats-in-{pl['key']}", cat=CAT, title=title, desc=desc,
                takeaways=[f"2, 3 and 4.5 BHK homes from {C.PRICE_FROM} to {C.PRICE_TO}.", f"Located at Awhalwadi, Kharadi: check your {place} route on the live map.", "50+ amenities and Gold and Platinum token offers."], body=body)


def unlisted_page(b, pl, places):
    near = min(LISTED, key=lambda x: abs(float(x) - float(b)))
    lab = label(b)
    place = pl["name"]
    title = f"{b} BHK Flats in {place}, Pune: What Ceratec Offers"
    body = (f"<h2 id=\"overview\">{lab} homes</h2><p>Ceratec Central Park Greater Kharadi does not list a {lab} home. The nearest type it sells is the {label(near)}, "
            f"with {grp(near)['range']} carpet from {grp(near)['from']}.</p>"
            f"<p>See <a href=\"/blog/{CAT_SLUG}/{page_slug(near, pl['key'])}/\">{label(near)} flats in {place}</a> or <a href=\"/blog/{CAT_SLUG}/flats-in-{pl['key']}/\">all flats in {place}</a>.</p>" + C.CTA)
    return dict(slug=page_slug(b, pl["key"]), cat=CAT, title=title, desc=f"Ceratec Central Park does not list a {lab}. See the nearest option in {place}, Pune."[:160],
                takeaways=[f"No {lab} is listed.", f"Nearest type: {label(near)}.", "Ask the sales team about current availability."], body=body, noindex=True)


# ------------------------------------------------------------------ simplex / duplex pages
LEVELS = {
    "duplex": dict(word="Duplex", keys_fn=lambda: [c[0] for c in C.CONFIGS if c[1] == "4.5 BHK Duplex"],
                   define="A duplex apartment spreads one home over two connected levels with an internal staircase, usually with living areas on one level and bedrooms on the other.",
                   suits="A duplex suits a large household that wants privacy between day and night areas, a feeling of a house inside an apartment, and the most carpet area in the project. It is less convenient for anyone who finds stairs difficult, so think about the oldest and youngest members of the family.",
                   check=["Where do the stairs sit, how wide are they and how much carpet area do they use?", "What is the ceiling height on each level, and is there a double-height space?", "Is there a bedroom and a bathroom on the entry level, useful for parents or guests?", "Is the quoted price all-inclusive, and how many parking spaces come with it?", "How is the staircase finished and is there a railing safe for children?"],
                   faq_extra="The launch material lists the 4.5 BHK duplex in a separate row from the single-level 2 BHK and 3 BHK homes."),
    "simplex": dict(word="Simplex", keys_fn=lambda: [c[0] for c in C.CONFIGS if c[1] != "4.5 BHK Duplex"],
                    define="A simplex apartment is an ordinary single-level flat: every room is on one floor, with no internal stairs.",
                    suits="A simplex suits most households. It is easier to furnish, easier for children and older family members, and usually cheaper per sq ft to buy and to maintain than a duplex. Because the launch material lists the duplex separately, the 2 BHK and 3 BHK variants at Ceratec Central Park are the single-level, simplex homes.",
                    check=["Do all rooms get a window and a usable wall for furniture?", "Is the layout open, or does passage area eat into the carpet area?", "Which way do the balconies face and what do they overlook?", "Is there a separate utility area and a dry balcony?", "What exactly do the Smart and Garden variants add, and is it in the quoted price?"],
                    faq_extra="The 2 BHK and 3 BHK homes are single-level apartments, so they are the project's simplex options."),
}


def level_page(kind, pl, places):
    L = LEVELS[kind]
    keys = L["keys_fn"]()
    cfgs = [c for c in C.CONFIGS if c[0] in keys]
    lo = min(c[7] for c in cfgs)
    hi = max(c[8] for c in cfgs)
    a_lo = min(c[5] for c in cfgs)
    a_hi = max(c[6] for c in cfgs)
    place = pl["name"]
    where = place if pl["kind"] == "city" else f"{place}, Pune"
    word = L["word"]
    names = ", ".join(c[2] for c in cfgs)
    pps_lo = round(min(c[7] / c[5] for c in cfgs), -1)
    pps_hi = round(max(c[8] / c[6] for c in cfgs), -1)
    title = f"{word} Flats in {where} from {inr(lo)}"
    desc = (f"{word} apartments at Ceratec Central Park, {where}: {a_lo:,}–{a_hi:,} sq ft carpet, {inr(lo)} to {inr(hi)}, with a price table, EMI examples and a buyer checklist.")[:160]
    G = dict(keys=keys, low=lo, high=hi)
    sc = scenario("2", pl, G, lo, hi, f"{word.lower()}")
    other = "duplex" if kind == "simplex" else "simplex"
    oc = [c for c in C.CONFIGS if c[0] in LEVELS[other]["keys_fn"]()]
    o_lo, o_hi = min(c[7] for c in oc), max(c[8] for c in oc)
    o_a = (min(c[5] for c in oc), max(c[6] for c in oc))
    compare = ('<table class="tbl"><thead><tr><th>Level type</th><th>Carpet area</th><th>Price*</th></tr></thead><tbody>'
               f'<tr><td>Simplex (2 and 3 BHK)</td><td>{min(c[5] for c in C.CONFIGS if c[1] != "4.5 BHK Duplex"):,}–{max(c[6] for c in C.CONFIGS if c[1] != "4.5 BHK Duplex"):,} sq ft</td><td>{inr(min(c[7] for c in C.CONFIGS if c[1] != "4.5 BHK Duplex"))} – {inr(max(c[8] for c in C.CONFIGS if c[1] != "4.5 BHK Duplex"))}</td></tr>'
               f'<tr><td>Duplex (4.5 BHK)</td><td>{min(c[5] for c in C.CONFIGS if c[1] == "4.5 BHK Duplex"):,}–{max(c[6] for c in C.CONFIGS if c[1] == "4.5 BHK Duplex"):,} sq ft</td><td>{inr(min(c[7] for c in C.CONFIGS if c[1] == "4.5 BHK Duplex"))} – {inr(max(c[8] for c in C.CONFIGS if c[1] == "4.5 BHK Duplex"))}</td></tr></tbody></table>')
    ex_secs = "".join(f"<h2 id=\"x{i}\">{h}</h2><p>{t}</p>" for i, (h, t) in enumerate(pl["extra"]))
    loan = int(lo * 0.8)
    body = (f"<h2 id=\"overview\">{word} flats and apartments at Ceratec Central Park</h2>"
            f"<p>{L['define']} Ceratec Central Park Greater Kharadi by Ceratec Group offers {word.lower()} homes at Awhalwadi, Kharadi, Pune: {names}. "
            f"Carpet areas run {a_lo:,}–{a_hi:,} sq ft and prices run from {inr(lo)} to {inr(hi)} (terms and conditions apply), or roughly ₹{pps_lo:,.0f} to ₹{pps_hi:,.0f} per sq ft of carpet area on our own arithmetic.</p>"
            f"@@SIZETABLE:{'4.5 BHK Duplex' if kind == 'duplex' else 'ALL_SIMPLEX'}@@"
            "<p class=\"note\">*Prices and carpet areas as given in the developer's launch material; prices are subject to change, so ask for the current cost sheet.</p>"
            f"<h2 id=\"who\">Who a {word.lower()} suits</h2><p>{L['suits']}</p>"
            f"<h2 id=\"compare\">Simplex and duplex side by side</h2><p>{L['faq_extra']}</p>{compare}"
            f"<h2 id=\"place\">Looking for a {word.lower()} in {place}</h2><p>{pl['about']}</p><p>{pl['why']}</p><ul>{maps_links(pl)}</ul>{ex_secs}"
            f"<h2 id=\"cost\">What it costs per month</h2><p>As an illustration only, borrowing 80% of the lowest listed {word.lower()} price ({inr(lo)}) means a loan of about {inr(loan)}. "
            f"Over 20 years that is about ₹{emi(loan, 8, 20):,} a month at 8%, ₹{emi(loan, 9, 20):,} at 9% and ₹{emi(loan, 10, 20):,} at 10%. Maintenance and parking are extra.</p>@@EMITABLE@@"
            f"<h2 id=\"scenario\">{sc[0]}</h2><p>{sc[1]}</p>"
            f"<h2 id=\"check\">What to check in a {word.lower()} apartment</h2><ul>" + "".join(f"<li>{x}</li>" for x in L["check"]) + "</ul>"
            f"<h2 id=\"more\">More in {place}</h2><ul>"
            f'<li><a href="/blog/{CAT_SLUG}/{kind_slug(other, pl["key"])}/">{LEVELS[other]["word"]} flats in {place}</a></li>'
            + "".join(f'<li><a href="/blog/{CAT_SLUG}/{page_slug(b, pl["key"])}/">{label(b)} in {place}</a></li>' for b in LISTED) +
            f'<li><a href="/blog/{CAT_SLUG}/flats-in-{pl["key"]}/">All flats in {place}</a></li>'
            '<li><a href="/blog/buying-guides/2-bhk-vs-3-bhk-vs-duplex-at-ceratec-central-park/">2 BHK, 3 BHK or duplex: how to choose</a></li>'
            '<li><a href="/blog/ceratec-central-park/ceratec-central-park-price-list/">Full price list</a></li></ul>' + C.CTA)
    return dict(slug=kind_slug(kind, pl["key"]), cat=CAT, title=title, desc=desc,
                takeaways=[f"{word} homes at Ceratec Central Park: {a_lo:,}–{a_hi:,} sq ft carpet, {inr(lo)} to {inr(hi)}.",
                           f"{L['define']}", f"The project is at Awhalwadi, Kharadi: check your {place} route on the live map."], body=body)


def kind_slug(kind, pk):
    return f"{kind}-flats-in-{pk}"


def build():
    places = [p for p in PLACES_SEO if p["enabled"]]
    out = []
    for pl in places:
        for b in ALL_BHK:
            if b in LISTED:
                out.append(bhk_page(b, pl, places))
            elif UNLISTED == "noindex":
                out.append(unlisted_page(b, pl, places))
        out.append(level_page("simplex", pl, places))
        out.append(level_page("duplex", pl, places))
        out.append(overview_page(pl, places))
    return out


for _p in build():
    C.GUIDES.append(_p)
