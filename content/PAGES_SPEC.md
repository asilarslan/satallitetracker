# Content pages for satallitetracker.com (content/pages_<lang>.py → PAGES list). Languages: en, tr.

The site promotes OrbitGrid: Satellite Tracker (Android, Google Play com.asilarslan.orbitgrid). App facts you may use
(from the Play listing — nothing else):
- Live map of thousands of LEO satellites: Starlink, OneWeb, Iridium, GPS, ISS, weather and Earth-observation satellites;
  positions recomputed with SGP4 every frame. Tap a satellite: ground track, altitude, speed, orbital elements, data age.
- Region & grid analysis: Türkiye, its 81 provinces, other countries or a drawn area; equal-area km cells or rows×columns grid;
  which satellite enters/leaves which cell to the millisecond; per-province results (passes, unique satellites, occupied
  time, longest gap). Live activity and cumulative heatmaps; playback.
- Analytics: dashboard, pass list, temporal heatmap, activity timeline, constellation comparison, coverage gaps, region
  comparison; visible-pass prediction for a ground observer (direction, elevation, range).
- Export CSV, JSON, GeoJSON, GPX, PNG, PDF; time zones UTC / Türkiye / device.
- Data from CelesTrak, source and age shown; SGP4 accuracy limits stated.
- Free: live map, details, region/grid selection, playback. Pro (weekly/yearly subscription): analyses, saved analyses,
  observer prediction, region comparison, exports. Languages EN/TR. No account required. Android only (no iPhone app).
- DO NOT invent ratings, download counts, exact prices, or features not listed. Note: GPS is MEO (~20,200 km), not LEO —
  be precise. Geostationary satellites are not the app's focus.

Facts about satellites must be well established (NASA/ESA/CelesTrak level). Use approximate numbers ("about 420 km",
"roughly 92 minutes"); for fast-changing counts (Starlink satellites in orbit) say "thousands" rather than a number.

Every dict:
dict(key="iss", kind="k1", lang="en", path="/satellites/iss/",
     title="<=65 chars", desc="140-160 chars", h1="...", intro="2 sentences, plain text",
     facts=[("Orbit", "LEO, about 420 km"), ("Period", "about 92 min"), ("Inclination", "51.6°"), ("Launched", "1998 (first module)"), ("Operator", "NASA, Roscosmos, ESA, JAXA, CSA")],  # 3-6 rows; for k2 guides use []
     shot="1_live",   # one of 1_live, 2_heatmap, 3_cities, 4_dashboard, 5_timeline (app screenshot that best fits)
     body="""HTML 450-700 words; <h2>, <h3>, <p>, <ul>/<ol>/<li>, <b>; optional <ol class="checks"> (<li><b>Title</b> text</li>)
             and <div class="table-scroll"><table>…</table></div>. Include how to see/track it; mention OrbitGrid 1-2 times naturally.""",
     faq=[("Q?", "A"), ("Q?", "A"), ("Q?", "A")],
     related=["key", "key", "key"])

Paths: EN k1 → /satellites/<slug>/, k2 → /guides/<slug>/ ; TR k1 → /tr/uydular/<slug>/, k2 → /tr/rehber/<slug>/
(slug lowercase ASCII with hyphens; Turkish without ç/ğ/ı/ö/ş/ü: c/g/i/o/s/u).

Keys (all 20, this order):
k1: iss, starlink, hubble, tiangong, gps, iridium, oneweb, noaa-weather (NOAA polar weather satellites incl. JPSS/NOAA-20/21),
    sentinel (Copernicus Sentinel family), landsat, turksat-gokturk (Turkish satellites: Türksat comms in GEO, Göktürk/İMECE
    Earth observation in LEO — be accurate and general)
k2: see-satellites-tonight, starlink-train, leo-meo-geo, tle-and-sgp4, satellite-pass-prediction, ground-track-vs-footprint,
    satellite-coverage-heatmap (region/grid pass analysis — OrbitGrid's specialty), space-debris, best-satellite-tracker-apps
    (neutral comparison of approaches: web maps, sky-view apps, analysis tools; feature OrbitGrid honestly, don't name or
    disparage competitors by name)
