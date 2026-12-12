# English UI strings for satallitetracker.com — website of OrbitGrid: Satellite Tracker (Android, com.asilarslan.orbitgrid).
# Facts only from the real Play listing / app screens. No invented ratings, downloads or quotes.

HOME = dict(
    name="English", locale="en_US",
    hubs=dict(k1="/satellites/", k2="/guides/", t1="/orbit-calculator/", t2="/satellite-spotting-checklist/"),
    title="Satellite Tracker: Live Satellite Map, ISS & Starlink Passes | OrbitGrid",
    desc=("Track the ISS, Starlink, GPS and thousands of satellites live on a map with real CelesTrak orbital data, "
          "and see when they pass over your region. Free Android app, plus an orbit calculator."),
    nav=dict(k1="Satellites", k2="Guides", t1="Orbit calculator", get="Get the app"),
    eyebrow="Satellite tracker for Android",
    h1="Track satellites live. See every pass over your region.",
    sub=("OrbitGrid shows thousands of low-Earth-orbit satellites on a live map, from the ISS to Starlink, GPS and weather "
         "satellites, computed with the SGP4 model from real CelesTrak data. Then it works out when and how often they pass "
         "over any country, province or area you draw."),
    compat="Free on Google Play · OrbitGrid Pro subscription for analyses and exports · English & Turkish",
    shots_lead="Real screens from the app",
    shots_alt=["Live satellite map with thousands of satellites", "Cumulative pass heatmap over a region grid",
               "Pass results per city / province", "Analytics dashboard", "Activity timeline"],
    feat_h2="What OrbitGrid does",
    features=[("Live satellite map", "Starlink, OneWeb, Iridium, GPS, the ISS, weather and Earth-observation satellites, recomputed with SGP4 on every frame."),
              ("Satellite details", "Tap a satellite for its ground track, altitude, speed, orbital elements and the age of its data."),
              ("Region & grid analysis", "Pick a country, a province or draw an area, split it into equal-area km cells or a rows × columns grid."),
              ("Pass timing", "Which satellite enters and leaves which cell, to the millisecond, over the interval you choose."),
              ("Heatmaps & playback", "Live activity or cumulative heatmaps of passes, unique satellites or duration; play, rewind, step."),
              ("Observer passes", "Visible-pass prediction for a place on the ground: direction, elevation and range."),
              ("Analytics", "Dashboard, pass list, temporal heatmap, timeline, constellation comparison, coverage gaps."),
              ("Export", "CSV, JSON, GeoJSON, GPX, PNG map and PDF report, in the time zone you choose."),
              ("Honest data", "Orbital data from CelesTrak with its source and age always shown; SGP4 limits explained.")],
    free_h2="Free and Pro",
    free=[("Free", "Live satellite map, satellite details, region and grid selection, playback."),
          ("OrbitGrid Pro", "Pass analyses, saved analyses, observer pass prediction, region comparison and all exports. Weekly or yearly subscription; the current price is shown in the app.")],
    k1_h2="Popular satellites to track", k1_lead="What they are, how high they fly and how to spot them.",
    k2_h2="Satellite tracking guides",
    tools_h2="Free tools",
    t1_h2="Orbit calculator", t1_p="Enter an altitude and get orbital period, speed and orbits per day, like the ISS or Starlink.", t1_btn="Calculate an orbit",
    t2_h2="Can you see it tonight?", t2_p="A quick checklist for spotting satellites with your own eyes.", t2_btn="Open the checklist",
    faq_h2="FAQ",
    faq=[("Where does OrbitGrid get its satellite data?", "From CelesTrak's public orbital element sets. The app always shows the data source and how old it is."),
         ("How accurate are the positions?", "Positions are computed with the standard SGP4 model. Accuracy depends on how fresh the orbital data is; errors grow with older data, and the app tells you so."),
         ("Can I track the ISS and Starlink?", "Yes. The live map includes the International Space Station, Starlink, OneWeb, Iridium, GPS, weather and Earth-observation satellites and more."),
         ("Is OrbitGrid free?", "The live map, satellite details, region selection and playback are free. Pass analyses, observer predictions, region comparison and exports need OrbitGrid Pro (weekly or yearly)."),
         ("Is there an iPhone version?", "OrbitGrid is available on Google Play for Android. The orbit calculator and guides on this site work on any device."),
         ("Do I need an account?", "No. An account is only needed for optional features.")],
    cta_h2="See what's flying over you",
    cta_p="Live satellites, real orbital data, every pass over your region.",
    footer_app="App", footer_k1="Satellites", footer_more="Guides", footer_legal="Legal",
    privacy="Privacy Policy", copyright="OrbitGrid: Satellite Tracker",
    sticky="Track satellites live",
    home="Home", related="Keep exploring", updated="Updated",
    inline_cta="Want to see it live? OrbitGrid shows it on the map with real orbital data and predicts passes over your region.",
    back="Back to home",
    facts="At a glance",
    t1=dict(
        title="Orbit Calculator: Orbital Period & Speed from Altitude",
        desc="Free orbit calculator: enter a satellite's altitude to get its orbital period, speed and orbits per day. Presets for ISS, Starlink, GPS and geostationary.",
        h1="Orbit calculator: period and speed from altitude",
        intro="For a circular orbit, altitude alone tells you how long one lap takes and how fast the satellite moves. Try the presets or enter your own.",
        alt="Altitude above Earth (km)", btn="Calculate", period="Orbital period", speed="Orbital speed", perday="Orbits per day",
        presets=[("ISS", 420), ("Starlink", 550), ("Hubble", 530), ("Iridium", 780), ("GPS", 20200), ("Geostationary", 35786)],
        minutes="min", hours="h", kms="km/s", kmh="km/h",
        body="""<h2>How the calculation works</h2>
<p>For a circular orbit, the period follows Kepler's third law: <b>T = 2π √(a³ / μ)</b>, where <i>a</i> is the orbit radius (Earth's mean radius of 6,371 km plus the altitude) and <i>μ</i> is Earth's gravitational parameter, 398,600 km³/s². The speed is <b>v = √(μ / a)</b>.</p>
<h2>What the numbers mean</h2>
<ul>
<li><b>Low Earth orbit (about 160–2,000 km):</b> roughly 90–127 minutes per orbit, around 7–8 km/s. The ISS and Starlink live here.</li>
<li><b>Medium Earth orbit:</b> navigation satellites like GPS at about 20,200 km take about 12 hours.</li>
<li><b>Geostationary orbit (35,786 km):</b> one orbit per sidereal day, so the satellite appears fixed in the sky.</li>
</ul>
<p>Real orbits are slightly elliptical and drift because of Earth's oblateness and atmospheric drag, which is why trackers like OrbitGrid use fresh orbital elements and the SGP4 model instead of a single formula.</p>""",
        faq=[("How long does the ISS take to orbit Earth?", "At about 420 km altitude, roughly 92–93 minutes, so it circles Earth about 15.5 times a day."),
             ("Why are low satellites faster?", "Gravity is stronger closer to Earth, so a satellite must move faster to stay in orbit: about 7.7 km/s at 400 km versus about 3.1 km/s in geostationary orbit."),
             ("Is the result exact?", "It assumes a perfectly circular orbit around a spherical Earth. Real periods differ slightly.")],
    ),
    t2=dict(
        title="Satellite Spotting Checklist: How to See Satellites Tonight",
        desc="Can you see the ISS or Starlink tonight? A quick checklist: twilight timing, sky darkness, weather, where to look and how long a pass lasts.",
        h1="Can you see satellites tonight? Checklist",
        intro="Most satellites are visible to the naked eye only in specific conditions. Tick off what applies to you.",
        btn="Check", result="Your chances", yes="Yes", no="No",
        levels=[(5, "Great chances", "Find a predicted pass and look up at the right time and direction."),
                (3, "Possible", "Fix the points below to improve your chances."),
                (0, "Unlikely right now", "Try another evening or a darker spot.")],
        qs=[("twilight", "Is it within about 1–2 hours after sunset or before sunrise?", "Satellites shine by reflected sunlight; they're easiest to see when you're in darkness but they're still in sunlight."),
            ("clear", "Is the sky mostly clear?", "Clouds block passes; check the forecast."),
            ("dark", "Are you away from bright lights?", "Turn your back to streetlights and give your eyes 10 minutes to adapt."),
            ("horizon", "Do you have an open view of the sky toward the predicted direction?", "Passes low on the horizon are easily hidden by buildings and trees."),
            ("time", "Do you know the pass time and direction for your location?", "Use a pass prediction (OrbitGrid Pro gives direction, elevation and range for an observer).")],
        body="""<h2>What a satellite looks like</h2>
<p>A steady point of light moving smoothly across the sky in a few minutes, without blinking. Blinking lights are aircraft. The ISS is the brightest; Starlink satellites can appear as a line of dots shortly after a launch.</p>
<h2>Tips</h2>
<ul>
<li>Binoculars help but aren't needed for the ISS.</li>
<li>A satellite can fade out mid-sky when it enters Earth's shadow.</li>
<li>Passes typically last a few minutes from horizon to horizon.</li>
</ul>""",
        faq=[("Why can I only see satellites after sunset or before sunrise?", "You need a dark sky while the satellite, hundreds of kilometres up, is still lit by the Sun. That happens in twilight hours."),
             ("How do I tell a satellite from a plane?", "Planes blink and often show red or green lights; satellites are a steady, silent point moving smoothly."),
             ("Can I see Starlink every night?", "Not usually. Fresh launches are easiest to see as a 'train'; once they reach operational orbit they're much fainter.")],
    ),
    disclaimer="Positions and passes are predictions from public orbital data and the SGP4 model; accuracy decreases with older data.",
    not_found=("Page not found", "This page doesn't exist. Try the satellite guides or the orbit calculator."),
)

HOME["hub"] = {
    "k1": ("Satellites to Track: ISS, Starlink, Hubble, GPS & More",
           "Guides to the satellites people track most: the ISS, Starlink, Hubble, Tiangong, GPS, Iridium, weather and Earth-observation satellites, with orbit facts.",
           "Popular satellites to track",
           "What each satellite does, how high it flies and how to see or follow it live with real orbital data."),
    "k2": ("Satellite Tracking Guides: Passes, Orbits, TLE & Starlink Trains",
           "Learn how to see satellites tonight, predict passes, read TLE data, tell LEO from GEO and understand coverage heatmaps and space debris.",
           "Satellite tracking guides",
           "Practical explanations for spotting satellites, predicting passes and understanding orbits and coverage."),
}
