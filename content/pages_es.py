# Páginas de contenido en español para satallitetracker.com — web de OrbitGrid: Satellite Tracker (Android, com.asilarslan.orbitgrid).
# Esquema y reglas de precisión: content/PAGES_SPEC.md. Solo cifras aproximadas; sin valoraciones, descargas ni precios inventados.

PAGES = []

PAGES.append(dict(
    key="iss", kind="k1", lang="es", path="/es/satelites/iss/",
    title="Rastreador de la ISS en vivo: ¿dónde está la estación ahora?",
    desc="Sigue la Estación Espacial Internacional en vivo: su órbita, velocidad y altitud, cuándo pasa sobre ti y cómo ver la ISS esta noche a simple vista.",
    h1="Rastreador de la ISS: sigue la Estación Espacial Internacional en vivo",
    intro="La Estación Espacial Internacional da la vuelta a la Tierra cada 92 minutos aproximadamente, a unos 420 km de altura, y es el satélite más brillante que puedes ver. Así funciona su órbita y así puedes verla pasar sobre ti.",
    facts=[("Órbita", "LEO, unos 400-420 km"), ("Periodo", "unos 92-93 min"), ("Velocidad", "unos 7,66 km/s (27 600 km/h)"),
           ("Inclinación", "51,6°"), ("Lanzamiento", "1998 (primer módulo, Zariá)"), ("Operadores", "NASA, Roscosmos, ESA, JAXA, CSA")],
    shot="1_live",
    body="""<h2>Qué es la ISS</h2>
<p>La Estación Espacial Internacional es un laboratorio tripulado construido por cinco agencias espaciales: la NASA, Roscosmos, la ESA, la JAXA y la Agencia Espacial Canadiense. El primer módulo, Zariá, se lanzó en noviembre de 1998, y hay personas viviendo a bordo de forma continua desde noviembre de 2000. Ya ensamblada, ocupa aproximadamente lo mismo que un campo de fútbol contando sus paneles solares y tiene una masa de unas 420 toneladas, por eso refleja tanta luz solar.</p>
<h2>Su órbita en cifras sencillas</h2>
<ul>
<li><b>Altitud:</b> normalmente unos 400-420 km. El tenue rozamiento atmosférico la hace bajar poco a poco, así que las naves que la visitan encienden periódicamente sus motores para "reelevarla".</li>
<li><b>Velocidad:</b> unos 7,66 km/s, lo bastante rápido para cruzar el Atlántico en unos 15 minutos.</li>
<li><b>Periodo:</b> unos 92-93 minutos, es decir, unas 15,5 órbitas al día.</li>
<li><b>Inclinación:</b> 51,6°, así que su traza terrestre va desde unos 51,6° norte hasta 51,6° sur. Desde latitudes más altas aún se puede ver baja sobre el horizonte.</li>
</ul>
<p>Como la Tierra gira debajo, cada nueva órbita cruza el suelo unos 23° de longitud más al oeste. Por eso la traza terrestre en un mapa en vivo parece una serie de ondas desplazadas, y por eso los pasos sobre una misma ciudad cambian de un día a otro.</p>
<h2>Cómo ver la ISS con tus propios ojos</h2>
<p>La ISS no tiene luces potentes propias. Lo que ves es la luz del Sol reflejada en sus paneles, así que las mejores observaciones se dan una o dos horas después del atardecer o antes del amanecer, cuando tu cielo está oscuro pero la estación, a cientos de kilómetros de altura, sigue iluminada. En su momento más brillante puede alcanzar una magnitud de -4 aproximadamente, más que cualquier estrella o planeta salvo Venus.</p>
<ol class="checks">
<li><b>Consigue la hora del paso</b> para tu ubicación exacta, con la dirección por la que aparece y su elevación máxima.</li>
<li><b>Busca una luz fija</b> que se mueve con suavidad, sin parpadear y sin ruido. Un paso de horizonte a horizonte dura hasta unos seis minutos.</li>
<li><b>Mira cómo se apaga</b> si entra en la sombra de la Tierra a mitad del paso. Esa desaparición repentina es normal.</li>
<li><b>Prefiere los pasos altos.</b> Un paso que culmina por encima de unos 40° es más brillante y se ve mejor por encima de edificios y árboles.</li>
</ol>
<p>Las buenas observaciones llegan en rachas de varios días, seguidas de periodos sin pasos visibles por la tarde. En las semanas cercanas al solsticio de verano, en latitudes medias, la estación puede seguir iluminada toda la noche y verse en varias órbitas seguidas.</p>
<h2>Seguir la ISS en vivo</h2>
<p>Un rastreador en vivo calcula la posición de la estación a partir de sus elementos orbitales más recientes (publicados por CelesTrak y otros) con el modelo SGP4. La ISS cambia de órbita más a menudo que la mayoría de los satélites por las reelevaciones y las maniobras para esquivar basura espacial, así que usar datos recientes es importante. En OrbitGrid puedes tocar la ISS en el mapa en vivo para ver su traza terrestre, altitud, velocidad, elementos orbitales y la antigüedad de sus datos, y con Pro puedes obtener una predicción de pasos visibles con dirección, elevación y distancia para tu ubicación.</p>
<h2>El futuro de la estación</h2>
<p>Los socios prevén operar la ISS hasta aproximadamente 2030; después, la NASA tiene previsto hacerla reentrar de forma controlada sobre una zona remota del océano con un vehículo de desorbitado específico. Se están desarrollando estaciones comerciales para sucederla.</p>""",
    faq=[("¿A qué velocidad va la ISS?", "A unos 7,66 km/s, aproximadamente 27 600 km/h. Completa una órbita en unos 92-93 minutos, unas 15,5 veces al día."),
         ("¿Por qué solo puedo ver la ISS a ciertas horas?", "Necesitas un cielo oscuro mientras la estación sigue iluminada por el Sol. Eso ocurre cerca del amanecer y del anochecer, y solo los días en que su órbita pasa cerca de ti a esas horas."),
         ("¿Es el satélite más brillante?", "Sí. En su mejor momento alcanza una magnitud de -4 aproximadamente, más brillante que cualquier estrella o planeta salvo Venus."),
         ("¿Se puede ver la ISS desde muy al norte o muy al sur?", "Su traza terrestre llega a 51,6° de latitud, pero como está a gran altura se puede ver baja sobre el horizonte desde más lejos, hasta unos 60° de latitud.")],
    related=["tiangong", "see-satellites-tonight", "satellite-pass-prediction", "hubble"],
))

PAGES.append(dict(
    key="starlink", kind="k1", lang="es", path="/es/satelites/starlink/",
    title="Satélites Starlink en el cielo: órbita, rastreo y visibilidad",
    desc="Cómo funciona la constelación Starlink de SpaceX: alturas, capas e inclinaciones, por qué ves trenes de Starlink tras los lanzamientos y cómo seguirlos en vivo.",
    h1="Satélites Starlink: órbitas, rastreo y cómo verlos",
    intro="Starlink es la constelación de internet de SpaceX, formada por miles de pequeños satélites en órbita terrestre baja. Es la mayor flota de satélites de la historia, y los lotes recién lanzados suelen verse como una fila de luces.",
    facts=[("Órbita", "LEO, sobre todo unos 480-570 km"), ("Periodo", "unos 94-96 min"), ("Inclinaciones", "unos 43°, 53°, 70°, 97,6°"),
           ("Primer lote", "mayo de 2019"), ("Operador", "SpaceX"), ("En órbita", "miles (cambia cada semana)")],
    shot="1_live",
    body="""<h2>Qué es Starlink</h2>
<p>Starlink ofrece acceso a internet desde la órbita terrestre baja. En lugar de un gran satélite lejano, usa miles de satélites más pequeños cerca de la Tierra, lo que mantiene bajo el retardo de la señal (normalmente decenas de milisegundos), pero hace que cada satélite solo esté sobre ti unos minutos. Los terminales de los usuarios cambian de satélite constantemente. Los satélites más nuevos también se pasan datos entre sí mediante enlaces láser.</p>
<h2>Cómo se organiza la constelación</h2>
<p>Los satélites se agrupan en "capas": grupos a una altitud e inclinación parecidas, repartidos en muchos planos orbitales.</p>
<ul>
<li><b>Capas de inclinación media (unos 43° y 53°)</b>: concentran la cobertura sobre las latitudes medias, las más pobladas.</li>
<li><b>Capas de inclinación alta (unos 70° y 97,6°)</b>: extienden la cobertura hacia los polos.</li>
<li><b>Altitudes</b>: casi todas entre algo menos de 500 km y unos 570 km, lo bastante bajo para que los satélites inactivos reentren en pocos años.</li>
</ul>
<p>Como la cifra cambia casi cada semana con nuevos lanzamientos y retiradas, cualquier número exacto se queda desfasado enseguida. Catálogos públicos como CelesTrak recogen los objetos activos actuales.</p>
<h2>Lanzamiento, ascenso de órbita y el "tren"</h2>
<p>Un Falcon 9 suele llevar un lote de unas decenas de satélites Starlink y los suelta juntos en una órbita baja. Después usan sus propulsores eléctricos para subir a su altitud de trabajo a lo largo de semanas. Los primeros días vuelan en una fila compacta: es el famoso tren de Starlink. Cuando se separan y giran a su orientación operativa, se vuelven mucho más débiles y difíciles de ver.</p>
<h2>Cómo ver satélites Starlink esta noche</h2>
<ol class="checks">
<li><b>Comprueba si ha habido un lanzamiento reciente.</b> Las mejores observaciones se dan pocos días después de un lanzamiento, mientras el lote sigue bajo y agrupado.</li>
<li><b>Aprovecha el crepúsculo.</b> Como todos los satélites, los Starlink brillan con la luz solar reflejada; mira en las horas posteriores al atardecer o anteriores al amanecer.</li>
<li><b>Espera una fila de puntos fijos</b> que avanzan uno tras otro por la misma trayectoria, sin parpadear.</li>
<li><b>No esperes un espectáculo cada noche.</b> Los Starlink operativos suelen ser débiles a simple vista, aunque algún satélite puede destellar un instante cuando la luz del Sol le da con el ángulo adecuado.</li>
</ol>
<h2>Seguir Starlink en vivo</h2>
<p>En un mapa en vivo, Starlink domina la órbita baja: si alejas el zoom ves una malla densa de puntos en movimiento. En OrbitGrid puedes filtrar el mapa por el grupo Starlink, tocar cualquier satélite para ver su altitud, velocidad y elementos orbitales, y lanzar un análisis por región o cuadrícula para saber cuántos satélites Starlink cruzan un país o una provincia en el periodo que elijas y dónde aparecen huecos de cobertura.</p>
<h2>Astronomía y brillo</h2>
<p>El tamaño de la constelación preocupó a los astrónomos, porque los satélites dejan trazos en las imágenes de larga exposición. SpaceX ha probado recubrimientos más oscuros, viseras parasol y cambios de orientación para reducir el brillo, y los astrónomos han desarrollado formas de planificar sus observaciones y eliminar los trazos, pero el tema sigue abierto.</p>""",
    faq=[("¿Cuántos satélites Starlink hay?", "Miles, y la cifra cambia casi cada semana a medida que se lanzan nuevos lotes y se desorbitan satélites antiguos. La lista de activos de CelesTrak da la cifra actual."),
         ("¿Por qué veo una fila de luces en el cielo?", "Es un tren de Starlink: un lote recién lanzado que aún vuela agrupado en una órbita baja. Se dispersa y se apaga en unos días o un par de semanas."),
         ("¿A qué altura vuelan los satélites Starlink?", "La mayoría opera entre unos 480 y 570 km, según la capa. Los nuevos se liberan más abajo y luego elevan su órbita."),
         ("¿Puedo ver Starlink todas las noches?", "No de forma fiable. Los satélites operativos son débiles; los trenes después de los lanzamientos son los más fáciles de ver.")],
    related=["starlink-train", "oneweb", "see-satellites-tonight", "satellite-coverage-heatmap"],
))

PAGES.append(dict(
    key="hubble", kind="k1", lang="es", path="/es/satelites/hubble/",
    title="Órbita del telescopio Hubble: altitud, velocidad y rastreo",
    desc="Dónde orbita el telescopio espacial Hubble, a qué velocidad se mueve, por qué cuesta verlo desde latitudes altas y cómo seguir sus pasos sobre tu ubicación.",
    h1="Telescopio espacial Hubble: su órbita y cómo seguirlo",
    intro="El telescopio espacial Hubble orbita la Tierra desde 1990 a unos 500-540 km. Su órbita de baja inclinación hace que se vea bien desde los trópicos y las latitudes medias, pero casi nunca desde el extremo norte o sur.",
    facts=[("Órbita", "LEO, unos 500-540 km (descendiendo poco a poco)"), ("Periodo", "unos 95 min"), ("Inclinación", "28,5°"),
           ("Lanzamiento", "24 de abril de 1990 (STS-31)"), ("Operadores", "NASA con la ESA"), ("Espejo", "2,4 m")],
    shot="1_live",
    body="""<h2>Qué es el Hubble</h2>
<p>El Hubble es un telescopio espacial con un espejo principal de 2,4 m, lanzado por el transbordador Discovery en abril de 1990 y operado por la NASA en colaboración con la ESA. Por encima del efecto borroso de la atmósfera, observa en luz ultravioleta, visible e infrarroja cercana. Los astronautas lo visitaron en cinco misiones de servicio entre 1993 y 2009, en las que corrigieron su famoso defecto del espejo y sustituyeron instrumentos, giroscopios y baterías.</p>
<h2>La órbita del Hubble</h2>
<ul>
<li><b>Altitud:</b> se liberó a unos 600 km y ha ido bajando lentamente por el rozamiento atmosférico; ahora está aproximadamente entre 500 y 540 km y sigue descendiendo, más rápido cuando la actividad solar es alta.</li>
<li><b>Periodo:</b> unos 95 minutos, unas 15 órbitas al día.</li>
<li><b>Inclinación:</b> 28,5°, la misma que la latitud de la base de lanzamiento del Centro Espacial Kennedy.</li>
<li><b>Sin propulsión:</b> el Hubble no tiene motores propios, así que su órbita no puede elevarse sin un vehículo externo.</li>
</ul>
<h2>Quién puede ver el Hubble</h2>
<p>La inclinación de 28,5° mantiene la traza terrestre del Hubble entre unos 28,5° norte y sur. Desde esa altitud se puede ver a cierta distancia de la traza, pero desde unos 45° de latitud nunca sube mucho, y a partir de unos 55° prácticamente nunca aparece sobre el horizonte. Los observadores del sur de Estados Unidos, el norte de África, Oriente Medio, el sur de Asia, Australia y Sudamérica tienen las mejores vistas. En Turquía, las zonas del sur lo ven bajo en el cielo meridional.</p>
<ol class="checks">
<li><b>Consigue una predicción de pasos</b> para tu ubicación; muchos pasos serán bajos.</li>
<li><b>Mira durante el crepúsculo</b>, cuando el Hubble está iluminado y tu cielo está oscuro.</li>
<li><b>Espera un punto discreto, como una estrella</b>, normalmente de magnitud 1-2 en un buen paso, mucho más débil que la ISS.</li>
<li><b>Fíjate en la dirección:</b> por su baja inclinación, el Hubble suele moverse aproximadamente de oeste a este por el cielo sur (para observadores del hemisferio norte).</li>
</ol>
<h2>Seguir el Hubble en vivo</h2>
<p>Los elementos orbitales del Hubble se publican como los de cualquier otro objeto catalogado y, como no tiene propulsores, su órbita cambia de forma suave, así que las predicciones SGP4 son fiables durante días. En OrbitGrid puedes tocarlo en el mapa en vivo para seguir su traza terrestre, su altitud actual y la antigüedad de sus datos, y con Pro puedes predecir pasos visibles con dirección, elevación y distancia para tu ubicación.</p>
<h2>El futuro</h2>
<p>Desde 2024 el Hubble funciona con un solo giroscopio para conservar los demás, lo que limita algunas observaciones pero mantiene la ciencia en marcha. Como el rozamiento continúa, la NASA tendrá que ocuparse algún día de su reentrada; se ha estudiado si habrá una reelevación o una misión de desorbitado controlado, pero no hay nada decidido. Su sucesor en el infrarrojo, el telescopio espacial James Webb, ni siquiera está en órbita terrestre: trabaja cerca del punto L2 Sol-Tierra, a unos 1,5 millones de km, así que no se puede seguir en un mapa de satélites.</p>""",
    faq=[("¿A qué altura está el telescopio espacial Hubble?", "A unos 500-540 km, y va bajando poco a poco por el rozamiento atmosférico. Se desplegó a unos 600 km en 1990."),
         ("¿Se puede ver el Hubble desde España o desde el norte de Europa?", "Desde el sur de Europa aparece bajo en el cielo meridional. A partir de unos 55° de latitud hacia el norte prácticamente nunca sale sobre el horizonte."),
         ("¿Puedo seguir el telescopio James Webb del mismo modo?", "No. El Webb orbita el punto L2 Sol-Tierra, a unos 1,5 millones de km, no la Tierra, así que no aparece en los mapas de rastreo de satélites."),
         ("¿Por qué el Hubble no eleva su órbita?", "No tiene sistema de propulsión. Las reelevaciones anteriores las hizo el transbordador espacial durante las misiones de servicio.")],
    related=["iss", "see-satellites-tonight", "satellite-pass-prediction", "leo-meo-geo"],
))

PAGES.append(dict(
    key="tiangong", kind="k1", lang="es", path="/es/satelites/tiangong/",
    title="Rastreador de la estación Tiangong: órbita y cómo verla",
    desc="La estación espacial china Tiangong: sus módulos, altura e inclinación de su órbita, cuánto brilla y cómo seguir en vivo sus pasos sobre tu ubicación.",
    h1="Estación espacial Tiangong: su órbita y cómo verla",
    intro="Tiangong es la estación espacial tripulada de China, terminada en 2022 y ocupada de forma continua por tripulaciones de tres personas. Después de la ISS, es el objeto artificial más brillante que puedes ver con regularidad en el cielo nocturno.",
    facts=[("Órbita", "LEO, unos 370-400 km"), ("Periodo", "unos 91-92 min"), ("Inclinación", "unos 41,5°"),
           ("Lanzamiento", "2021 (módulo central Tianhe)"), ("Operador", "Agencia China de Vuelos Espaciales Tripulados (CMSA)"), ("Tripulación", "normalmente 3")],
    shot="1_live",
    body="""<h2>Qué es Tiangong</h2>
<p>Tiangong ("Palacio Celestial") es una estación espacial modular operada por la Agencia China de Vuelos Espaciales Tripulados. El módulo central Tianhe se lanzó en abril de 2021, seguido de los módulos laboratorio Wentian y Mengtian en 2022, que forman una estación en forma de T. Su masa ronda las 100 toneladas con las naves acopladas, aproximadamente una cuarta parte de la ISS. Las tripulaciones llegan en naves Shenzhou y suelen quedarse unos seis meses; las naves de carga Tianzhou llevan suministros y combustible.</p>
<h2>Su órbita</h2>
<ul>
<li><b>Altitud:</b> normalmente unos 370-400 km, ajustada de vez en cuando con encendidos de motor.</li>
<li><b>Periodo:</b> unos 91-92 minutos, unas 15,5 órbitas al día.</li>
<li><b>Inclinación:</b> unos 41,5°, así que la traza terrestre abarca latitudes entre unos 41,5° norte y sur.</li>
</ul>
<p>Al tener menos inclinación que la ISS, Tiangong pasa más alta en el cielo para los observadores del Mediterráneo, Oriente Medio, China, el sur de Estados Unidos y latitudes parecidas, mientras que desde el norte de Europa o Canadá solo se ve baja sobre el horizonte sur o no se ve en absoluto.</p>
<h2>Cómo ver Tiangong</h2>
<ol class="checks">
<li><b>Busca un paso</b> para tu ubicación que ocurra durante el crepúsculo de la tarde o de la mañana.</li>
<li><b>Busca un punto fijo y brillante</b> que cruza el cielo en pocos minutos. En un buen paso puede brillar tanto como las estrellas más brillantes, aunque menos que la ISS.</li>
<li><b>Comprueba la elevación:</b> los pasos por encima de unos 30° se ven mucho mejor.</li>
<li><b>Atento a cuando se apaga</b> al entrar en la sombra de la Tierra.</li>
</ol>
<p>Ver la ISS y Tiangong la misma noche es un buen reto: sus órbitas son distintas, así que llegan desde direcciones diferentes y a horas distintas.</p>
<h2>Seguir Tiangong en vivo</h2>
<p>Tiangong está catalogada como otros satélites, y sus elementos orbitales aparecen en fuentes públicas como el grupo de estaciones espaciales de CelesTrak. Como maniobra periódicamente, las predicciones son mejores con datos recientes. OrbitGrid te permite tocar la estación en el mapa en vivo para ver su traza terrestre, altitud, velocidad y antigüedad de los datos, y la predicción para observadores de Pro da la dirección, elevación y distancia de los pasos sobre tu ubicación.</p>
<h2>ISS y Tiangong comparadas</h2>
<div class="table-scroll"><table>
<tr><th></th><th>ISS</th><th>Tiangong</th></tr>
<tr><td>Primer módulo</td><td>1998</td><td>2021</td></tr>
<tr><td>Altitud</td><td>unos 400-420 km</td><td>unos 370-400 km</td></tr>
<tr><td>Inclinación</td><td>51,6°</td><td>unos 41,5°</td></tr>
<tr><td>Masa</td><td>unas 420 t</td><td>unas 100 t</td></tr>
<tr><td>Tripulación habitual</td><td>unas 7</td><td>3</td></tr>
</table></div>
<h2>Vida y trabajo a bordo</h2>
<p>Las tripulaciones de Tiangong realizan experimentos de biología en microgravedad, ciencia de materiales, física de fluidos y medicina espacial, y hacen paseos espaciales para instalar equipos y mantener la estación. China también ha acogido experimentos de otros países mediante programas de cooperación de las Naciones Unidas y ha dicho que quiere llevar astronautas de otras naciones en el futuro. Cada relevo de tripulación reúne brevemente a seis personas a bordo, cuando las tripulaciones Shenzhou que llegan y las que se van coinciden unos días.</p>
<p>China también ha anunciado planes para ampliar Tiangong con más módulos y para lanzar un telescopio espacial independiente, Xuntian, en una órbita cercana desde la que podrá acoplarse a la estación para su mantenimiento.</p>""",
    faq=[("¿A qué altura está Tiangong?", "Normalmente a unos 370-400 km, algo más baja que la ISS. Su altitud se ajusta periódicamente con encendidos de motor."),
         ("¿Tiangong brilla más que la ISS?", "No. Es más pequeña, así que suele verse más débil, pero en un buen paso brilla tanto como las estrellas más brillantes."),
         ("¿Se puede ver Tiangong desde el norte de Europa?", "Solo baja en el cielo sur, y desde latitudes lo bastante altas no se ve, porque su inclinación es de unos 41,5°."),
         ("¿Cuántas personas viven en Tiangong?", "Normalmente tres astronautas, y seis durante unos días en los relevos de tripulación.")],
    related=["iss", "see-satellites-tonight", "satellite-pass-prediction", "hubble"],
))

PAGES.append(dict(
    key="gps", kind="k1", lang="es", path="/es/satelites/gps/",
    title="Satélites GPS: órbita, altitud y cómo funciona el sistema",
    desc="Cómo orbitan los satélites GPS a unos 20 200 km en órbita media, por qué hay seis planos, cómo los usan los receptores y en qué se diferencia GPS de Galileo.",
    h1="Satélites GPS: sus órbitas y cómo funcionan",
    intro="Los satélites GPS vuelan mucho más alto que la ISS o Starlink, en órbita terrestre media a unos 20 200 km. Una constelación de unos 30 permite a cualquier receptor de la Tierra calcular su posición a partir de señales de tiempo.",
    facts=[("Órbita", "MEO, unos 20 200 km"), ("Periodo", "unas 11 h 58 min (medio día sideral)"), ("Inclinación", "unos 55°"),
           ("Planos", "6"), ("Primer lanzamiento", "1978 (Bloque I)"), ("Operador", "Fuerza Espacial de EE. UU.")],
    shot="1_live",
    body="""<h2>El GPS no está en órbita baja</h2>
<p>Una confusión habitual: los satélites GPS no son satélites de órbita baja. Vuelan en <b>órbita terrestre media (MEO)</b> a unos 20 200 km de altitud, unas cincuenta veces más alto que la ISS. A esa altura una órbita dura unas 11 horas y 58 minutos, medio día sideral, así que cada satélite recorre casi la misma traza terrestre cada día y, para un observador fijo, sale unos cuatro minutos antes cada día.</p>
<h2>Cómo se organiza la constelación</h2>
<ul>
<li><b>Seis planos orbitales</b> inclinados unos 55° respecto al ecuador y repartidos de forma regular alrededor de la Tierra.</li>
<li><b>Al menos 24 satélites</b> son necesarios para una cobertura completa; EE. UU. suele operar unos 30, lo que da redundancia.</li>
<li><b>Generaciones</b>: han ido cambiando, desde los Bloque IIR y IIF hasta los actuales GPS III, con señales más potentes y nuevas frecuencias civiles.</li>
</ul>
<p>El sistema es propiedad del Gobierno de Estados Unidos y lo opera la Fuerza Espacial de EE. UU.; su servicio básico de posicionamiento es gratuito para cualquiera.</p>
<h2>Cómo calcula un receptor tu posición</h2>
<p>Cada satélite lleva relojes atómicos y emite continuamente su hora y su información orbital. Un receptor mide cuánto han tardado en llegar las señales de varios satélites y convierte esos tiempos en distancias. Con al menos cuatro satélites puede resolver latitud, longitud, altura y el error de su propio reloj. La geometría importa: satélites repartidos por el cielo dan una posición mejor que satélites agrupados, por eso los receptores muestran valores como "PDOP".</p>
<p>La relatividad forma parte de la ingeniería: los relojes en órbita van ligeramente adelantados respecto a los del suelo (el efecto de la gravedad pesa más que el de su velocidad), y el sistema lo corrige en decenas de microsegundos al día.</p>
<h2>Señales y precisión</h2>
<p>El GPS emite en varias frecuencias de la banda L, entre ellas la veterana señal civil L1 y las más recientes L2C y L5. Los receptores que usan dos frecuencias pueden eliminar en gran parte el retardo que añade la ionosfera. Un móvil típico logra una precisión de pocos metros a cielo abierto; los receptores topográficos con servicios de corrección llegan a centímetros.</p>
<h2>GPS y otros sistemas de navegación</h2>
<div class="table-scroll"><table>
<tr><th>Sistema</th><th>Operador</th><th>Órbita</th></tr>
<tr><td>GPS</td><td>Estados Unidos</td><td>MEO, unos 20 200 km, 55°</td></tr>
<tr><td>Galileo</td><td>Unión Europea / ESA</td><td>MEO, unos 23 200 km, 56°</td></tr>
<tr><td>GLONASS</td><td>Rusia</td><td>MEO, unos 19 100 km, 64,8°</td></tr>
<tr><td>BeiDou</td><td>China</td><td>MEO más geoestacionaria y geosíncrona inclinada</td></tr>
</table></div>
<p>Los móviles modernos suelen combinar varios de estos sistemas, lo que mejora la precisión en ciudades y bajo los árboles.</p>
<h2>¿Se pueden ver o seguir los satélites GPS?</h2>
<p>No puedes ver los satélites GPS a simple vista; a 20 000 km son demasiado débiles. Sí puedes seguirlos en un mapa de rastreo. Sus órbitas altas y lentas se ven muy distintas del tráfico rápido de la órbita baja: avanzan despacio por el mapa y cada uno puede estar sobre el horizonte varias horas. OrbitGrid incluye los satélites GPS junto a sus grupos de órbita baja, así que puedes tocar uno para ver su altitud, velocidad y elementos orbitales, teniendo en cuenta que el análisis de cuadrícula y de pasos de la app está pensado sobre todo para órbitas bajas.</p>""",
    faq=[("¿A qué altura están los satélites GPS?", "A unos 20 200 km sobre la Tierra, en órbita terrestre media. Es unas cincuenta veces más alto que la ISS."),
         ("¿Cuántos satélites GPS hay?", "Se necesitan al menos 24; EE. UU. suele operar unos 30 para tener redundancia, repartidos en seis planos orbitales."),
         ("¿Los satélites GPS son geoestacionarios?", "No. Dan dos vueltas por día sideral y se mueven por el cielo. Los satélites geoestacionarios están a unos 35 786 km."),
         ("¿Puedo ver los satélites GPS de noche?", "No a simple vista. Están demasiado lejos y son demasiado pequeños para verse sin telescopio.")],
    related=["leo-meo-geo", "iridium", "tle-and-sgp4", "ground-track-vs-footprint"],
))

PAGES.append(dict(
    key="iridium", kind="k1", lang="es", path="/es/satelites/iridium/",
    title="Satélites Iridium: órbita, constelación y destellos Iridium",
    desc="Cómo la constelación Iridium de 66 satélites en órbitas polares cubre toda la Tierra, qué pasó con los destellos Iridium y cómo seguir Iridium NEXT en vivo.",
    h1="Satélites Iridium: la constelación polar",
    intro="Iridium opera una constelación de 66 satélites activos en órbitas casi polares a unos 780 km, que da cobertura de voz y datos en todo el planeta, incluidos los polos y los océanos. Fue famosa por sus brillantes 'destellos Iridium'.",
    facts=[("Órbita", "LEO, unos 780 km"), ("Periodo", "unos 100 min"), ("Inclinación", "unos 86,4°"),
           ("Satélites activos", "66 en 6 planos, más repuestos"), ("Generación actual", "Iridium NEXT, lanzados en 2017-2019"), ("Operador", "Iridium Communications")],
    shot="1_live",
    body="""<h2>Qué es Iridium</h2>
<p>Iridium ofrece servicios de telefonía por satélite, mensajería y datos en cualquier punto de la Tierra. Fue una de las primeras grandes constelaciones comerciales en órbita baja: los satélites originales se lanzaron en 1997-1998. La empresa quebró poco después de empezar a dar servicio, se reestructuró y hoy atiende a usuarios marítimos, de aviación, gubernamentales y de emergencias, además de funciones de mensajería por satélite en algunos dispositivos de consumo.</p>
<h2>Cómo se organiza la constelación</h2>
<ul>
<li><b>66 satélites activos</b> en <b>seis planos orbitales</b> de 11 satélites cada uno, más repuestos en órbita.</li>
<li><b>Órbitas casi polares</b> inclinadas unos 86,4°, de modo que los planos se juntan cerca de los polos y cualquier punto de la Tierra siempre tiene cobertura.</li>
<li><b>Unos 780 km de altitud</b>, con una órbita de unos 100 minutos.</li>
<li><b>Enlaces entre satélites:</b> los satélites se pasan las llamadas a sus vecinos en el espacio, así que una llamada puede recorrer la constelación antes de llegar a una estación terrestre.</li>
</ul>
<p>Como los planos convergen en latitudes altas, los satélites son más densos cerca de los polos y más escasos cerca del ecuador, algo fácil de ver en un mapa en vivo o en un mapa de calor de cobertura.</p>
<h2>Iridium NEXT</h2>
<p>Entre 2017 y 2019, cohetes Falcon 9 de SpaceX lanzaron 75 satélites Iridium NEXT para sustituir a la primera generación. Los satélites antiguos se desorbitaron, y hoy la red funciona solo con satélites NEXT. También llevan cargas secundarias, como receptores que captan desde el espacio las señales de posición ADS-B de los aviones.</p>
<h2>¿Qué pasó con los destellos Iridium?</h2>
<p>Los satélites originales tenían tres antenas planas muy reflectantes, del tamaño de una puerta. Cuando una de ellas reflejaba el Sol con el ángulo justo, los observadores de una estrecha franja de terreno veían un breve destello que podía alcanzar magnitud -8, mucho más brillante que Venus, durante unos segundos. Estos "destellos Iridium" eran predecibles y muy populares entre los aficionados.</p>
<p>Los Iridium NEXT tienen otra forma, así que no producen los mismos destellos. Con los últimos satélites de primera generación desorbitados hacia finales de 2019, los destellos Iridium predecibles son prácticamente historia. Otros satélites, incluidos los Starlink, aún pueden brillar un instante, pero no de forma tan fiable.</p>
<h2>Un patrón polar de manual</h2>
<p>Iridium es una constelación clásica de tipo "Walker star": planos repartidos de forma regular alrededor de los polos, en los que los planos vecinos se mueven en la misma dirección salvo en la "costura", donde dos planos viajan en sentidos opuestos. Esta geometría es una de las razones por las que las constelaciones polares cubren tan bien las latitudes altas.</p>
<h2>Cómo ver y seguir los satélites Iridium</h2>
<ol class="checks">
<li><b>A simple vista:</b> los Iridium NEXT suelen ser débiles, en el límite de lo visible a simple vista con cielo oscuro, así que unos prismáticos ayudan.</li>
<li><b>Crepúsculo:</b> como con cualquier satélite, mira cuando el cielo está oscuro pero el satélite sigue iluminado, cerca del anochecer o del amanecer.</li>
<li><b>Dirección:</b> al ser órbitas casi polares, se mueven más o menos de norte a sur por el cielo.</li>
</ol>
<p>En un mapa la constelación llama la atención: seis "anillos" regularmente espaciados que se cruzan en los polos. OrbitGrid incluye Iridium en su mapa en vivo; toca un satélite para ver su traza terrestre, altitud, velocidad y elementos orbitales, o compara Iridium con Starlink u OneWeb en la comparación de constelaciones de Pro para ver cómo los diseños polares y de inclinación media cubren una región de forma distinta.</p>""",
    faq=[("¿Cuántos satélites Iridium hay?", "66 satélites activos en seis planos, más repuestos en órbita. Entre 2017 y 2019 se lanzaron 75 satélites Iridium NEXT."),
         ("¿Todavía se pueden ver destellos Iridium?", "Prácticamente no. Los destellos venían de las antenas tipo espejo de los satélites de primera generación, y todos se desorbitaron hacia finales de 2019."),
         ("¿A qué altura orbitan los satélites Iridium?", "A unos 780 km, en órbitas casi polares inclinadas unos 86,4°."),
         ("¿Por qué Iridium funciona en los polos?", "Sus planos casi polares convergen en latitudes altas, así que la cobertura es de hecho más densa cerca de los polos.")],
    related=["oneweb", "starlink", "satellite-coverage-heatmap", "leo-meo-geo"],
))

PAGES.append(dict(
    key="oneweb", kind="k1", lang="es", path="/es/satelites/oneweb/",
    title="Satélites OneWeb: órbita, constelación y rastreo en vivo",
    desc="La constelación de banda ancha de Eutelsat OneWeb en órbitas casi polares a unos 1200 km: cómo se organiza, en qué se diferencia de Starlink y cómo seguirla.",
    h1="Satélites OneWeb: la constelación de 1200 km",
    intro="OneWeb, hoy parte de Eutelsat, opera una constelación de banda ancha de más de 600 satélites en órbitas casi polares a unos 1200 km. Vuela a más del doble de altura que la mayoría de los Starlink, con menos celdas de cobertura y más grandes.",
    facts=[("Órbita", "LEO, unos 1200 km"), ("Periodo", "unos 109 min"), ("Inclinación", "unos 87,9°"),
           ("Planos", "12"), ("Primer lanzamiento", "2019"), ("Operador", "Eutelsat OneWeb")],
    shot="1_live",
    body="""<h2>Qué es OneWeb</h2>
<p>OneWeb es una red de banda ancha en órbita terrestre baja pensada sobre todo para empresas, gobiernos, aerolíneas, barcos y operadores de telecomunicaciones, más que para hogares. La empresa lanzó sus primeros satélites en 2019, quebró en 2020, fue rescatada con el apoyo del Gobierno británico y de Bharti Global, y se fusionó con el operador francés Eutelsat en 2023. La constelación de primera generación se completó en 2023 con más de 600 satélites, y hay satélites de nueva generación en proyecto.</p>
<h2>Cómo se organiza la constelación</h2>
<ul>
<li><b>Altitud de unos 1200 km</b>, donde el rozamiento atmosférico es muy débil. Eso también significa que un satélite averiado se quedaría mucho tiempo en órbita, así que OneWeb diseñó sus satélites para desorbitarlos de forma activa al final de su vida.</li>
<li><b>12 planos casi polares</b> inclinados unos 87,9°, que dan cobertura global, incluido el Ártico.</li>
<li><b>Periodo de unos 109 minutos</b>, bastante más lento que los aproximadamente 95 minutos de Starlink.</li>
<li><b>Sin enlaces entre satélites</b> en la primera generación: cada satélite retransmite el tráfico a las estaciones terrestres que tiene a la vista.</li>
</ul>
<h2>OneWeb frente a Starlink</h2>
<div class="table-scroll"><table>
<tr><th></th><th>OneWeb</th><th>Starlink</th></tr>
<tr><td>Altitud</td><td>unos 1200 km</td><td>sobre todo unos 480-570 km</td></tr>
<tr><td>Inclinación</td><td>unos 87,9° (casi polar)</td><td>sobre todo unos 43°-53°, más capas polares</td></tr>
<tr><td>Satélites</td><td>más de 600</td><td>miles</td></tr>
<tr><td>Clientes principales</td><td>empresas, gobiernos, movilidad</td><td>particulares y empresas</td></tr>
</table></div>
<p>La órbita más alta permite que cada satélite OneWeb vea una zona más amplia, así que hacen falta menos satélites, a cambio de un retardo algo mayor y menos capacidad por área que una constelación más baja y densa.</p>
<h2>Lanzamientos</h2>
<p>Los satélites OneWeb se han lanzado por lotes en cohetes rusos Soyuz (hasta 2022) y después en el Falcon 9 de SpaceX y el LVM3 de la India. Como con Starlink, un lote recién lanzado puede verse brevemente como una fila de puntos antes de que los satélites se separen y asciendan.</p>
<h2>¿Por qué volar tan alto?</h2>
<p>Elegir la altitud es un compromiso. Los satélites más altos ven una zona más amplia, así que se necesitan menos para cubrir el planeta, y el rozamiento es despreciable, por lo que gastan poco combustible en mantener su órbita. Los más bajos dan señales más fuertes, menos retardo y más capacidad por kilómetro cuadrado, y salen de órbita antes si algo falla. OneWeb eligió el primer camino y Starlink el segundo; por eso las dos constelaciones se ven tan distintas en un mapa.</p>
<h2>Cómo ver y seguir OneWeb</h2>
<p>A 1200 km, los satélites OneWeb son débiles, normalmente en el límite de lo visible a simple vista o por debajo, y es mejor seguirlos en un mapa que en el cielo. Un detalle útil para los observadores: al estar tan altos, siguen iluminados más tiempo después del atardecer, así que se pueden fotografiar más entrada la noche que los satélites más bajos, sobre todo en verano.</p>
<p>En un mapa en vivo, los planos casi polares forman un patrón regular que converge hacia los polos, en contraste con la densa franja de latitudes medias de Starlink. En OrbitGrid puedes mostrar OneWeb en el mapa en vivo y, con Pro, compararlo con Starlink o Iridium sobre la misma región para ver cómo cambian los pasos, los satélites únicos y los huecos de cobertura según el diseño de la constelación.</p>""",
    faq=[("¿A qué altura orbitan los satélites OneWeb?", "A unos 1200 km, en órbitas casi polares inclinadas unos 87,9°."),
         ("¿Cuántos satélites OneWeb hay?", "La constelación de primera generación tiene más de 600 satélites y se completó en 2023. La cifra exacta cambia con los lanzamientos y las retiradas."),
         ("¿De quién es OneWeb?", "OneWeb se fusionó con el operador francés de satélites Eutelsat en 2023 y ahora opera como Eutelsat OneWeb."),
         ("¿Se pueden ver los satélites OneWeb?", "Suelen ser demasiado débiles para verlos a simple vista. Funcionan mejor unos prismáticos, una cámara o un mapa de rastreo.")],
    related=["starlink", "iridium", "satellite-coverage-heatmap", "leo-meo-geo"],
))

PAGES.append(dict(
    key="noaa-weather", kind="k1", lang="es", path="/es/satelites/satelites-meteorologicos-noaa/",
    title="Satélites meteorológicos NOAA: órbitas de JPSS, NOAA-20 y 21",
    desc="Cómo funcionan los satélites meteorológicos polares de la NOAA (Suomi NPP, NOAA-20, NOAA-21 y los antiguos POES) en órbita heliosíncrona y cómo seguirlos.",
    h1="Satélites meteorológicos polares de la NOAA: JPSS y POES",
    intro="Los satélites meteorológicos de órbita polar de la NOAA rodean la Tierra de polo a polo a unos 830 km y escanean todo el planeta dos veces al día. Sus datos alimentan los modelos numéricos que hay detrás de las previsiones del tiempo.",
    facts=[("Órbita", "LEO heliosíncrona, unos 830 km"), ("Periodo", "unos 101 min"), ("Inclinación", "unos 98,7°"),
           ("Flota actual", "Suomi NPP, NOAA-20, NOAA-21"), ("Cruce del ecuador", "hacia las 13:30 hora local (órbita de tarde)"), ("Operadores", "NOAA con la NASA")],
    shot="1_live",
    body="""<h2>Dos tipos de satélite meteorológico</h2>
<p>Hay dos tipos principales de satélites meteorológicos. Los <b>geoestacionarios</b>, como la serie GOES de la NOAA o los Meteosat de EUMETSAT, están a unos 35 786 km sobre el ecuador y vigilan el mismo hemisferio sin parar, ideales para animaciones de nubes. Los de <b>órbita polar</b> vuelan mucho más bajo, a unos 830 km en el caso de la NOAA, y pasan cerca de ambos polos en cada órbita. Ven toda la Tierra con detalle, incluidas las regiones polares, que los geoestacionarios solo ven con un ángulo muy oblicuo.</p>
<h2>La flota JPSS</h2>
<ul>
<li><b>Suomi NPP</b> (2011): misión puente NASA/NOAA que probó los nuevos instrumentos.</li>
<li><b>NOAA-20</b> (lanzado en 2017 como JPSS-1).</li>
<li><b>NOAA-21</b> (lanzado en 2022 como JPSS-2).</li>
<li><b>JPSS-3 y JPSS-4</b> están previstos para continuar la serie en la década de 2030.</li>
</ul>
<p>Estos satélites llevan instrumentos como VIIRS (imágenes visibles e infrarrojas, incluidas las luces nocturnas y los incendios), ATMS (sondeos de temperatura y humedad por microondas), CrIS (sondeos infrarrojos) y OMPS (ozono). Los perfiles de temperatura y humedad de los sondeadores están entre los datos más valiosos para los modelos de previsión globales.</p>
<h2>Órbita heliosíncrona</h2>
<p>Los satélites polares de la NOAA usan una órbita heliosíncrona, inclinada unos 98,7°, ligeramente retrógrada. El abultamiento ecuatorial de la Tierra hace girar poco a poco el plano de la órbita, alrededor de un grado al día, al mismo ritmo que el movimiento anual de la Tierra alrededor del Sol. Resultado: el satélite cruza el ecuador a la misma hora solar local cada día, hacia las 13:30 en la órbita "de tarde" de JPSS, con una iluminación constante. Los satélites europeos MetOp cubren la órbita de mañana, así que las dos flotas se complementan.</p>
<h2>Los antiguos POES y el APT</h2>
<p>Antes de JPSS, la NOAA operaba la serie POES (NOAA-15, NOAA-18, NOAA-19 y anteriores). Eran muy conocidos entre los radioaficionados, que recibían sus imágenes analógicas APT en torno a 137 MHz con antenas sencillas y radios definidas por software. Estos satélites han llegado o superado el final de su vida y se han retirado o se están retirando, así que esa afición se está pasando a otras señales. Comprueba su estado actual antes de planear una recepción.</p>
<h2>Por qué los datos polares importan para las previsiones</h2>
<p>Centros de predicción como los de la NOAA y el ECMWF han comprobado una y otra vez que los datos de sondeo de los satélites polares están entre los que más mejoran la calidad de las previsiones a varios días. Como un solo satélite cubre una zona solo unas dos veces al día, las agencias coordinan las órbitas: la órbita de tarde estadounidense y la de mañana europea se reparten los huecos.</p>
<h2>Cómo seguir los satélites meteorológicos de la NOAA</h2>
<ol class="checks">
<li><b>Espera pasos norte-sur:</b> las órbitas polares cruzan el cielo más o menos de norte a sur o al revés.</li>
<li><b>Cuenta con horarios regulares:</b> como la órbita es heliosíncrona, los pasos sobre un lugar se producen a horas locales parecidas cada día, en dos grupos separados unas doce horas.</li>
<li><b>Visibilidad a simple vista:</b> suelen ser débiles, pero se pueden ver con prismáticos en cielos oscuros durante el crepúsculo.</li>
</ol>
<p>OrbitGrid incluye satélites meteorológicos en su mapa en vivo; toca uno para ver su traza terrestre, altitud, velocidad y elementos orbitales. Con Pro puedes predecir los pasos sobre la ubicación de un observador con dirección, elevación y distancia, algo útil para planear recepciones de radio o fotografías.</p>""",
    faq=[("¿Qué diferencia hay entre GOES y NOAA-20?", "Los GOES son geoestacionarios, a unos 35 786 km, y vigilan un hemisferio sin parar. NOAA-20 es un satélite polar a unos 830 km que escanea toda la Tierra dos veces al día."),
         ("¿Por qué los satélites meteorológicos son heliosíncronos?", "Para pasar sobre cada lugar a la misma hora solar local cada día, con iluminación constante y horarios de datos regulares para las previsiones."),
         ("¿Todavía se pueden recibir imágenes APT de la NOAA?", "Los antiguos POES que emitían señales APT se han retirado o se están retirando, así que la recepción se está volviendo imposible. Los satélites más nuevos usan señales digitales."),
         ("¿Cada cuánto pasa sobre mí un satélite polar?", "Cada satélite da unos pocos pasos en una franja de mañana o de tarde, y otra vez unas doce horas después.")],
    related=["sentinel", "landsat", "leo-meo-geo", "satellite-pass-prediction"],
))

PAGES.append(dict(
    key="sentinel", kind="k1", lang="es", path="/es/satelites/sentinel/",
    title="Satélites Sentinel de Copernicus: misiones, órbitas y datos",
    desc="Guía de los satélites Sentinel de Copernicus: el radar Sentinel-1, el óptico Sentinel-2, el oceánico Sentinel-3 y más. Órbitas, revisitas y cómo seguirlos.",
    h1="Satélites Sentinel de Copernicus: los observadores de la Tierra de la UE",
    intro="Los satélites Sentinel son el núcleo de Copernicus, el programa de observación de la Tierra de la Unión Europea, construido y operado con la ESA. Cada familia tiene su tarea, desde las imágenes radar hasta el color del océano y la calidad del aire, y los datos son gratuitos.",
    facts=[("Programa", "Copernicus de la UE, con la ESA y EUMETSAT"), ("Órbita", "sobre todo LEO heliosíncrona, unos 690-830 km"),
           ("Primer lanzamiento", "2014 (Sentinel-1A)"), ("Política de datos", "libres y abiertos"), ("Familias principales", "Sentinel-1, -2, -3, -5P, -6")],
    shot="1_live",
    body="""<h2>Qué son los Sentinel</h2>
<p>Copernicus es el programa de observación de la Tierra de la UE. Lo dirige la Comisión Europea, la ESA desarrolla los satélites Sentinel y opera varios de ellos, y EUMETSAT opera otros. Los datos de todas las misiones Sentinel son libres y abiertos para cualquiera, lo que los ha convertido en una herramienta básica para la agricultura, la respuesta ante desastres, la investigación climática y la cartografía.</p>
<h2>Las principales familias Sentinel</h2>
<div class="table-scroll"><table>
<tr><th>Misión</th><th>Qué hace</th><th>Órbita</th></tr>
<tr><td>Sentinel-1</td><td>Imágenes radar (SAR), de día y de noche, a través de las nubes</td><td>unos 690 km, heliosíncrona</td></tr>
<tr><td>Sentinel-2</td><td>Imágenes ópticas multiespectrales, 13 bandas, hasta 10 m</td><td>unos 790 km, heliosíncrona</td></tr>
<tr><td>Sentinel-3</td><td>Océano y tierra: temperatura y color del mar, altimetría</td><td>unos 815 km, heliosíncrona</td></tr>
<tr><td>Sentinel-5P</td><td>Composición atmosférica: NO₂, ozono, metano y más</td><td>unos 825 km, heliosíncrona</td></tr>
<tr><td>Sentinel-6</td><td>Altimetría del nivel del mar de alta precisión</td><td>unos 1340 km, 66°, no heliosíncrona</td></tr>
</table></div>
<p>Sentinel-4 y Sentinel-5 son instrumentos a bordo de satélites meteorológicos de EUMETSAT, no naves independientes, y se están desarrollando nuevas misiones para vigilar el dióxido de carbono, la temperatura de la superficie terrestre, el hielo polar y más.</p>
<h2>Parejas y tiempo de revisita</h2>
<p>La mayoría de las misiones Sentinel están diseñadas para volar en parejas en la misma órbita, separadas 180°. Dos satélites Sentinel-2 juntos fotografían cada zona de tierra cada cinco días aproximadamente en el ecuador, y con más frecuencia en latitudes altas, donde las trazas se solapan. Sentinel-1 funciona igual: tras la avería de Sentinel-1B en 2021-2022, Sentinel-1A voló solo hasta que Sentinel-1C se lanzó en diciembre de 2024 para recuperar la pareja. Sentinel-2C, lanzado en 2024, relevó de forma parecida a Sentinel-2A.</p>
<h2>Franja de barrido frente a huella</h2>
<p>Los satélites de observación de la Tierra solo fotografían una franja bajo su traza llamada franja de barrido (swath), por ejemplo de unos 290 km en Sentinel-2. Es mucho más estrecha que la zona desde la que el satélite está sobre el horizonte. Si quieres saber cuándo puede Sentinel-2 fotografiar tu parcela, necesitas su franja de barrido y su plan de adquisiciones; si quieres saber cuándo pasa por encima o cada cuánto cruza una región, bastan su traza terrestre y su lista de pasos.</p>
<h2>Cómo seguir los satélites Sentinel</h2>
<ol class="checks">
<li><b>Espera pasos de mañana:</b> las misiones heliosíncronas cruzan el ecuador a horas locales fijas, sobre todo a media mañana en los ópticos (hacia las 10:30 en Sentinel-2), cuando la luz es buena y hay menos nubes.</li>
<li><b>Espera un movimiento norte-sur:</b> vuelan en órbitas casi polares.</li>
<li><b>Espera objetos débiles:</b> son pequeños y normalmente no se ven a simple vista.</li>
</ol>
<p>El mapa en vivo de OrbitGrid incluye satélites de observación de la Tierra como estos; puedes tocar uno para ver su traza terrestre y sus elementos orbitales y, con Pro, lanzar un análisis por región para contar cada cuánto cruza un país, una provincia o una zona que dibujes.</p>
<h2>Quién usa los datos Sentinel</h2>
<p>Agricultores y agrónomos usan Sentinel-2 para seguir la salud de los cultivos a lo largo de la campaña. Los servicios de emergencia usan el radar de Sentinel-1 para cartografiar inundaciones incluso bajo las nubes. Los científicos usan Sentinel-3 y Sentinel-6 para la temperatura superficial y el nivel del mar, y Sentinel-5P para mapas diarios de contaminantes como el dióxido de nitrógeno.</p>
<h2>Cómo usar los datos</h2>
<p>Las imágenes Sentinel están disponibles en el Copernicus Data Space Ecosystem y su visor, además de en muchas plataformas de terceros. Usos típicos: seguimiento de cultivos, mapas de inundaciones con radar, zonas quemadas por incendios, deformación del terreno tras terremotos y seguimiento de la contaminación del aire.</p>""",
    faq=[("¿Los datos de Sentinel son gratuitos?", "Sí. Todos los datos de los Sentinel de Copernicus son libres y abiertos, disponibles en el Copernicus Data Space Ecosystem y otras plataformas."),
         ("¿Cada cuánto fotografía Sentinel-2 un lugar?", "Con dos satélites, cada cinco días aproximadamente en el ecuador y con más frecuencia en latitudes altas, aunque las nubes pueden tapar el suelo."),
         ("¿Puede Sentinel-1 ver a través de las nubes?", "Sí. Es un satélite radar, así que toma imágenes de día y de noche y a través de las nubes."),
         ("¿Quién opera los Sentinel?", "Copernicus lo dirige la Comisión Europea; la ESA construye los satélites y opera varios, y EUMETSAT opera otros.")],
    related=["landsat", "noaa-weather", "ground-track-vs-footprint", "turksat-gokturk"],
))

PAGES.append(dict(
    key="landsat", kind="k1", lang="es", path="/es/satelites/landsat/",
    title="Satélites Landsat: órbita, historia y datos de Landsat 8 y 9",
    desc="Landsat fotografía la Tierra desde 1972. Cómo orbitan Landsat 8 y 9 a 705 km, su ciclo de 16 días, imágenes de 30 m, datos gratis y cómo seguirlos en vivo.",
    h1="Landsat: el registro de observación de la Tierra más largo",
    intro="Desde 1972 los satélites Landsat fotografían la superficie terrestre sin interrupción y han creado el registro continuo más largo de su tipo. Hoy Landsat 8 y Landsat 9 vuelan en la misma órbita a unos 705 km.",
    facts=[("Órbita", "LEO heliosíncrona, unos 705 km"), ("Periodo", "unos 99 min"), ("Inclinación", "unos 98,2°"),
           ("Ciclo de repetición", "16 días cada uno, 8 días combinados"), ("Primer lanzamiento", "1972 (Landsat 1)"), ("Operadores", "NASA y USGS")],
    shot="1_live",
    body="""<h2>Un registro de 50 años</h2>
<p>Landsat 1 se lanzó en julio de 1972 con el nombre original de ERTS-1. Desde entonces, una serie de satélites ha mantenido un registro casi ininterrumpido de la superficie terrestre. La NASA construye y lanza los satélites; el Servicio Geológico de EE. UU. (USGS) los opera y archiva los datos. Como el registro es tan largo y está calibrado de forma coherente, Landsat es la fuente de referencia para medir cambios a lo largo de décadas: crecimiento urbano, deforestación, retroceso de glaciares, nivel de los embalses y expansión de las tierras de cultivo.</p>
<h2>Landsat 8 y Landsat 9</h2>
<ul>
<li><b>Landsat 8</b> se lanzó en febrero de 2013.</li>
<li><b>Landsat 9</b> se lanzó en septiembre de 2021, con un diseño casi idéntico.</li>
<li><b>Instrumentos:</b> el Operational Land Imager (OLI/OLI-2) capta bandas visibles, de infrarrojo cercano y de infrarrojo de onda corta, y el Thermal Infrared Sensor (TIRS/TIRS-2) mide la temperatura de la superficie.</li>
<li><b>Resolución:</b> unos 30 m en la mayoría de bandas, 15 m en la pancromática y 100 m en las térmicas.</li>
<li><b>Franja de barrido:</b> unos 185 km de ancho.</li>
</ul>
<h2>La órbita</h2>
<p>Ambos satélites vuelan en una órbita heliosíncrona a unos 705 km, inclinada unos 98,2°, y cruzan el ecuador hacia las 10:00 hora local en su trayecto hacia el sur. Cada uno repite su traza terrestre cada 16 días y, como están separados medio ciclo, juntos vuelven a pasar por cualquier lugar cada 8 días. Las trazas siguen una cuadrícula fija de "paths" y "rows" llamada Worldwide Reference System, que es como se catalogan las escenas.</p>
<div class="table-scroll"><table>
<tr><th></th><th>Landsat 8/9</th><th>Sentinel-2</th></tr>
<tr><td>Altitud</td><td>unos 705 km</td><td>unos 790 km</td></tr>
<tr><td>Mejor resolución</td><td>15 m (pancromática), 30 m (multiespectral)</td><td>10 m</td></tr>
<tr><td>Banda térmica</td><td>sí</td><td>no</td></tr>
<tr><td>Revisita combinada</td><td>8 días</td><td>unos 5 días</td></tr>
</table></div>
<p>Muchos usuarios combinan Landsat y Sentinel-2 para tener vistas despejadas con más frecuencia; existen conjuntos de datos armonizados precisamente para eso.</p>
<h2>Datos gratuitos</h2>
<p>Desde 2008 todo el archivo Landsat se puede descargar gratis. USGS EarthExplorer es el portal principal, y los datos también están en varias plataformas en la nube. La política de datos abiertos multiplicó su uso y se cita a menudo como modelo para otros programas.</p>
<h2>Cómo seguir Landsat</h2>
<ol class="checks">
<li><b>Pasos de mañana, de norte a sur:</b> la órbita heliosíncrona trae los satélites sobre un lugar a la misma hora local aproximadamente, moviéndose más o menos de norte a sur en el lado diurno.</li>
<li><b>Repeticiones predecibles:</b> el ciclo de 16 días hace que la misma traza terrestre vuelva exactamente, así que los pasos siguen un patrón regular.</li>
<li><b>No se ven a simple vista:</b> los satélites Landsat son débiles; síguelos en un mapa.</li>
</ol>
<p>En el mapa en vivo de OrbitGrid puedes tocar un satélite de observación de la Tierra como Landsat para ver su traza terrestre, altitud y antigüedad de datos; con un análisis por región de Pro puedes contar cada cuánto cruza un país o una provincia en un periodo.</p>
<h2>Lo que ha mostrado Landsat</h2>
<p>Décadas de imágenes Landsat han documentado la reducción del mar de Aral, el crecimiento de ciudades como Dubái y Las Vegas, la deforestación de la Amazonía y el retroceso de los glaciares de montaña. Como cada satélite se calibra con su predecesor, las medidas se pueden comparar entre generaciones.</p>
<h2>Lo que viene</h2>
<p>La NASA y el USGS están desarrollando una misión sucesora, Landsat Next, que pretende añadir más bandas espectrales y revisitas más frecuentes, y continuar el registro en la década de 2030.</p>""",
    faq=[("¿Cada cuánto fotografía Landsat el mismo lugar?", "Cada satélite repite su traza cada 16 días; con Landsat 8 y 9 juntos, cada 8 días."),
         ("¿Los datos de Landsat son gratuitos?", "Sí. Todo el archivo es gratuito desde 2008, disponible en USGS EarthExplorer y en plataformas en la nube."),
         ("¿Qué resolución tiene Landsat?", "Unos 30 m en la mayoría de bandas, 15 m en la pancromática y 100 m en las térmicas."),
         ("¿A qué altura orbita Landsat?", "A unos 705 km, en una órbita heliosíncrona inclinada unos 98,2°.")],
    related=["sentinel", "noaa-weather", "ground-track-vs-footprint", "leo-meo-geo"],
))

PAGES.append(dict(
    key="turksat-gokturk", kind="k1", lang="es", path="/es/satelites/satelites-turcos-turksat-gokturk/",
    title="Satélites turcos: Türksat, Göktürk, İMECE y RASAT",
    desc="Los satélites de Turquía: los Türksat de comunicaciones en órbita geoestacionaria y los Göktürk, RASAT e İMECE de observación de la Tierra en órbita baja.",
    h1="Satélites turcos: Türksat, Göktürk e İMECE",
    intro="Turquía opera dos tipos de satélites muy distintos: los Türksat de comunicaciones, situados en órbita geoestacionaria a unos 35 786 km, y satélites de observación de la Tierra como Göktürk e İMECE en órbitas bajas heliosíncronas.",
    facts=[("Comunicaciones", "serie Türksat, geoestacionaria, unos 35 786 km"), ("Observación de la Tierra", "Göktürk-1, Göktürk-2, RASAT, İMECE en LEO"),
           ("Órbita de observación", "heliosíncrona, unos 680-700 km"), ("Último GEO", "Türksat 6A (2024)"), ("Último de observación", "İMECE (2023)")],
    shot="3_cities",
    body="""<h2>Dos tipos de satélites turcos</h2>
<p>Los satélites turcos se dividen en dos grupos con órbitas totalmente distintas. Los de comunicaciones permanecen sobre un punto del ecuador para dar servicio de televisión, radio y datos, mientras que los de observación de la Tierra vuelan bajos y rápidos, barriendo todo el planeta para tomar imágenes. En un mapa de satélites se comportan de forma opuesta: unos apenas se mueven y los otros cruzan Turquía en pocos minutos.</p>
<h2>Türksat: comunicaciones en órbita geoestacionaria</h2>
<p>Türksat A.Ş. opera los satélites de comunicaciones del país. Están en órbita geoestacionaria, a unos 35 786 km sobre el ecuador, donde una órbita dura un día sideral, así que cada satélite parece fijo en el cielo. Por eso las antenas parabólicas pueden apuntar siempre al mismo sitio. Las posiciones orbitales de Türksat incluyen 31°E, 42°E y 50°E.</p>
<ul>
<li><b>Türksat 3A</b> (2008) y <b>Türksat 4A / 4B</b> (2014-2015) dan servicio a Turquía, Europa, Oriente Medio y más allá.</li>
<li><b>Türksat 5A y 5B</b> (2021) añadieron capacidad, incluida banda Ka de alto rendimiento en el 5B.</li>
<li><b>Türksat 6A</b> (lanzado en julio de 2024) es el primer satélite de comunicaciones desarrollado en gran parte en Turquía.</li>
</ul>
<h2>Satélites de observación de la Tierra en órbita baja</h2>
<ul>
<li><b>RASAT</b> (2011): pequeño satélite de observación desarrollado por TÜBİTAK UZAY, el primero diseñado y construido en Turquía.</li>
<li><b>Göktürk-2</b> (2012): satélite de imágenes de alta resolución desarrollado con TÜBİTAK y la industria turca.</li>
<li><b>Göktürk-1</b> (2016): satélite militar de reconocimiento con resolución inferior al metro.</li>
<li><b>İMECE</b> (abril de 2023): satélite de imágenes con resolución inferior al metro desarrollado en el país por TÜBİTAK UZAY y lanzado en un vuelo compartido de SpaceX.</li>
</ul>
<p>Estos satélites usan órbitas heliosíncronas a unos 680-700 km, cruzan el ecuador a la misma hora local cada día y pasan sobre Turquía unas pocas veces al día. Las cifras de resolución y el estado operativo cambian con el tiempo, así que consulta las fuentes oficiales para los datos más recientes.</p>
<h2>Cómo seguirlos</h2>
<p>Los satélites de observación de órbita baja como İMECE están catalogados como los demás y se pueden seguir en un mapa en vivo, con pasos que cruzan el país más o menos de norte a sur. Los Türksat geoestacionarios son otra historia: en un mapa permanecen sobre el ecuador, así que "seguirlos" consiste sobre todo en conocer su posición orbital y orientar una antena.</p>
<p>OrbitGrid está pensado para el tráfico de órbita terrestre baja, así que los satélites geoestacionarios de comunicaciones no son su objetivo. Donde resulta especialmente útil para Turquía es en el análisis por cuadrícula: puedes seleccionar todo el país o cualquiera de sus 81 provincias, dividirlo en celdas de igual área y ver qué satélites pasan sobre cada provincia, cuántos satélites únicos aparecen, cuánto tiempo están ocupadas las celdas y dónde están los huecos más largos. Los resultados se pueden mostrar en hora de Turquía.</p>
<h2>El programa espacial en conjunto</h2>
<p>Türksat controla su flota geoestacionaria desde estaciones terrestres en Turquía, mientras que TÜBİTAK UZAY desarrolla los satélites de observación y sus sistemas de tierra. La Agencia Espacial Turca (TUA), fundada en 2018, coordina el programa espacial nacional, que incluye nuevos satélites de observación y estudios de misiones lunares.</p>
<h2>Por qué importan las dos órbitas</h2>
<div class="table-scroll"><table>
<tr><th></th><th>Türksat (GEO)</th><th>Göktürk / İMECE (LEO)</th></tr>
<tr><td>Altitud</td><td>unos 35 786 km</td><td>unos 680-700 km</td></tr>
<tr><td>Periodo</td><td>un día sideral</td><td>unos 98 min</td></tr>
<tr><td>Función</td><td>radiodifusión, comunicaciones</td><td>imágenes, cartografía</td></tr>
<tr><td>Cobertura</td><td>una región amplia y fija</td><td>toda la Tierra con el tiempo</td></tr>
</table></div>""",
    faq=[("¿Dónde están los satélites Türksat?", "En órbita geoestacionaria, a unos 35 786 km sobre el ecuador, en posiciones orbitales que incluyen 31°E, 42°E y 50°E."),
         ("¿Qué es İMECE?", "Un satélite de observación de la Tierra con resolución inferior al metro desarrollado por TÜBİTAK UZAY y lanzado en abril de 2023 a una órbita baja heliosíncrona."),
         ("¿Türksat 6A está hecho en Turquía?", "Sí, es el primer satélite de comunicaciones turco desarrollado en gran parte en el país, lanzado en julio de 2024."),
         ("¿Puedo ver moverse los satélites Türksat?", "No. Los satélites geoestacionarios permanecen fijos respecto al suelo, por eso las antenas no necesitan moverse.")],
    related=["leo-meo-geo", "satellite-coverage-heatmap", "sentinel", "landsat"],
))

PAGES.append(dict(
    key="see-satellites-tonight", kind="k2", lang="es", path="/es/guias/ver-satelites-esta-noche/",
    title="Cómo ver satélites esta noche: guía a simple vista",
    desc="Cómo ver satélites a simple vista esta noche: las mejores horas tras el atardecer, hacia dónde mirar, cómo distinguirlos de un avión y cuáles brillan más.",
    h1="Cómo ver satélites esta noche",
    intro="Cualquier noche despejada, un observador paciente puede ver varios satélites sin prismáticos. El truco está en saber cuándo mirar, hacia dónde y qué estás buscando.",
    facts=[],
    shot="1_live",
    body="""<h2>Por qué se ven los satélites</h2>
<p>Los satélites no tienen luces potentes propias. Lo que ves es la luz del Sol reflejada en sus paneles solares y su estructura. De ahí sale una regla sencilla: tú tienes que estar a oscuras mientras el satélite, a cientos de kilómetros sobre ti, sigue iluminado. Eso ocurre sobre todo en las dos primeras horas después del atardecer y en las dos últimas antes del amanecer.</p>
<p>Más entrada la noche, los satélites bajos están en la sombra de la Tierra y desaparecen. Los más altos siguen iluminados más tiempo, y alrededor del solsticio de verano, en latitudes medias y altas, algunos satélites siguen iluminados toda la noche.</p>
<h2>Paso a paso</h2>
<ol class="checks">
<li><b>Elige una hora</b> entre 45 minutos y 2 horas después del atardecer o antes del amanecer.</li>
<li><b>Busca un lugar oscuro</b> lejos de las farolas y deja que tus ojos se adapten durante unos 10-15 minutos. Evita mirar el móvil con el brillo al máximo.</li>
<li><b>Mira hacia arriba, no al horizonte.</b> Los satélites altos sobre tu cabeza están más cerca y brillan más; los bajos se ven atenuados por el aire más denso.</li>
<li><b>Recorre el cielo despacio.</b> Buscas un punto fijo, como una estrella, que se mueve con suavidad y cruza buena parte del cielo en pocos minutos.</li>
<li><b>Usa una predicción</b> para los objetivos brillantes como la ISS, así sabrás la hora de inicio, la dirección y la elevación máxima.</li>
</ol>
<h2>¿Satélite o avión?</h2>
<ul>
<li><b>Los aviones</b> parpadean, suelen llevar luces de navegación rojas y verdes y a menudo se oyen.</li>
<li><b>Los satélites</b> brillan con luz fija, no parpadean y se mueven en silencio en línea recta.</li>
<li><b>Se apagan:</b> un satélite puede atenuarse y desaparecer en mitad del cielo al entrar en la sombra de la Tierra. Los aviones no hacen eso.</li>
<li><b>Destellos breves:</b> pueden venir de satélites que reflejan el Sol con un ángulo concreto y luego vuelven a apagarse.</li>
</ul>
<h2>Los objetivos más fáciles</h2>
<div class="table-scroll"><table>
<tr><th>Objeto</th><th>Brillo típico</th><th>Notas</th></tr>
<tr><td>ISS</td><td>muy brillante, hasta magnitud -4 aprox.</td><td>inconfundible, hasta unos 6 minutos por paso</td></tr>
<tr><td>Tiangong</td><td>brillante</td><td>se ve mejor desde latitudes bajas y medias</td></tr>
<tr><td>Tren de Starlink</td><td>moderado</td><td>solo unos días después de un lanzamiento</td></tr>
<tr><td>Hubble</td><td>moderado</td><td>solo desde latitudes bajas</td></tr>
<tr><td>Etapas de cohete, satélites antiguos</td><td>de débil a moderado</td><td>muchos pasos al azar cualquier noche</td></tr>
</table></div>
<h2>Estaciones y latitud</h2>
<p>La inclinación orbital de un satélite limita desde dónde se puede ver. La ISS, a 51,6°, se ve desde la mayoría de los lugares poblados, pero el Hubble, a 28,5°, rara vez se ve desde el norte de Europa. Las estaciones también influyen: cerca del solsticio de verano, las noches cortas hacen que los satélites sigan iluminados más tiempo, lo que da más pasos visibles pero una ventana oscura más corta; en invierno la ventana oscura es larga, pero los satélites bajos entran antes en la sombra.</p>
<h2>Con una app</h2>
<p>Un mapa en vivo muestra lo que hay sobre ti ahora mismo, y una predicción de pasos te dice exactamente cuándo saldrá algo. OrbitGrid muestra las posiciones en vivo de miles de satélites calculadas con datos actuales de CelesTrak, y su predicción para observadores de Pro lista los pasos para tu ubicación con dirección, elevación y distancia. Para observar a simple vista objetos brillantes, céntrate en los pasos de elevación alta durante el crepúsculo.</p>
<h2>Fotografiar satélites</h2>
<p>Con una cámara en un trípode, un objetivo gran angular y exposiciones de 10-30 segundos, los satélites aparecen como líneas finas sobre el campo de estrellas. Con un paso previsto puedes encuadrar de antemano la zona correcta del cielo.</p>""",
    faq=[("¿Cuál es la mejor hora para ver satélites?", "Entre unos 45 minutos y 2 horas después del atardecer o antes del amanecer, cuando tu cielo está oscuro pero los satélites que pasan por encima siguen iluminados por el Sol."),
         ("¿Necesito un telescopio?", "No. Los satélites más brillantes se ven fácilmente a simple vista. Los prismáticos ayudan con los más débiles; los telescopios tienen un campo demasiado estrecho para seguir pasos rápidos."),
         ("¿Por qué el satélite desapareció de repente?", "Entró en la sombra de la Tierra. Los satélites solo brillan mientras los ilumina el Sol."),
         ("¿Cuántos satélites puedo ver en una noche?", "Desde un lugar oscuro durante el crepúsculo, a menudo entre varios y una docena o más, según tu ubicación, la estación del año y cuánto tiempo mires.")],
    related=["iss", "starlink-train", "satellite-pass-prediction", "tiangong"],
))

PAGES.append(dict(
    key="starlink-train", kind="k2", lang="es", path="/es/guias/tren-de-starlink/",
    title="Tren de Starlink: qué es y cómo verlo esta noche",
    desc="Qué es el tren de luces de Starlink, por qué solo aparece tras los lanzamientos, cuánto tiempo se ve y cómo predecir cuándo ver un tren de Starlink esta noche.",
    h1="El tren de Starlink: qué es y cómo verlo",
    intro="Una fila de puntos brillantes que cruza el cielo uno tras otro es casi siempre un lote de satélites Starlink recién lanzado. El 'tren' solo dura unos días, así que el momento lo es todo.",
    facts=[],
    shot="1_live",
    body="""<h2>Qué estás viendo</h2>
<p>SpaceX lanza los satélites Starlink en lotes de unas decenas en un solo cohete. Tras la separación se van alejando poco a poco, pero siguen casi la misma órbita, así que desde el suelo se ven como una fila de puntos que avanzan uno detrás de otro. Después, cada satélite usa sus propulsores eléctricos para subir desde su órbita baja de liberación hasta su altitud de trabajo, un proceso que dura semanas.</p>
<p>Esos primeros días los satélites están más bajos, más juntos y orientados de modo que sus superficies planas reflejan mucha luz solar. Esa combinación hace que el tren sea brillante y llamativo. A medida que suben, se separan y pasan a su orientación operativa, la fila se alarga, se abren huecos y se vuelven mucho más débiles.</p>
<h2>Cuánto dura un tren</h2>
<ul>
<li><b>Primeros 1-3 días:</b> fila compacta y brillante; la vista más impresionante.</li>
<li><b>Hasta una o dos semanas aproximadamente:</b> la fila se dispersa en una cadena suelta de puntos más débiles.</li>
<li><b>Después:</b> los satélites están repartidos por su plano orbital y solo se ven de uno en uno, si es que se ven.</li>
</ul>
<p>La visibilidad exacta depende del lanzamiento, la órbita, la estación del año y tu latitud, así que toma estas cifras como orientación.</p>
<h2>Cómo ver un tren de Starlink esta noche</h2>
<ol class="checks">
<li><b>Comprueba si ha habido un lanzamiento reciente.</b> SpaceX lanza lotes de Starlink con frecuencia; un lanzamiento en los últimos días es tu mejor oportunidad.</li>
<li><b>Consigue una predicción para ese lote.</b> Los satélites nuevos necesitan elementos orbitales recientes; las primeras predicciones usan datos preliminares que se afinan en los primeros días.</li>
<li><b>Mira durante el crepúsculo.</b> Los trenes se ven en las horas posteriores al atardecer o anteriores al amanecer, cuando están iluminados y tú estás a oscuras.</li>
<li><b>Mira a lo largo de la trayectoria prevista</b> unos minutos antes y no dejes de mirar: un tren puede tardar varios minutos en pasar por completo.</li>
<li><b>Atento a cuando se apagan.</b> Los satélites de cabeza pueden ir desapareciendo uno a uno en la sombra de la Tierra.</li>
</ol>
<h2>Predicciones para lanzamientos nuevos</h2>
<p>Justo después de un lanzamiento, puede que el catálogo oficial aún no tenga elementos orbitales separados para cada satélite. CelesTrak publica datos suplementarios de los lanzamientos recientes, incluidos elementos facilitados por el operador, para cubrir ese hueco. Las predicciones mejoran a medida que los objetos se rastrean e identifican, así que vuelve a comprobarlas cerca de la hora de observación. Como los satélites maniobran mientras elevan su órbita, los elementos antiguos dejan de ser precisos enseguida.</p>
<h2>En un mapa</h2>
<p>En un mapa de satélites en vivo, un lote nuevo aparece como un grupo de puntos muy juntos sobre la misma traza terrestre que se va estirando a lo largo de ella. En OrbitGrid, el grupo Starlink del mapa en vivo muestra cómo se va llenando la constelación, y al tocar un satélite ves su altitud actual, así que puedes saber si sigue bajo y subiendo o si ya está en su capa operativa. También se muestra la antigüedad de los datos, algo importante en lanzamientos recientes.</p>
<h2>¿Es un ovni?</h2>
<p>Los trenes de Starlink han provocado muchos avisos de ovnis porque una fila de luces en movimiento no es algo habitual. Las señales son siempre las mismas: luces fijas, sin ruido, velocidad constante, separación regular y la misma trayectoria, y a menudo se apagan cerca del mismo punto del cielo cuando cada satélite entra en la sombra de la Tierra.</p>""",
    faq=[("¿Por qué los satélites Starlink parecen un tren?", "Se liberan juntos desde un mismo cohete y al principio siguen casi la misma órbita, así que pasan uno detrás de otro por la misma trayectoria."),
         ("¿Cuánto tiempo después de un lanzamiento puedo ver el tren?", "Brilla más en los primeros uno a tres días y suele dispersarse y apagarse en una o dos semanas."),
         ("¿Puedo ver trenes de Starlink todas las noches?", "No. Solo después de lanzamientos recientes, y solo cuando el lote pasa sobre tu zona durante el crepúsculo."),
         ("¿Son peligrosos los trenes de Starlink?", "No. Son satélites normales elevando su órbita. No suponen ningún riesgo para las personas en tierra.")],
    related=["starlink", "see-satellites-tonight", "satellite-pass-prediction", "tle-and-sgp4"],
))

PAGES.append(dict(
    key="leo-meo-geo", kind="k2", lang="es", path="/es/guias/orbitas-leo-meo-geo/",
    title="LEO, MEO y GEO: los tipos de órbita de satélites explicados",
    desc="LEO, MEO y GEO explicadas: altitudes, periodos orbitales, velocidades, retardo de señal y usos típicos, más las órbitas heliosíncronas, polares y elípticas.",
    h1="LEO, MEO y GEO: los principales tipos de órbita",
    intro="Los satélites se clasifican por la altura a la que vuelan, y la altitud lo decide casi todo: cuánto dura una órbita, a qué velocidad va el satélite, cuánta Tierra ve y cuánto tardan las señales.",
    facts=[],
    shot="4_dashboard",
    body="""<h2>Las tres regiones principales</h2>
<div class="table-scroll"><table>
<tr><th></th><th>LEO</th><th>MEO</th><th>GEO</th></tr>
<tr><td>Altitud</td><td>unos 160-2000 km</td><td>unos 2000-35 786 km</td><td>35 786 km</td></tr>
<tr><td>Periodo</td><td>unos 88-127 min</td><td>unas 2-24 h (GPS unas 12 h)</td><td>un día sideral (23 h 56 min)</td></tr>
<tr><td>Velocidad</td><td>unos 7-7,8 km/s</td><td>unos 3,9 km/s en GPS</td><td>unos 3,07 km/s</td></tr>
<tr><td>Ejemplos</td><td>ISS, Starlink, Hubble, observación de la Tierra</td><td>GPS, Galileo, GLONASS</td><td>televisión, GOES, Meteosat</td></tr>
</table></div>
<h2>Órbita terrestre baja (LEO)</h2>
<p>La mayoría de los satélites activos están en LEO. Estar cerca de la Tierra da imágenes nítidas, poco retardo de señal y lanzamientos más baratos. Las desventajas: cada satélite ve solo una zona pequeña y pasa por encima en minutos, así que una cobertura continua exige muchos satélites; por eso las constelaciones de banda ancha se cuentan por cientos o miles. Por debajo de unos 500-600 km, el rozamiento atmosférico hace caer los satélites inactivos en pocos años; más arriba, la basura puede quedarse décadas o siglos.</p>
<h3>Órbitas LEO especiales</h3>
<ul>
<li><b>Órbitas polares</b> (inclinación cercana a 90°): cruzan ambos polos, así que el satélite acaba viendo todo el planeta. Iridium y OneWeb usan órbitas casi polares.</li>
<li><b>Órbitas heliosíncronas</b> (unos 96°-99°, retrógradas): están inclinadas de modo que el plano orbital gira alrededor de un grado al día, al ritmo del Sol. El satélite pasa por cada lugar a la misma hora solar local, ideal para tomar imágenes. Las usan Landsat, Sentinel-2 y los satélites meteorológicos de la NOAA.</li>
<li><b>Órbitas de inclinación media</b>, como los 51,6° de la ISS o las capas de 53° de Starlink: concentran el tiempo sobre las latitudes medias, las más pobladas.</li>
</ul>
<h2>Órbita terrestre media (MEO)</h2>
<p>La MEO es el hogar de las constelaciones de navegación. El GPS vuela a unos 20 200 km con un periodo de unas 12 horas; cada satélite ve una gran parte de la Tierra, así que una constelación de unos 24-30 satélites cubre el planeta. Esta región incluye los cinturones de radiación de Van Allen, que los diseñadores deben tener en cuenta. Algunos sistemas de banda ancha también usan la MEO, a unos 8000 km, como término medio entre LEO y GEO.</p>
<h2>Órbita geoestacionaria (GEO)</h2>
<p>A 35 786 km sobre el ecuador, un satélite que se mueve hacia el este completa una órbita por día sideral y se queda sobre el mismo punto del suelo. Las antenas pueden ser fijas, y tres satélites pueden cubrir casi toda la Tierra salvo las regiones polares. El inconveniente es la distancia: una señal que sube y vuelve a bajar tarda alrededor de un cuarto de segundo, algo que se nota en las conversaciones. Las órbitas geosíncronas con cierta inclinación dibujan un ocho en el cielo en lugar de quedarse quietas.</p>
<h2>Otras órbitas</h2>
<ul>
<li><b>Órbitas muy elípticas</b>, como la Molniya (inclinación de unos 63,4°, periodo de unas 12 horas): pasan la mayor parte del tiempo muy por encima de un hemisferio, útiles para latitudes altas.</li>
<li><b>Puntos de Lagrange</b>, como el L2 Sol-Tierra, donde trabaja el telescopio espacial James Webb: no son órbitas terrestres en absoluto.</li>
</ul>
<h2>El retardo de señal de un vistazo</h2>
<p>La luz recorre unos 300 000 km por segundo. Un trayecto vertical de subida y bajada a LEO añade solo unos milisegundos; a GEO, unos 240 ms para el recorrido tierra-satélite-tierra. La latencia real suma además el enrutamiento y el procesamiento.</p>
<h2>Ver la diferencia en un mapa</h2>
<p>En un mapa en vivo, los satélites LEO corren con trazas terrestres onduladas, los MEO avanzan despacio y los GEO se quedan quietos. OrbitGrid se centra en el intenso tráfico LEO, incluidos Starlink, OneWeb, Iridium, la ISS y los satélites de observación de la Tierra, y también muestra los GPS. Usa la calculadora de órbitas gratuita de esta web para ver cómo cambian el periodo y la velocidad con la altitud.</p>""",
    faq=[("¿A qué altitud está la órbita terrestre baja?", "Aproximadamente entre 160 km y unos 2000 km. La mayoría de los satélites activos, incluidos la ISS y Starlink, están en LEO."),
         ("¿El GPS está en LEO o en MEO?", "En MEO. Los satélites GPS orbitan a unos 20 200 km con un periodo de unas 12 horas."),
         ("¿Por qué no se mueven los satélites geoestacionarios?", "A 35 786 km sobre el ecuador, su órbita dura un día sideral, lo mismo que tarda la Tierra en girar, así que permanecen sobre un mismo punto."),
         ("¿Qué órbita tiene menos latencia?", "La LEO, porque el satélite está más cerca. La GEO añade alrededor de un cuarto de segundo en un recorrido tierra-satélite-tierra.")],
    related=["gps", "turksat-gokturk", "ground-track-vs-footprint", "starlink"],
))

PAGES.append(dict(
    key="tle-and-sgp4", kind="k2", lang="es", path="/es/guias/que-es-tle-sgp4/",
    title="¿Qué es un TLE? Elementos de dos líneas y SGP4 explicados",
    desc="Qué es un TLE (conjunto de elementos de dos líneas), qué significa cada campo, cómo SGP4 lo convierte en posiciones y qué precisión tienen esos cálculos.",
    h1="¿Qué es un TLE? Elementos de dos líneas y SGP4",
    intro="Casi todos los rastreadores de satélites, desde webs sencillas hasta herramientas profesionales, parten de los mismos datos: un conjunto de elementos de dos líneas (TLE) y el modelo SGP4, que lo convierte en una posición en cualquier momento.",
    facts=[],
    shot="4_dashboard",
    body="""<h2>Un TLE en una frase</h2>
<p>Un conjunto de elementos de dos líneas es un registro de texto compacto, normalmente dos líneas de 69 caracteres, a menudo con una línea de nombre encima, que describe la órbita de un satélite en un momento concreto llamado <b>época</b>. El formato viene de la era de las tarjetas perforadas y todavía hoy lo distribuye la Fuerza Espacial de EE. UU. a través de Space-Track, y CelesTrak lo redistribuye.</p>
<h2>Qué contiene</h2>
<div class="table-scroll"><table>
<tr><th>Campo</th><th>Significado</th></tr>
<tr><td>Número de catálogo</td><td>El ID NORAD del objeto, p. ej. 25544 para la ISS</td></tr>
<tr><td>Designador internacional</td><td>Año de lanzamiento, número de lanzamiento y pieza</td></tr>
<tr><td>Época</td><td>El momento al que se refieren los elementos (año y día fraccionario)</td></tr>
<tr><td>Inclinación</td><td>Inclinación de la órbita respecto al ecuador, en grados</td></tr>
<tr><td>RAAN</td><td>Ascensión recta del nodo ascendente: dónde cruza la órbita el ecuador en dirección norte</td></tr>
<tr><td>Excentricidad</td><td>Lo elíptica que es la órbita (0 = circular)</td></tr>
<tr><td>Argumento del perigeo</td><td>En qué punto de la órbita está el punto más bajo</td></tr>
<tr><td>Anomalía media</td><td>Dónde está el satélite a lo largo de la órbita en la época</td></tr>
<tr><td>Movimiento medio</td><td>Vueltas por día, unas 15,5 en la ISS</td></tr>
<tr><td>B* (término de rozamiento)</td><td>Cuánto afecta el rozamiento atmosférico al objeto</td></tr>
<tr><td>Suma de control</td><td>Un último dígito por línea para detectar errores de transmisión</td></tr>
</table></div>
<p>Son <b>elementos medios</b>: valores promediados ajustados a un modelo concreto, no una instantánea. Por eso un TLE debe usarse con el modelo para el que se creó.</p>
<h2>Qué hace SGP4</h2>
<p>SGP4 (Simplified General Perturbations 4) es el modelo orbital que corresponde a los TLE. Con un TLE y una hora, calcula la posición y la velocidad del satélite teniendo en cuenta los principales efectos que alteran una órbita de Kepler simple: el achatamiento de la Tierra, el rozamiento atmosférico y, mediante su extensión para espacio profundo (SDP4), el Sol y la Luna en órbitas con periodos de más de unos 225 minutos. Se documentó en 1980 en el Spacetrack Report No. 3, y Vallado y sus colegas publicaron una versión de referencia actualizada en 2006.</p>
<p>SGP4 da coordenadas en un sistema de referencia llamado TEME, que los rastreadores convierten en latitud, longitud y altitud, o en acimut y elevación para un observador.</p>
<h2>¿Qué precisión tiene?</h2>
<ul>
<li><b>Cerca de la época:</b> los errores en objetos LEO típicos suelen rondar el kilómetro.</li>
<li><b>Con el tiempo:</b> los errores crecen, a menudo unos pocos kilómetros al día, más rápido en satélites bajos afectados por el rozamiento y durante periodos de alta actividad solar.</li>
<li><b>Maniobras:</b> si un satélite enciende sus propulsores después de la época, el TLE simplemente queda desfasado hasta que se publican elementos nuevos.</li>
</ul>
<p>Para predecir pasos a simple vista, un TLE de unos pocos días suele bastar; para trabajos de precisión, usa los datos más recientes disponibles.</p>
<h2>Más allá del formato clásico</h2>
<p>El número de catálogo de cinco cifras llega como máximo a 99 999, y el catálogo se está acercando a ese límite. Por eso CelesTrak y Space-Track también publican los mismos datos de "perturbaciones generales" en el formato CCSDS Orbit Mean-Elements Message (OMM), como XML, JSON o CSV, que admite números de catálogo mayores. Los valores siguen alimentando SGP4 de la misma forma.</p>
<h2>Cómo lo usan los rastreadores</h2>
<p>Un mapa en vivo descarga los elementos actuales, ejecuta SGP4 para cada satélite muchas veces por segundo y dibuja el resultado. OrbitGrid funciona exactamente así: usa datos de CelesTrak, recalcula las posiciones con SGP4 en cada fotograma y muestra la fuente y la antigüedad de los datos de cada satélite, junto con una nota sobre los límites de precisión de SGP4. Toca un satélite para ver los elementos orbitales descritos arriba.</p>""",
    faq=[("¿Qué significa TLE?", "Two-line element set, conjunto de elementos de dos líneas: dos líneas de texto que describen la órbita de un satélite en una época dada y que se usan con el modelo SGP4."),
         ("¿Dónde puedo conseguir TLE?", "CelesTrak los publica gratis, junto con el formato OMM. La fuente original es la Fuerza Espacial de EE. UU., a través de Space-Track."),
         ("¿Cada cuánto se actualizan los TLE?", "Muchos objetos reciben elementos nuevos aproximadamente a diario o varias veces por semana; los satélites que maniobran, como la ISS, pueden actualizarse más a menudo."),
         ("¿Puedo usar TLE con otro modelo orbital?", "No de forma fiable. Los TLE son elementos medios ajustados a SGP4, así que otros modelos dan peores resultados.")],
    related=["satellite-pass-prediction", "ground-track-vs-footprint", "space-debris", "best-satellite-tracker-apps"],
))

PAGES.append(dict(
    key="satellite-pass-prediction", kind="k2", lang="es", path="/es/guias/prediccion-de-pasos-de-satelites/",
    title="Predicción de pasos de satélites: cómo funciona y cómo leerla",
    desc="Cómo funcionan las predicciones de pasos de satélites: salida y puesta, acimut, elevación máxima, distancia y visibilidad, por qué cambian y cómo aprovecharlas.",
    h1="Predicciones de pasos de satélites explicadas",
    intro="Una predicción de pasos te dice cuándo un satélite saldrá sobre tu horizonte, dónde estará más alto y cuándo se pondrá. Leerla bien es la diferencia entre ver la ISS y mirar a la zona equivocada del cielo.",
    facts=[],
    shot="5_timeline",
    body="""<h2>Qué es un paso</h2>
<p>Un paso es el periodo durante el que un satélite está por encima de tu horizonte local. En un satélite de órbita baja dura desde unos minutos hasta unos 10-15 minutos, según su altitud y lo cerca que pase de ti su traza terrestre. Los satélites más altos permanecen más tiempo; los GPS pueden estar sobre el horizonte durante horas.</p>
<h2>Las cifras de una predicción</h2>
<ul>
<li><b>Hora de salida (AOS):</b> cuándo el satélite supera el horizonte o una máscara de elevación elegida.</li>
<li><b>Elevación máxima:</b> el ángulo más alto sobre el horizonte durante el paso, de 0° (horizonte) a 90° (justo encima). Cuanto más alta, mejor.</li>
<li><b>Acimut:</b> la dirección de la brújula, medida en sentido horario desde el norte (90° este, 180° sur, 270° oeste), en la salida, el punto más alto y la puesta.</li>
<li><b>Hora de puesta (LOS):</b> cuándo baja por debajo del horizonte o de la máscara.</li>
<li><b>Distancia:</b> la distancia en línea recta entre tú y el satélite. Es mínima en la elevación máxima.</li>
</ul>
<h2>Pasos visibles frente a pasos de radio</h2>
<p>Un satélite puede estar sobre tu horizonte sin ser visible. Para verlo a simple vista deben cumplirse tres condiciones a la vez:</p>
<ol class="checks">
<li><b>El satélite está sobre tu horizonte</b>, idealmente bastante por encima de 10-20° para superar edificios y bruma.</li>
<li><b>El satélite está iluminado</b>, no en la sombra de la Tierra.</li>
<li><b>Tu cielo está oscuro</b>, aproximadamente con el Sol varios grados por debajo del horizonte.</li>
</ol>
<p>Los usuarios de radio solo necesitan la primera condición; por eso los pasos de radio se producen de día y de noche, mientras que los visibles se concentran al anochecer y al amanecer.</p>
<h2>Cómo se calculan las predicciones</h2>
<p>El rastreador toma los elementos orbitales más recientes del satélite, propaga su órbita con SGP4 a lo largo del intervalo y en cada paso convierte la posición en elevación y acimut vistos desde tus coordenadas. Busca los momentos en que el satélite cruza el horizonte o la máscara y el punto más alto y, para los pasos visibles, comprueba la sombra de la Tierra y la altura del Sol en tu ubicación.</p>
<h2>Por qué cambian las predicciones</h2>
<ul>
<li><b>Datos antiguos:</b> el error crece con la antigüedad de los elementos orbitales, así que un paso previsto con una semana de antelación puede desplazarse de segundos a minutos. Actualiza cerca de la hora.</li>
<li><b>Maniobras:</b> la ISS y otras estaciones se reelevan o esquivan basura; un nuevo encendido cambia los pasos futuros.</li>
<li><b>Rozamiento:</b> con actividad solar intensa la alta atmósfera se expande y los satélites bajos frenan más rápido de lo previsto.</li>
<li><b>Tu ubicación:</b> incluso unas decenas de kilómetros pueden cambiar de forma notable la elevación y el horario en los pasos altos.</li>
</ul>
<h2>Consejos para usar las predicciones</h2>
<ol class="checks">
<li><b>Prefiere los pasos altos</b>: por encima de unos 40° el satélite brilla más, está más cerca y es más fácil de encontrar.</li>
<li><b>Sal con antelación</b>: el satélite sale débil cerca del horizonte y gana brillo hacia el punto más alto.</li>
<li><b>Ten claros los puntos cardinales</b> antes de que empiece el paso.</li>
<li><b>Comprueba la zona horaria</b>: muchas herramientas muestran UTC por defecto.</li>
</ol>
<h2>Predicciones en OrbitGrid</h2>
<p>OrbitGrid Pro incluye la predicción de pasos visibles para un observador en tierra, con la dirección, la elevación y la distancia de cada paso. Como muestra la antigüedad de los datos de CelesTrak de cada satélite, puedes saber lo reciente que es una predicción, y las horas se pueden mostrar en UTC, hora de Turquía o la zona horaria de tu dispositivo. Para preguntas a escala de región, como "cuántos satélites han cruzado hoy esta provincia", su análisis por cuadrícula es la mejor herramienta.</p>""",
    faq=[("¿Qué significa elevación máxima en una predicción de pasos?", "El ángulo más alto que alcanza el satélite sobre tu horizonte durante el paso. 90° es justo encima; por debajo de unos 10° suele quedar tapado por obstáculos."),
         ("¿Por qué no veo un satélite durante un paso previsto?", "Puede que esté en la sombra de la Tierra, que tu cielo esté demasiado claro o que el paso sea demasiado bajo. Los pasos de radio incluyen momentos en que el satélite no es visible."),
         ("¿Con cuánta antelación son fiables las predicciones?", "Para observar a simple vista, unos días antes suele bastar; actualiza cerca de la hora, sobre todo para la ISS."),
         ("¿Qué es una máscara de elevación?", "Una elevación mínima, por ejemplo 10°, por debajo de la cual la herramienta ignora el satélite porque el terreno o los edificios suelen taparlo.")],
    related=["see-satellites-tonight", "tle-and-sgp4", "iss", "ground-track-vs-footprint"],
))

PAGES.append(dict(
    key="ground-track-vs-footprint", kind="k2", lang="es", path="/es/guias/traza-terrestre-y-huella/",
    title="Traza terrestre y huella: términos de los mapas de satélites",
    desc="Traza terrestre, huella y franja de barrido: qué significa cada término, por qué la traza se desplaza al oeste y cómo crece la huella con la altitud.",
    h1="Traza terrestre, huella y franja de barrido",
    intro="Los mapas de satélites dibujan líneas y círculos fáciles de malinterpretar. La traza terrestre muestra dónde está el satélite justo encima, la huella muestra desde dónde está sobre el horizonte y la franja de barrido muestra lo que un instrumento ve realmente.",
    facts=[],
    shot="1_live",
    body="""<h2>Traza terrestre</h2>
<p>La traza terrestre es el camino que dibuja sobre la superficie de la Tierra el punto situado justo debajo del satélite, llamado punto subsatélite. En un mapa plano, una órbita circular suele aparecer como una onda parecida a una sinusoide entre las latitudes iguales a su inclinación: hasta 51,6° norte y sur para la ISS, cerca de los polos para los satélites polares.</p>
<h3>Por qué la traza se desplaza al oeste</h3>
<p>Mientras el satélite completa una órbita, la Tierra gira debajo unos 0,25° de longitud por minuto. Para la ISS, con una órbita de unos 92-93 minutos, la siguiente traza cruza el ecuador unos 23° más al oeste. A lo largo de un día las trazas tejen una malla que cubre todas las longitudes entre sus límites de latitud.</p>
<h3>Trazas que se repiten</h3>
<p>Algunas órbitas están diseñadas para que las trazas se repitan exactamente. Landsat 8 y 9 se repiten cada 16 días; los satélites GPS, que dan dos vueltas por día sideral, recorren casi la misma traza cada día. Los satélites geoestacionarios tienen una traza terrestre que es solo un punto sobre el ecuador.</p>
<h2>Huella (círculo de visibilidad)</h2>
<p>La huella es la zona del suelo desde la que el satélite está por encima del horizonte, o por encima de una elevación mínima elegida. Es aproximadamente un círculo centrado en el punto subsatélite, y su tamaño depende de la altitud.</p>
<div class="table-scroll"><table>
<tr><th>Satélite</th><th>Altitud</th><th>Radio de la huella a 0° de elevación</th><th>a 10° de elevación</th></tr>
<tr><td>ISS</td><td>unos 420 km</td><td>unos 2250 km</td><td>unos 1400 km</td></tr>
<tr><td>Starlink (típico)</td><td>unos 550 km</td><td>unos 2550 km</td><td>unos 1700 km</td></tr>
<tr><td>Iridium</td><td>unos 780 km</td><td>unos 3000 km</td><td>unos 2100 km</td></tr>
<tr><td>GEO</td><td>35 786 km</td><td>unos 9000 km (cerca del 42 % de la Tierra)</td><td>algo menor</td></tr>
</table></div>
<p>Son valores aproximados para una Tierra esférica. Un sistema de comunicaciones usa su propia elevación mínima (los terminales Starlink, por ejemplo, funcionan bien por encima de cierto ángulo), así que su huella práctica es menor que el círculo del horizonte.</p>
<h2>Franja de barrido</h2>
<p>Un instrumento de imagen o de radar solo ve una franja a lo largo de la traza terrestre llamada franja de barrido (swath). Es mucho más estrecha que la huella: unos 185 km en Landsat, unos 290 km en Sentinel-2 y solo de unos pocos a decenas de kilómetros en las cámaras de muy alta resolución. Un satélite puede estar sobre tu horizonte sin poder fotografiarte.</p>
<h2>¿Cuál responde a tu pregunta?</h2>
<ul>
<li><b>"¿Está justo encima ahora?"</b> Usa la traza terrestre y el punto subsatélite.</li>
<li><b>"¿Puedo verlo o contactar con él?"</b> Usa la huella con una máscara de elevación, o una predicción de pasos.</li>
<li><b>"¿Fotografiará mi zona?"</b> Usa la franja de barrido y el plan de adquisiciones del operador.</li>
<li><b>"¿Cada cuánto cruza mi región?"</b> Usa un análisis por región basado en la traza terrestre.</li>
</ul>
<h2>En el mapa de OrbitGrid</h2>
<p>Toca un satélite en OrbitGrid para dibujar su traza terrestre junto con su altitud, velocidad y elementos orbitales. El análisis por región y cuadrícula trabaja a partir del punto subsatélite: registra qué satélite entra y sale de cada celda de la zona elegida, con precisión de milisegundos, una forma precisa y basada en la traza de medir cada cuánto se sobrevuela una región.</p>""",
    faq=[("¿Qué es la traza terrestre de un satélite?", "El camino sobre la superficie de la Tierra justo debajo del satélite. Muestra dónde está el satélite justo encima en cada momento."),
         ("¿Por qué la traza terrestre se desplaza al oeste en cada órbita?", "La Tierra gira hacia el este bajo la órbita, unos 23° de longitud durante una órbita de la ISS, así que cada nueva traza empieza más al oeste."),
         ("¿Qué tamaño tiene la huella de la ISS?", "Unos 2250 km de radio hasta el horizonte, o unos 1400 km si exiges al menos 10° de elevación."),
         ("¿La huella es lo mismo que lo que ve el satélite?", "No. Los instrumentos de imagen solo ven una franja estrecha, a menudo de 100-300 km de ancho o menos.")],
    related=["satellite-coverage-heatmap", "leo-meo-geo", "satellite-pass-prediction", "landsat"],
))

PAGES.append(dict(
    key="satellite-coverage-heatmap", kind="k2", lang="es", path="/es/guias/mapa-de-calor-de-cobertura-satelital/",
    title="Mapa de calor de cobertura satelital: pasos por región",
    desc="Cómo analizar los pasos de satélites sobre un país, una provincia o una zona con una cuadrícula: celdas de igual área, pasos, satélites únicos y huecos.",
    h1="Mapas de calor de cobertura satelital: analizar los pasos sobre una región",
    intro="Un mapa en vivo muestra dónde están los satélites ahora mismo. Un mapa de calor de cobertura responde a otra pregunta: a lo largo de horas o días, ¿cada cuánto cruzan los satélites cada parte de una región y dónde están los huecos?",
    facts=[],
    shot="2_heatmap",
    body="""<h2>Por qué analizar por región</h2>
<p>Preguntas como "¿cuántos satélites Starlink han cruzado hoy esta provincia?", "¿cuándo se sobrevuela menos esta zona?" o "¿una constelación polar cubre mejor el norte que el sur?" no se pueden responder mirando un mapa. Hay que dividir la zona en partes, propagar cada satélite a lo largo del intervalo y registrar cuándo está cada uno sobre cada parte.</p>
<h2>Paso 1: elige la región</h2>
<ul>
<li><b>Un país</b>, para una visión general nacional.</li>
<li><b>Provincias o estados</b>, para comparar zonas administrativas. Las 81 provincias de Turquía son un ejemplo típico.</li>
<li><b>Una zona dibujada</b>, para una finca, una ciudad, una costa o un campo de pruebas.</li>
</ul>
<h2>Paso 2: elige la cuadrícula</h2>
<p>Hay dos formas habituales de dividir una región en celdas:</p>
<ul>
<li><b>Celdas de igual área</b>, de un tamaño fijo en km. Todas las celdas cubren la misma superficie, así que los recuentos se pueden comparar directamente. Las cuadrículas simples de latitud/longitud no tienen esta propiedad, porque los grados de longitud se estrechan hacia los polos.</li>
<li><b>Filas × columnas</b>, que divide el rectángulo que contiene la zona en un número fijo de celdas. Es rápido y cómodo para zonas pequeñas o regulares.</li>
</ul>
<p>Las celdas pequeñas dan más detalle, pero exigen más cálculo y dan resultados más irregulares en periodos cortos; las grandes suavizan los datos.</p>
<h2>Paso 3: elige las métricas</h2>
<div class="table-scroll"><table>
<tr><th>Métrica</th><th>Qué te dice</th></tr>
<tr><td>Pasos</td><td>Cuántas veces entró algún satélite en la celda</td></tr>
<tr><td>Satélites únicos</td><td>Cuántos satélites distintos la cruzaron</td></tr>
<tr><td>Tiempo ocupado</td><td>Cuánto tiempo hubo al menos un satélite sobre la celda</td></tr>
<tr><td>Hueco más largo</td><td>El periodo más largo sin ningún satélite encima</td></tr>
</table></div>
<h2>Cómo leer el mapa de calor</h2>
<p>Los patrones siguen la mecánica orbital. Los satélites pasan más tiempo cerca de la latitud que coincide con su inclinación, porque ahí es donde su traza terrestre da la vuelta. Por eso una capa de Starlink de 53° produce una franja más intensa cerca de los 50°-53° de latitud que cerca del ecuador, mientras que las constelaciones casi polares como Iridium y OneWeb se vuelven más densas hacia los polos. En intervalos cortos también verás rayas a lo largo de trazas concretas; se suavizan en periodos más largos a medida que las trazas se desplazan al oeste en cada órbita.</p>
<h2>En vivo frente a acumulado</h2>
<p>Un mapa de calor de <b>actividad en vivo</b> muestra qué celdas están ocupadas en el momento actual de una reproducción, útil para entender cómo barre el terreno una constelación. Un mapa de calor <b>acumulado</b> suma todo a lo largo del intervalo completo, que es lo que necesitas para comparaciones e informes.</p>
<h2>Cómo lo hace OrbitGrid</h2>
<p>El análisis por cuadrícula es para lo que se creó esta app. Seleccionas Turquía, cualquiera de sus 81 provincias, otro país o una zona dibujada, eliges celdas de igual área en km o una cuadrícula de filas × columnas, y la app registra qué satélite entra y sale de cada celda, con precisión de milisegundos. Muestra mapas de calor en vivo y acumulados de pasos, satélites únicos o duración con reproducción, además de resultados por provincia, huecos de cobertura y comparaciones de constelaciones y regiones. Los resultados se pueden exportar como CSV, JSON, GeoJSON, GPX, mapa en PNG o informe en PDF. La selección de región y cuadrícula y la reproducción son gratis; los análisis y las exportaciones requieren la suscripción Pro.</p>
<h2>Límites que conviene tener en cuenta</h2>
<p>Este tipo de análisis se basa en que el punto subsatélite cruce una celda, calculado con SGP4 a partir de elementos orbitales públicos. No equivale a la cobertura de radio ni a la capacidad de tomar imágenes, que dependen de las antenas, las máscaras de elevación y las franjas de barrido de los instrumentos, y la precisión disminuye en intervalos largos a medida que los datos envejecen.</p>""",
    faq=[("¿Qué es un mapa de calor de cobertura satelital?", "Un mapa de una región dividida en celdas, coloreadas según la frecuencia o la duración con que los satélites pasaron sobre cada celda durante un intervalo."),
         ("¿Por qué usar celdas de igual área?", "Para que todas cubran la misma superficie y los recuentos se puedan comparar de forma justa, a diferencia de las cuadrículas de latitud/longitud, cuyas celdas se estrechan hacia los polos."),
         ("¿Por qué unas latitudes tienen más tráfico que otras?", "Los satélites se entretienen cerca de la latitud que coincide con su inclinación, donde su traza da la vuelta, así que esas franjas reciben más pasos."),
         ("¿Un paso significa que el satélite puede dar servicio a esa zona?", "No necesariamente. Un paso significa que estuvo encima; el servicio o las imágenes dependen de las antenas, los límites de elevación y los sensores.")],
    related=["ground-track-vs-footprint", "starlink", "oneweb", "turksat-gokturk"],
))

PAGES.append(dict(
    key="space-debris", kind="k2", lang="es", path="/es/guias/basura-espacial/",
    title="Basura espacial: cuánta chatarra hay en órbita y por qué importa",
    desc="Qué es la basura espacial, cuántos objetos se rastrean, las colisiones y pruebas que más fragmentos crearon, el síndrome de Kessler y cómo se está reduciendo.",
    h1="Basura espacial: las órbitas abarrotadas sobre nosotros",
    intro="Junto a los satélites en funcionamiento, la órbita terrestre alberga naves inactivas, etapas de cohete usadas y millones de fragmentos. Casi todo es demasiado pequeño para verse, pero a velocidad orbital incluso una pieza pequeña puede destruir un satélite.",
    facts=[],
    shot="1_live",
    body="""<h2>Qué se considera basura espacial</h2>
<p>La basura espacial es cualquier objeto artificial en órbita que ya no cumple ninguna función: satélites inactivos, etapas superiores de cohetes, piezas liberadas durante las misiones y fragmentos de explosiones y colisiones. Incluso las escamas de pintura y las partículas de los motores de combustible sólido cuentan.</p>
<h2>Cuánta hay ahí arriba</h2>
<p>Las redes de vigilancia rastrean decenas de miles de objetos, en general los de más de unos 5-10 cm en órbita baja. Solo una minoría son satélites en funcionamiento. Los modelos estadísticos de la ESA estiman muchos más que no se pueden rastrear uno a uno:</p>
<ul>
<li><b>Decenas de miles</b> de objetos de más de 10 cm.</li>
<li><b>Alrededor de un millón</b> de piezas de entre 1 y 10 cm.</li>
<li><b>Más de cien millones</b> de piezas de entre 1 mm y 1 cm.</li>
</ul>
<p>Son estimaciones de modelos y se revisan con regularidad; el informe anual Space Environment Report de la ESA da las cifras actuales.</p>
<h2>Por qué las piezas pequeñas son peligrosas</h2>
<p>En órbita terrestre baja, los objetos se mueven a unos 7-8 km/s, y dos objetos pueden encontrarse a velocidades combinadas de más de 10 km/s. A esas velocidades, un fragmento de 1 cm lleva una energía comparable a la de un pequeño explosivo, y un objeto de 10 cm puede romper un satélite. Los blindajes protegen los módulos tripulados de las partículas más pequeñas; los objetos rastreados más grandes hay que esquivarlos.</p>
<h2>Los sucesos que más fragmentos crearon</h2>
<div class="table-scroll"><table>
<tr><th>Año</th><th>Suceso</th></tr>
<tr><td>2007</td><td>Una prueba antisatélite china destruyó el satélite meteorológico Fengyun-1C y creó miles de fragmentos rastreables.</td></tr>
<tr><td>2009</td><td>La primera colisión accidental entre dos satélites intactos: Iridium 33 y el inactivo Cosmos 2251.</td></tr>
<tr><td>2021</td><td>Una prueba antisatélite rusa destruyó el Kosmos 1408 y obligó a la tripulación de la ISS a refugiarse.</td></tr>
</table></div>
<p>Las etapas de cohete que explotan por restos de combustible o baterías también han sido una fuente importante a lo largo de las décadas.</p>
<h2>El síndrome de Kessler</h2>
<p>En 1978, los científicos de la NASA Donald Kessler y Burton Cour-Palais describieron un escenario en el que la densidad de objetos llega a ser tan alta que las colisiones crean fragmentos que provocan nuevas colisiones, una cascada que podría hacer peligrosas algunas órbitas durante generaciones. Se debate si esto ya está ocurriendo y dónde, pero la idea guía las normas de mitigación actuales.</p>
<h2>Cómo se gestiona la basura</h2>
<ol class="checks">
<li><b>Rastreo y avisos:</b> los operadores reciben alertas de aproximación y mueven los satélites cuando el riesgo de colisión es demasiado alto. La ISS realiza maniobras para esquivar basura de vez en cuando, y las grandes constelaciones maniobran de forma autónoma con mucha frecuencia.</li>
<li><b>Desorbitado al final de la vida útil:</b> las directrices pedían durante mucho tiempo la retirada en un plazo de 25 años; la FCC de EE. UU. exige ahora que los satélites LEO que autoriza se desorbiten en los cinco años siguientes al fin de la misión, y la ESA promueve un enfoque de "Basura Cero" (Zero Debris).</li>
<li><b>Pasivación:</b> vaciar el combustible y descargar las baterías para que las etapas no exploten.</li>
<li><b>Órbitas bajas:</b> por debajo de unos 500-600 km, el rozamiento elimina los objetos en pocos años, una de las razones por las que las constelaciones de banda ancha vuelan bajo.</li>
<li><b>Retirada activa:</b> se están desarrollando y probando misiones para capturar y desorbitar basura de gran tamaño.</li>
</ol>
<h2>Ver la basura en un mapa</h2>
<p>Catálogos públicos como CelesTrak incluyen grupos de basura y de cuerpos de cohete además de los satélites activos, y los rastreadores calculan sus posiciones con SGP4 igual que las de los satélites en funcionamiento. OrbitGrid se centra en grupos activos como Starlink, OneWeb, Iridium, GPS, la ISS y los satélites meteorológicos y de observación de la Tierra; la misma mecánica orbital, incluidas las trazas terrestres y el horario de los pasos, se aplica a la basura.</p>""",
    faq=[("¿Cuántos fragmentos de basura espacial hay?", "Se rastrean decenas de miles; los modelos de la ESA estiman alrededor de un millón de piezas de más de 1 cm y más de cien millones de más de 1 mm."),
         ("¿Puede la basura espacial caer sobre las personas?", "A veces los objetos grandes sobreviven a la reentrada, pero casi toda la basura se desintegra y el riesgo para cualquier persona es extremadamente pequeño."),
         ("¿Qué es el síndrome de Kessler?", "Una cascada en la que las colisiones crean basura que provoca más colisiones, lo que podría dejar algunas órbitas inutilizables durante mucho tiempo."),
         ("¿La ISS esquiva la basura?", "Sí. Realiza maniobras de evasión cuando la aproximación prevista de un objeto rastreado es demasiado cercana.")],
    related=["tle-and-sgp4", "leo-meo-geo", "iridium", "starlink"],
))

PAGES.append(dict(
    key="best-satellite-tracker-apps", kind="k2", lang="es", path="/es/guias/mejores-apps-rastreador-de-satelites/",
    title="Mejores apps para rastrear satélites: cómo elegir la tuya",
    desc="Cómo elegir una app de rastreo de satélites: mapas web, apps de vista del cielo, predictores de pasos y análisis según datos, precisión y plataforma.",
    h1="Cómo elegir una app para rastrear satélites",
    intro="Los rastreadores de satélites van desde un simple mapa del mundo en el navegador hasta software de análisis profesional. El mejor depende de si quieres mirar al cielo, seguir satélites en un mapa o analizar la cobertura sobre una región.",
    facts=[],
    shot="4_dashboard",
    body="""<h2>Cuatro tipos de rastreador</h2>
<div class="table-scroll"><table>
<tr><th>Tipo</th><th>Ideal para</th><th>Puntos fuertes típicos</th><th>Límites típicos</th></tr>
<tr><td>Mapas web</td><td>Ver rápido dónde está un satélite</td><td>Sin instalar nada, en cualquier dispositivo</td><td>Menos herramientas, depende de la conexión</td></tr>
<tr><td>Apps de vista del cielo</td><td>Ver satélites a simple vista</td><td>Apuntas el móvil al cielo, realidad aumentada, alertas</td><td>Centradas en la visibilidad, menos en mapas y datos</td></tr>
<tr><td>Predictores de pasos</td><td>Planificar observaciones o contactos de radio</td><td>Horas precisas de salida, culminación y puesta, acimut, elevación</td><td>Poco contexto más allá del paso</td></tr>
<tr><td>Herramientas de análisis</td><td>Cobertura y estadísticas sobre una región</td><td>Cuadrículas, mapas de calor, comparaciones, exportaciones</td><td>Más que aprender, funciones avanzadas a menudo de pago</td></tr>
</table></div>
<p>Muchas apps combinan varios tipos, así que fíjate en lo que cada una hace mejor más que en su etiqueta.</p>
<h2>Qué comprobar antes de elegir</h2>
<ol class="checks">
<li><b>Fuente y antigüedad de los datos.</b> Los buenos rastreadores indican de dónde vienen los datos orbitales (CelesTrak o Space-Track) y su antigüedad. Los datos desfasados empeoran en silencio todas las predicciones.</li>
<li><b>Modelo orbital.</b> Los datos basados en TLE deben propagarse con SGP4. Las herramientas que indican sus límites de precisión están siendo honestas contigo.</li>
<li><b>Qué satélites incluye.</b> Algunas apps solo muestran objetos brillantes visibles a simple vista; otras incluyen constelaciones completas como Starlink, OneWeb, Iridium y GPS.</li>
<li><b>Predicciones para observadores.</b> Para observar, necesitas dirección, elevación y distancia para tu ubicación exacta, a ser posible teniendo en cuenta la visibilidad (satélite iluminado y cielo oscuro).</li>
<li><b>Zonas horarias.</b> Comprueba si las horas están en UTC o en hora local.</li>
<li><b>Uso sin conexión y batería.</b> Dibujar miles de satélites puede exigir mucho a los móviles antiguos.</li>
<li><b>Exportación.</b> Si necesitas resultados para un informe, un SIG o una hoja de cálculo, busca salida en CSV, GeoJSON o PDF.</li>
<li><b>Plataforma y precio.</b> Comprueba si funciona en tu dispositivo y qué es gratis y qué de pago.</li>
<li><b>Privacidad.</b> Un rastreador rara vez necesita una cuenta; la ubicación para predecir pasos a menudo se puede introducir a mano.</li>
</ol>
<h2>Qué tipo encaja con cada persona</h2>
<ul>
<li><b>Aficionados ocasionales</b> que quieren ver la ISS: una app de vista del cielo o un predictor de pasos con alertas.</li>
<li><b>Astrofotógrafos</b>: horas de paso precisas, elevación y dirección, además de indicaciones de brillo.</li>
<li><b>Radioaficionados</b>: predicciones de pasos que incluyan los diurnos, con acimut y elevación para orientar la antena.</li>
<li><b>Estudiantes y profesores</b>: un mapa en vivo con elementos orbitales y trazas terrestres para explicar la mecánica orbital.</li>
<li><b>Analistas, investigadores y planificadores</b>: análisis por región y cuadrícula, huecos de cobertura, comparación de constelaciones y exportaciones.</li>
</ul>
<h2>Dónde encaja nuestra app</h2>
<p>OrbitGrid: Satellite Tracker es una app para Android a medio camino entre un mapa en vivo y una herramienta de análisis. Las funciones gratuitas incluyen un mapa en vivo de miles de satélites de órbita baja (Starlink, OneWeb, Iridium, GPS, la ISS y satélites meteorológicos y de observación de la Tierra) recalculados con SGP4 en cada fotograma, detalles de cada satélite con traza terrestre, altitud, velocidad, elementos orbitales y antigüedad de los datos, selección de región y cuadrícula, y reproducción. La suscripción Pro (semanal o anual) añade análisis de pasos sobre países, las 81 provincias de Turquía o zonas dibujadas, mapas de calor y resultados por provincia, panel, línea de tiempo y huecos de cobertura, comparación de constelaciones y regiones, predicción de pasos visibles para un observador, análisis guardados y exportación a CSV, JSON, GeoJSON, GPX, PNG y PDF. Los datos vienen de CelesTrak con su fuente y antigüedad visibles, no hace falta cuenta y la app está disponible en inglés y turco. No hay versión para iPhone.</p>
<h2>Un enfoque práctico</h2>
<p>Mucha gente usa dos herramientas: una app de vista del cielo o de pasos para observar y un mapa o herramienta de análisis para entender qué hay ahí arriba. Elijas lo que elijas, comprueba la antigüedad de los datos antes de fiarte de una predicción.</p>""",
    faq=[("¿Cuál es el rastreador de satélites más preciso?", "La precisión depende sobre todo de lo recientes que sean los datos orbitales y de usar bien SGP4, no del aspecto de la app. Prefiere herramientas que muestren la antigüedad de los datos."),
         ("¿Necesito una app de pago para ver la ISS?", "No. Basta con una predicción de pasos gratuita para tu ubicación. Las herramientas de pago añaden análisis, alertas o exportaciones."),
         ("¿OrbitGrid está disponible para iPhone?", "No. OrbitGrid está disponible para Android en Google Play. Las guías y la calculadora de órbitas de esta web funcionan en cualquier dispositivo."),
         ("¿Qué es un rastreador de vista del cielo?", "Una app que usa los sensores del móvil para mostrar los satélites sobre el cielo real mientras apuntas el teléfono hacia arriba.")],
    related=["satellite-pass-prediction", "satellite-coverage-heatmap", "tle-and-sgp4", "see-satellites-tonight"],
))
