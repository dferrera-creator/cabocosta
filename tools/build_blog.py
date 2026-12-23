"""Builds the bilingual blog in docs/blog/.

Add a post to POSTS (newest first), put its photo in docs/blog/, then run from the repo root:
    python3 tools/build_blog.py
The three cards on the homepage (docs/index.html, section #blog) are edited by hand.
"""
import json
from html import escape
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "docs" / "blog"
SITE = "https://dferrera-creator.github.io/cabocosta/blog/"

POSTS = [
    {
        "slug": "whale-season-los-cabos",
        "img": "sea-between-villas.jpg",
        "date": "2026-12-23",
        "en": {
            "title": "When to see whales in Los Cabos",
            "desc": "The season runs from mid-December to mid-April. Here’s how to plan around it.",
            "caption": "The sea from between the villas at Cabo Costa",
            "body": """
<p>Whale season in Los Cabos generally runs from mid-December to mid-April. If whales are the reason for your trip, aim for January to March, when sightings are usually most frequent.</p>
<h2>What you’ll see</h2>
<p>Humpbacks are the whales visitors see most often. They travel here for the winter, and some give birth in these waters. Other species pass through, but they are harder to predict.</p>
<h2>Where tours leave from</h2>
<p>Most trips start at the Cabo San Lucas marina, about 10 minutes by car from Cabo Costa. Before you pay, ask the operator three things:</p>
<ul><li>Is the boat authorized for whale watching?</li><li>How many people will be on board?</li><li>What happens if the sea is too rough to go out?</li></ul>
<h2>Planning your days</h2>
<p>Book the tour for early in your stay. If the weather cancels it, you’ll still have days left to try again. Take a light jacket, sunscreen and a hat, since it can feel cool on the water in winter.</p>
<p>No operator can promise a whale. If one does, choose another.</p>""",
        },
        "es": {
            "title": "Cuándo ver ballenas en Los Cabos",
            "desc": "La temporada va de mediados de diciembre a mediados de abril. Así puedes planear tu viaje.",
            "caption": "El mar entre las villas de Cabo Costa",
            "body": """
<p>La temporada de ballenas en Los Cabos va, por lo general, de mediados de diciembre a mediados de abril. Si las ballenas son el motivo de tu viaje, elige entre enero y marzo, cuando suele haber más avistamientos.</p>
<h2>Qué vas a ver</h2>
<p>La ballena jorobada es la que más ven los visitantes. Llega a pasar el invierno y algunas tienen aquí a sus crías. También pasan otras especies, pero es más difícil predecirlas.</p>
<h2>De dónde salen los tours</h2>
<p>La mayoría sale de la marina de Cabo San Lucas, a unos 10 minutos en auto de Cabo Costa. Antes de pagar, haz tres preguntas:</p>
<ul><li>¿La embarcación está autorizada para el avistamiento de ballenas?</li><li>¿Cuántas personas irán a bordo?</li><li>¿Qué pasa si el mar no permite salir?</li></ul>
<h2>Cómo organizar tus días</h2>
<p>Reserva el tour para los primeros días de tu estancia. Si el clima lo cancela, aún tendrás tiempo de intentarlo otra vez. Lleva una chamarra ligera, bloqueador y gorra, porque en invierno puede refrescar en el mar.</p>
<p>Nadie puede garantizarte una ballena. Si un operador lo hace, busca otro.</p>""",
        },
        "sources": [
            ("Royal Caribbean", "https://www.royalcaribbean.com/guides/whale-watching-in-cabo-san-lucas-baja-peninsula-mexico"),
            ("Mexico News Daily", "https://mexiconewsdaily.com/travel/whale-watching-in-los-cabos-everything-you-need-to-know"),
            ("Visit Los Cabos", "https://www.visitloscabos.travel/blog/post/whale-migration-season-begins-in-los-cabos/"),
        ],
    },
    {
        "slug": "where-to-swim-los-cabos",
        "img": "long-pool.jpg",
        "date": "2026-12-23",
        "en": {
            "title": "Where to swim in Los Cabos",
            "desc": "Some beaches are calm and some are dangerous. Know which is which before you go.",
            "caption": "The infinity pool at Cabo Costa",
            "body": """
<p>Not every beach in Los Cabos is safe for swimming. Beaches facing the Sea of Cortez are generally the calmer choice. Those on the Pacific side can have violent waves and strong currents, even when the water looks quiet.</p>
<h2>Good places to start</h2>
<ul><li><b>Médano Beach</b> sits along the bay in Cabo San Lucas, about 5 minutes by car from Cabo Costa. It’s the easiest beach to reach.</li><li><b>Santa María and Chileno</b> are coves on the road toward San José del Cabo, popular for snorkeling.</li><li><b>Palmilla</b> is a sheltered beach closer to San José del Cabo.</li></ul>
<h2>Look, but stay out of the water</h2>
<p><b>Divorce Beach</b>, on the Pacific side near El Arco, is known for rip currents and waves that break hard on the shore. Enjoy the view from well up the sand.</p>
<h2>Check the flag every time</h2>
<p>Conditions change from day to day, so look for the flag when you arrive. Yellow means take care. With a red flag, stay out of the water. Black means the beach is closed. A white flag can warn of jellyfish. If you’re unsure, ask the lifeguard.</p>
<p>If the sea isn’t right that day, there’s always the pool.</p>""",
        },
        "es": {
            "title": "Dónde nadar en Los Cabos",
            "desc": "Hay playas tranquilas y playas peligrosas. Conoce la diferencia antes de ir.",
            "caption": "La alberca infinita de Cabo Costa",
            "body": """
<p>No todas las playas de Los Cabos son seguras para nadar. Las que dan al Mar de Cortés suelen ser más tranquilas. Las del lado del Pacífico pueden tener olas violentas y corrientes fuertes, aunque el agua parezca en calma.</p>
<h2>Buenas opciones para empezar</h2>
<ul><li><b>El Médano</b> está en la bahía de Cabo San Lucas, a unos 5 minutos en auto de Cabo Costa. Es la playa más fácil de visitar.</li><li><b>Santa María y Chileno</b> son caletas camino a San José del Cabo, populares para esnorquelear.</li><li><b>Palmilla</b> es una playa protegida, más cerca de San José del Cabo.</li></ul>
<h2>Para ver, no para nadar</h2>
<p>La <b>Playa del Divorcio</b>, del lado del Pacífico y cerca de El Arco, es conocida por sus corrientes de retorno y por olas que rompen con fuerza en la orilla. Disfruta la vista lejos del agua.</p>
<h2>Revisa siempre la bandera</h2>
<p>Las condiciones cambian de un día a otro, así que busca la bandera al llegar. Amarilla significa precaución. Con bandera roja, no entres al agua. Negra indica que la playa está cerrada. Una blanca puede avisar de medusas. Si tienes dudas, pregunta al salvavidas.</p>
<p>Y si ese día el mar no se presta, siempre está la alberca.</p>""",
        },
        "sources": [
            ("The Cabo Sun: dangerous beaches", "https://thecabosun.com/the-5-most-dangerous-beaches-in-los-cabos-and-how-to-still-enjoy-them-safely/"),
            ("The Cabo Sun: beach flags", "https://thecabosun.com/los-cabos-authorities-remind-tourists-to-follow-beach-flags-amid-dangerous-swells/"),
            ("Cabo Adventures", "https://www.cabo-adventures.com/en/blog/can-you-swim-in-cabo"),
        ],
    },
    {
        "slug": "compare-direct-booking",
        "img": "arches.jpg",
        "date": "2026-12-23",
        "en": {
            "title": "How to compare a direct booking with a platform",
            "desc": "Five things to check before you pay, wherever you book.",
            "caption": "The arches at Cabo Costa",
            "body": """
<p>The same home can appear on several websites. The nightly rate alone won’t tell you which booking is better, so compare these five things.</p>
<h2>1. The final total</h2>
<p>Use the same dates and number of guests on each site, and go as far as the last page before payment. Compare the total with cleaning, taxes and any service fee included.</p>
<h2>2. The cancellation terms</h2>
<p>Check the last day you can cancel, how much you get back and how long the refund takes. A lower price with no refund may not be the better deal.</p>
<h2>3. Who answers you</h2>
<p>When you book direct, you talk to the team that runs the property. With a platform, some changes and refunds go through its support team. Think about which you’d prefer if your flight is delayed.</p>
<h2>4. How you pay</h2>
<p>Pay on a secure page (the address starts with https) and get a written confirmation. Be careful with anyone who asks you to leave the booking page and send money another way.</p>
<h2>5. What’s included</h2>
<p>Look for parking, pool access, early check-in and extra guests. Small differences add up over a week.</p>
<p>A platform may suit you better if you value its own guarantees or points. If you’d rather deal with the people looking after your stay, book direct.</p>""",
        },
        "es": {
            "title": "Cómo comparar una reserva directa con una plataforma",
            "desc": "Cinco cosas que revisar antes de pagar, reserves donde reserves.",
            "caption": "Los arcos de Cabo Costa",
            "body": """
<p>La misma propiedad puede aparecer en varios sitios. La tarifa por noche no basta para saber qué reserva te conviene, así que compara estas cinco cosas.</p>
<h2>1. El total final</h2>
<p>Usa las mismas fechas y el mismo número de huéspedes en cada sitio, y llega hasta la última página antes del pago. Compara el total con limpieza, impuestos y cualquier cargo por servicio.</p>
<h2>2. Las condiciones de cancelación</h2>
<p>Revisa hasta qué día puedes cancelar, cuánto te devuelven y cuánto tarda el reembolso. Un precio más bajo sin reembolso puede no ser la mejor opción.</p>
<h2>3. Quién te responde</h2>
<p>Si reservas directo, hablas con el equipo que opera la propiedad. En una plataforma, algunos cambios y reembolsos pasan por su equipo de soporte. Piensa qué preferirías si tu vuelo se retrasa.</p>
<h2>4. Cómo pagas</h2>
<p>Paga en una página segura (la dirección empieza con https) y pide una confirmación por escrito. Desconfía de quien te pida salir de la página de reserva y enviar dinero por otro medio.</p>
<h2>5. Qué incluye</h2>
<p>Busca estacionamiento, acceso a la alberca, llegada anticipada y huéspedes adicionales. Las diferencias pequeñas suman en una semana.</p>
<p>Una plataforma puede convenirte si valoras sus garantías o sus puntos. Si prefieres tratar con quienes cuidan tu estancia, reserva directo.</p>""",
        },
        "sources": [],
    },
]

T = {
    "en": {"home": "Home", "stays": "Stays", "blog": "Blog", "h1": "Plan your trip to Cabo", "lead": "Practical guides to Los Cabos from the team at Cabo Costa.",
           "cta_h": "Stay at Cabo Costa", "cta_p": "Choose your dates and see what’s available.", "cta": "Check availability", "more": "More guides", "src": "Sources", "all": "All guides", "foot": "Managed by"},
    "es": {"home": "Inicio", "stays": "Estancias", "blog": "Blog", "h1": "Planea tu viaje a Cabo", "lead": "Guías prácticas de Los Cabos, del equipo de Cabo Costa.",
           "cta_h": "Hospédate en Cabo Costa", "cta_p": "Elige tus fechas y mira qué hay disponible.", "cta": "Ver disponibilidad", "more": "Más guías", "src": "Fuentes", "all": "Todas las guías", "foot": "Administrado por"},
}
MONTHS = {"en": "January February March April May June July August September October November December".split(),
          "es": "enero febrero marzo abril mayo junio julio agosto septiembre octubre noviembre diciembre".split()}


def date(d, l):
    y, m, day = d.split("-")
    name = MONTHS[l][int(m) - 1]
    return f"{name} {int(day)}, {y}" if l == "en" else f"{int(day)} de {name} de {y}"


def both(f):
    """One block per language; blog.css shows the active one."""
    return "".join(f'<div class="l" lang="{l}">{f(l)}</div>' for l in ("en", "es"))


def spans(k):
    return "".join(f'<span class="l" lang="{l}">{T[l][k]}</span>' for l in ("en", "es"))


def cards(posts, tag):
    return '<div class="cards">' + "".join(
        f'<article><a href="{p["slug"]}.html"><img src="{p["img"]}" alt="" width="1400" height="933" loading="lazy">'
        + both(lambda l: f'<{tag}>{p[l]["title"]}</{tag}><p>{p[l]["desc"]}</p>') + "</a></article>" for p in posts) + "</div>"


def page(name, titles, descs, img, main, ld=None):
    url = SITE + ("" if name == "index.html" else name)
    ldj = f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>' if ld else ""
    html = f"""<!DOCTYPE html>
<html lang="en" data-title-en="{escape(titles['en'])}" data-title-es="{escape(titles['es'])}">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(titles['en'])}</title>
<meta name="description" content="{escape(descs['en'])}">
<meta property="og:title" content="{escape(titles['en'])}">
<meta property="og:description" content="{escape(descs['en'])}">
<meta property="og:image" content="{SITE}{img}">
<link rel="canonical" href="{url}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@400;500&family=Inter+Tight:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="blog.css">
<script src="blog.js"></script>
{ldj}
</head>
<body>
<header><div class="wrap">
<a class="logo" href="../" data-home>Cabo Costa</a>
<nav aria-label="Main"><a href="../#stays" data-home>{spans('stays')}</a><a href="./">Blog</a></nav>
<button type="button" id="lang"><span class="l" lang="en">Español</span><span class="l" lang="es">English</span></button>
</div></header>
<main>
{main}
<aside class="cta"><div class="wrap">{both(lambda l: f"<h2>{T[l]['cta_h']}</h2><p>{T[l]['cta_p']}</p>")}<a class="btn" href="../#hero-section" data-home>{spans('cta')}</a></div></aside>
</main>
<footer><div class="wrap">Cabo Costa. {spans('foot')} <a href="https://delmarboutique.com">Del Mar Boutique</a></div></footer>
</body>
</html>
"""
    (OUT / name).write_text(html, encoding="utf-8")


def main():
    page("index.html", {l: f"{T[l]['h1']} | Cabo Costa" for l in T}, {l: T[l]["lead"] for l in T}, POSTS[0]["img"],
         '<div class="wrap index">' + both(lambda l: f"<h1>{T[l]['h1']}</h1><p class='lead'>{T[l]['lead']}</p>") + cards(POSTS, "h2") + "</div>")
    for p in POSTS:
        src = ""
        if p["sources"]:
            links = ", ".join(f'<a href="{u}" rel="noopener">{escape(n)}</a>' for n, u in p["sources"])
            src = f'<p class="src">{spans("src")}: {links}</p>'
        art = ('<article class="post wrap">'
               + both(lambda l: f'<h1>{p[l]["title"]}</h1><p class="lead">{p[l]["desc"]}</p><p class="date">{date(p["date"], l)}</p>')
               + f'<figure><img src="{p["img"]}" alt="" width="1400" height="933"><figcaption>{both(lambda l: p[l]["caption"])}</figcaption></figure>'
               + both(lambda l: p[l]["body"]) + src + "</article>"
               + f'<section class="wrap more">{both(lambda l: "<h2>" + T[l]["more"] + "</h2>")}{cards([q for q in POSTS if q is not p], "h3")}</section>')
        page(p["slug"] + ".html", {l: p[l]["title"] + " | Cabo Costa" for l in T}, {l: p[l]["desc"] for l in T}, p["img"], art,
             {"@context": "https://schema.org", "@type": "BlogPosting", "headline": p["en"]["title"], "description": p["en"]["desc"],
              "datePublished": p["date"], "image": SITE + p["img"], "author": {"@type": "Organization", "name": "Cabo Costa"}})


if __name__ == "__main__":
    main()
