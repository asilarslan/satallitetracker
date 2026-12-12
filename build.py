#!/usr/bin/env python3
"""Static site generator for satallitetracker.com (GitHub Pages) for the Android app OrbitGrid.

    python3 build.py         # build all pages from content/ and content/app.json
    python3 build.py --ping  # after deploying: tell IndexNow (Bing, Yandex, ...) about all URLs

Google Play: com.asilarslan.orbitgrid (no ratings shown).
content/home_<lang>.py = UI strings + tools, content/pages_<lang>.py = satellite (k1) / guide (k2) pages.
privacy policy lives at asilarslan.com/OrbitGrid/privacy.html (linked from Google Play) and not generated.
"""
import datetime
import hashlib
import html
import importlib
import json
import os
import re
import sys
import urllib.parse
import urllib.request

ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ROOT)

SITE = "https://satallitetracker.com"
PKG = "com.asilarslan.orbitgrid"
APP_NAME = "OrbitGrid: Satellite Tracker"
BRAND = "OrbitGrid Satellite Tracker"
PRIVACY = "https://asilarslan.com/OrbitGrid/privacy.html"
MIN_RATINGS = 10
INDEXNOW_KEY = "7b4e2a9d1c6f3e8a5b0d2c7f9e1a4b63"
TODAY = datetime.date.today().isoformat()
LANGS = ["en", "tr", "de", "es", "fr", "pt", "it", "ja"]
esc = html.escape


def mod(name, attr):
    try:
        return getattr(importlib.import_module(f"content.{name}"), attr)
    except ModuleNotFoundError:
        return None
    except SyntaxError as e:  # a language file still being written
        print(f"skip content.{name}: {e}", file=sys.stderr)
        return None


LANGS = [l for l in LANGS if mod(f"home_{l}", "HOME") and mod(f"pages_{l}", "PAGES") and (l == "en" or len(mod(f"pages_{l}", "PAGES")) == len(mod("pages_en", "PAGES")))]
HOME = {l: mod(f"home_{l}", "HOME") for l in LANGS}
PAGES = {l: mod(f"pages_{l}", "PAGES") for l in LANGS}
BY = {l: {p["key"]: p for p in PAGES[l]} for l in LANGS}
KINDS = ("k1", "k2")



def read(path):
    with open(os.path.join(ROOT, path), encoding="utf-8") as f:
        return f.read()


def write(path, text):
    full = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(full) or ".", exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        f.write(text)


def version(path):
    return hashlib.sha1(read(path).encode()).hexdigest()[:8]


def store_url(campaign, lang="en"):
    ref = urllib.parse.quote(f"utm_source=satallitetracker.com&utm_medium=web&utm_campaign={campaign}")
    return f"https://play.google.com/store/apps/details?id={PKG}&hl={lang}&referrer={ref}"


def badge(lang, campaign, h=54):
    return (f'<a class="badge" href="{store_url(campaign, lang)}" rel="noopener">'
            f'<img src="/assets/img/play-{lang}.png" alt="Get it on Google Play" height="{h}" style="height:{h}px;width:auto"></a>')


def app_link(campaign, cls, inner):
    return f'<a class="{cls}" href="{store_url(campaign)}" rel="noopener">{inner}</a>'


def home_path(lang):
    return "/" if lang == "en" else f"/{lang}/"


def hub(lang, kind):
    return HOME[lang]["hubs"][kind]


def slug(path):
    return path.strip("/").replace("/", "-") or "home"


def qr(text, cls="qr", size=84):
    return (f'<div class="{cls}"><img src="/assets/img/qr-play.svg" alt="QR code" width="{size}" height="{size}" '
            f'loading="lazy"><span>{esc(text)}</span></div>')


def pg(lang, key):
    return BY[lang].get(key) or BY["en"][key]


def sl(lang):  # screenshot language: the app UI exists in English and Turkish only
    return lang if lang in ("en", "tr") else "en"


def page_img(p):
    return f'{sl(p["lang"])}-{p.get("shot") or "1_live"}'


def ucards(lang, keys):
    out = []
    for k in keys:
        p = pg(lang, k)
        th = page_img(p)
        out.append(f'<a href="{p["path"]}"><img src="/assets/img/{th}.webp" alt="" width="56" height="56" loading="lazy">'
                   f'<span>{esc(p["h1"])}<span>{esc(p["desc"][:80].rsplit(" ", 1)[0])}…</span></span></a>')
    return f'<div class="ucards">{"".join(out)}</div>'


def of_kind(lang, kind):
    return [p["key"] for p in PAGES[lang] if p["kind"] == kind]


def header(lang, alts):
    t = HOME[lang]
    n = t["nav"]
    opts = "".join(f'<option value="{alts.get(l, home_path(l))}"{" selected" if l == lang else ""}>{HOME[l]["name"]}</option>'
                   for l in LANGS)
    return f"""<header class="top"><div class="wrap">
<a class="brand" href="{home_path(lang)}"><img src="/assets/img/icon-64.png" alt="" width="32" height="32">OrbitGrid</a>
<nav><a class="hide-sm" href="{hub(lang, 'k1')}">{n['k1']}</a>
<a class="hide-sm" href="{hub(lang, 'k2')}">{n['k2']}</a>
<a class="hide-sm" href="{hub(lang, 't1')}">{n['t1']}</a>
<select class="lang" aria-label="Language">{opts}</select>
{app_link('web-nav-' + lang, 'get', n['get'])}
</nav></div></header>"""


def footer(lang):
    t = HOME[lang]
    li = lambda keys: "".join(f'<li><a href="{pg(lang, k)["path"]}">{esc(pg(lang, k)["h1"])}</a></li>' for k in keys)
    langs = "".join(f'<li><a href="{home_path(l)}" hreflang="{l}">{HOME[l]["name"]}</a></li>' for l in LANGS)
    return f"""<footer><div class="wrap cols">
<div><div class="h">{t['footer_app']}</div><ul>
<li><a href="{store_url('web-footer-' + lang, lang)}" rel="noopener">Google Play</a></li>
<li><a href="{hub(lang, 't1')}">{esc(t['t1']['h1'])}</a></li>
<li><a href="{hub(lang, 't2')}">{esc(t['t2_h2'])}</a></li>
</ul>
<div class="h" style="margin-top:14px">Language</div><ul>{langs}</ul></div>
<div><div class="h">{t['footer_k1']}</div><ul>{li(of_kind(lang, 'k1'))}</ul></div>
<div><div class="h">{t['footer_more']}</div><ul>{li(of_kind(lang, 'k2'))}</ul></div>
<div><div class="h">{t['footer_legal']}</div><ul>
<li><a href="{PRIVACY}" rel="noopener">{t['privacy']}</a></li></ul>
<p style="margin-top:12px">© {datetime.date.today().year} {t['copyright']}</p>
<p style="margin-top:8px;max-width:260px;font-size:.82rem">{esc(t['disclaimer'])}</p></div>
</div></footer>"""


def sticky(lang, where):
    return f'<div class="sticky-cta">{app_link("web-sticky-" + where, "btn btn-primary", esc(HOME[lang]["sticky"]))}</div>'


def cta_band(lang, where, extra=""):
    t = HOME[lang]
    return f"""<section><div class="wrap"><div class="cta-band">
<h2>{esc(t['cta_h2'])}</h2><p>{esc(t['cta_p'])}</p>
<div class="ctas">{badge(lang, 'web-bottom-' + where)}{extra}</div>
</div></div></section>"""


def faq_html(title, rows):
    body = "".join(f"<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>" for q, a in rows)
    return f'<h2>{esc(title)}</h2><div class="faq">{body}</div>'


def faq_ld(rows):
    return {"@context": "https://schema.org", "@type": "FAQPage",
            "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in rows]}


def ld(obj):
    return f'<script type="application/ld+json">{json.dumps(obj, ensure_ascii=False).replace("</", "<\\/")}</script>'


def page(lang, title, desc, path, body, *, alternates=None, jsonld=(), preload="", scripts=(), og_type="website",
         robots="index, follow, max-image-preview:large", image=None):
    t = HOME[lang]
    url = SITE + path
    alt = ""
    if alternates and len(alternates) > 1:
        alt = "".join(f'<link rel="alternate" hreflang="{l}" href="{SITE}{p}">' for l, p in alternates.items())
        if "en" in alternates:
            alt += f'<link rel="alternate" hreflang="x-default" href="{SITE}{alternates["en"]}">'
    js = "".join(f'<script src="/assets/{s}?v={version("assets/" + s)}" defer></script>' for s in ("site.js", *scripts))
    img = image or f"{SITE}/assets/img/og.jpg"
    return f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{url}">
{alt}
<meta name="robots" content="{robots}">
<meta name="theme-color" content="#0b1736">
<meta property="og:type" content="{og_type}">
<meta property="og:site_name" content="{BRAND}">
<meta property="og:url" content="{url}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:image" content="{img}">
<meta property="og:locale" content="{t['locale']}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{esc(title)}">
<meta name="twitter:description" content="{esc(desc)}">
<meta name="twitter:image" content="{img}">
<link rel="icon" href="/assets/img/icon-32.png" sizes="32x32" type="image/png">
<link rel="apple-touch-icon" href="/assets/img/icon-180.png">
<link rel="manifest" href="/manifest.json">
{preload}
<style>{read('assets/site.css')}</style>
{''.join(ld(j) for j in jsonld)}
</head>
<body>
{body}
{js}
</body>
</html>
"""


def crumbs(lang, trail):
    t = HOME[lang]
    parts = [f'<a href="{home_path(lang)}">{t["home"]}</a>'] + [f'<a href="{p}">{esc(n)}</a>' if p else esc(n) for n, p in trail]
    items = [{"@type": "ListItem", "position": 1, "name": t["home"], "item": SITE + home_path(lang)}]
    items += [{"@type": "ListItem", "position": i, "name": n, **({"item": SITE + p} if p else {})}
              for i, (n, p) in enumerate(trail, 2)]
    return (f'<nav class="crumbs">{" › ".join(parts)}</nav>',
            {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": items})


def article_ld(lang, title, desc, path, image=None):
    return {"@context": "https://schema.org", "@type": "Article", "headline": title, "description": desc,
            "inLanguage": lang, "dateModified": TODAY, "mainEntityOfPage": SITE + path,
            "image": image or f"{SITE}/assets/img/og.jpg",
            "author": {"@type": "Organization", "name": BRAND, "url": SITE + "/"},
            "publisher": {"@type": "Organization", "name": BRAND,
                          "logo": {"@type": "ImageObject", "url": f"{SITE}/assets/img/icon-512.png"}}}


def app_ld(app, lang):
    return {"@context": "https://schema.org", "@type": "MobileApplication", "name": APP_NAME,
            "operatingSystem": "Android", "applicationCategory": "UtilitiesApplication", "inLanguage": ["en", "tr"],
            "url": SITE + home_path(lang), "downloadUrl": f"https://play.google.com/store/apps/details?id={PKG}",
            "installUrl": f"https://play.google.com/store/apps/details?id={PKG}",
            "image": f"{SITE}/assets/img/icon-512.png",
            "screenshot": [f"{SITE}/assets/img/{sl(lang)}-{n}.webp" for n in SHOTS],
            "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}}


QR_TXT = {"en": "Scan with your Android phone to open Google Play", "tr": "Android telefonunuzla tarayın, Google Play açılsın", "de": "Mit dem Android-Handy scannen, um Google Play zu öffnen", "es": "Escanea con tu Android para abrir Google Play", "fr": "Scannez avec votre Android pour ouvrir Google Play", "pt": "Escaneie com seu Android para abrir o Google Play", "it": "Inquadra con il tuo Android per aprire Google Play", "ja": "Androidスマホでスキャンして Google Play を開く"}
SHOTS = ["1_live", "2_heatmap", "3_cities", "4_dashboard", "5_timeline"]




def build_home(lang, app):
    t = HOME[lang]
    feats = "".join(f'<div class="card"><h3>{esc(a)}</h3><p>{esc(b)}</p></div>' for a, b in t["features"])
    shots = "".join(f'<img src="/assets/img/{sl(lang)}-{n}.webp" alt="{esc(a)}" width="540" height="960" loading="lazy">'
                    for n, a in zip(SHOTS, t["shots_alt"]))
    free = "".join(f'<div class="card"><h3>{esc(a)}</h3><p>{esc(b)}</p></div>' for a, b in t["free"])
    alts = {l: home_path(l) for l in LANGS}
    guides = of_kind(lang, "k2")
    body = f"""{header(lang, alts)}
<main>
<section class="hero" data-hero><div class="wrap">
<div>
<span class="eyebrow">🛰️ {esc(t['eyebrow'])}</span>
<h1>{esc(t['h1'])}</h1>
<p class="sub">{esc(t['sub'])}</p>
<div class="ctas">{badge(lang, 'web-hero-' + lang)}<a class="btn btn-ghost" href="{hub(lang, 't1')}">{esc(t['t1_btn'])}</a></div>
<p class="compat">{esc(t['compat'])}</p>
{qr(t.get('qr') or QR_TXT[lang])}
</div>
<div class="media"><div class="sat-hero">
<img class="s2" src="/assets/img/{sl(lang)}-2_heatmap.webp" alt="{esc(t['shots_alt'][1])}" width="540" height="960" fetchpriority="high">
<img class="s1" src="/assets/img/{sl(lang)}-1_live.webp" alt="{esc(t['shots_alt'][0])}" width="540" height="960" fetchpriority="high">
</div></div>
</div></section>

<section class="alt"><div class="wrap">
<h2>{esc(t['feat_h2'])}</h2>
<div class="grid3" style="margin-top:24px">{feats}</div>
<h2 style="margin-top:56px" class="center">{esc(t['shots_lead'])}</h2>
<div class="shots">{shots}</div>
</div></section>

<section><div class="wrap">
<h2>{esc(t['k1_h2'])}</h2><p class="lead">{esc(t['k1_lead'])}</p>
{ucards(lang, of_kind(lang, 'k1'))}
</div></section>

<section class="alt"><div class="wrap">
<h2>{esc(t['tools_h2'])}</h2>
<div class="grid2" style="margin-top:20px">
<div class="quiz-band"><div><h2>{esc(t['t1_h2'])}</h2><p>{esc(t['t1_p'])}</p></div><a class="btn btn-primary" href="{hub(lang, 't1')}">{esc(t['t1_btn'])}</a></div>
<div class="quiz-band b2"><div><h2>{esc(t['t2_h2'])}</h2><p>{esc(t['t2_p'])}</p></div><a class="btn btn-primary" href="{hub(lang, 't2')}">{esc(t['t2_btn'])}</a></div>
</div></div></section>

<section><div class="wrap">
<h2>{esc(t['k2_h2'])}</h2>
<div class="brands" style="margin-top:20px">{''.join(f'<a href="{pg(lang, k)["path"]}">{esc(pg(lang, k)["h1"])}<span>{esc(pg(lang, k)["desc"][:90].rsplit(" ", 1)[0])}…</span></a>' for k in guides)}</div>
</div></section>

<section class="alt"><div class="wrap">
<h2>{esc(t['free_h2'])}</h2>
<div class="grid2" style="margin-top:24px">{free}</div>
</div></section>
<section id="faq"><div class="wrap narrow">{faq_html(t['faq_h2'], t['faq'])}</div></section>
{cta_band(lang, lang)}
</main>
{footer(lang)}
{sticky(lang, lang)}"""
    jsonld = [app_ld(app, lang), faq_ld(t["faq"]),
              {"@context": "https://schema.org", "@type": "WebSite", "name": BRAND,
               "url": SITE + home_path(lang), "inLanguage": lang}]
    write("index.html" if lang == "en" else f"{lang}/index.html",
          page(lang, t["title"], t["desc"], home_path(lang), body, alternates=alts, jsonld=jsonld,
               preload=f'<link rel="preload" as="image" href="/assets/img/{sl(lang)}-1_live.webp" fetchpriority="high">'))


def article_page(lang, *, path, title, desc, h1, intro, top, body_html, faq, alts, trail, related_html="",
                 related_title="", scripts=(), extra_ld=(), kind="article", hero_img=None):
    t = HOME[lang]
    where = slug(path)
    cr, cr_ld = crumbs(lang, trail + [(h1, None)])
    inline = (f'<div class="inline-cta"><p>{esc(t["inline_cta"])}</p>'
              f'{app_link("web-inline-" + where, "btn btn-primary", esc(t["sticky"]))}</div>')
    hero = (f'<figure style="margin:0"><img class="art-hero shot" src="/assets/img/{hero_img}" alt="{esc(t.get("example", t["shots_lead"]))}" width="540" height="960">'
            f'<figcaption style="font-size:.75rem;color:var(--muted);margin-top:6px;max-width:200px">{esc(t.get("example", t["shots_lead"]))}</figcaption></figure>') if hero_img else ""
    updated = f'<p style="font-size:.85rem;color:var(--muted);margin-top:10px">{t["updated"]}: {TODAY}</p>' if kind == "article" else ""
    rel = (f'<section class="alt"><div class="wrap"><h2>{esc(related_title or t["related"])}</h2>'
           f'<div style="margin-top:20px">{related_html}</div></div></section>') if related_html else ""
    body = f"""{header(lang, alts)}
<main>
<section class="article" data-hero><div class="wrap narrow{' with-hero' if hero else ''}">
<div>{cr}
<h1>{esc(h1)}</h1>
<p class="intro">{esc(intro)}</p>
{updated}</div>{hero}
</div></section>
{top}
<section style="padding-top:24px"><div class="wrap narrow prose">
{body_html}
{inline}
<p class="note-box">{esc(t['disclaimer'])}</p>
<div id="faq">{faq_html(t['faq_h2'], faq) if faq else ''}</div>
</div></section>
{rel}
{cta_band(lang, where, f'<a class="btn btn-ghost" href="{home_path(lang)}">{esc(t["back"])}</a>')}
</main>
{footer(lang)}
{sticky(lang, where)}"""
    img = f"{SITE}/assets/img/{hero_img}" if hero_img else None
    jsonld = [cr_ld, *extra_ld]
    if faq:
        jsonld.append(faq_ld(faq))
    if kind == "article":
        jsonld.append(article_ld(lang, title, desc, path, img))
    write(path.strip("/") + "/index.html",
          page(lang, title, desc, path, body, alternates=alts, jsonld=jsonld, scripts=scripts,
               og_type="article" if kind == "article" else "website"))


def build_page(p):
    lang, t = p["lang"], HOME[p["lang"]]
    alts = {l: BY[l][p["key"]]["path"] for l in LANGS if p["key"] in BY[l]}
    top = ""
    if p.get("facts"):
        rows = "".join(f"<tr><th>{esc(a)}</th><td>{esc(b)}</td></tr>" for a, b in p["facts"])
        top = (f'<section style="padding:8px 0 0"><div class="wrap narrow"><div class="facts"><h2>{esc(t["facts"])}</h2>'
               f'<table>{rows}</table></div></div></section>')
    rel = ucards(lang, [k for k in p["related"] if k in BY["en"]])
    article_page(lang, path=p["path"], title=p["title"], desc=p["desc"], h1=p["h1"], intro=p["intro"], top=top,
                 body_html=p["body"], faq=p["faq"], alts=alts, trail=[(t["nav"][p["kind"]], hub(lang, p["kind"]))],
                 related_html=rel, hero_img=page_img(p) + ".webp")


def tool_ld(lang, name, path):
    return {"@context": "https://schema.org", "@type": "WebApplication", "name": name, "url": SITE + path,
            "applicationCategory": "UtilitiesApplication", "operatingSystem": "Any (web browser)", "isAccessibleForFree": True,
            "inLanguage": lang, "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}}


def upsell(lang, where):
    t = HOME[lang]
    return (f'<div class="upsell"><strong>{esc(t["inline_cta"])}</strong>'
            f'{app_link("web-" + where + "-" + lang, "btn btn-primary", esc(t["sticky"]))}{qr(t.get("qr") or QR_TXT[lang], "qr-mini", 72)}</div>')


def build_t1(lang):
    t = HOME[lang]
    c = t["t1"]
    data = {k: c[k] for k in ("period", "speed", "perday", "minutes", "hours", "kms", "kmh")}
    pre = "".join(f'<button type="button" class="chip" data-alt="{km}">{esc(n)} · {km:,} km</button>' for n, km in c["presets"])
    top = f"""<section class="alt" style="padding:32px 0"><div class="wrap narrow"><div class="tool" data-tool data-orbit>
<script type="application/json" class="orb-data">{json.dumps(data, ensure_ascii=False)}</script>
<label class="orb-in">{esc(c['alt'])}<input type="number" min="160" max="100000" step="1" value="420" inputmode="numeric" data-alt-in></label>
<div class="chips">{pre}</div>
<div class="ctas"><button type="button" class="btn btn-primary" data-go>{esc(c['btn'])}</button></div>
<div class="szout" data-out aria-live="polite"></div>
{upsell(lang, 't1')}
</div></div></section>"""
    article_page(lang, path=hub(lang, "t1"), title=c["title"], desc=c["desc"], h1=c["h1"], intro=c["intro"], top=top,
                 body_html=c["body"], faq=c["faq"], alts={l: hub(l, "t1") for l in LANGS}, trail=[],
                 related_html=ucards(lang, of_kind(lang, "k1")[:6]), related_title=t["k1_h2"],
                 scripts=("tools.js",), extra_ld=[tool_ld(lang, c["h1"], hub(lang, "t1"))], kind="tool")


def build_t2(lang):
    t = HOME[lang]
    c = t["t2"]
    data = {"levels": c["levels"], "tips": {k: tip for k, _, tip in c["qs"]}, "result": c["result"], "n": len(c["qs"])}
    qs = "".join(f'<div class="chk-q"><p>{n}. {esc(q)}</p><div class="yn">'
                 f'<label><input type="radio" name="{k}" value="1"><span>{esc(c["yes"])}</span></label>'
                 f'<label><input type="radio" name="{k}" value="0"><span>{esc(c["no"])}</span></label></div></div>'
                 for n, (k, q, _) in enumerate(c["qs"], 1))
    top = f"""<section class="alt" style="padding:32px 0"><div class="wrap narrow"><div class="tool" data-tool data-check>
<script type="application/json" class="chk-data">{json.dumps(data, ensure_ascii=False)}</script>
{qs}
<div class="ctas"><button type="button" class="btn btn-primary" data-go>{esc(c['btn'])}</button></div>
<div class="result chk-out" data-out aria-live="polite" hidden></div>
{upsell(lang, 't2')}
</div></div></section>"""
    article_page(lang, path=hub(lang, "t2"), title=c["title"], desc=c["desc"], h1=c["h1"], intro=c["intro"], top=top,
                 body_html=c["body"], faq=c["faq"], alts={l: hub(l, "t2") for l in LANGS}, trail=[],
                 related_html=ucards(lang, of_kind(lang, "k2")[:6]), related_title=t["k2_h2"],
                 scripts=("tools.js",), extra_ld=[tool_ld(lang, c["h1"], hub(lang, "t2"))], kind="tool")


def build_hub(lang, kind):
    t = HOME[lang]
    title, desc, h1, intro = t["hub"][kind]
    path = hub(lang, kind)
    keys = of_kind(lang, kind)
    inner = ucards(lang, keys)
    alts = {l: hub(l, kind) for l in LANGS}
    cr, cr_ld = crumbs(lang, [(h1, None)])
    body = f"""{header(lang, alts)}
<main>
<section class="article" data-hero><div class="wrap">
{cr}
<h1>{esc(h1)}</h1><p class="intro">{esc(intro)}</p>
<div style="margin-top:28px;display:grid;gap:20px">{inner}</div>
</div></section>
{cta_band(lang, slug(path))}
</main>
{footer(lang)}
{sticky(lang, slug(path))}"""
    il = {"@context": "https://schema.org", "@type": "ItemList",
          "itemListElement": [{"@type": "ListItem", "position": n, "url": SITE + pg(lang, k)["path"], "name": pg(lang, k)["h1"]}
                              for n, k in enumerate(keys, 1)]}
    write(path.strip("/") + "/index.html", page(lang, title, desc, path, body, alternates=alts, jsonld=[cr_ld, il]))


def build_get():
    ios = store_url("web-qr")
    write("get/index.html", f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Get {BRAND}</title><meta name="robots" content="noindex">
<script>location.replace({json.dumps(ios)});</script>
</head><body style="font-family:-apple-system,sans-serif;text-align:center;padding:40px">
<p><a href="{esc(ios)}">{BRAND} on Google Play</a></p></body></html>
""")


def build_404():
    t = HOME["en"]
    h, p = t["not_found"]
    body = f"""{header('en', {})}
<main><section class="article"><div class="wrap narrow">
<h1>{esc(h)}</h1>
<p class="intro">{esc(p)}</p>
<div class="ctas"><a class="btn btn-primary" href="{hub('en', 't1')}">{esc(t['t1']['h1'])}</a><a class="btn btn-ghost" href="{hub('en', 'k2')}">{esc(t['nav']['k2'])}</a></div>
</div></section></main>
{footer('en')}"""
    write("404.html", page("en", f"{h} | {BRAND}", p, "/404.html", body, robots="noindex"))


def all_urls():
    e = [(home_path(l), "1.0" if l == "en" else "0.9", {x: home_path(x) for x in LANGS}) for l in LANGS]
    for kind, prio in (("t1", "0.9"), ("t2", "0.8"), ("k1", "0.7"), ("k2", "0.7")):
        e += [(hub(l, kind), prio, {x: hub(x, kind) for x in LANGS}) for l in LANGS]
    for l in LANGS:
        for p in PAGES[l]:
            e.append((p["path"], "0.8", {x: BY[x][p["key"]]["path"] for x in LANGS if p["key"] in BY[x]}))
    return e


def build_meta():
    rows = []
    for path, prio, alts in all_urls():
        x = ""
        if len(alts) > 1:
            x = "".join(f'\n    <xhtml:link rel="alternate" hreflang="{l}" href="{SITE}{p}"/>' for l, p in alts.items())
            if "en" in alts:
                x += f'\n    <xhtml:link rel="alternate" hreflang="x-default" href="{SITE}{alts["en"]}"/>'
        rows.append(f"  <url>\n    <loc>{SITE}{path}</loc>\n    <lastmod>{TODAY}</lastmod>\n    <priority>{prio}</priority>{x}\n  </url>")
    write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n'
          '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
          + "\n".join(rows) + "\n</urlset>\n")
    write("robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n")
    write(f"{INDEXNOW_KEY}.txt", INDEXNOW_KEY)
    write("manifest.json", json.dumps({
        "name": BRAND, "short_name": BRAND,
        "description": "Live satellite tracker (ISS, Starlink, GPS) with pass heatmaps, plus a free orbit calculator.",
        "start_url": "/", "display": "browser", "background_color": "#ffffff", "theme_color": "#0b1736",
        "icons": [{"src": "/assets/img/icon-192.png", "sizes": "192x192", "type": "image/png"},
                  {"src": "/assets/img/icon-512.png", "sizes": "512x512", "type": "image/png"}],
        "related_applications": [{"platform": "play", "url": f"https://play.google.com/store/apps/details?id={PKG}", "id": PKG}],
    }, indent=2) + "\n")
    write("CNAME", "satallitetracker.com\n")
    write(".nojekyll", "")


def ping_indexnow():
    body = json.dumps({"host": urllib.parse.urlparse(SITE).netloc, "key": INDEXNOW_KEY,
                       "keyLocation": f"{SITE}/{INDEXNOW_KEY}.txt",
                       "urlList": [SITE + p for p, _, _ in all_urls()]}).encode()
    req = urllib.request.Request("https://api.indexnow.org/indexnow", data=body,
                                 headers={"Content-Type": "application/json; charset=utf-8"})
    print("IndexNow:", urllib.request.urlopen(req, timeout=20).status)


def main():
    if "--ping" in sys.argv:
        return ping_indexnow()
    app = {}
    for lang in LANGS:
        build_home(lang, app)
        build_t1(lang)
        build_t2(lang)
        for kind in KINDS:
            build_hub(lang, kind)
        for p in PAGES[lang]:
            build_page(p)
    build_get()
    build_404()
    build_meta()
    print(f"Built {len(LANGS)} languages ({', '.join(LANGS)}) · {sum(len(v) for v in PAGES.values())} content pages · {len(all_urls())} URLs")


if __name__ == "__main__":
    main()
