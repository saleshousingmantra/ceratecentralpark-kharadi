# -*- coding: utf-8 -*-
"""Keyword-targeting pages beyond the home-type x place set (see pseo.py).

Families
  budget   flats under Rs 90 lakh / 1 / 1.25 / 1.5 / 2 crore, for Kharadi and Pune (computed from the project's own prices)
  topic    workplace/airport proximity, new launch, premium, IT professionals, first home, family, investors,
           brochure, possession, location, reviews, site visit, carpet-area and loan explainers
  tool     EMI calculator and total-cost calculator (static, client-side)

Same rules as pseo.py: only project facts from content.py, no invented distances, rates, reviews or dates;
anything unknown is framed as "what to ask / where to verify".
"""
import content as C
import pseo as P

emi, inr = P.emi, P.inr

CATS_NEW = {
    "budget": ("flats-by-budget", "Flats by budget", "What each budget buys at Ceratec Central Park Greater Kharadi: options, EMI, down payment and carpet area for Kharadi and Pune."),
    "topic": ("kharadi-flat-guides", "Kharadi flat guides", "Flats near Kharadi workplaces, new launch, premium, first-home and investor guides, plus brochure, possession and location answers."),
    "tool": ("calculators", "Calculators", "Home loan EMI and total flat cost calculators for Ceratec Central Park Greater Kharadi."),
}
LABELS_NEW = {"budget": "Budget guide", "topic": "Kharadi flat guide", "tool": "Calculator"}

BUDGETS = [(9000000, "₹90 Lakh", "90-lakh"), (10000000, "₹1 Crore", "1-crore"), (12500000, "₹1.25 Crore", "1-25-crore"),
           (15000000, "₹1.5 Crore", "1-5-crore"), (20000000, "₹2 Crore", "2-crore")]
BUDGET_PLACES = ["kharadi"]   # a Pune twin of each budget page would be a near-duplicate; add only with real Pune-specific content


def place(key):
    return next(p for p in P.PLACES_SEO if p["key"] == key)


def bslug(slug, pk):
    return f"flats-under-{slug}-in-{pk}"


BUDGET_COPY = {
    "90-lakh": ("Who this budget suits", "At ₹90 Lakh you are looking at the entry point: the lowest-priced 2 BHK units, which suit a couple, a single professional or a first-time buyer who wants the smallest EMI in the project. The trade-off is carpet area (717 sq ft at the bottom of the range) and, usually, a lower floor or less favourable position than the upper end of the range.",
                ["Ask which floors and towers the lowest-priced units sit on.", "Check the layout of the 717 sq ft plan before you assume it works for four people.", "Keep a buffer: the base price is not the total payable."]),
    "1-crore": ("Who this budget suits", "At ₹1 Crore the choice widens from the 2 BHK to the first 3 BHK units. It suits a young family that wants a third bedroom, or a couple who want the larger 2 BHK Garden variants. This is the point where you should compare a bigger 2 BHK against a smaller 3 BHK on carpet area, not on the name.",
                ["Compare a larger 2 BHK with the smallest 3 BHK room by room.", "Ask what the Garden variant adds and whether it is in the price.", "Check how many parking spaces come with each option."]),
    "1-25-crore": ("Who this budget suits", "At ₹1.25 Crore most 2 BHK and several 3 BHK variants come into range, including the larger Smart and standard 3 BHK homes. It suits a family that wants space and flexibility without moving into the premium end. Because so many variants overlap, the carpet area per rupee is the most useful comparison.",
                ["Rank the variants by carpet area per rupee, not by label.", "Ask for the floor-wise price so that you can see the floor rise.", "Check the specification of Smart and Garden variants in writing."]),
    "1-5-crore": ("Who this budget suits", "At ₹1.5 Crore every 2 BHK and 3 BHK variant is within reach, so the decision becomes about layout, floor and orientation rather than affordability. It suits families that want the larger 3 BHK Garden homes, with only the duplex out of range.",
                ["Visit the tower you prefer and check the view and orientation.", "Compare 3 BHK layouts on bedroom sizes and storage.", "Ask for the possession date of your tower specifically."]),
    "2-crore": ("Who this budget suits", "At ₹2 Crore the whole range opens up, including the smaller 4.5 BHK duplexes, which begin at ₹1.69 Crore. It suits a large or multigenerational household, or a buyer who wants the most space in the project. The key decision is simplex 3 BHK versus duplex.",
                ["Compare a large 3 BHK with the smallest duplex on usable area.", "Ask about the stairs, ceiling heights and double-height areas in the duplex.", "Plan for higher maintenance and interiors costs on a larger home."]),
}


def budget_page(B, blabel, bs, pk):
    pl = place(pk)
    name = pl["name"]
    where = name if pl["kind"] == "city" else f"{name}, Pune"
    fit = [c for c in C.CONFIGS if c[7] <= B]
    full = [c for c in fit if c[8] <= B]
    part = [c for c in fit if c[8] > B]
    title = f"Flats Under {blabel} in {where}: Home Options"
    desc = (f"What {blabel} buys at Ceratec Central Park, {where}: {len(fit)} home variants, EMI, down payment and carpet area, with a price table and buyer checklist.")[:160]
    rows = "".join(f"<tr><td>{c[2]}</td><td>{c[3]} sq ft</td><td>{c[4]}</td><td>{'Whole range within budget' if c in full else 'Starting price within budget'}</td></tr>" for c in fit)
    tbl = f'<table class="tbl"><thead><tr><th>Home type</th><th>Carpet area</th><th>Price*</th><th>Fit</th></tr></thead><tbody>{rows}</tbody></table>'
    loan = int(B * 0.8)
    inc = round(emi(loan, 9, 20) / 0.40, -3)
    dp = int(B * 0.2)
    lo_rate = min(c[7] / c[5] for c in C.CONFIGS)
    hi_rate = max(c[7] / c[5] for c in fit)
    sizes = f"about {round(B / hi_rate):,} to {round(B / lo_rate):,} sq ft of carpet area"
    groups = sorted({c[1] for c in fit})
    gl = " and ".join(groups) if len(groups) < 3 else ", ".join(groups[:-1]) + " and " + groups[-1]
    near = [x for x in BUDGETS if x[2] != bs]
    links = "".join(f'<li><a href="/blog/flats-by-budget/{bslug(x[2], pk)}/">Flats under {x[1]} in {name}</a></li>' for x in near)
    others = "".join(f'<li><a href="/blog/flats-by-budget/{bslug(bs, o)}/">Flats under {blabel} in {place(o)["name"]}</a></li>' for o in BUDGET_PLACES if o != pk)
    bc = BUDGET_COPY[bs]
    rows2 = "".join(f"<tr><td>{c[2]}</td><td>₹{emi(int(c[7] * 0.8), 9, 20):,}</td><td>{inr(int(c[7] * 0.2))}</td></tr>" for c in fit)
    ex = (f'<h2 id="who">{bc[0]}</h2><p>{bc[1]}</p><ul>' + "".join(f"<li>{x}</li>" for x in bc[2]) + "</ul>"
          f'<h2 id="variants">EMI and down payment per variant (lowest price)</h2><p>For the lowest price of each variant that fits, with an 80% loan at 9% over 20 years:</p>'
          f'<table class="tbl"><thead><tr><th>Home type</th><th>EMI a month</th><th>20% down payment</th></tr></thead><tbody>{rows2}</tbody></table>')
    ok = "".join(f"<li>{c[2]}: {c[4]}</li>" for c in full) or "<li>No variant has its whole price range inside this budget; only starting prices do.</li>"
    body = (f'<h2 id="overview">What {blabel} buys at Ceratec Central Park</h2>'
            f'<p>With a budget of {blabel}, {len(fit)} of the 7 home variants at Ceratec Central Park Greater Kharadi (Ceratec Group, Awhalwadi, Kharadi, Pune) have a price that starts within it. They cover {gl} homes. '
            f'{"Variants whose whole listed range sits inside the budget:" if full else "Note:"}</p><ul>{ok}</ul>{tbl}'
            '<p class="note">*Prices as given in the developer\'s launch material; terms and conditions apply and prices are subject to change. The actual payable amount is higher once other charges are added, so set your budget against the total cost sheet, not the base price.</p>'
            f'<h2 id="emi">Monthly cost at {blabel}</h2><p>If you borrowed 80% of {blabel} ({inr(loan)}) over 20 years, the EMI would be about ₹{emi(loan, 8, 20):,} a month at 8%, ₹{emi(loan, 9, 20):,} at 9% and ₹{emi(loan, 10, 20):,} at 10%. '
            f'At 9%, a lender applying a 40% EMI-to-income rule of thumb would look for take-home income of roughly ₹{inc:,.0f} a month. Lenders differ, so treat this as a starting point.</p>@@EMITABLE@@'
            f'<h2 id="upfront">Down payment and token</h2><p>A 20% down payment on {blabel} is about {inr(dp)}. The launch material lists a {C.TOKENS[0]["name"]} of {C.TOKENS[0]["amount"]} and a {C.TOKENS[1]["name"]} of {C.TOKENS[1]["amount"]} to reserve a home, with total benefits stated as {C.TOKENS[0]["total"]} and {C.TOKENS[1]["total"]}. Terms and conditions apply.</p>'
            f'<h2 id="area">How much carpet area {blabel} buys</h2><p>At the project\'s listed rates of roughly ₹{round(lo_rate, -1):,.0f} to ₹{round(hi_rate, -1):,.0f} per sq ft of carpet area, {blabel} buys {sizes}. Use the same sum on every project you compare, and always compare carpet area, not saleable area.</p>'
            f'{ex}<h2 id="place">Searching in {name}</h2><p>{pl["why"]}</p><ul>{P.maps_links(pl)}</ul>'
            f'<h2 id="trap">Before you set the budget</h2><ul><li>Ask for the full cost sheet: base price, floor rise, parking, club charges, taxes and registration.</li><li>Decide your maximum total, then work backwards to the base price.</li><li>Keep a reserve for interiors and moving, which many buyers forget.</li><li>Verify the RERA registration before paying any token.</li></ul>'
            f'<h2 id="more">Other budgets and areas</h2><ul>{links}{others}<li><a href="/blog/ceratec-central-park/ceratec-central-park-price-list/">Full price list</a></li><li><a href="/blog/calculators/home-loan-emi-calculator/">Home loan EMI calculator</a></li></ul>' + C.CTA)
    return dict(slug=bslug(bs, pk), cat="budget", title=title, desc=desc,
                takeaways=[f"{len(fit)} of 7 variants start within {blabel}.", f"A 20% down payment on {blabel} is about {inr(dp)}; EMI is about ₹{emi(loan, 9, 20):,} at 9% over 20 years on 80%.", "Budget against the total cost sheet, not the base price."], body=body)


# ------------------------------------------------------------------ hand-written topic pages
def li(items):
    return "<ul>" + "".join(f"<li>{x}</li>" for x in items) + "</ul>"


def rate_range(cfgs):
    return f"₹{round(min(c[7] / c[5] for c in cfgs), -1):,.0f} to ₹{round(max(c[8] / c[6] for c in cfgs), -1):,.0f}"


ALL = C.CONFIGS
TOPICS = []


def topic(slug, title, desc, takeaways, body):
    TOPICS.append(dict(slug=slug, cat="topic", title=title, desc=desc[:160], takeaways=takeaways, body=body + C.CTA))


def workplace_page(slug, wp, wp_map, angle, title_name, uniq=None, asks=None):
    tail = f"Commute at your own hours: set the map to your usual leaving time for {wp}, and check weekday mornings and evenings on separate days."
    topic(slug, f"Flats near {title_name}, Kharadi | 2, 3 BHK", f"Flats near {title_name}, Kharadi: Ceratec Central Park offers 2, 3 and 4.5 BHK homes from {C.PRICE_FROM}. Check your commute on the live map.",
          [f"{wp} is listed among the workplaces near Ceratec Central Park.", "Measure the commute at your own hours on the live map.", f"2, 3 and 4.5 BHK homes from {C.PRICE_FROM}."],
          f'<h2 id="overview">Flats near {title_name}</h2><p>If you work at {wp} and want a home in Kharadi, Ceratec Central Park Greater Kharadi by Ceratec Group offers 2 BHK, 3 BHK and 4.5 BHK duplex homes at Awhalwadi, Kharadi, Pune, from {C.PRICE_FROM} to {C.PRICE_TO} (terms and conditions apply). The project\'s listing names {wp} among nearby workplaces. We do not quote a distance, because the real answer is a travel time at your hours.</p>'
          f'<h2 id="commute">How to test the commute</h2><p>{tail} Do the same for the return trip, and for the school run if you have children. A route that looks short on a map can be slow at peak time, and the reverse is also true.</p><ul><li><a href="{C.maps(wp_map)}" target="_blank" rel="noopener">{wp} on the live map</a></li><li><a href="{C.MAPLINK}" target="_blank" rel="noopener">Ceratec Central Park on the live map</a></li></ul>'
          f'<h2 id="angle">{angle[0]}</h2><p>{angle[1]}</p>'
          + (f'<h2 id="uniq">{uniq[0]}</h2><p>{uniq[1]}</p><p>{uniq[2]}</p>' if uniq else "") +
          f'<h2 id="types">Which home type for a {title_name} employee</h2>{li(["A 2 BHK (717–1,025 sq ft carpet, from " + C.GROUPS[0]["from"] + ") suits a single professional, a couple or a small family.", "A 3 BHK (858–1,219 sq ft carpet, from " + C.GROUPS[1]["from"] + ") suits a family, or a couple who each want a work-from-home room.", "A 4.5 BHK duplex (1,344–1,850 sq ft carpet, from " + C.GROUPS[2]["from"] + ") suits a large or multigenerational household."])}@@GROUPTABLE@@'
          f'<h2 id="ask">Questions to ask the sales team</h2>{li(asks or ["Which towers are ready first, and what is the declared possession date on the RERA page?", "What is the total payable, including all charges, for the home type you want?", "How many parking spaces come with the home?", "Is the access road to the project open and complete?"])}'
          '<p>See also <a href="/blog/home-types-by-area/flats-in-kharadi/">flats in Kharadi</a>, <a href="/blog/home-types-by-area/simplex-flats-in-kharadi/">simplex flats in Kharadi</a> and the <a href="/blog/calculators/home-loan-emi-calculator/">EMI calculator</a>.</p>')


workplace_page("flats-near-eon-it-park-kharadi", "EON IT Park", "EON IT Park, Kharadi", ("Why IT-park workers search this way", "People who work in an IT park usually search by the park's name, because the commute is the first thing they price. If you work shifts, test the route at shift-change times rather than at a generic rush hour, and ask the sales team how the road to the project will look once the rest of Greater Kharadi is built."), "EON IT Park",
               ("A weekday plan for an EON IT Park employee", "Write down your real week: the days you go in, the shift start, and when you usually leave. Park employers often stagger shifts, so the same road can feel quiet at 8 and packed at 9:30. Check the morning and the evening journey on the map for the exact times of your shift, not for a generic rush hour.", "Then price the alternatives. A slightly cheaper home that adds a long commute costs you hours a week; compare that cost in time with the saving in rent or EMI before you decide."),
               ["Does your employer run shuttle or cab pick-up routes that cover Awhalwadi?", "How does the entrance road behave at shift-change times?", "Which towers will be ready first, and what is the declared possession date on RERA?", "What is the total payable for the home type you want, including all charges?"])
workplace_page("flats-near-world-trade-center-kharadi", "World Trade Center Pune", "World Trade Center Pune, Kharadi", ("For office-tower commuters", "Office towers pull in thousands of daily commuters, so test the approach roads at 9 to 10 in the morning and 6 to 7 in the evening. If you drive, also check parking arrangements at your workplace, because a short drive can still mean a long walk."), "World Trade Center Pune",
               ("For tenants and staff of towers like WTC", "Large commercial towers bring a daily tide of cars, cabs and visitors, and the roads around them change shape between 9 and 10 in the morning. Test the route at that hour, and test what happens when there is an event or a holiday-adjacent weekend.", "If your firm has a hybrid policy, your real commute may be two or three days a week. That can justify a larger home with a work-from-home room over a smaller one closer to the office."),
               ["How many parking spaces come with the home, and can you add a second?", "Is a work-from-home room possible in the layout you like?", "Which amenities, such as the clubhouses and the spa, are included in maintenance?", "What is the declared possession date on RERA?"])
workplace_page("flats-near-gera-commerzone-kharadi", "Gera Commerzone", "Gera Commerzone, Kharadi", ("For campus-based teams", "Campus employers often run staff transport. Ask your company whether a shuttle or pick-up route covers Awhalwadi before you decide, because a company route can change what commute is acceptable."), "Gera Commerzone",
               ("For campus-based and consulting teams", "Campus-based teams often travel to client sites or other offices, so also check the route to the second and third places you go to, not just the campus gate. A home that works only for one destination is a narrower choice than it looks.", "If your colleagues live nearby, a shared cab can cut the cost of the commute. Ask your team where people live before you assume a particular road is the best way in."),
               ["Does your company shuttle cover this area, and where is the nearest pick-up point?", "How does the road to the project connect to the routes you use for client visits?", "What is the total payable, including all charges?", "What is the declared possession date on RERA?"])

topic("flats-near-pune-airport-kharadi", "Flats Near Pune Airport: Kharadi, Awhalwadi | 2, 3 BHK",
      f"Looking for flats near Pune Airport? Ceratec Central Park, Awhalwadi, Kharadi lists Lohegaon airport among nearby landmarks. 2, 3 and 4.5 BHK from {C.PRICE_FROM}.",
      ["Pune International Airport at Lohegaon is listed among the project's nearby landmarks.", "Check the airport run at your own flight times on the live map.", f"Homes from {C.PRICE_FROM} to {C.PRICE_TO}."],
      f'<h2 id="overview">Flats near Pune International Airport</h2><p>Frequent flyers and airline staff often search for homes near the airport. Ceratec Central Park Greater Kharadi by Ceratec Group, at Awhalwadi, Kharadi, lists Pune International Airport at Lohegaon among its nearby landmarks. We quote no distance; test the run yourself.</p><ul><li><a href="{C.maps("Pune International Airport, Lohegaon")}" target="_blank" rel="noopener">Pune Airport on the live map</a></li><li><a href="{C.MAPLINK}" target="_blank" rel="noopener">Ceratec Central Park on the live map</a></li></ul>'
      '<h2 id="test">How to test the airport run</h2><p>Check the route at the times you really fly: an early-morning departure and a late-night arrival are very different drives. Note any road works, level crossings or junctions on the way, and save the travel time for each slot.</p>'
      '<h2 id="who">Who benefits</h2>' + li(["Frequent business travellers who value a short, predictable airport run.", "Airline, airport and logistics staff on shift work.", "Families with relatives who fly in often."]) +
      '<h2 id="types">Home types</h2><p>The project offers 2 BHK, 3 BHK and 4.5 BHK duplex homes. See <a href="/blog/home-types-by-area/flats-in-kharadi/">flats in Kharadi</a> for the full comparison and the <a href="/blog/ceratec-central-park/ceratec-central-park-price-list/">price list</a> for every variant.</p>@@GROUPTABLE@@'
      '<h2 id="ask">Before you book</h2>' + li(["Ask about noise: confirm with your own visit whether flight paths affect the tower you want.", "Verify the RERA registration on MahaRERA.", "Ask for the total cost sheet and the possession date."]))

topic("new-launch-flats-in-kharadi", "New Launch Flats in Kharadi, Pune: Ceratec Central Park",
      f"New launch flats in Kharadi: Ceratec Central Park by Ceratec Group, 2, 3 and 4.5 BHK from {C.PRICE_FROM}, with Gold and Platinum token offers. What to check first.",
      ["Ceratec Central Park is described as a new launch with token booking open.", f"Homes from {C.PRICE_FROM}; Gold Token {C.TOKENS[0]['amount']}, Platinum Token {C.TOKENS[1]['amount']}.", "Verify RERA and the declared possession date before you pay."],
      f'<h2 id="overview">A new launch in Kharadi</h2><p>Ceratec Central Park Greater Kharadi by Ceratec Group is a new launch at Awhalwadi, Kharadi, Pune, with 2 BHK, 3 BHK and 4.5 BHK duplex homes from {C.PRICE_FROM} to {C.PRICE_TO}. Token booking is open, and the developer\'s launch material lists two offers (terms and conditions apply).</p>@@TOKENTABLE@@'
      '<h2 id="why">Why buyers look at new launches</h2><p>A new launch usually offers the widest choice of floors and towers, and launch offers. The trade-off is that you buy before the building exists, so the developer\'s record, the RERA registration and the payment schedule matter more than the brochure.</p>'
      '<h2 id="check">First checks for any new launch</h2>' + li(["Find the project on MahaRERA and note the declared possession date.", "Read the agreement draft before paying more than a token.", "Ask what the token is adjusted against and whether it is refundable, in writing.", "Ask for a payment plan tied to construction stages.", "Compare the total payable with at least two other projects."]) +
      '<p>Read <a href="/blog/buying-guides/newly-launched-flat-buying-checklist/">the newly launched flat buying checklist</a> and <a href="/blog/buying-guides/ceratec-central-park-token-booking-explained/">token booking explained</a> before you pay.</p>')

topic("premium-flats-in-kharadi-pune", "Premium Flats in Kharadi, Pune: 3 BHK and 4.5 BHK Duplex",
      f"Premium flats in Kharadi: 3 BHK and 4.5 BHK duplex homes at Ceratec Central Park, from {C.GROUPS[1]['from']} to {C.PRICE_TO}. Carpet areas, price per sq ft and what to check.",
      [f"The larger homes run from {C.GROUPS[1]['from']} (3 BHK) to {C.PRICE_TO} (4.5 BHK duplex).", "Compare carpet area and total payable, not just the headline rate.", "Check what Garden and Smart variants add, in writing."],
      f'<h2 id="overview">The larger homes at Ceratec Central Park</h2><p>Buyers who search for premium flats in Kharadi usually mean larger carpet areas and higher floors. At Ceratec Central Park Greater Kharadi, that is the 3 BHK range (858–1,219 sq ft carpet, {C.GROUPS[1]["from"]} to ₹1.49 Cr) and the 4.5 BHK duplex (1,344–1,850 sq ft carpet, ₹1.69 Cr to {C.PRICE_TO}).</p>@@PRICETABLE@@'
      f'<h2 id="rate">Price per sq ft</h2><p>Across all variants the project works out to roughly {rate_range(ALL)} per sq ft of carpet area on our own arithmetic. Compare this with other projects using carpet area and the full payable price.</p>'
      '<h2 id="what">What "premium" should mean</h2>' + li(["Carpet area and layout efficiency, not just the name.", "Specifications written into the agreement: flooring, fittings, doors, lifts.", "Parking spaces included with the home.", "A clear definition of Garden and Smart variants and what each adds."]) +
      '<p>See the <a href="/blog/home-types-by-area/duplex-flats-in-kharadi/">duplex flats in Kharadi</a> page and the <a href="/blog/buying-guides/2-bhk-vs-3-bhk-vs-duplex-at-ceratec-central-park/">home type comparison</a>.</p>')

topic("flats-for-it-professionals-in-kharadi", "Flats for IT Professionals in Kharadi, Pune",
      f"Flats for IT professionals in Kharadi: 2 and 3 BHK homes at Ceratec Central Park from {C.PRICE_FROM}, near EON IT Park, WTC and Gera Commerzone. EMI and checklist.",
      ["Plan the budget with an EMI under about 40% of take-home pay.", "Test the commute to your own office at your own hours.", "A 2 BHK can double as a work-from-home room."],
      f'<h2 id="overview">A home for the Kharadi IT workforce</h2><p>Kharadi is known for its IT parks, and the project\'s listing names EON IT Park, World Trade Center Pune and Gera Commerzone among nearby workplaces. Ceratec Central Park offers 2 BHK homes from {C.PRICE_FROM} and 3 BHK homes from {C.GROUPS[1]["from"]} at Awhalwadi, Kharadi, Pune.</p>'
      f'<h2 id="budget">Budget with a salary in mind</h2><p>On the lowest 2 BHK price, an 80% loan at 9% over 20 years is an EMI of about ₹{emi(int(7899000 * 0.8), 9, 20):,}. A common rule of thumb keeps EMIs under 40% of take-home income, which points to roughly ₹{round(emi(int(7899000 * 0.8), 9, 20) / 0.4, -3):,.0f} a month for this home, though lenders differ. Two earners can add their incomes for a joint loan.</p>'
      '<h2 id="wfh">Hybrid work and space</h2><p>If you work from home two or three days a week, check whether the second bedroom of a 2 BHK fits a desk, a chair and good light, or whether a 3 BHK makes more sense. Ask about broadband providers and power backup in the building.</p>'
      '<h2 id="links">Plan further</h2>' + li(['<a href="/blog/calculators/home-loan-emi-calculator/">Home loan EMI calculator</a>', '<a href="/blog/kharadi-flat-guides/flats-near-eon-it-park-kharadi/">Flats near EON IT Park</a>', '<a href="/blog/kharadi-flat-guides/flats-near-world-trade-center-kharadi/">Flats near World Trade Center Pune</a>', '<a href="/blog/home-types-by-area/2-bhk-flats-in-kharadi/">2 BHK flats in Kharadi</a>']))

topic("first-home-2-bhk-in-kharadi", "First Home in Kharadi: 2 BHK Buyer's Guide, Pune",
      f"Buying your first home in Kharadi? A 2 BHK guide for Ceratec Central Park: from {C.PRICE_FROM}, down payment, EMI, and a first-time buyer checklist.",
      [f"The 2 BHK starts at {C.PRICE_FROM} for 717 sq ft carpet.", "A 20% down payment on the lowest price is about ₹15.8 lakh before other charges.", "Verify RERA and read the agreement before paying beyond the token."],
      f'<h2 id="overview">Your first home at Ceratec Central Park</h2><p>The 2 BHK is the entry point at Ceratec Central Park Greater Kharadi: 717–787 sq ft carpet for ₹78.99 Lakh to ₹91 Lakh, and a 2 BHK Garden at 805–1,025 sq ft for ₹93 Lakh to ₹1.25 Cr (terms and conditions apply).</p>@@AREATABLE@@'
      f'<h2 id="money">The first-time buyer\'s money plan</h2><p>On the lowest price, a 20% down payment is {inr(int(7899000 * 0.2))} and the loan about {inr(int(7899000 * 0.8))}, giving an EMI of about ₹{emi(int(7899000 * 0.8), 9, 20):,} at 9% over 20 years. Add stamp duty, registration, GST where applicable, maintenance deposits and parking, which are separate. Ask the sales team for the full cost sheet.</p>'
      '<h2 id="steps">Steps for a first-time buyer</h2><ol><li>Get a loan eligibility check from your bank before you shortlist.</li><li>Shortlist by carpet area and total cost, not headline rate.</li><li>Verify the RERA registration on MahaRERA.</li><li>Visit the site and ask for the agreement draft.</li><li>Pay a token only when you have the written terms.</li></ol>'
      '<p>Use the <a href="/blog/calculators/total-flat-cost-calculator/">total cost calculator</a> and read <a href="/blog/buying-guides/how-to-read-a-flat-cost-sheet/">how to read a flat cost sheet</a>.</p>')

topic("family-3-bhk-in-kharadi", "Family Flats in Kharadi, Pune: 3 BHK Buyer's Guide",
      f"Family flats in Kharadi: 3 BHK homes at Ceratec Central Park, 858–1,219 sq ft carpet from {C.GROUPS[1]['from']}. Which variant, what to check and what it costs.",
      ["Four 3 BHK variants run 858 to 1,219 sq ft carpet.", f"Prices start at {C.GROUPS[1]['from']}.", "Check bedroom sizes and storage, not just the headline area."],
      f'<h2 id="overview">3 BHK homes for families</h2><p>A 3 BHK gives a growing family or a household with parents a bedroom each plus flexibility. Ceratec Central Park Greater Kharadi lists four 3 BHK variants (3 BHK Smart, Smart Garden, 3 BHK and 3 BHK Garden), from 858 to 1,219 sq ft of carpet area.</p>@@SIZETABLE:3 BHK@@'
      '<h2 id="pick">Choosing among the four</h2><p>The names differ, but what they add is not defined in our material, so ask the sales team for a written specification of each variant. Compare the carpet areas and layouts side by side before you decide.</p>'
      '<h2 id="family">Family checklist</h2>' + li(["Is every bedroom big enough for a bed and a wardrobe?", "Is there a separate utility space for washing and drying?", "Are the lifts and stairs safe for children and older relatives?", "How close are the play areas to the tower you want?"]) +
      '<p>See <a href="/blog/home-types-by-area/3-bhk-flats-in-kharadi/">3 BHK flats in Kharadi</a> and the <a href="/blog/locality/schools-and-hospitals-near-awhalwadi-kharadi/">schools and hospitals guide</a>.</p>')

topic("invest-in-kharadi-flat-checklist", "Buying a Kharadi Flat as an Investment: A Checklist",
      "Considering a Kharadi flat as an investment? A practical checklist for a Ceratec Central Park purchase: costs, possession, rental questions and risks.",
      ["Nobody can promise returns; check costs, delivery and rentability yourself.", "Possession timing drives your return as much as price.", "Keep a reserve for charges, vacancy and maintenance."],
      '<h2 id="overview">Think like an investor, not a launch buyer</h2><p>A flat bought as an investment earns through rent and future resale. Neither is guaranteed, and this page makes no return claim. What you can check is cost, delivery risk and how rentable the home is.</p>'
      '<h2 id="check">What to check</h2>' + li(["Total cost: base price plus every charge, tax and registration fee.", "Declared possession date on RERA, and the developer\'s record of meeting dates.", "Rental questions: ask local agents what comparable homes rent for, and how long they stay vacant.", "Holding costs: maintenance, property tax and loan interest while the flat is empty.", "Exit: how easily similar flats resell in the area."]) +
      f'<h2 id="num">A simple sum</h2><p>On the lowest 2 BHK price ({C.PRICE_FROM}), an 80% loan at 9% over 20 years is about ₹{emi(int(7899000 * 0.8), 9, 20):,} a month. Compare that with the rent you can realistically expect, and remember maintenance and vacancy.</p>'
      '<p>Use the <a href="/blog/calculators/home-loan-emi-calculator/">EMI calculator</a> and read <a href="/blog/ceratec-central-park/ceratec-central-park-rera-details/">RERA details</a>.</p>')

topic("ceratec-central-park-brochure", "Ceratec Central Park Brochure, Kharadi: What to Ask For",
      "Ceratec Central Park Greater Kharadi brochure: what a good brochure should show, how to request the current brochure, cost sheet and floor plans.",
      ["Request the current brochure, cost sheet and floor plans from the sales team.", "Check that plans, areas and specifications match the RERA registration.", "A brochure is marketing; the agreement is the contract."],
      '<h2 id="overview">Getting the Ceratec Central Park brochure</h2><p>Send an enquiry from this page or use the Call and WhatsApp buttons, and the sales team will share the current brochure, cost sheet and floor plans. We do not host a brochure file on this site because details change with approvals.</p>'
      '<h2 id="contents">What a good brochure should contain</h2>' + li(["Master plan showing towers, podium, amenities and access roads.", "Typical floor plans with carpet area for each home type.", "Specifications: flooring, kitchen, bathrooms, doors, windows, lifts.", "The RERA registration number and possession date.", "Parking and amenity details, and what is in the quoted price."]) +
      '<h2 id="verify">Check the brochure against the paperwork</h2><p>A brochure shows artist\'s impressions. Compare its areas and amenities with the RERA registration and the draft agreement, and ask for any difference to be explained in writing.</p>'
      '<p>See <a href="/blog/ceratec-central-park/ceratec-central-park-floor-plans/">home types and carpet areas</a>, <a href="/blog/ceratec-central-park/ceratec-central-park-price-list/">the price list</a> and <a href="/blog/ceratec-central-park/ceratec-central-park-rera-details/">RERA details</a>.</p>')

topic("ceratec-central-park-possession-date", "Ceratec Central Park Possession Date: How to Verify",
      "Ceratec Central Park possession date: what is declared, how to check it on MahaRERA, and what to ask about delays before you pay a token.",
      ["No possession date is confirmed on this site yet.", "The date declared in the RERA registration is the one that counts.", "Ask what happens if possession is delayed, in writing."],
      '<h2 id="overview">What we know about possession</h2><p>A possession date for Ceratec Central Park has not been confirmed on this site, and we will not guess one. The date that matters is the one declared in the project\'s RERA registration once it is published.</p>'
      '<h2 id="find">How to find the declared date</h2><ol><li>Search the project on the MahaRERA website using its registration number.</li><li>Open the project details and note the proposed completion date.</li><li>Check for any extension or revision recorded after registration.</li></ol>'
      '<h2 id="ask">Ask about delays</h2>' + li(["What compensation or interest applies if possession is late, as per the agreement?", "Will possession be tower-wise, and when does your tower complete?", "Which amenities will be ready at handover?", "When does the occupation certificate expect to be received?"]) +
      '<p>Read <a href="/blog/ceratec-central-park/ceratec-central-park-rera-details/">RERA details</a> and the <a href="/blog/buying-guides/newly-launched-flat-buying-checklist/">buying checklist</a>.</p>')

topic("ceratec-central-park-location-map", "Ceratec Central Park Location: Awhalwadi, Kharadi, Pune",
      "Where is Ceratec Central Park? Awhalwadi, Kharadi, Pune. Live map links, nearby workplaces and how to test the route before you buy.",
      ["The project is at Awhalwadi, Kharadi, Pune.", "Nearby workplaces listed: EON IT Park, WTC Pune and Gera Commerzone.", "Test the route at your own hours using the live map."],
      f'<h2 id="overview">Where is Ceratec Central Park</h2><p>Ceratec Central Park Greater Kharadi is at Awhalwadi, Kharadi, Pune, and is part of Ceratec Group\'s Greater Kharadi development. <a href="{C.MAPLINK}" target="_blank" rel="noopener">Open it on the live map</a>.</p>'
      '<h2 id="near">Places listed near the project</h2><ul>' + "".join(f'<li><a href="{C.maps(n)}" target="_blank" rel="noopener">{n}</a></li>' for n, _ in C.PLACES) + '</ul><p>We show no distances. Open each link, set your own departure time and read the travel time.</p>'
      '<h2 id="visit">Before you visit</h2>' + li(["Use the live map to plan the route and note landmarks.", "Visit at a weekday peak hour and on a weekend.", "Check the access road and how it joins the main Kharadi roads."]) +
      '<p>More: <a href="/blog/locality/living-in-awhalwadi-kharadi-pune/">living in Awhalwadi and Kharadi</a>, <a href="/blog/locality/getting-around-awhalwadi-kharadi/">getting around</a>.</p>')

topic("ceratec-central-park-reviews-is-it-worth-buying", "Ceratec Central Park Reviews: Is It Worth Buying?",
      "Looking for Ceratec Central Park reviews? How to judge the project and developer yourself: RERA, delivery record, resident visits, cost sheet and agreement.",
      ["We publish no reviews we cannot verify.", "Judge the developer on delivered projects, not on promises.", "Check RERA, agreement, cost sheet and a site visit."],
      '<h2 id="overview">An honest note on reviews</h2><p>Ceratec Central Park is a new launch, so there are no resident reviews of this building yet, and we do not invent any. Ceratec Group describes a legacy of 26 years in Pune real estate. Here is how to form your own view.</p>'
      '<h2 id="how">How to evaluate the project</h2><ol><li>Ask for a list of completed Ceratec Group projects and visit one. Talk to residents about build quality, maintenance and handover.</li><li>Look up the project and the developer on MahaRERA, including any complaints.</li><li>Read the agreement draft and ask a property lawyer to review it.</li><li>Compare the total cost sheet with two other projects in Kharadi.</li><li>Visit the site and the sales gallery, and check the access road.</li></ol>'
      '<h2 id="signs">Good signs and red flags</h2><p><strong>Good signs:</strong> a RERA number you can verify, a clear cost sheet, willingness to put promises in writing. <strong>Red flags:</strong> pressure to pay a large amount before the agreement, vague possession dates, refusing to share the draft agreement.</p>'
      '<p>Read <a href="/blog/buying-guides/ceratec-central-park-token-booking-explained/">token booking explained</a> and <a href="/blog/ceratec-central-park/ceratec-central-park-rera-details/">RERA details</a>.</p>')

topic("ceratec-central-park-site-visit-guide", "Ceratec Central Park Site Visit: What to Check",
      "Planning a Ceratec Central Park site visit? A checklist for the sales gallery, the site, the access road and the questions to ask before you pay.",
      ["Visit on a weekday peak hour and a weekend.", "Bring a list of questions and ask for answers in writing.", "Never pay beyond a token before reading the agreement."],
      '<h2 id="overview">Before you go</h2><p>Book a visit through the Enquire form or the Call and WhatsApp buttons. Take your ID, your budget and a printed list of questions. Bring a family member who will help decide.</p>'
      '<h2 id="gallery">At the sales gallery</h2>' + li(["See the model flat and note it is a sample, not the final fit-out.", "Ask for the cost sheet for the exact home and floor you want.", "Ask for the RERA number, floor plans and draft agreement.", "Ask about the Gold and Platinum token terms and the cancellation terms."]) +
      '<h2 id="site">At the site</h2>' + li(["Check the access road and how it joins the main roads.", "Look at the surroundings of the tower you prefer.", "Ask where amenities and parking will be.", "Check the state of construction of the tower you are considering."]) +
      '<h2 id="after">After the visit</h2><p>Compare notes with other projects, then use the <a href="/blog/calculators/home-loan-emi-calculator/">EMI calculator</a> to test your budget. See the <a href="/blog/buying-guides/newly-launched-flat-buying-checklist/">buying checklist</a>.</p>')

topic("carpet-area-vs-built-up-area-vs-super-built-up", "Carpet Area vs Built-up vs Super Built-up Area, Explained",
      "Carpet area, built-up area and super built-up area explained, with an example using Ceratec Central Park prices, and why carpet area is the fair way to compare.",
      ["Carpet area is the usable floor area inside the walls.", "Compare projects on carpet area and total price.", "Ask which area the quoted price per sq ft uses."],
      '<h2 id="overview">Three areas, three different numbers</h2><ul><li><strong>Carpet area:</strong> the floor area you can actually cover with a carpet, inside the walls.</li><li><strong>Built-up area:</strong> carpet area plus wall thickness and balconies, depending on how it is defined.</li><li><strong>Super built-up (saleable) area:</strong> built-up area plus a share of common areas such as lobbies and lifts.</li></ul><p>Under RERA, sale is defined by carpet area, which is why Ceratec Central Park\'s launch material lists carpet areas.</p>'
      f'<h2 id="example">Why it changes the rate</h2><p>A 717 sq ft carpet 2 BHK priced at {C.PRICE_FROM} works out to about ₹{round(7899000 / 717, -1):,.0f} per sq ft of carpet area. If a different project quotes a lower rate on super built-up area, the same flat could cost more per sq ft of carpet area. Always convert to carpet area before you compare.</p>'
      '<h2 id="ask">What to ask</h2>' + li(["Is the quoted rate per sq ft on carpet or saleable area?", "How much is the loading from carpet to saleable area?", "Are balconies and terraces counted in the carpet area?", "What is the RERA carpet area for this exact home?"]) +
      '<p>See the <a href="/blog/ceratec-central-park/ceratec-central-park-floor-plans/">carpet areas by home type</a> and <a href="/blog/buying-guides/how-to-read-a-flat-cost-sheet/">how to read a cost sheet</a>.</p>')

topic("home-loan-checklist-for-new-flat", "Home Loan for a New Flat: Documents and Eligibility",
      "Home loan checklist for a new flat in Pune: documents, eligibility factors, EMI planning and what to ask your bank before booking a Ceratec Central Park home.",
      ["Get an eligibility check before you book.", "Banks look at income, existing EMIs, credit score and the project.", "Use the EMI calculator to test your budget."],
      '<h2 id="overview">Before you book</h2><p>A loan decision depends on you and on the project. Ask your bank for an in-principle eligibility check before you pay a token, and ask whether the project is approved by the bank, because lenders usually check the developer and the title.</p>'
      '<h2 id="docs">Documents banks usually ask for</h2>' + li(["Identity and address proof.", "Income proof: salary slips and bank statements, or ITRs for the self-employed.", "Bank statements for several months.", "The booking letter or agreement and the cost sheet.", "Details of existing loans and EMIs."]) +
      '<h2 id="factors">What affects eligibility</h2>' + li(["Monthly income and stability of employment.", "Existing EMIs and credit card dues.", "Credit score.", "Age and loan tenure.", "The share of the price you pay upfront."]) +
      '<p>Test your numbers on the <a href="/blog/calculators/home-loan-emi-calculator/">EMI calculator</a> and read the <a href="/blog/buying-guides/how-to-read-a-flat-cost-sheet/">cost sheet guide</a>.</p>')

# ------------------------------------------------------------------ calculators
CALC_JS = """
<script>
(function(){
 var $=function(i){return document.getElementById(i)};
 var f=function(n){return '₹'+Math.round(n).toLocaleString('en-IN')};
 function emi(){var p=+$('c-price').value||0,d=+$('c-down').value||0,r=(+$('c-rate').value||0)/1200,n=(+$('c-years').value||0)*12;
  var loan=p*(1-d/100),e=r?loan*r*Math.pow(1+r,n)/(Math.pow(1+r,n)-1):loan/(n||1);
  $('o-loan').textContent=f(loan);$('o-emi').textContent=f(e);$('o-int').textContent=f(e*n-loan);$('o-down').textContent=f(p*d/100);$('o-inc').textContent=f(e/0.4)}
 function cost(){var ids=['k-base','k-floor','k-park','k-club','k-stamp','k-reg','k-gst','k-other'],t=0;
  ids.forEach(function(i){t+=+$(i).value||0});$('k-total').textContent=f(t);var a=+$('k-area').value||0;$('k-ps').textContent=a?f(t/a):'—'}
 ['c-price','c-down','c-rate','c-years'].forEach(function(i){if($(i))$(i).addEventListener('input',emi)});
 ['k-base','k-floor','k-park','k-club','k-stamp','k-reg','k-gst','k-other','k-area'].forEach(function(i){if($(i))$(i).addEventListener('input',cost)});
 if($('c-price'))emi();if($('k-base'))cost();
 var s=$('c-pick');if(s)s.addEventListener('change',function(){if(this.value){$('c-price').value=this.value;emi()}});
})();
</script>
"""


def field(i, lab, val, step="1", hint=""):
    h = f'<small class="hint">{hint}</small>' if hint else ""
    return f'<div class="cf"><label for="{i}">{lab}</label><input id="{i}" type="number" inputmode="decimal" min="0" step="{step}" value="{val}">{h}</div>'


EMI_NOTES = ('<h2 id="formula">How the EMI is worked out</h2><p>The calculator uses the standard reducing-balance formula: EMI = P x r x (1 + r)^n / ((1 + r)^n - 1), where P is the loan amount, r is the monthly interest rate (the yearly rate divided by 12 and by 100) and n is the number of monthly instalments. Banks may round differently, add processing fees or change the rate over time, so your bank\'s schedule is the one that counts.</p>'
             '<h2 id="faq">Quick answers</h2><p><strong>Does a longer tenure save money?</strong> It lowers the monthly EMI but raises the total interest you pay over the loan.</p><p><strong>What is the 40% figure?</strong> A common rule of thumb that total EMIs should stay below about 40% of take-home income. Lenders set their own limits.</p><p><strong>Are maintenance and parking included?</strong> No. Add them from the cost sheet using the total flat cost calculator.</p>')


def calc_emi():
    opts = '<option value="">Choose a home type to fill the price</option>' + "".join(f'<option value="{c[7]}">{c[2]}: from {inr(c[7])}</option>' for c in ALL)
    return ('<h2 id="calc">Home loan EMI calculator</h2><p>Enter the price, down payment, interest rate and tenure. All numbers are illustrative; your bank\'s offer will differ.</p>'
            '<form class="calc" onsubmit="return false"><div class="cf"><label for="c-pick">Start from a Ceratec Central Park home type</label><select id="c-pick">' + opts + '</select></div>'
            + field("c-price", "Home price (₹)", 7899000, "1000") + field("c-down", "Down payment (%)", 20, "1") + field("c-rate", "Interest rate (% a year)", 9, "0.05") + field("c-years", "Loan tenure (years)", 20, "1") +
            '<dl class="out" aria-live="polite"><div><dt>Loan amount</dt><dd id="o-loan"></dd></div><div><dt>Monthly EMI</dt><dd id="o-emi"></dd></div><div><dt>Total interest</dt><dd id="o-int"></dd></div><div><dt>Down payment</dt><dd id="o-down"></dd></div><div><dt>Income at 40% EMI rule</dt><dd id="o-inc"></dd></div></dl></form>'
            '<p class="note">The 40% income figure is a common rule of thumb, not a lender decision. Maintenance, parking and other charges are not included.</p>'
            '<h2 id="how">How to use it</h2>' + li(["Start with the total payable from the cost sheet, not the base price.", "Try 8%, 9% and 10% to see how a rate change affects the EMI.", "Compare a 15, 20 and 25 year tenure: a longer tenure lowers the EMI but raises total interest."]) +
            EMI_NOTES + '<p>Related: <a href="/blog/calculators/total-flat-cost-calculator/">total flat cost calculator</a>, <a href="/blog/flats-by-budget/flats-under-1-crore-in-kharadi/">flats under ₹1 Crore in Kharadi</a>.</p>' + CALC_JS)


def calc_cost():
    return ('<h2 id="calc">Total flat cost calculator</h2><p>Add up everything on the cost sheet. We pre-fill nothing except the lowest listed price, because stamp duty, registration, GST and other charges depend on your case and change over time. Type the amounts from your own cost sheet.</p>'
            '<form class="calc" onsubmit="return false">' + field("k-base", "Base price (₹)", 7899000, "1000") + field("k-floor", "Floor rise and other price add-ons (₹)", 0, "1000") + field("k-park", "Parking (₹)", 0, "1000") + field("k-club", "Club and amenity charges (₹)", 0, "1000") +
            field("k-stamp", "Stamp duty (₹)", 0, "1000") + field("k-reg", "Registration (₹)", 0, "1000") + field("k-gst", "GST where applicable (₹)", 0, "1000") + field("k-other", "Maintenance deposit and other charges (₹)", 0, "1000") + field("k-area", "Carpet area (sq ft)", 717, "1") +
            '<dl class="out" aria-live="polite"><div><dt>Total payable</dt><dd id="k-total"></dd></div><div><dt>Total per sq ft of carpet area</dt><dd id="k-ps"></dd></div></dl></form>'
            '<h2 id="how">How to use it</h2>' + li(["Ask the sales team for every line of the cost sheet in writing.", "Compare the total per sq ft of carpet area across projects.", "Keep interiors and moving costs separate in your budget."]) +
            '<h2 id="items">What usually appears on a cost sheet</h2>' + li(["Base price: carpet area (or saleable area) multiplied by the rate.", "Floor rise, view or corner premiums, if any.", "Parking, which is often charged separately.", "Club and amenity charges and a maintenance deposit.", "Stamp duty, registration and GST where applicable; rates change, so confirm current figures with a registered professional."]) + '<p>Related: <a href="/blog/calculators/home-loan-emi-calculator/">home loan EMI calculator</a> and <a href="/blog/buying-guides/how-to-read-a-flat-cost-sheet/">how to read a flat cost sheet</a>.</p>' + CALC_JS)


TOOLS = [
    dict(slug="home-loan-emi-calculator", cat="tool", title="Home Loan EMI Calculator for a Pune Flat", desc="Free home loan EMI calculator for a new flat in Pune. Start from a Ceratec Central Park home type and see EMI, total interest and the income needed.",
         takeaways=["Fill in price, down payment, rate and tenure.", "A longer tenure lowers the EMI but raises total interest.", "Your bank's offer will differ."], body=calc_emi() + C.CTA),
    dict(slug="total-flat-cost-calculator", cat="tool", title="Total Flat Cost Calculator: Price Plus Charges", desc="Add the base price, parking, club charges, stamp duty, registration, GST and deposits to see the total payable and the true price per sq ft of carpet area.",
         takeaways=["Add every line of the cost sheet.", "Compare total per sq ft of carpet area across projects.", "Charges vary, so use your own cost sheet."], body=calc_cost() + C.CTA),
]


MORE = {
    "flats-for-it-professionals-in-kharadi": '<h2 id="shift">Shift work and commute</h2><p>If your team works across time zones, ask about the road at night as well as at rush hour, and whether the entrance to the project is lit and staffed after midnight. Safety on the last stretch matters as much as the travel time.</p><h2 id="community">A community that suits a busy week</h2><p>Look for amenities you will really use between meetings: a gym that opens early, a business centre for calls, a sports court for the weekend. Ask which are included in maintenance.</p>',
    "ceratec-central-park-brochure": '<h2 id="whyask">Why not rely on the brochure alone</h2><p>Brochures are designed to sell. Renders show the best light, and the amenity list may include items that open in later phases. Treat every claim in a brochure as a question: where is it on the master plan, when does it open and is it included in the price? Keep a copy of the version you were given, with the date, so that you can compare it with the agreement later.</p><h2 id="digital">Digital brochure and floor plans</h2><p>When you enquire, ask for the floor plan of the exact home type you want, not just the typical plan. Ask for the carpet area on that plan and compare it with the figure on the price list. Differences between the brochure, the price list and the RERA registration are worth raising before you pay anything.</p>',
    "ceratec-central-park-location-map": '<h2 id="reading">Reading a location honestly</h2><p>A map shows where a project sits, but not how it feels to live there. Check the roads at the hours you travel, find the nearest hospital, school and grocery store, and ask residents of nearby buildings about water supply, power cuts and traffic. Awhalwadi is the part of Kharadi where Ceratec Group describes its 26-acre, 26-tower Greater Kharadi development, so ask what will be built around the tower you choose and when.</p><h2 id="future">Questions about the surroundings</h2>' + li(["Which roads will serve the project when all 26 towers are occupied?", "Are there plans for public transport near the entrance?", "What is being built on the adjacent plots?"]),
    "ceratec-central-park-possession-date": '<h2 id="why">Why the declared date matters</h2><p>The date in the RERA registration is the one the developer commits to in law. Marketing dates, such as "possession soon", are not binding. Compare the declared date with the stage of construction you see on site, and with how earlier Ceratec Group projects performed against their own declared dates.</p><h2 id="plan">Plan your finances around the date</h2><p>Until possession you may pay both rent and, once disbursements begin, pre-EMI interest. A delay of a year can cost a family a large sum in rent and interest. Build a buffer into your plan and ask about construction-linked payment schedules, so that you pay in step with the progress you can see.</p>',
    "ceratec-central-park-reviews-is-it-worth-buying": '<h2 id="questions">Questions to put to the developer</h2>' + li(["How many projects has Ceratec Group delivered in Pune, and where?", "Were they delivered on the declared date?", "Who maintains the buildings after handover, and for how long?", "Have there been any legal disputes or complaints on any project?"]) + '<p>A confident developer answers these with names, dates and phone numbers of residents you can call. Be cautious of vague answers or of reviews that appear only on the developer\'s own channels.</p>',
    "ceratec-central-park-site-visit-guide": '<h2 id="notes">Take notes and photographs</h2><p>Photograph every page of the cost sheet you are shown and note the name of the person who gave it. Write down any promise made verbally, then ask for it in writing. Visit a second time without the sales team, at a different hour, to see the surroundings as they are.</p><h2 id="family">Bring the people who will live there</h2><p>Parents, partners and older children notice different things: the walk from the lift, the light in the bedroom, the noise at night. Ask each person to list two things they like and two they would change.</p>',
    "carpet-area-vs-built-up-area-vs-super-built-up": '<h2 id="compare2">A quick comparison</h2><p>Imagine two projects each quoting ₹10,000 per sq ft. If one quotes on carpet area and the other on super built-up area, the second can be 25 to 35 percent cheaper per usable sq ft than the first, or the other way round, depending on its loading. Only a carpet-to-carpet comparison tells you which is cheaper.</p><h2 id="check2">Check on the floor plan</h2><p>Ask for a dimensioned plan, and measure the main rooms. If the sum of the room areas is far below the stated carpet area, ask where the difference is.</p>',
    "home-loan-checklist-for-new-flat": '<h2 id="staged">How disbursement works on a new flat</h2><p>For an under-construction flat, the bank usually pays the developer in stages tied to construction progress. You pay interest only on the amount disbursed until the last stage, and then the full EMI starts. Ask your bank and the developer to align the payment schedule with the construction stages.</p><h2 id="tips">Practical tips</h2>' + li(["Compare offers from at least three lenders, including the processing fee.", "Ask about prepayment charges on a floating-rate loan.", "Do not take a loan for more than you can service through a rate rise."]),
    "invest-in-kharadi-flat-checklist": '<h2 id="risks">Risks to weigh</h2>' + li(["Delay risk: late possession means interest without rent.", "Vacancy risk: months without a tenant add up.", "Price risk: values can move either way.", "Liquidity risk: a flat can take months to sell."]) + '<p>A cautious investor keeps a reserve equal to several months of EMI and maintenance, and chooses a home type that a wide range of tenants want.</p><h2 id="tax">Speak to an adviser</h2><p>Tax treatment of rent, loan interest and resale gains depends on your situation and changes over time. Talk to a qualified tax adviser before you buy, rather than relying on a general web page.</p>',
    "family-3-bhk-in-kharadi": '<h2 id="money">What a 3 BHK costs per month</h2><p>On the lowest 3 BHK price (₹93.44 Lakh), an 80% loan at 9% over 20 years is an EMI of about ₹' + f"{emi(int(9344000 * 0.8), 9, 20):,}" + '. The 3 BHK Garden at the top of the range, at around ₹1.49 Cr, would be about ₹' + f"{emi(int(14900000 * 0.8), 9, 20):,}" + '. Test both on the <a href="/blog/calculators/home-loan-emi-calculator/">EMI calculator</a>.</p>',
}


def build():
    out = []
    for B, bl, bs in BUDGETS:
        for pk in BUDGET_PLACES:
            out.append(budget_page(B, bl, bs, pk))
    for t in TOPICS:
        if t["slug"] in MORE:
            i = t["body"].rfind('<p class="soft-cta">')
            t["body"] = t["body"][:i] + MORE[t["slug"]] + t["body"][i:]
    out += TOPICS
    out += TOOLS
    return out


for _p in build():
    C.GUIDES.append(_p)
C.CATS.update(CATS_NEW)
