# English content pages for satallitetracker.com — website of OrbitGrid: Satellite Tracker (Android, com.asilarslan.orbitgrid).
# Schema and accuracy rules: content/PAGES_SPEC.md. Approximate numbers only; no invented ratings, downloads or prices.

PAGES = []

PAGES.append(dict(
    key="iss", kind="k1", lang="en", path="/satellites/iss/",
    title="ISS Tracker Live: Where Is the Space Station Now?",
    desc="Track the International Space Station live: its orbit, speed and altitude, when it passes over you, and how to see the ISS with the naked eye tonight.",
    h1="ISS tracker: follow the International Space Station live",
    intro="The International Space Station circles Earth about every 92 minutes at roughly 420 km up, and it is the brightest satellite you can see. Here is how its orbit works and how to catch it passing over you.",
    facts=[("Orbit", "LEO, about 400-420 km"), ("Period", "about 92-93 min"), ("Speed", "about 7.66 km/s (27,600 km/h)"),
           ("Inclination", "51.6°"), ("Launched", "1998 (first module, Zarya)"), ("Operators", "NASA, Roscosmos, ESA, JAXA, CSA")],
    shot="1_live",
    body="""<h2>What the ISS is</h2>
<p>The International Space Station is a crewed laboratory built by five space agencies: NASA, Roscosmos, ESA, JAXA and the Canadian Space Agency. The first module, Zarya, launched in November 1998, and people have lived on board continuously since November 2000. Fully assembled it is about the size of a football field including its solar arrays and has a mass of roughly 420 tonnes, which is why it reflects so much sunlight.</p>
<h2>Its orbit in plain numbers</h2>
<ul>
<li><b>Altitude:</b> usually around 400-420 km. Thin atmospheric drag lowers it slowly, so visiting vehicles periodically fire engines to "reboost" it.</li>
<li><b>Speed:</b> about 7.66 km/s, fast enough to cross the Atlantic in roughly 15 minutes.</li>
<li><b>Period:</b> about 92-93 minutes, or around 15.5 orbits a day.</li>
<li><b>Inclination:</b> 51.6°, so its ground track reaches from about 51.6° north to 51.6° south. People at higher latitudes can still see it low over the horizon.</li>
</ul>
<p>Because Earth rotates underneath, each new orbit crosses the ground roughly 23° of longitude further west. That is why the ground track on a live map looks like a series of shifted waves, and why passes over the same city drift from day to day.</p>
<h2>How to see the ISS with your own eyes</h2>
<p>The ISS does not have bright lights of its own. You see sunlight reflected off its panels, so the best views come in the one to two hours after sunset or before sunrise, when your sky is dark but the station, hundreds of kilometres up, is still in sunlight. At its brightest it can reach about magnitude -4, outshining every star and planet except Venus.</p>
<ol class="checks">
<li><b>Get a pass time</b> for your exact location, including the direction it rises from and its maximum elevation.</li>
<li><b>Look for a steady light</b> moving smoothly, with no blinking and no sound. A pass from horizon to horizon takes up to about six minutes.</li>
<li><b>Watch it fade</b> if it slips into Earth's shadow mid-pass. That sudden disappearance is normal.</li>
<li><b>Prefer high passes.</b> A pass that peaks above about 40° is brighter and easier to see over buildings and trees.</li>
</ol>
<p>Good viewing comes in windows of several days, followed by stretches with no visible evening passes. During weeks around the summer solstice at mid-latitudes, the station can stay sunlit all night and be visible on several consecutive orbits.</p>
<h2>Tracking the ISS live</h2>
<p>A live tracker computes the station's position from its latest orbital elements (published by CelesTrak and others) with the SGP4 model. The ISS changes orbit more often than most satellites because of reboosts and debris-avoidance manoeuvres, so using fresh data matters. In OrbitGrid you can tap the ISS on the live map to see its ground track, altitude, speed, orbital elements and how old its data is, and Pro users can get a visible-pass prediction with direction, elevation and range for their own location.</p>
<h2>The future of the station</h2>
<p>The partners currently plan to operate the ISS until about 2030, after which NASA intends to bring it down in a controlled re-entry over a remote ocean area using a dedicated deorbit vehicle. Commercial stations are being developed to follow it.</p>""",
    faq=[("How fast does the ISS travel?", "About 7.66 km/s, roughly 27,600 km/h. It completes an orbit in about 92-93 minutes, around 15.5 times a day."),
         ("Why can I only see the ISS at certain times?", "You need a dark sky while the station is still lit by the Sun. That happens near dawn and dusk, and only on days when its orbit passes near you at those hours."),
         ("Is it the brightest satellite?", "Yes. At its best it reaches about magnitude -4, brighter than any star or planet except Venus."),
         ("Can I see the ISS from far north or south?", "Its ground track reaches 51.6° latitude, but because it is high up it can be seen low on the horizon from further away, up to roughly 60° latitude.")],
    related=["tiangong", "see-satellites-tonight", "satellite-pass-prediction", "hubble"],
))

PAGES.append(dict(
    key="starlink", kind="k1", lang="en", path="/satellites/starlink/",
    title="Starlink Satellites Tonight: Orbit, Tracking & Visibility",
    desc="How SpaceX's Starlink constellation works: orbit heights, shells and inclinations, why you see Starlink trains after launches, and how to track them live.",
    h1="Starlink satellites: orbits, tracking and how to see them",
    intro="Starlink is SpaceX's broadband constellation of thousands of small satellites in low Earth orbit. It is the largest satellite fleet ever flown, and freshly launched batches are often visible as a line of lights.",
    facts=[("Orbit", "LEO, mostly about 480-570 km"), ("Period", "about 94-96 min"), ("Inclinations", "about 43°, 53°, 70°, 97.6°"),
           ("First batch", "May 2019"), ("Operator", "SpaceX"), ("In orbit", "thousands (changes weekly)")],
    shot="1_live",
    body="""<h2>What Starlink is</h2>
<p>Starlink provides internet access from low Earth orbit. Instead of one large satellite far away, it uses thousands of smaller ones close to Earth, which keeps signal delay low (typically tens of milliseconds) but means each satellite is only overhead for a few minutes. User terminals on the ground switch from satellite to satellite constantly. Newer satellites also relay data to each other with laser links.</p>
<h2>How the constellation is arranged</h2>
<p>The satellites are organised in "shells": groups at a similar altitude and inclination, spread across many orbital planes.</p>
<ul>
<li><b>Mid-inclination shells (around 43° and 53°)</b> concentrate coverage over the populated mid-latitudes.</li>
<li><b>Higher-inclination shells (around 70° and 97.6°)</b> extend coverage toward the poles.</li>
<li><b>Altitudes</b> are mostly in the high-400s to mid-500s km range, low enough that dead satellites re-enter within a few years.</li>
</ul>
<p>Because the count changes almost every week with new launches and retirements, any exact number goes out of date quickly. Public catalogues such as CelesTrak list the current active objects.</p>
<h2>Launch, orbit raising and the "train"</h2>
<p>A Falcon 9 typically carries a batch of a few dozen Starlink satellites and releases them together in a low orbit. They then use onboard electric thrusters to climb to their working altitude over weeks. In the first days they fly in a tight line, which is the famous Starlink train. As they spread out and turn to their operational orientation, they become much fainter and harder to spot.</p>
<h2>How to see Starlink satellites tonight</h2>
<ol class="checks">
<li><b>Check for a recent launch.</b> The best sightings come within a few days of a launch, while the batch is still low and bunched.</li>
<li><b>Use twilight.</b> Like all satellites, Starlinks shine by reflected sunlight, so look in the hours after sunset or before sunrise.</li>
<li><b>Expect a line of steady dots</b> moving one after another along the same path, not blinking.</li>
<li><b>Don't expect a show every night.</b> Operational Starlinks are usually faint to the naked eye, though individual satellites can flash briefly when sunlight catches them at the right angle.</li>
</ol>
<h2>Tracking Starlink live</h2>
<p>On a live map, Starlink dominates low Earth orbit: zoom out and you see a dense mesh of moving points. In OrbitGrid you can filter the map to the Starlink group, tap any satellite for its altitude, speed and orbital elements, and run a region or grid analysis to see how many Starlink satellites cross a country or province over a chosen period and where coverage gaps appear.</p>
<h2>Astronomy and brightness</h2>
<p>The size of the constellation raised concerns among astronomers because satellites leave streaks in long-exposure images. SpaceX has tried darker coatings, sunshade visors and attitude changes to reduce brightness, and astronomers have developed ways to schedule around and remove streaks, but the topic remains under discussion.</p>""",
    faq=[("How many Starlink satellites are there?", "Thousands, and the number changes almost weekly as new batches launch and older satellites are deorbited. CelesTrak's active list gives the current figure."),
         ("Why do I see a line of lights in the sky?", "That is a Starlink train: a freshly launched batch still flying close together in a low orbit. It spreads out and fades within days to a couple of weeks."),
         ("How high do Starlink satellites fly?", "Most operate roughly between 480 and 570 km, depending on the shell. New satellites are released lower and raise their orbits."),
         ("Can I see Starlink every night?", "Not reliably. Operational satellites are faint; trains after launches are the easiest to see.")],
    related=["starlink-train", "oneweb", "see-satellites-tonight", "satellite-coverage-heatmap"],
))

PAGES.append(dict(
    key="hubble", kind="k1", lang="en", path="/satellites/hubble/",
    title="Hubble Space Telescope Orbit: Altitude, Speed & Tracking",
    desc="Where the Hubble Space Telescope orbits, how fast it moves, why it is hard to see from northern latitudes, and how to track Hubble passes over your location.",
    h1="Hubble Space Telescope: orbit and how to track it",
    intro="The Hubble Space Telescope has orbited Earth since 1990 at roughly 500-540 km. Its low-inclination orbit means it is easy to see from the tropics and mid-latitudes but hardly ever from the far north or south.",
    facts=[("Orbit", "LEO, roughly 500-540 km (slowly decaying)"), ("Period", "about 95 min"), ("Inclination", "28.5°"),
           ("Launched", "24 April 1990 (STS-31)"), ("Operators", "NASA with ESA"), ("Mirror", "2.4 m")],
    shot="1_live",
    body="""<h2>What Hubble is</h2>
<p>Hubble is a space telescope with a 2.4 m primary mirror, launched by the Space Shuttle Discovery in April 1990 and operated by NASA in partnership with ESA. Above the blurring effect of the atmosphere it observes in ultraviolet, visible and near-infrared light. Astronauts visited it on five servicing missions between 1993 and 2009, correcting its famous mirror flaw and replacing instruments, gyroscopes and batteries.</p>
<h2>Hubble's orbit</h2>
<ul>
<li><b>Altitude:</b> it was released at about 600 km and has slowly descended due to atmospheric drag; it is now roughly in the 500-540 km range and still decaying, faster when solar activity is high.</li>
<li><b>Period:</b> about 95 minutes, around 15 orbits a day.</li>
<li><b>Inclination:</b> 28.5°, matching the latitude of the Kennedy Space Center launch site.</li>
<li><b>No propulsion:</b> Hubble has no engines of its own, so its orbit cannot be raised without an outside vehicle.</li>
</ul>
<h2>Who can see Hubble</h2>
<p>The 28.5° inclination keeps Hubble's ground track between about 28.5° north and south. From that altitude it can be seen some distance beyond the track, but from around 45° latitude it never climbs very high, and from roughly 55° and beyond it effectively never rises above the horizon. Observers in the southern United States, North Africa, the Middle East, southern Asia, Australia and South America get the best views. In Türkiye, southern parts of the country see it low in the southern sky.</p>
<ol class="checks">
<li><b>Get a pass prediction</b> for your location; many passes will be low.</li>
<li><b>Look in twilight</b>, when Hubble is sunlit and your sky is dark.</li>
<li><b>Expect a modest star-like point</b>, typically around magnitude 1-2 at a good pass, far fainter than the ISS.</li>
<li><b>Watch the direction:</b> because of its low inclination, Hubble usually moves roughly west to east across the southern sky (for northern observers).</li>
</ol>
<h2>Tracking Hubble live</h2>
<p>Hubble's orbital elements are published like any other catalogued object, and because it has no thrusters its orbit changes smoothly, making SGP4 predictions reliable over days. In OrbitGrid you can tap it on the live map to follow its ground track, current altitude and data age, and with Pro you can predict visible passes with direction, elevation and range for your location.</p>
<h2>The future</h2>
<p>Since 2024 Hubble has operated on a single gyroscope to preserve its remaining ones, which limits some observations but keeps science going. As drag continues, NASA will eventually need to deal with its re-entry; whether a reboost or a controlled deorbit mission happens has been studied but not finalised. Its successor in the infrared, the James Webb Space Telescope, is not in Earth orbit at all: it works near the Sun-Earth L2 point about 1.5 million km away, so it cannot be tracked on a satellite map.</p>""",
    faq=[("How high is the Hubble Space Telescope?", "Roughly 500-540 km and slowly decreasing because of atmospheric drag. It was deployed at about 600 km in 1990."),
         ("Can I see Hubble from Europe or Canada?", "From southern Europe it appears low in the southern sky. From around 55° latitude and further north it essentially never rises above the horizon."),
         ("Can I track the James Webb telescope the same way?", "No. Webb orbits the Sun-Earth L2 point about 1.5 million km away, not Earth, so it does not appear on satellite tracking maps."),
         ("Why does Hubble not boost its orbit?", "It has no propulsion system. Earlier reboosts were done by the Space Shuttle during servicing missions.")],
    related=["iss", "see-satellites-tonight", "satellite-pass-prediction", "leo-meo-geo"],
))

PAGES.append(dict(
    key="tiangong", kind="k1", lang="en", path="/satellites/tiangong/",
    title="Tiangong Space Station Tracker: Orbit & How to See It",
    desc="China's Tiangong space station: its modules, orbit height and inclination, how bright it looks, and how to track Tiangong passes over your location live.",
    h1="Tiangong space station: orbit and how to see it",
    intro="Tiangong is China's crewed space station, completed in 2022 and continuously occupied by three-person crews. After the ISS, it is the brightest artificial object you can see regularly in the night sky.",
    facts=[("Orbit", "LEO, roughly 370-400 km"), ("Period", "about 91-92 min"), ("Inclination", "about 41.5°"),
           ("Launched", "2021 (Tianhe core module)"), ("Operator", "China Manned Space Agency (CMSA)"), ("Crew", "usually 3")],
    shot="1_live",
    body="""<h2>What Tiangong is</h2>
<p>Tiangong ("Heavenly Palace") is a modular space station operated by the China Manned Space Agency. The Tianhe core module launched in April 2021, followed by the Wentian and Mengtian laboratory modules in 2022, forming a T-shaped station. Its mass is roughly 100 tonnes with visiting spacecraft, about a quarter of the ISS. Crews arrive on Shenzhou spacecraft and typically stay about six months; Tianzhou cargo ships deliver supplies and propellant.</p>
<h2>Its orbit</h2>
<ul>
<li><b>Altitude:</b> usually around 370-400 km, adjusted from time to time by engine burns.</li>
<li><b>Period:</b> about 91-92 minutes, around 15.5 orbits a day.</li>
<li><b>Inclination:</b> about 41.5°, so the ground track covers latitudes between roughly 41.5° north and south.</li>
</ul>
<p>The lower inclination than the ISS means Tiangong passes higher in the sky for observers in the Mediterranean, the Middle East, China, the southern United States and similar latitudes, while people in northern Europe or Canada see it only low on the southern horizon or not at all.</p>
<h2>How to see Tiangong</h2>
<ol class="checks">
<li><b>Find a pass</b> for your location that happens in evening or morning twilight.</li>
<li><b>Look for a steady, bright point</b> crossing the sky in a few minutes. At a good pass it can be about as bright as the brightest stars, though fainter than the ISS.</li>
<li><b>Check the elevation:</b> passes above about 30° are much easier to see.</li>
<li><b>Watch for a fade</b> when it enters Earth's shadow.</li>
</ol>
<p>Seeing the ISS and Tiangong on the same evening is a nice challenge: their orbits differ, so they come from different directions and at different times.</p>
<h2>Tracking Tiangong live</h2>
<p>Tiangong is catalogued like other satellites, and its orbital elements appear in public sources such as CelesTrak's space stations group. Because it manoeuvres periodically, predictions are best with recent data. OrbitGrid lets you tap the station on the live map to see its ground track, altitude, speed and data age, and the Pro observer prediction gives direction, elevation and range for passes over your location.</p>
<h2>ISS and Tiangong compared</h2>
<div class="table-scroll"><table>
<tr><th></th><th>ISS</th><th>Tiangong</th></tr>
<tr><td>First module</td><td>1998</td><td>2021</td></tr>
<tr><td>Altitude</td><td>about 400-420 km</td><td>about 370-400 km</td></tr>
<tr><td>Inclination</td><td>51.6°</td><td>about 41.5°</td></tr>
<tr><td>Mass</td><td>about 420 t</td><td>about 100 t</td></tr>
<tr><td>Typical crew</td><td>about 7</td><td>3</td></tr>
</table></div>
<h2>Life and work on board</h2>
<p>Crews on Tiangong run experiments in microgravity biology, materials science, fluid physics and space medicine, and carry out spacewalks to install equipment and maintain the station. China has also hosted experiments from other countries through United Nations cooperation programmes, and has said it intends to fly astronauts from other nations in the future. Each crew handover briefly brings six people on board, when the arriving and departing Shenzhou crews overlap for a few days.</p>
<p>China has also announced plans to expand Tiangong with additional modules and to fly a separate space telescope, Xuntian, in a nearby orbit that can dock with the station for servicing.</p>""",
    faq=[("How high is Tiangong?", "Usually around 370-400 km, a little lower than the ISS. Its altitude is adjusted periodically with engine burns."),
         ("Is Tiangong brighter than the ISS?", "No. It is smaller, so it is usually fainter, but at a good pass it is still as bright as the brightest stars."),
         ("Can I see Tiangong from northern Europe?", "Only low in the southern sky, and from far enough north not at all, because its inclination is about 41.5°."),
         ("How many people live on Tiangong?", "Normally three astronauts, with six on board briefly during crew handovers.")],
    related=["iss", "see-satellites-tonight", "satellite-pass-prediction", "hubble"],
))

PAGES.append(dict(
    key="gps", kind="k1", lang="en", path="/satellites/gps/",
    title="GPS Satellites: Orbit, Altitude & How the System Works",
    desc="How GPS satellites orbit at about 20,200 km in medium Earth orbit, why there are six planes, how receivers use them, and how GPS compares with Galileo.",
    h1="GPS satellites: orbits and how they work",
    intro="GPS satellites fly far higher than the ISS or Starlink, in medium Earth orbit at about 20,200 km. A constellation of around 30 of them lets any receiver on Earth work out its position from timing signals.",
    facts=[("Orbit", "MEO, about 20,200 km"), ("Period", "about 11 h 58 min (half a sidereal day)"), ("Inclination", "about 55°"),
           ("Planes", "6"), ("First launch", "1978 (Block I)"), ("Operator", "US Space Force")],
    shot="1_live",
    body="""<h2>GPS is not in low Earth orbit</h2>
<p>A common mix-up: GPS satellites are not low-orbit satellites. They fly in <b>medium Earth orbit (MEO)</b> at about 20,200 km altitude, roughly fifty times higher than the ISS. At that height one orbit takes about 11 hours 58 minutes, half a sidereal day, so each satellite traces nearly the same ground track every day and rises about four minutes earlier each day for a fixed observer.</p>
<h2>How the constellation is arranged</h2>
<ul>
<li><b>Six orbital planes</b> inclined about 55° to the equator, spaced evenly around Earth.</li>
<li><b>At least 24 satellites</b> are needed for full coverage; the US normally operates around 30 or so, giving redundancy.</li>
<li><b>Generations</b> have changed over time, from Block IIR and IIF to the current GPS III satellites with stronger signals and new civil frequencies.</li>
</ul>
<p>The system is owned by the United States government and operated by the US Space Force, and its basic positioning service is free for anyone to use.</p>
<h2>How a receiver finds your position</h2>
<p>Each satellite carries atomic clocks and continuously broadcasts its time and orbital information. A receiver measures how long signals from several satellites took to arrive and turns those times into distances. With at least four satellites it can solve for latitude, longitude, height and its own clock error. The geometry matters: satellites spread across the sky give a better fix than satellites bunched together, which is why receivers report values like "PDOP".</p>
<p>Relativity is part of the engineering: the clocks run slightly fast in orbit relative to the ground (gravity's effect outweighs the effect of their speed), and the system corrects for this by tens of microseconds per day.</p>
<h2>Signals and accuracy</h2>
<p>GPS broadcasts on several L-band frequencies, including the long-standing L1 civil signal and the newer L2C and L5 signals. Receivers that use two frequencies can largely remove the delay added by the ionosphere. A typical phone achieves accuracy of a few metres in open sky; survey receivers using correction services reach centimetres.</p>
<h2>GPS and other navigation systems</h2>
<div class="table-scroll"><table>
<tr><th>System</th><th>Operator</th><th>Orbit</th></tr>
<tr><td>GPS</td><td>United States</td><td>MEO, about 20,200 km, 55°</td></tr>
<tr><td>Galileo</td><td>European Union / ESA</td><td>MEO, about 23,200 km, 56°</td></tr>
<tr><td>GLONASS</td><td>Russia</td><td>MEO, about 19,100 km, 64.8°</td></tr>
<tr><td>BeiDou</td><td>China</td><td>MEO plus geostationary and inclined geosynchronous</td></tr>
</table></div>
<p>Modern phones usually combine several of these systems, which improves accuracy in cities and under trees.</p>
<h2>Can you see or track GPS satellites?</h2>
<p>You cannot see GPS satellites with the naked eye; at 20,000 km they are far too faint. You can, however, follow them on a tracking map. Their slow, high orbits look very different from the fast low-orbit traffic: they crawl across the map and each one can be above the horizon for several hours. OrbitGrid includes GPS satellites alongside its low-Earth-orbit groups, so you can tap one to see its altitude, speed and orbital elements, while keeping in mind that the app's grid and pass analysis is built mainly around low orbits.</p>""",
    faq=[("How high are GPS satellites?", "About 20,200 km above Earth, in medium Earth orbit. That is roughly fifty times higher than the ISS."),
         ("How many GPS satellites are there?", "At least 24 are needed; the US typically operates around 30 for redundancy, spread over six orbital planes."),
         ("Are GPS satellites geostationary?", "No. They orbit twice per sidereal day and move across the sky. Geostationary satellites are at about 35,786 km."),
         ("Can I see GPS satellites at night?", "Not with the naked eye. They are too far away and too small to be visible without a telescope.")],
    related=["leo-meo-geo", "iridium", "tle-and-sgp4", "ground-track-vs-footprint"],
))

PAGES.append(dict(
    key="iridium", kind="k1", lang="en", path="/satellites/iridium/",
    title="Iridium Satellites: Orbit, Constellation & Iridium Flares",
    desc="How the Iridium constellation of 66 satellites in polar orbits covers the whole Earth, what happened to Iridium flares, and how to track Iridium NEXT live.",
    h1="Iridium satellites: the polar constellation",
    intro="Iridium runs a constellation of 66 active satellites in near-polar orbits at about 780 km, giving phone and data coverage over the entire planet, including the poles and oceans. It was once famous for bright 'Iridium flares'.",
    facts=[("Orbit", "LEO, about 780 km"), ("Period", "about 100 min"), ("Inclination", "about 86.4°"),
           ("Active satellites", "66 in 6 planes, plus spares"), ("Current generation", "Iridium NEXT, launched 2017-2019"), ("Operator", "Iridium Communications")],
    shot="1_live",
    body="""<h2>What Iridium is</h2>
<p>Iridium provides satellite phone, messaging and data services anywhere on Earth. It was one of the first large commercial constellations in low Earth orbit: the original satellites launched in 1997-1998. The company went bankrupt soon after service began, was restructured, and today serves maritime, aviation, government and emergency users, as well as satellite messaging features in some consumer devices.</p>
<h2>How the constellation is arranged</h2>
<ul>
<li><b>66 active satellites</b> in <b>six orbital planes</b> of 11 satellites each, plus in-orbit spares.</li>
<li><b>Near-polar orbits</b> inclined about 86.4°, so the planes meet near the poles and every point on Earth is always covered.</li>
<li><b>About 780 km altitude</b>, with an orbit of roughly 100 minutes.</li>
<li><b>Cross-links:</b> satellites pass calls to their neighbours in space, so a call can travel around the constellation before reaching a ground station.</li>
</ul>
<p>Because the planes converge at high latitudes, satellites are densest near the poles and sparsest near the equator, which is easy to see on a live map or a coverage heatmap.</p>
<h2>Iridium NEXT</h2>
<p>Between 2017 and 2019, SpaceX Falcon 9 rockets launched 75 Iridium NEXT satellites to replace the first generation. The old satellites were deorbited, and the network now runs entirely on NEXT satellites. They also host secondary payloads, including receivers that pick up aircraft ADS-B position signals from space.</p>
<h2>What happened to Iridium flares?</h2>
<p>The original satellites had three flat, highly reflective antennas about the size of a door. When one caught the Sun at just the right angle, observers on a narrow strip of ground saw a brief flash that could reach magnitude -8, far brighter than Venus, lasting a few seconds. These "Iridium flares" were predictable and popular with skywatchers.</p>
<p>Iridium NEXT satellites have a different shape, so they do not produce the same flares. With the last first-generation satellites deorbited around the end of 2019, predictable Iridium flares are essentially history. Other satellites can still glint briefly, including Starlinks, but not in the same reliable way.</p>
<h2>A textbook polar pattern</h2>
<p>Iridium is a classic "Walker star" constellation: planes spaced evenly around the poles, with neighbouring planes moving in the same direction except at the "seam", where two planes travel in opposite directions. This geometry is one reason why polar constellations give such even coverage of high latitudes.</p>
<h2>How to see and track Iridium satellites</h2>
<ol class="checks">
<li><b>Naked eye:</b> Iridium NEXT satellites are usually faint, around the limit of naked-eye visibility in dark skies, so binoculars help.</li>
<li><b>Twilight:</b> as with any satellite, look when the sky is dark but the satellite is lit, near dusk or dawn.</li>
<li><b>Direction:</b> near-polar orbits mean they move roughly north-south across the sky.</li>
</ol>
<p>On a map the constellation is striking: six evenly spaced "rings" crossing at the poles. OrbitGrid includes Iridium on its live map; tap a satellite for its ground track, altitude, speed and orbital elements, or compare Iridium with Starlink or OneWeb in the Pro constellation comparison to see how polar and mid-inclination designs cover a region differently.</p>""",
    faq=[("How many Iridium satellites are there?", "66 active satellites in six planes, plus spares in orbit. 75 Iridium NEXT satellites were launched between 2017 and 2019."),
         ("Can I still see Iridium flares?", "Practically no. Flares came from the first-generation satellites' mirror-like antennas; those satellites were all deorbited by around the end of 2019."),
         ("How high do Iridium satellites orbit?", "About 780 km, in near-polar orbits inclined about 86.4°."),
         ("Why does Iridium work at the poles?", "Its near-polar planes converge at high latitudes, so coverage is actually densest near the poles.")],
    related=["oneweb", "starlink", "satellite-coverage-heatmap", "leo-meo-geo"],
))

PAGES.append(dict(
    key="oneweb", kind="k1", lang="en", path="/satellites/oneweb/",
    title="OneWeb Satellites: Orbit, Constellation & Live Tracking",
    desc="Eutelsat OneWeb's broadband constellation in near-polar orbits at about 1,200 km: how it is arranged, how it differs from Starlink, and how to track it.",
    h1="OneWeb satellites: the 1,200 km constellation",
    intro="OneWeb, now part of Eutelsat, operates a broadband constellation of more than 600 satellites in near-polar orbits at about 1,200 km. It flies more than twice as high as most Starlink satellites, with fewer, larger coverage cells.",
    facts=[("Orbit", "LEO, about 1,200 km"), ("Period", "about 109 min"), ("Inclination", "about 87.9°"),
           ("Planes", "12"), ("First launch", "2019"), ("Operator", "Eutelsat OneWeb")],
    shot="1_live",
    body="""<h2>What OneWeb is</h2>
<p>OneWeb is a low-Earth-orbit broadband network aimed mainly at businesses, governments, airlines, ships and telecom operators rather than individual households. The company launched its first satellites in 2019, went through bankruptcy in 2020, was rescued with backing from the UK government and Bharti Global, and merged with the French operator Eutelsat in 2023. The first-generation constellation was completed in 2023 with more than 600 satellites, and next-generation satellites are planned.</p>
<h2>How the constellation is arranged</h2>
<ul>
<li><b>Altitude about 1,200 km</b>, where atmospheric drag is very weak. This also means a failed satellite would stay in orbit for a long time, so OneWeb designed its satellites to be deorbited actively at end of life.</li>
<li><b>12 near-polar planes</b> inclined about 87.9°, giving global coverage including the Arctic.</li>
<li><b>Period of about 109 minutes</b>, noticeably slower than Starlink's roughly 95 minutes.</li>
<li><b>No inter-satellite links</b> in the first generation: each satellite relays traffic to ground stations within its view.</li>
</ul>
<h2>OneWeb vs Starlink</h2>
<div class="table-scroll"><table>
<tr><th></th><th>OneWeb</th><th>Starlink</th></tr>
<tr><td>Altitude</td><td>about 1,200 km</td><td>mostly about 480-570 km</td></tr>
<tr><td>Inclination</td><td>about 87.9° (near-polar)</td><td>mostly about 43°-53°, plus polar shells</td></tr>
<tr><td>Satellites</td><td>more than 600</td><td>thousands</td></tr>
<tr><td>Main customers</td><td>enterprise, government, mobility</td><td>consumers and enterprise</td></tr>
</table></div>
<p>The higher orbit lets each OneWeb satellite see a larger area, so fewer satellites are needed, at the cost of slightly higher signal delay and lower capacity per area than a dense lower constellation.</p>
<h2>Launches</h2>
<p>OneWeb satellites have been launched in batches on Russian Soyuz rockets (until 2022), then on SpaceX Falcon 9 and India's LVM3. Like Starlink, a fresh batch can briefly appear as a line of points before the satellites spread out and climb.</p>
<h2>Why fly so high?</h2>
<p>Choosing an altitude is a trade-off. Higher satellites see a wider area, so fewer are needed for global coverage, and drag is negligible, so they need little fuel to hold their orbit. Lower satellites give stronger signals, lower delay and more capacity per square kilometre, and they clear themselves from orbit faster if something goes wrong. OneWeb chose the first path, Starlink the second, which is why the two constellations look so different on a map.</p>
<h2>How to see and track OneWeb</h2>
<p>At 1,200 km, OneWeb satellites are faint, typically near or beyond the naked-eye limit, and are best followed on a map rather than in the sky. One useful feature for observers: because they are so high, they stay sunlit longer after sunset, so they can be photographed later into the night than lower satellites, especially in summer.</p>
<p>On a live map the near-polar planes form a regular pattern that converges toward the poles, in contrast to Starlink's dense mid-latitude band. In OrbitGrid you can show OneWeb on the live map and, with Pro, compare it with Starlink or Iridium over the same region to see how passes, unique satellites and coverage gaps differ between constellation designs.</p>""",
    faq=[("How high do OneWeb satellites orbit?", "About 1,200 km, in near-polar orbits inclined about 87.9°."),
         ("How many OneWeb satellites are there?", "The first-generation constellation has more than 600 satellites, completed in 2023. Exact numbers change with launches and retirements."),
         ("Who owns OneWeb?", "OneWeb merged with the French satellite operator Eutelsat in 2023 and now operates as Eutelsat OneWeb."),
         ("Can I see OneWeb satellites?", "They are usually too faint for the naked eye. Binoculars, a camera or a tracking map work better.")],
    related=["starlink", "iridium", "satellite-coverage-heatmap", "leo-meo-geo"],
))

PAGES.append(dict(
    key="noaa-weather", kind="k1", lang="en", path="/satellites/noaa-weather/",
    title="NOAA Weather Satellites: JPSS, NOAA-20 & NOAA-21 Orbits",
    desc="How NOAA's polar-orbiting weather satellites (Suomi NPP, NOAA-20, NOAA-21 and older POES) work in sun-synchronous orbit, and how to track them overhead.",
    h1="NOAA polar weather satellites: JPSS and POES",
    intro="NOAA's polar-orbiting weather satellites circle Earth pole to pole at about 830 km, scanning the whole planet twice a day. Their data feeds the numerical weather models behind everyday forecasts.",
    facts=[("Orbit", "Sun-synchronous LEO, about 830 km"), ("Period", "about 101 min"), ("Inclination", "about 98.7°"),
           ("Current fleet", "Suomi NPP, NOAA-20, NOAA-21"), ("Equator crossing", "about 13:30 local time (afternoon orbit)"), ("Operators", "NOAA with NASA")],
    shot="1_live",
    body="""<h2>Two kinds of weather satellite</h2>
<p>Weather satellites come in two main types. <b>Geostationary</b> satellites such as NOAA's GOES series or EUMETSAT's Meteosat sit about 35,786 km above the equator and watch the same hemisphere continuously, ideal for animated cloud loops. <b>Polar-orbiting</b> satellites fly much lower, about 830 km for NOAA's, and cross near both poles on every orbit. They see the whole Earth in detail, including the polar regions that geostationary satellites view only at a steep angle.</p>
<h2>The JPSS fleet</h2>
<ul>
<li><b>Suomi NPP</b> (2011): a NASA/NOAA bridge mission that tested the new instruments.</li>
<li><b>NOAA-20</b> (launched 2017 as JPSS-1).</li>
<li><b>NOAA-21</b> (launched 2022 as JPSS-2).</li>
<li><b>JPSS-3 and JPSS-4</b> are planned to continue the series into the 2030s.</li>
</ul>
<p>These satellites carry instruments such as VIIRS (visible and infrared imagery, including night-time lights and fires), ATMS (microwave temperature and humidity soundings), CrIS (infrared soundings) and OMPS (ozone). Temperature and moisture profiles from the sounders are among the most valuable inputs to global forecast models.</p>
<h2>Sun-synchronous orbit</h2>
<p>NOAA's polar satellites use a sun-synchronous orbit, inclined about 98.7°, slightly retrograde. Earth's equatorial bulge slowly turns the orbit plane by about one degree a day, matching Earth's yearly motion around the Sun. The result: the satellite crosses the equator at the same local solar time every day, around 13:30 for the JPSS "afternoon" orbit, giving consistent lighting. European MetOp satellites cover the morning orbit, so the two fleets complement each other.</p>
<h2>The older POES satellites and APT</h2>
<p>Before JPSS, NOAA flew the POES series (NOAA-15, NOAA-18, NOAA-19 and earlier). They were well known among radio hobbyists, who received their analogue APT images at around 137 MHz with simple antennas and software-defined radios. These satellites have reached or passed the end of their lives and have been or are being retired, so that hobby is largely moving to other signals. Check current status before planning a reception.</p>
<h2>Why polar data matters for forecasts</h2>
<p>Forecast centres such as NOAA's and ECMWF have repeatedly found that sounding data from polar orbiters is among the most important contributors to forecast skill a few days ahead. Because a single satellite covers a given area only about twice a day, agencies coordinate orbits: the US afternoon orbit and the European morning orbit together fill in the gaps.</p>
<h2>How to track NOAA weather satellites</h2>
<ol class="checks">
<li><b>Expect north-south passes:</b> polar orbits cross the sky roughly from north to south or the reverse.</li>
<li><b>Count on regular timing:</b> because the orbit is sun-synchronous, passes over a location occur at similar local times each day, in two groups roughly twelve hours apart.</li>
<li><b>Naked-eye visibility:</b> they are usually faint, but can be seen in dark twilight skies with binoculars.</li>
</ol>
<p>OrbitGrid includes weather satellites on its live map; tap one to see its ground track, altitude, speed and orbital elements. With Pro you can predict passes over an observer location with direction, elevation and range, which is handy for planning radio reception or photography.</p>""",
    faq=[("What is the difference between GOES and NOAA-20?", "GOES satellites are geostationary at about 35,786 km and watch one hemisphere continuously. NOAA-20 is a polar orbiter at about 830 km that scans the whole Earth twice a day."),
         ("Why are weather satellites sun-synchronous?", "So they pass over each place at the same local solar time every day, giving consistent lighting and regular data times for forecasts."),
         ("Can I still receive NOAA APT images?", "The older POES satellites that sent APT signals have been or are being retired, so reception is becoming impossible. Newer satellites use digital signals."),
         ("How often does a polar satellite pass over me?", "Each satellite gives a few passes in a morning or afternoon window and again about twelve hours later.")],
    related=["sentinel", "landsat", "leo-meo-geo", "satellite-pass-prediction"],
))

PAGES.append(dict(
    key="sentinel", kind="k1", lang="en", path="/satellites/sentinel/",
    title="Copernicus Sentinel Satellites: Missions, Orbits & Data",
    desc="A guide to the Copernicus Sentinel satellites: radar Sentinel-1, optical Sentinel-2, ocean Sentinel-3 and more. Orbits, revisit times and how to track them.",
    h1="Copernicus Sentinel satellites: the EU's Earth observers",
    intro="The Sentinel satellites are the core of Copernicus, the European Union's Earth observation programme, built and operated with ESA. Each family has a job, from radar imaging to ocean colour and air quality, and the data is free.",
    facts=[("Programme", "EU Copernicus, with ESA and EUMETSAT"), ("Orbit", "mostly sun-synchronous LEO, about 690-830 km"),
           ("First launch", "2014 (Sentinel-1A)"), ("Data policy", "free and open"), ("Main families", "Sentinel-1, -2, -3, -5P, -6")],
    shot="1_live",
    body="""<h2>What the Sentinels are</h2>
<p>Copernicus is the EU's Earth observation programme. The European Commission runs it, ESA develops the Sentinel satellites and operates several of them, and EUMETSAT operates others. Data from all Sentinel missions is free and open to anyone, which has made it a workhorse for agriculture, disaster response, climate research and mapping.</p>
<h2>The main Sentinel families</h2>
<div class="table-scroll"><table>
<tr><th>Mission</th><th>What it does</th><th>Orbit</th></tr>
<tr><td>Sentinel-1</td><td>Radar (SAR) imaging, day and night, through clouds</td><td>about 690 km, sun-synchronous</td></tr>
<tr><td>Sentinel-2</td><td>Multispectral optical imaging, 13 bands, up to 10 m</td><td>about 790 km, sun-synchronous</td></tr>
<tr><td>Sentinel-3</td><td>Ocean and land: sea temperature, colour, altimetry</td><td>about 815 km, sun-synchronous</td></tr>
<tr><td>Sentinel-5P</td><td>Atmospheric composition: NO₂, ozone, methane and more</td><td>about 825 km, sun-synchronous</td></tr>
<tr><td>Sentinel-6</td><td>High-precision sea-level altimetry</td><td>about 1,340 km, 66°, not sun-synchronous</td></tr>
</table></div>
<p>Sentinel-4 and Sentinel-5 are instruments flown on EUMETSAT weather satellites rather than standalone spacecraft, and further missions are being developed for carbon dioxide monitoring, land surface temperature, polar ice and more.</p>
<h2>Pairs and revisit time</h2>
<p>Most Sentinel missions are designed to fly as pairs in the same orbit, 180° apart. Two Sentinel-2 satellites together image every land area about every five days at the equator, and more often at higher latitudes where tracks overlap. Sentinel-1 works the same way: after Sentinel-1B failed in 2021-2022, Sentinel-1A flew alone until Sentinel-1C launched in December 2024 to restore the pair. Sentinel-2C, launched in 2024, similarly took over from Sentinel-2A.</p>
<h2>Swath vs footprint</h2>
<p>Earth observation satellites only image a strip under their track called the swath, for example about 290 km for Sentinel-2. That is much narrower than the area from which the satellite is above the horizon. If you want to know when Sentinel-2 can image your field, you need its swath and acquisition plan; if you want to know when it is overhead or how often it crosses a region, its ground track and pass list are enough.</p>
<h2>How to track Sentinel satellites</h2>
<ol class="checks">
<li><b>Expect morning passes:</b> the sun-synchronous missions cross the equator at fixed local times, mostly mid-morning for optical satellites (around 10:30 for Sentinel-2) when lighting is good and clouds are fewer.</li>
<li><b>Expect north-south motion:</b> they fly near-polar orbits.</li>
<li><b>Expect faint objects:</b> they are small and usually not naked-eye targets.</li>
</ol>
<p>OrbitGrid's live map includes Earth-observation satellites like these; you can tap one for its ground track and orbital elements, and with Pro run a region analysis to count how often it crosses a country, province or area you draw.</p>
<h2>Who uses Sentinel data</h2>
<p>Farmers and agronomists use Sentinel-2 to follow crop health through the season. Emergency services use Sentinel-1 radar to map floods even under cloud. Scientists use Sentinel-3 and Sentinel-6 for sea surface temperature and sea level, and Sentinel-5P for daily maps of pollutants such as nitrogen dioxide.</p>
<h2>Using the data</h2>
<p>Sentinel imagery is available through the Copernicus Data Space Ecosystem and its browser, as well as many third-party platforms. Typical uses include crop monitoring, flood mapping from radar, wildfire burn scars, ground deformation after earthquakes and tracking air pollution.</p>""",
    faq=[("Is Sentinel data free?", "Yes. All Copernicus Sentinel data is free and open, available through the Copernicus Data Space Ecosystem and other platforms."),
         ("How often does Sentinel-2 image a place?", "With two satellites, about every five days at the equator and more often at higher latitudes, though clouds can hide the ground."),
         ("Can Sentinel-1 see through clouds?", "Yes. It is a radar satellite, so it images day and night and through cloud cover."),
         ("Who operates the Sentinels?", "Copernicus is run by the European Commission; ESA builds the satellites and operates several, and EUMETSAT operates others.")],
    related=["landsat", "noaa-weather", "ground-track-vs-footprint", "turksat-gokturk"],
))

PAGES.append(dict(
    key="landsat", kind="k1", lang="en", path="/satellites/landsat/",
    title="Landsat Satellites: Landsat 8 & 9 Orbit, History & Data",
    desc="Landsat has imaged Earth since 1972. How Landsat 8 and 9 orbit at 705 km, their 16-day repeat, 30 m imagery, free data, and how to track them live.",
    h1="Landsat: the longest-running Earth observation record",
    intro="Since 1972 the Landsat satellites have photographed Earth's land surface without a break, building the longest continuous record of its kind. Today Landsat 8 and Landsat 9 fly in the same orbit at about 705 km.",
    facts=[("Orbit", "Sun-synchronous LEO, about 705 km"), ("Period", "about 99 min"), ("Inclination", "about 98.2°"),
           ("Repeat cycle", "16 days each, 8 days combined"), ("First launch", "1972 (Landsat 1)"), ("Operators", "NASA and USGS")],
    shot="1_live",
    body="""<h2>A 50-year record</h2>
<p>Landsat 1 launched in July 1972, originally called ERTS-1. Since then, a series of satellites has kept an almost unbroken record of Earth's land surface. NASA builds and launches the satellites; the US Geological Survey (USGS) operates them and archives the data. Because the record is so long and consistently calibrated, Landsat is the go-to source for measuring change over decades: urban growth, deforestation, glacier retreat, reservoir levels and farmland expansion.</p>
<h2>Landsat 8 and Landsat 9</h2>
<ul>
<li><b>Landsat 8</b> launched in February 2013.</li>
<li><b>Landsat 9</b> launched in September 2021, with a near-identical design.</li>
<li><b>Instruments:</b> the Operational Land Imager (OLI/OLI-2) collects visible, near-infrared and shortwave-infrared bands, and the Thermal Infrared Sensor (TIRS/TIRS-2) measures surface temperature.</li>
<li><b>Resolution:</b> about 30 m for most bands, 15 m for the panchromatic band and 100 m for thermal bands.</li>
<li><b>Swath:</b> about 185 km wide.</li>
</ul>
<h2>The orbit</h2>
<p>Both satellites fly a sun-synchronous orbit at about 705 km, inclined about 98.2°, crossing the equator around 10:00 local time on the way south. Each repeats its ground track every 16 days, and because they are spaced half a cycle apart, together they revisit any place every 8 days. The tracks follow a fixed grid of "paths" and "rows" called the Worldwide Reference System, which is how scenes are catalogued.</p>
<div class="table-scroll"><table>
<tr><th></th><th>Landsat 8/9</th><th>Sentinel-2</th></tr>
<tr><td>Altitude</td><td>about 705 km</td><td>about 790 km</td></tr>
<tr><td>Best resolution</td><td>15 m (pan), 30 m (multispectral)</td><td>10 m</td></tr>
<tr><td>Thermal band</td><td>yes</td><td>no</td></tr>
<tr><td>Combined revisit</td><td>8 days</td><td>about 5 days</td></tr>
</table></div>
<p>Many users combine Landsat and Sentinel-2 for more frequent clear-sky views; harmonised datasets exist for exactly that.</p>
<h2>Free data</h2>
<p>Since 2008 the entire Landsat archive has been free to download. USGS EarthExplorer is the main portal, and the data is also available on several cloud platforms. The open data policy led to a large increase in use and is often cited as a model for other programmes.</p>
<h2>How to track Landsat</h2>
<ol class="checks">
<li><b>Morning, north-south passes:</b> the sun-synchronous orbit brings the satellites over a given place at about the same local time, moving roughly north to south on the daytime side.</li>
<li><b>Predictable repeats:</b> the 16-day cycle means the same ground track returns exactly, so passes form a regular pattern.</li>
<li><b>Not a naked-eye target:</b> Landsat satellites are faint; follow them on a map.</li>
</ol>
<p>On OrbitGrid's live map you can tap an Earth-observation satellite like Landsat to see its ground track, altitude and data age; with a Pro region analysis you can count how often it crosses a chosen country or province over a period.</p>
<h2>What Landsat has shown</h2>
<p>Decades of Landsat images have documented the shrinking of the Aral Sea, the growth of cities such as Dubai and Las Vegas, deforestation in the Amazon and the retreat of mountain glaciers. Because each satellite is cross-calibrated with its predecessor, the measurements can be compared across generations.</p>
<h2>What comes next</h2>
<p>NASA and USGS are developing a follow-on mission, Landsat Next, intended to add more spectral bands and more frequent revisits, continuing the record into the 2030s.</p>""",
    faq=[("How often does Landsat image the same place?", "Each satellite repeats its track every 16 days; with Landsat 8 and 9 together, every 8 days."),
         ("Is Landsat data free?", "Yes. The full archive has been free since 2008, available from USGS EarthExplorer and cloud platforms."),
         ("What resolution is Landsat?", "About 30 m for most bands, 15 m panchromatic and 100 m thermal."),
         ("How high does Landsat orbit?", "About 705 km in a sun-synchronous orbit inclined about 98.2°.")],
    related=["sentinel", "noaa-weather", "ground-track-vs-footprint", "leo-meo-geo"],
))

PAGES.append(dict(
    key="turksat-gokturk", kind="k1", lang="en", path="/satellites/turksat-gokturk/",
    title="Turkish Satellites: Türksat, Göktürk, İMECE & RASAT",
    desc="Türkiye's satellites explained: Türksat communications satellites in geostationary orbit and Göktürk, RASAT and İMECE Earth-observation satellites in LEO.",
    h1="Turkish satellites: Türksat, Göktürk and İMECE",
    intro="Türkiye operates two very different kinds of satellite: Türksat communications satellites parked in geostationary orbit about 35,786 km up, and Earth-observation satellites such as Göktürk and İMECE in low sun-synchronous orbits.",
    facts=[("Communications", "Türksat series, geostationary, about 35,786 km"), ("Earth observation", "Göktürk-1, Göktürk-2, RASAT, İMECE in LEO"),
           ("EO orbit", "sun-synchronous, roughly 680-700 km"), ("Latest GEO", "Türksat 6A (2024)"), ("Latest EO", "İMECE (2023)")],
    shot="3_cities",
    body="""<h2>Two kinds of Turkish satellite</h2>
<p>Turkish satellites fall into two groups with completely different orbits. Communications satellites stay over one spot of the equator to serve TV, radio and data links, while Earth-observation satellites fly low and fast, sweeping over the whole planet to take images. On a satellite map they behave in opposite ways: one barely moves, the other crosses Türkiye in a few minutes.</p>
<h2>Türksat: communications in geostationary orbit</h2>
<p>Türksat A.Ş. operates the country's communications satellites. They sit in geostationary orbit, about 35,786 km above the equator, where one orbit takes one sidereal day, so each satellite appears fixed in the sky. That is why satellite dishes can point at one place permanently. Türksat's orbital slots include 31°E, 42°E and 50°E.</p>
<ul>
<li><b>Türksat 3A</b> (2008) and <b>Türksat 4A / 4B</b> (2014-2015) serve Türkiye, Europe, the Middle East and beyond.</li>
<li><b>Türksat 5A and 5B</b> (2021) added capacity, including high-throughput Ka-band on 5B.</li>
<li><b>Türksat 6A</b> (launched July 2024) is the first communications satellite developed largely in Türkiye.</li>
</ul>
<h2>Earth-observation satellites in low orbit</h2>
<ul>
<li><b>RASAT</b> (2011): a small observation satellite developed by TÜBİTAK UZAY, the first designed and built in Türkiye.</li>
<li><b>Göktürk-2</b> (2012): a high-resolution imaging satellite developed with TÜBİTAK and Turkish industry.</li>
<li><b>Göktürk-1</b> (2016): a sub-metre resolution military reconnaissance satellite.</li>
<li><b>İMECE</b> (April 2023): a domestically developed sub-metre imaging satellite by TÜBİTAK UZAY, launched on a SpaceX rideshare.</li>
</ul>
<p>These satellites use sun-synchronous orbits at roughly 680-700 km, crossing the equator at the same local time each day and passing over Türkiye a few times daily. Resolution figures and operating status change over time, so check official sources for the latest details.</p>
<h2>Tracking them</h2>
<p>Low-orbit observation satellites such as İMECE are catalogued like other satellites and can be followed on a live map, with passes that move roughly north-south over the country. Geostationary Türksat satellites are a different story: on a map they hang over the equator, so "tracking" them mainly means knowing their slot and pointing a dish.</p>
<p>OrbitGrid is built around low-Earth-orbit traffic, so geostationary communications satellites are not its focus. Where it is especially useful for Türkiye is grid analysis: you can select the whole country or any of its 81 provinces, split it into equal-area cells, and see which satellites pass over each province, how many unique satellites appear, how long cells are occupied and where the longest gaps are. Results can be shown in Türkiye time.</p>
<h2>The wider space programme</h2>
<p>Türksat controls its geostationary fleet from ground stations in Türkiye, while TÜBİTAK UZAY develops observation satellites and their ground systems. The Turkish Space Agency (TUA), founded in 2018, coordinates the national space programme, which includes further observation satellites and lunar mission studies.</p>
<h2>Why both orbits matter</h2>
<div class="table-scroll"><table>
<tr><th></th><th>Türksat (GEO)</th><th>Göktürk / İMECE (LEO)</th></tr>
<tr><td>Altitude</td><td>about 35,786 km</td><td>roughly 680-700 km</td></tr>
<tr><td>Period</td><td>one sidereal day</td><td>about 98 min</td></tr>
<tr><td>Purpose</td><td>broadcasting, communications</td><td>imaging, mapping</td></tr>
<tr><td>Coverage</td><td>a fixed wide region</td><td>the whole Earth over time</td></tr>
</table></div>""",
    faq=[("Where are Türksat satellites located?", "In geostationary orbit about 35,786 km above the equator, at orbital slots including 31°E, 42°E and 50°E."),
         ("What is İMECE?", "A sub-metre resolution Earth-observation satellite developed by TÜBİTAK UZAY and launched in April 2023 into a sun-synchronous low orbit."),
         ("Is Türksat 6A made in Türkiye?", "Yes, it is the first Turkish communications satellite developed largely domestically, launched in July 2024."),
         ("Can I see Türksat satellites move?", "No. Geostationary satellites stay fixed relative to the ground, which is why dishes do not need to move.")],
    related=["leo-meo-geo", "satellite-coverage-heatmap", "sentinel", "landsat"],
))

PAGES.append(dict(
    key="see-satellites-tonight", kind="k2", lang="en", path="/guides/see-satellites-tonight/",
    title="How to See Satellites Tonight: A Naked-Eye Guide",
    desc="How to see satellites with the naked eye tonight: the best times after sunset, where to look, how to tell a satellite from a plane, and which ones are brightest.",
    h1="How to see satellites tonight",
    intro="On any clear night, a patient observer can spot several satellites without binoculars. The trick is knowing when to look, where to look and what you are looking for.",
    facts=[],
    shot="1_live",
    body="""<h2>Why satellites are visible at all</h2>
<p>Satellites have no bright lights of their own. You see sunlight reflected from their solar panels and bodies. That gives one simple rule: you need to be in darkness while the satellite, hundreds of kilometres above you, is still in sunlight. This happens mostly in the first two hours after sunset and the last two hours before sunrise.</p>
<p>Later in the night, low satellites are in Earth's shadow and disappear. Higher satellites stay lit longer, and around midsummer at mid-to-high latitudes some satellites remain sunlit all night.</p>
<h2>Step by step</h2>
<ol class="checks">
<li><b>Pick a time</b> 45 minutes to 2 hours after sunset or before sunrise.</li>
<li><b>Find a dark spot</b> away from streetlights, and give your eyes about 10-15 minutes to adapt. Avoid looking at your phone at full brightness.</li>
<li><b>Look up, not at the horizon.</b> Satellites high overhead are closer and brighter; low ones are dimmed by thicker air.</li>
<li><b>Scan slowly.</b> You are looking for a steady star-like point moving smoothly, crossing a good part of the sky in a few minutes.</li>
<li><b>Use a prediction</b> for bright targets such as the ISS so you know the start time, direction and maximum elevation.</li>
</ol>
<h2>Satellite or aircraft?</h2>
<ul>
<li><b>Aircraft</b> blink, usually show red and green navigation lights, and often make sound.</li>
<li><b>Satellites</b> shine with a steady light, do not blink and move silently in a straight line.</li>
<li><b>Fading out:</b> a satellite can dim and vanish in mid-sky as it enters Earth's shadow. Aircraft do not do that.</li>
<li><b>Brief flashes</b> can come from satellites catching the Sun at a particular angle, then fading again.</li>
</ul>
<h2>The easiest targets</h2>
<div class="table-scroll"><table>
<tr><th>Object</th><th>Typical brightness</th><th>Notes</th></tr>
<tr><td>ISS</td><td>very bright, up to about mag -4</td><td>unmistakable, up to about 6 minutes per pass</td></tr>
<tr><td>Tiangong</td><td>bright</td><td>best seen from lower and mid latitudes</td></tr>
<tr><td>Starlink train</td><td>moderate</td><td>only for a few days after a launch</td></tr>
<tr><td>Hubble</td><td>moderate</td><td>only from lower latitudes</td></tr>
<tr><td>Rocket bodies, older satellites</td><td>faint to moderate</td><td>many random passes on any night</td></tr>
</table></div>
<h2>Seasons and latitude</h2>
<p>A satellite's orbital inclination limits where it can be seen. The ISS, at 51.6°, is visible from most populated places, but Hubble, at 28.5°, is rarely visible from northern Europe. Seasons matter too: around the summer solstice, short nights mean satellites stay lit for longer, which brings more visible passes but a shorter dark window; in winter the dark window is long but low satellites fall into shadow sooner.</p>
<h2>Using an app</h2>
<p>A live map shows what is overhead right now, and a pass prediction tells you exactly when something will rise. OrbitGrid shows the live positions of thousands of satellites computed from current CelesTrak data, and its Pro observer prediction lists passes for your location with direction, elevation and range. For bright naked-eye viewing, focus on high-elevation passes in twilight.</p>
<h2>Photographing satellites</h2>
<p>With a camera on a tripod, a wide lens and exposures of 10-30 seconds, satellites appear as thin lines across the star field. A predicted pass lets you frame the right part of the sky in advance.</p>""",
    faq=[("What time is best to see satellites?", "About 45 minutes to 2 hours after sunset or before sunrise, when your sky is dark but satellites overhead are still sunlit."),
         ("Do I need a telescope?", "No. The brightest satellites are easy to see with the naked eye. Binoculars help for fainter ones; telescopes are too narrow to follow fast passes."),
         ("Why did the satellite suddenly disappear?", "It entered Earth's shadow. Satellites only shine while lit by the Sun."),
         ("How many satellites can I see in one night?", "From a dark site in twilight, often several to a dozen or more, depending on your location, the season and how long you watch.")],
    related=["iss", "starlink-train", "satellite-pass-prediction", "tiangong"],
))

PAGES.append(dict(
    key="starlink-train", kind="k2", lang="en", path="/guides/starlink-train/",
    title="Starlink Train: What It Is & How to See It Tonight",
    desc="What the Starlink train of lights is, why it only appears after launches, how long it stays visible and how to predict when to see a Starlink train tonight.",
    h1="The Starlink train: what it is and how to see it",
    intro="A string of bright dots moving across the sky in single file is almost always a freshly launched batch of Starlink satellites. The 'train' only lasts a few days, so timing is everything.",
    facts=[],
    shot="1_live",
    body="""<h2>What you are seeing</h2>
<p>SpaceX launches Starlink satellites in batches of a few dozen on a single rocket. After separation they drift apart slowly, still following almost the same orbit, so from the ground they appear as a line of points moving one behind another. Each satellite then uses its electric thrusters to climb from its low release orbit to its working altitude, a process that takes weeks.</p>
<p>In those first days the satellites are lower, closer together and oriented so that their flat surfaces reflect a lot of sunlight. That combination makes the train bright and striking. As they climb, separate and switch to their operational attitude, the line stretches, gaps open, and they become much fainter.</p>
<h2>How long a train lasts</h2>
<ul>
<li><b>First 1-3 days:</b> tight, bright line; the most impressive view.</li>
<li><b>Up to about one to two weeks:</b> the line spreads out into a loose chain of fainter dots.</li>
<li><b>After that:</b> the satellites are spread around their orbit plane and visible only individually, if at all.</li>
</ul>
<p>Exact visibility depends on the launch, the orbit, the season and your latitude, so treat these as rough guides.</p>
<h2>How to see a Starlink train tonight</h2>
<ol class="checks">
<li><b>Check for a recent launch.</b> SpaceX launches Starlink batches frequently; a launch in the past few days is your best chance.</li>
<li><b>Get a prediction for that batch.</b> New satellites need fresh orbital elements; early predictions use preliminary data and are refined over the first days.</li>
<li><b>Watch in twilight.</b> Trains are visible in the hours after sunset or before sunrise when they are sunlit and you are in darkness.</li>
<li><b>Look along the predicted path</b> a few minutes early, and keep watching: a train can take several minutes to pass completely.</li>
<li><b>Watch for the fade.</b> Satellites at the front of the line may vanish into Earth's shadow one by one.</li>
</ol>
<h2>Predictions for new launches</h2>
<p>Right after a launch, the official catalogue may not yet have separate orbital elements for each satellite. CelesTrak publishes supplemental data for recent launches, including operator-supplied elements, to fill that gap. Predictions improve as the objects are tracked and identified, so check again close to the viewing time. Because the satellites are manoeuvring while raising their orbits, older elements become inaccurate quickly.</p>
<h2>On a map</h2>
<p>On a live satellite map, a new batch appears as a cluster of closely spaced points on the same ground track, gradually stretching along it. In OrbitGrid, the Starlink group on the live map shows how the constellation fills in, and tapping a satellite reveals its current altitude, so you can see whether it is still low and climbing or already in its operational shell. The data age is shown too, which matters for fresh launches.</p>
<h2>Is it a UFO?</h2>
<p>Starlink trains have caused many UFO reports because a moving line of lights is unfamiliar. The signs are consistent: steady lights, no sound, constant speed, equal spacing and the same path, often fading out near the same point in the sky as each satellite enters Earth's shadow.</p>""",
    faq=[("Why do Starlink satellites look like a train?", "They are released together from one rocket and initially follow nearly the same orbit, so they pass one behind another along the same path."),
         ("How long after a launch can I see the train?", "It is brightest in the first one to three days and usually fades and spreads out within about one to two weeks."),
         ("Can I see Starlink trains every night?", "No. Only after recent launches, and only when the batch passes over your area in twilight."),
         ("Are Starlink trains dangerous?", "No. They are ordinary satellites raising their orbits. They pose no risk to people on the ground.")],
    related=["starlink", "see-satellites-tonight", "satellite-pass-prediction", "tle-and-sgp4"],
))

PAGES.append(dict(
    key="leo-meo-geo", kind="k2", lang="en", path="/guides/leo-meo-geo/",
    title="LEO vs MEO vs GEO: Satellite Orbits Explained",
    desc="LEO vs MEO vs GEO explained: altitudes, orbital periods, speeds, signal delay and typical uses, plus sun-synchronous, polar and highly elliptical orbits.",
    h1="LEO vs MEO vs GEO: the main types of orbit",
    intro="Satellites are grouped by how high they fly, and altitude decides almost everything else: how long an orbit takes, how fast the satellite moves, how much of Earth it sees and how long signals take.",
    facts=[],
    shot="4_dashboard",
    body="""<h2>The three main regions</h2>
<div class="table-scroll"><table>
<tr><th></th><th>LEO</th><th>MEO</th><th>GEO</th></tr>
<tr><td>Altitude</td><td>about 160-2,000 km</td><td>about 2,000-35,786 km</td><td>35,786 km</td></tr>
<tr><td>Period</td><td>about 88-127 min</td><td>about 2-24 h (GPS about 12 h)</td><td>one sidereal day (23 h 56 min)</td></tr>
<tr><td>Speed</td><td>about 7-7.8 km/s</td><td>about 3.9 km/s for GPS</td><td>about 3.07 km/s</td></tr>
<tr><td>Examples</td><td>ISS, Starlink, Hubble, Earth observation</td><td>GPS, Galileo, GLONASS</td><td>TV broadcast, GOES, Meteosat</td></tr>
</table></div>
<h2>Low Earth orbit (LEO)</h2>
<p>Most active satellites are in LEO. Being close to Earth brings sharp imagery, low signal delay and cheaper launches. The downsides: each satellite sees only a small area and passes overhead in minutes, so continuous coverage needs many satellites, which is why broadband constellations number in the hundreds or thousands. Below about 500-600 km, atmospheric drag pulls dead satellites down within years; higher up, debris can stay for decades or centuries.</p>
<h3>Special LEO orbits</h3>
<ul>
<li><b>Polar orbits</b> (inclination near 90°) cross both poles, so the satellite eventually sees the whole planet. Iridium and OneWeb use near-polar orbits.</li>
<li><b>Sun-synchronous orbits</b> (about 96°-99°, retrograde) are tilted so the orbit plane turns about one degree a day, keeping pace with the Sun. The satellite passes each place at the same local solar time, ideal for imaging. Landsat, Sentinel-2 and NOAA weather satellites use them.</li>
<li><b>Mid-inclination orbits</b> such as the ISS's 51.6° or Starlink's 53° shells concentrate time over populated mid-latitudes.</li>
</ul>
<h2>Medium Earth orbit (MEO)</h2>
<p>MEO is home to navigation constellations. GPS flies at about 20,200 km with a period of about 12 hours; each satellite sees a large part of Earth, so a constellation of around 24-30 satellites covers the globe. The region includes the Van Allen radiation belts, which designers must account for. Some broadband systems also use MEO, around 8,000 km, as a middle ground between LEO and GEO.</p>
<h2>Geostationary orbit (GEO)</h2>
<p>At 35,786 km above the equator, a satellite moving eastward completes one orbit per sidereal day and stays over the same point on the ground. Dishes can be fixed, and three satellites can cover almost all of Earth except the polar regions. The drawback is distance: a signal going up and back down takes about a quarter of a second, noticeable in two-way conversations. Geosynchronous orbits with some inclination trace a figure-eight in the sky instead of staying still.</p>
<h2>Other orbits</h2>
<ul>
<li><b>Highly elliptical orbits</b> such as Molniya (about 63.4° inclination, period about 12 hours) spend most of their time high over one hemisphere, useful for high latitudes.</li>
<li><b>Lagrange points</b> such as Sun-Earth L2, where the James Webb Space Telescope works, are not Earth orbits at all.</li>
</ul>
<h2>Signal delay at a glance</h2>
<p>Light travels about 300,000 km per second. A straight up-and-down path to LEO adds only a few milliseconds; to GEO about 240 ms for the ground-satellite-ground trip. Real-world latency adds routing and processing on top.</p>
<h2>Seeing the difference on a map</h2>
<p>On a live map, LEO satellites race across with wavy ground tracks, MEO satellites crawl, and GEO satellites stand still. OrbitGrid focuses on the busy LEO traffic, including Starlink, OneWeb, Iridium, the ISS and Earth-observation satellites, and also shows GPS. Use the free orbit calculator on this site to see how period and speed change with altitude.</p>""",
    faq=[("What altitude is low Earth orbit?", "Roughly 160 km up to about 2,000 km. Most active satellites, including the ISS and Starlink, are in LEO."),
         ("Is GPS in LEO or MEO?", "MEO. GPS satellites orbit at about 20,200 km with a period of about 12 hours."),
         ("Why do geostationary satellites not move?", "At 35,786 km over the equator, their orbit takes one sidereal day, the same time Earth takes to rotate, so they stay over one spot."),
         ("Which orbit has the lowest latency?", "LEO, because the satellite is closest. GEO adds about a quarter of a second for a ground-satellite-ground trip.")],
    related=["gps", "turksat-gokturk", "ground-track-vs-footprint", "starlink"],
))

PAGES.append(dict(
    key="tle-and-sgp4", kind="k2", lang="en", path="/guides/tle-and-sgp4/",
    title="What Is a TLE? Two-Line Elements and SGP4 Explained",
    desc="What a TLE (two-line element set) is, what each field means, how the SGP4 model turns it into satellite positions, and how accurate those predictions are.",
    h1="What is a TLE? Two-line elements and SGP4",
    intro="Almost every satellite tracker, from simple websites to professional tools, starts from the same data: a two-line element set (TLE) and the SGP4 model that turns it into a position at any moment.",
    facts=[],
    shot="4_dashboard",
    body="""<h2>A TLE in one sentence</h2>
<p>A two-line element set is a compact text record, usually two lines of 69 characters often with a name line on top, that describes a satellite's orbit at a specific moment called the <b>epoch</b>. The format dates back to the punched-card era and is still distributed today by the US Space Force through Space-Track and redistributed by CelesTrak.</p>
<h2>What is inside</h2>
<div class="table-scroll"><table>
<tr><th>Field</th><th>Meaning</th></tr>
<tr><td>Catalogue number</td><td>The NORAD ID of the object, e.g. 25544 for the ISS</td></tr>
<tr><td>International designator</td><td>Launch year, launch number and piece</td></tr>
<tr><td>Epoch</td><td>The time the elements refer to (year and fractional day)</td></tr>
<tr><td>Inclination</td><td>Tilt of the orbit relative to the equator, in degrees</td></tr>
<tr><td>RAAN</td><td>Right ascension of the ascending node: where the orbit crosses the equator going north</td></tr>
<tr><td>Eccentricity</td><td>How elliptical the orbit is (0 = circular)</td></tr>
<tr><td>Argument of perigee</td><td>Where in the orbit the lowest point lies</td></tr>
<tr><td>Mean anomaly</td><td>Where the satellite is along the orbit at the epoch</td></tr>
<tr><td>Mean motion</td><td>Revolutions per day, about 15.5 for the ISS</td></tr>
<tr><td>B* (drag term)</td><td>How strongly atmospheric drag affects the object</td></tr>
<tr><td>Checksum</td><td>A last digit per line to catch transmission errors</td></tr>
</table></div>
<p>These are <b>mean elements</b>: averaged values fitted to a particular model, not an instantaneous snapshot. That is why a TLE should be used with the model it was made for.</p>
<h2>What SGP4 does</h2>
<p>SGP4 (Simplified General Perturbations 4) is the orbit model that matches TLEs. Given a TLE and a time, it computes the satellite's position and velocity, accounting for the main effects that disturb a simple Kepler orbit: Earth's flattening, atmospheric drag and, through its deep-space extension (SDP4), the Sun and Moon for orbits with periods over about 225 minutes. It was documented in 1980 in Spacetrack Report No. 3, and an updated reference version was published by Vallado and colleagues in 2006.</p>
<p>SGP4 outputs coordinates in a frame called TEME, which trackers convert to latitude, longitude and altitude, or to azimuth and elevation for an observer.</p>
<h2>How accurate is it?</h2>
<ul>
<li><b>Near the epoch:</b> errors for typical LEO objects are usually around a kilometre or so.</li>
<li><b>Over time:</b> errors grow, often by a few kilometres per day, faster for low satellites affected by drag and during high solar activity.</li>
<li><b>Manoeuvres:</b> if a satellite fires its thrusters after the epoch, the TLE is simply out of date until new elements are published.</li>
</ul>
<p>For naked-eye pass prediction, a TLE that is a few days old is usually fine; for precise work, use the newest data available.</p>
<h2>Beyond the classic format</h2>
<p>The five-digit catalogue number tops out at 99,999, and the catalogue is approaching that limit. CelesTrak and Space-Track therefore also publish the same "general perturbations" data in the CCSDS Orbit Mean-Elements Message (OMM) format, as XML, JSON or CSV, which supports larger catalogue numbers. The values still feed SGP4 in the same way.</p>
<h2>How trackers use it</h2>
<p>A live map downloads current elements, runs SGP4 for every satellite many times per second and draws the results. OrbitGrid works exactly this way: it uses CelesTrak data, recomputes positions with SGP4 on every frame, and shows each satellite's data source and age, along with a note on SGP4's accuracy limits. Tap a satellite to see the orbital elements described above.</p>""",
    faq=[("What does TLE stand for?", "Two-line element set: two lines of text that describe a satellite's orbit at a given epoch, used with the SGP4 model."),
         ("Where can I get TLEs?", "CelesTrak publishes them freely, along with the OMM format. The original source is the US Space Force via Space-Track."),
         ("How often are TLEs updated?", "Many objects get new elements roughly daily or several times a week; manoeuvring satellites like the ISS may be updated more often."),
         ("Can I use TLEs with another orbit model?", "Not reliably. TLEs are mean elements fitted to SGP4, so other models give worse results.")],
    related=["satellite-pass-prediction", "ground-track-vs-footprint", "space-debris", "best-satellite-tracker-apps"],
))

PAGES.append(dict(
    key="satellite-pass-prediction", kind="k2", lang="en", path="/guides/satellite-pass-prediction/",
    title="Satellite Pass Predictions: How They Work & How to Read Them",
    desc="How satellite pass predictions work: rise and set times, azimuth, maximum elevation, range and visibility, why predictions change, and how to use them well.",
    h1="Satellite pass predictions explained",
    intro="A pass prediction tells you when a satellite will rise above your horizon, where it will be highest and when it will set. Reading one correctly is the difference between seeing the ISS and staring at the wrong part of the sky.",
    facts=[],
    shot="5_timeline",
    body="""<h2>What a pass is</h2>
<p>A pass is the period during which a satellite is above your local horizon. For a low-Earth-orbit satellite this lasts from a few minutes to around 10-15 minutes, depending on altitude and how close the ground track comes to you. Higher satellites stay up longer; GPS satellites can be above the horizon for hours.</p>
<h2>The numbers in a prediction</h2>
<ul>
<li><b>Rise time (AOS):</b> when the satellite crosses above the horizon or a chosen elevation mask.</li>
<li><b>Maximum elevation:</b> the highest angle above the horizon during the pass, from 0° (horizon) to 90° (straight overhead). Higher is better.</li>
<li><b>Azimuth:</b> the compass direction, measured clockwise from north (90° east, 180° south, 270° west), at rise, peak and set.</li>
<li><b>Set time (LOS):</b> when it drops below the horizon or mask.</li>
<li><b>Range:</b> the straight-line distance from you to the satellite. It is smallest at maximum elevation.</li>
</ul>
<h2>Visible passes vs radio passes</h2>
<p>A satellite can be above your horizon without being visible. For a naked-eye sighting three conditions must hold at once:</p>
<ol class="checks">
<li><b>The satellite is above your horizon</b>, ideally well above 10-20° to clear buildings and haze.</li>
<li><b>The satellite is sunlit</b>, not in Earth's shadow.</li>
<li><b>Your sky is dark</b>, roughly with the Sun several degrees below the horizon.</li>
</ol>
<p>Radio users only need the first condition, which is why radio passes happen day and night while visible passes cluster around dusk and dawn.</p>
<h2>How predictions are computed</h2>
<p>The tracker takes the satellite's latest orbital elements, propagates its orbit with SGP4 through the time window, and at each step converts the position to elevation and azimuth as seen from your coordinates. It finds the moments the satellite crosses the horizon or mask, the peak, and, for visible passes, checks Earth's shadow and the Sun's altitude at your site.</p>
<h2>Why predictions change</h2>
<ul>
<li><b>Older data:</b> errors grow with the age of the orbital elements, so a pass predicted a week ahead can shift by seconds to minutes. Refresh close to the time.</li>
<li><b>Manoeuvres:</b> the ISS and other stations reboost or dodge debris; a new burn changes future passes.</li>
<li><b>Drag:</b> during strong solar activity the upper atmosphere expands and low satellites slow down faster than predicted.</li>
<li><b>Your location:</b> even a few tens of kilometres can change elevation and timing noticeably for high passes.</li>
</ul>
<h2>Tips for using predictions</h2>
<ol class="checks">
<li><b>Prefer high passes</b>: above about 40° the satellite is brighter, closer and easier to find.</li>
<li><b>Be outside early</b>: the satellite rises faint near the horizon and brightens toward the peak.</li>
<li><b>Know your compass directions</b> before the pass starts.</li>
<li><b>Check the time zone</b>: many tools show UTC by default.</li>
</ol>
<h2>Predictions in OrbitGrid</h2>
<p>OrbitGrid Pro includes visible-pass prediction for a ground observer, listing the direction, elevation and range for each pass. Because it shows the age of the CelesTrak data behind each satellite, you can tell how fresh a prediction is, and times can be shown in UTC, Türkiye time or your device's time zone. For region-level questions such as "how many satellites crossed this province today", its grid analysis is the better tool.</p>""",
    faq=[("What does maximum elevation mean in a pass prediction?", "The highest angle the satellite reaches above your horizon during the pass. 90° is straight overhead; under about 10° it is often hidden by obstacles."),
         ("Why can't I see a satellite during a predicted pass?", "It may be in Earth's shadow, your sky may be too bright, or the pass may be too low. Radio passes include times when the satellite is not visible."),
         ("How far ahead are predictions reliable?", "For naked-eye viewing, a few days ahead is usually fine; refresh close to the time, especially for the ISS."),
         ("What is an elevation mask?", "A minimum elevation, such as 10°, below which the tool ignores the satellite because terrain or buildings usually block it.")],
    related=["see-satellites-tonight", "tle-and-sgp4", "iss", "ground-track-vs-footprint"],
))

PAGES.append(dict(
    key="ground-track-vs-footprint", kind="k2", lang="en", path="/guides/ground-track-vs-footprint/",
    title="Ground Track vs Footprint: Satellite Map Terms Explained",
    desc="Ground track vs footprint vs swath: what each satellite map term means, why tracks shift west every orbit, and how footprint size grows with altitude.",
    h1="Ground track vs footprint vs swath",
    intro="Satellite maps draw lines and circles that are easy to misread. The ground track shows where a satellite is overhead, the footprint shows where it is above the horizon, and the swath shows what an instrument actually sees.",
    facts=[],
    shot="1_live",
    body="""<h2>Ground track</h2>
<p>The ground track is the path traced on Earth's surface by the point directly below the satellite, called the sub-satellite point. On a flat map, a circular orbit usually appears as a sine-like wave between the latitudes equal to its inclination: up to 51.6° north and south for the ISS, close to the poles for polar orbiters.</p>
<h3>Why tracks shift west</h3>
<p>While the satellite completes one orbit, Earth rotates underneath it by about 0.25° of longitude per minute. For the ISS, with an orbit of about 92-93 minutes, the next track crosses the equator about 23° further west. Over a day the tracks weave a mesh covering all longitudes between its latitude limits.</p>
<h3>Repeating tracks</h3>
<p>Some orbits are designed so the tracks repeat exactly. Landsat 8 and 9 repeat every 16 days; GPS satellites, orbiting twice per sidereal day, retrace nearly the same track every day. Geostationary satellites have a ground track that is just a point on the equator.</p>
<h2>Footprint (visibility circle)</h2>
<p>The footprint is the area on the ground from which the satellite is above the horizon, or above a chosen minimum elevation. It is roughly a circle centred on the sub-satellite point, and its size depends on altitude.</p>
<div class="table-scroll"><table>
<tr><th>Satellite</th><th>Altitude</th><th>Footprint radius at 0° elevation</th><th>at 10° elevation</th></tr>
<tr><td>ISS</td><td>about 420 km</td><td>about 2,250 km</td><td>about 1,400 km</td></tr>
<tr><td>Starlink (typical)</td><td>about 550 km</td><td>about 2,550 km</td><td>about 1,700 km</td></tr>
<tr><td>Iridium</td><td>about 780 km</td><td>about 3,000 km</td><td>about 2,100 km</td></tr>
<tr><td>GEO</td><td>35,786 km</td><td>about 9,000 km (about 42% of Earth)</td><td>somewhat smaller</td></tr>
</table></div>
<p>Values are approximate for a spherical Earth. A communications system uses its own minimum elevation (Starlink terminals, for example, work well above a certain angle), so its practical footprint is smaller than the horizon circle.</p>
<h2>Swath</h2>
<p>An imaging or radar instrument sees only a strip along the ground track called the swath. It is much narrower than the footprint: about 185 km for Landsat, about 290 km for Sentinel-2, and only a few kilometres to tens of kilometres for very high-resolution cameras. A satellite can be above your horizon without being able to image you.</p>
<h2>Which one answers your question?</h2>
<ul>
<li><b>"Is it overhead now?"</b> Use the ground track and sub-satellite point.</li>
<li><b>"Can I see or contact it?"</b> Use the footprint with an elevation mask, or a pass prediction.</li>
<li><b>"Will it photograph my area?"</b> Use the swath and the operator's acquisition plan.</li>
<li><b>"How often does it cross my region?"</b> Use a ground-track based region analysis.</li>
</ul>
<h2>On OrbitGrid's map</h2>
<p>Tap a satellite in OrbitGrid to draw its ground track along with its altitude, speed and orbital elements. The region and grid analysis works from the sub-satellite point: it records which satellite enters and leaves which cell of the area you chose, to the millisecond, which is a precise, track-based way to measure how often a region is overflown.</p>""",
    faq=[("What is a satellite ground track?", "The path on Earth's surface directly beneath the satellite. It shows where the satellite is overhead at each moment."),
         ("Why does the ground track move west each orbit?", "Earth rotates eastward under the orbit, about 23° of longitude during one ISS orbit, so each new track starts further west."),
         ("How big is the ISS footprint?", "About 2,250 km in radius to the horizon, or about 1,400 km if you require at least 10° elevation."),
         ("Is the footprint the same as what the satellite sees?", "No. Imaging instruments see only a narrow swath, often 100-300 km wide or less.")],
    related=["satellite-coverage-heatmap", "leo-meo-geo", "satellite-pass-prediction", "landsat"],
))

PAGES.append(dict(
    key="satellite-coverage-heatmap", kind="k2", lang="en", path="/guides/satellite-coverage-heatmap/",
    title="Satellite Coverage Heatmap: Pass Analysis by Region & Grid",
    desc="How to analyse satellite passes over a country, province or area with a grid: equal-area cells, pass counts, unique satellites, occupied time and coverage gaps.",
    h1="Satellite coverage heatmaps: analysing passes over a region",
    intro="A live map shows where satellites are right now. A coverage heatmap answers a different question: over hours or days, how often do satellites cross each part of a region, and where are the gaps?",
    facts=[],
    shot="2_heatmap",
    body="""<h2>Why analyse by region</h2>
<p>Questions like "how many Starlink satellites crossed this province today?", "when is this area overflown least?" or "does a polar constellation cover the north better than the south?" cannot be answered by watching a map. You need to divide the area into pieces, propagate every satellite through the time window and record when each one is over each piece.</p>
<h2>Step 1: choose the region</h2>
<ul>
<li><b>A country</b>, for a national overview.</li>
<li><b>Provinces or states</b>, to compare administrative areas. Türkiye's 81 provinces are a typical example.</li>
<li><b>A drawn area</b>, for a farm, a city, a coastline or a test range.</li>
</ul>
<h2>Step 2: choose the grid</h2>
<p>There are two common ways to split a region into cells:</p>
<ul>
<li><b>Equal-area cells</b> of a fixed size in km. Every cell covers the same ground area, so counts are directly comparable. Plain latitude/longitude grids do not have this property, because degrees of longitude shrink toward the poles.</li>
<li><b>Rows × columns</b>, which splits the bounding box into a fixed number of cells. It is quick and convenient for small or regular areas.</li>
</ul>
<p>Smaller cells give more detail but more computation and noisier results over short periods; larger cells smooth things out.</p>
<h2>Step 3: choose the metrics</h2>
<div class="table-scroll"><table>
<tr><th>Metric</th><th>What it tells you</th></tr>
<tr><td>Passes</td><td>How many times any satellite entered the cell</td></tr>
<tr><td>Unique satellites</td><td>How many different satellites crossed it</td></tr>
<tr><td>Occupied time</td><td>How long at least one satellite was over the cell</td></tr>
<tr><td>Longest gap</td><td>The longest stretch with no satellite overhead</td></tr>
</table></div>
<h2>Reading the heatmap</h2>
<p>Patterns follow orbital mechanics. Satellites spend more time near the latitude matching their inclination, because that is where their ground track turns around. A 53° Starlink shell therefore produces a stronger band near 50°-53° latitude than near the equator, while near-polar constellations like Iridium and OneWeb grow denser toward the poles. Over short windows you will also see stripes along individual ground tracks; these smooth out over longer periods as tracks shift west each orbit.</p>
<h2>Live vs cumulative</h2>
<p>A <b>live activity</b> heatmap shows which cells are occupied at the current moment of a playback, useful for understanding how a constellation sweeps across. A <b>cumulative</b> heatmap adds everything up over the whole window, which is what you need for comparisons and reports.</p>
<h2>How OrbitGrid does it</h2>
<p>Grid analysis is what this app was built for. You select Türkiye, any of its 81 provinces, another country or a drawn area, choose equal-area km cells or a rows × columns grid, and the app records which satellite enters and leaves which cell, to the millisecond. It shows live and cumulative heatmaps of passes, unique satellites or duration with playback, plus per-province results, coverage gaps, constellation and region comparisons. Results can be exported as CSV, JSON, GeoJSON, GPX, a PNG map or a PDF report. Region and grid selection and playback are free; analyses and exports need the Pro subscription.</p>
<h2>Limits to keep in mind</h2>
<p>This kind of analysis is based on the sub-satellite point crossing a cell, computed with SGP4 from public orbital elements. It is not the same as radio coverage or imaging capability, which depend on antennas, elevation masks and instrument swaths, and accuracy decreases for long windows as the data ages.</p>""",
    faq=[("What is a satellite coverage heatmap?", "A map of a region divided into cells, coloured by how often or how long satellites passed over each cell during a time window."),
         ("Why use equal-area cells?", "So every cell covers the same ground area and counts can be compared fairly, unlike latitude/longitude grids whose cells shrink toward the poles."),
         ("Why are some latitudes busier than others?", "Satellites linger near the latitude matching their inclination, where their ground track turns, so those bands get more passes."),
         ("Does a pass mean the satellite can serve that area?", "Not necessarily. A pass means it was overhead; service or imaging depends on antennas, elevation limits and sensors.")],
    related=["ground-track-vs-footprint", "starlink", "oneweb", "turksat-gokturk"],
))

PAGES.append(dict(
    key="space-debris", kind="k2", lang="en", path="/guides/space-debris/",
    title="Space Debris: How Much Junk Is in Orbit & Why It Matters",
    desc="What space debris is, how many objects are tracked, the collisions and tests that created the most fragments, Kessler syndrome, and how debris is being reduced.",
    h1="Space debris: the crowded orbits above us",
    intro="Alongside working satellites, Earth's orbit holds dead spacecraft, spent rocket stages and millions of fragments. Most of it is too small to see, but at orbital speeds even a small piece can destroy a satellite.",
    facts=[],
    shot="1_live",
    body="""<h2>What counts as space debris</h2>
<p>Space debris is any human-made object in orbit that no longer serves a purpose: defunct satellites, upper stages of rockets, parts released during missions, and fragments from explosions and collisions. Even flakes of paint and solid rocket motor particles count.</p>
<h2>How much is up there</h2>
<p>Surveillance networks track tens of thousands of objects, generally those larger than about 5-10 cm in low orbit. Only a minority of them are working satellites. ESA's statistical models estimate far more that cannot be tracked individually:</p>
<ul>
<li><b>Tens of thousands</b> of objects larger than 10 cm.</li>
<li><b>Around a million</b> pieces between 1 and 10 cm.</li>
<li><b>Over a hundred million</b> pieces between 1 mm and 1 cm.</li>
</ul>
<p>These are model estimates and are revised regularly; ESA's annual Space Environment Report gives the current figures.</p>
<h2>Why small pieces are dangerous</h2>
<p>In low Earth orbit, objects move at about 7-8 km/s, and two objects can meet at combined speeds above 10 km/s. At those speeds a 1 cm fragment carries energy comparable to a small explosive, and a 10 cm object can break up a satellite. Shielding protects crewed modules against the smallest particles; larger tracked objects must be avoided.</p>
<h2>Events that created the most fragments</h2>
<div class="table-scroll"><table>
<tr><th>Year</th><th>Event</th></tr>
<tr><td>2007</td><td>A Chinese anti-satellite test destroyed the Fengyun-1C weather satellite, creating thousands of trackable fragments.</td></tr>
<tr><td>2009</td><td>The first accidental collision between two intact satellites: Iridium 33 and the defunct Cosmos 2251.</td></tr>
<tr><td>2021</td><td>A Russian anti-satellite test destroyed Kosmos 1408, forcing the ISS crew to shelter.</td></tr>
</table></div>
<p>Rocket stages exploding from leftover fuel or batteries have also been a major source over the decades.</p>
<h2>Kessler syndrome</h2>
<p>In 1978 NASA scientists Donald Kessler and Burton Cour-Palais described a scenario in which the density of objects becomes high enough that collisions create fragments that cause further collisions, a cascade that could make some orbits hazardous for generations. Whether and where this is already happening is debated, but the idea drives today's mitigation rules.</p>
<h2>How debris is managed</h2>
<ol class="checks">
<li><b>Tracking and warnings:</b> operators receive conjunction alerts and move satellites when the collision risk is too high. The ISS performs debris-avoidance manoeuvres from time to time, and large constellations manoeuvre autonomously very often.</li>
<li><b>Deorbiting at end of life:</b> guidelines long called for removal within 25 years; the US FCC now requires LEO satellites it licenses to deorbit within five years after mission end, and ESA promotes a "Zero Debris" approach.</li>
<li><b>Passivation:</b> venting fuel and discharging batteries so stages do not explode.</li>
<li><b>Low orbits:</b> below about 500-600 km, drag clears objects within years, which is one reason broadband constellations fly low.</li>
<li><b>Active removal:</b> missions to capture and deorbit large debris are being developed and demonstrated.</li>
</ol>
<h2>Seeing debris on a map</h2>
<p>Public catalogues such as CelesTrak include groups of debris and rocket bodies in addition to active satellites, and trackers compute their positions with SGP4 just like working satellites. OrbitGrid focuses on active groups such as Starlink, OneWeb, Iridium, GPS, the ISS, weather and Earth-observation satellites; the same orbital mechanics, including ground tracks and pass timing, apply to debris.</p>""",
    faq=[("How many pieces of space debris are there?", "Tens of thousands are tracked; ESA models estimate around a million pieces larger than 1 cm and over a hundred million larger than 1 mm."),
         ("Can space debris fall on people?", "Large objects sometimes survive re-entry, but most debris burns up and the risk to any individual is extremely small."),
         ("What is Kessler syndrome?", "A cascade in which collisions create debris that causes more collisions, potentially making some orbits unusable for a long time."),
         ("Does the ISS dodge debris?", "Yes. It performs avoidance manoeuvres when a tracked object's predicted approach is too close.")],
    related=["tle-and-sgp4", "leo-meo-geo", "iridium", "starlink"],
))

PAGES.append(dict(
    key="best-satellite-tracker-apps", kind="k2", lang="en", path="/guides/best-satellite-tracker-apps/",
    title="Best Satellite Tracker Apps: How to Choose the Right One",
    desc="How to choose a satellite tracker app: web maps, sky-view apps, pass predictors and analysis tools compared by data, accuracy, features and platform.",
    h1="How to choose a satellite tracker app",
    intro="Satellite trackers range from a simple world map in a browser to professional analysis software. The best one depends on whether you want to look up at the sky, follow satellites on a map or analyse coverage over a region.",
    facts=[],
    shot="4_dashboard",
    body="""<h2>Four kinds of tracker</h2>
<div class="table-scroll"><table>
<tr><th>Type</th><th>Best for</th><th>Typical strengths</th><th>Typical limits</th></tr>
<tr><td>Web maps</td><td>Quick look at where a satellite is</td><td>No install, any device</td><td>Fewer tools, depends on connection</td></tr>
<tr><td>Sky-view apps</td><td>Spotting satellites by eye</td><td>Point your phone at the sky, AR overlays, alerts</td><td>Focus on visibility, less on maps and data</td></tr>
<tr><td>Pass predictors</td><td>Planning observations or radio contacts</td><td>Accurate rise/peak/set times, azimuth, elevation</td><td>Little context beyond the pass</td></tr>
<tr><td>Analysis tools</td><td>Coverage and statistics over a region</td><td>Grids, heatmaps, comparisons, exports</td><td>More to learn, advanced features often paid</td></tr>
</table></div>
<p>Many apps mix these, so look at what each does best rather than at its category label.</p>
<h2>What to check before choosing</h2>
<ol class="checks">
<li><b>Data source and age.</b> Good trackers state where orbital data comes from (CelesTrak or Space-Track) and how old it is. Stale data quietly degrades every prediction.</li>
<li><b>Orbit model.</b> TLE-based data should be propagated with SGP4. Tools that state their accuracy limits are being honest with you.</li>
<li><b>Which satellites are included.</b> Some apps show only bright naked-eye objects; others include whole constellations like Starlink, OneWeb, Iridium and GPS.</li>
<li><b>Observer predictions.</b> For viewing, you want direction, elevation and range for your exact location, ideally with visibility (sunlit and dark sky) taken into account.</li>
<li><b>Time zones.</b> Check whether times are in UTC or local time.</li>
<li><b>Offline use and battery.</b> Rendering thousands of satellites can be heavy on older phones.</li>
<li><b>Export.</b> If you need results for a report, a GIS or a spreadsheet, look for CSV, GeoJSON or PDF output.</li>
<li><b>Platform and pricing.</b> Check whether it runs on your device, and what is free versus paid.</li>
<li><b>Privacy.</b> A tracker rarely needs an account; location for pass prediction can often be entered manually.</li>
</ol>
<h2>Which type fits which person</h2>
<ul>
<li><b>Casual skywatchers</b> who want to see the ISS: a sky-view app or pass predictor with alerts.</li>
<li><b>Astrophotographers</b>: accurate pass times, elevation and direction, plus brightness hints.</li>
<li><b>Radio amateurs</b>: pass predictions including daytime passes, with azimuth and elevation for antenna pointing.</li>
<li><b>Students and teachers</b>: a live map with orbital elements and ground tracks to explain orbital mechanics.</li>
<li><b>Analysts, researchers and planners</b>: region and grid analysis, coverage gaps, constellation comparison and exports.</li>
</ul>
<h2>Where our app fits</h2>
<p>OrbitGrid: Satellite Tracker is an Android app that sits between a live map and an analysis tool. Free features include a live map of thousands of low-Earth-orbit satellites (Starlink, OneWeb, Iridium, GPS, the ISS, weather and Earth-observation satellites) recomputed with SGP4 on every frame, satellite details with ground track, altitude, speed, orbital elements and data age, region and grid selection, and playback. The Pro subscription (weekly or yearly) adds pass analyses over countries, Türkiye's 81 provinces or drawn areas, heatmaps and per-province results, a dashboard, timeline and coverage gaps, constellation and region comparison, visible-pass prediction for an observer, saved analyses and exports to CSV, JSON, GeoJSON, GPX, PNG and PDF. Data comes from CelesTrak with its source and age shown, no account is required, and the app is available in English and Turkish. There is no iPhone version.</p>
<h2>A practical approach</h2>
<p>Many people use two tools: one sky-view or pass app for spotting, and one map or analysis tool for understanding what is up there. Whatever you pick, check the data age before trusting a prediction.</p>""",
    faq=[("What is the most accurate satellite tracker?", "Accuracy depends mostly on how fresh the orbital data is and on using SGP4 correctly, not on the app's look. Prefer tools that show the data age."),
         ("Do I need a paid app to see the ISS?", "No. A free pass prediction for your location is enough. Paid tools add analysis, alerts or exports."),
         ("Is OrbitGrid available on iPhone?", "No. OrbitGrid is available for Android on Google Play. The guides and orbit calculator on this site work on any device."),
         ("What is a sky-view tracker?", "An app that uses your phone's sensors to show satellites against the real sky as you point the phone upward.")],
    related=["satellite-pass-prediction", "satellite-coverage-heatmap", "tle-and-sgp4", "see-satellites-tonight"],
))
