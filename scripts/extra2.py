# -*- coding: utf-8 -*-
"""More guidance for guides that were under 500 words of article text. Facts come only from the developer's launch material
already on the site; the rest is buyer guidance and arithmetic on listed prices (labelled). Merged into EXTRA by extra.py."""

def _ul(items):
    return "<ul>" + "".join(f"<li>{i}</li>" for i in items) + "</ul>"

def _ol(items):
    return "<ol>" + "".join(f"<li>{i}</li>" for i in items) + "</ol>"

E2 = {}

E2["senior-citizen-amenities-at-ceratec-central-park"] = """
<h2 id="daily-routine">Picture a day for an older resident</h2>
<p>A morning walk, a quiet hour of meditation, a visit to the temple and an evening sit-out with neighbours make a simple routine, and the listed amenities match it: the acupressure or foot-massage track, the meditation area, the temple with its sit-out and the senior citizen sit-out areas. Ask for the master plan and trace this routine from the tower you are considering, noting the distance, the steps and any road to cross.</p>
<h2 id="comfort">Comfort details that decide whether it gets used</h2>
""" + _ul(["Seating every few metres on the main paths, with backrests.", "Shade and shelter from the afternoon sun and from rain.", "Lighting along the route after dark and in the early morning.", "Level paths or gentle ramps, not steps, between the tower and the sit-out.", "A bench near the lift lobby so there is a place to rest on the way back."]) + """
<h2 id="family">A household with more than one generation</h2>
<p>If parents or grandparents will live with you, think about the whole home as well as the garden. Check that the lifts are large enough for a wheelchair or a stretcher, that bathrooms have space for a grab rail, and that the entrance has no step. The <a href="/blog/floor-plans/ceratec-central-park-floor-plan-pdf/">floor plans</a> show the layout, and the <a href="/blog/amenity-guides/theme-gardens-and-central-park-kharadi/">theme gardens guide</a> describes the central park these paths connect to.</p>
<h2 id="healthcare">Healthcare close by</h2>
<p>The developer's material does not say what healthcare is on site, so do not assume a clinic. Note the nearest hospital and the route to it, and ask the society how an ambulance reaches the tower at night.</p>"""

E2["swimming-pool-and-jacuzzi-at-ceratec-central-park"] = """
<h2 id="who-uses">Who will use which pool</h2>
<p>The listed family swimming pool, the baby pool with a slide and the jacuzzi serve different people. Parents of toddlers will use the baby pool, older children and adults the family pool, and the jacuzzi is mostly for relaxing after exercise. Ask how the three are separated, because a shallow play pool next to a deep pool needs a clear barrier and a lifeguard.</p>
<h2 id="running">What keeps a pool usable</h2>
""" + _ul(["Daily cleaning and water testing by trained staff.", "A filtration plant that is maintained, not only installed.", "Changing rooms and showers with hot water if the pool is used in winter.", "Clear rules on swim caps, guests and children's supervision.", "A shaded seating area, so parents can watch without standing in the sun."]) + """
<h2 id="cost">The cost of running a pool</h2>
<p>A pool and a jacuzzi use power, water and chemicals every day, and a heated one uses much more. These costs usually come back to residents as maintenance, so ask what the expected monthly charge per sq ft will be and whether heating is included. The <a href="/blog/amenity-guides/clubhouse-gym-and-spa-at-ceratec-central-park/">clubhouse guide</a> explains how other indoor facilities are likely to be funded.</p>
<h2 id="poolside">The poolside party area</h2>
<p>A party area beside a pool is useful for birthdays, but it also brings noise and crowds. Ask whether it can be booked privately, what the booking charge is, and what time events must end, so the people living closest to it are not disturbed.</p>"""

E2["party-lawn-amphitheatre-and-mini-theatre"] = """
<h2 id="plan-event">How a society event usually works</h2>
<p>A festival or birthday needs a space, a booking, some rules and a way to manage the crowd. With a party lawn, a stage, an amphitheatre performing area and a festival celebration area listed, the community has several choices, so ask how they are shared. A simple booking calendar and a written fee list prevent arguments between neighbours.</p>
<h2 id="neighbours">Living close to the party spaces</h2>
<p>Noise carries further at night than most people expect. If you are considering a home facing the lawn or the amphitheatre, visit in the evening to see how far sound travels, and ask what closing time and speaker limits apply. If you plan to host often, being close is a benefit, but if you value quiet, a tower further away may suit you better.</p>
<h2 id="indoor">Indoor options</h2>
""" + _ul(["The multipurpose hall suits meetings, classes and family functions in any weather.", "The mini theatre suits movie nights; ask about seating, screen and sound arrangements.", "Check whether the hall and the theatre are air-conditioned and who pays for it.", "Ask whether there is a catering area or a pantry near the hall."]) + """
<h2 id="safety">Safety at events</h2>
<p>Barbecues and a fireplace need rules on supervision and on where flames are allowed. Ask what fire safety arrangements apply to the barbecue deck and the fireplace, and who is responsible for them. See the <a href="/blog/amenity-guides/lifestyle-deck-leisure-deck-and-play-courts/">deck and courts guide</a> for how these spaces sit on the master plan.</p>"""

E2["kids-play-areas-at-ceratec-central-park"] = """
<h2 id="ages">Different ages need different spaces</h2>
<p>A toddler needs soft surfaces, low equipment and a parent within reach, while an older child wants challenge, other children and a bit of freedom. The listed toddler's play area, children's play area, natural play area, sand pit and hopscotch area cover several stages, and the baby pool with a slide adds water play. Ask which spaces suit your children's ages and how far they are from your door.</p>
<h2 id="safety">Safety questions for any play area</h2>
""" + _ul(["Is the play area separated from roads, the car entrance and parking?", "Is the surface soft enough for falls, and is it drained after rain?", "Can an adult see all of it from one seat?", "Who inspects the equipment, and how are faults reported and fixed?", "Is there shade for the hottest part of the afternoon?"]) + """
<h2 id="daycare-school">Day care and the school</h2>
<p>The developer lists a day care centre and describes a school within the project, but its material does not name the operator or give timings. If this is important to your decision, ask for these in writing, along with the admission rules, and compare them with schools outside the project. The <a href="/blog/amenity-guides/school-and-retail-within-ceratec-central-park/">school and retail guide</a> covers the checks.</p>
<h2 id="community">Friends and routine</h2>
<p>Children usually make friends where other children play, so the play areas can become the heart of the community. Visit at about 5 pm on a weekday to see how a similar society uses its play spaces, and ask the sales team to show you a completed project of the developer where you can see it in use.</p>"""

E2["school-and-retail-within-ceratec-central-park"] = """
<h2 id="school-detail">A school inside the project</h2>
<p>A school on site can save a daily journey, but it raises its own questions. The developer's material does not name the operator, so ask which school it will be, which board it follows, which classes it will start with, and when it will open. A school bay and a marked school playground are listed, which suggests planning for pick-up and drop-off, but ask how traffic is managed at those hours.</p>
<h2 id="retail">The Grand Retail Avenue and the market</h2>
""" + _ul(["Which shops are planned, and are they open at possession or later?", "Will daily needs such as groceries and pharmacy be among the first?", "Is the fruit and vegetable market a regular market or a planned space?", "How are deliveries and parking handled so that retail does not clog the roads?"]) + """
<h2 id="utilities">Water, road and daily infrastructure</h2>
<p>A water treatment plant and a road frontage of 24 metres are listed. A treatment plant can reduce the demand on fresh supply if water is reused, but ask for its capacity and how it is run. A proposed road is not the same as a built one, so ask what stage the road is at and who is responsible for it. These details affect how smoothly daily life runs far more than a long amenity list.</p>
<h2 id="staged">Ask what comes at handover</h2>
<p>In a large development, retail and a school often open in stages. Ask which of these facilities will be ready when the first towers are handed over, and which later, and write the answer down. Read the <a href="/blog/kharadi-flat-guides/ceratec-central-park-possession-date/">possession date guide</a> for how to find the declared timeline.</p>"""

E2["sports-courts-at-ceratec-central-park"] = """
<h2 id="mix">A mix for every age</h2>
<p>The listed courts cover a wide range: basketball, box cricket, football with pavilion seating, pickleball, outdoor badminton, table tennis, a putting green, a rock climbing wall and outdoor board games. Some are for fitness, some for children, and some for older residents. Think about which two or three your household will actually use every week, and ask for those to be shown on the plan.</p>
<h2 id="running">What makes a court usable</h2>
""" + _ul(["Surface suitable for the sport, drained after rain, and repaired when worn.", "Lighting that lets people play in the evening after work.", "Fencing or netting so balls do not reach windows or paths.", "Equipment such as nets, rackets and balls, and who provides them.", "A clear booking system so that a few players do not take every slot."]) + """
<h2 id="neighbours">Noise and neighbours</h2>
<p>Football and cricket are noisy, and the sound of a ball against a wall travels at night. Ask about the closing time, and look at how far the courts sit from the nearest towers on the master plan. If you work from home, a tower away from the courts may suit you better.</p>
<h2 id="coaching">Coaching and events</h2>
<p>Ask whether coaching is available or allowed, and whether the society can run tournaments. A society that organises regular games builds a community faster than one with courts that sit empty. See the <a href="/blog/amenity-guides/jogging-and-cycling-track-kharadi/">jogging and cycling guide</a> for the fitness tracks.</p>"""

E2["jogging-and-cycling-track-kharadi"] = """
<h2 id="morning">Planning a morning routine</h2>
<p>People tend to use a track that is close, safe and pleasant. A jogging track, a cycling track, an open gymnasium and a barefoot walk give a morning routine with variety, and the sky walk and forest walk add scenery. Ask the sales team how long a lap is, so you can work out how many laps make your usual run.</p>
<h2 id="surface">Surface, light and safety</h2>
""" + _ul(["A cushioned surface is kinder to knees than hard paving.", "Lighting along the full route, not just at the entrance.", "Clear marking if cycling and jogging share a path.", "Separation from roads and the entrance, so there is no mix with cars.", "Drinking water points and benches at intervals."]) + """
<h2 id="children">Cycling for children</h2>
<p>If children will learn to cycle, they need a safe, flat space away from cars. Ask whether the cycling track allows beginners, and whether there are rules on age and speed, so younger children are not at risk from faster riders.</p>
<h2 id="wellness">Wellness extras</h2>
<p>The acupressure track and the meditation area are quiet spaces that can complement a run. Check how they are connected to the track and whether they stay open early in the morning. The <a href="/blog/amenity-guides/theme-gardens-and-central-park-kharadi/">theme gardens guide</a> describes the gardens near these routes.</p>"""

E2["theme-gardens-and-central-park-kharadi"] = """
<h2 id="size">What a 2.5 lakh sq ft podium means</h2>
<p>The developer describes a central podium of 2.5 lakh sq ft. As our arithmetic, that is about 23,000 square metres, or a little under six acres of open space raised above the ground. Because it sits above the parking, it can be car-free, which makes it safer for children and older residents, but ask which floors the parking sits on and how you reach the podium from each tower.</p>
<h2 id="gardens">What each garden is for</h2>
""" + _ul(["Flower and fragrant gardens: colour and scent, good for a slow walk.", "Mound garden and palm grove: shaded places that break up the open space.", "Bougainvillea arbor, trellis and pergola: shade for sitting.", "Herbal plantation and Nakshatra garden: for people who like to know the plants.", "Labyrinth garden and music garden: quiet or playful spaces, depending on the design."]) + """
<h2 id="upkeep">Upkeep decides everything</h2>
<p>A garden looks best on a render. After handover, it needs gardeners, water and replanting, which are paid for through maintenance. Ask who will maintain the planting, how many gardeners are planned, and how mature the trees will be when you move in, because small saplings give little shade for years.</p>
<h2 id="monsoon">Monsoon and heat</h2>
<p>Ask how the podium is drained in heavy rain, and how much shade there is in summer. A visit during the monsoon and in the afternoon sun tells you more than a brochure. The <a href="/blog/amenity-guides/lifestyle-deck-leisure-deck-and-play-courts/">deck and courts guide</a> shows where the gardens sit in the plan.</p>"""

E2["clubhouse-gym-and-spa-at-ceratec-central-park"] = """
<h2 id="seven">Seven clubhouses: why it matters</h2>
<p>The developer describes seven grand clubhouses. That suggests several smaller clubhouses spread through the project rather than one large building, which can mean a shorter walk, but also that facilities may be split between them. Ask for a list showing what each clubhouse contains, and which one your tower belongs to, so you do not buy expecting a gym next door and find it three towers away.</p>
<h2 id="uses">Which facility suits which person</h2>
""" + _ul(["Gym and the yoga, Zumba and dance studio: daily fitness.", "Spa and massage room, parlour and saloon: services that are usually paid.", "Library and study area, working cubicles: quiet space for reading or work.", "Mini theatre and table tennis: leisure for families and friends.", "Guest room: for relatives who stay a few nights; check the booking charge.", "Day care centre: for children, with timings and staff to be confirmed."]) + """
<h2 id="costs">Who pays for the upkeep</h2>
<p>Indoor facilities need air-conditioning, staff and equipment. Ask which are free for residents, which are paid per use, and how much maintenance the clubhouses add per sq ft. A long list of facilities has value only if you will use them, so compare the list with your habits.</p>
<h2 id="work-from-home">If you work from home</h2>
<p>The working cubicles and the library can be a useful second workplace. Ask about internet connectivity, booking rules and hours, and see the <a href="/blog/kharadi-flat-guides/flats-for-it-professionals-in-kharadi/">IT professionals guide</a> for budgeting.</p>"""

E2["lifestyle-deck-leisure-deck-and-play-courts"] = """
<h2 id="which-cluster">Which cluster will you use most</h2>
<p>Think about your week. The Lifestyle Deck suits people who want a daily walk, run, ride or meditation, the Leisure Deck suits swimming, gatherings and evenings out, and the Play Courts suit sport and children. Find the cluster you expect to use most, and ask whether your tower is close to it.</p>
<h2 id="distance">Distance from your tower</h2>
<p>The three clusters are around a central podium, so every tower is closer to one than to the others. A tower near the Play Courts hears more sport, and one near the Leisure Deck sees more events. Neither is better or worse, but they suit different households, so match the tower to the way you live.</p>
<h2 id="questions">Questions to ask</h2>
""" + _ul(["Are the three clusters built together, or in phases?", "Is access to each one free for all residents, or are some paid?", "How are children kept away from the water and the courts without supervision?", "Where will visitors' vehicles park, so that cars do not enter the podium?"]) + """
<h2 id="read-plan">Reading the master plan</h2>
<p>Ask for the numbered master plan, find your tower, and measure the walk to the cluster you care about. Compare it with the amenity pages for the <a href="/blog/amenity-guides/swimming-pool-and-jacuzzi-at-ceratec-central-park/">pool</a>, the <a href="/blog/amenity-guides/sports-courts-at-ceratec-central-park/">sports courts</a> and the <a href="/blog/amenity-guides/jogging-and-cycling-track-kharadi/">tracks</a>.</p>"""

E2["ceratec-central-park-floor-plan-pdf"] = """
<h2 id="what-pdf">What you should expect in an official plan</h2>
<p>An official plan carries the project name, the unit type, the north arrow, the room dimensions and the area table. It may also show the tower and floor it applies to. If the drawing you are given lacks any of these, ask for a complete one, and keep the PDF with the date you received it so you can compare it with later versions.</p>
<h2 id="which-plan">Matching a plan to a home type</h2>
<p>The plans here span the 717 sq ft and 787 sq ft 2 BHK, the 884 sq ft 2 BHK Garden, the 858 sq ft home, the 997 and 1,056 sq ft 3 BHK, the 1,219 sq ft 3 BHK Garden and two duplex plans. Pick the type you are considering and then compare it with a neighbouring size to see what the extra area buys. The <a href="/blog/floor-plans/flat-carpet-vs-balcony-area-ceratec-floor-plans/">carpet and balcony guide</a> explains the area table printed on each drawing.</p>
<h2 id="checks">Checks before you rely on a plan</h2>
""" + _ul(["Does the area on the plan match the area on the cost sheet for your unit?", "Which tower and which floors have this plan?", "Is the plan mirrored in the neighbouring wing, so rooms sit on the opposite side?", "Which direction does the living room or balcony face?", "Where are the shafts, columns and the enclosed dry balcony?"]) + """
<h2 id="save-plan">Keep the plan with your papers</h2>
<p>When you decide, attach the plan of your exact unit to the booking papers and the agreement, so there is no doubt later about the layout you paid for.</p>"""

E2["total-flat-cost-calculator"] = """
<h2 id="steps">How to use it step by step</h2>
""" + _ol(["Get the cost sheet for the exact unit in writing.", "Type each line into its own field and leave blank any line that does not apply.", "Enter the carpet area so that the per sq ft figure uses carpet area.", "Compare the total with your budget and with the loan you can raise."]) + """
<h2 id="why-total">Why the total beats the headline rate</h2>
<p>A lower base rate can hide higher parking, club or deposit charges, while a higher rate may include them. Adding every line gives a total payable that you can compare between projects, and dividing it by carpet area gives a figure that is easier to compare than a rate quoted on a larger area.</p>
<h2 id="after-possession">Costs after possession</h2>
<p>The calculator covers payments to the developer and the government. Plan separately for interiors, moving, furniture and monthly maintenance, and remember processing fees if you take a loan.</p>
<h2 id="record">Keep a record</h2>
<p>Take a screenshot with the date and keep it with your cost sheet. If a figure changes later you can see which line moved. Next, use the <a href="/blog/calculators/home-loan-emi-calculator/">EMI calculator</a>.</p>"""

E2["new-launch-flats-in-kharadi"] = """
<h2 id="offers">Reading the launch offers</h2>
<p>The table shows two token options with benefits that add up to ₹3.5 lakh for the Gold Token and ₹4.5 lakh for the Platinum Token. Terms and conditions apply, so ask what each benefit is, when it is applied and whether it reduces the price or comes as a credit. Ask also what happens to the token if you cancel, and get the answer in writing.</p>
<h2 id="compare">Compare the offer, not just the discount</h2>
<p>A large benefit on a high price may cost more than a small one on a lower price. Compare the final total payable for the same carpet area across the projects you are considering, and include the benefits only once they are confirmed in writing.</p>
<h2 id="timing">The cost of waiting and of rushing</h2>
<p>Waiting can mean losing a launch offer, and rushing can mean paying before you have read the agreement. Take the time to verify the registration, ask a property lawyer to review the draft agreement and check your finance before you pay beyond the token. A day or two spent checking is cheap compared with a mistake.</p>
<h2 id="next">Next steps</h2>
<p>Read the <a href="/blog/kharadi-flat-guides/ceratec-central-park-site-visit-guide/">site visit guide</a>, the <a href="/blog/kharadi-flat-guides/ceratec-central-park-possession-date/">possession date guide</a> and the <a href="/blog/calculators/home-loan-emi-calculator/">EMI calculator</a>.</p>"""

E2["first-home-2-bhk-in-kharadi"] = """
<h2 id="plan-money">Plan the money in layers</h2>
<p>As the figures above show, the lowest 2 BHK price needs about ₹15.8 lakh as a 20% down payment, with an EMI of about ₹56,855 at 9% over 20 years. Add to that the stamp duty, registration, GST where applicable, parking and a maintenance deposit, which are separate, and keep a reserve for moving and furnishing. Many first-time buyers forget that the EMI is not the only monthly cost.</p>
<h2 id="space">What you get for the area</h2>
<p>A 717 sq ft carpet area suits a couple or a small family, and the 787 sq ft plan adds room. The 2 BHK Garden plans, from 805 sq ft, add outdoor space. Compare the plans on the <a href="/blog/floor-plans/2-bhk-floor-plan-kharadi/">2 BHK floor plan page</a> and think about where your furniture will go.</p>
<h2 id="mistakes">Common first-time mistakes</h2>
""" + _ul(["Choosing the home before checking loan eligibility.", "Comparing on a rate per sq ft of a larger area rather than carpet area.", "Paying a token without written refund terms.", "Forgetting costs after possession, such as interiors and maintenance.", "Not reading the agreement before signing."]) + """
<h2 id="checks">Before you commit</h2>
<p>Follow the <a href="/blog/kharadi-flat-guides/home-loan-checklist-for-new-flat/">loan checklist</a>, verify the project on the RERA website and visit twice.</p>"""

E2["home-loan-checklist-for-new-flat"] = """
<h2 id="sequence">A sensible sequence</h2>
""" + _ol(["Check your credit score and clear any overdue dues.", "Ask two or three banks for in-principle eligibility.", "Choose the home and confirm that the project is approved by your bank.", "Pay the token only after you have the cost sheet and refund terms.", "Sign the agreement after a lawyer has read it, then submit the loan papers.", "Track each disbursement against the construction stage."]) + """
<h2 id="mistakes">Common mistakes</h2>
""" + _ul(["Taking the maximum loan offered rather than what you can service comfortably.", "Ignoring the processing fee and prepayment terms when comparing rates.", "Forgetting that rent and EMI may overlap if possession is delayed.", "Not reading the sanction letter before accepting it."]) + """
<h2 id="after">After the loan is sanctioned</h2>
<p>Keep copies of every sanction letter, receipt and statement. Set a reminder for the date the full EMI starts, and test your numbers on the <a href="/blog/calculators/home-loan-emi-calculator/">EMI calculator</a>.</p>"""

E2["ceratec-central-park-location-map"] = """
<h2 id="route-test">A simple route test</h2>
<p>Pick the three places you will go most often, such as your workplace, a school or hospital, and a market. Open each on the map from the project, set the departure time you would really leave, and note the journey time on a weekday morning, a weekday evening and a weekend. Do it again on the day you visit, because a route that looks short on a map can be slow at peak time.</p>
<h2 id="landmarks">Landmarks named for the project</h2>
<p>The listing names EON IT Park, World Trade Center Pune, Gera Commerzone, Wagholi, Pune International Airport and Awhalwadi Road. Save them as a list on your map so you can compare the times to each on the same day, and add your own workplace and your children's school.</p>
<h2 id="walk">Walk the area</h2>
""" + _ul(["Walk from the access road to the nearest shop and bus stop.", "Note street lighting, footpaths and crossings.", "Look at what is being built on neighbouring plots.", "Stand at the nearest junction at rush hour and watch the traffic."]) + """
<h2 id="residents">Ask nearby residents</h2>
<p>People who already live nearby can tell you about water supply, power cuts, flooding in the monsoon and noise. Their answers are worth more than any map.</p>"""

E2["flats-near-pune-airport-kharadi"] = """
<h2 id="schedules">Match the home to your travel pattern</h2>
<p>A frequent flyer cares about two journeys: the early-morning departure and the late-night return. Test both, because the same road can take twice as long at 8 am as at 4 am. If you travel with family, test with luggage and children, and note the parking and drop-off arrangements at the airport.</p>
<h2 id="aircraft-noise">Think about the other side of the airport</h2>
<p>Living near an airport also means checking whether flights affect the home. The project is not stated to lie on a flight path, and we do not claim it is or is not, so visit at different hours and ask residents of nearby buildings about noise.</p>
<h2 id="beyond">Beyond the airport</h2>
<p>An airport is one factor among several. Your office, your children's school, a hospital and your family also matter, so build a list with each place and its travel time. Read the <a href="/blog/kharadi-flat-guides/ceratec-central-park-location-map/">location map guide</a> for a method.</p>
<h2 id="budget">Budget</h2>
<p>With homes from ₹78.99 lakh to ₹2.29 crore, set your limit as a total payable and test it on the <a href="/blog/calculators/home-loan-emi-calculator/">EMI calculator</a>.</p>"""

E2["ceratec-central-park-possession-date"] = """
<h2 id="tower-wise">Tower-wise dates</h2>
<p>In a development with several towers, completion usually comes tower by tower. Ask for the declared date for the tower you are considering, and ask which amenities and which clubhouses will be ready at that time. A date for the first tower does not tell you when yours will be ready.</p>
<h2 id="request">What to request in writing</h2>
""" + _ul(["The declared possession date and any extension recorded.", "The compensation clause for delay in the agreement.", "The expected date of the occupation certificate.", "The amenities and facilities that will be ready at handover."]) + """
<h2 id="buffer">Plan a buffer</h2>
<p>Plan your finances as if possession could be later than declared. Keep rent money for extra months, avoid ending your lease too early, and remember that a pre-EMI interest is payable while the loan is being disbursed. The <a href="/blog/kharadi-flat-guides/home-loan-checklist-for-new-flat/">loan checklist</a> explains how disbursement works.</p>"""

E2["premium-flats-in-kharadi-pune"] = """
<h2 id="meaning">What premium can mean</h2>
<p>Premium can mean a larger carpet area, a higher floor, a garden or terrace, or a better view. The table shows that the Garden variants carry a higher rate per sq ft of carpet than the plain types, which is expected because the price also buys outdoor space. Decide what you are paying for before you compare.</p>
<h2 id="value">Check the value of the extra</h2>
""" + _ul(["Ask what the Garden or Smart variant adds, in writing.", "Compare the carpet area, not the headline area, between variants.", "Ask whether the garden or terrace is private and who maintains it.", "Check the floor, the direction and the view of the specific unit, not only the type."]) + """
<h2 id="duplex">The 4.5 BHK duplex</h2>
<p>The duplex has two levels and runs from 1,344 to 1,850 sq ft of carpet area. It suits a large family that wants privacy, but think about the staircase for older residents and small children. See the <a href="/blog/floor-plans/4-5-bhk-duplex-floor-plan-kharadi/">duplex floor plan guide</a> for the layout.</p>
<h2 id="budget">Budget for the total</h2>
<p>At this end of the range, the charges on top of the price are larger in rupees. Ask for a full cost sheet with every line and compare the total per sq ft of carpet area.</p>"""

E2["ceratec-central-park-reviews-is-it-worth-buying"] = """
<h2 id="scorecard">Make a simple scorecard</h2>
<p>Score each project on the same points: a verifiable RERA registration, the total cost per sq ft of carpet area, the location for your commute, the amenities ready at handover, the developer's record and the clarity of the agreement. Give each a score from 1 to 5 and add them up, adjusting the weights to your own priorities.</p>
<h2 id="where">Where to look for information</h2>
""" + _ul(["The MahaRERA website for registration, updates and complaints.", "Completed projects by Ceratec Group, visited in person.", "Residents of nearby buildings and independent local brokers.", "Court and consumer forum records, which a lawyer can search for you."]) + """
<h2 id="no-verdict">We do not give a verdict</h2>
<p>Whether a project is worth buying depends on your budget, your timeline and your risk appetite, so we do not claim to know. The <a href="/blog/kharadi-flat-guides/ceratec-central-park-possession-date/">possession date guide</a> and the <a href="/blog/kharadi-flat-guides/ceratec-central-park-site-visit-guide/">site visit guide</a> help you form your own view.</p>"""

E2["ceratec-central-park-site-visit-guide"] = """
<h2 id="questions">Ten questions to take with you</h2>
""" + _ol(["What is the total payable for my unit, line by line?", "What is the declared possession date for my tower?", "Which amenities are ready at handover?", "How many parking spaces are included?", "What are the maintenance charges and what do they cover?", "What are the payment stages and their triggers?", "Can I see the draft agreement today?", "What happens if I cancel after the token?", "Who will maintain the buildings after handover?", "Can you put the key promises in writing?"]) + """
<h2 id="second-visit">Why a second visit helps</h2>
<p>A first visit is often guided and short. A second visit at a different hour shows traffic, noise and light as you would live with them. Walk to the nearest bus stop or shop and stand at a nearby junction at rush hour.</p>
<h2 id="bring-family">Bring the people who will live there</h2>
<p>Parents, partners and older children notice different things. Ask each person to list two things they like and two they would change, and compare the lists on the way home.</p>"""

E2["invest-in-kharadi-flat-checklist"] = """
<h2 id="costs">The costs that reduce a return</h2>
<p>Any return is the rent or resale value minus the costs of owning the flat. Those costs include the interest on the loan, maintenance, property tax, vacancy months and repairs. Add them up before you assume a yield, and use the EMI calculator to see the interest cost on the part you borrow.</p>
<h2 id="renting">Questions for local agents</h2>
""" + _ul(["What do comparable 2 BHK and 3 BHK homes rent for in the area?", "How many weeks do they usually stay empty between tenants?", "What kind of tenant looks for homes in Kharadi, and what do they value?", "How have similar flats sold on resale, and how long did the sale take?"]) + """
<h2 id="delivery">Delivery risk</h2>
<p>An under-construction flat earns nothing until possession, and a delay extends the wait while the loan interest continues. Check the declared date and the developer's record, and plan for a delay. The <a href="/blog/kharadi-flat-guides/ceratec-central-park-possession-date/">possession date guide</a> shows how.</p>
<h2 id="no-promise">No promises</h2>
<p>We do not promise returns, and nor should anybody else. Rent and resale prices can rise or fall. Buy a home that you would be comfortable owning even if the return is lower than you hope.</p>"""

E2["family-3-bhk-in-kharadi"] = """
<h2 id="rooms">What a family needs from the plan</h2>
<p>A family usually wants a bedroom for the parents, one for each child or for the grandparents, a living area where everyone can sit together, and a kitchen with storage. Compare the plans on the <a href="/blog/floor-plans/3-bhk-floor-plan-kharadi/">3 BHK floor plan page</a> for these, and place your furniture on the drawing at scale.</p>
<h2 id="variants">Choosing among the four variants</h2>
""" + _ul(["Compare the carpet areas: 858 sq ft for the Smart, 997 to 1,056 for the 3 BHK, 1,041 for the Smart Garden and 1,159 to 1,219 for the Garden.", "Ask what the Smart, Garden and Smart Garden labels add, in writing.", "Look at bedroom sizes and storage, not only the total.", "Check the direction and light of the living room and the bedrooms."]) + """
<h2 id="school">Schools and daily routine</h2>
<p>For a family the school run is a big part of the day. Check the route to your children's school at the hour you would leave, and read the <a href="/blog/amenity-guides/school-and-retail-within-ceratec-central-park/">school guide</a> for the project's own school plans.</p>
<h2 id="budget">The monthly picture</h2>
<p>Test the EMI for the type you want on the <a href="/blog/calculators/home-loan-emi-calculator/">EMI calculator</a>, and keep a reserve for maintenance, school fees and the unexpected.</p>"""

E2["flats-for-it-professionals-in-kharadi"] = """
<h2 id="hybrid">Space for hybrid work</h2>
<p>If you work from home two or three days a week, you need a quiet corner, a reliable connection and a door to close. In a 2 BHK, the second bedroom can double as a study, while a 3 BHK gives a dedicated room. The clubhouse lists working cubicles and a library, which can offer a change of scene.</p>
<h2 id="commute">Test the commute</h2>
<p>The listing names EON IT Park, World Trade Center Pune and Gera Commerzone among nearby workplaces. Open the live map at your usual leaving time and note the minutes on three different days. Include the return journey, which is often slower.</p>
<h2 id="finance">Finance for two incomes</h2>
""" + _ul(["A joint loan with a co-applicant can raise eligibility.", "Check how the bank treats variable pay and bonuses.", "Keep a reserve for a gap in income, which is more common in some roles.", "Do not rely on a future raise to afford the EMI."]) + """
<h2 id="it-related">Related guides</h2>
<p>See the <a href="/blog/kharadi-flat-guides/flats-near-gera-commerzone-kharadi/">Gera Commerzone guide</a> and the <a href="/blog/kharadi-flat-guides/first-home-2-bhk-in-kharadi/">first home guide</a>.</p>"""

E2["carpet-area-vs-built-up-area-vs-super-built-up"] = """
<h2 id="method">A quick comparison method</h2>
<p>Take two offers and divide each total payable by the carpet area on the agreement. The lower figure gives more usable space for the money. Do not compare using the super built-up area, because its share of common areas varies between projects. On the Ceratec plans, the printed total area also includes the balcony and, on some plans, part of a terrace, as explained in the <a href="/blog/floor-plans/flat-carpet-vs-balcony-area-ceratec-floor-plans/">carpet and balcony guide</a>.</p>
<h2 id="rera-carpet">The RERA carpet area</h2>
<p>RERA defines carpet area as the net usable floor area, so a registered project should state the carpet area for each unit. Ask for the figure in the agreement and compare it with the brochure. If they differ, ask which one is final.</p>
<h2 id="questions">Questions to ask the sales team</h2>
""" + _ul(["Which area does the quoted rate per sq ft use?", "Is the balcony included in the carpet area on the plan?", "Is there a terrace, and how is it counted?", "Does the area on the agreement match the area on the plan?"])

E2["ceratec-central-park-brochure"] = """
<h2 id="order">Read the brochure in this order</h2>
""" + _ol(["The disclaimer, to see what the developer does not promise.", "The area table, to see which areas are carpet and which are larger.", "The amenity list, to see which are marked as later phases.", "The specifications, to see brand names or only categories.", "The RERA number, which you should verify on the official site."]) + """
<h2 id="vs-agreement">Brochure versus agreement</h2>
<p>A brochure is marketing material. The agreement for sale is the document that binds both sides, so every figure you care about, such as area, parking, amenities and possession, should appear in it. Compare the two line by line before you sign.</p>
<h2 id="save">Keep a dated copy</h2>
<p>Save the version you received and note the date. If a later version changes a number you can ask why. Read the <a href="/blog/floor-plans/ceratec-central-park-floor-plan-pdf/">floor plans</a> alongside it.</p>"""

E2["flat-carpet-vs-balcony-area-ceratec-floor-plans"] = """
<h2 id="example">A worked example</h2>
<p>Take the 717 sq ft 2 BHK. The plan shows a flat carpet of 60.63 sq m and an open balcony of 5.95 sq m, which add up to 66.58 sq m. The headline figure includes the balcony, so the area inside the walls is a little less than it suggests. For the 884 sq ft 2 BHK Garden the plan also lists a terrace of 8.95 sq m, counted at 33%.</p>
<h2 id="compare">How to compare with another project</h2>
<p>Ask the other project for its flat carpet area and whether its balcony and terrace are included in the headline figure. Then compare flat carpet to flat carpet and divide each total payable by it. This is the fairest comparison, because it counts only the area inside the walls.</p>
<h2 id="plan-pages">See each plan</h2>
<p>Open the plan pages for the <a href="/blog/floor-plans/2-bhk-floor-plan-kharadi/">2 BHK</a> and the <a href="/blog/floor-plans/3-bhk-floor-plan-kharadi/">3 BHK</a> and the duplex for the layout.</p>"""

E2["home-loan-emi-calculator"] = """
<h2 id="example">A worked example</h2>
<p>As our own illustration, take a loan of ₹80 lakh at 9% a year for 20 years. The monthly rate is 0.75% and there are 240 instalments, which gives an EMI of about ₹71,980, a total repayment of about ₹1.73 crore and about ₹93 lakh of interest. This is an illustration, not an offer.</p>
<h2 id="tenure">What tenure does</h2>
<p>A longer tenure lowers the EMI and raises the total interest. Try 15, 20 and 25 years and find where the EMI is comfortable without making the total too large. Ask whether your bank charges for part prepayment.</p>
<h2 id="rate">What a rate change does</h2>
<p>On a floating-rate loan the rate can move. Test the EMI at a rate one or two points higher than today's and check that you can still pay it. If you cannot, borrow less or pay more upfront.</p>
<h2 id="beyond">Beyond the EMI</h2>
<p>Maintenance, parking and utilities come on top of the EMI. Read the <a href="/blog/kharadi-flat-guides/home-loan-checklist-for-new-flat/">home loan checklist</a> and the <a href="/blog/calculators/total-flat-cost-calculator/">total cost calculator</a>.</p>"""

E2["flats-near-gera-commerzone-kharadi"] = """
<h2 id="shared-commute">If two people commute</h2>
<p>Many households have two workplaces. Plot both on the map and test each at its own hour, then decide which commute you are willing to lengthen. A home that is ideal for one workplace and difficult for the other may not suit the household.</p>
<h2 id="employer">Questions for your employer</h2>
""" + _ul(["Does the company run a shuttle, and does it pass nearby?", "How many days a week must you be in the office?", "Is the office likely to move?"]) + """
<h2 id="next">Next steps</h2>
<p>Read the <a href="/blog/kharadi-flat-guides/ceratec-central-park-location-map/">location map guide</a> and the <a href="/blog/kharadi-flat-guides/flats-for-it-professionals-in-kharadi/">IT professionals guide</a>.</p>"""

# Floor-plan and size pages (about 440 to 470 words): a short plan-reading note each
_PLAN_NOTE = {
 "2-bhk-floor-plan-kharadi": ("2 BHK", "Compare the 717 sq ft and 787 sq ft plans: the larger one adds balcony space, as the plan table shows (5.95 and 8.97 sq m). Decide which extra area you would really use, such as a larger living room or a bigger balcony."),
 "3-bhk-floor-plan-kharadi": ("3 BHK", "Compare the 858 sq ft, 997 sq ft, 1,056 sq ft and 1,219 sq ft plans side by side, and see how the extra area is shared between bedrooms, the living room and the outdoor space."),
 "4-5-bhk-duplex-floor-plan-kharadi": ("4.5 BHK duplex", "A duplex has two levels, so check where the staircase sits, which rooms are on which level, and how the family would use the lower and upper floors day to day."),
 "717-sq-ft-flat-in-kharadi": ("717 sq ft 2 BHK", "The plan lists a flat carpet of 60.63 sq m and an open balcony of 5.95 sq m. Measure your own living room and compare it with the room sizes on the plan before you decide."),
 "787-sq-ft-flat-in-kharadi": ("787 sq ft 2 BHK", "The plan lists a flat carpet of 64.19 sq m and an open balcony of 8.97 sq m. The balcony is larger than in the 717 sq ft plan, so think about whether you would use it as a sitting space."),
 "858-sq-ft-flat-floor-plan-kharadi": ("858 sq ft home", "The plan lists a flat carpet of 73.87 sq m and an open balcony of 5.88 sq m. Ask the sales team which home type and price this plan belongs to, and where the home sits on the price list."),
 "884-sq-ft-flat-in-kharadi": ("884 sq ft 2 BHK Garden", "The plan lists a flat carpet of 64.19 sq m, an open balcony of 8.97 sq m and a terrace of 8.95 sq m. Ask whether the terrace is private and who maintains the planting."),
 "997-sq-ft-flat-in-kharadi": ("997 sq ft 3 BHK", "The plan lists a flat carpet of 82.45 sq m and an open balcony of 10.18 sq m. Check the bedroom sizes and where the storage is, since a family will use these every day."),
 "1056-sq-ft-flat-in-kharadi": ("1,056 sq ft 3 BHK", "The plan lists a flat carpet of 87.71 sq m and an open balcony of 10.42 sq m. Compare it with the 997 sq ft plan to see what the extra area gives you."),
 "1219-sq-ft-flat-in-kharadi": ("1,219 sq ft 3 BHK Garden", "The plan lists a flat carpet of 87.27 sq m, an open balcony of 10.42 sq m and a terrace of 15.1 sq m. Think about how you would use the terrace, and who would maintain it."),
 "1358-sq-ft-duplex-in-kharadi": ("1,358 sq ft duplex", "The plan lists a flat carpet of 114.46 sq m and an open balcony of 11.74 sq m over two levels. Check the staircase position and whether the bedrooms are on one level."),
 "1850-sq-ft-duplex-in-kharadi": ("1,850 sq ft duplex", "The plan lists a flat carpet of 158.38 sq m and an open balcony of 13.46 sq m over two levels. For a large home, ask about the lift access and the servicing of both levels."),
}
for _s, (_t, _n) in _PLAN_NOTE.items():
    E2[_s] = """
<h2 id="plan-note">A note on the """ + _t + """ plan</h2>
<p>""" + _n + """ Take the plan with you on a visit and stand in the sales gallery or on site to picture the rooms. If something is unclear, ask for the unit's plan with its flat number, and keep a copy with your booking papers.</p>
<h2 id="plan-checks">Three things to check</h2>
""" + _ul(["That the area on the plan matches the area on the cost sheet for your unit.", "Which tower and floors have this plan, and whether it is mirrored in the next wing.", "Where the columns, shafts and the enclosed dry balcony sit."])


# ---- top-ups for pages still short of 500 words
_TOP = {
"home-loan-checklist-for-new-flat": "Before you accept a sanction, read the letter for the interest rate, whether it is fixed or floating, the processing fee, the tenure, and the charges for prepayment and foreclosure. Ask the bank how a rate change is passed on, whether to you through a higher EMI or a longer tenure. Compare at least three offers on the same loan amount and tenure, and write down the all-in cost, not only the headline rate. If you are a joint applicant, check how the loan affects each person's tax position with a qualified adviser. Keep the original documents safe and make digital copies, because you will need them again at registration and at possession.",
"ceratec-central-park-possession-date": "Until a date is confirmed on this site, treat any figure you hear in conversation as unverified. If a salesperson gives you a month, ask them to show where it is written, such as the RERA page or the draft agreement. If the answer is only verbal, note it with the date and the name, and ask for it in writing. A project that is open about its declared date, and about how the date was extended if it was, is easier to trust than one that avoids the question. Compare the declared date with the stage of construction you see on site.",
"total-flat-cost-calculator": "A worked habit helps. After you fill in the calculator, change one line at a time and watch the total, for example by removing parking or adding a floor-rise premium, to see how much each line matters. If the total per sq ft of carpet area changes a lot when one line moves, that line is worth negotiating or at least understanding. Share the result with the person who will co-sign the loan, so you both see the same numbers before you commit to a booking. If the figures change between two conversations with the sales team, ask them to explain the difference and to give you the latest sheet with a date on it.",
"ceratec-central-park-reviews-is-it-worth-buying": "Because this is a new launch, the evidence you can gather today is about the developer and the paperwork rather than about living in the building. Look at the developer's earlier projects for how they are maintained years after handover, whether the amenities promised were built and whether the society runs smoothly. Check news and consumer forums for complaints, and ask a lawyer to search court records if you want certainty. Reviews posted online should be read with care, since some are written by people paid to promote a project.",
"first-home-2-bhk-in-kharadi": "Plan for the transition too. If you currently rent, count the months of rent you will pay during construction on top of the EMI, because that overlap is the largest hidden cost for many first-time buyers. Ask what the payment schedule is and when the first EMI starts, and build a buffer into your plan. A smaller down payment may feel easier today but raises the loan, so test the figures on the EMI calculator before you decide.",
"new-launch-flats-in-kharadi": "Remember that launch offers are a marketing tool, so they have an end date. Ask what the last date is, what the booking amount is adjusted against and whether the offer can be combined with a bank scheme. A genuine offer will be written on a document you can keep, with terms and conditions you can read, and not only on a screen.",
"flats-near-pune-airport-kharadi": "Do the test run yourself before booking. Drive the route to the airport on a weekday evening and an early morning, and note the time and any bottlenecks. Check how you would travel if you did not have your own vehicle, such as a cab or a bus, and what it would cost. Ask residents of nearby societies whether the airport run is easier or harder than it looks on the map.",
"ceratec-central-park-brochure": "When you receive the brochure, check its date and version, and ask if the details have changed since it was printed. A brochure printed before final approvals can show a layout that later changes. Compare the unit plan in the brochure with the plan attached to the agreement, and ask the sales team to confirm in writing that they match. Keep the brochure with your booking receipt.",
"ceratec-central-park-site-visit-guide": "On the day, take photographs of the model flat, the sales gallery boards and the site, with the date, so you can compare them later with what is built. Ask the sales representative for a business card or a name, and note who told you what. If you are shown a plan or price on a screen, ask for a printout or a message with the same figures. After the visit, compare the information you collected with the cost sheet and the RERA page before you decide anything.",
"ceratec-central-park-floor-plan-pdf": "A plan is a drawing of intent, so the home you receive may differ slightly in finish and in minor dimensions. Ask what tolerance the agreement allows, and what happens if the carpet area delivered is less than the one stated. RERA provides for a remedy when the area differs, so know your rights and keep the plan with the agreement.",
"jogging-and-cycling-track-kharadi": "On a visit, walk the route that a morning runner would take from your tower, and time it. Look for gaps, steps or road crossings that break the route, and see whether lighting and drinking water are in place. If the tracks are not yet built, ask for the drawings and the date on which they will be ready, and put the answer in writing.",
"ceratec-central-park-location-map": "Save your tests in a note with the date, the time and the minutes. After a few trips you will have a realistic picture, and you can compare it with another project on the same basis. If you find that the commute is longer than you expected at your hours, treat that as a real cost and weigh it against the price and the amenities.",
"flats-for-it-professionals-in-kharadi": "A job change is common in this field, so consider whether the home still works if your workplace moves. Kharadi has several parks, and a home that is convenient to many of them gives you more options. Keep an emergency fund of several months of EMI and expenses, because a gap between jobs is easier to handle with a reserve.",
"invest-in-kharadi-flat-checklist": "Write your assumptions down, and test them against a bad case: a longer vacancy, a lower rent, and a delay in possession. If the investment still makes sense under those assumptions, you are less exposed. If it only works in a good case, think again, or buy a smaller home that you could live in yourself if you had to.",
"party-lawn-amphitheatre-and-mini-theatre": "Ask whether the society will form committees to manage events, and how fees are decided. A transparent system with a published calendar prevents conflict. Also ask about permission for loudspeakers and for guests, and how visitors are admitted, since a busy event brings many people through the gate.",
"swimming-pool-and-jacuzzi-at-ceratec-central-park": "On a site visit, ask to see the pool area on the plan and, if it is built, in person. Look at the depth markings, the railings, the shade and the changing rooms. If it is not built yet, ask what stage it is at, and whether a similar pool of the developer's is available to see in another project.",
"premium-flats-in-kharadi-pune": "Premium buyers often care about resale and rental. Ask local agents how larger homes sell in Kharadi, how long they take and who buys them. A home that is hard to sell is harder to exit, so check the demand for the type you choose, and avoid assuming that a higher price means a higher resale value.",
"sports-courts-at-ceratec-central-park": "If sport matters to you, ask to see the court dimensions and the surface, since a box cricket ground that is too small is of limited use. Ask who is responsible for repairing the courts and replacing nets, and whether residents can propose new sports through the society after possession.",
"carpet-area-vs-built-up-area-vs-super-built-up": "Keep a simple record for every project you consider: the carpet area on the plan, the total payable and the total per sq ft of carpet area. After you have three or four rows, the comparison becomes clear. If a salesperson quotes only a rate on a larger area, ask for the carpet-area figure, and be wary if it is hard to get.",
"family-3-bhk-in-kharadi": "Children's needs change quickly, so imagine the home in five years. A study desk, a bed for a visiting relative, and a space for a hobby will all need room. Look at where the wardrobes can go in each bedroom, and whether there is a place to dry clothes and store luggage, because storage often decides how comfortable a home feels.",
"senior-citizen-amenities-at-ceratec-central-park": "Ask the society, once formed, to set up a committee for senior residents, who can suggest improvements such as more seating and better lighting. A community that listens to older residents tends to look after everyone better.",
"clubhouse-gym-and-spa-at-ceratec-central-park": "Check whether the gym and studio will have trainers and classes, and who pays. A well-run clubhouse with a few trained staff is more useful than a large one that is unstaffed. Ask what happens if the number of residents grows, and whether the facilities are likely to be crowded at peak hours.",
"kids-play-areas-at-ceratec-central-park": "Visit a play area of the developer's earlier project, if there is one, at about 5 pm to see how it is used and maintained. The condition of equipment after a few years tells you more than a render of a new one.",
"flat-carpet-vs-balcony-area-ceratec-floor-plans": "Use the table as a checklist when you read your own unit's plan. Note the three numbers, the flat carpet, the open balcony and any terrace, and check that the total matches the headline area quoted to you. If it does not, ask for an explanation before you pay.",
}
for _k, _v in _TOP.items():
    if _v:
        E2[_k] = E2.get(_k, "") + "\n<h2 id=\"more-to-know\">More to know</h2>\n<p>" + _v + "</p>"
