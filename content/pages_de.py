# Deutsche Inhaltsseiten für satallitetracker.com — Website von OrbitGrid: Satellite Tracker (Android, com.asilarslan.orbitgrid).
# Schema und Genauigkeitsregeln: content/PAGES_SPEC.md. Nur ungefähre Zahlen; keine erfundenen Bewertungen, Downloads oder Preise.

PAGES = []

PAGES.append(dict(
    key="iss", kind="k1", lang="de", path="/de/satelliten/iss/",
    title="ISS sehen heute: Wo ist die Raumstation gerade? Live-Tracker",
    desc="Verfolge die Internationale Raumstation live: Umlaufbahn, Geschwindigkeit und Höhe, wann sie über dich fliegt und wie du die ISS heute mit bloßem Auge siehst.",
    h1="ISS-Tracker: die Internationale Raumstation live verfolgen",
    intro="Die Internationale Raumstation umrundet die Erde etwa alle 92 Minuten in rund 420 km Höhe und ist der hellste Satellit, den du sehen kannst. So funktioniert ihre Bahn und so erwischst du sie beim Überflug.",
    facts=[("Orbit", "LEO, etwa 400–420 km"), ("Umlaufzeit", "etwa 92–93 Min."), ("Geschwindigkeit", "etwa 7,66 km/s (27.600 km/h)"),
           ("Inklination", "51,6°"), ("Start", "1998 (erstes Modul, Sarja)"), ("Betreiber", "NASA, Roskosmos, ESA, JAXA, CSA")],
    shot="1_live",
    body="""<h2>Was die ISS ist</h2>
<p>Die Internationale Raumstation ist ein bemanntes Labor, gebaut von fünf Raumfahrtagenturen: NASA, Roskosmos, ESA, JAXA und der kanadischen Weltraumagentur. Das erste Modul, Sarja, startete im November 1998, und seit November 2000 leben ununterbrochen Menschen an Bord. Komplett aufgebaut ist sie mitsamt Solarflügeln etwa so groß wie ein Fußballfeld und wiegt rund 420 Tonnen – deshalb reflektiert sie so viel Sonnenlicht.</p>
<h2>Ihre Bahn in einfachen Zahlen</h2>
<ul>
<li><b>Höhe:</b> meist etwa 400–420 km. Die dünne Restatmosphäre bremst sie langsam ab, deshalb heben angedockte Raumschiffe sie regelmäßig mit ihren Triebwerken wieder an („Reboost“).</li>
<li><b>Geschwindigkeit:</b> etwa 7,66 km/s – schnell genug, um den Atlantik in rund 15 Minuten zu überqueren.</li>
<li><b>Umlaufzeit:</b> etwa 92–93 Minuten, also rund 15,5 Umläufe pro Tag.</li>
<li><b>Inklination:</b> 51,6°, ihre Bodenspur reicht also von etwa 51,6° Nord bis 51,6° Süd. Auch in Deutschland, Österreich und der Schweiz siehst du sie gut; weiter im Norden steht sie tiefer über dem Horizont.</li>
</ul>
<p>Weil sich die Erde unter ihr dreht, kreuzt jeder neue Umlauf den Äquator etwa 23 Längengrade weiter westlich. Darum sieht die Bodenspur auf einer Live-Karte wie eine Reihe versetzter Wellen aus, und darum verschieben sich die Überflüge über derselben Stadt von Tag zu Tag.</p>
<h2>So siehst du die ISS mit eigenen Augen</h2>
<p>Die ISS hat keine eigenen hellen Lichter. Du siehst das Sonnenlicht, das von ihren Flächen reflektiert wird. Am besten klappt es daher in den ein bis zwei Stunden nach Sonnenuntergang oder vor Sonnenaufgang, wenn dein Himmel dunkel ist, die Station Hunderte Kilometer über dir aber noch in der Sonne steht. Im besten Fall erreicht sie etwa −4 mag und überstrahlt damit alle Sterne und Planeten außer der Venus.</p>
<ol class="checks">
<li><b>Hol dir eine Überflugzeit</b> für deinen genauen Standort, inklusive Aufgangsrichtung und maximaler Höhe.</li>
<li><b>Achte auf ein ruhiges Licht</b>, das gleichmäßig zieht, ohne Blinken und ohne Geräusch. Ein Überflug von Horizont zu Horizont dauert bis zu etwa sechs Minuten.</li>
<li><b>Sieh zu, wie sie verblasst</b>, wenn sie mitten im Überflug in den Erdschatten gleitet. Dieses plötzliche Verschwinden ist normal.</li>
<li><b>Bevorzuge hohe Überflüge.</b> Ein Überflug mit mehr als etwa 40° Höhe ist heller und über Häusern und Bäumen leichter zu sehen.</li>
</ol>
<p>Gute Sichtbarkeit kommt in Phasen von mehreren Tagen, gefolgt von Zeiträumen ganz ohne sichtbare Abendüberflüge. In den Wochen um die Sommersonnenwende kann die Station in mittleren Breiten die ganze Nacht im Sonnenlicht bleiben und auf mehreren Umläufen hintereinander sichtbar sein.</p>
<h2>Die ISS live verfolgen</h2>
<p>Ein Live-Tracker berechnet die Position der Station aus ihren neuesten Bahnelementen (veröffentlicht von CelesTrak und anderen) mit dem SGP4-Modell. Die ISS ändert ihre Bahn häufiger als die meisten Satelliten, wegen Reboosts und Ausweichmanövern vor Weltraumschrott – frische Daten sind also wichtig. In OrbitGrid tippst du auf der Live-Karte auf die ISS und siehst Bodenspur, Höhe, Geschwindigkeit, Bahnelemente und das Alter der Daten; mit Pro bekommst du eine Vorhersage sichtbarer Überflüge mit Richtung, Höhenwinkel und Entfernung für deinen Standort.</p>
<h2>Die Zukunft der Station</h2>
<p>Die Partner planen derzeit, die ISS bis etwa 2030 zu betreiben. Danach will die NASA sie mit einem eigens dafür gebauten Deorbit-Fahrzeug kontrolliert über einem abgelegenen Meeresgebiet zum Absturz bringen. Kommerzielle Stationen sollen ihr folgen.</p>""",
    faq=[("Wie schnell ist die ISS?", "Etwa 7,66 km/s, also rund 27.600 km/h. Ein Umlauf dauert etwa 92–93 Minuten, rund 15,5-mal pro Tag."),
         ("Warum sehe ich die ISS nur zu bestimmten Zeiten?", "Du brauchst einen dunklen Himmel, während die Station noch von der Sonne beleuchtet wird. Das passiert in der Morgen- und Abenddämmerung – und nur an Tagen, an denen ihre Bahn dann in deiner Nähe verläuft."),
         ("Ist sie der hellste Satellit?", "Ja. Im besten Fall erreicht sie etwa −4 mag und ist heller als jeder Stern oder Planet außer der Venus."),
         ("Kann ich die ISS auch weit im Norden oder Süden sehen?", "Ihre Bodenspur reicht bis 51,6° Breite, aber weil sie so hoch fliegt, ist sie tief am Horizont auch aus größerer Entfernung sichtbar, bis etwa 60° Breite.")],
    related=["tiangong", "see-satellites-tonight", "satellite-pass-prediction", "hubble"],
))

PAGES.append(dict(
    key="starlink", kind="k1", lang="de", path="/de/satelliten/starlink/",
    title="Starlink Satelliten sehen heute: Orbit, Tracking & Sichtbarkeit",
    desc="So funktioniert Starlink von SpaceX: Bahnhöhen, Schalen und Inklinationen, warum du nach Starts Starlink-Züge siehst und wie du sie live verfolgst.",
    h1="Starlink-Satelliten: Umlaufbahnen, Tracking und wie du sie siehst",
    intro="Starlink ist die Breitband-Konstellation von SpaceX aus Tausenden kleinen Satelliten im niedrigen Erdorbit. Es ist die größte Satellitenflotte aller Zeiten, und frisch gestartete Gruppen sind oft als Lichterkette am Himmel zu sehen.",
    facts=[("Orbit", "LEO, meist etwa 480–570 km"), ("Umlaufzeit", "etwa 94–96 Min."), ("Inklinationen", "etwa 43°, 53°, 70°, 97,6°"),
           ("Erste Gruppe", "Mai 2019"), ("Betreiber", "SpaceX"), ("Im Orbit", "Tausende (ändert sich wöchentlich)")],
    shot="1_live",
    body="""<h2>Was Starlink ist</h2>
<p>Starlink liefert Internet aus dem niedrigen Erdorbit. Statt eines großen, weit entfernten Satelliten nutzt das System Tausende kleinere nah an der Erde. Das hält die Signalverzögerung niedrig (typisch einige Dutzend Millisekunden), bedeutet aber, dass jeder Satellit nur wenige Minuten über dir steht. Die Bodenterminals wechseln ständig von Satellit zu Satellit. Neuere Satelliten reichen Daten außerdem per Laserverbindung untereinander weiter.</p>
<h2>Wie die Konstellation aufgebaut ist</h2>
<p>Die Satelliten sind in „Schalen“ organisiert: Gruppen mit ähnlicher Höhe und Inklination, verteilt auf viele Bahnebenen.</p>
<ul>
<li><b>Schalen mit mittlerer Inklination (um 43° und 53°)</b> bündeln die Abdeckung über den dicht besiedelten mittleren Breiten.</li>
<li><b>Schalen mit hoher Inklination (um 70° und 97,6°)</b> erweitern die Abdeckung Richtung Pole.</li>
<li><b>Die Höhen</b> liegen meist zwischen den oberen 400ern und mittleren 500ern km – niedrig genug, dass ausgefallene Satelliten innerhalb weniger Jahre verglühen.</li>
</ul>
<p>Weil sich die Anzahl durch neue Starts und Abschaltungen fast jede Woche ändert, ist jede genaue Zahl schnell veraltet. Öffentliche Kataloge wie CelesTrak listen die aktuell aktiven Objekte.</p>
<h2>Start, Bahnanhebung und der „Zug“</h2>
<p>Eine Falcon 9 trägt meist eine Gruppe von einigen Dutzend Starlink-Satelliten und setzt sie gemeinsam in einer niedrigen Bahn aus. Danach steigen sie mit ihren elektrischen Triebwerken über Wochen auf ihre Arbeitshöhe. In den ersten Tagen fliegen sie in einer engen Reihe – das ist der berühmte Starlink-Zug. Sobald sie sich verteilen und in ihre Betriebslage drehen, werden sie deutlich lichtschwächer und schwerer zu entdecken.</p>
<h2>So siehst du Starlink-Satelliten heute Nacht</h2>
<ol class="checks">
<li><b>Prüfe, ob es kürzlich einen Start gab.</b> Die besten Sichtungen gibt es wenige Tage nach einem Start, solange die Gruppe noch tief und dicht beieinander fliegt.</li>
<li><b>Nutze die Dämmerung.</b> Wie alle Satelliten leuchten Starlinks durch reflektiertes Sonnenlicht – schau also in den Stunden nach Sonnenuntergang oder vor Sonnenaufgang.</li>
<li><b>Erwarte eine Reihe ruhiger Punkte</b>, die nacheinander auf derselben Bahn ziehen, ohne zu blinken.</li>
<li><b>Rechne nicht jede Nacht mit einem Schauspiel.</b> Starlinks im Regelbetrieb sind mit bloßem Auge meist schwach, auch wenn einzelne Satelliten kurz aufblitzen können, wenn das Sonnenlicht im richtigen Winkel auftrifft.</li>
</ol>
<h2>Starlink live verfolgen</h2>
<p>Auf einer Live-Karte dominiert Starlink den niedrigen Erdorbit: Zoom heraus und du siehst ein dichtes Netz bewegter Punkte. In OrbitGrid kannst du die Karte auf die Starlink-Gruppe filtern, auf jeden Satelliten tippen, um Höhe, Geschwindigkeit und Bahnelemente zu sehen, und mit einer Regions- oder Rasteranalyse herausfinden, wie viele Starlink-Satelliten in einem gewählten Zeitraum ein Land oder eine Provinz überqueren und wo Abdeckungslücken entstehen.</p>
<h2>Astronomie und Helligkeit</h2>
<p>Die Größe der Konstellation hat bei Astronomen Sorgen ausgelöst, weil Satelliten auf Langzeitbelichtungen Striche hinterlassen. SpaceX hat dunklere Beschichtungen, Sonnenblenden und veränderte Fluglagen ausprobiert, um die Helligkeit zu senken, und Astronomen haben Methoden entwickelt, Beobachtungen darum herum zu planen und Striche zu entfernen – das Thema bleibt aber in der Diskussion.</p>""",
    faq=[("Wie viele Starlink-Satelliten gibt es?", "Tausende, und die Zahl ändert sich fast wöchentlich, weil neue Gruppen starten und ältere Satelliten aus der Bahn gebracht werden. Die Aktiv-Liste von CelesTrak zeigt den aktuellen Stand."),
         ("Warum sehe ich eine Lichterkette am Himmel?", "Das ist ein Starlink-Zug: eine frisch gestartete Gruppe, die noch dicht beieinander in einer niedrigen Bahn fliegt. Innerhalb von Tagen bis etwa zwei Wochen zieht sie sich auseinander und wird schwächer."),
         ("Wie hoch fliegen Starlink-Satelliten?", "Die meisten arbeiten je nach Schale zwischen etwa 480 und 570 km. Neue Satelliten werden tiefer ausgesetzt und heben ihre Bahn an."),
         ("Kann ich Starlink jede Nacht sehen?", "Nicht zuverlässig. Satelliten im Regelbetrieb sind lichtschwach; Züge nach Starts sind am leichtesten zu sehen.")],
    related=["starlink-train", "oneweb", "see-satellites-tonight", "satellite-coverage-heatmap"],
))

PAGES.append(dict(
    key="hubble", kind="k1", lang="de", path="/de/satelliten/hubble/",
    title="Hubble-Weltraumteleskop: Orbit, Höhe, Tempo & Tracking",
    desc="Wo das Hubble-Weltraumteleskop kreist, wie schnell es ist, warum man es aus Deutschland kaum sieht und wie du Hubble-Überflüge für deinen Standort verfolgst.",
    h1="Hubble-Weltraumteleskop: Umlaufbahn und Tracking",
    intro="Das Hubble-Weltraumteleskop kreist seit 1990 in etwa 500–540 km Höhe um die Erde. Wegen seiner niedrigen Bahnneigung sieht man es in den Tropen und mittleren Breiten gut, im hohen Norden oder Süden aber kaum.",
    facts=[("Orbit", "LEO, etwa 500–540 km (sinkt langsam)"), ("Umlaufzeit", "etwa 95 Min."), ("Inklination", "28,5°"),
           ("Start", "24. April 1990 (STS-31)"), ("Betreiber", "NASA mit ESA"), ("Spiegel", "2,4 m")],
    shot="1_live",
    body="""<h2>Was Hubble ist</h2>
<p>Hubble ist ein Weltraumteleskop mit einem 2,4-Meter-Hauptspiegel, das im April 1990 vom Space Shuttle Discovery ausgesetzt wurde und von der NASA gemeinsam mit der ESA betrieben wird. Oberhalb der verwischenden Atmosphäre beobachtet es im ultravioletten, sichtbaren und nahinfraroten Licht. Astronauten besuchten es zwischen 1993 und 2009 bei fünf Wartungsmissionen, korrigierten den berühmten Spiegelfehler und tauschten Instrumente, Kreisel und Batterien aus.</p>
<h2>Hubbles Umlaufbahn</h2>
<ul>
<li><b>Höhe:</b> ausgesetzt in etwa 600 km, ist es durch den Luftwiderstand langsam gesunken; heute liegt es etwa im Bereich 500–540 km und sinkt weiter, schneller bei hoher Sonnenaktivität.</li>
<li><b>Umlaufzeit:</b> etwa 95 Minuten, rund 15 Umläufe pro Tag.</li>
<li><b>Inklination:</b> 28,5° – passend zur Breite des Startplatzes Kennedy Space Center.</li>
<li><b>Kein Antrieb:</b> Hubble hat keine eigenen Triebwerke, seine Bahn lässt sich ohne fremdes Fahrzeug nicht anheben.</li>
</ul>
<h2>Wer Hubble sehen kann</h2>
<p>Die Inklination von 28,5° hält Hubbles Bodenspur zwischen etwa 28,5° Nord und Süd. Aus dieser Höhe ist es auch ein Stück abseits der Spur sichtbar, doch ab etwa 45° Breite steigt es nie sehr hoch, und ab rund 55° kommt es praktisch nie über den Horizont. Für Deutschland, Österreich und die Schweiz heißt das: Wenn überhaupt, dann nur sehr tief am Südhimmel. Die besten Bedingungen haben Beobachter im Süden der USA, in Nordafrika, im Nahen Osten, in Südasien, Australien und Südamerika.</p>
<ol class="checks">
<li><b>Hol dir eine Überflugvorhersage</b> für deinen Standort; viele Überflüge werden tief sein.</li>
<li><b>Beobachte in der Dämmerung</b>, wenn Hubble beleuchtet und dein Himmel dunkel ist.</li>
<li><b>Erwarte einen bescheidenen, sternartigen Punkt</b>, bei einem guten Überflug typischerweise um 1–2 mag, weit schwächer als die ISS.</li>
<li><b>Achte auf die Richtung:</b> wegen der niedrigen Inklination zieht Hubble für Beobachter auf der Nordhalbkugel meist grob von West nach Ost über den Südhimmel.</li>
</ol>
<h2>Hubble live verfolgen</h2>
<p>Hubbles Bahnelemente werden wie bei jedem katalogisierten Objekt veröffentlicht, und weil es keine Triebwerke hat, ändert sich seine Bahn gleichmäßig – SGP4-Vorhersagen sind dadurch über Tage zuverlässig. In OrbitGrid tippst du es auf der Live-Karte an und verfolgst Bodenspur, aktuelle Höhe und Datenalter; mit Pro sagst du sichtbare Überflüge mit Richtung, Höhenwinkel und Entfernung für deinen Standort voraus.</p>
<h2>Die Zukunft</h2>
<p>Seit 2024 arbeitet Hubble mit nur einem Kreisel, um die übrigen zu schonen. Das schränkt manche Beobachtungen ein, hält die Forschung aber am Laufen. Da der Luftwiderstand weiter wirkt, muss sich die NASA irgendwann um den Wiedereintritt kümmern; ob es ein Reboost oder eine kontrollierte Deorbit-Mission wird, wurde untersucht, ist aber nicht entschieden. Sein Nachfolger im Infraroten, das James-Webb-Weltraumteleskop, kreist gar nicht um die Erde: Es arbeitet nahe dem Lagrange-Punkt L2 von Sonne und Erde, etwa 1,5 Millionen km entfernt, und lässt sich daher auf keiner Satellitenkarte verfolgen.</p>""",
    faq=[("Wie hoch fliegt das Hubble-Weltraumteleskop?", "Etwa 500–540 km, langsam sinkend wegen des Luftwiderstands. Ausgesetzt wurde es 1990 in etwa 600 km Höhe."),
         ("Kann ich Hubble von Deutschland aus sehen?", "Aus Südeuropa steht es tief am Südhimmel. Ab etwa 55° Breite und weiter nördlich kommt es praktisch nie über den Horizont; in Mitteleuropa bleibt es, wenn überhaupt, sehr tief."),
         ("Kann ich das James-Webb-Teleskop genauso verfolgen?", "Nein. Webb kreist um den Lagrange-Punkt L2 von Sonne und Erde, etwa 1,5 Millionen km entfernt, nicht um die Erde – es taucht daher auf keiner Satellitenkarte auf."),
         ("Warum hebt Hubble seine Bahn nicht selbst an?", "Es hat keinen Antrieb. Frühere Anhebungen erledigte das Space Shuttle bei den Wartungsmissionen.")],
    related=["iss", "see-satellites-tonight", "satellite-pass-prediction", "leo-meo-geo"],
))

PAGES.append(dict(
    key="tiangong", kind="k1", lang="de", path="/de/satelliten/tiangong/",
    title="Tiangong-Raumstation: Orbit, Tracking & wie du sie siehst",
    desc="Chinas Raumstation Tiangong: Module, Bahnhöhe und Inklination, wie hell sie wirkt und wie du Tiangong-Überflüge für deinen Standort live verfolgen kannst.",
    h1="Raumstation Tiangong: Umlaufbahn und wie du sie siehst",
    intro="Tiangong ist Chinas bemannte Raumstation, 2022 fertiggestellt und dauerhaft von dreiköpfigen Crews bewohnt. Nach der ISS ist sie das hellste künstliche Objekt, das du regelmäßig am Nachthimmel sehen kannst.",
    facts=[("Orbit", "LEO, etwa 370–400 km"), ("Umlaufzeit", "etwa 91–92 Min."), ("Inklination", "etwa 41,5°"),
           ("Start", "2021 (Kernmodul Tianhe)"), ("Betreiber", "China Manned Space Agency (CMSA)"), ("Crew", "meist 3")],
    shot="1_live",
    body="""<h2>Was Tiangong ist</h2>
<p>Tiangong („Himmelspalast“) ist eine modulare Raumstation der China Manned Space Agency. Das Kernmodul Tianhe startete im April 2021, 2022 folgten die Labormodule Wentian und Mengtian und bildeten eine T-förmige Station. Mit angedockten Raumschiffen wiegt sie rund 100 Tonnen, etwa ein Viertel der ISS. Die Crews kommen mit Shenzhou-Raumschiffen und bleiben meist rund sechs Monate; Tianzhou-Frachter bringen Vorräte und Treibstoff.</p>
<h2>Ihre Umlaufbahn</h2>
<ul>
<li><b>Höhe:</b> meist etwa 370–400 km, von Zeit zu Zeit per Triebwerkszündung korrigiert.</li>
<li><b>Umlaufzeit:</b> etwa 91–92 Minuten, rund 15,5 Umläufe pro Tag.</li>
<li><b>Inklination:</b> etwa 41,5°, die Bodenspur deckt also Breiten zwischen rund 41,5° Nord und Süd ab.</li>
</ul>
<p>Weil die Inklination niedriger ist als bei der ISS, zieht Tiangong für Beobachter im Mittelmeerraum, im Nahen Osten, in China, im Süden der USA und auf ähnlichen Breiten höher über den Himmel. In Nordeuropa oder Kanada steht sie dagegen nur tief am Südhorizont oder gar nicht. In Deutschland sind Überflüge möglich, aber meist eher tief im Süden.</p>
<h2>So siehst du Tiangong</h2>
<ol class="checks">
<li><b>Such dir einen Überflug</b> für deinen Standort, der in die Abend- oder Morgendämmerung fällt.</li>
<li><b>Achte auf einen ruhigen, hellen Punkt</b>, der in wenigen Minuten über den Himmel zieht. Bei einem guten Überflug ist sie etwa so hell wie die hellsten Sterne, aber schwächer als die ISS.</li>
<li><b>Prüfe den Höhenwinkel:</b> Überflüge über etwa 30° sind viel leichter zu sehen.</li>
<li><b>Achte auf das Verblassen</b>, wenn sie in den Erdschatten eintritt.</li>
</ol>
<p>ISS und Tiangong am selben Abend zu sehen ist eine schöne Herausforderung: Ihre Bahnen unterscheiden sich, also kommen sie aus verschiedenen Richtungen und zu verschiedenen Zeiten.</p>
<h2>Tiangong live verfolgen</h2>
<p>Tiangong ist wie andere Satelliten katalogisiert, und ihre Bahnelemente erscheinen in öffentlichen Quellen wie der Raumstations-Gruppe von CelesTrak. Weil sie regelmäßig manövriert, sind Vorhersagen mit aktuellen Daten am besten. In OrbitGrid tippst du die Station auf der Live-Karte an und siehst Bodenspur, Höhe, Geschwindigkeit und Datenalter; die Pro-Beobachtervorhersage liefert Richtung, Höhenwinkel und Entfernung für Überflüge an deinem Standort.</p>
<h2>ISS und Tiangong im Vergleich</h2>
<div class="table-scroll"><table>
<tr><th></th><th>ISS</th><th>Tiangong</th></tr>
<tr><td>Erstes Modul</td><td>1998</td><td>2021</td></tr>
<tr><td>Höhe</td><td>etwa 400–420 km</td><td>etwa 370–400 km</td></tr>
<tr><td>Inklination</td><td>51,6°</td><td>etwa 41,5°</td></tr>
<tr><td>Masse</td><td>etwa 420 t</td><td>etwa 100 t</td></tr>
<tr><td>Typische Crew</td><td>etwa 7</td><td>3</td></tr>
</table></div>
<h2>Leben und Arbeiten an Bord</h2>
<p>Die Crews auf Tiangong forschen in Schwerelosigkeit zu Biologie, Materialwissenschaft, Strömungsphysik und Weltraummedizin und unternehmen Außenbordeinsätze, um Geräte zu installieren und die Station zu warten. China hat über Kooperationsprogramme der Vereinten Nationen auch Experimente anderer Länder an Bord gebracht und angekündigt, künftig Astronauten aus anderen Staaten mitfliegen zu lassen. Bei jedem Crewwechsel sind kurzzeitig sechs Personen an Bord, wenn sich ankommende und abreisende Shenzhou-Crews einige Tage überschneiden.</p>
<p>China hat außerdem angekündigt, Tiangong um weitere Module zu erweitern und ein eigenes Weltraumteleskop, Xuntian, in einer benachbarten Bahn zu betreiben, das zur Wartung an der Station andocken kann.</p>""",
    faq=[("Wie hoch fliegt Tiangong?", "Meist etwa 370–400 km, etwas tiefer als die ISS. Die Höhe wird regelmäßig per Triebwerkszündung angepasst."),
         ("Ist Tiangong heller als die ISS?", "Nein. Sie ist kleiner und daher meist schwächer, bei einem guten Überflug aber immer noch so hell wie die hellsten Sterne."),
         ("Kann ich Tiangong in Nordeuropa sehen?", "Nur tief am Südhimmel, und weit genug im Norden gar nicht, weil ihre Inklination nur etwa 41,5° beträgt."),
         ("Wie viele Menschen leben auf Tiangong?", "Normalerweise drei Astronauten, bei Crewwechseln kurzzeitig sechs.")],
    related=["iss", "see-satellites-tonight", "satellite-pass-prediction", "hubble"],
))

PAGES.append(dict(
    key="gps", kind="k1", lang="de", path="/de/satelliten/gps/",
    title="GPS-Satelliten: Umlaufbahn, Höhe & wie das System funktioniert",
    desc="Wie GPS-Satelliten in etwa 20.200 km im mittleren Erdorbit kreisen, warum es sechs Bahnebenen gibt, wie Empfänger sie nutzen und GPS vs. Galileo.",
    h1="GPS-Satelliten: Umlaufbahnen und Funktionsweise",
    intro="GPS-Satelliten fliegen viel höher als ISS oder Starlink, im mittleren Erdorbit in etwa 20.200 km Höhe. Eine Konstellation von rund 30 Satelliten erlaubt jedem Empfänger auf der Erde, seine Position aus Zeitsignalen zu bestimmen.",
    facts=[("Orbit", "MEO, etwa 20.200 km"), ("Umlaufzeit", "etwa 11 Std. 58 Min. (halber Sterntag)"), ("Inklination", "etwa 55°"),
           ("Bahnebenen", "6"), ("Erster Start", "1978 (Block I)"), ("Betreiber", "US Space Force")],
    shot="1_live",
    body="""<h2>GPS fliegt nicht im niedrigen Erdorbit</h2>
<p>Ein häufiges Missverständnis: GPS-Satelliten sind keine niedrig fliegenden Satelliten. Sie kreisen im <b>mittleren Erdorbit (MEO)</b> in etwa 20.200 km Höhe, rund fünfzigmal höher als die ISS. In dieser Höhe dauert ein Umlauf etwa 11 Stunden 58 Minuten, einen halben Sterntag. Deshalb zieht jeder Satellit fast jeden Tag dieselbe Bodenspur und geht für einen festen Beobachter täglich etwa vier Minuten früher auf.</p>
<h2>Wie die Konstellation aufgebaut ist</h2>
<ul>
<li><b>Sechs Bahnebenen</b>, etwa 55° gegen den Äquator geneigt und gleichmäßig um die Erde verteilt.</li>
<li><b>Mindestens 24 Satelliten</b> sind für eine vollständige Abdeckung nötig; die USA betreiben normalerweise rund 30, als Reserve.</li>
<li><b>Generationen</b> haben sich abgelöst, von Block IIR und IIF bis zu den aktuellen GPS-III-Satelliten mit stärkeren Signalen und neuen zivilen Frequenzen.</li>
</ul>
<p>Das System gehört der US-Regierung, wird von der US Space Force betrieben, und sein Basis-Positionierungsdienst ist für alle kostenlos nutzbar.</p>
<h2>Wie ein Empfänger deine Position findet</h2>
<p>Jeder Satellit trägt Atomuhren und sendet ständig seine Zeit und Bahninformationen. Ein Empfänger misst, wie lange die Signale mehrerer Satelliten unterwegs waren, und rechnet diese Zeiten in Entfernungen um. Mit mindestens vier Satelliten kann er Breite, Länge, Höhe und den eigenen Uhrenfehler bestimmen. Die Geometrie zählt: Über den Himmel verteilte Satelliten liefern eine bessere Position als eng beieinander stehende – deshalb zeigen Empfänger Werte wie „PDOP“ an.</p>
<p>Auch die Relativitätstheorie gehört zur Technik: Die Uhren gehen im Orbit gegenüber dem Boden leicht vor (der Effekt der Schwerkraft überwiegt den der Geschwindigkeit), und das System korrigiert dies um einige Dutzend Mikrosekunden pro Tag.</p>
<h2>Signale und Genauigkeit</h2>
<p>GPS sendet auf mehreren Frequenzen im L-Band, darunter das altbekannte zivile L1-Signal und die neueren Signale L2C und L5. Empfänger, die zwei Frequenzen nutzen, können die Verzögerung durch die Ionosphäre weitgehend herausrechnen. Ein typisches Smartphone erreicht unter freiem Himmel einige Meter Genauigkeit; Vermessungsempfänger mit Korrekturdiensten kommen auf Zentimeter.</p>
<h2>GPS und andere Navigationssysteme</h2>
<div class="table-scroll"><table>
<tr><th>System</th><th>Betreiber</th><th>Orbit</th></tr>
<tr><td>GPS</td><td>USA</td><td>MEO, etwa 20.200 km, 55°</td></tr>
<tr><td>Galileo</td><td>Europäische Union / ESA</td><td>MEO, etwa 23.200 km, 56°</td></tr>
<tr><td>GLONASS</td><td>Russland</td><td>MEO, etwa 19.100 km, 64,8°</td></tr>
<tr><td>BeiDou</td><td>China</td><td>MEO plus geostationär und geneigt geosynchron</td></tr>
</table></div>
<p>Moderne Smartphones kombinieren meist mehrere dieser Systeme, was die Genauigkeit in Städten und unter Bäumen verbessert.</p>
<h2>Kann man GPS-Satelliten sehen oder verfolgen?</h2>
<p>Mit bloßem Auge siehst du GPS-Satelliten nicht; in 20.000 km Entfernung sind sie viel zu schwach. Auf einer Tracking-Karte kannst du ihnen aber folgen. Ihre langsamen, hohen Bahnen sehen ganz anders aus als der schnelle Verkehr im niedrigen Orbit: Sie kriechen über die Karte, und jeder kann mehrere Stunden über dem Horizont stehen. OrbitGrid zeigt GPS-Satelliten neben den Gruppen im niedrigen Erdorbit, sodass du einen antippen und Höhe, Geschwindigkeit und Bahnelemente sehen kannst – die Raster- und Überfluganalyse der App ist allerdings vor allem auf niedrige Bahnen ausgelegt.</p>""",
    faq=[("Wie hoch fliegen GPS-Satelliten?", "Etwa 20.200 km über der Erde, im mittleren Erdorbit. Das ist rund fünfzigmal höher als die ISS."),
         ("Wie viele GPS-Satelliten gibt es?", "Mindestens 24 sind nötig; die USA betreiben als Reserve meist rund 30, verteilt auf sechs Bahnebenen."),
         ("Sind GPS-Satelliten geostationär?", "Nein. Sie umrunden die Erde zweimal pro Sterntag und wandern über den Himmel. Geostationäre Satelliten stehen in etwa 35.786 km Höhe."),
         ("Kann ich GPS-Satelliten nachts sehen?", "Nicht mit bloßem Auge. Sie sind zu weit entfernt und zu klein, um ohne Teleskop sichtbar zu sein.")],
    related=["leo-meo-geo", "iridium", "tle-and-sgp4", "ground-track-vs-footprint"],
))

PAGES.append(dict(
    key="iridium", kind="k1", lang="de", path="/de/satelliten/iridium/",
    title="Iridium-Satelliten: Orbit, Konstellation & Iridium-Flares",
    desc="Wie 66 Iridium-Satelliten auf polaren Bahnen die ganze Erde abdecken, was aus den Iridium-Flares wurde und wie du Iridium NEXT live verfolgst.",
    h1="Iridium-Satelliten: die polare Konstellation",
    intro="Iridium betreibt 66 aktive Satelliten auf nahezu polaren Bahnen in etwa 780 km Höhe und bietet Telefon- und Datendienste auf dem ganzen Planeten, auch an den Polen und auf den Ozeanen. Früher war Iridium für helle „Iridium-Flares“ berühmt.",
    facts=[("Orbit", "LEO, etwa 780 km"), ("Umlaufzeit", "etwa 100 Min."), ("Inklination", "etwa 86,4°"),
           ("Aktive Satelliten", "66 in 6 Ebenen, plus Reserven"), ("Aktuelle Generation", "Iridium NEXT, gestartet 2017–2019"), ("Betreiber", "Iridium Communications")],
    shot="1_live",
    body="""<h2>Was Iridium ist</h2>
<p>Iridium bietet Satellitentelefonie, Nachrichten und Datendienste überall auf der Erde. Es war eine der ersten großen kommerziellen Konstellationen im niedrigen Erdorbit: Die ersten Satelliten starteten 1997–1998. Das Unternehmen ging kurz nach Betriebsbeginn in die Insolvenz, wurde neu aufgestellt und versorgt heute Schifffahrt, Luftfahrt, Behörden und Rettungsdienste – und liefert Satelliten-Messaging für manche Endgeräte.</p>
<h2>Wie die Konstellation aufgebaut ist</h2>
<ul>
<li><b>66 aktive Satelliten</b> in <b>sechs Bahnebenen</b> mit je 11 Satelliten, dazu Reserven im Orbit.</li>
<li><b>Nahezu polare Bahnen</b> mit etwa 86,4° Neigung: Die Ebenen treffen sich nahe den Polen, und jeder Punkt der Erde ist immer abgedeckt.</li>
<li><b>Etwa 780 km Höhe</b>, mit einer Umlaufzeit von rund 100 Minuten.</li>
<li><b>Querverbindungen:</b> Die Satelliten reichen Gespräche im All an ihre Nachbarn weiter, sodass ein Anruf durch die Konstellation wandern kann, bevor er eine Bodenstation erreicht.</li>
</ul>
<p>Weil die Ebenen in hohen Breiten zusammenlaufen, sind die Satelliten nahe den Polen am dichtesten und am Äquator am spärlichsten – auf einer Live-Karte oder einer Abdeckungs-Heatmap gut zu erkennen.</p>
<h2>Iridium NEXT</h2>
<p>Zwischen 2017 und 2019 brachten Falcon-9-Raketen von SpaceX 75 Iridium-NEXT-Satelliten ins All, um die erste Generation zu ersetzen. Die alten Satelliten wurden aus der Bahn gebracht, und das Netz läuft heute vollständig mit NEXT-Satelliten. Sie tragen auch Zusatznutzlasten, etwa Empfänger, die ADS-B-Positionssignale von Flugzeugen aus dem All auffangen.</p>
<h2>Was wurde aus den Iridium-Flares?</h2>
<p>Die ersten Satelliten hatten drei flache, stark spiegelnde Antennen, etwa so groß wie eine Tür. Traf das Sonnenlicht eine davon genau im richtigen Winkel, sahen Beobachter auf einem schmalen Streifen am Boden einen kurzen Lichtblitz, der bis etwa −8 mag erreichen konnte – weit heller als die Venus – und einige Sekunden dauerte. Diese „Iridium-Flares“ waren vorhersagbar und bei Himmelsbeobachtern sehr beliebt.</p>
<p>Iridium-NEXT-Satelliten haben eine andere Form und erzeugen diese Flares nicht. Seit die letzten Satelliten der ersten Generation um Ende 2019 aus der Bahn gebracht wurden, sind vorhersagbare Iridium-Flares praktisch Geschichte. Andere Satelliten, auch Starlinks, können noch kurz aufblitzen, aber nicht in derselben verlässlichen Weise.</p>
<h2>Ein polares Lehrbuchmuster</h2>
<p>Iridium ist eine klassische „Walker-Star“-Konstellation: Die Ebenen sind gleichmäßig um die Pole verteilt, benachbarte Ebenen laufen in dieselbe Richtung – außer an der „Naht“, wo zwei Ebenen gegenläufig fliegen. Diese Geometrie ist ein Grund, warum polare Konstellationen hohe Breiten so gleichmäßig abdecken.</p>
<h2>So siehst und verfolgst du Iridium-Satelliten</h2>
<ol class="checks">
<li><b>Mit bloßem Auge:</b> Iridium-NEXT-Satelliten sind meist schwach, etwa an der Grenze der Sichtbarkeit unter dunklem Himmel – ein Fernglas hilft.</li>
<li><b>Dämmerung:</b> Wie bei jedem Satelliten schaust du, wenn der Himmel dunkel, der Satellit aber beleuchtet ist, also in der Abend- oder Morgendämmerung.</li>
<li><b>Richtung:</b> Wegen der nahezu polaren Bahnen ziehen sie grob von Nord nach Süd über den Himmel oder umgekehrt.</li>
</ol>
<p>Auf der Karte ist die Konstellation eindrucksvoll: sechs gleichmäßig verteilte „Ringe“, die sich an den Polen kreuzen. OrbitGrid zeigt Iridium auf der Live-Karte; tippe einen Satelliten an für Bodenspur, Höhe, Geschwindigkeit und Bahnelemente, oder vergleiche Iridium im Pro-Konstellationsvergleich mit Starlink oder OneWeb, um zu sehen, wie polare und mittel geneigte Designs eine Region unterschiedlich abdecken.</p>""",
    faq=[("Wie viele Iridium-Satelliten gibt es?", "66 aktive Satelliten in sechs Ebenen, plus Reserven im Orbit. Zwischen 2017 und 2019 wurden 75 Iridium-NEXT-Satelliten gestartet."),
         ("Kann ich noch Iridium-Flares sehen?", "Praktisch nicht. Die Flares stammten von den spiegelartigen Antennen der ersten Generation; diese Satelliten wurden bis etwa Ende 2019 alle aus der Bahn gebracht."),
         ("Wie hoch kreisen Iridium-Satelliten?", "Etwa 780 km, auf nahezu polaren Bahnen mit etwa 86,4° Neigung."),
         ("Warum funktioniert Iridium an den Polen?", "Die nahezu polaren Ebenen laufen in hohen Breiten zusammen, die Abdeckung ist dort also sogar am dichtesten.")],
    related=["oneweb", "starlink", "satellite-coverage-heatmap", "leo-meo-geo"],
))

PAGES.append(dict(
    key="oneweb", kind="k1", lang="de", path="/de/satelliten/oneweb/",
    title="OneWeb-Satelliten: Orbit, Konstellation & Live-Tracking",
    desc="Die Breitband-Konstellation von Eutelsat OneWeb auf polnahen Bahnen in etwa 1.200 km: Aufbau, Unterschiede zu Starlink und wie du die Satelliten live verfolgst.",
    h1="OneWeb-Satelliten: die Konstellation in 1.200 km Höhe",
    intro="OneWeb, heute Teil von Eutelsat, betreibt eine Breitband-Konstellation mit mehr als 600 Satelliten auf nahezu polaren Bahnen in etwa 1.200 km Höhe. Sie fliegt mehr als doppelt so hoch wie die meisten Starlink-Satelliten, mit weniger, aber größeren Abdeckungszellen.",
    facts=[("Orbit", "LEO, etwa 1.200 km"), ("Umlaufzeit", "etwa 109 Min."), ("Inklination", "etwa 87,9°"),
           ("Bahnebenen", "12"), ("Erster Start", "2019"), ("Betreiber", "Eutelsat OneWeb")],
    shot="1_live",
    body="""<h2>Was OneWeb ist</h2>
<p>OneWeb ist ein Breitbandnetz im niedrigen Erdorbit, das sich vor allem an Unternehmen, Behörden, Fluggesellschaften, Schiffe und Telekom-Anbieter richtet, weniger an Privathaushalte. Das Unternehmen startete 2019 seine ersten Satelliten, ging 2020 in die Insolvenz, wurde mit Unterstützung der britischen Regierung und von Bharti Global gerettet und fusionierte 2023 mit dem französischen Betreiber Eutelsat. Die erste Generation wurde 2023 mit mehr als 600 Satelliten fertiggestellt; Satelliten der nächsten Generation sind geplant.</p>
<h2>Wie die Konstellation aufgebaut ist</h2>
<ul>
<li><b>Höhe etwa 1.200 km</b>, wo der Luftwiderstand sehr gering ist. Ein ausgefallener Satellit würde dort lange im Orbit bleiben, deshalb hat OneWeb seine Satelliten so ausgelegt, dass sie am Lebensende aktiv aus der Bahn gebracht werden.</li>
<li><b>12 nahezu polare Ebenen</b> mit etwa 87,9° Neigung für globale Abdeckung inklusive Arktis.</li>
<li><b>Umlaufzeit etwa 109 Minuten</b>, spürbar langsamer als die rund 95 Minuten von Starlink.</li>
<li><b>Keine Querverbindungen zwischen Satelliten</b> in der ersten Generation: Jeder Satellit leitet den Verkehr an Bodenstationen in seinem Sichtbereich weiter.</li>
</ul>
<h2>OneWeb vs. Starlink</h2>
<div class="table-scroll"><table>
<tr><th></th><th>OneWeb</th><th>Starlink</th></tr>
<tr><td>Höhe</td><td>etwa 1.200 km</td><td>meist etwa 480–570 km</td></tr>
<tr><td>Inklination</td><td>etwa 87,9° (nahezu polar)</td><td>meist etwa 43°–53°, plus polare Schalen</td></tr>
<tr><td>Satelliten</td><td>mehr als 600</td><td>Tausende</td></tr>
<tr><td>Hauptkunden</td><td>Unternehmen, Behörden, Mobilität</td><td>Privatkunden und Unternehmen</td></tr>
</table></div>
<p>Durch die höhere Bahn sieht jeder OneWeb-Satellit eine größere Fläche, es braucht also weniger Satelliten – um den Preis etwas höherer Signalverzögerung und geringerer Kapazität pro Fläche als bei einer dichten, tieferen Konstellation.</p>
<h2>Starts</h2>
<p>OneWeb-Satelliten wurden in Gruppen gestartet, bis 2022 auf russischen Sojus-Raketen, danach auf Falcon 9 von SpaceX und Indiens LVM3. Wie bei Starlink kann eine frische Gruppe kurz als Punktreihe erscheinen, bevor sich die Satelliten verteilen und aufsteigen.</p>
<h2>Warum so hoch fliegen?</h2>
<p>Die Wahl der Höhe ist ein Kompromiss. Höhere Satelliten sehen eine größere Fläche, man braucht also weniger für globale Abdeckung, und der Luftwiderstand ist vernachlässigbar, sodass sie kaum Treibstoff zum Halten der Bahn brauchen. Tiefere Satelliten liefern stärkere Signale, geringere Verzögerung und mehr Kapazität pro Quadratkilometer und verschwinden schneller aus dem Orbit, wenn etwas schiefgeht. OneWeb hat den ersten Weg gewählt, Starlink den zweiten – deshalb sehen die beiden Konstellationen auf einer Karte so unterschiedlich aus.</p>
<h2>So siehst und verfolgst du OneWeb</h2>
<p>In 1.200 km Höhe sind OneWeb-Satelliten lichtschwach, meist nahe oder jenseits der Grenze des bloßen Auges, und lassen sich besser auf einer Karte verfolgen als am Himmel. Ein nützliches Detail für Beobachter: Weil sie so hoch fliegen, bleiben sie nach Sonnenuntergang länger beleuchtet und lassen sich später in der Nacht fotografieren als tiefere Satelliten, besonders im Sommer.</p>
<p>Auf einer Live-Karte bilden die nahezu polaren Ebenen ein regelmäßiges Muster, das zu den Polen hin zusammenläuft – ganz anders als das dichte Band von Starlink in mittleren Breiten. In OrbitGrid kannst du OneWeb auf der Live-Karte anzeigen und mit Pro über derselben Region mit Starlink oder Iridium vergleichen, um zu sehen, wie sich Überflüge, einzelne Satelliten und Abdeckungslücken zwischen den Konstellationsdesigns unterscheiden.</p>""",
    faq=[("Wie hoch kreisen OneWeb-Satelliten?", "Etwa 1.200 km, auf nahezu polaren Bahnen mit etwa 87,9° Neigung."),
         ("Wie viele OneWeb-Satelliten gibt es?", "Die erste Generation umfasst mehr als 600 Satelliten und wurde 2023 fertiggestellt. Die genaue Zahl ändert sich mit Starts und Abschaltungen."),
         ("Wem gehört OneWeb?", "OneWeb fusionierte 2023 mit dem französischen Satellitenbetreiber Eutelsat und firmiert heute als Eutelsat OneWeb."),
         ("Kann ich OneWeb-Satelliten sehen?", "Mit bloßem Auge sind sie meist zu schwach. Fernglas, Kamera oder eine Tracking-Karte funktionieren besser.")],
    related=["starlink", "iridium", "satellite-coverage-heatmap", "leo-meo-geo"],
))

PAGES.append(dict(
    key="noaa-weather", kind="k1", lang="de", path="/de/satelliten/noaa-wettersatelliten/",
    title="NOAA-Wettersatelliten: JPSS, NOAA-20 & NOAA-21 im Orbit",
    desc="Wie die polaren NOAA-Wettersatelliten (Suomi NPP, NOAA-20, NOAA-21, ältere POES) im sonnensynchronen Orbit arbeiten und wie du ihre Überflüge verfolgst.",
    h1="Polare NOAA-Wettersatelliten: JPSS und POES",
    intro="Die polumlaufenden Wettersatelliten der NOAA umkreisen die Erde von Pol zu Pol in etwa 830 km Höhe und erfassen den ganzen Planeten zweimal am Tag. Ihre Daten speisen die numerischen Wettermodelle hinter der täglichen Vorhersage.",
    facts=[("Orbit", "sonnensynchroner LEO, etwa 830 km"), ("Umlaufzeit", "etwa 101 Min."), ("Inklination", "etwa 98,7°"),
           ("Aktuelle Flotte", "Suomi NPP, NOAA-20, NOAA-21"), ("Äquatorüberquerung", "etwa 13:30 Ortszeit (Nachmittagsbahn)"), ("Betreiber", "NOAA mit NASA")],
    shot="1_live",
    body="""<h2>Zwei Arten von Wettersatelliten</h2>
<p>Wettersatelliten gibt es in zwei Haupttypen. <b>Geostationäre</b> Satelliten wie die GOES-Reihe der NOAA oder Meteosat von EUMETSAT stehen etwa 35.786 km über dem Äquator und beobachten ununterbrochen dieselbe Erdhälfte – ideal für animierte Wolkenfilme. <b>Polumlaufende</b> Satelliten fliegen viel tiefer, bei der NOAA etwa 830 km, und kreuzen bei jedem Umlauf beide Polregionen. Sie sehen die ganze Erde im Detail, auch die Polargebiete, die geostationäre Satelliten nur unter sehr flachem Winkel erfassen.</p>
<h2>Die JPSS-Flotte</h2>
<ul>
<li><b>Suomi NPP</b> (2011): eine Brückenmission von NASA und NOAA, die die neuen Instrumente erprobte.</li>
<li><b>NOAA-20</b> (2017 als JPSS-1 gestartet).</li>
<li><b>NOAA-21</b> (2022 als JPSS-2 gestartet).</li>
<li><b>JPSS-3 und JPSS-4</b> sollen die Reihe bis in die 2030er fortsetzen.</li>
</ul>
<p>Diese Satelliten tragen Instrumente wie VIIRS (sichtbare und infrarote Bilder, auch Nachtlichter und Brände), ATMS (Mikrowellen-Sondierung von Temperatur und Feuchte), CrIS (Infrarot-Sondierung) und OMPS (Ozon). Temperatur- und Feuchteprofile der Sondierer gehören zu den wertvollsten Eingangsdaten globaler Vorhersagemodelle.</p>
<h2>Sonnensynchroner Orbit</h2>
<p>Die polaren NOAA-Satelliten nutzen einen sonnensynchronen Orbit mit etwa 98,7° Neigung, also leicht rückläufig. Der Äquatorwulst der Erde dreht die Bahnebene langsam um etwa ein Grad pro Tag weiter – passend zur jährlichen Bewegung der Erde um die Sonne. Ergebnis: Der Satellit überquert den Äquator jeden Tag zur selben lokalen Sonnenzeit, bei der JPSS-„Nachmittagsbahn“ gegen 13:30, mit gleichbleibender Beleuchtung. Die europäischen MetOp-Satelliten decken die Vormittagsbahn ab, sodass sich beide Flotten ergänzen.</p>
<h2>Die älteren POES-Satelliten und APT</h2>
<p>Vor JPSS betrieb die NOAA die POES-Reihe (NOAA-15, NOAA-18, NOAA-19 und frühere). Unter Funkamateuren waren sie bekannt, weil man ihre analogen APT-Bilder auf etwa 137 MHz mit einfachen Antennen und SDR-Empfängern empfangen konnte. Diese Satelliten haben das Ende ihrer Lebensdauer erreicht oder überschritten und wurden bzw. werden abgeschaltet; das Hobby verlagert sich daher weitgehend auf andere Signale. Prüfe den aktuellen Status, bevor du einen Empfang planst.</p>
<h2>Warum polare Daten für die Vorhersage zählen</h2>
<p>Vorhersagezentren wie die NOAA und das EZMW (ECMWF) haben wiederholt festgestellt, dass Sondierungsdaten polumlaufender Satelliten zu den wichtigsten Beiträgen für die Vorhersagequalität einige Tage im Voraus gehören. Weil ein einzelner Satellit ein Gebiet nur etwa zweimal am Tag erfasst, stimmen die Agenturen ihre Bahnen ab: Die US-Nachmittagsbahn und die europäische Vormittagsbahn schließen gemeinsam die Lücken.</p>
<h2>So verfolgst du NOAA-Wettersatelliten</h2>
<ol class="checks">
<li><b>Rechne mit Nord-Süd-Überflügen:</b> Polare Bahnen ziehen grob von Norden nach Süden über den Himmel oder umgekehrt.</li>
<li><b>Verlass dich auf regelmäßige Zeiten:</b> Weil die Bahn sonnensynchron ist, finden Überflüge an einem Ort jeden Tag zu ähnlichen Ortszeiten statt, in zwei Gruppen im Abstand von etwa zwölf Stunden.</li>
<li><b>Sichtbarkeit mit bloßem Auge:</b> Sie sind meist schwach, lassen sich am dunklen Dämmerungshimmel aber mit dem Fernglas finden.</li>
</ol>
<p>OrbitGrid zeigt Wettersatelliten auf der Live-Karte; tippe einen an, um Bodenspur, Höhe, Geschwindigkeit und Bahnelemente zu sehen. Mit Pro sagst du Überflüge für einen Beobachterstandort mit Richtung, Höhenwinkel und Entfernung voraus – praktisch, um Funkempfang oder Fotos zu planen.</p>""",
    faq=[("Was ist der Unterschied zwischen GOES und NOAA-20?", "GOES-Satelliten sind geostationär in etwa 35.786 km Höhe und beobachten eine Erdhälfte ununterbrochen. NOAA-20 ist ein polumlaufender Satellit in etwa 830 km, der die ganze Erde zweimal täglich erfasst."),
         ("Warum sind Wettersatelliten sonnensynchron?", "Damit sie jeden Ort jeden Tag zur selben lokalen Sonnenzeit überfliegen – mit gleicher Beleuchtung und regelmäßigen Datenzeiten für die Vorhersage."),
         ("Kann ich noch NOAA-APT-Bilder empfangen?", "Die älteren POES-Satelliten mit APT-Signal wurden bzw. werden abgeschaltet, der Empfang wird also unmöglich. Neuere Satelliten senden digitale Signale."),
         ("Wie oft fliegt ein polarer Satellit über mich?", "Jeder Satellit liefert einige Überflüge in einem Vormittags- oder Nachmittagsfenster und etwa zwölf Stunden später noch einmal.")],
    related=["sentinel", "landsat", "leo-meo-geo", "satellite-pass-prediction"],
))

PAGES.append(dict(
    key="sentinel", kind="k1", lang="de", path="/de/satelliten/sentinel/",
    title="Copernicus-Sentinel-Satelliten: Missionen, Orbits & Daten",
    desc="Die Copernicus-Sentinel-Satelliten im Überblick: Radar mit Sentinel-1, Optik mit Sentinel-2, Ozean mit Sentinel-3 und mehr. Bahnen, Wiederholraten und Tracking.",
    h1="Copernicus-Sentinel-Satelliten: die Erdbeobachter der EU",
    intro="Die Sentinel-Satelliten sind das Herz von Copernicus, dem Erdbeobachtungsprogramm der Europäischen Union, gebaut und betrieben mit der ESA. Jede Familie hat eine Aufgabe, von Radarbildern bis zu Meeresfarbe und Luftqualität – und die Daten sind kostenlos.",
    facts=[("Programm", "EU-Copernicus, mit ESA und EUMETSAT"), ("Orbit", "meist sonnensynchroner LEO, etwa 690–830 km"),
           ("Erster Start", "2014 (Sentinel-1A)"), ("Datenpolitik", "frei und offen"), ("Hauptfamilien", "Sentinel-1, -2, -3, -5P, -6")],
    shot="1_live",
    body="""<h2>Was die Sentinels sind</h2>
<p>Copernicus ist das Erdbeobachtungsprogramm der EU. Die Europäische Kommission leitet es, die ESA entwickelt die Sentinel-Satelliten und betreibt mehrere davon, EUMETSAT betreibt andere. Die Daten aller Sentinel-Missionen sind für jeden frei und offen verfügbar – das hat sie zum Arbeitspferd für Landwirtschaft, Katastrophenhilfe, Klimaforschung und Kartierung gemacht.</p>
<h2>Die wichtigsten Sentinel-Familien</h2>
<div class="table-scroll"><table>
<tr><th>Mission</th><th>Aufgabe</th><th>Orbit</th></tr>
<tr><td>Sentinel-1</td><td>Radarbilder (SAR), Tag und Nacht, durch Wolken</td><td>etwa 690 km, sonnensynchron</td></tr>
<tr><td>Sentinel-2</td><td>Multispektrale optische Bilder, 13 Bänder, bis 10 m</td><td>etwa 790 km, sonnensynchron</td></tr>
<tr><td>Sentinel-3</td><td>Ozean und Land: Meerestemperatur, Farbe, Altimetrie</td><td>etwa 815 km, sonnensynchron</td></tr>
<tr><td>Sentinel-5P</td><td>Zusammensetzung der Atmosphäre: NO₂, Ozon, Methan und mehr</td><td>etwa 825 km, sonnensynchron</td></tr>
<tr><td>Sentinel-6</td><td>Hochpräzise Messung des Meeresspiegels</td><td>etwa 1.340 km, 66°, nicht sonnensynchron</td></tr>
</table></div>
<p>Sentinel-4 und Sentinel-5 sind Instrumente auf Wettersatelliten von EUMETSAT statt eigenständiger Raumfahrzeuge. Weitere Missionen werden entwickelt, etwa für CO₂-Überwachung, Landoberflächentemperatur und Polareis.</p>
<h2>Paare und Wiederholrate</h2>
<p>Die meisten Sentinel-Missionen sind dafür ausgelegt, als Paar auf derselben Bahn um 180° versetzt zu fliegen. Zwei Sentinel-2-Satelliten erfassen zusammen jede Landfläche am Äquator etwa alle fünf Tage, in höheren Breiten durch überlappende Spuren noch häufiger. Bei Sentinel-1 ist es genauso: Nach dem Ausfall von Sentinel-1B 2021–2022 flog Sentinel-1A allein, bis Sentinel-1C im Dezember 2024 startete und das Paar wiederherstellte. Sentinel-2C, gestartet 2024, übernahm ebenso von Sentinel-2A.</p>
<h2>Aufnahmestreifen vs. Footprint</h2>
<p>Erdbeobachtungssatelliten erfassen nur einen Streifen unter ihrer Spur, die sogenannte Schwadbreite – bei Sentinel-2 etwa 290 km. Das ist viel schmaler als das Gebiet, von dem aus der Satellit über dem Horizont steht. Willst du wissen, wann Sentinel-2 dein Feld aufnehmen kann, brauchst du Schwadbreite und Aufnahmeplan; willst du wissen, wann er über dir steht oder wie oft er eine Region überquert, reichen Bodenspur und Überflugliste.</p>
<h2>So verfolgst du Sentinel-Satelliten</h2>
<ol class="checks">
<li><b>Rechne mit Vormittagsüberflügen:</b> Die sonnensynchronen Missionen überqueren den Äquator zu festen Ortszeiten, bei optischen Satelliten meist am Vormittag (bei Sentinel-2 gegen 10:30), wenn das Licht gut ist und es weniger Wolken gibt.</li>
<li><b>Rechne mit Nord-Süd-Bewegung:</b> Sie fliegen nahezu polare Bahnen.</li>
<li><b>Rechne mit schwachen Objekten:</b> Sie sind klein und meist keine Ziele für das bloße Auge.</li>
</ol>
<p>Die Live-Karte von OrbitGrid enthält Erdbeobachtungssatelliten wie diese; du kannst einen antippen für Bodenspur und Bahnelemente und mit Pro eine Regionsanalyse starten, um zu zählen, wie oft er ein Land, eine Provinz oder ein selbst gezeichnetes Gebiet überquert.</p>
<h2>Wer Sentinel-Daten nutzt</h2>
<p>Landwirte und Agrarberater verfolgen mit Sentinel-2 die Entwicklung ihrer Kulturen über die Saison. Rettungsdienste kartieren mit Sentinel-1-Radar Überschwemmungen auch unter Wolken. Forschende nutzen Sentinel-3 und Sentinel-6 für Meerestemperatur und Meeresspiegel und Sentinel-5P für tägliche Karten von Schadstoffen wie Stickstoffdioxid.</p>
<h2>Die Daten nutzen</h2>
<p>Sentinel-Bilder gibt es über das Copernicus Data Space Ecosystem und seinen Browser sowie auf vielen Plattformen von Drittanbietern. Typische Anwendungen sind Ernteüberwachung, Hochwasserkartierung per Radar, Brandflächen nach Waldbränden, Bodenverformungen nach Erdbeben und die Beobachtung von Luftverschmutzung.</p>""",
    faq=[("Sind Sentinel-Daten kostenlos?", "Ja. Alle Copernicus-Sentinel-Daten sind frei und offen, verfügbar über das Copernicus Data Space Ecosystem und andere Plattformen."),
         ("Wie oft nimmt Sentinel-2 einen Ort auf?", "Mit zwei Satelliten am Äquator etwa alle fünf Tage und in höheren Breiten häufiger – Wolken können den Boden allerdings verdecken."),
         ("Kann Sentinel-1 durch Wolken sehen?", "Ja. Es ist ein Radarsatellit und liefert Bilder bei Tag und Nacht und durch die Wolkendecke."),
         ("Wer betreibt die Sentinels?", "Copernicus wird von der Europäischen Kommission geleitet; die ESA baut die Satelliten und betreibt mehrere, EUMETSAT betreibt andere.")],
    related=["landsat", "noaa-weather", "ground-track-vs-footprint", "turksat-gokturk"],
))

PAGES.append(dict(
    key="landsat", kind="k1", lang="de", path="/de/satelliten/landsat/",
    title="Landsat-Satelliten: Landsat 8 & 9 – Orbit, Geschichte, Daten",
    desc="Landsat fotografiert die Erde seit 1972. Wie Landsat 8 und 9 in 705 km kreisen, ihr 16-Tage-Zyklus, 30-m-Bilder, kostenlose Daten und wie du sie live verfolgst.",
    h1="Landsat: die längste Erdbeobachtungsreihe der Welt",
    intro="Seit 1972 fotografieren die Landsat-Satelliten ohne Unterbrechung die Landoberfläche der Erde und haben so die längste durchgehende Datenreihe ihrer Art aufgebaut. Heute fliegen Landsat 8 und Landsat 9 auf derselben Bahn in etwa 705 km Höhe.",
    facts=[("Orbit", "sonnensynchroner LEO, etwa 705 km"), ("Umlaufzeit", "etwa 99 Min."), ("Inklination", "etwa 98,2°"),
           ("Wiederholzyklus", "je 16 Tage, zusammen 8 Tage"), ("Erster Start", "1972 (Landsat 1)"), ("Betreiber", "NASA und USGS")],
    shot="1_live",
    body="""<h2>Eine Datenreihe über 50 Jahre</h2>
<p>Landsat 1 startete im Juli 1972, ursprünglich unter dem Namen ERTS-1. Seitdem hat eine Reihe von Satelliten die Landoberfläche der Erde fast lückenlos dokumentiert. Die NASA baut und startet die Satelliten; der US Geological Survey (USGS) betreibt sie und archiviert die Daten. Weil die Reihe so lang und einheitlich kalibriert ist, ist Landsat die erste Wahl, um Veränderungen über Jahrzehnte zu messen: Stadtwachstum, Entwaldung, Gletscherrückgang, Stauseepegel und die Ausdehnung von Ackerflächen.</p>
<h2>Landsat 8 und Landsat 9</h2>
<ul>
<li><b>Landsat 8</b> startete im Februar 2013.</li>
<li><b>Landsat 9</b> startete im September 2021, mit nahezu identischem Aufbau.</li>
<li><b>Instrumente:</b> Der Operational Land Imager (OLI/OLI-2) erfasst sichtbare, nahinfrarote und kurzwellig-infrarote Bänder, der Thermal Infrared Sensor (TIRS/TIRS-2) misst die Oberflächentemperatur.</li>
<li><b>Auflösung:</b> etwa 30 m für die meisten Bänder, 15 m für das panchromatische Band und 100 m für die Thermalbänder.</li>
<li><b>Schwadbreite:</b> etwa 185 km.</li>
</ul>
<h2>Die Umlaufbahn</h2>
<p>Beide Satelliten fliegen auf einer sonnensynchronen Bahn in etwa 705 km Höhe mit rund 98,2° Neigung und überqueren den Äquator auf dem Weg nach Süden gegen 10:00 Ortszeit. Jeder wiederholt seine Bodenspur alle 16 Tage, und weil sie um einen halben Zyklus versetzt sind, erfassen sie zusammen jeden Ort alle 8 Tage. Die Spuren folgen einem festen Raster aus „Paths“ und „Rows“, dem Worldwide Reference System, nach dem die Szenen katalogisiert werden.</p>
<div class="table-scroll"><table>
<tr><th></th><th>Landsat 8/9</th><th>Sentinel-2</th></tr>
<tr><td>Höhe</td><td>etwa 705 km</td><td>etwa 790 km</td></tr>
<tr><td>Beste Auflösung</td><td>15 m (pan), 30 m (multispektral)</td><td>10 m</td></tr>
<tr><td>Thermalband</td><td>ja</td><td>nein</td></tr>
<tr><td>Gemeinsame Wiederholrate</td><td>8 Tage</td><td>etwa 5 Tage</td></tr>
</table></div>
<p>Viele Nutzer kombinieren Landsat und Sentinel-2, um häufiger wolkenfreie Aufnahmen zu bekommen; genau dafür gibt es harmonisierte Datensätze.</p>
<h2>Kostenlose Daten</h2>
<p>Seit 2008 ist das gesamte Landsat-Archiv kostenlos herunterladbar. USGS EarthExplorer ist das wichtigste Portal, die Daten liegen aber auch auf mehreren Cloud-Plattformen. Die offene Datenpolitik hat die Nutzung stark ansteigen lassen und gilt oft als Vorbild für andere Programme.</p>
<h2>So verfolgst du Landsat</h2>
<ol class="checks">
<li><b>Vormittägliche Nord-Süd-Überflüge:</b> Die sonnensynchrone Bahn bringt die Satelliten etwa zur selben Ortszeit über einen Ort, auf der Tagseite grob von Nord nach Süd.</li>
<li><b>Vorhersagbare Wiederholungen:</b> Der 16-Tage-Zyklus lässt dieselbe Bodenspur exakt wiederkehren, die Überflüge bilden also ein regelmäßiges Muster.</li>
<li><b>Kein Ziel fürs bloße Auge:</b> Landsat-Satelliten sind lichtschwach; verfolge sie auf einer Karte.</li>
</ol>
<p>Auf der Live-Karte von OrbitGrid tippst du einen Erdbeobachtungssatelliten wie Landsat an und siehst Bodenspur, Höhe und Datenalter; mit einer Pro-Regionsanalyse zählst du, wie oft er ein gewähltes Land oder eine Provinz in einem Zeitraum überquert.</p>
<h2>Was Landsat gezeigt hat</h2>
<p>Jahrzehnte von Landsat-Bildern haben das Schrumpfen des Aralsees, das Wachstum von Städten wie Dubai und Las Vegas, die Abholzung im Amazonas und den Rückzug von Gebirgsgletschern dokumentiert. Weil jeder Satellit mit seinem Vorgänger kreuzkalibriert ist, lassen sich die Messungen über Generationen hinweg vergleichen.</p>
<h2>Wie es weitergeht</h2>
<p>NASA und USGS entwickeln eine Nachfolgemission, Landsat Next, die mehr Spektralbänder und häufigere Aufnahmen bringen und die Reihe bis in die 2030er fortsetzen soll.</p>""",
    faq=[("Wie oft nimmt Landsat denselben Ort auf?", "Jeder Satellit wiederholt seine Spur alle 16 Tage; Landsat 8 und 9 zusammen alle 8 Tage."),
         ("Sind Landsat-Daten kostenlos?", "Ja. Das komplette Archiv ist seit 2008 kostenlos, verfügbar über USGS EarthExplorer und Cloud-Plattformen."),
         ("Welche Auflösung hat Landsat?", "Etwa 30 m für die meisten Bänder, 15 m panchromatisch und 100 m thermal."),
         ("Wie hoch kreist Landsat?", "Etwa 705 km auf einer sonnensynchronen Bahn mit rund 98,2° Neigung.")],
    related=["sentinel", "noaa-weather", "ground-track-vs-footprint", "leo-meo-geo"],
))

PAGES.append(dict(
    key="turksat-gokturk", kind="k1", lang="de", path="/de/satelliten/turksat-gokturk-imece/",
    title="Türkische Satelliten: Türksat, Göktürk, İMECE & RASAT",
    desc="Die Satelliten der Türkei erklärt: Türksat-Kommunikationssatelliten im geostationären Orbit und die Erdbeobachter Göktürk, RASAT und İMECE im niedrigen Orbit.",
    h1="Türkische Satelliten: Türksat, Göktürk und İMECE",
    intro="Die Türkei betreibt zwei ganz unterschiedliche Arten von Satelliten: Türksat-Kommunikationssatelliten im geostationären Orbit etwa 35.786 km hoch und Erdbeobachtungssatelliten wie Göktürk und İMECE auf niedrigen sonnensynchronen Bahnen.",
    facts=[("Kommunikation", "Türksat-Reihe, geostationär, etwa 35.786 km"), ("Erdbeobachtung", "Göktürk-1, Göktürk-2, RASAT, İMECE im LEO"),
           ("EO-Orbit", "sonnensynchron, etwa 680–700 km"), ("Neuester GEO", "Türksat 6A (2024)"), ("Neuester EO", "İMECE (2023)")],
    shot="3_cities",
    body="""<h2>Zwei Arten türkischer Satelliten</h2>
<p>Türkische Satelliten teilen sich in zwei Gruppen mit völlig verschiedenen Bahnen. Kommunikationssatelliten stehen über einem festen Punkt des Äquators und versorgen Fernsehen, Radio und Datenverbindungen, während Erdbeobachtungssatelliten tief und schnell fliegen und den ganzen Planeten überstreichen, um Bilder aufzunehmen. Auf einer Satellitenkarte verhalten sie sich gegensätzlich: Die einen bewegen sich kaum, die anderen überqueren die Türkei in wenigen Minuten.</p>
<h2>Türksat: Kommunikation im geostationären Orbit</h2>
<p>Türksat A.Ş. betreibt die Kommunikationssatelliten des Landes. Sie stehen im geostationären Orbit, etwa 35.786 km über dem Äquator, wo ein Umlauf einen Sterntag dauert – jeder Satellit scheint daher am Himmel stillzustehen. Darum können Satellitenschüsseln dauerhaft auf einen Punkt ausgerichtet bleiben. Zu den Orbitpositionen von Türksat gehören 31° Ost, 42° Ost und 50° Ost.</p>
<ul>
<li><b>Türksat 3A</b> (2008) und <b>Türksat 4A / 4B</b> (2014–2015) versorgen die Türkei, Europa, den Nahen Osten und weitere Regionen.</li>
<li><b>Türksat 5A und 5B</b> (2021) brachten zusätzliche Kapazität, bei 5B auch Hochdurchsatz im Ka-Band.</li>
<li><b>Türksat 6A</b> (gestartet im Juli 2024) ist der erste weitgehend in der Türkei entwickelte Kommunikationssatellit.</li>
</ul>
<h2>Erdbeobachtungssatelliten im niedrigen Orbit</h2>
<ul>
<li><b>RASAT</b> (2011): ein kleiner Beobachtungssatellit von TÜBİTAK UZAY, der erste in der Türkei entworfene und gebaute.</li>
<li><b>Göktürk-2</b> (2012): ein hochauflösender Bildsatellit, entwickelt mit TÜBİTAK und der türkischen Industrie.</li>
<li><b>Göktürk-1</b> (2016): ein militärischer Aufklärungssatellit mit Auflösung unter einem Meter.</li>
<li><b>İMECE</b> (April 2023): ein im Land entwickelter Bildsatellit mit Auflösung unter einem Meter von TÜBİTAK UZAY, gestartet als Mitfluggelegenheit bei SpaceX.</li>
</ul>
<p>Diese Satelliten nutzen sonnensynchrone Bahnen in etwa 680–700 km Höhe, überqueren den Äquator jeden Tag zur selben Ortszeit und fliegen täglich einige Male über die Türkei. Angaben zu Auflösung und Betriebsstatus ändern sich mit der Zeit – prüfe für aktuelle Details die offiziellen Quellen.</p>
<h2>Sie verfolgen</h2>
<p>Beobachtungssatelliten im niedrigen Orbit wie İMECE sind wie andere Satelliten katalogisiert und lassen sich auf einer Live-Karte verfolgen; ihre Überflüge ziehen grob von Nord nach Süd über das Land. Geostationäre Türksat-Satelliten sind ein anderer Fall: Auf der Karte hängen sie über dem Äquator, „Tracking“ heißt bei ihnen vor allem, die Orbitposition zu kennen und die Schüssel darauf auszurichten.</p>
<p>OrbitGrid ist auf den Verkehr im niedrigen Erdorbit ausgelegt, geostationäre Kommunikationssatelliten stehen also nicht im Mittelpunkt. Besonders nützlich ist die App für die Türkei bei der Rasteranalyse: Du wählst das ganze Land oder eine seiner 81 Provinzen, teilst sie in flächengleiche Zellen und siehst, welche Satelliten über jede Provinz fliegen, wie viele einzelne Satelliten auftauchen, wie lange Zellen belegt sind und wo die längsten Lücken liegen. Die Ergebnisse lassen sich in türkischer Zeit anzeigen.</p>
<h2>Das Raumfahrtprogramm im Überblick</h2>
<p>Türksat steuert seine geostationäre Flotte von Bodenstationen in der Türkei aus, TÜBİTAK UZAY entwickelt Beobachtungssatelliten und ihre Bodensysteme. Die 2018 gegründete Türkische Raumfahrtagentur (TUA) koordiniert das nationale Raumfahrtprogramm, zu dem weitere Beobachtungssatelliten und Studien zu Mondmissionen gehören.</p>
<h2>Warum beide Bahnen wichtig sind</h2>
<div class="table-scroll"><table>
<tr><th></th><th>Türksat (GEO)</th><th>Göktürk / İMECE (LEO)</th></tr>
<tr><td>Höhe</td><td>etwa 35.786 km</td><td>etwa 680–700 km</td></tr>
<tr><td>Umlaufzeit</td><td>ein Sterntag</td><td>etwa 98 Min.</td></tr>
<tr><td>Zweck</td><td>Rundfunk, Kommunikation</td><td>Bildaufnahme, Kartierung</td></tr>
<tr><td>Abdeckung</td><td>eine feste große Region</td><td>mit der Zeit die ganze Erde</td></tr>
</table></div>""",
    faq=[("Wo stehen die Türksat-Satelliten?", "Im geostationären Orbit etwa 35.786 km über dem Äquator, unter anderem auf den Positionen 31° Ost, 42° Ost und 50° Ost."),
         ("Was ist İMECE?", "Ein Erdbeobachtungssatellit mit Auflösung unter einem Meter, entwickelt von TÜBİTAK UZAY und im April 2023 in eine sonnensynchrone niedrige Bahn gestartet."),
         ("Wurde Türksat 6A in der Türkei gebaut?", "Ja, er ist der erste weitgehend im Land entwickelte türkische Kommunikationssatellit, gestartet im Juli 2024."),
         ("Kann ich Türksat-Satelliten wandern sehen?", "Nein. Geostationäre Satelliten bleiben relativ zum Boden an derselben Stelle – deshalb müssen sich Schüsseln nicht bewegen.")],
    related=["leo-meo-geo", "satellite-coverage-heatmap", "sentinel", "landsat"],
))

PAGES.append(dict(
    key="see-satellites-tonight", kind="k2", lang="de", path="/de/ratgeber/satelliten-sehen-heute-nacht/",
    title="Satelliten sehen heute Nacht: So klappt es mit bloßem Auge",
    desc="So siehst du heute Nacht Satelliten mit bloßem Auge: die beste Zeit nach Sonnenuntergang, wohin du schaust, Satellit oder Flugzeug und welche am hellsten sind.",
    h1="Satelliten am Himmel sehen – heute Nacht",
    intro="In jeder klaren Nacht kann ein geduldiger Beobachter mehrere Satelliten ohne Fernglas entdecken. Der Trick ist zu wissen, wann du schauen musst, wohin und wonach.",
    facts=[],
    shot="1_live",
    body="""<h2>Warum Satelliten überhaupt sichtbar sind</h2>
<p>Satelliten haben keine eigenen hellen Lichter. Du siehst Sonnenlicht, das von ihren Solarpanels und ihrem Körper reflektiert wird. Daraus folgt eine einfache Regel: Du musst im Dunkeln stehen, während der Satellit Hunderte Kilometer über dir noch im Sonnenlicht ist. Das ist vor allem in den ersten zwei Stunden nach Sonnenuntergang und den letzten zwei Stunden vor Sonnenaufgang der Fall.</p>
<p>Später in der Nacht liegen niedrige Satelliten im Erdschatten und verschwinden. Höhere bleiben länger beleuchtet, und um den Hochsommer herum bleiben in mittleren bis hohen Breiten manche Satelliten die ganze Nacht im Sonnenlicht.</p>
<h2>Schritt für Schritt</h2>
<ol class="checks">
<li><b>Wähl eine Zeit</b> 45 Minuten bis 2 Stunden nach Sonnenuntergang oder vor Sonnenaufgang.</li>
<li><b>Such dir einen dunklen Ort</b> abseits von Straßenlaternen und gib deinen Augen etwa 10–15 Minuten zum Anpassen. Schau nicht auf dein Handy mit voller Helligkeit.</li>
<li><b>Schau nach oben, nicht zum Horizont.</b> Satelliten hoch über dir sind näher und heller; tiefe werden von der dickeren Luftschicht gedämpft.</li>
<li><b>Such langsam ab.</b> Du suchst einen ruhigen, sternartigen Punkt, der gleichmäßig zieht und in wenigen Minuten einen guten Teil des Himmels überquert.</li>
<li><b>Nutze eine Vorhersage</b> für helle Ziele wie die ISS, damit du Startzeit, Richtung und maximale Höhe kennst.</li>
</ol>
<h2>Satellit oder Flugzeug?</h2>
<ul>
<li><b>Flugzeuge</b> blinken, zeigen meist rote und grüne Positionslichter und sind oft zu hören.</li>
<li><b>Satelliten</b> leuchten ruhig, blinken nicht und ziehen lautlos auf gerader Linie.</li>
<li><b>Verblassen:</b> Ein Satellit kann mitten am Himmel schwächer werden und verschwinden, wenn er in den Erdschatten eintritt. Flugzeuge tun das nicht.</li>
<li><b>Kurze Lichtblitze</b> entstehen, wenn ein Satellit die Sonne in einem bestimmten Winkel reflektiert und danach wieder verblasst.</li>
</ul>
<h2>Die leichtesten Ziele</h2>
<div class="table-scroll"><table>
<tr><th>Objekt</th><th>Typische Helligkeit</th><th>Hinweise</th></tr>
<tr><td>ISS</td><td>sehr hell, bis etwa −4 mag</td><td>unverwechselbar, bis etwa 6 Minuten pro Überflug</td></tr>
<tr><td>Tiangong</td><td>hell</td><td>am besten aus niedrigeren und mittleren Breiten</td></tr>
<tr><td>Starlink-Zug</td><td>mittel</td><td>nur wenige Tage nach einem Start</td></tr>
<tr><td>Hubble</td><td>mittel</td><td>nur aus niedrigeren Breiten</td></tr>
<tr><td>Raketenstufen, ältere Satelliten</td><td>schwach bis mittel</td><td>in jeder Nacht viele zufällige Überflüge</td></tr>
</table></div>
<h2>Jahreszeit und Breitengrad</h2>
<p>Die Bahnneigung eines Satelliten begrenzt, wo man ihn sehen kann. Die ISS mit 51,6° ist von den meisten bewohnten Orten aus sichtbar, Hubble mit 28,5° dagegen aus Nordeuropa kaum. Auch die Jahreszeit spielt mit: Um die Sommersonnenwende bleiben Satelliten in den kurzen Nächten länger beleuchtet, was mehr sichtbare Überflüge, aber ein kürzeres Dunkelfenster bedeutet; im Winter ist das Dunkelfenster lang, doch niedrige Satelliten tauchen früher in den Schatten ein.</p>
<h2>Mit einer App</h2>
<p>Eine Live-Karte zeigt, was gerade über dir ist, und eine Überflugvorhersage sagt dir genau, wann etwas aufgeht. OrbitGrid zeigt die Live-Positionen von Tausenden Satelliten, berechnet aus aktuellen CelesTrak-Daten, und die Pro-Beobachtervorhersage listet Überflüge für deinen Standort mit Richtung, Höhenwinkel und Entfernung. Für helle Sichtungen mit bloßem Auge konzentrierst du dich auf hohe Überflüge in der Dämmerung.</p>
<h2>Satelliten fotografieren</h2>
<p>Mit einer Kamera auf dem Stativ, einem Weitwinkelobjektiv und Belichtungszeiten von 10–30 Sekunden erscheinen Satelliten als dünne Linien im Sternfeld. Mit einem vorhergesagten Überflug kannst du den richtigen Himmelsausschnitt schon vorher wählen.</p>""",
    faq=[("Wann sieht man Satelliten am besten?", "Etwa 45 Minuten bis 2 Stunden nach Sonnenuntergang oder vor Sonnenaufgang, wenn dein Himmel dunkel ist, die Satelliten über dir aber noch beleuchtet sind."),
         ("Brauche ich ein Teleskop?", "Nein. Die hellsten Satelliten siehst du leicht mit bloßem Auge. Für schwächere hilft ein Fernglas; Teleskope haben ein zu kleines Gesichtsfeld, um schnellen Überflügen zu folgen."),
         ("Warum ist der Satellit plötzlich verschwunden?", "Er ist in den Erdschatten eingetreten. Satelliten leuchten nur, solange die Sonne sie beleuchtet."),
         ("Wie viele Satelliten kann ich in einer Nacht sehen?", "Von einem dunklen Ort in der Dämmerung oft mehrere bis ein Dutzend oder mehr, je nach Standort, Jahreszeit und wie lange du schaust.")],
    related=["iss", "starlink-train", "satellite-pass-prediction", "tiangong"],
))

PAGES.append(dict(
    key="starlink-train", kind="k2", lang="de", path="/de/ratgeber/starlink-zug/",
    title="Starlink-Zug: Was er ist & wie du ihn heute Nacht siehst",
    desc="Was der Starlink-Zug am Himmel ist, warum er nur nach Starts erscheint, wie lange er sichtbar bleibt und wann du heute einen Starlink-Zug siehst.",
    h1="Der Starlink-Zug: was er ist und wie du ihn siehst",
    intro="Eine Kette heller Punkte, die im Gänsemarsch über den Himmel zieht, ist fast immer eine frisch gestartete Gruppe von Starlink-Satelliten. Der „Zug“ hält nur wenige Tage – das Timing ist alles.",
    facts=[],
    shot="1_live",
    body="""<h2>Was du da siehst</h2>
<p>SpaceX startet Starlink-Satelliten in Gruppen von einigen Dutzend auf einer einzigen Rakete. Nach der Abtrennung driften sie langsam auseinander, folgen aber fast derselben Bahn – vom Boden aus erscheinen sie deshalb als Reihe von Punkten, die hintereinander ziehen. Danach steigt jeder Satellit mit seinen elektrischen Triebwerken von der niedrigen Aussetzbahn auf seine Arbeitshöhe, ein Vorgang, der Wochen dauert.</p>
<p>In den ersten Tagen sind die Satelliten tiefer, enger beieinander und so ausgerichtet, dass ihre flachen Flächen viel Sonnenlicht reflektieren. Diese Kombination macht den Zug hell und auffällig. Während sie aufsteigen, sich verteilen und in ihre Betriebslage wechseln, zieht sich die Reihe in die Länge, es entstehen Lücken, und sie werden deutlich schwächer.</p>
<h2>Wie lange ein Zug sichtbar ist</h2>
<ul>
<li><b>Die ersten 1–3 Tage:</b> enge, helle Reihe – der eindrucksvollste Anblick.</li>
<li><b>Bis etwa ein bis zwei Wochen:</b> Die Reihe löst sich in eine lockere Kette schwächerer Punkte auf.</li>
<li><b>Danach:</b> Die Satelliten verteilen sich über ihre Bahnebene und sind, wenn überhaupt, nur noch einzeln sichtbar.</li>
</ul>
<p>Die genaue Sichtbarkeit hängt vom Start, der Bahn, der Jahreszeit und deinem Breitengrad ab – nimm diese Angaben als grobe Richtwerte.</p>
<h2>So siehst du heute Nacht einen Starlink-Zug</h2>
<ol class="checks">
<li><b>Prüfe, ob es kürzlich einen Start gab.</b> SpaceX startet Starlink-Gruppen häufig; ein Start in den letzten Tagen ist deine beste Chance.</li>
<li><b>Hol dir eine Vorhersage für genau diese Gruppe.</b> Neue Satelliten brauchen frische Bahnelemente; frühe Vorhersagen beruhen auf vorläufigen Daten und werden in den ersten Tagen verfeinert.</li>
<li><b>Beobachte in der Dämmerung.</b> Züge sind in den Stunden nach Sonnenuntergang oder vor Sonnenaufgang sichtbar, wenn sie beleuchtet sind und du im Dunkeln stehst.</li>
<li><b>Schau ein paar Minuten früher entlang der vorhergesagten Bahn</b> und bleib dran: Ein Zug kann mehrere Minuten brauchen, bis er ganz vorbeigezogen ist.</li>
<li><b>Achte auf das Verblassen.</b> Die Satelliten an der Spitze können nacheinander im Erdschatten verschwinden.</li>
</ol>
<h2>Vorhersagen für neue Starts</h2>
<p>Direkt nach einem Start hat der offizielle Katalog oft noch keine eigenen Bahnelemente für jeden Satelliten. CelesTrak veröffentlicht für aktuelle Starts ergänzende Daten, darunter vom Betreiber gelieferte Elemente, um diese Lücke zu schließen. Die Vorhersagen werden besser, sobald die Objekte verfolgt und identifiziert sind – schau also kurz vor der Beobachtung noch einmal nach. Weil die Satelliten beim Anheben ihrer Bahn manövrieren, werden ältere Elemente schnell ungenau.</p>
<h2>Auf der Karte</h2>
<p>Auf einer Live-Satellitenkarte erscheint eine neue Gruppe als Haufen dicht beieinander liegender Punkte auf derselben Bodenspur, der sich allmählich entlang der Spur streckt. In OrbitGrid zeigt die Starlink-Gruppe auf der Live-Karte, wie sich die Konstellation füllt, und ein Tipp auf einen Satelliten verrät seine aktuelle Höhe – so siehst du, ob er noch tief ist und steigt oder schon in seiner Betriebsschale fliegt. Auch das Datenalter wird angezeigt, was bei frischen Starts wichtig ist.</p>
<h2>Ist das ein UFO?</h2>
<p>Starlink-Züge haben viele UFO-Meldungen ausgelöst, weil eine wandernde Lichterkette ungewohnt ist. Die Merkmale sind immer dieselben: ruhige Lichter, kein Geräusch, konstante Geschwindigkeit, gleiche Abstände und dieselbe Bahn – oft verblassen sie nahe derselben Himmelsstelle, wenn ein Satellit nach dem anderen in den Erdschatten eintritt.</p>""",
    faq=[("Warum sehen Starlink-Satelliten wie ein Zug aus?", "Sie werden gemeinsam von einer Rakete ausgesetzt und folgen anfangs fast derselben Bahn, also ziehen sie hintereinander auf demselben Weg."),
         ("Wie lange nach einem Start kann ich den Zug sehen?", "Am hellsten ist er in den ersten ein bis drei Tagen; meist verblasst er und löst sich innerhalb von etwa ein bis zwei Wochen auf."),
         ("Kann ich Starlink-Züge jede Nacht sehen?", "Nein. Nur nach kürzlichen Starts und nur, wenn die Gruppe in der Dämmerung über deine Gegend zieht."),
         ("Sind Starlink-Züge gefährlich?", "Nein. Es sind gewöhnliche Satelliten, die ihre Bahn anheben. Für Menschen am Boden besteht keine Gefahr.")],
    related=["starlink", "see-satellites-tonight", "satellite-pass-prediction", "tle-and-sgp4"],
))

PAGES.append(dict(
    key="leo-meo-geo", kind="k2", lang="de", path="/de/ratgeber/leo-meo-geo-umlaufbahnen/",
    title="LEO, MEO und GEO: Satelliten-Umlaufbahnen einfach erklärt",
    desc="LEO, MEO und GEO erklärt: Höhen, Umlaufzeiten, Tempo, Signalverzögerung und Nutzung, dazu sonnensynchrone, polare und stark elliptische Bahnen.",
    h1="LEO, MEO und GEO: die wichtigsten Arten von Umlaufbahnen",
    intro="Satelliten werden danach eingeteilt, wie hoch sie fliegen – und die Höhe bestimmt fast alles andere: wie lange ein Umlauf dauert, wie schnell der Satellit ist, wie viel von der Erde er sieht und wie lange Signale brauchen.",
    facts=[],
    shot="4_dashboard",
    body="""<h2>Die drei Hauptbereiche</h2>
<div class="table-scroll"><table>
<tr><th></th><th>LEO</th><th>MEO</th><th>GEO</th></tr>
<tr><td>Höhe</td><td>etwa 160–2.000 km</td><td>etwa 2.000–35.786 km</td><td>35.786 km</td></tr>
<tr><td>Umlaufzeit</td><td>etwa 88–127 Min.</td><td>etwa 2–24 Std. (GPS etwa 12 Std.)</td><td>ein Sterntag (23 Std. 56 Min.)</td></tr>
<tr><td>Geschwindigkeit</td><td>etwa 7–7,8 km/s</td><td>etwa 3,9 km/s bei GPS</td><td>etwa 3,07 km/s</td></tr>
<tr><td>Beispiele</td><td>ISS, Starlink, Hubble, Erdbeobachtung</td><td>GPS, Galileo, GLONASS</td><td>TV-Satelliten, GOES, Meteosat</td></tr>
</table></div>
<h2>Niedriger Erdorbit (LEO)</h2>
<p>Die meisten aktiven Satelliten fliegen im LEO. Die Nähe zur Erde bringt scharfe Bilder, geringe Signalverzögerung und günstigere Starts. Die Kehrseite: Jeder Satellit sieht nur eine kleine Fläche und ist in Minuten über dich hinweg, für durchgehende Abdeckung braucht es also viele Satelliten – deshalb zählen Breitband-Konstellationen Hunderte oder Tausende. Unterhalb von etwa 500–600 km zieht der Luftwiderstand ausgediente Satelliten innerhalb von Jahren herunter; weiter oben kann Schrott Jahrzehnte oder Jahrhunderte bleiben.</p>
<h3>Besondere LEO-Bahnen</h3>
<ul>
<li><b>Polare Bahnen</b> (Neigung nahe 90°) überqueren beide Pole, der Satellit sieht mit der Zeit also den ganzen Planeten. Iridium und OneWeb nutzen nahezu polare Bahnen.</li>
<li><b>Sonnensynchrone Bahnen</b> (etwa 96°–99°, rückläufig) sind so geneigt, dass sich die Bahnebene um etwa ein Grad pro Tag dreht und mit der Sonne Schritt hält. Der Satellit überfliegt jeden Ort zur selben lokalen Sonnenzeit – ideal für Bildaufnahmen. Landsat, Sentinel-2 und die NOAA-Wettersatelliten nutzen sie.</li>
<li><b>Mittel geneigte Bahnen</b> wie die 51,6° der ISS oder die 53°-Schalen von Starlink verbringen mehr Zeit über den dicht besiedelten mittleren Breiten.</li>
</ul>
<h2>Mittlerer Erdorbit (MEO)</h2>
<p>Im MEO sind die Navigationskonstellationen zu Hause. GPS fliegt in etwa 20.200 km Höhe mit rund 12 Stunden Umlaufzeit; jeder Satellit sieht einen großen Teil der Erde, sodass etwa 24–30 Satelliten den Globus abdecken. In diesem Bereich liegen auch die Van-Allen-Strahlungsgürtel, die Konstrukteure berücksichtigen müssen. Manche Breitbandsysteme nutzen MEO um 8.000 km als Mittelweg zwischen LEO und GEO.</p>
<h2>Geostationärer Orbit (GEO)</h2>
<p>In 35.786 km Höhe über dem Äquator schafft ein ostwärts fliegender Satellit einen Umlauf pro Sterntag und bleibt über demselben Punkt am Boden. Schüsseln können fest montiert werden, und drei Satelliten decken fast die ganze Erde außer den Polargebieten ab. Der Nachteil ist die Entfernung: Ein Signal hinauf und wieder hinunter braucht etwa eine Viertelsekunde – in Gesprächen spürbar. Geosynchrone Bahnen mit etwas Neigung beschreiben am Himmel eine Acht, statt stillzustehen.</p>
<h2>Andere Bahnen</h2>
<ul>
<li><b>Stark elliptische Bahnen</b> wie Molnija (etwa 63,4° Neigung, Umlaufzeit etwa 12 Stunden) verbringen die meiste Zeit hoch über einer Erdhälfte – nützlich für hohe Breiten.</li>
<li><b>Lagrange-Punkte</b> wie L2 von Sonne und Erde, wo das James-Webb-Weltraumteleskop arbeitet, sind gar keine Erdumlaufbahnen.</li>
</ul>
<h2>Signalverzögerung auf einen Blick</h2>
<p>Licht legt etwa 300.000 km pro Sekunde zurück. Ein gerader Weg hinauf zum LEO und zurück kostet nur wenige Millisekunden, zum GEO etwa 240 ms für die Strecke Boden–Satellit–Boden. In der Praxis kommen Routing und Verarbeitung noch hinzu.</p>
<h2>Den Unterschied auf der Karte sehen</h2>
<p>Auf einer Live-Karte rasen LEO-Satelliten mit welligen Bodenspuren vorbei, MEO-Satelliten kriechen, und GEO-Satelliten stehen still. OrbitGrid konzentriert sich auf den dichten LEO-Verkehr, darunter Starlink, OneWeb, Iridium, die ISS und Erdbeobachtungssatelliten, und zeigt außerdem GPS. Mit dem kostenlosen Orbit-Rechner auf dieser Website siehst du, wie sich Umlaufzeit und Geschwindigkeit mit der Höhe ändern.</p>""",
    faq=[("In welcher Höhe liegt der niedrige Erdorbit?", "Etwa von 160 km bis rund 2.000 km. Die meisten aktiven Satelliten, auch ISS und Starlink, fliegen im LEO."),
         ("Ist GPS im LEO oder MEO?", "Im MEO. GPS-Satelliten kreisen in etwa 20.200 km Höhe mit einer Umlaufzeit von rund 12 Stunden."),
         ("Warum bewegen sich geostationäre Satelliten nicht?", "In 35.786 km über dem Äquator dauert ihr Umlauf einen Sterntag – genauso lange, wie sich die Erde einmal dreht –, also bleiben sie über einem Punkt."),
         ("Welche Bahn hat die geringste Latenz?", "LEO, weil der Satellit am nächsten ist. GEO fügt für die Strecke Boden–Satellit–Boden etwa eine Viertelsekunde hinzu.")],
    related=["gps", "turksat-gokturk", "ground-track-vs-footprint", "starlink"],
))

PAGES.append(dict(
    key="tle-and-sgp4", kind="k2", lang="de", path="/de/ratgeber/tle-sgp4-erklaert/",
    title="Was ist ein TLE? Two-Line Elements und SGP4 erklärt",
    desc="Was ein TLE (Two-Line Element Set) ist, was jedes Feld bedeutet, wie das SGP4-Modell daraus Satellitenpositionen berechnet und wie genau diese Vorhersagen sind.",
    h1="Was ist ein TLE? Two-Line Elements und SGP4",
    intro="Fast jeder Satelliten-Tracker, von einfachen Websites bis zu Profi-Tools, startet mit denselben Daten: einem Two-Line Element Set (TLE) und dem SGP4-Modell, das daraus die Position zu jedem Zeitpunkt berechnet.",
    facts=[],
    shot="4_dashboard",
    body="""<h2>Ein TLE in einem Satz</h2>
<p>Ein Two-Line Element Set ist ein kompakter Textdatensatz, meist zwei Zeilen mit je 69 Zeichen, oft mit einer Namenszeile darüber, der die Bahn eines Satelliten zu einem bestimmten Zeitpunkt beschreibt, der <b>Epoche</b>. Das Format stammt noch aus der Lochkartenzeit und wird bis heute von der US Space Force über Space-Track verbreitet und von CelesTrak weitergegeben.</p>
<h2>Was drinsteckt</h2>
<div class="table-scroll"><table>
<tr><th>Feld</th><th>Bedeutung</th></tr>
<tr><td>Katalognummer</td><td>Die NORAD-ID des Objekts, z. B. 25544 für die ISS</td></tr>
<tr><td>Internationale Kennung</td><td>Startjahr, Startnummer und Objektteil</td></tr>
<tr><td>Epoche</td><td>Der Zeitpunkt, auf den sich die Elemente beziehen (Jahr und Tagesbruchteil)</td></tr>
<tr><td>Inklination</td><td>Neigung der Bahn gegenüber dem Äquator, in Grad</td></tr>
<tr><td>RAAN</td><td>Rektaszension des aufsteigenden Knotens: wo die Bahn den Äquator nordwärts kreuzt</td></tr>
<tr><td>Exzentrizität</td><td>Wie elliptisch die Bahn ist (0 = kreisförmig)</td></tr>
<tr><td>Argument des Perigäums</td><td>Wo auf der Bahn der tiefste Punkt liegt</td></tr>
<tr><td>Mittlere Anomalie</td><td>Wo sich der Satellit zur Epoche auf der Bahn befindet</td></tr>
<tr><td>Mittlere Bewegung</td><td>Umläufe pro Tag, etwa 15,5 bei der ISS</td></tr>
<tr><td>B* (Widerstandsterm)</td><td>Wie stark der Luftwiderstand auf das Objekt wirkt</td></tr>
<tr><td>Prüfsumme</td><td>Eine letzte Ziffer pro Zeile, um Übertragungsfehler zu erkennen</td></tr>
</table></div>
<p>Es sind <b>mittlere Elemente</b>: gemittelte Werte, die an ein bestimmtes Modell angepasst wurden, keine Momentaufnahme. Deshalb sollte ein TLE mit dem Modell verwendet werden, für das es erstellt wurde.</p>
<h2>Was SGP4 macht</h2>
<p>SGP4 (Simplified General Perturbations 4) ist das zu den TLEs passende Bahnmodell. Aus einem TLE und einer Zeit berechnet es Position und Geschwindigkeit des Satelliten und berücksichtigt die wichtigsten Effekte, die eine einfache Kepler-Bahn stören: die Abplattung der Erde, den Luftwiderstand und – über seine Erweiterung für den tiefen Raum (SDP4) – Sonne und Mond bei Bahnen mit mehr als etwa 225 Minuten Umlaufzeit. Dokumentiert wurde es 1980 im Spacetrack Report No. 3, eine aktualisierte Referenzversion veröffentlichten Vallado und Kollegen 2006.</p>
<p>SGP4 liefert Koordinaten in einem Bezugssystem namens TEME, die Tracker in Breite, Länge und Höhe oder für einen Beobachter in Azimut und Höhenwinkel umrechnen.</p>
<h2>Wie genau ist das?</h2>
<ul>
<li><b>Nahe der Epoche:</b> Die Fehler liegen bei typischen LEO-Objekten meist bei etwa einem Kilometer.</li>
<li><b>Mit der Zeit:</b> Die Fehler wachsen, oft um einige Kilometer pro Tag, schneller bei niedrigen Satelliten mit viel Luftwiderstand und bei hoher Sonnenaktivität.</li>
<li><b>Manöver:</b> Zündet ein Satellit nach der Epoche seine Triebwerke, ist das TLE schlicht veraltet, bis neue Elemente erscheinen.</li>
</ul>
<p>Für Überflugvorhersagen mit bloßem Auge reicht ein TLE, das einige Tage alt ist, meist aus; für präzise Arbeit nimmst du die neuesten verfügbaren Daten.</p>
<h2>Über das klassische Format hinaus</h2>
<p>Die fünfstellige Katalognummer endet bei 99.999, und der Katalog nähert sich dieser Grenze. CelesTrak und Space-Track veröffentlichen dieselben „General Perturbations“-Daten daher auch im CCSDS-Format Orbit Mean-Elements Message (OMM), als XML, JSON oder CSV, das größere Katalognummern unterstützt. Die Werte gehen genauso in SGP4 ein.</p>
<h2>Wie Tracker das nutzen</h2>
<p>Eine Live-Karte lädt aktuelle Elemente, rechnet SGP4 für jeden Satelliten viele Male pro Sekunde und zeichnet die Ergebnisse. OrbitGrid arbeitet genau so: Die App nutzt CelesTrak-Daten, berechnet die Positionen in jedem Frame mit SGP4 neu und zeigt für jeden Satelliten Datenquelle und Datenalter, dazu einen Hinweis auf die Genauigkeitsgrenzen von SGP4. Tippe einen Satelliten an, um die oben beschriebenen Bahnelemente zu sehen.</p>""",
    faq=[("Wofür steht TLE?", "Two-Line Element Set: zwei Textzeilen, die die Bahn eines Satelliten zu einer bestimmten Epoche beschreiben, gedacht für das SGP4-Modell."),
         ("Wo bekomme ich TLEs?", "CelesTrak veröffentlicht sie kostenlos, zusammen mit dem OMM-Format. Die ursprüngliche Quelle ist die US Space Force über Space-Track."),
         ("Wie oft werden TLEs aktualisiert?", "Viele Objekte bekommen etwa täglich oder mehrmals pro Woche neue Elemente; manövrierende Satelliten wie die ISS teils häufiger."),
         ("Kann ich TLEs mit einem anderen Bahnmodell nutzen?", "Nicht zuverlässig. TLEs sind an SGP4 angepasste mittlere Elemente, andere Modelle liefern damit schlechtere Ergebnisse.")],
    related=["satellite-pass-prediction", "ground-track-vs-footprint", "space-debris", "best-satellite-tracker-apps"],
))

PAGES.append(dict(
    key="satellite-pass-prediction", kind="k2", lang="de", path="/de/ratgeber/satelliten-ueberflug-vorhersage/",
    title="Satelliten-Überflüge vorhersagen: So liest du die Prognose",
    desc="So funktionieren Überflugvorhersagen: Auf- und Untergang, Azimut, maximale Höhe, Entfernung und Sichtbarkeit, warum sich Prognosen ändern und Tipps.",
    h1="Satelliten-Überflugvorhersagen erklärt",
    intro="Eine Überflugvorhersage sagt dir, wann ein Satellit über deinem Horizont aufgeht, wo er am höchsten steht und wann er untergeht. Sie richtig zu lesen entscheidet, ob du die ISS siehst oder in die falsche Himmelsecke starrst.",
    facts=[],
    shot="5_timeline",
    body="""<h2>Was ein Überflug ist</h2>
<p>Ein Überflug ist die Zeit, in der ein Satellit über deinem lokalen Horizont steht. Bei einem Satelliten im niedrigen Erdorbit dauert das einige Minuten bis etwa 10–15 Minuten, je nach Höhe und wie nah seine Bodenspur an dir vorbeiführt. Höhere Satelliten bleiben länger sichtbar; GPS-Satelliten können stundenlang über dem Horizont stehen.</p>
<h2>Die Zahlen einer Vorhersage</h2>
<ul>
<li><b>Aufgang (AOS):</b> wann der Satellit den Horizont oder eine gewählte Mindesthöhe überschreitet.</li>
<li><b>Maximale Höhe:</b> der höchste Winkel über dem Horizont während des Überflugs, von 0° (Horizont) bis 90° (genau senkrecht über dir). Höher ist besser.</li>
<li><b>Azimut:</b> die Himmelsrichtung, im Uhrzeigersinn ab Norden gemessen (90° Ost, 180° Süd, 270° West), bei Aufgang, Höchststand und Untergang.</li>
<li><b>Untergang (LOS):</b> wann er unter den Horizont oder die Mindesthöhe sinkt.</li>
<li><b>Entfernung:</b> der direkte Abstand zwischen dir und dem Satelliten. Er ist bei maximaler Höhe am kleinsten.</li>
</ul>
<h2>Sichtbare Überflüge vs. Funk-Überflüge</h2>
<p>Ein Satellit kann über deinem Horizont stehen, ohne sichtbar zu sein. Für eine Sichtung mit bloßem Auge müssen drei Bedingungen gleichzeitig erfüllt sein:</p>
<ol class="checks">
<li><b>Der Satellit steht über deinem Horizont</b>, idealerweise deutlich über 10–20°, um Gebäude und Dunst zu überragen.</li>
<li><b>Der Satellit ist beleuchtet</b>, also nicht im Erdschatten.</li>
<li><b>Dein Himmel ist dunkel</b>, grob gesagt steht die Sonne einige Grad unter dem Horizont.</li>
</ol>
<p>Funkamateure brauchen nur die erste Bedingung – deshalb gibt es Funk-Überflüge Tag und Nacht, während sichtbare Überflüge sich um Abend- und Morgendämmerung häufen.</p>
<h2>Wie Vorhersagen berechnet werden</h2>
<p>Der Tracker nimmt die neuesten Bahnelemente des Satelliten, rechnet seine Bahn mit SGP4 durch das Zeitfenster und wandelt die Position bei jedem Schritt in Höhenwinkel und Azimut für deine Koordinaten um. Er findet die Momente, in denen der Satellit Horizont oder Mindesthöhe kreuzt, den Höchststand und prüft bei sichtbaren Überflügen den Erdschatten und den Sonnenstand an deinem Ort.</p>
<h2>Warum sich Vorhersagen ändern</h2>
<ul>
<li><b>Ältere Daten:</b> Die Fehler wachsen mit dem Alter der Bahnelemente, ein eine Woche im Voraus berechneter Überflug kann sich um Sekunden bis Minuten verschieben. Aktualisiere kurz vorher.</li>
<li><b>Manöver:</b> Die ISS und andere Stationen heben ihre Bahn an oder weichen Schrott aus; jede neue Zündung ändert künftige Überflüge.</li>
<li><b>Luftwiderstand:</b> Bei starker Sonnenaktivität dehnt sich die obere Atmosphäre aus, und niedrige Satelliten werden stärker gebremst als vorhergesagt.</li>
<li><b>Dein Standort:</b> Schon einige Dutzend Kilometer können Höhenwinkel und Zeit bei hohen Überflügen spürbar verändern.</li>
</ul>
<h2>Tipps für den Umgang mit Vorhersagen</h2>
<ol class="checks">
<li><b>Bevorzuge hohe Überflüge</b>: Über etwa 40° ist der Satellit heller, näher und leichter zu finden.</li>
<li><b>Sei früh draußen</b>: Der Satellit geht schwach am Horizont auf und wird zum Höchststand hin heller.</li>
<li><b>Kenne die Himmelsrichtungen</b>, bevor der Überflug beginnt.</li>
<li><b>Prüfe die Zeitzone</b>: Viele Tools zeigen standardmäßig UTC.</li>
</ol>
<h2>Vorhersagen in OrbitGrid</h2>
<p>OrbitGrid Pro enthält eine Vorhersage sichtbarer Überflüge für einen Beobachter am Boden und listet Richtung, Höhenwinkel und Entfernung für jeden Überflug. Weil die App das Alter der CelesTrak-Daten jedes Satelliten zeigt, erkennst du, wie frisch eine Vorhersage ist; die Zeiten lassen sich in UTC, türkischer Zeit oder der Zeitzone deines Geräts anzeigen. Für Fragen auf Regionsebene wie „Wie viele Satelliten haben heute diese Provinz überquert?“ ist die Rasteranalyse das bessere Werkzeug.</p>""",
    faq=[("Was bedeutet maximale Höhe in einer Überflugvorhersage?", "Den höchsten Winkel, den der Satellit während des Überflugs über deinem Horizont erreicht. 90° ist genau senkrecht über dir; unter etwa 10° verdecken ihn oft Hindernisse."),
         ("Warum sehe ich den Satelliten bei einem vorhergesagten Überflug nicht?", "Er kann im Erdschatten sein, dein Himmel zu hell oder der Überflug zu tief. Funk-Überflüge enthalten auch Zeiten, in denen der Satellit nicht sichtbar ist."),
         ("Wie weit im Voraus sind Vorhersagen verlässlich?", "Für die Beobachtung mit bloßem Auge reichen meist einige Tage; aktualisiere kurz vorher, besonders bei der ISS."),
         ("Was ist eine Elevationsmaske?", "Eine Mindesthöhe, etwa 10°, unter der das Tool den Satelliten ignoriert, weil Gelände oder Gebäude ihn meist verdecken.")],
    related=["see-satellites-tonight", "tle-and-sgp4", "iss", "ground-track-vs-footprint"],
))

PAGES.append(dict(
    key="ground-track-vs-footprint", kind="k2", lang="de", path="/de/ratgeber/bodenspur-und-footprint/",
    title="Bodenspur vs. Footprint: Begriffe der Satellitenkarte erklärt",
    desc="Bodenspur, Footprint und Schwadbreite: was die Kartenbegriffe bedeuten, warum die Spur pro Umlauf nach Westen wandert und wie der Footprint wächst.",
    h1="Bodenspur, Footprint und Schwadbreite",
    intro="Satellitenkarten zeigen Linien und Kreise, die man leicht falsch liest. Die Bodenspur zeigt, wo ein Satellit senkrecht oben steht, der Footprint, wo er über dem Horizont ist, und die Schwadbreite, was ein Instrument tatsächlich sieht.",
    facts=[],
    shot="1_live",
    body="""<h2>Bodenspur</h2>
<p>Die Bodenspur ist der Weg, den der Punkt direkt unter dem Satelliten – der Subsatellitenpunkt – auf der Erdoberfläche zieht. Auf einer flachen Karte erscheint eine Kreisbahn meist als sinusartige Welle zwischen den Breiten, die ihrer Inklination entsprechen: bis 51,6° Nord und Süd bei der ISS, bis nahe an die Pole bei polumlaufenden Satelliten.</p>
<h3>Warum Spuren nach Westen wandern</h3>
<p>Während der Satellit einen Umlauf schafft, dreht sich die Erde unter ihm um etwa 0,25 Längengrade pro Minute weiter. Bei der ISS mit rund 92–93 Minuten Umlaufzeit kreuzt die nächste Spur den Äquator etwa 23° weiter westlich. Im Laufe eines Tages weben die Spuren ein Netz, das alle Längengrade zwischen ihren Breitengrenzen abdeckt.</p>
<h3>Sich wiederholende Spuren</h3>
<p>Manche Bahnen sind so ausgelegt, dass sich die Spuren exakt wiederholen. Landsat 8 und 9 wiederholen sich alle 16 Tage; GPS-Satelliten, die die Erde zweimal pro Sterntag umrunden, ziehen fast jeden Tag dieselbe Spur. Die Bodenspur eines geostationären Satelliten ist nur ein Punkt auf dem Äquator.</p>
<h2>Footprint (Sichtbarkeitskreis)</h2>
<p>Der Footprint ist die Fläche am Boden, von der aus der Satellit über dem Horizont steht oder über einer gewählten Mindesthöhe. Er ist ungefähr ein Kreis um den Subsatellitenpunkt, und seine Größe hängt von der Höhe ab.</p>
<div class="table-scroll"><table>
<tr><th>Satellit</th><th>Höhe</th><th>Footprint-Radius bei 0° Höhenwinkel</th><th>bei 10° Höhenwinkel</th></tr>
<tr><td>ISS</td><td>etwa 420 km</td><td>etwa 2.250 km</td><td>etwa 1.400 km</td></tr>
<tr><td>Starlink (typisch)</td><td>etwa 550 km</td><td>etwa 2.550 km</td><td>etwa 1.700 km</td></tr>
<tr><td>Iridium</td><td>etwa 780 km</td><td>etwa 3.000 km</td><td>etwa 2.100 km</td></tr>
<tr><td>GEO</td><td>35.786 km</td><td>etwa 9.000 km (etwa 42 % der Erde)</td><td>etwas kleiner</td></tr>
</table></div>
<p>Die Werte sind Näherungen für eine kugelförmige Erde. Ein Kommunikationssystem nutzt eine eigene Mindesthöhe (Starlink-Terminals etwa arbeiten erst oberhalb eines bestimmten Winkels gut), sein praktischer Footprint ist also kleiner als der Horizontkreis.</p>
<h2>Schwadbreite</h2>
<p>Ein Bild- oder Radarinstrument sieht nur einen Streifen entlang der Bodenspur, die Schwadbreite. Sie ist viel schmaler als der Footprint: etwa 185 km bei Landsat, etwa 290 km bei Sentinel-2 und bei sehr hochauflösenden Kameras nur einige bis einige Dutzend Kilometer. Ein Satellit kann über deinem Horizont stehen, ohne dich aufnehmen zu können.</p>
<h2>Welcher Begriff beantwortet deine Frage?</h2>
<ul>
<li><b>„Ist er gerade über mir?“</b> Nutze Bodenspur und Subsatellitenpunkt.</li>
<li><b>„Kann ich ihn sehen oder Kontakt aufnehmen?“</b> Nutze den Footprint mit Elevationsmaske oder eine Überflugvorhersage.</li>
<li><b>„Fotografiert er mein Gebiet?“</b> Nutze die Schwadbreite und den Aufnahmeplan des Betreibers.</li>
<li><b>„Wie oft überquert er meine Region?“</b> Nutze eine Regionsanalyse auf Basis der Bodenspur.</li>
</ul>
<h2>Auf der Karte von OrbitGrid</h2>
<p>Tippe in OrbitGrid auf einen Satelliten, um seine Bodenspur zusammen mit Höhe, Geschwindigkeit und Bahnelementen einzublenden. Die Regions- und Rasteranalyse arbeitet mit dem Subsatellitenpunkt: Sie erfasst auf die Millisekunde genau, welcher Satellit welche Zelle deines gewählten Gebiets betritt und verlässt – eine präzise, spurbasierte Methode, um zu messen, wie oft eine Region überflogen wird.</p>""",
    faq=[("Was ist die Bodenspur eines Satelliten?", "Der Weg auf der Erdoberfläche direkt unter dem Satelliten. Sie zeigt, wo er in jedem Moment senkrecht oben steht."),
         ("Warum wandert die Bodenspur bei jedem Umlauf nach Westen?", "Die Erde dreht sich unter der Bahn nach Osten, während eines ISS-Umlaufs um etwa 23 Längengrade, also beginnt jede neue Spur weiter westlich."),
         ("Wie groß ist der Footprint der ISS?", "Etwa 2.250 km Radius bis zum Horizont, oder etwa 1.400 km, wenn du mindestens 10° Höhenwinkel verlangst."),
         ("Ist der Footprint das, was der Satellit sieht?", "Nein. Bildinstrumente sehen nur einen schmalen Streifen, oft 100–300 km breit oder weniger.")],
    related=["satellite-coverage-heatmap", "leo-meo-geo", "satellite-pass-prediction", "landsat"],
))

PAGES.append(dict(
    key="satellite-coverage-heatmap", kind="k2", lang="de", path="/de/ratgeber/satelliten-abdeckung-heatmap/",
    title="Satelliten-Abdeckung als Heatmap: Überflüge nach Region & Raster",
    desc="Satellitenüberflüge über Land, Provinz oder Gebiet per Raster auswerten: flächengleiche Zellen, Überflüge, einzelne Satelliten, Belegung und Lücken.",
    h1="Abdeckungs-Heatmaps: Satellitenüberflüge über einer Region auswerten",
    intro="Eine Live-Karte zeigt, wo Satelliten gerade sind. Eine Abdeckungs-Heatmap beantwortet eine andere Frage: Wie oft überqueren Satelliten über Stunden oder Tage jeden Teil einer Region, und wo sind die Lücken?",
    facts=[],
    shot="2_heatmap",
    body="""<h2>Warum nach Regionen auswerten</h2>
<p>Fragen wie „Wie viele Starlink-Satelliten haben heute diese Provinz überquert?“, „Wann wird dieses Gebiet am seltensten überflogen?“ oder „Deckt eine polare Konstellation den Norden besser ab als den Süden?“ lassen sich durch Zuschauen auf einer Karte nicht beantworten. Du musst das Gebiet in Stücke teilen, jeden Satelliten durch das Zeitfenster rechnen und festhalten, wann er über welchem Stück ist.</p>
<h2>Schritt 1: die Region wählen</h2>
<ul>
<li><b>Ein Land</b>, für einen nationalen Überblick.</li>
<li><b>Provinzen oder Bundesländer</b>, um Verwaltungseinheiten zu vergleichen. Die 81 Provinzen der Türkei sind ein typisches Beispiel.</li>
<li><b>Ein gezeichnetes Gebiet</b>, für einen Hof, eine Stadt, eine Küste oder ein Testgelände.</li>
</ul>
<h2>Schritt 2: das Raster wählen</h2>
<p>Es gibt zwei gängige Wege, eine Region in Zellen zu teilen:</p>
<ul>
<li><b>Flächengleiche Zellen</b> mit fester Größe in km. Jede Zelle deckt dieselbe Bodenfläche ab, die Zahlen sind also direkt vergleichbar. Einfache Breiten-/Längengitter haben diese Eigenschaft nicht, weil Längengrade zu den Polen hin schmaler werden.</li>
<li><b>Zeilen × Spalten</b>: Das umschließende Rechteck wird in eine feste Anzahl Zellen geteilt. Das geht schnell und eignet sich für kleine oder regelmäßige Gebiete.</li>
</ul>
<p>Kleinere Zellen bringen mehr Details, aber mehr Rechenaufwand und über kurze Zeiträume unruhigere Ergebnisse; größere Zellen glätten das Bild.</p>
<h2>Schritt 3: die Kennzahlen wählen</h2>
<div class="table-scroll"><table>
<tr><th>Kennzahl</th><th>Was sie dir sagt</th></tr>
<tr><td>Überflüge</td><td>Wie oft irgendein Satellit die Zelle betreten hat</td></tr>
<tr><td>Einzelne Satelliten</td><td>Wie viele verschiedene Satelliten sie überquert haben</td></tr>
<tr><td>Belegte Zeit</td><td>Wie lange mindestens ein Satellit über der Zelle war</td></tr>
<tr><td>Längste Lücke</td><td>Die längste Zeitspanne ohne Satellit darüber</td></tr>
</table></div>
<h2>Die Heatmap lesen</h2>
<p>Die Muster folgen der Bahnmechanik. Satelliten verbringen mehr Zeit nahe der Breite, die ihrer Inklination entspricht, weil ihre Bodenspur dort umkehrt. Eine Starlink-Schale mit 53° erzeugt daher ein stärkeres Band um 50°–53° Breite als am Äquator, während nahezu polare Konstellationen wie Iridium und OneWeb zu den Polen hin dichter werden. In kurzen Zeitfenstern siehst du außerdem Streifen entlang einzelner Bodenspuren; über längere Zeiträume glätten sie sich, weil die Spuren mit jedem Umlauf nach Westen wandern.</p>
<h2>Live vs. kumulativ</h2>
<p>Eine <b>Live-Aktivitäts</b>-Heatmap zeigt, welche Zellen im aktuellen Moment einer Wiedergabe belegt sind – nützlich, um zu verstehen, wie eine Konstellation über ein Gebiet streicht. Eine <b>kumulative</b> Heatmap addiert alles über das ganze Zeitfenster, und genau das brauchst du für Vergleiche und Berichte.</p>
<h2>Wie OrbitGrid das macht</h2>
<p>Für die Rasteranalyse wurde diese App gebaut. Du wählst die Türkei, eine ihrer 81 Provinzen, ein anderes Land oder ein gezeichnetes Gebiet, entscheidest dich für flächengleiche km-Zellen oder ein Raster aus Zeilen × Spalten, und die App erfasst auf die Millisekunde genau, welcher Satellit welche Zelle betritt und verlässt. Sie zeigt Live- und kumulative Heatmaps für Überflüge, einzelne Satelliten oder Dauer mit Wiedergabe, dazu Ergebnisse pro Provinz, Abdeckungslücken sowie Konstellations- und Regionsvergleiche. Die Ergebnisse lassen sich als CSV, JSON, GeoJSON, GPX, PNG-Karte oder PDF-Bericht exportieren. Regions- und Rasterauswahl sowie Wiedergabe sind kostenlos; Analysen und Exporte brauchen das Pro-Abo.</p>
<h2>Grenzen, die du kennen solltest</h2>
<p>Diese Art der Analyse beruht darauf, dass der Subsatellitenpunkt eine Zelle kreuzt, berechnet mit SGP4 aus öffentlichen Bahnelementen. Das ist nicht dasselbe wie Funkabdeckung oder Aufnahmefähigkeit, die von Antennen, Elevationsmasken und Schwadbreiten abhängen, und bei langen Zeitfenstern nimmt die Genauigkeit ab, weil die Daten altern.</p>""",
    faq=[("Was ist eine Satelliten-Abdeckungs-Heatmap?", "Eine Karte einer Region, die in Zellen geteilt und danach eingefärbt ist, wie oft oder wie lange Satelliten in einem Zeitfenster über jede Zelle geflogen sind."),
         ("Warum flächengleiche Zellen?", "Damit jede Zelle dieselbe Bodenfläche abdeckt und sich die Zahlen fair vergleichen lassen – anders als bei Breiten-/Längengittern, deren Zellen zu den Polen hin schrumpfen."),
         ("Warum sind manche Breiten stärker belegt als andere?", "Satelliten verweilen nahe der Breite, die ihrer Inklination entspricht, wo ihre Bodenspur umkehrt – diese Bänder bekommen mehr Überflüge."),
         ("Heißt ein Überflug, dass der Satellit das Gebiet versorgen kann?", "Nicht unbedingt. Ein Überflug bedeutet, dass er darüber war; Versorgung oder Bildaufnahme hängen von Antennen, Höhenwinkelgrenzen und Sensoren ab.")],
    related=["ground-track-vs-footprint", "starlink", "oneweb", "turksat-gokturk"],
))

PAGES.append(dict(
    key="space-debris", kind="k2", lang="de", path="/de/ratgeber/weltraumschrott/",
    title="Weltraumschrott: Wie viel Müll im Orbit ist & warum das zählt",
    desc="Was Weltraumschrott ist, wie viele Objekte verfolgt werden, welche Kollisionen und Tests die meisten Trümmer erzeugten, das Kessler-Syndrom und Gegenmaßnahmen.",
    h1="Weltraumschrott: die vollen Umlaufbahnen über uns",
    intro="Neben aktiven Satelliten kreisen ausgediente Raumfahrzeuge, ausgebrannte Raketenstufen und Millionen Bruchstücke um die Erde. Das meiste ist zu klein, um es zu sehen, doch bei Bahngeschwindigkeit kann schon ein kleines Teil einen Satelliten zerstören.",
    facts=[],
    shot="1_live",
    body="""<h2>Was als Weltraumschrott zählt</h2>
<p>Weltraumschrott ist jedes von Menschen gemachte Objekt im Orbit, das keinen Zweck mehr erfüllt: ausgefallene Satelliten, Oberstufen von Raketen, bei Missionen abgeworfene Teile und Bruchstücke aus Explosionen und Kollisionen. Sogar Lacksplitter und Partikel von Feststoffmotoren gehören dazu.</p>
<h2>Wie viel dort oben ist</h2>
<p>Überwachungsnetze verfolgen Zehntausende Objekte, im niedrigen Orbit in der Regel solche ab etwa 5–10 cm. Nur ein kleiner Teil davon sind aktive Satelliten. Statistische Modelle der ESA schätzen weit mehr, die sich nicht einzeln verfolgen lassen:</p>
<ul>
<li><b>Zehntausende</b> Objekte größer als 10 cm.</li>
<li><b>Rund eine Million</b> Teile zwischen 1 und 10 cm.</li>
<li><b>Über hundert Millionen</b> Teile zwischen 1 mm und 1 cm.</li>
</ul>
<p>Das sind Modellschätzungen, die regelmäßig überarbeitet werden; der jährliche Space Environment Report der ESA nennt die aktuellen Zahlen.</p>
<h2>Warum kleine Teile gefährlich sind</h2>
<p>Im niedrigen Erdorbit bewegen sich Objekte mit etwa 7–8 km/s, und zwei Objekte können mit zusammen über 10 km/s aufeinandertreffen. Bei diesen Geschwindigkeiten trägt ein 1-cm-Bruchstück eine Energie vergleichbar mit einem kleinen Sprengsatz, und ein 10-cm-Objekt kann einen Satelliten zerlegen. Abschirmungen schützen bemannte Module vor den kleinsten Partikeln; größeren verfolgten Objekten muss ausgewichen werden.</p>
<h2>Ereignisse mit den meisten Trümmern</h2>
<div class="table-scroll"><table>
<tr><th>Jahr</th><th>Ereignis</th></tr>
<tr><td>2007</td><td>Ein chinesischer Antisatellitentest zerstörte den Wettersatelliten Fengyun-1C und erzeugte Tausende verfolgbare Bruchstücke.</td></tr>
<tr><td>2009</td><td>Die erste unbeabsichtigte Kollision zweier intakter Satelliten: Iridium 33 und der ausgediente Kosmos 2251.</td></tr>
<tr><td>2021</td><td>Ein russischer Antisatellitentest zerstörte Kosmos 1408; die ISS-Crew musste Schutz suchen.</td></tr>
</table></div>
<p>Auch Raketenstufen, die durch Treibstoffreste oder Batterien explodierten, waren über die Jahrzehnte eine große Quelle.</p>
<h2>Kessler-Syndrom</h2>
<p>1978 beschrieben die NASA-Wissenschaftler Donald Kessler und Burton Cour-Palais ein Szenario, in dem die Objektdichte so hoch wird, dass Kollisionen Bruchstücke erzeugen, die weitere Kollisionen auslösen – eine Kaskade, die manche Bahnen für Generationen gefährlich machen könnte. Ob und wo das bereits geschieht, ist umstritten, doch die Idee prägt die heutigen Regeln zur Schrottvermeidung.</p>
<h2>Wie mit Schrott umgegangen wird</h2>
<ol class="checks">
<li><b>Verfolgung und Warnungen:</b> Betreiber erhalten Annäherungswarnungen und manövrieren ihre Satelliten, wenn das Kollisionsrisiko zu hoch ist. Die ISS fliegt von Zeit zu Zeit Ausweichmanöver, und große Konstellationen weichen sehr häufig autonom aus.</li>
<li><b>Entsorgung am Lebensende:</b> Richtlinien forderten lange eine Entfernung innerhalb von 25 Jahren; die US-Behörde FCC verlangt inzwischen, dass von ihr lizenzierte LEO-Satelliten binnen fünf Jahren nach Missionsende aus der Bahn gebracht werden, und die ESA wirbt für einen „Zero Debris“-Ansatz.</li>
<li><b>Passivierung:</b> Treibstoff ablassen und Batterien entladen, damit Stufen nicht explodieren.</li>
<li><b>Niedrige Bahnen:</b> Unterhalb von etwa 500–600 km räumt der Luftwiderstand Objekte innerhalb von Jahren ab – ein Grund, warum Breitband-Konstellationen tief fliegen.</li>
<li><b>Aktive Entfernung:</b> Missionen, die großen Schrott einfangen und aus der Bahn bringen, werden entwickelt und erprobt.</li>
</ol>
<h2>Schrott auf der Karte sehen</h2>
<p>Öffentliche Kataloge wie CelesTrak enthalten neben aktiven Satelliten auch Gruppen von Trümmern und Raketenkörpern, und Tracker berechnen ihre Positionen genauso mit SGP4 wie bei aktiven Satelliten. OrbitGrid konzentriert sich auf aktive Gruppen wie Starlink, OneWeb, Iridium, GPS, die ISS, Wetter- und Erdbeobachtungssatelliten; dieselbe Bahnmechanik mit Bodenspuren und Überflugzeiten gilt aber auch für Schrott.</p>""",
    faq=[("Wie viele Teile Weltraumschrott gibt es?", "Zehntausende werden verfolgt; Modelle der ESA schätzen rund eine Million Teile größer als 1 cm und über hundert Millionen größer als 1 mm."),
         ("Kann Weltraumschrott auf Menschen fallen?", "Große Objekte überstehen manchmal den Wiedereintritt, doch der meiste Schrott verglüht, und das Risiko für einen einzelnen Menschen ist extrem gering."),
         ("Was ist das Kessler-Syndrom?", "Eine Kaskade, in der Kollisionen Trümmer erzeugen, die weitere Kollisionen auslösen, wodurch manche Bahnen für lange Zeit unbrauchbar werden könnten."),
         ("Weicht die ISS Schrott aus?", "Ja. Sie fliegt Ausweichmanöver, wenn die vorhergesagte Annäherung eines verfolgten Objekts zu nah ist.")],
    related=["tle-and-sgp4", "leo-meo-geo", "iridium", "starlink"],
))

PAGES.append(dict(
    key="best-satellite-tracker-apps", kind="k2", lang="de", path="/de/ratgeber/beste-satelliten-tracker-apps/",
    title="Beste Satelliten Tracker App: So findest du die richtige",
    desc="So wählst du eine Satelliten-Tracker-App: Webkarten, Himmelsansicht-Apps, Überflugrechner und Analyse-Tools nach Daten, Genauigkeit und Plattform.",
    h1="So wählst du eine Satelliten-Tracker-App",
    intro="Satelliten-Tracker reichen von einer einfachen Weltkarte im Browser bis zu professioneller Analysesoftware. Welcher am besten passt, hängt davon ab, ob du zum Himmel schauen, Satelliten auf einer Karte verfolgen oder die Abdeckung über einer Region auswerten willst.",
    facts=[],
    shot="4_dashboard",
    body="""<h2>Vier Arten von Trackern</h2>
<div class="table-scroll"><table>
<tr><th>Typ</th><th>Am besten für</th><th>Typische Stärken</th><th>Typische Grenzen</th></tr>
<tr><td>Webkarten</td><td>Kurzer Blick, wo ein Satellit ist</td><td>Keine Installation, jedes Gerät</td><td>Weniger Werkzeuge, abhängig von der Verbindung</td></tr>
<tr><td>Himmelsansicht-Apps</td><td>Satelliten mit dem Auge finden</td><td>Handy an den Himmel halten, AR-Overlays, Benachrichtigungen</td><td>Fokus auf Sichtbarkeit, weniger auf Karten und Daten</td></tr>
<tr><td>Überflugrechner</td><td>Beobachtungen oder Funkkontakte planen</td><td>Genaue Auf-/Höchst-/Untergangszeiten, Azimut, Höhenwinkel</td><td>Wenig Kontext über den Überflug hinaus</td></tr>
<tr><td>Analyse-Tools</td><td>Abdeckung und Statistik über einer Region</td><td>Raster, Heatmaps, Vergleiche, Exporte</td><td>Mehr Einarbeitung, Profi-Funktionen oft kostenpflichtig</td></tr>
</table></div>
<p>Viele Apps mischen diese Typen – schau also darauf, was eine App am besten kann, nicht auf ihr Etikett.</p>
<h2>Was du vor der Wahl prüfen solltest</h2>
<ol class="checks">
<li><b>Datenquelle und Datenalter.</b> Gute Tracker sagen, woher die Bahndaten kommen (CelesTrak oder Space-Track) und wie alt sie sind. Veraltete Daten verschlechtern still jede Vorhersage.</li>
<li><b>Bahnmodell.</b> TLE-basierte Daten sollten mit SGP4 gerechnet werden. Tools, die ihre Genauigkeitsgrenzen nennen, sind ehrlich zu dir.</li>
<li><b>Welche Satelliten enthalten sind.</b> Manche Apps zeigen nur helle, mit bloßem Auge sichtbare Objekte; andere ganze Konstellationen wie Starlink, OneWeb, Iridium und GPS.</li>
<li><b>Beobachter-Vorhersagen.</b> Zum Beobachten willst du Richtung, Höhenwinkel und Entfernung für deinen genauen Standort, idealerweise mit berücksichtigter Sichtbarkeit (beleuchteter Satellit, dunkler Himmel).</li>
<li><b>Zeitzonen.</b> Prüfe, ob Zeiten in UTC oder Ortszeit angegeben sind.</li>
<li><b>Offline-Nutzung und Akku.</b> Tausende Satelliten darzustellen, kann ältere Handys stark fordern.</li>
<li><b>Export.</b> Brauchst du Ergebnisse für einen Bericht, ein GIS oder eine Tabelle, achte auf CSV-, GeoJSON- oder PDF-Ausgabe.</li>
<li><b>Plattform und Preis.</b> Prüfe, ob die App auf deinem Gerät läuft und was kostenlos bzw. kostenpflichtig ist.</li>
<li><b>Datenschutz.</b> Ein Tracker braucht selten ein Konto; den Standort für Überflugvorhersagen kannst du oft von Hand eingeben.</li>
</ol>
<h2>Welcher Typ zu wem passt</h2>
<ul>
<li><b>Gelegenheits-Himmelsgucker</b>, die die ISS sehen wollen: eine Himmelsansicht-App oder ein Überflugrechner mit Benachrichtigungen.</li>
<li><b>Astrofotografen</b>: genaue Überflugzeiten, Höhenwinkel und Richtung, dazu Helligkeitshinweise.</li>
<li><b>Funkamateure</b>: Überflugvorhersagen inklusive Tagesüberflügen, mit Azimut und Höhenwinkel zum Ausrichten der Antenne.</li>
<li><b>Schüler und Lehrkräfte</b>: eine Live-Karte mit Bahnelementen und Bodenspuren, um Bahnmechanik zu erklären.</li>
<li><b>Analysten, Forschende und Planer</b>: Regions- und Rasteranalyse, Abdeckungslücken, Konstellationsvergleich und Exporte.</li>
</ul>
<h2>Wo unsere App hingehört</h2>
<p>OrbitGrid: Satellite Tracker ist eine Android-App zwischen Live-Karte und Analyse-Tool. Kostenlos sind eine Live-Karte mit Tausenden Satelliten im niedrigen Erdorbit (Starlink, OneWeb, Iridium, GPS, die ISS, Wetter- und Erdbeobachtungssatelliten), in jedem Frame mit SGP4 neu berechnet, Satelliten-Details mit Bodenspur, Höhe, Geschwindigkeit, Bahnelementen und Datenalter, Regions- und Rasterauswahl sowie Wiedergabe. Das Pro-Abo (wöchentlich oder jährlich) ergänzt Überfluganalysen über Ländern, den 81 Provinzen der Türkei oder gezeichneten Gebieten, Heatmaps und Ergebnisse pro Provinz, Dashboard, Zeitleiste und Abdeckungslücken, Konstellations- und Regionsvergleich, Vorhersage sichtbarer Überflüge für einen Beobachter, gespeicherte Analysen und Exporte als CSV, JSON, GeoJSON, GPX, PNG und PDF. Die Daten stammen von CelesTrak, Quelle und Alter werden angezeigt, ein Konto ist nicht nötig, und die App ist auf Englisch und Türkisch verfügbar. Eine iPhone-Version gibt es nicht.</p>
<h2>Ein praktischer Ansatz</h2>
<p>Viele nutzen zwei Tools: eine Himmelsansicht- oder Überflug-App zum Beobachten und eine Karten- oder Analyse-App, um zu verstehen, was dort oben los ist. Was auch immer du wählst: Prüfe das Datenalter, bevor du einer Vorhersage vertraust.</p>""",
    faq=[("Welcher Satelliten-Tracker ist am genauesten?", "Die Genauigkeit hängt vor allem davon ab, wie frisch die Bahndaten sind und ob SGP4 korrekt genutzt wird, nicht vom Aussehen der App. Bevorzuge Tools, die das Datenalter zeigen."),
         ("Brauche ich eine kostenpflichtige App, um die ISS zu sehen?", "Nein. Eine kostenlose Überflugvorhersage für deinen Standort reicht. Kostenpflichtige Tools bieten zusätzlich Analysen, Benachrichtigungen oder Exporte."),
         ("Gibt es OrbitGrid für das iPhone?", "Nein. OrbitGrid gibt es für Android bei Google Play. Die Ratgeber und der Orbit-Rechner auf dieser Website funktionieren auf jedem Gerät."),
         ("Was ist ein Himmelsansicht-Tracker?", "Eine App, die mit den Sensoren deines Handys Satelliten vor dem echten Himmel zeigt, während du das Handy nach oben hältst.")],
    related=["satellite-pass-prediction", "satellite-coverage-heatmap", "tle-and-sgp4", "see-satellites-tonight"],
))
