# Deutsche UI-Texte für satallitetracker.com — Website von OrbitGrid: Satellite Tracker (Android, com.asilarslan.orbitgrid).
# Fakten nur aus dem echten Play-Eintrag / den App-Screens. Keine erfundenen Bewertungen, Downloads oder Zitate.

HOME = dict(
    name="Deutsch", locale="de_DE",
    hubs=dict(k1="/de/satelliten/", k2="/de/ratgeber/", t1="/de/orbit-rechner/", t2="/de/satelliten-beobachten-checkliste/"),
    title="Satelliten Tracker: Live-Karte, ISS & Starlink sehen | OrbitGrid",
    desc=("Verfolge ISS, Starlink, GPS und Tausende Satelliten live auf der Karte mit echten CelesTrak-Bahndaten "
          "und sieh, wann sie über deine Region ziehen. Kostenlose Android-App plus Orbit-Rechner."),
    nav=dict(k1="Satelliten", k2="Ratgeber", t1="Orbit-Rechner", get="App holen"),
    eyebrow="Satelliten-Tracker für Android",
    h1="Satelliten live verfolgen. Jeden Überflug über deiner Region sehen.",
    sub=("OrbitGrid zeigt Tausende Satelliten im niedrigen Erdorbit auf einer Live-Karte, von der ISS über Starlink und GPS "
         "bis zu Wettersatelliten, berechnet mit dem SGP4-Modell aus echten CelesTrak-Daten. Dann ermittelt die App, wann und "
         "wie oft sie über ein Land, eine Provinz oder ein selbst gezeichnetes Gebiet fliegen."),
    compat="Kostenlos bei Google Play · OrbitGrid-Pro-Abo für Analysen und Exporte · App auf Englisch und Türkisch",
    shots_lead="Echte Screens aus der App",
    shots_alt=["Live-Satellitenkarte mit Tausenden Satelliten", "Kumulative Überflug-Heatmap über einem Regionsraster",
               "Überflug-Ergebnisse pro Stadt / Provinz", "Analyse-Dashboard", "Aktivitäts-Zeitleiste"],
    feat_h2="Was OrbitGrid kann",
    features=[("Live-Satellitenkarte", "Starlink, OneWeb, Iridium, GPS, die ISS, Wetter- und Erdbeobachtungssatelliten, in jedem Frame mit SGP4 neu berechnet."),
              ("Satelliten-Details", "Tippe auf einen Satelliten und sieh Bodenspur, Höhe, Geschwindigkeit, Bahnelemente und das Alter der Daten."),
              ("Regions- & Rasteranalyse", "Wähle ein Land, eine Provinz oder zeichne ein Gebiet und teile es in flächengleiche km-Zellen oder ein Raster aus Zeilen × Spalten."),
              ("Überflug-Timing", "Welcher Satellit welche Zelle betritt und verlässt, auf die Millisekunde genau, im von dir gewählten Zeitraum."),
              ("Heatmaps & Wiedergabe", "Live-Aktivität oder kumulative Heatmaps für Überflüge, einzelne Satelliten oder Dauer; abspielen, zurückspulen, schrittweise."),
              ("Beobachter-Überflüge", "Vorhersage sichtbarer Überflüge für einen Ort am Boden: Richtung, Höhenwinkel und Entfernung."),
              ("Auswertungen", "Dashboard, Überflugliste, zeitliche Heatmap, Zeitleiste, Konstellationsvergleich, Abdeckungslücken."),
              ("Export", "CSV, JSON, GeoJSON, GPX, PNG-Karte und PDF-Bericht, in der Zeitzone deiner Wahl."),
              ("Ehrliche Daten", "Bahndaten von CelesTrak, Quelle und Alter immer sichtbar; die Grenzen von SGP4 werden erklärt.")],
    free_h2="Kostenlos und Pro",
    free=[("Kostenlos", "Live-Satellitenkarte, Satelliten-Details, Regions- und Rasterauswahl, Wiedergabe."),
          ("OrbitGrid Pro", "Überfluganalysen, gespeicherte Analysen, Überflugvorhersage für Beobachter, Regionsvergleich und alle Exporte. Wöchentliches oder jährliches Abo; der aktuelle Preis steht in der App.")],
    k1_h2="Beliebte Satelliten zum Verfolgen", k1_lead="Was sie sind, wie hoch sie fliegen und wie du sie entdeckst.",
    k2_h2="Ratgeber zum Satelliten-Tracking",
    tools_h2="Kostenlose Tools",
    t1_h2="Orbit-Rechner", t1_p="Gib eine Höhe ein und erhalte Umlaufzeit, Geschwindigkeit und Umläufe pro Tag, etwa für ISS oder Starlink.", t1_btn="Orbit berechnen",
    t2_h2="Kannst du ihn heute Nacht sehen?", t2_p="Eine kurze Checkliste, um Satelliten mit bloßem Auge zu entdecken.", t2_btn="Checkliste öffnen",
    faq_h2="Häufige Fragen",
    faq=[("Woher bekommt OrbitGrid seine Satellitendaten?", "Aus den öffentlichen Bahnelementen von CelesTrak. Die App zeigt immer die Datenquelle und wie alt die Daten sind."),
         ("Wie genau sind die Positionen?", "Die Positionen werden mit dem Standardmodell SGP4 berechnet. Die Genauigkeit hängt davon ab, wie frisch die Bahndaten sind; mit älteren Daten wachsen die Fehler, und die App sagt dir das."),
         ("Kann ich die ISS und Starlink verfolgen?", "Ja. Die Live-Karte enthält die Internationale Raumstation, Starlink, OneWeb, Iridium, GPS, Wetter- und Erdbeobachtungssatelliten und mehr."),
         ("Ist OrbitGrid kostenlos?", "Live-Karte, Satelliten-Details, Regionsauswahl und Wiedergabe sind kostenlos. Überfluganalysen, Beobachter-Vorhersagen, Regionsvergleich und Exporte brauchen OrbitGrid Pro (wöchentlich oder jährlich)."),
         ("Gibt es eine iPhone-Version?", "OrbitGrid gibt es bei Google Play für Android. Der Orbit-Rechner und die Ratgeber auf dieser Website funktionieren auf jedem Gerät."),
         ("Brauche ich ein Konto?", "Nein. Ein Konto ist nur für optionale Funktionen nötig.")],
    cta_h2="Sieh, was über dir fliegt",
    cta_p="Live-Satelliten, echte Bahndaten, jeder Überflug über deiner Region.",
    footer_app="App", footer_k1="Satelliten", footer_more="Ratgeber", footer_legal="Rechtliches",
    privacy="Datenschutzerklärung", copyright="OrbitGrid: Satellite Tracker",
    sticky="Satelliten live verfolgen",
    home="Start", related="Weiterlesen", updated="Aktualisiert",
    inline_cta="Willst du es live sehen? OrbitGrid zeigt es mit echten Bahndaten auf der Karte und sagt Überflüge über deiner Region voraus.",
    back="Zurück zur Startseite",
    facts="Auf einen Blick",
    t1=dict(
        title="Orbit-Rechner: Umlaufzeit & Geschwindigkeit aus der Höhe",
        desc="Kostenloser Orbit-Rechner: Gib die Höhe eines Satelliten ein und erhalte Umlaufzeit, Geschwindigkeit und Umläufe pro Tag. Vorlagen für ISS, Starlink und GPS.",
        h1="Orbit-Rechner: Umlaufzeit und Geschwindigkeit aus der Höhe",
        intro="Bei einer Kreisbahn verrät schon die Höhe allein, wie lange eine Runde dauert und wie schnell der Satellit fliegt. Probier die Vorlagen aus oder gib eigene Werte ein.",
        alt="Höhe über der Erde (km)", btn="Berechnen", period="Umlaufzeit", speed="Bahngeschwindigkeit", perday="Umläufe pro Tag",
        presets=[("ISS", 420), ("Starlink", 550), ("Hubble", 530), ("Iridium", 780), ("GPS", 20200), ("Geostationär", 35786)],
        minutes="Min.", hours="Std.", kms="km/s", kmh="km/h",
        body="""<h2>So funktioniert die Berechnung</h2>
<p>Bei einer Kreisbahn folgt die Umlaufzeit aus dem dritten Keplerschen Gesetz: <b>T = 2π √(a³ / μ)</b>. Dabei ist <i>a</i> der Bahnradius (mittlerer Erdradius von 6.371 km plus Höhe) und <i>μ</i> der Gravitationsparameter der Erde, 398.600 km³/s². Die Geschwindigkeit ist <b>v = √(μ / a)</b>.</p>
<h2>Was die Zahlen bedeuten</h2>
<ul>
<li><b>Niedriger Erdorbit (etwa 160–2.000 km):</b> rund 90–127 Minuten pro Umlauf bei etwa 7–8 km/s. Hier fliegen die ISS und Starlink.</li>
<li><b>Mittlerer Erdorbit:</b> Navigationssatelliten wie GPS in etwa 20.200 km Höhe brauchen rund 12 Stunden.</li>
<li><b>Geostationärer Orbit (35.786 km):</b> ein Umlauf pro Sterntag, daher scheint der Satellit am Himmel stillzustehen.</li>
</ul>
<p>Echte Bahnen sind leicht elliptisch und driften durch die Abplattung der Erde und den Luftwiderstand. Deshalb nutzen Tracker wie OrbitGrid frische Bahnelemente und das SGP4-Modell statt einer einzigen Formel.</p>""",
        faq=[("Wie lange braucht die ISS für eine Erdumrundung?", "In etwa 420 km Höhe rund 92–93 Minuten, sie umrundet die Erde also etwa 15,5-mal pro Tag."),
             ("Warum sind niedrige Satelliten schneller?", "Die Schwerkraft ist näher an der Erde stärker, also muss ein Satellit schneller fliegen, um in der Umlaufbahn zu bleiben: etwa 7,7 km/s in 400 km Höhe gegenüber etwa 3,1 km/s im geostationären Orbit."),
             ("Ist das Ergebnis exakt?", "Die Rechnung geht von einer perfekten Kreisbahn um eine kugelförmige Erde aus. Echte Umlaufzeiten weichen leicht ab.")],
    ),
    t2=dict(
        title="Satelliten beobachten: Checkliste für heute Nacht",
        desc="Kannst du die ISS oder Starlink heute Nacht sehen? Kurze Checkliste: Dämmerung, dunkler Himmel, Wetter, Blickrichtung und wie lange ein Überflug dauert.",
        h1="Kannst du heute Nacht Satelliten sehen? Die Checkliste",
        intro="Die meisten Satelliten sind nur unter bestimmten Bedingungen mit bloßem Auge sichtbar. Hake ab, was auf dich zutrifft.",
        btn="Prüfen", result="Deine Chancen", yes="Ja", no="Nein",
        levels=[(5, "Sehr gute Chancen", "Such dir einen vorhergesagten Überflug und schau zur richtigen Zeit in die richtige Richtung."),
                (3, "Möglich", "Verbessere die Punkte unten, um deine Chancen zu erhöhen."),
                (0, "Gerade eher unwahrscheinlich", "Versuch es an einem anderen Abend oder an einem dunkleren Ort.")],
        qs=[("twilight", "Ist es etwa 1–2 Stunden nach Sonnenuntergang oder vor Sonnenaufgang?", "Satelliten leuchten durch reflektiertes Sonnenlicht; am besten sieht man sie, wenn du im Dunkeln stehst, sie aber noch im Sonnenlicht sind."),
            ("clear", "Ist der Himmel weitgehend klar?", "Wolken verdecken Überflüge; wirf einen Blick auf die Wettervorhersage."),
            ("dark", "Bist du weg von hellen Lichtern?", "Dreh Straßenlaternen den Rücken zu und gib deinen Augen 10 Minuten, um sich anzupassen."),
            ("horizon", "Hast du freie Sicht in die vorhergesagte Richtung?", "Tiefe Überflüge nahe dem Horizont verschwinden leicht hinter Gebäuden und Bäumen."),
            ("time", "Kennst du Zeit und Richtung des Überflugs für deinen Standort?", "Nutze eine Überflugvorhersage (OrbitGrid Pro liefert Richtung, Höhenwinkel und Entfernung für einen Beobachter).")],
        body="""<h2>Wie ein Satellit aussieht</h2>
<p>Ein ruhiger Lichtpunkt, der in wenigen Minuten gleichmäßig über den Himmel zieht, ohne zu blinken. Blinkende Lichter sind Flugzeuge. Die ISS ist am hellsten; Starlink-Satelliten können kurz nach einem Start als Kette von Punkten erscheinen.</p>
<h2>Tipps</h2>
<ul>
<li>Ein Fernglas hilft, ist für die ISS aber nicht nötig.</li>
<li>Ein Satellit kann mitten am Himmel verblassen, wenn er in den Erdschatten eintritt.</li>
<li>Ein Überflug dauert von Horizont zu Horizont meist nur wenige Minuten.</li>
</ul>""",
        faq=[("Warum sehe ich Satelliten nur nach Sonnenuntergang oder vor Sonnenaufgang?", "Du brauchst einen dunklen Himmel, während der Satellit Hunderte Kilometer über dir noch von der Sonne beleuchtet wird. Das passiert in der Dämmerung."),
             ("Wie unterscheide ich einen Satelliten von einem Flugzeug?", "Flugzeuge blinken und zeigen oft rote oder grüne Lichter; Satelliten sind ein ruhiger, lautloser Punkt, der gleichmäßig weiterzieht."),
             ("Kann ich Starlink jede Nacht sehen?", "Meist nicht. Frisch gestartete Satelliten sind als „Zug“ am leichtesten zu sehen; in ihrer Betriebsbahn sind sie viel lichtschwächer.")],
    ),
    disclaimer="Positionen und Überflüge sind Vorhersagen aus öffentlichen Bahndaten und dem SGP4-Modell; mit älteren Daten nimmt die Genauigkeit ab.",
    not_found=("Seite nicht gefunden", "Diese Seite gibt es nicht. Schau dir die Satelliten-Ratgeber oder den Orbit-Rechner an."),
)

HOME["hub"] = {
    "k1": ("Satelliten verfolgen: ISS, Starlink, Hubble, GPS & mehr",
           "Ratgeber zu den meistverfolgten Satelliten: ISS, Starlink, Hubble, Tiangong, GPS, Iridium, Wetter- und Erdbeobachtungssatelliten, mit Bahndaten.",
           "Beliebte Satelliten zum Verfolgen",
           "Was jeder Satellit macht, wie hoch er fliegt und wie du ihn mit echten Bahndaten sehen oder live verfolgen kannst."),
    "k2": ("Satelliten-Ratgeber: Überflüge, Orbits, TLE & Starlink-Zug",
           "So siehst du heute Nacht Satelliten, sagst Überflüge voraus, liest TLE-Daten, unterscheidest LEO von GEO und verstehst Heatmaps und Weltraumschrott.",
           "Ratgeber zum Satelliten-Tracking",
           "Praktische Erklärungen, um Satelliten zu entdecken, Überflüge vorherzusagen und Umlaufbahnen und Abdeckung zu verstehen."),
}
