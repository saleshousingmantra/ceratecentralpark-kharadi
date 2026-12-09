# -*- coding: utf-8 -*-
"""Floor-plan and amenity keyword pages.

Floor plans (cat "plans"): one page per home type, one per carpet area, a 858 sq ft page and a carpet-vs-balcony explainer.
Amenities (cat "amen"): one page per amenity family, built from the developer's own amenity list (content.AMEN_GROUPS).

Facts: every room size, flat-carpet and balcony figure below is read from the plan drawings supplied by the developer
(images/plans/). Room areas are our own arithmetic (length x width). Nothing is invented: unknowns are written as
"ask the sales team". Prices are the type-level ranges already used elsewhere on the site.
"""
import re
import content as C
import pseo as P

emi, inr = P.emi, P.inr
SQFT = 10.7639


def li(items):
    return "<ul>" + "".join(f"<li>{x}</li>" for x in items) + "</ul>"


def inches(s):
    m = re.match(r"(\d+)'\s*(\d+)?", s.strip())
    return int(m.group(1)) * 12 + int(m.group(2) or 0)


def room_area(dim):
    a, b = [inches(x) for x in dim.replace('"', "").lower().split("x")]
    return a * b / 144


# ------------------------------------------------------------------ plan data (from the drawings)
PLANS = {
    "717": dict(file="2bhk-717-sqft", sqft=717, kind="2 BHK", grp="2 BHK", flat=60.63, bal=5.95, tot=66.58, terrace=None,
                rooms=[("Living", "10'0\" x 16'0\""), ("Dining", "5'6\" x 7'11\""), ("Kitchen", "8'5\" x 8'0\""), ("Enclosed dry balcony", "8'0\" x 3'0\""),
                       ("Bedroom 1", "10'0\" x 13'5\""), ("Bedroom 2", "10'0\" x 10'0\""), ("Toilet (each of 2)", "7'6\" x 4'6\""), ("Living balcony", "10'0\" x 4'0\""), ("Entrance", "4'0\" x 5'5\"")],
                notes=["The two bedrooms and the two toilets are grouped on one side of the plan, with the living room and balcony on the other.",
                       "The dining area is only 5'6\" in one direction, so it suits a compact table; measure your own table against that figure.",
                       "The kitchen has an enclosed dry balcony of 8'0\" x 3'0\" for utility use, which the plan treats separately from the open balcony."]),
    "787": dict(file="2bhk-787-sqft", sqft=787, kind="2 BHK", grp="2 BHK", flat=64.19, bal=8.97, tot=73.16, terrace=None,
                rooms=[("Living", "10'0\" x 18'0\""), ("Dining", "5'6\" x 10'11\""), ("Kitchen", "8'5\" x 9'0\""), ("Enclosed dry balcony", "9'0\" x 3'0\""),
                       ("Bedroom 1", "10'0\" x 12'0\""), ("Bedroom 2", "10'0\" x 10'0\""), ("Toilet (each of 2)", "7'6\" x 4'6\""), ("Living balcony", "10'0\" x 4'0\""), ("Bedroom balcony", "10'0\" x 3'0\""), ("Entrance", "4'0\" x 5'5\"")],
                notes=["The living room is 10'0\" x 18'0\" and the dining area runs 10'11\" along one side, so the main space is longer than the 717 sq ft plan's.",
                       "There are two open balconies, one off the living room and one off a bedroom, which is why the balcony share is larger than in the 717 sq ft plan.",
                       "The kitchen is 8'5\" x 9'0\" with an enclosed dry balcony of 9'0\" x 3'0\"."]),
    "884": dict(file="2bhk-garden-884-sqft", sqft=884, kind="2 BHK Garden", grp="2 BHK", flat=64.19, bal=8.97, tot=82.11, terrace=8.95,
                rooms=[("Living", "10'0\" x 18'0\""), ("Dining", "5'6\" x 10'11\""), ("Kitchen", "8'5\" x 9'0\""), ("Enclosed dry balcony", "9'0\" x 3'0\""),
                       ("Bedroom 1", "10'0\" x 12'0\""), ("Bedroom 2", "10'0\" x 10'0\""), ("Toilet (each of 2)", "7'6\" x 4'6\""), ("Living balcony", "10'0\" x 4'0\""), ("Bedroom balcony", "10'0\" x 3'0\""), ("Entrance", "4'0\" x 5'5\"")],
                notes=["The rooms match the 787 sq ft plan. What the Garden type adds is the formed terrace, drawn in two parts: one beside the kitchen and a larger one along the front of the home.",
                       "The plan table lists the terrace separately and marks it at 33%, so only part of the terrace is counted in the 884 sq ft figure.",
                       "Ask where the garden flats sit in the tower and how the terrace is accessed, drained and fenced."]),
    "997": dict(file="3bhk-997-sqft", sqft=997, kind="3 BHK", grp="3 BHK", flat=82.45, bal=10.18, tot=92.63, terrace=None,
                rooms=[("Living", "10'0\" x 16'0\""), ("Dining", "10'8\" x 7'11\""), ("Kitchen", "8'5\" x 8'0\""), ("Enclosed dry balcony", "8'0\" x 3'0\""),
                       ("Bedroom 1 (largest)", "13'3\" x 11'0\""), ("Bedroom 2", "11'0\" x 10'0\""), ("Bedroom 3", "10'0\" x 10'0\""), ("Toilet (each of 3)", "4'6\" x 7'7\""), ("Living balcony", "10'0\" x 4'0\""), ("Bedroom balcony", "6'0\" x 4'0\""), ("Entrance", "4'0\" x 5'5\"")],
                notes=["Three bedrooms of 13'3\" x 11'0\", 11'0\" x 10'0\" and 10'0\" x 10'0\" mean the third bedroom is closer to a study or a child's room than a master suite.",
                       "The plan shows three toilets of 4'6\" x 7'7\", against two in the 2 BHK plans.",
                       "The dining area, at 10'8\" x 7'11\", sits between the living room and the kitchen."]),
    "1056": dict(file="3bhk-1056-sqft", sqft=1056, kind="3 BHK", grp="3 BHK", flat=87.71, bal=10.42, tot=98.13, terrace=None,
                 rooms=[("Living", "10'6\" x 18'0\""), ("Dining", "6'2\" x 11'0\""), ("Kitchen", "8'5\" x 9'0\""), ("Enclosed dry balcony", "9'0\" x 3'0\""),
                        ("Bedroom 1", "11'0\" x 13'0\""), ("Bedroom 2", "10'6\" x 12'0\""), ("Bedroom 3", "10'3\" x 11'0\""), ("Toilet (each of 2)", "4'7\" x 7'7\""), ("Toilet (third)", "4'6\" x 8'0\""), ("Living balcony", "10'6\" x 5'0\""), ("Bedroom balcony", "11'0\" x 3'0\""), ("Entrance", "4'0\" x 5'11\"")],
                 notes=["All three bedrooms are at least 10'3\" x 11'0\", with the two larger ones at 11'0\" x 13'0\" and 10'6\" x 12'0\".",
                        "The living room is 10'6\" x 18'0\" with a 10'6\" x 5'0\" balcony, one of the larger balconies among the standard plans.",
                        "The kitchen is 8'5\" x 9'0\" with a 9'0\" x 3'0\" enclosed dry balcony, and the dining area is 6'2\" x 11'0\"."]),
    "1219": dict(file="3bhk-garden-1219-sqft", sqft=1219, kind="3 BHK Garden", grp="3 BHK", flat=87.27, bal=10.42, tot=113.23, terrace=15.10,
                 rooms=[("Living", "10'6\" x 18'0\""), ("Dining", "6'2\" x 11'0\""), ("Kitchen", "8'5\" x 9'0\""), ("Enclosed dry balcony", "9'0\" x 3'0\""),
                        ("Bedroom 1", "11'0\" x 13'0\""), ("Bedroom 2", "10'6\" x 12'0\""), ("Bedroom 3", "10'3\" x 11'0\""), ("Toilet (two)", "4'7\" x 7'7\" and 4'6\" x 7'7\""), ("Toilet (third)", "4'6\" x 8'0\""), ("Living balcony", "10'6\" x 5'0\""), ("Bedroom balcony", "11'0\" x 3'0\""), ("Entrance", "4'0\" x 5'11\"")],
                 notes=["The rooms follow the standard 3 BHK of 1,056 sq ft. The difference is the formed terrace, which wraps two sides of the home.",
                        "The terrace is drawn in three parts: a small one beside the kitchen, a long one along the front and a strip on the side. The plan table counts terrace area at 33%.",
                        "Ask how the terrace is reached from the living room and bedrooms, who maintains it and what use is allowed."]),
    "858": dict(file="2-5bhk-858-sqft", sqft=858, kind="858 sq ft", grp="3 BHK", flat=73.87, bal=5.88, tot=79.75, terrace=None,
                rooms=[("Living", "15'11\" x 10'0\""), ("Dining", "7'11\" x 6'4\""), ("Kitchen", "10'0\" x 8'5\""), ("Enclosed dry balcony", "7'11\" x 3'0\""),
                       ("Study room", "10'0\" x 9'0\""), ("Bedroom 1", "10'0\" x 13'0\""), ("Bedroom 2", "10'0\" x 11'6\""), ("Toilet (shared)", "4'6\" x 8'0\""), ("Toilet (attached)", "7'7\" x 4'6\""), ("Balcony", "10'0\" x 4'0\""), ("Entrance", "5'1\" x 5'0\"")],
                notes=["The plan shows two bedrooms and a separate study room of 10'0\" x 9'0\", so it works as two bedrooms plus a home office or a small third room.",
                       "The living room is 15'11\" x 10'0\" with a single 10'0\" x 4'0\" balcony.",
                       "Launch advertising lists this size under a different name from the plan drawing, so confirm the configuration name and the booking category with the sales team."]),
    "1358": dict(file="duplex-small-1358-sqft", sqft=1358, kind="4.5 BHK Duplex", grp="4.5 BHK Duplex", flat=114.46, bal=11.74, tot=126.20, terrace=None, duplex=True,
                 rooms=[("Living (lower level)", "10'0\" x 18'0\""), ("Kitchen", "8'5\" x 9'0\""), ("Enclosed dry balcony", "9'0\" x 3'0\""), ("Lower bedroom 1", "10'0\" x 12'0\""), ("Lower bedroom 2", "10'0\" x 10'0\""),
                        ("Family sitting (upper level)", "11'3\" x 9'0\""), ("Upper bedroom 1", "10'0\" x 12'0\""), ("Upper bedroom 2", "10'0\" x 10'0\""), ("Toilets (each level, two)", "7'6\" x 4'6\" and 6'4\" x 4'6\""), ("Balconies", "10'0\" x 4'0\" and 10'0\" x 3'0\""), ("Entrance", "4'0\" x 5'5\"")],
                 notes=["The home is spread over two levels: living, kitchen and two bedrooms below, and a family sitting room with two more bedrooms above, joined by an internal staircase.",
                        "The upper plan shows the living room as a void (\"living below\"), so the living room is a double-height space.",
                        "The \"4.5\" in the name is the two bedrooms downstairs, two upstairs and the family sitting room that counts as the half."]),
    "1850": dict(file="duplex-large-1850-sqft", sqft=1850, kind="4.5 BHK Duplex", grp="4.5 BHK Duplex", flat=158.38, bal=13.46, tot=171.84, terrace=None, duplex=True,
                 rooms=[("Living (lower level)", "10'6\" x 18'0\""), ("Dining", "11'2\" x 11'0\""), ("Kitchen", "8'5\" x 9'0\""), ("Enclosed dry balcony", "9'0\" x 3'0\""), ("Lower bedroom 1", "10'3\" x 11'0\""), ("Lower bedroom 2", "11'0\" x 13'0\""),
                        ("Study room (upper level)", "11'3\" x 9'0\""), ("Upper bedroom 1", "10'3\" x 11'0\""), ("Upper bedroom 2", "11'0\" x 13'0\""), ("Toilets (each of 4)", "4'6\" x 7'7\" or 4'6\" x 8'0\""), ("Balconies", "10'6\" x 5'0\" and 11'0\" x 3'0\""), ("Entrance", "4'0\" x 5'11\"")],
                 notes=["The large duplex has four bedrooms in total, two on each level, plus a study room on the upper level and a separate dining area of 11'2\" x 11'0\".",
                        "A double-height living space (\"living below\" on the upper plan) opens the home vertically, and an internal staircase links the two levels.",
                        "Each bedroom group has its own toilet, so the layout suits a joint family, or a household that works from home."]),
}


def sqm_ft(x):
    return round(x * SQFT)


def plan_table(keys):
    rows = ""
    for k in keys:
        p = PLANS[k]
        terr = f"{p['terrace']} sq m<br><small>counted at 33%</small>" if p["terrace"] else "none"
        rows += (f"<tr><th>{p['sqft']:,} sq ft</th><td>{p['flat']} sq m<br><small>{sqm_ft(p['flat']):,} sq ft</small></td><td>{p['bal']} sq m<br><small>{sqm_ft(p['bal']):,} sq ft</small></td>"
                 f"<td>{terr}</td><td>{p['tot']} sq m<br><small>{p['sqft']:,} sq ft</small></td></tr>")
    return ('<div class="tw"><table class="tbl compare"><thead><tr><th>Plan</th><th>Flat carpet</th><th>Open balcony</th><th>Terrace</th><th>Total as printed</th></tr></thead>'
            f"<tbody>{rows}</tbody></table></div>")


def room_table(k):
    p = PLANS[k]
    rows = ""
    for name, dim in p["rooms"]:
        a = ""
        if " and " not in dim and " or " not in dim:
            a = f"{room_area(dim):.0f} sq ft"
        else:
            a = "see plan"
        rows += f"<tr><th>{name}</th><td>{dim.replace(' x ', ' × ')}</td><td>{a}</td></tr>"
    return ('<div class="tw"><table class="tbl compare"><thead><tr><th>Room</th><th>Size (ft)</th><th>Area (our arithmetic)</th></tr></thead>'
            f"<tbody>{rows}</tbody></table></div>"
            '<p class="note">Room sizes are as printed on the developer\'s plan drawing. Areas are length times width, rounded, and are not the legal carpet area. Final sizes follow the approved plan.</p>')


def grp(g):
    return next(x for x in C.GROUPS if x["g"] == g)


def breakdown(k):
    p = PLANS[k]
    s = (f"The drawing prints a flat carpet of {p['flat']} sq m, which is about {sqm_ft(p['flat']):,} sq ft, and an open balcony of {p['bal']} sq m, about {sqm_ft(p['bal']):,} sq ft. ")
    if p["terrace"]:
        s += (f"It also lists a formed terrace of {p['terrace']} sq m, counted at 33%. The headline total is {p['tot']} sq m, which is {p['sqft']:,} sq ft. ")
    else:
        s += f"Together they make the headline total of {p['tot']} sq m, which is {p['sqft']:,} sq ft. "
    s += ("That means the headline figure includes the open balcony. When you compare projects, ask which area each quote uses, and check which figure your agreement and the RERA registration state.")
    return s


TOPICS = []


def topic(slug, cat, title, desc, takeaways, body, stat=None):
    assert len(desc) <= 160, (slug, len(desc))
    TOPICS.append(dict(slug=slug, cat=cat, title=title, desc=desc, takeaways=takeaways, body=body + C.CTA, **({"stat": stat} if stat else {})))


def fig(k):
    return f"@@PLAN:{PLANS[k]['file']}@@"


def variants_table(g):
    rows = "".join(f"<tr><th>{c[2]}</th><td>{c[3]} sq ft</td><td>{c[4]}</td></tr>" for c in C.CONFIGS if c[1] == g)
    return ('<div class="tw"><table class="tbl compare"><thead><tr><th>Variant</th><th>Carpet area</th><th>Price as listed</th></tr></thead><tbody>' + rows + "</tbody></table></div>"
            '<p class="note">As listed in the developer\'s launch material; terms and conditions apply and prices are subject to change.</p>')


def price_para(g):
    x = grp(g)
    return (f"The developer's launch material lists the {g} from {x['from']}, with carpet areas of {x['range']}. Terms and conditions apply and prices are subject to change; "
            'see the <a href="/blog/ceratec-central-park/ceratec-central-park-price-list/">price list</a> and use the <a href="/blog/calculators/home-loan-emi-calculator/">EMI calculator</a>.')


LINKS = ('<p>See also the <a href="/blog/ceratec-central-park/ceratec-central-park-floor-plans/">home types and carpet areas</a>, the <a href="/blog/floor-plans/flat-carpet-vs-balcony-area-ceratec-floor-plans/">carpet area versus balcony explainer</a>, '
         'and the <a href="/blog/floor-plans/ceratec-central-park-floor-plan-pdf/">full set of plans</a>.</p>')

# ------------------------------------------------------------------ type pages
topic("2-bhk-floor-plan-kharadi", "plans", "2 BHK Floor Plan in Kharadi: 717 and 787 sq ft",
      "2 BHK floor plans at Ceratec Central Park Greater Kharadi: the 717 and 787 sq ft plans with room sizes, balcony areas and what to check before you choose.",
      ["Two 2 BHK plans: 717 and 787 sq ft, each with two toilets.", "The headline area includes the open balcony.", "The 787 sq ft plan has a longer living and dining space."],
      f'<h2 id="plans">The two 2 BHK plans</h2><p>Ceratec Central Park at Awhalwadi, Kharadi has two standard 2 BHK plans, of 717 and 787 sq ft. Both have two bedrooms, two toilets, a kitchen with an enclosed dry balcony and a living balcony.</p>{fig("717")}{fig("787")}'
      f'<h2 id="area">How the area breaks down</h2>{plan_table(["717", "787"])}<p>{breakdown("717")}</p>'
      f'<h2 id="compare">What changes between the two</h2>{li(["The 717 sq ft plan has a 10\'0\" x 16\'0\" living room and a 5\'6\" x 7\'11\" dining area; the 787 sq ft plan has a 10\'0\" x 18\'0\" living room and a dining area of 5\'6\" x 10\'11\".", "The larger plan adds a bedroom balcony of 10\'0\" x 3\'0\", so its balcony area is 8.97 sq m against 5.95 sq m.", "The main bedroom is 10\'0\" x 13\'5\" in the smaller plan and 10\'0\" x 12\'0\" in the larger one, so the extra area is in the living and dining space, not the bedroom."])}'
      f'<h2 id="suits">Who a 2 BHK suits</h2><p>A 2 BHK suits a couple, a small family or a first-time buyer who wants the lowest entry price. {price_para("2 BHK")}</p>'
      f'<h2 id="ask">Questions before you choose</h2>{li(["Which towers and floors have each plan, and which way do they face?", "Is the quoted area the flat carpet or the total including the balcony?", "Are the two bedroom windows and the living balcony on the same side, and what do they face?", "What is the total payable, including all charges?"])}' + LINKS,
      stat="2 BHK  ·  717 and 787 sq ft plans")
topic("2-bhk-garden-floor-plan-kharadi", "plans", "2 BHK Garden Floor Plan in Kharadi: 884 sq ft",
      "2 BHK Garden floor plan at Ceratec Central Park Greater Kharadi: the 884 sq ft plan with its formed terrace, room sizes and what to ask about the garden area.",
      ["The 2 BHK Garden shown is 884 sq ft total carpet area.", "It adds a formed terrace to the 2 BHK layout.", "The terrace is counted at 33% in the plan table."],
      f'<h2 id="plan">The 2 BHK Garden plan</h2><p>The 2 BHK Garden at Ceratec Central Park Greater Kharadi uses a 2 BHK layout and adds a formed terrace, which is what makes it a "garden flat". The developer\'s launch material lists the type with carpet areas of 805 to 1,025 sq ft; the plan drawing below is the 884 sq ft one.</p>{fig("884")}'
      f'<h2 id="area">How the area breaks down</h2>{plan_table(["884"])}<p>{breakdown("884")}</p>'
      f'<h2 id="rooms">Rooms</h2>{room_table("884")}'
      f'<h2 id="terrace">The terrace, in practice</h2>{li(PLANS["884"]["notes"])}'
      f'<h2 id="variants">2 BHK variants side by side</h2>{variants_table("2 BHK")}<p>The Garden type costs more per sq ft than the standard 2 BHK because the headline area counts only part of the terrace while the terrace is a real, usable space. Ask whether the price is quoted on the headline area or on the flat carpet area.</p>'
      f'<h2 id="suits">Who it suits</h2><p>The Garden type is for buyers who want private outdoor space in a 2 BHK and accept a higher price for it. {price_para("2 BHK")}</p>' + LINKS,
      stat="2 BHK Garden  ·  884 sq ft plan")
topic("3-bhk-floor-plan-kharadi", "plans", "3 BHK Floor Plan in Kharadi: 997 and 1,056 sq ft",
      "3 BHK floor plans at Ceratec Central Park Greater Kharadi: the 997 and 1,056 sq ft plans with room sizes, toilets, balconies and a side-by-side comparison.",
      ["Two standard 3 BHK plans: 997 and 1,056 sq ft.", "The larger plan has bigger bedrooms and balconies.", "Both include the open balcony in the headline area."],
      f'<h2 id="plans">The two 3 BHK plans</h2><p>The standard 3 BHK at Ceratec Central Park Greater Kharadi comes in two plans, of 997 and 1,056 sq ft total carpet area. Both have three bedrooms, three toilets, a kitchen with an enclosed dry balcony, and a living balcony.</p>{fig("997")}{fig("1056")}'
      f'<h2 id="area">How the area breaks down</h2>{plan_table(["997", "1056"])}<p>{breakdown("997")}</p>'
      f'<h2 id="compare">Room by room</h2>{li(["Largest bedroom: 13\'3\" x 11\'0\" in the 997 sq ft plan, 11\'0\" x 13\'0\" in the 1,056 sq ft plan.", "Smallest bedroom: 10\'0\" x 10\'0\" against 10\'3\" x 11\'0\".", "Living room: 10\'0\" x 16\'0\" against 10\'6\" x 18\'0\".", "Living balcony: 10\'0\" x 4\'0\" against 10\'6\" x 5\'0\"."])}'
      f'<h2 id="suits">Who a 3 BHK suits</h2><p>A 3 BHK suits a growing family, a household with parents or children, or someone who wants a work-from-home room. The 997 sq ft plan has one bedroom clearly larger than the other two; the 1,056 sq ft plan has three more even bedrooms. {price_para("3 BHK")}</p>'
      f'<h2 id="ask">Questions before you choose</h2>{li(["Which towers and floors have each plan?", "Which bedroom is the master, and does it have an attached toilet?", "Is the quoted area the flat carpet or the total with the balcony?", "How many parking spaces come with the home?"])}' + LINKS,
      stat="3 BHK  ·  997 and 1,056 sq ft plans")
topic("3-bhk-garden-floor-plan-kharadi", "plans", "3 BHK Garden Floor Plan in Kharadi: 1,219 sq ft",
      "3 BHK Garden floor plan at Ceratec Central Park Greater Kharadi: the 1,219 sq ft plan with its formed terrace, room sizes and questions about the garden area.",
      ["The 3 BHK Garden shown is 1,219 sq ft.", "It adds a large formed terrace to a 3 BHK layout.", "Terrace area is counted at 33% in the plan table."],
      f'<h2 id="plan">The 3 BHK Garden plan</h2><p>The 3 BHK Garden at Ceratec Central Park Greater Kharadi is the largest home with a private terrace. The developer\'s launch material lists carpet areas of 1,159 to 1,219 sq ft; the drawing below is the 1,219 sq ft plan.</p>{fig("1219")}'
      f'<h2 id="area">How the area breaks down</h2>{plan_table(["1219"])}<p>{breakdown("1219")}</p>'
      f'<h2 id="rooms">Rooms</h2>{room_table("1219")}'
      f'<h2 id="terrace">The terrace, in practice</h2>{li(PLANS["1219"]["notes"])}'
      f'<h2 id="variants">3 BHK variants side by side</h2>{variants_table("3 BHK")}<p>The Garden type is the top of the 3 BHK range. Compare it with the 3 BHK Smart Garden of 1,041 sq ft and the standard 3 BHK of 997 to 1,056 sq ft: the price difference should buy you the terrace, so ask what it is per sq ft of usable area.</p>'
      f'<h2 id="suits">Who it suits</h2><p>It suits a family that wants three bedrooms and real outdoor space, such as for children to play or plants. {price_para("3 BHK")}</p>' + LINKS,
      stat="3 BHK Garden  ·  1,219 sq ft plan")
topic("4-5-bhk-duplex-floor-plan-kharadi", "plans", "4.5 BHK Duplex Floor Plan in Kharadi: 1,358 & 1,850 sq ft",
      "4.5 BHK duplex floor plans at Ceratec Central Park Greater Kharadi: the small (1,358 sq ft) and large (1,850 sq ft) duplexes with both levels and room sizes.",
      ["Two duplex plans: 1,358 and 1,850 sq ft.", "Both have a double-height living space and an internal staircase.", "The large duplex adds a study room and bigger bedrooms."],
      f'<h2 id="plans">The two duplex plans</h2><p>Ceratec Central Park Greater Kharadi has 4.5 BHK duplex homes in two sizes. Each plan has a lower level with the living room, kitchen and bedrooms, and an upper level with more bedrooms, joined by an internal staircase.</p>{fig("1358")}{fig("1850")}'
      f'<h2 id="area">How the area breaks down</h2>{plan_table(["1358", "1850"])}<p>{breakdown("1358")}</p>'
      f'<h2 id="compare">What the large duplex adds</h2>{li(["A dining area of 11\'2\" x 11\'0\" on the lower level, where the small duplex has none shown.", "A study room of 11\'3\" x 9\'0\" on the upper level, where the small duplex has a family sitting room of the same size.", "Larger bedrooms, with 11\'0\" x 13\'0\" on both levels, against 10\'0\" x 12\'0\" in the small plan.", "Both have four toilets, two on each level."])}'
      f'<h2 id="suits">Who a duplex suits</h2><p>A duplex suits a large or multigenerational household that wants bedrooms separated by level, or a buyer who wants a double-height living room. {price_para("4.5 BHK Duplex")}</p>'
      f'<h2 id="ask">Questions before you choose</h2>{li(["Which towers and floors have duplexes, and how is the upper level accessed?", "What are the ceiling heights, and who maintains the double-height window or glazing?", "How are stairs finished, and how do they suit older residents or toddlers?", "What do the higher area and the maintenance charges add to the monthly cost?"])}' + LINKS,
      stat="4.5 BHK Duplex  ·  1,358 and 1,850 sq ft")
topic("858-sq-ft-flat-floor-plan-kharadi", "plans", "858 sq ft Flat Floor Plan in Kharadi: Study Room Layout",
      "858 sq ft floor plan at Ceratec Central Park Greater Kharadi: two bedrooms plus a study room, with room sizes, balcony area and what to confirm about the type.",
      ["The 858 sq ft plan has two bedrooms and a study room.", "Flat carpet 73.87 sq m plus 5.88 sq m balcony.", "Confirm the type name and booking category with sales."],
      f'<h2 id="plan">The 858 sq ft plan</h2><p>The smallest of the "3 BHK" range at Ceratec Central Park Greater Kharadi is the 858 sq ft plan. The drawing shows two bedrooms and a separate study room, rather than three full bedrooms.</p>{fig("858")}'
      f'<h2 id="area">How the area breaks down</h2>{plan_table(["858"])}<p>{breakdown("858")}</p>'
      f'<h2 id="rooms">Rooms</h2>{room_table("858")}'
      f'<h2 id="notes">What the layout tells you</h2>{li(PLANS["858"]["notes"])}'
      f'<h2 id="suits">Who it suits</h2><p>It suits a small family that wants a study or guest room without the price of a full 3 BHK. {price_para("3 BHK")} This size is listed at ₹93.44 Lakh in the developer\'s launch material.</p>' + LINKS,
      stat="858 sq ft  ·  2 bedrooms and a study")

# ------------------------------------------------------------------ one page per carpet area
AREA_COPY = {
    "717": ("717 sq ft 2 BHK Flat in Kharadi: Plan and Room Sizes", "The smallest home at Ceratec Central Park, with the lowest entry price.",
            "It suits a couple, a single professional or a first-time buyer. For four people the rooms are tight, so check the bedroom sizes against your furniture."),
    "787": ("787 sq ft 2 BHK Flat in Kharadi: Plan and Room Sizes", "The larger of the two standard 2 BHK plans.",
            "It suits a couple with a child or a household that entertains, because the living and dining area is longer than in the 717 sq ft plan."),
    "884": ("884 sq ft 2 BHK Garden Flat in Kharadi: Terrace Plan", "A 2 BHK with a private formed terrace.",
            "It suits a buyer who wants outdoor space of their own and does not need a third bedroom."),
    "997": ("997 sq ft 3 BHK Flat in Kharadi: Plan and Room Sizes", "The smaller of the two standard 3 BHK plans.",
            "It suits a family that wants three bedrooms at the lowest standard 3 BHK area, with one large bedroom and two smaller ones."),
    "1056": ("1,056 sq ft 3 BHK Flat in Kharadi: Plan and Room Sizes", "The larger standard 3 BHK, with three roomy bedrooms.",
             "It suits a growing family that wants three similar-sized bedrooms and a bigger living balcony."),
    "1219": ("1,219 sq ft 3 BHK Garden Flat in Kharadi: Terrace Plan", "A 3 BHK with a large wrap-around formed terrace.",
             "It suits a family that wants three bedrooms and substantial private outdoor space."),
    "1358": ("1,358 sq ft 4.5 BHK Duplex in Kharadi: Both Levels", "The smaller 4.5 BHK duplex, on two levels.",
             "It suits a family that wants two bedrooms on each level and a double-height living room without the largest area."),
    "1850": ("1,850 sq ft 4.5 BHK Duplex in Kharadi: Both Levels", "The largest home at Ceratec Central Park.",
             "It suits a large or multigenerational family, or a household that wants a study and dining room as well as four bedrooms."),
}
for k, (t, lead, suit) in AREA_COPY.items():
    p = PLANS[k]
    sqm = p["tot"]
    topic(f"{k}-sq-ft-flat-in-kharadi" if "duplex" not in p["file"] else f"{k}-sq-ft-duplex-in-kharadi", "plans", t,
          f"{p['sqft']:,} sq ft {p['kind']} plan at Ceratec Central Park Greater Kharadi: room sizes, flat carpet and balcony areas ({sqm} sq m total) and who it suits.",
          [lead, f"Total carpet area {p['sqft']:,} sq ft ({sqm} sq m), flat carpet {p['flat']} sq m.", "Room sizes are read from the developer's plan drawing."],
          f'<h2 id="plan">The {p["sqft"]:,} sq ft plan</h2><p>{lead} At Ceratec Central Park, Awhalwadi, Kharadi, a home of {p["sqft"]:,} sq ft total carpet area is a {p["kind"]}.</p>{fig(k)}'
          f'<h2 id="area">Carpet area, balcony and terrace</h2>{plan_table([k])}<p>{breakdown(k)}</p>'
          f'<h2 id="rooms">Room sizes</h2>{room_table(k)}'
          f'<h2 id="layout">What the layout shows</h2>{li(p["notes"])}'
          f'<h2 id="suits">Who it suits</h2><p>{suit} {price_para(p["grp"])}</p>' + LINKS,
          stat=f"{p['sqft']:,} sq ft  ·  {p['kind']}")

# ------------------------------------------------------------------ explainers
rows = "".join(f"<tr><th>{PLANS[k]['sqft']:,} sq ft</th><td>{PLANS[k]['kind']}</td><td>{PLANS[k]['flat']}</td><td>{PLANS[k]['bal']}</td><td>{PLANS[k]['terrace'] or '-'}</td><td>{PLANS[k]['tot']}</td></tr>"
               for k in ("717", "787", "858", "884", "997", "1056", "1219", "1358", "1850"))
topic("flat-carpet-vs-balcony-area-ceratec-floor-plans", "plans", "Carpet Area vs Balcony: Ceratec Central Park Plans",
      "Flat carpet, open balcony and terrace for every Ceratec Central Park Greater Kharadi plan, in sq m and sq ft, and why the headline area includes the balcony.",
      ["Each plan lists flat carpet, open balcony and sometimes terrace.", "The headline area adds them up, so it is larger than the area inside the walls.", "Compare projects on the same basis."],
      '<h2 id="table">All nine plans</h2><div class="tw"><table class="tbl compare"><thead><tr><th>Headline area</th><th>Type</th><th>Flat carpet (sq m)</th><th>Open balcony (sq m)</th><th>Terrace (sq m)</th><th>Total carpet (sq m)</th></tr></thead><tbody>' + rows + '</tbody></table></div>'
      '<p class="note">Figures as printed on the developer\'s plan drawings. Terraces are counted at 33% on the drawings that list them. One sq m is about 10.76 sq ft.</p>'
      '<h2 id="why">Why this matters</h2><p>On these drawings the headline "total carpet area" is the flat carpet plus the open balcony, and for garden flats part of the terrace. So the 717 sq ft home has about 653 sq ft inside the walls and about 64 sq ft of open balcony. That is normal on a marketing plan, but it changes how you compare price per sq ft with another project that quotes only the area inside the walls.</p>'
      '<h2 id="how">How to compare fairly</h2>' + li(["Convert every project to flat carpet area, not the headline figure.", "Ask for the RERA carpet area, which the law defines as the net usable area inside the apartment and which excludes an exclusive balcony or open terrace.", "Divide the total payable by that flat carpet area to get a fair price per sq ft.", "Ask whether parking, club charges and taxes are inside the price."]) +
      '<p>For plain-language definitions read <a href="/blog/kharadi-flat-guides/carpet-area-vs-built-up-area-vs-super-built-up/">carpet area vs built-up vs super built-up</a>, and use the <a href="/blog/calculators/total-flat-cost-calculator/">total cost calculator</a>.</p>' + LINKS,
      stat="Flat carpet vs balcony  ·  all nine plans")
thumbs = "".join(f"@@PLANCARD:{PLANS[k]['file']}@@" for k in ("717", "787", "884", "858", "997", "1056", "1219", "1358", "1850"))
topic("ceratec-central-park-floor-plan-pdf", "plans", "Ceratec Central Park Floor Plan PDF: View All Plans",
      "View all nine Ceratec Central Park Greater Kharadi floor plans online, from 717 to 1,850 sq ft, and learn how to request the official PDF and cost sheet.",
      ["All nine plans are shown here and open full-size.", "Ask the sales team for the official PDF and the plan of your unit.", "Plans follow the approved layout, which can differ."],
      '<h2 id="plans">All the plans</h2><p>The plans below are the developer\'s drawings for Ceratec Central Park at Awhalwadi, Kharadi, from the 717 sq ft 2 BHK to the 1,850 sq ft duplex. Tap a plan to open it full-size.</p><div class="plan-grid">' + thumbs + '</div>'
      '<h2 id="pdf">Getting the official PDF</h2><p>This page is not the brochure. For the official brochure, the plan of the exact unit you are considering and the current cost sheet, <a href="/#contact">send an enquiry</a>. Ask for the unit\'s plan with its flat number, because areas and layouts can differ by tower and floor.</p>'
      '<h2 id="read">How to read a plan</h2>' + li(["Find the north arrow and the entrance, then trace the route from door to each room.", "Check room sizes against your furniture rather than the type name.", "Note where the toilets, shafts and the enclosed dry balcony sit.", "Read the area table: flat carpet, open balcony and any terrace."]) + LINKS,
      stat="All nine plans  ·  717 to 1,850 sq ft")

# ------------------------------------------------------------------ amenity pages
def items(group):
    return dict(C.AMEN_GROUPS)[group]


MP = '<p>The developer\'s master plan numbers every amenity and groups them into a Lifestyle Deck, a Leisure Deck and Play Courts; see it on the <a href="/blog/ceratec-central-park/ceratec-central-park-amenities/">amenities page</a>.</p>'
ASK = ["Which of these amenities are ready when the first towers are handed over?", "How far is each from the tower you are considering?", "Is use included in maintenance, or is there a fee or booking system?", "Who operates and staffs it, and what are the opening hours?"]


def amen(slug, title, desc, takeaways, lead, img, body, stat):
    topic(slug, "amen", title, desc, takeaways,
          f'<h2 id="overview">{title.split(":")[0]}</h2><p>{lead}</p>@@IMG:{img}@@' + body + '<h2 id="ask">What to ask the sales team</h2>' + li(ASK) + MP, stat=stat)


amen("swimming-pool-and-jacuzzi-at-ceratec-central-park", "Swimming Pool and Jacuzzi at Ceratec Central Park Greater Kharadi",
     "Swimming pool, baby pool with slide, jacuzzi and poolside party area at Ceratec Central Park Greater Kharadi: what the developer lists and what to ask.",
     ["The developer lists a family swimming pool, a baby pool with a slide and a jacuzzi.", "A poolside party area is also listed.", "Ask about size, depth, timings and heating."],
     "The developer's amenity list for Ceratec Central Park includes a family swimming pool, a baby pool or play pool with a slide, a covered or open jacuzzi and a poolside party area. The pools sit in the central park and podium area shown on the master plan.",
     "central-park-aerial-night",
     f'<h2 id="list">What is listed</h2>{li(items("Water"))}<h2 id="check">What to check</h2>{li(["The pool size, depth and whether it is for residents only.", "Whether the pool and jacuzzi are heated, and whether that adds to the maintenance charge.", "Lifeguard, safety railings and a separate area for small children.", "Timings, and whether the poolside party area can be booked for private events."])}',
     "Water amenities  ·  pools and jacuzzi")
amen("jogging-and-cycling-track-kharadi", "Jogging and Cycling Track at Ceratec Central Park Greater Kharadi",
     "Jogging track, cycling track, sky walk, forest walk and open gymnasium at Ceratec Central Park Greater Kharadi: the developer's listed fitness amenities.",
     ["The master plan lists a jogging track, a cycling track and an open gymnasium.", "A sky walk and a forest walk are also listed.", "Ask for track length, surface and lighting."],
     "A track you can use every morning matters more than a clubhouse you visit twice a year. The developer's master plan lists a jogging track and a cycling track on the Lifestyle Deck, an open gymnasium, an acupressure or foot-massage track, a sky walk and a forest walk.",
     "podium-jogging-track",
     f'<h2 id="list">What is listed</h2>{li(items("Health and wellness") + ["Sky walk", "Forest walk"])}<h2 id="check">What to check</h2>{li(["The length of the jogging and cycling tracks and whether they are continuous or broken by roads.", "The surface and lighting, especially for early mornings and evenings.", "Whether the tracks are on the podium or at ground level, and how you reach them from your tower.", "Whether cycling and jogging share one track at busy hours."])}',
     "Fitness  ·  jogging and cycling tracks")
amen("clubhouse-gym-and-spa-at-ceratec-central-park", "Clubhouse, Gym and Spa at Ceratec Central Park Greater Kharadi",
     "Gym, spa, yoga and dance studio, mini theatre, library and working cubicles in the Ceratec Central Park Greater Kharadi clubhouses: what is listed.",
     ["The developer lists seven grand clubhouses.", "Indoor amenities include a gym, a spa, a mini theatre and a library.", "Ask which clubhouse serves your tower."],
     "The developer describes seven grand clubhouses at Ceratec Central Park. The indoor amenities it lists include a gym, a mini theatre, a yoga, Zumba and dance studio, a spa and massage room, a library and study area, a guest room, a parlour and saloon, a day care centre and working cubicles.",
     "towers-podium-garden-view",
     f'<h2 id="list">What is listed</h2>{li(items("Indoor and clubhouse"))}<h2 id="check">What to check</h2>{li(["Which of the seven clubhouses serves your tower, and which amenities each one contains.", "Equipment, trainers and hours for the gym, and whether the spa is a paid service.", "Whether the working cubicles and the library can be booked and have reliable connectivity.", "Booking rules and charges for the guest room and the mini theatre."])}',
     "Clubhouse  ·  gym, spa and studio")
amen("sports-courts-at-ceratec-central-park", "Sports Courts at Ceratec Central Park Greater Kharadi",
     "Basketball, box cricket, football, pickleball, badminton, putting green and rock climbing wall at Ceratec Central Park Greater Kharadi: the Play Courts.",
     ["The Play Courts list basketball, box cricket, football and pickleball.", "A putting green, a rock climbing wall and table tennis are also listed.", "Ask about lighting, booking and noise."],
     "The developer's master plan groups the sports amenities as Play Courts: a basketball court, a box cricket ground, a football court with pavilion seating, a pickleball court, an outdoor badminton court, a putting green or mini golf, a rock climbing wall, children's and toddler's play areas and table tennis.",
     "towers-garden-sunset-view",
     f'<h2 id="list">What is listed</h2>{li(items("Sport"))}<h2 id="check">What to check</h2>{li(["Whether the courts are lit for evening use and whether lighting is included in maintenance.", "Booking rules for the courts and the cricket and football grounds.", "How close the courts are to homes, because noise carries at night.", "Safety fencing and surfacing, and whether coaching is available."])}',
     "Sport  ·  courts and grounds")
amen("kids-play-areas-at-ceratec-central-park", "Kids' Play Areas at Ceratec Central Park Greater Kharadi",
     "Toddler's and children's play areas, natural play area, sand pit, baby pool and day care at Ceratec Central Park Greater Kharadi: what is listed.",
     ["Separate toddler's and children's play areas are listed.", "A natural play area, sand pit and baby pool are also listed.", "A school and a day care centre are listed within the project."],
     "Families with young children usually weigh the play spaces first. The developer lists a toddler's play area, a children's play area, a natural play area, a sand pit, a hopscotch area, a baby pool with a slide and a day care centre, and describes a school within the project.",
     "towers-podium-garden-view",
     f'<h2 id="list">What is listed</h2>{li(items("Children"))}<h2 id="check">What to check</h2>{li(["Whether play areas are visible from where parents sit and away from roads and parking.", "The surface under swings and slides, and shade for hot afternoons.", "Which school operates within the project, its board, fees and admission rules, since the developer\'s material does not say.", "The hours, staffing and charges of the day care centre."])}',
     "Children  ·  play areas and day care")
amen("senior-citizen-amenities-at-ceratec-central-park", "Senior Citizen Amenities at Ceratec Central Park Greater Kharadi",
     "Senior sit-out areas, temple, meditation area and foot-massage track at Ceratec Central Park Greater Kharadi: the developer's senior living spaces.",
     ["The developer lists dedicated senior living spaces.", "Senior citizen sit-outs, a temple and a meditation area are listed.", "Check distances, level paths and seating."],
     "The developer describes dedicated senior living spaces at Ceratec Central Park. The master plan lists senior citizen sit-out areas, a temple with a senior citizen sit-out, a meditation area and an acupressure or foot-massage track.",
     "central-park-aerial-night",
     f'<h2 id="list">What is listed</h2>{li(items("Community and seniors")[:2] + ["Meditation area", "Acupressure track / foot massage track"])}<h2 id="check">What to check</h2>{li(["How far the sit-outs and the temple are from your tower and the lifts.", "Whether the paths are level, shaded and lit, with seating along the way.", "Handrails and non-slip surfaces on tracks and steps.", "Access to a healthcare facility and the nearest hospital, which our <a href=\"/blog/locality/schools-and-hospitals-near-awhalwadi-kharadi/\">schools and hospitals guide</a> explains how to check."])}',
     "Seniors  ·  sit-outs, temple, meditation")
amen("theme-gardens-and-central-park-kharadi", "Theme Gardens and the Central Park at Ceratec Central Park",
     "Theme gardens, central park, 2.5 lakh sq ft podium and forest walk at Ceratec Central Park Greater Kharadi: flower, fragrant, herbal and labyrinth gardens.",
     ["The developer lists a 2.5 lakh sq ft central podium.", "Eight theme gardens are listed, from flower to labyrinth.", "A sky walk and a forest walk are also listed."],
     "The project is named for its central park. The developer describes a central podium of 2.5 lakh sq ft, and the master plan lists theme gardens including a flower garden, a fragrant garden, a mound garden, a palm grove, a bougainvillea arbor, a herbal plantation, a Nakshatra garden and a labyrinth garden.",
     "central-park-aerial-night",
     f'<h2 id="list">What is listed</h2>{li(items("Theme gardens and green spaces"))}<h2 id="check">What to check</h2>{li(["Which gardens are at podium level and which are at ground level.", "Who maintains the planting and how mature the trees will be at handover.", "Whether the podium is car-free, since that decides how safe it is for children and older residents.", "How the gardens are drained and watered, and whether a water treatment plant serves them."])}',
     "Gardens  ·  2.5 lakh sq ft podium")
amen("party-lawn-amphitheatre-and-mini-theatre", "Party Lawn, Amphitheatre and Theatre: Ceratec Central Park",
     "Party lawn, barbecue deck, amphitheatre, stage, fireplace and mini theatre at Ceratec Central Park Greater Kharadi: the entertainment amenities.",
     ["The master plan lists a party lawn, a barbecue deck and a stage.", "An amphitheatre, a fireplace and a mini theatre are also listed.", "Ask about booking, noise rules and charges."],
     "For birthdays, festivals and weekend gatherings, the developer's list includes a buffet area, a party lawn, a gazebo sit-out, a barbecue deck, a stage, an amphitheatre performing area, a fireplace, a selfie point, a multipurpose hall, a festival celebration area and a mini theatre.",
     "towers-garden-sunset-view",
     f'<h2 id="list">What is listed</h2>{li(items("Party and entertainment"))}<h2 id="check">What to check</h2>{li(["How events are booked and whether there is a fee for private use.", "Noise rules and closing times, since the lawn and the amphitheatre are close to homes.", "Whether the multipurpose hall and the mini theatre are indoors with air-conditioning.", "Who manages the festival celebration area and how events are coordinated."])}',
     "Entertainment  ·  lawn, amphitheatre, theatre")
amen("school-and-retail-within-ceratec-central-park", "School, Retail Avenue and Water Plant: Ceratec Central Park",
     "The school within the project, the grand retail avenue, school bus bay and water treatment plant at Ceratec Central Park Greater Kharadi: what the developer states.",
     ["The developer states a school within the project.", "A grand retail avenue and a school bus bay are listed.", "A water treatment plant and 24-metre road frontage are stated."],
     "Beyond leisure amenities, the developer lists infrastructure that affects daily life: a school within the project, the Grand Retail Avenue, a school bus bay, a water treatment plant and a 24-metre proposed road frontage. The master plan also marks the school playground.",
     "master-plan-and-amenities",
     f'<h2 id="list">What is listed</h2>{li(["School within the project", "The Grand Retail Avenue", "School bus bay", "Water treatment plant", "24-metre proposed road frontage", "Fruit and vegetable market"])}<h2 id="check">What to check</h2>{li(["Which school will operate, its board and when it opens. The developer\'s material does not name it.", "What the retail avenue will contain and when its shops open.", "How the water treatment plant treats and reuses water, and whether it is in place at handover.", "Whether the road frontage is built or only proposed, and the expected date."])}',
     "Infrastructure  ·  school, retail, water plant")
amen("lifestyle-deck-leisure-deck-and-play-courts", "Lifestyle Deck, Leisure Deck and Play Courts: Ceratec",
     "The Lifestyle Deck, Leisure Deck and Play Courts: Ceratec, Kharadi, with the master plan and the amenities each cluster contains.",
     ["The master plan groups amenities into three clusters.", "The Lifestyle Deck has tracks, gymnasium and gardens.", "The Leisure Deck has the pool, jacuzzi and theatres."],
     "The developer's master plan groups the amenities into three clusters. This page explains each and shows the plan.",
     "master-plan-and-amenities",
     '<h2 id="lifestyle">Lifestyle Deck</h2>' + li(["Jogging track", "Cycling track", "Open gymnasium", "Meditation area", "Theme gardens"]) +
     '<h2 id="leisure">Leisure Deck</h2>' + li(["Family swimming pool", "Jacuzzi", "Party lawn", "Amphitheatre", "Mini theatre"]) +
     '<h2 id="play">Play Courts</h2>' + li(["Basketball court", "Box cricket ground", "Football court", "Pickleball court", "Outdoor badminton court", "Putting green / mini golf", "Rock climbing wall", "Children's play area", "Toddler's play area", "Table tennis"]) +
     '<h2 id="how">How the clusters fit together</h2><p>The three clusters are laid out around the central podium so that the quiet, fitness-led spaces, the water and entertainment spaces and the active court spaces each have their own zone. That separation matters in a large community: it keeps the noise of a cricket ground away from the meditation area and the pool, and it lets different age groups use different parts at the same time. When you visit, ask to see where your tower sits relative to each cluster, because proximity to the courts and the party lawn affects evening noise, while proximity to the gardens and tracks affects morning calm.</p>' +
     '<h2 id="more">Where to read more</h2><p>See pages on the <a href="/blog/amenity-guides/swimming-pool-and-jacuzzi-at-ceratec-central-park/">pool and jacuzzi</a>, the <a href="/blog/amenity-guides/jogging-and-cycling-track-kharadi/">tracks</a> and the <a href="/blog/amenity-guides/sports-courts-at-ceratec-central-park/">sports courts</a>.</p>',
     "Master plan  ·  three amenity clusters")

# ------------------------------------------------------------------ register
CATS_NEW = {
    "plans": ("floor-plans", "Floor plans", "Floor plans, room sizes and carpet-area breakdowns for every home type at Ceratec Central Park Greater Kharadi."),
    "amen": ("amenity-guides", "Amenity guides", "Pools, tracks, clubhouses, courts, gardens and play areas at Ceratec Central Park Greater Kharadi, with what to ask about each."),
}
for _p in TOPICS:
    C.GUIDES.append(_p)
C.CATS.update(CATS_NEW)
