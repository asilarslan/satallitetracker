# Textos de interfaz en español para satallitetracker.com — web de OrbitGrid: Satellite Tracker (Android, com.asilarslan.orbitgrid).
# Datos solo de la ficha real de Play / pantallas de la app. Sin valoraciones, descargas ni citas inventadas.

HOME = dict(
    name="Español", locale="es_ES",
    hubs=dict(k1="/es/satelites/", k2="/es/guias/", t1="/es/calculadora-de-orbitas/", t2="/es/lista-para-ver-satelites/"),
    title="Rastreador de satélites: mapa en vivo, ISS y Starlink | OrbitGrid",
    desc=("Sigue la ISS, Starlink, GPS y miles de satélites en vivo en un mapa con datos orbitales reales de CelesTrak "
          "y mira cuándo pasan sobre tu zona. App gratis para Android y calculadora de órbitas."),
    nav=dict(k1="Satélites", k2="Guías", t1="Calculadora de órbitas", get="Descargar la app"),
    eyebrow="Rastreador de satélites para Android",
    h1="Sigue los satélites en vivo. Ve cada paso sobre tu zona.",
    sub=("OrbitGrid muestra miles de satélites de órbita baja en un mapa en vivo, desde la ISS hasta Starlink, GPS y los "
         "satélites meteorológicos, calculados con el modelo SGP4 a partir de datos reales de CelesTrak. Después calcula "
         "cuándo y con qué frecuencia pasan sobre cualquier país, provincia o zona que dibujes."),
    compat="Gratis en Google Play · Suscripción OrbitGrid Pro para análisis y exportaciones · App disponible en inglés y turco",
    shots_lead="Pantallas reales de la app",
    shots_alt=["Mapa de satélites en vivo con miles de satélites", "Mapa de calor acumulado de pasos sobre la cuadrícula de una región",
               "Resultados de pasos por ciudad o provincia", "Panel de análisis", "Línea de tiempo de actividad"],
    feat_h2="Qué hace OrbitGrid",
    features=[("Mapa de satélites en vivo", "Starlink, OneWeb, Iridium, GPS, la ISS, satélites meteorológicos y de observación de la Tierra, recalculados con SGP4 en cada fotograma."),
              ("Detalles del satélite", "Toca un satélite para ver su traza terrestre, altitud, velocidad, elementos orbitales y la antigüedad de sus datos."),
              ("Análisis por región y cuadrícula", "Elige un país o una provincia, o dibuja una zona, y divídela en celdas de igual área en km o en una cuadrícula de filas × columnas."),
              ("Horario de los pasos", "Qué satélite entra y sale de cada celda, con precisión de milisegundos, en el intervalo que elijas."),
              ("Mapas de calor y reproducción", "Mapas de calor en vivo o acumulados de pasos, satélites únicos o duración; reproduce, rebobina y avanza paso a paso."),
              ("Pasos para observadores", "Predicción de pasos visibles para un punto en tierra: dirección, elevación y distancia."),
              ("Análisis", "Panel, lista de pasos, mapa de calor temporal, línea de tiempo, comparación de constelaciones y huecos de cobertura."),
              ("Exportación", "CSV, JSON, GeoJSON, GPX, mapa en PNG e informe en PDF, en la zona horaria que elijas."),
              ("Datos honestos", "Datos orbitales de CelesTrak con su fuente y antigüedad siempre visibles; se explican los límites de SGP4.")],
    free_h2="Gratis y Pro",
    free=[("Gratis", "Mapa de satélites en vivo, detalles de cada satélite, selección de región y cuadrícula, reproducción."),
          ("OrbitGrid Pro", "Análisis de pasos, análisis guardados, predicción de pasos para observadores, comparación de regiones y todas las exportaciones. Suscripción semanal o anual; el precio actual se muestra en la app.")],
    k1_h2="Satélites populares para seguir", k1_lead="Qué son, a qué altura vuelan y cómo verlos.",
    k2_h2="Guías para rastrear satélites",
    tools_h2="Herramientas gratis",
    t1_h2="Calculadora de órbitas", t1_p="Introduce una altitud y obtén el periodo orbital, la velocidad y las órbitas por día, como las de la ISS o Starlink.", t1_btn="Calcular una órbita",
    t2_h2="¿Puedes verlo esta noche?", t2_p="Una lista rápida para ver satélites a simple vista.", t2_btn="Abrir la lista",
    faq_h2="Preguntas frecuentes",
    faq=[("¿De dónde obtiene OrbitGrid los datos de los satélites?", "De los conjuntos públicos de elementos orbitales de CelesTrak. La app siempre muestra la fuente de los datos y su antigüedad."),
         ("¿Qué precisión tienen las posiciones?", "Las posiciones se calculan con el modelo estándar SGP4. La precisión depende de lo recientes que sean los datos orbitales; el error crece con datos más antiguos, y la app te lo indica."),
         ("¿Puedo seguir la ISS y Starlink?", "Sí. El mapa en vivo incluye la Estación Espacial Internacional, Starlink, OneWeb, Iridium, GPS, satélites meteorológicos y de observación de la Tierra, y más."),
         ("¿OrbitGrid es gratis?", "El mapa en vivo, los detalles de los satélites, la selección de región y la reproducción son gratis. Los análisis de pasos, las predicciones para observadores, la comparación de regiones y las exportaciones requieren OrbitGrid Pro (semanal o anual)."),
         ("¿Hay versión para iPhone?", "OrbitGrid está disponible en Google Play para Android. La calculadora de órbitas y las guías de esta web funcionan en cualquier dispositivo."),
         ("¿Necesito una cuenta?", "No. Solo hace falta una cuenta para funciones opcionales.")],
    cta_h2="Descubre qué vuela sobre ti",
    cta_p="Satélites en vivo, datos orbitales reales y cada paso sobre tu zona.",
    footer_app="App", footer_k1="Satélites", footer_more="Guías", footer_legal="Legal",
    privacy="Política de privacidad", copyright="OrbitGrid: Satellite Tracker",
    sticky="Sigue satélites en vivo",
    home="Inicio", related="Sigue explorando", updated="Actualizado",
    inline_cta="¿Quieres verlo en vivo? OrbitGrid lo muestra en el mapa con datos orbitales reales y predice los pasos sobre tu zona.",
    back="Volver al inicio",
    facts="De un vistazo",
    t1=dict(
        title="Calculadora de órbitas: periodo y velocidad según la altitud",
        desc="Calculadora de órbitas gratis: introduce la altitud de un satélite y obtén su periodo orbital, velocidad y órbitas por día. Ejemplos: ISS, Starlink, GPS y GEO.",
        h1="Calculadora de órbitas: periodo y velocidad a partir de la altitud",
        intro="En una órbita circular, la altitud basta para saber cuánto dura una vuelta y a qué velocidad se mueve el satélite. Prueba los ejemplos o introduce tu propio valor.",
        alt="Altitud sobre la Tierra (km)", btn="Calcular", period="Periodo orbital", speed="Velocidad orbital", perday="Órbitas por día",
        presets=[("ISS", 420), ("Starlink", 550), ("Hubble", 530), ("Iridium", 780), ("GPS", 20200), ("Geoestacionaria", 35786)],
        minutes="min", hours="h", kms="km/s", kmh="km/h",
        body="""<h2>Cómo funciona el cálculo</h2>
<p>En una órbita circular, el periodo sigue la tercera ley de Kepler: <b>T = 2π √(a³ / μ)</b>, donde <i>a</i> es el radio de la órbita (el radio medio de la Tierra, 6371 km, más la altitud) y <i>μ</i> es el parámetro gravitacional de la Tierra, 398 600 km³/s². La velocidad es <b>v = √(μ / a)</b>.</p>
<h2>Qué significan los números</h2>
<ul>
<li><b>Órbita terrestre baja (unos 160–2000 km):</b> aproximadamente 90–127 minutos por vuelta, a unos 7–8 km/s. Aquí están la ISS y Starlink.</li>
<li><b>Órbita terrestre media:</b> los satélites de navegación como los GPS, a unos 20 200 km, tardan unas 12 horas.</li>
<li><b>Órbita geoestacionaria (35 786 km):</b> una vuelta por día sideral, así que el satélite parece fijo en el cielo.</li>
</ul>
<p>Las órbitas reales son ligeramente elípticas y se desplazan por el achatamiento de la Tierra y el rozamiento atmosférico; por eso rastreadores como OrbitGrid usan elementos orbitales recientes y el modelo SGP4 en lugar de una sola fórmula.</p>""",
        faq=[("¿Cuánto tarda la ISS en dar la vuelta a la Tierra?", "A unos 420 km de altitud, aproximadamente 92–93 minutos, así que rodea la Tierra unas 15,5 veces al día."),
             ("¿Por qué los satélites bajos son más rápidos?", "La gravedad es más fuerte cerca de la Tierra, así que un satélite debe moverse más rápido para mantenerse en órbita: unos 7,7 km/s a 400 km frente a unos 3,1 km/s en órbita geoestacionaria."),
             ("¿El resultado es exacto?", "Supone una órbita perfectamente circular alrededor de una Tierra esférica. Los periodos reales varían ligeramente.")],
    ),
    t2=dict(
        title="Cómo ver satélites esta noche: lista de comprobación",
        desc="¿Puedes ver la ISS o Starlink esta noche? Lista rápida: hora del crepúsculo, oscuridad del cielo, tiempo, hacia dónde mirar y cuánto dura un paso.",
        h1="¿Puedes ver satélites esta noche? Lista de comprobación",
        intro="La mayoría de los satélites solo se ven a simple vista en condiciones concretas. Marca lo que se cumple en tu caso.",
        btn="Comprobar", result="Tus posibilidades", yes="Sí", no="No",
        levels=[(5, "Muchas posibilidades", "Busca un paso previsto y mira hacia arriba a la hora y en la dirección correctas."),
                (3, "Es posible", "Corrige los puntos de abajo para mejorar tus posibilidades."),
                (0, "Poco probable ahora", "Prueba otra noche o un lugar más oscuro.")],
        qs=[("twilight", "¿Estás entre 1 y 2 horas después del atardecer o antes del amanecer?", "Los satélites brillan con la luz solar que reflejan; se ven mejor cuando tú estás a oscuras pero ellos siguen iluminados por el Sol."),
            ("clear", "¿El cielo está mayormente despejado?", "Las nubes tapan los pasos; consulta el pronóstico."),
            ("dark", "¿Estás lejos de luces brillantes?", "Ponte de espaldas a las farolas y deja que tus ojos se adapten durante 10 minutos."),
            ("horizon", "¿Tienes el cielo despejado en la dirección prevista?", "Los pasos bajos sobre el horizonte se esconden fácilmente tras edificios y árboles."),
            ("time", "¿Sabes la hora y la dirección del paso para tu ubicación?", "Usa una predicción de pasos (OrbitGrid Pro da la dirección, elevación y distancia para un observador).")],
        body="""<h2>Cómo se ve un satélite</h2>
<p>Un punto de luz fijo que cruza el cielo con suavidad en pocos minutos, sin parpadear. Las luces que parpadean son aviones. La ISS es la más brillante; los satélites Starlink pueden verse como una fila de puntos poco después de un lanzamiento.</p>
<h2>Consejos</h2>
<ul>
<li>Unos prismáticos ayudan, pero no hacen falta para la ISS.</li>
<li>Un satélite puede apagarse en mitad del cielo al entrar en la sombra de la Tierra.</li>
<li>Los pasos suelen durar unos minutos de horizonte a horizonte.</li>
</ul>""",
        faq=[("¿Por qué solo puedo ver satélites después del atardecer o antes del amanecer?", "Necesitas un cielo oscuro mientras el satélite, a cientos de kilómetros de altura, sigue iluminado por el Sol. Eso ocurre durante el crepúsculo."),
             ("¿Cómo distingo un satélite de un avión?", "Los aviones parpadean y a menudo llevan luces rojas o verdes; los satélites son un punto fijo y silencioso que se mueve con suavidad."),
             ("¿Puedo ver Starlink todas las noches?", "Normalmente no. Los recién lanzados se ven mejor como un 'tren'; cuando llegan a su órbita operativa son mucho más débiles.")],
    ),
    disclaimer="Las posiciones y los pasos son predicciones basadas en datos orbitales públicos y el modelo SGP4; la precisión disminuye con datos más antiguos.",
    not_found=("Página no encontrada", "Esta página no existe. Prueba las guías de satélites o la calculadora de órbitas."),
)

HOME["hub"] = {
    "k1": ("Satélites para seguir: ISS, Starlink, Hubble, GPS y más",
           "Guías de los satélites más seguidos: la ISS, Starlink, Hubble, Tiangong, GPS, Iridium y satélites meteorológicos y de observación, con datos de su órbita.",
           "Satélites populares para seguir",
           "Qué hace cada satélite, a qué altura vuela y cómo verlo o seguirlo en vivo con datos orbitales reales."),
    "k2": ("Guías de rastreo de satélites: pasos, órbitas, TLE y Starlink",
           "Aprende a ver satélites esta noche, predecir pasos, leer datos TLE, distinguir LEO de GEO y entender los mapas de calor de cobertura y la basura espacial.",
           "Guías para rastrear satélites",
           "Explicaciones prácticas para ver satélites, predecir pasos y entender las órbitas y la cobertura."),
}
