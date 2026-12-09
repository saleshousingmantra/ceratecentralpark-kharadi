# -*- coding: utf-8 -*-
"""All facts and long-form copy for Ceratec Central Park Greater Kharadi (Awhalwadi), Pune.
Facts come only from the developer's launch material shared by the sales team (price table, token offers, project summary).
Anything not in that material is a TODO (see README); nothing is invented."""
from urllib.parse import quote_plus
import datetime as _dt, glob as _glob, hashlib as _hl, os as _os


def _ver():
    """Cache-busting version: a hash of the CSS and JS sources, so ?v= changes only when those files change."""
    base = _os.path.join(_os.path.dirname(__file__), "src")
    h = _hl.md5()
    for f in sorted(_glob.glob(base + "/css/*.css") + _glob.glob(base + "/js/*.js")):
        h.update(open(f, "rb").read())
    return h.hexdigest()[:8]


DOMAIN = "https://ceratecentralpark.com"
NAME = "Ceratec Central Park Greater Kharadi"
BRAND = "Ceratec Central Park Greater Kharadi"
SHORT = "Ceratec Central Park Greater Kharadi"
DEV = "Ceratec Group"
DEV_URL = "https://www.ceratecgroup.com/"
VER = _ver()
TODAY = _dt.date.today().isoformat()
# Map pin of the project's Google Maps listing (Awhalwadi, Kharadi)
MAPQ = "18.5645751,73.9878551"
MAPLINK = "https://www.google.com/maps/search/?api=1&query=Ceratec+Central+Park+Awhalwadi+Pune"
PRICE_FROM = "₹78.99 Lakh"
PRICE_TO = "₹2.29 Cr"


def maps(q):
    return "https://www.google.com/maps/search/?api=1&query=" + quote_plus(q)


# key, group, label, carpet text, price text, area_lo, area_hi, price_lo, price_hi
CONFIGS = [
    ("2bhk", "2 BHK", "2 BHK", "717–787", "₹78.99 Lakh – ₹91 Lakh", 717, 787, 7899000, 9100000),
    ("2bhkg", "2 BHK", "2 BHK Garden", "805–1,025", "₹93 Lakh – ₹1.25 Cr", 805, 1025, 9300000, 12500000),
    ("3bhks", "3 BHK", "3 BHK Smart", "858", "₹93.44 Lakh", 858, 858, 9344000, 9344000),
    ("3bhksg", "3 BHK", "3 BHK Smart Garden", "1,041", "₹1.19 Cr", 1041, 1041, 11900000, 11900000),
    ("3bhk", "3 BHK", "3 BHK", "997–1,056", "₹1.08 Cr – ₹1.20 Cr", 997, 1056, 10800000, 12000000),
    ("3bhkg", "3 BHK", "3 BHK Garden", "1,159–1,219", "₹1.41 Cr – ₹1.49 Cr", 1159, 1219, 14100000, 14900000),
    ("duplex", "4.5 BHK Duplex", "4.5 BHK Duplex", "1,344–1,850", "₹1.69 Cr – ₹2.29 Cr", 1344, 1850, 16900000, 22900000),
]
GROUPS = [
    {"g": "2 BHK", "range": "717–1,025 sq ft", "from": "₹78.99 Lakh", "sub": "Carpet 717–1,025 sq ft", "low": 7899000, "high": 12500000, "keys": ["2bhk", "2bhkg"], "beds": 2},
    {"g": "3 BHK", "range": "858–1,219 sq ft", "from": "₹93.44 Lakh", "sub": "Carpet 858–1,219 sq ft", "low": 9344000, "high": 14900000, "keys": ["3bhks", "3bhksg", "3bhk", "3bhkg"], "beds": 3},
    {"g": "4.5 BHK Duplex", "range": "1,344–1,850 sq ft", "from": "₹1.69 Cr", "sub": "Carpet 1,344–1,850 sq ft", "low": 16900000, "high": 22900000, "keys": ["duplex"], "beds": None},
]
# Token booking offers, as shown in the developer's launch material (terms and conditions apply)
TOKENS = [
    {"name": "Gold Token", "amount": "₹51,000", "benefit": "₹1 Lakh", "early": "₹1 Lakh", "spot": "₹1 Lakh", "doc": "₹50,000", "total": "₹3.5 Lakh"},
    {"name": "Platinum Token", "amount": "₹1.5 Lakh", "benefit": "₹2 Lakh", "early": "₹1 Lakh", "spot": "₹1 Lakh", "doc": "₹50,000", "total": "₹4.5 Lakh"},
]

FAQ = [
    ("Where is Ceratec Central Park located?",
     "Ceratec Central Park is at Awhalwadi, Kharadi, Pune, and is part of Ceratec Group's Greater Kharadi development.",
     "/blog/locality/living-in-awhalwadi-kharadi-pune/", "Read about living in Awhalwadi and Kharadi."),
    ("Who is the developer of Ceratec Central Park?",
     "The developer is Ceratec Group, which describes a legacy of 26 years in Pune real estate."),
    ("Which home types are available at Ceratec Central Park?",
     "2 BHK, 2 BHK Garden, 3 BHK Smart, 3 BHK Smart Garden, 3 BHK, 3 BHK Garden and 4.5 BHK Duplex homes, from 717 sq ft to 1,850 sq ft carpet area.",
     "/blog/ceratec-central-park/ceratec-central-park-floor-plans/", "See all home types."),
    ("What is the price of a 2 BHK, 3 BHK or duplex at Ceratec Central Park?",
     "Prices start at ₹78.99 lakh for a 2 BHK and ₹93.44 lakh for a 3 BHK, and go up to ₹2.29 crore for the largest 4.5 BHK duplex. Terms and conditions apply and prices are subject to change, so ask for the current cost sheet.",
     "/blog/ceratec-central-park/ceratec-central-park-price-list/", "See the full price list."),
    ("What are the Gold Token and Platinum Token offers?",
     "The developer's launch offer has a Gold Token of ₹51,000 with total benefits of ₹3.5 lakh, and a Platinum Token of ₹1.5 lakh with total benefits of ₹4.5 lakh. Terms and conditions apply.",
     "/blog/buying-guides/ceratec-central-park-token-booking-explained/", "Read what to check before paying a token."),
    ("Is Ceratec Central Park RERA registered?",
     "The project's RERA registration number will be published on this site as soon as the developer confirms it. Before paying any token or booking amount, verify the registration on the MahaRERA website.",
     "/blog/ceratec-central-park/ceratec-central-park-rera-details/", "How to verify a project on MahaRERA."),
    ("How many acres and towers does the development have?",
     "Ceratec Group describes Greater Kharadi as a development of 26 acres and 26 towers, and Ceratec Central Park is part of it."),
    ("What amenities does Ceratec Central Park offer?",
     "The developer lists 50+ lifestyle amenities, including a family swimming pool, a baby pool with a slide, a jacuzzi, a jogging and cycling track, an open gymnasium, a gym, a mini theatre, an amphitheatre, a rock climbing wall, sports courts, theme gardens, a dog park and a senior citizen sit-out. The final list follows the sanctioned plans.",
     "/blog/ceratec-central-park/ceratec-central-park-amenities/", "See the amenity highlights."),
    ("Which home type is right for me?",
     "Choose by household size and budget: 2 BHK homes suit couples and small families, 3 BHK homes suit growing families, and the 4.5 BHK duplex suits large households that want the most space.",
     "/blog/buying-guides/2-bhk-vs-3-bhk-vs-duplex-at-ceratec-central-park/", "Compare the home types."),
    ("When will possession be given?",
     "A possession date has not been confirmed on this site. Ask the sales team for the date declared in the RERA registration once it is published."),
]

AMENITIES = ["Jogging and cycling tracks", "Family swimming pool", "Baby pool with slide", "Jacuzzi", "Poolside party area", "Gym and open gymnasium", "Yoga, Zumba and dance studio", "Spa and massage room", "Mini theatre", "Amphitheatre", "Multipurpose hall", "Library and study area", "Rock climbing wall", "Basketball, pickleball and badminton courts", "Box cricket and football", "Putting green and mini golf", "Table tennis and board games", "Children's and toddler's play areas", "Natural play area and sand pit", "Theme gardens", "Sky walk and forest walk", "Dog park", "Senior citizen sit-out and temple", "Day care centre", "Guest room", "Party lawn and barbecue deck", "Working cubicles"]
AMEN_GROUPS = [
    ("Sport", ["Activity wall (rock climbing)", "Basketball court", "Box cricket ground", "Football with pavilion seating", "Putting green / mini golf", "Pickleball", "Outdoor badminton court", "Outdoor board games (chess, snakes and ladders)"]),
    ("Children", ["Toddler's play area", "Children's play area", "Natural play area", "Sand pit", "Hopscotch area"]),
    ("Water", ["Baby pool / play pool with slide", "Jacuzzi (covered / open)", "Family swimming pool", "Poolside party area"]),
    ("Health and wellness", ["Jogging track", "Cycling track", "Open gymnasium", "Meditation area", "Acupressure track / foot massage track", "Barefoot walk"]),
    ("Party and entertainment", ["Buffet area", "Party lawn", "Gazebo sit-out", "Barbecue deck", "Stage", "Amphitheatre performing area", "Fireplace", "Selfie point / photo wall", "Multipurpose hall", "Festival celebration area"]),
    ("Theme gardens and green spaces", ["Flower garden", "Fragrant garden", "Mound garden", "Palm grove area", "Bougainvillea arbor", "Herbal plantation", "Nakshatra garden", "Labyrinth garden", "Trellis / pergola / arbour", "Sky walk", "Forest walk", "Music garden"]),
    ("Indoor and clubhouse", ["Gym", "Mini theatre", "Yoga, Zumba and dance studio", "Spa / massage room", "Library / study / reading area", "Table tennis (indoor / outdoor)", "Guest room", "Day care centre", "Parlour and saloon", "Working cubicles"]),
    ("Community and seniors", ["Senior citizen sit-out area", "Temple with senior citizen sit-out", "Dog park / pet area", "Fruit and vegetable market", "School bus bay", "Flag hoisting area", "Elegant entrance gate"]),
]

PLACES = [
    ("EON IT Park, Kharadi", "briefcase"),
    ("World Trade Center Pune, Kharadi", "briefcase"),
    ("Gera Commerzone, Kharadi", "briefcase"),
    ("Wagholi", "pin"),
    ("Pune International Airport, Lohegaon", "plane"),
    ("Awhalwadi Road", "road"),
]


def ppsf(lo_price, lo_area, hi_price, hi_area):
    a, b = round(lo_price / lo_area, -1), round(hi_price / hi_area, -1)
    return f"₹{a:,.0f}" if a == b else f"₹{min(a, b):,.0f} – ₹{max(a, b):,.0f}"


GUIDES = []


def g(slug, cat, title, desc, takeaways, body):
    GUIDES.append(dict(slug=slug, cat=cat, title=title, desc=desc, takeaways=takeaways, body=body))


CTA = '<p class="soft-cta">Want the current cost sheet and brochure for Ceratec Central Park Greater Kharadi? <a href="/#contact">Send an enquiry</a> or use the Call and WhatsApp buttons on this page.</p>'

# ------------------------------------------------------------------ project pages
g("ceratec-central-park-price-list", "project",
  "Ceratec Central Park Greater Kharadi Price List",
  "Ceratec Central Park Greater Kharadi price list, Awhalwadi Kharadi: 2 BHK from ₹78.99 lakh, 3 BHK from ₹93.44 lakh and 4.5 BHK duplex up to ₹2.29 crore.",
  ["Prices run from ₹78.99 lakh (2 BHK) to ₹2.29 crore (4.5 BHK duplex).",
   "Seven home types, from 717 sq ft to 1,850 sq ft carpet area.",
   "Terms and conditions apply; ask for the current cost sheet in writing."],
  """
<h2 id="table">The full price list</h2>
<p>Ceratec Central Park Greater Kharadi offers seven home types at Awhalwadi, Kharadi. The table lists the carpet area and the price range for each, as given in the developer's launch material. Terms and conditions apply, and prices are subject to change.</p>
@@PRICETABLE@@
<p class="note">Prices and carpet areas as given in the developer's launch material. The per sq ft figure is our own arithmetic on the lowest and highest listed price and carpet area for each type, rounded, and is meant only for comparison.</p>
<h2 id="read">How to read these prices</h2>
<p>Each row is a range because the price depends on the tower, the floor, the unit and the payment plan. A range such as ₹1.08 crore to ₹1.20 crore for the 3 BHK means two units of the same type can differ by about ₹12 lakh. Ask the sales team which unit a quoted price refers to, and get the final amount in writing before you pay a token.</p>
<h2 id="inclusive">Ask what is included</h2>
<ul>
<li>Whether the price is all-inclusive, and exactly which charges (GST, stamp duty, registration, parking, maintenance deposit) sit inside it.</li>
<li>How many parking spaces come with the home.</li>
<li>The payment schedule and what each instalment is linked to.</li>
<li>Which launch offers apply to the unit you want.</li>
</ul>
<h2 id="next">Next steps</h2>
<p>See what the token offers mean in <a href="/blog/buying-guides/ceratec-central-park-token-booking-explained/">token booking explained</a>, compare the sizes in <a href="/blog/buying-guides/2-bhk-vs-3-bhk-vs-duplex-at-ceratec-central-park/">2 BHK vs 3 BHK vs duplex</a>, and check the registration using the <a href="/blog/ceratec-central-park/ceratec-central-park-rera-details/">RERA page</a>.</p>
""" + CTA)

g("ceratec-central-park-floor-plans", "project",
  "Ceratec Central Park Greater Kharadi Floor Plans",
  "Ceratec Central Park Greater Kharadi home types: 2 BHK, 3 BHK Smart, Garden residences and 4.5 BHK duplex, with carpet areas from 717 to 1,850 sq ft.",
  ["Seven home types: 2 BHK, 2 BHK Garden, 3 BHK Smart, 3 BHK Smart Garden, 3 BHK, 3 BHK Garden and 4.5 BHK Duplex.",
   "Carpet areas range from 717 sq ft to 1,850 sq ft.",
   "Plan drawings are shared by the sales team; ask for the plan of your unit."],
  """
<h2 id="types">The seven home types</h2>
<p>The developer groups the homes at Ceratec Central Park Greater Kharadi into smart homes, garden residences and luxury duplexes. The table shows the carpet area of each type.</p>
@@AREATABLE@@
<p>The developer lists "Smart" and "Garden" as separate categories. The launch material does not describe what each category includes, so ask the sales team what a Garden home adds, how big the garden or terrace area is, and where those homes sit in the towers.</p>
<h2 id="plans">Getting the plan of your unit</h2>
<p>Floor plan drawings for each type and tower are shared on request. Ask for the plan of the exact unit you are considering, and for the tower layout, so you can see where the unit sits and which way it faces.</p>
<h2 id="look">What to look for in a plan</h2>
<ol>
<li>Count the walls of each room that touch the outside, because that decides light and air.</li>
<li>Check that a double bed and a wardrobe fit in each bedroom with room to walk.</li>
<li>Look at where the kitchen sits relative to the entrance and the living room.</li>
<li>Check balcony, utility and dry-yard access.</li>
<li>For a duplex, check the staircase position and how the two levels connect.</li>
</ol>
<h2 id="furniture">Test the plan with your furniture</h2>
<p>Measure your bed, sofa and dining table and mark them on the plan to scale. Check door swings and the wall available for a television. A plan that looks generous can feel tight once furniture is placed, so do this for the specific size you are considering.</p>
<p>Compare sizes in <a href="/blog/buying-guides/2-bhk-vs-3-bhk-vs-duplex-at-ceratec-central-park/">2 BHK vs 3 BHK vs duplex</a> or see the <a href="/blog/ceratec-central-park/ceratec-central-park-price-list/">price list</a>.</p>
""" + CTA)

g("ceratec-central-park-rera-details", "project",
  "Ceratec Central Park Greater Kharadi RERA Details",
  "Ceratec Central Park Greater Kharadi RERA details: developer Ceratec Group, location at Awhalwadi, Kharadi, and how to verify the project on MahaRERA.",
  ["Developer: Ceratec Group. Location: Awhalwadi, Kharadi, Pune.",
   "The RERA registration number will be shown here once the developer confirms it.",
   "Verify any Maharashtra project on the MahaRERA website before you pay a token."],
  """
<h2 id="status">Registration status</h2>
<p>Ceratec Central Park Greater Kharadi is developed by Ceratec Group at Awhalwadi, Kharadi, Pune. The project's RERA registration number has not been confirmed to us yet, so we do not print one. As soon as the developer shares it, it will appear on this page, in the home page footer and in the project's structured data. Until then, please ask the sales team for the registration number in writing and check it yourself using the steps below, especially before paying a token.</p>
<h2 id="why">Why RERA matters to a buyer</h2>
<p>Under the Real Estate (Regulation and Development) Act, a project of this size must be registered with the state authority before it is advertised or sold. The registration page publishes the promoter's details, the approved plans, the declared completion date, the status of construction and the bank account in which buyers' payments are held. Checking it is the single most useful step before paying any booking amount.</p>
<h2 id="verify">How to verify a project on MahaRERA</h2>
<ol>
<li>Open the official MahaRERA website, maharera.maharashtra.gov.in, and choose the registered projects search.</li>
<li>Search by project name, by promoter name (Ceratec Group) or by registration number.</li>
<li>Open the project page and confirm the promoter name, the location and the declared completion date.</li>
<li>Check the approved building plans and the carpet areas against what you were shown.</li>
<li>Compare the registered project name with the name on your booking form and agreement.</li>
</ol>
<h2 id="names">Check the project name</h2>
<p>This development is marketed as Ceratec Central Park Greater Kharadi and has also been called Greater Kharadi by the developer. A registration may be filed under a different project name or phase, so ask the sales team which registered name and number belong to the tower you are buying in, and match it on the MahaRERA site.</p>
<h2 id="flags">Warning signs</h2>
<ul>
<li>A promoter or agent who will not share the registration number in writing.</li>
<li>A project name, address or carpet area that differs between the brochure, the agreement and the RERA page.</li>
<li>Pressure to pay a token before you have seen the draft agreement.</li>
<li>Payments requested to an account other than the one named on the RERA page.</li>
</ul>
""" + CTA)

g("ceratec-central-park-amenities", "project",
  "Ceratec Central Park Greater Kharadi Amenities: 50+ Features",
  "Ceratec Central Park Greater Kharadi amenities: 50+ features including a family pool, jacuzzi, jogging track, gym, mini theatre and sports courts.",
  ["The developer lists 50+ lifestyle amenities across the development.",
   "Highlights include a family pool, jacuzzi, jogging and cycling tracks, gym, mini theatre, amphitheatre, sports courts and theme gardens.",
   "The final amenity list follows the sanctioned plans."],
  """
<h2 id="overview">Amenities at a glance</h2>
<p>Ceratec Central Park Greater Kharadi is presented with 50+ lifestyle amenities, planned around the central podium, a "Lifestyle Deck", a "Leisure Deck" and a set of "Play Courts". The developer groups them as sport, children's play, water, health and wellness, party and entertainment, theme gardens, indoor and clubhouse, and community amenities. The full list is below.</p>
<h2 id="gallery">Amenity images</h2>
@@AMENGALLERY@@
<h2 id="decks">Lifestyle Deck, Leisure Deck and Play Courts</h2>
<p>The master plan highlights three clusters. The <strong>Lifestyle Deck</strong> has a jogging track, a cycling track, an open gymnasium, a meditation area and theme gardens. The <strong>Leisure Deck</strong> has the family swimming pool, a jacuzzi, a party lawn, an amphitheatre and a mini theatre. The <strong>Play Courts</strong> cover basketball, box cricket, football, pickleball, outdoor badminton, a putting green or mini golf, a rock climbing wall, children's and toddler's play areas and table tennis.</p>
<h2 id="masterplan">Master plan</h2>
@@MASTERPLAN@@
<h2 id="list">The full amenity list</h2>
@@AMENLIST@@
<h2 id="groups">By who uses them</h2>
<ul>
<li><strong>Children:</strong> the toddler's and children's play areas, the natural play area, the sand pit, the baby pool with a slide and the day care centre.</li>
<li><strong>Teenagers and adults:</strong> the basketball, pickleball and badminton courts, box cricket, football, table tennis, the rock climbing wall and the putting green.</li>
<li><strong>Fitness and wellness:</strong> the jogging and cycling tracks, the gym, the open gymnasium, the family swimming pool, the jacuzzi, the yoga, Zumba and dance studio and the spa and massage room.</li>
<li><strong>Families and groups:</strong> the mini theatre, the amphitheatre, the multipurpose hall, the party lawn, the barbecue deck and the dog park.</li>
<li><strong>Seniors:</strong> the senior citizen sit-out areas, the temple, the meditation area and the foot-massage track.</li>
<li><strong>Work and guests:</strong> the working cubicles, the library and study area and the guest room.</li>
</ul>
<h2 id="size">What 26 acres and 26 towers imply</h2>
<p>Ceratec Group describes Greater Kharadi as a 26-acre development with 26 residential towers and 3,122 single and duplex residences, with a 2.5 lakh sq ft central podium and 7 clubhouses. A large community shares its amenities across many homes, so it is worth asking how many homes use each facility, whether amenities are built in phases, and which ones open with the first towers.</p>
<h2 id="ask">Questions to ask before you book</h2>
<ul>
<li>Which amenities will be ready when the first towers are handed over?</li>
<li>Is use of the amenities included in the maintenance, or is there a membership fee?</li>
<li>Who will run and maintain the pool, gym and hall, and what are the opening hours?</li>
<li>Where exactly are the amenities relative to the tower you are considering?</li>
</ul>
<p>Amenity lists are indicative and follow the sanctioned plans. Also read the <a href="/blog/ceratec-central-park/ceratec-central-park-kharadi-overview/">project overview</a> and our <a href="/blog/buying-guides/ceratec-central-park-amenities-buyers-guide/">guide to which amenities you will actually use</a>.</p>
""" + CTA)

g("ceratec-central-park-kharadi-overview", "project",
  "Ceratec Central Park Greater Kharadi Project Overview",
  "Overview of Ceratec Central Park Greater Kharadi by Ceratec Group: Awhalwadi, Kharadi, seven home types from ₹78.99 lakh, 26 acres, 26 towers and 50+ amenities.",
  ["Ceratec Central Park Greater Kharadi is part of Ceratec Group's Greater Kharadi development at Awhalwadi, Pune.",
   "Seven home types from 717 to 1,850 sq ft, priced from ₹78.99 lakh to ₹2.29 crore.",
   "Smart homes, garden residences and luxury duplexes in one development."],
  """
<h2 id="snapshot">Project snapshot</h2>
@@SNAPSHOT@@
<h2 id="idea">More choices, more space, more lifestyle</h2>
<p>The developer's message for the project is "More choices. More space. More lifestyle." In practice that means a wide product mix: compact smart 2 BHK homes, garden residences, larger 3 BHKs and 4.5 BHK duplexes in the same development, so a household can pick the size that fits and stay in one community.</p>
<h2 id="name">Ceratec Central Park Greater Kharadi and Greater Kharadi</h2>
<p>Ceratec Group announced Greater Kharadi with the words "Greater Kharadi is getting bigger" and introduced Ceratec Central Park Greater Kharadi as part of it. You may see the development listed under either name, and some portals list it as Ceratec Greater. The registration, price and tower details should always be checked against the RERA page and the cost sheet.</p>
<h2 id="loc">Location in short</h2>
<p>The project is at Awhalwadi, Kharadi, in east Pune. Kharadi is known as an IT and business hub, with offices such as EON IT Park, World Trade Center Pune and Gera Commerzone. Read <a href="/blog/locality/getting-around-awhalwadi-kharadi/">getting around Awhalwadi and Kharadi</a> and use the map links to check routes for yourself.</p>
<h2 id="next">Where to go next</h2>
<ul>
<li><a href="/blog/ceratec-central-park/ceratec-central-park-price-list/">Price list for all seven home types</a></li>
<li><a href="/blog/ceratec-central-park/ceratec-central-park-floor-plans/">Home types and carpet areas</a></li>
<li><a href="/blog/ceratec-central-park/ceratec-central-park-rera-details/">RERA details and how to verify</a></li>
<li><a href="/blog/ceratec-central-park/ceratec-central-park-amenities/">Amenity highlights</a></li>
</ul>
""" + CTA)

# ------------------------------------------------------------------ keyword pages per configuration
g("2-bhk-flats-in-kharadi-awhalwadi", "project",
  "2 BHK Flats in Kharadi, Awhalwadi: Sizes and Prices",
  "2 BHK flats at Ceratec Central Park Greater Kharadi, Awhalwadi: 717–787 sq ft from ₹78.99 lakh and 2 BHK Garden 805–1,025 sq ft up to ₹1.25 crore.",
  ["2 BHK: 717–787 sq ft carpet, ₹78.99 lakh to ₹91 lakh.",
   "2 BHK Garden: 805–1,025 sq ft carpet, ₹93 lakh to ₹1.25 crore.",
   "Terms and conditions apply and prices are subject to change."],
  "@@SIZE:2 BHK@@")

g("3-bhk-flats-in-kharadi-awhalwadi", "project",
  "3 BHK Flats in Kharadi, Awhalwadi: Sizes and Prices",
  "3 BHK flats at Ceratec Central Park Greater Kharadi, Awhalwadi: Smart, Garden and 3 BHK homes from 858 sq ft, ₹93.44 lakh to ₹1.49 crore.",
  ["Four 3 BHK types from 858 sq ft to 1,219 sq ft carpet.",
   "Prices run from ₹93.44 lakh to ₹1.49 crore.",
   "Terms and conditions apply and prices are subject to change."],
  "@@SIZE:3 BHK@@")

g("4-5-bhk-duplex-in-kharadi-awhalwadi", "project",
  "4.5 BHK Duplex in Kharadi, Awhalwadi: Sizes and Prices",
  "4.5 BHK duplex homes at Ceratec Central Park Greater Kharadi, Awhalwadi: 1,344–1,850 sq ft carpet, priced from ₹1.69 crore to ₹2.29 crore.",
  ["4.5 BHK Duplex: 1,344–1,850 sq ft carpet.",
   "Prices run from ₹1.69 crore to ₹2.29 crore.",
   "Terms and conditions apply and prices are subject to change."],
  "@@SIZE:4.5 BHK Duplex@@")

# ------------------------------------------------------------------ locality guides
g("living-in-awhalwadi-kharadi-pune", "locality",
  "Living in Awhalwadi and Kharadi, Pune: Buyer's Guide",
  "A buyer's guide to living at Awhalwadi, Kharadi, Pune: where it is, the IT hub next door, daily needs and what to check on a site visit.",
  ["Awhalwadi is in east Pune, close to Kharadi's IT and business district.",
   "Check schools, hospitals and shops on the map using the live links in our guides.",
   "Visit at peak hours before you decide: traffic is the real test of any location."],
  """
<h2 id="where">Where Awhalwadi and Kharadi are</h2>
<p>Ceratec Central Park Greater Kharadi is at Awhalwadi, Kharadi, in east Pune. Kharadi is one of the city's best-known IT and business districts, and Awhalwadi lies along the eastern side of it, towards Wagholi. The project's Google Maps listing is the quickest way to see the exact position. <a href="MAPLINK" rel="noopener">Open Ceratec Central Park Greater Kharadi in Google Maps</a>.</p>
<h2 id="why">Why buyers look here</h2>
<p>Kharadi is home to office campuses such as EON IT Park, World Trade Center Pune and Gera Commerzone, so many buyers want a home within a short commute of work. East Pune also connects towards the airport at Lohegaon and, through Wagholi, towards the Pune–Nagar road. Distances and timings change with traffic, so we do not quote them; use the map links to measure your own route.</p>
<h2 id="daily">Daily life</h2>
<p>Read our guides to <a href="/blog/locality/schools-and-hospitals-near-awhalwadi-kharadi/">schools and hospitals</a> and to <a href="/blog/locality/getting-around-awhalwadi-kharadi/">getting around</a>. For the project itself see the <a href="/blog/ceratec-central-park/ceratec-central-park-kharadi-overview/">overview</a>.</p>
<h2 id="visit">What to check on a site visit</h2>
<ul>
<li>Drive from the site to your workplace at the hour you normally travel, and note the real time.</li>
<li>Walk the approach road and look at its width, lighting and footpaths.</li>
<li>Look at what is under construction nearby, because that shows what the area will be like in a few years.</li>
<li>Ask the sales team which infrastructure items are operational today and which are planned.</li>
</ul>
<h2 id="how">How this guide was compiled</h2>
<p>This guide uses the project location given by the developer and general knowledge of Pune's road layout. It does not state exact distances. Use the map links to check routes yourself, and confirm any infrastructure plan with official sources.</p>
""".replace("MAPLINK", MAPLINK) + CTA)

g("getting-around-awhalwadi-kharadi", "locality",
  "Getting Around Awhalwadi and Kharadi: Roads and Commute",
  "How to check the commute from Ceratec Central Park Greater Kharadi, Awhalwadi: offices, airport, Wagholi and roads, with live map links and a test method.",
  ["Kharadi's office parks, Wagholi and the airport are the places buyers usually check.",
   "We give live map links, and the developer's approximate distances, because timings change with traffic.",
   "Test your own commute at peak hours before you decide."],
  """
<h2 id="places">Places to check on the map</h2>
<p>These are the places buyers most often ask about. The table below gives the developer's approximate distances. Each link opens a live Google Maps search so you can measure distance and travel time for your own route and hour.</p>
<ul>
<li><a href="PL1" target="_blank" rel="noopener">EON IT Park, Kharadi</a></li>
<li><a href="PL2" target="_blank" rel="noopener">World Trade Center Pune, Kharadi</a></li>
<li><a href="PL3" target="_blank" rel="noopener">Gera Commerzone, Kharadi</a></li>
<li><a href="PL4" target="_blank" rel="noopener">Wagholi</a></li>
<li><a href="PL5" target="_blank" rel="noopener">Pune International Airport, Lohegaon</a></li>
<li><a href="PL6" target="_blank" rel="noopener">Awhalwadi Road</a></li>
</ul>
<h2 id="distances">Distances listed by the developer</h2>
@@DISTANCES@@
<h2 id="test">Test your own commute</h2>
<p>Before you decide, drive from the project to your workplace at the hour you would normally travel, on a weekday and again on a weekend, and note the time. Repeat after rain, because Pune's roads slow down sharply. If you plan to rely on a metro line, a new road or a bridge, check its current status on an official source first.</p>
<h2 id="transport">Public transport and last mile</h2>
<p>Ask the sales team about the nearest bus stop, shared auto routes and where company shuttles stop. For daily office travel, the last few kilometres often decide how comfortable a commute is, so look at them closely.</p>
<h2 id="infra">Infrastructure claims</h2>
<p>Treat any road, metro or flyover described as planned or proposed as potential, not fact. Ask for the source and the expected date, and compare it with what you can see on the ground.</p>
<p>Continue with <a href="/blog/locality/living-in-awhalwadi-kharadi-pune/">living in Awhalwadi and Kharadi</a> or the <a href="/blog/ceratec-central-park/ceratec-central-park-kharadi-overview/">project overview</a>.</p>
""".replace("PL1", maps("EON IT Park Kharadi Pune")).replace("PL2", maps("World Trade Center Pune Kharadi")).replace("PL3", maps("Gera Commerzone Kharadi Pune")).replace("PL4", maps("Wagholi Pune")).replace("PL5", maps("Pune International Airport")).replace("PL6", maps("Awhalwadi Road Pune")) + CTA)

g("schools-and-hospitals-near-awhalwadi-kharadi", "locality",
  "Schools and Hospitals Near Awhalwadi, Kharadi",
  "How to shortlist schools and hospitals near Ceratec Central Park Greater Kharadi, Awhalwadi, with live map searches and a checklist for each.",
  ["Use the live map links to see the schools and hospitals closest to the project today.",
   "Compare schools on board, bus route and admissions, and hospitals on emergency care.",
   "We do not list names we cannot verify; always confirm with the institution."],
  """
<h2 id="schools">Schools</h2>
<p>Open a live map of <a href="S1" target="_blank" rel="noopener">schools near Ceratec Central Park Greater Kharadi</a> and shortlist three. For each, check the following.</p>
<ul>
<li>The board (CBSE, ICSE, IB or state) and whether it runs up to Class 12.</li>
<li>The bus route to Awhalwadi and the pick-up time.</li>
<li>The admission calendar, the age cut-off and the documents needed.</li>
<li>The fee structure and any one-time admission charges.</li>
</ul>
<h2 id="colleges">Colleges</h2>
<p>Search <a href="S2" target="_blank" rel="noopener">colleges near Ceratec Central Park Greater Kharadi</a> if you have older children, and check how they are connected by road.</p>
<h2 id="hospitals">Hospitals and clinics</h2>
<p>Open <a href="H1" target="_blank" rel="noopener">hospitals near Ceratec Central Park Greater Kharadi</a> and note which are closest. Call each to confirm what it offers before you rely on it.</p>
<ul>
<li>Is there a 24-hour emergency department, and is a doctor on duty at night?</li>
<li>Are an intensive care unit, a blood bank and a pharmacy on the premises?</li>
<li>Does it accept your health insurance for cashless treatment?</li>
<li>How does the road to it behave at peak hours, on a rainy day and late at night?</li>
</ul>
<h2 id="daily">Daily needs</h2>
<p>Search <a href="D1" target="_blank" rel="noopener">supermarkets near Ceratec Central Park Greater Kharadi</a> and <a href="D2" target="_blank" rel="noopener">pharmacies near Ceratec Central Park Greater Kharadi</a> to see what is within easy reach today, and check again before you buy because the area is developing.</p>
<p class="note">Map results change over time. Listing a place does not imply any tie-up with the project. Confirm details directly with each institution.</p>
<p>More on the area: <a href="/blog/locality/living-in-awhalwadi-kharadi-pune/">living in Awhalwadi and Kharadi</a> and <a href="/blog/locality/getting-around-awhalwadi-kharadi/">getting around</a>.</p>
""".replace("S1", maps("schools near Ceratec Central Park Greater Kharadi Awhalwadi Pune")).replace("S2", maps("colleges near Ceratec Central Park Greater Kharadi Awhalwadi Pune")).replace("H1", maps("hospitals near Ceratec Central Park Greater Kharadi Awhalwadi Pune")).replace("D1", maps("supermarkets near Ceratec Central Park Greater Kharadi Awhalwadi Pune")).replace("D2", maps("pharmacies near Ceratec Central Park Greater Kharadi Awhalwadi Pune")) + CTA)

# ------------------------------------------------------------------ buying guides
g("2-bhk-vs-3-bhk-vs-duplex-at-ceratec-central-park", "buying",
  "2 BHK vs 3 BHK vs Duplex: Central Park Greater Kharadi",
  "Compare 2 BHK, 3 BHK and 4.5 BHK duplex homes at Ceratec Central Park Greater Kharadi: carpet areas, prices and who each type suits.",
  ["2 BHK from 717 sq ft (₹78.99 lakh), 3 BHK from 858 sq ft (₹93.44 lakh), duplex from 1,344 sq ft (₹1.69 crore).",
   "Choose by how long you plan to stay, not only by today's budget.",
   "Compare the total payable, not just the headline price."],
  """
<h2 id="table">The three groups</h2>
@@GROUPTABLE@@
<h2 id="two">When a 2 BHK fits</h2>
<ul>
<li>A couple or a small family living in the home themselves.</li>
<li>A first purchase where the monthly instalment matters most.</li>
<li>Buyers who want a large community with the lowest entry price.</li>
</ul>
<h2 id="three">When a 3 BHK fits</h2>
<ul>
<li>A family with children or elders who each need a room.</li>
<li>Households that work from home and need a study.</li>
<li>Buyers planning to stay long term, since moving later costs money and time.</li>
</ul>
<h2 id="duplex">When the 4.5 BHK duplex fits</h2>
<p>The duplex has the largest carpet area, from 1,344 sq ft to 1,850 sq ft, and the highest price. It suits large or joint households, or buyers who want separate living and sleeping levels. Check the staircase position and how the two levels connect on the plan.</p>
<h2 id="garden">Garden and Smart variants</h2>
<p>Within the 2 BHK and 3 BHK groups the developer lists Smart and Garden variants. Ask the sales team what each variant includes before you compare prices, because a higher price may buy extra area or a garden space, not just a bigger flat.</p>
<h2 id="decide">How to decide</h2>
<ol>
<li>Write down the number of people who will live there in five years.</li>
<li>Get the all-inclusive cost for the two types you are comparing.</li>
<li>Divide the extra cost by the extra carpet area to see what each additional sq ft costs.</li>
<li>Study the plan with a measuring tape in hand.</li>
</ol>
<p>See the <a href="/blog/ceratec-central-park/ceratec-central-park-price-list/">price list</a> and <a href="/blog/ceratec-central-park/ceratec-central-park-floor-plans/">home types</a>.</p>
""" + CTA)

g("ceratec-central-park-token-booking-explained", "buying",
  "Ceratec Central Park Greater Kharadi Token Booking Explained",
  "Ceratec Central Park Greater Kharadi Gold Token (₹51,000) and Platinum Token (₹1.5 lakh): what the benefits are and what to check before you pay a token.",
  ["Gold Token ₹51,000 with total benefits of ₹3.5 lakh; Platinum Token ₹1.5 lakh with ₹4.5 lakh.",
   "Terms and conditions apply; confirm refund terms and the benefit adjustments in writing.",
   "Verify the RERA registration before you pay any token."],
  """
<h2 id="offers">The two token offers</h2>
@@TOKENTABLE@@
<p class="note">As shown in the developer's launch material. Terms and conditions apply, and offers are subject to change.</p>
<h2 id="meaning">What the benefit lines mean</h2>
<p>Each token offer lists four benefit lines: a token benefit, an early-bird benefit, a spot benefit and a documentation benefit. The total is the sum of the four: ₹1 lakh + ₹1 lakh + ₹1 lakh + ₹50,000 for the Gold Token, and ₹2 lakh + ₹1 lakh + ₹1 lakh + ₹50,000 for the Platinum Token. The launch material does not say how each benefit is given, so ask the sales team whether it is a price reduction, a credit against charges or a voucher.</p>
<h2 id="check">What to check before paying a token</h2>
<ol>
<li>Ask for the RERA registration number in writing and verify it on the MahaRERA website. See the <a href="/blog/ceratec-central-park/ceratec-central-park-rera-details/">RERA guide</a>.</li>
<li>Ask whether the token is refundable, and under what conditions, in writing.</li>
<li>Ask whether choosing a token lets you pick your unit, and by when.</li>
<li>Ask how and when each benefit is applied, and where it will appear in the agreement.</li>
<li>Pay only to the account named by the developer, and keep the receipt.</li>
</ol>
<h2 id="compare">Gold or Platinum?</h2>
<p>The Platinum Token costs ₹99,000 more than the Gold Token and carries ₹1 lakh more in total benefits. Whether that is worth it depends on how the benefits are applied, so get the answer to the questions above first.</p>
<p>See the full <a href="/blog/ceratec-central-park/ceratec-central-park-price-list/">price list</a>.</p>
""" + CTA)

g("how-to-read-a-flat-cost-sheet", "buying",
  "How to Read a Flat Cost Sheet in Pune",
  "How to read a flat cost sheet in Pune: agreement value, stamp duty, registration, GST, parking and other charges, and the questions to ask.",
  ["The cost sheet lists the agreement value and every extra on top of it.",
   "Compare the final total payable, not the rate per sq ft.",
   "Ask for the cost sheet in writing and keep it with your booking form."],
  """
<h2 id="what">What a cost sheet is</h2>
<p>A cost sheet is the developer's statement of what you will pay for a particular home. It starts with a basic price, adds the items that make up the agreement value and then adds government charges. Because projects present these lines in different orders, two cost sheets can look unlike each other even when the total is close.</p>
<h2 id="lines">The usual lines</h2>
<ul>
<li><strong>Agreement value.</strong> The price of the home as written in the agreement for sale. Check whether parking, development charges and floor-rise are inside it.</li>
<li><strong>GST.</strong> Charged on under-construction homes at the rate applicable on the date of payment.</li>
<li><strong>Stamp duty.</strong> A state charge calculated on the agreement value.</li>
<li><strong>Registration fee.</strong> A fixed charge paid when the agreement is registered.</li>
<li><strong>Other one-time charges.</strong> These may include maintenance deposits, a share or membership fee or legal charges.</li>
</ul>
<p>Percentages and limits change from time to time, so ask for the current rates and verify them with official sources.</p>
<h2 id="compare">Comparing two projects</h2>
<p>Add every line to reach a single total payable, then divide by the carpet area to get a cost per sq ft. Use carpet area for both projects, because some projects quote on saleable or built-up area, which is larger.</p>
<h2 id="mistakes">Common mistakes</h2>
<ul>
<li>Comparing a rate per sq ft that is quoted on different areas.</li>
<li>Forgetting one-time charges that are not in the agreement value.</li>
<li>Assuming a verbal discount will appear in the agreement. If it is not written, it is not guaranteed.</li>
<li>Paying a booking amount before reading the payment schedule and the cancellation terms.</li>
</ul>
<h2 id="ask">Questions to ask</h2>
<ol>
<li>What is the all-inclusive price for my chosen unit and floor?</li>
<li>Is the parking price included, and how many spaces do I get?</li>
<li>What is the payment schedule and is it linked to construction stages?</li>
<li>Which launch offers apply, and are they in writing?</li>
</ol>
<p>For Ceratec Central Park Greater Kharadi, start with the <a href="/blog/ceratec-central-park/ceratec-central-park-price-list/">price list</a> and the <a href="/blog/buying-guides/ceratec-central-park-token-booking-explained/">token booking guide</a>. Keep the sheet with your booking form and compare it line by line with the final agreement.</p>
""" + CTA)

g("newly-launched-flat-buying-checklist", "buying",
  "Buying a Newly Launched Flat: Checklist",
  "A practical checklist for buying a newly launched flat in Pune: RERA, approvals, the agreement, payments and site visit, and what to ask the sales team.",
  ["Verify the RERA registration and the approvals before paying any token or booking amount.",
   "Read the draft agreement and the payment schedule in full.",
   "Visit the site, ask about phases and compare the all-inclusive cost."],
  """
<h2 id="why">Why launch-stage buying needs extra care</h2>
<p>When a project is newly launched, the building is mostly a plan. You are buying on the strength of drawings, a brochure and the promoter's record, so the paperwork matters more than it does for a ready home. The upside can be a wider choice of units and early offers; the risk is that you are relying on promises. A short, disciplined checklist protects you, and it takes less than an afternoon to complete. Treat any item you cannot tick as a reason to pause, not as a detail to settle later.</p>
<h2 id="before">Before you pay anything</h2>
<ol>
<li>Ask for the RERA registration number in writing and check it on the MahaRERA website. Our <a href="/blog/ceratec-central-park/ceratec-central-park-rera-details/">RERA guide</a> lists the steps.</li>
<li>Confirm the promoter's name on the RERA page matches the name on the booking form.</li>
<li>Ask for the sanctioned plans and check that the carpet area of your unit matches the brochure.</li>
<li>Ask for the all-inclusive cost sheet and keep a copy. See <a href="/blog/buying-guides/how-to-read-a-flat-cost-sheet/">how to read a cost sheet</a>.</li>
<li>If a token is requested, read <a href="/blog/buying-guides/ceratec-central-park-token-booking-explained/">token booking explained</a> first.</li>
</ol>
<h2 id="agreement">The agreement for sale</h2>
<p>Read every clause before you sign. Look for the declared completion date, the delay terms, the payment schedule, what happens if you cancel, and the list of amenities and specifications. If a verbal promise matters to you, such as a parking space or a discount, make sure it is written into the agreement.</p>
<h2 id="payments">Payments</h2>
<ul>
<li>Pay only to the account named in the agreement and on the RERA page.</li>
<li>Prefer payments linked to construction stages over large upfront amounts.</li>
<li>Keep receipts for every payment, and check that each one shows your unit number.</li>
</ul>
<h2 id="visit">Your site visit</h2>
<p>Visit the location and the sales office. Read <a href="/blog/locality/living-in-awhalwadi-kharadi-pune/">our guide to living in Awhalwadi and Kharadi</a> before you go. Ask which towers are being built first, which amenities arrive with each phase, and how the sales team handles changes to plans.</p>
<h2 id="compare">Comparing with other projects</h2>
<p>Compare homes on carpet area, total payable, the promoter's delivery record and the stage of approvals. A lower price with a weaker track record or a later completion date may cost more in the long run.</p>
""" + CTA)

g("ceratec-central-park-amenities-buyers-guide", "buying",
  "Ceratec Central Park Amenities: Which Will You Use?",
  "Which of the 50+ Ceratec Central Park Greater Kharadi amenities will you use? A guide for families, fitness fans, seniors and remote workers.",
  ["A long list only helps if you will use it: match the amenities to your household.",
   "Pools, theatres and courts add running costs that return as maintenance charges.",
   "Ask where each amenity sits, when it opens and how it is booked."],
  """
<h2 id="overview">Why an amenity list needs a second look</h2>
<p>Ceratec Central Park Greater Kharadi lists 50+ amenities, from a family swimming pool and a baby pool with a slide to a rock climbing wall and a guest room. Few households use all of them. The useful question is not how long the list is, but how many items your own household will use in a normal week, and what you will pay to keep them running. This guide walks through the list by lifestyle so you can judge it against your own routine. For the plain list, see the <a href="/blog/ceratec-central-park/ceratec-central-park-amenities/">amenities page</a>.</p>
<h2 id="gallery">Amenity images</h2>
@@AMENGALLERY@@
<h2 id="families">If you have young children</h2>
<p>Look at the toddler's and children's play areas, the natural play area and the day care centre first. Ask how far they are from the tower you are considering, whether they are visible from the podium or garden where parents sit, and whether play areas are kept away from roads and parking. The baby pool is only as useful as its timings and lifeguard arrangements, so ask about both. The seating and gazebo sit-out areas matter more than they look, because they are where parents actually wait.</p>
<h2 id="fitness">If fitness is part of your routine</h2>
<p>The jogging and cycling tracks, the open gymnasium, the gym, the yoga, Zumba and dance studio, the family swimming pool, the jacuzzi and the spa and massage room make up the wellness group. Ask about equipment, trainer availability, opening hours and whether the spa, jacuzzi and gym are included in the standard maintenance charge or sold as a paid membership. Wellness facilities with heating and filtration are among the costliest to run, so a clear answer on charges is worth getting in writing.</p>
<h2 id="sports">If you or your teenagers play sports</h2>
<p>The basketball, pickleball and badminton courts, box cricket, football, table tennis, outdoor board games, the putting green and the rock climbing wall cover most indoor and outdoor play. Ask whether the courts are lit for evening use, whether they can be booked, and whether they sit close to homes where noise could be a problem. A court next to a bedroom window is a different experience from one on the far side of the garden.</p>
<h2 id="leisure">If you like to entertain or unwind</h2>
<p>The mini theatre, the amphitheatre, the multipurpose hall, the party lawn, the poolside party area and the dog park serve families and groups. Ask how the hall and theatre are booked, whether there is a charge for private events, and what the rules are for noise and timings. Pet owners should ask about rules for pets in lifts and common areas, not only the dog park itself.</p>
<h2 id="seniors">If you are buying for parents</h2>
<p>The senior citizen sit-out areas, the temple with its sit-out, the meditation area and the foot-massage track are the quiet group. Check how far they are from the lifts and the tower, whether the paths are level and well lit, and whether there is seating along the way. For older residents, a short, flat walk matters more than a long list.</p>
<h2 id="work">If you work from home or host guests</h2>
<p>The working cubicles, the library and study area and the guest room are practical amenities that are easy to overlook. Ask whether the cubicles are bookable and have reliable connectivity, and how the guest room is priced and booked. Compare that with simply hiring a hotel room for visiting relatives a few times a year.</p>
<h2 id="costs">The cost question</h2>
<p>Amenities are paid for through maintenance. A community with pools, a jacuzzi, a theatre, a spa and a large gym will have higher running costs than one with a garden and a gym. Ask for the proposed maintenance per square foot, what it covers, and who will run the clubhouse after handover. Ask also whether the facilities open together or in phases, because an amenity that opens two years after possession does little for you in year one.</p>
<h2 id="checklist">Checklist for your site visit</h2>
<ul>
<li>Ask which amenities will be ready at handover and which come later.</li>
<li>Ask to see each amenity you care about on the master plan and its distance from your tower.</li>
<li>Ask for maintenance charges, in writing, with a list of what they include.</li>
<li>Ask about booking, timings and any membership fees for the pool, theatre, hall and guest room.</li>
<li>Ask who will operate and staff the facilities and what happens after the first years.</li>
</ul>
<p>The amenity list is indicative and follows the sanctioned plans. Compare it with the <a href="/blog/ceratec-central-park/ceratec-central-park-kharadi-overview/">project overview</a> and the <a href="/blog/buying-guides/how-to-read-a-flat-cost-sheet/">cost sheet guide</a> before you decide.</p>
""" + CTA)

CATS = {
    "project": ("ceratec-central-park", "Project pages", "Price list, home types, RERA details, amenities and overview for Ceratec Central Park Greater Kharadi."),
    "locality": ("locality", "Locality guides", "Living, commute, schools and hospitals around Awhalwadi and Kharadi, Pune."),
    "buying": ("buying-guides", "Buying guides", "Compare home types, understand token booking and read a cost sheet before you buy."),
    "bhk": ("home-types-by-area", "Home types by area", "2, 3 and 4.5 BHK homes at Ceratec Central Park, with prices, carpet areas and EMI examples, for Kharadi, Awhalwadi and Pune."),
}

import pseo  # noqa: E402,F401  (appends the generated home-type pages to GUIDES)
import seo_pages  # noqa: E402,F401  (budget, topic and calculator pages)
import plan_pages  # noqa: E402,F401  (floor-plan and amenity keyword pages)
import blog_schedule  # noqa: E402  (removes guides that are not due yet; see blog_schedule.json)
blog_schedule.apply(__import__("sys").modules[__name__])
