# -*- coding: utf-8 -*-
"""Bin-Kar Havalandırma statik site üreticisi.  Çalıştır:  python -I _kaynak/build.py
Çıktı klasörün köküne yazılır (_kaynak hariç her şey üretilir)."""
import json, os, shutil, sys
from html import escape
from datetime import date

KAYNAK = os.path.dirname(os.path.abspath(__file__))
KOK = os.path.dirname(KAYNAK)
sys.path.insert(0, KAYNAK)
from veri import FIRMA, HIZMETLER, PROFIL, ILCELER
from metin import HIZMET_METIN, ANA_SSS
from alt_metin import ALT_HIZMETLER, ALT_METIN, PROFIL_ALT
from ek_metin import ILCE_EK, PROFIL_REHBER, HIZMET_EK, BOLGE_GIRIS

BUGUN = date.today().isoformat()
NOINDEX = False  # yayın öncesi test için True yapılabilir
HZ = {h[0]: h for h in HIZMETLER}
AHZ = {h[0]: h for h in ALT_HIZMETLER}
FOTO_DIR = os.path.join(KAYNAK, "foto")
SAYFALAR = []  # sitemap

def ilce_url(s): return f"/{s}-havalandirma/"

# ---------- ikonlar ----------
IKON = {
 "fan": '<circle cx="12" cy="12" r="2"/><path d="M12 10c0-4 1-7 4-7 2 0 3 2 2 4-1 1.5-3 2.5-6 3z"/><path d="M14 12c4 0 7 1 7 4 0 2-2 3-4 2-1.5-1-2.5-3-3-6z"/><path d="M12 14c0 4-1 7-4 7-2 0-3-2-2-4 1-1.5 3-2.5 6-3z"/><path d="M10 12c-4 0-7-1-7-4 0-2 2-3 4-2 1.5 1 2.5 3 3 6z"/>',
 "baca": '<path d="M4 21h16"/><path d="M6 21V11l6-4 6 4v10"/><path d="M9 7V3h3v2"/><path d="M15 3c1 1 1 2 0 3M18 2c1 1.5 1 3 0 4.5"/>',
 "klima": '<rect x="2" y="4" width="20" height="8" rx="2"/><path d="M6 9h12"/><path d="M7 15c0 2-1 3-1 5M12 15v5M17 15c0 2 1 3 1 5"/>',
 "kar": '<path d="M12 2v20M2 12h20M5 5l14 14M19 5 5 19"/><path d="m9 3 3 3 3-3M9 21l3-3 3 3M3 9l3 3-3 3M21 9l-3 3 3 3"/>',
 "alev": '<path d="M12 22c4 0 7-3 7-7 0-5-5-7-5-12-3 2-5 5-5 8-1-1-2-2-2-4-2 2-2 5-2 8 0 4 3 7 7 7z"/><path d="M12 22c-2 0-3-1.5-3-3.5S12 14 12 14s3 2.5 3 4.5S14 22 12 22z"/>',
 "katman": '<path d="m12 2 10 5-10 5L2 7z"/><path d="m2 12 10 5 10-5"/><path d="m2 17 10 5 10-5"/>',
 "sac": '<path d="M3 7h13l5 5v5H8l-5-5z"/><path d="M3 7v5M16 7v5h5M8 12v5"/>',
 "tel": '<path d="M5 3h4l2 5-3 2a12 12 0 0 0 6 6l2-3 5 2v4a2 2 0 0 1-2 2A18 18 0 0 1 3 5a2 2 0 0 1 2-2z"/>',
 "konum": '<path d="M12 22s7-6.5 7-12a7 7 0 0 0-14 0c0 5.5 7 12 7 12z"/><circle cx="12" cy="10" r="2.5"/>',
 "olcu": '<path d="M3 17 17 3l4 4L7 21z"/><path d="m7 13 2 2M10 10l2 2M13 7l2 2"/>',
 "imalat": '<path d="M2 20h20"/><path d="M4 20V9l5 3V9l5 3V9l5 3v8"/>',
 "montaj": '<path d="M14 6a4 4 0 0 1 5 5l-9 9-5-5z"/><path d="m5 15-2 6 6-2"/>',
 "kontrol": '<path d="M20 6 9 17l-5-5"/>',
 "fabrika": '<path d="M2 21h20"/><path d="M3 21V10l5 3V10l5 3V6h3v15"/><path d="M19 21V4h2v17"/><path d="M7 17h2M12 17h2"/>',
 "tencere": '<path d="M4 10h16v5a5 5 0 0 1-5 5H9a5 5 0 0 1-5-5z"/><path d="M2 10h20M9 6c0-1 1-1 1-2M13 6c0-1 1-1 1-2"/>',
 "araba": '<path d="M5 16V11l2-5h10l2 5v5"/><path d="M3 16h18v3H3z"/><circle cx="7.5" cy="13.5" r="1"/><circle cx="16.5" cy="13.5" r="1"/>',
 "menfez": '<rect x="3" y="4" width="18" height="16" rx="1.5"/><path d="M6 8h12M6 12h12M6 16h12"/>',
 "toz": '<circle cx="6" cy="8" r="1.5"/><circle cx="12" cy="5" r="1"/><circle cx="17" cy="9" r="1.8"/><circle cx="9" cy="13" r="1.2"/><circle cx="15" cy="15" r="1"/><circle cx="6" cy="18" r="1.6"/><circle cx="18" cy="19" r="1.2"/>',
 "filtre": '<path d="M3 4h18l-7 8v7l-4 2v-9z"/><path d="M8 4v3M12 4v3M16 4v3"/>',
 "damla": '<path d="M12 3s6 7 6 11a6 6 0 0 1-12 0c0-4 6-11 6-11z"/><path d="M9 15a3 3 0 0 0 3 3"/>',
 "davlumbaz": '<path d="M9 3h6v5l5 6H4l5-6z"/><path d="M3 14h18v2H3z"/><path d="M7 20h2M11 20h2M15 20h2"/>',
}
def ikon(ad, cls="ik"):
    return f'<svg class="{cls}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{IKON[ad]}</svg>'

WA_SVG = '<svg class="ik" viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2a8.2 8.2 0 0 1-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8-.2-.1-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.3-.4.3-.4.7-1.4.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.7 11.8 11.8 0 0 0 4.5 4c1.7.7 2.3.8 3.2.6.5-.1 1.5-.6 1.7-1.2.2-.6.2-1.1.2-1.2-.1-.1-.3-.2-.5-.3z"/></svg>'

LOGO = '''<svg class="logo-im" viewBox="0 0 40 40" aria-hidden="true"><rect width="40" height="40" rx="4" fill="#fff"/><path d="M10 6v20a8 8 0 1 0 8-8h-3" fill="none" stroke="#1e6fd9" stroke-width="5" stroke-linecap="round"/><rect x="25" y="20" width="5" height="13" rx="1.5" fill="#15181d"/><circle cx="27.5" cy="13.5" r="3" fill="#15181d"/></svg>'''

_FOTO_CACHE = {}
def foto_bul(slot):
    for uz in (".jpg", ".jpeg", ".png", ".webp"):
        p = os.path.join(FOTO_DIR, slot + uz)
        if os.path.exists(p):
            return p
    return None

def foto(slot, alt, cls="", eager=False, boyut="(max-width:980px) 100vw, 50vw"):
    """_kaynak/foto/<slot>.jpg varsa webp (480/800/1400) üretir ve <img> döndürür; yoksa ''."""
    kaynak = foto_bul(slot)
    if not kaynak:
        return ""
    if slot not in _FOTO_CACHE:
        from PIL import Image, ImageOps
        im = ImageOps.exif_transpose(Image.open(kaynak)).convert("RGB")
        os.makedirs(os.path.join(KOK, "assets", "foto"), exist_ok=True)
        srcs = []
        for g in (480, 800, 1400):
            if g > im.width and g != 480:
                continue
            k = im if im.width <= g else im.resize((g, round(im.height * g / im.width)), Image.LANCZOS)
            ad = f"{slot}-{g}.webp"
            k.save(os.path.join(KOK, "assets", "foto", ad), "WEBP", quality=78, method=6)
            srcs.append((f"/assets/foto/{ad}", k.width))
        _FOTO_CACHE[slot] = (srcs, im.width, im.height)
    srcs, w, h = _FOTO_CACHE[slot]
    srcset = ", ".join(f"{u} {g}w" for u, g in srcs)
    yuk = 'fetchpriority="high"' if eager else 'loading="lazy" decoding="async"'
    return f'<img class="{cls}" src="{srcs[-1][0]}" srcset="{srcset}" sizes="{boyut}" width="{w}" height="{h}" alt="{escape(alt)}" {yuk}>'

def galeri_fotolari(onek):
    if not os.path.isdir(FOTO_DIR):
        return []
    return sorted(os.path.splitext(f)[0] for f in os.listdir(FOTO_DIR)
                  if f.startswith(onek) and os.path.splitext(f)[1].lower() in (".jpg", ".jpeg", ".png", ".webp"))

def galeri_html(slotlar, baslik_fn=lambda s: "Bin-Kar Havalandırma uygulama fotoğrafı"):
    if not slotlar:
        return ""
    ic = "".join(f'<a class="galeri-oge" href="{_ilk_buyuk(s)}">{foto(s, baslik_fn(s), boyut="(max-width:640px) 100vw, 33vw")}</a>' for s in slotlar)
    return f'<div class="galeri">{ic}</div>'

def _ilk_buyuk(s):
    foto(s, "")
    return _FOTO_CACHE[s][0][-1][0]

def wa_link(metin):
    from urllib.parse import quote
    return f"https://wa.me/{FIRMA['wa']}?text={quote(metin)}"

# ---------- şablon ----------
ISLER_MENU = '<a href="/islerimiz/">İşlerimiz</a>'
def menu_html(aktif):
    ana = "".join(f'<a href="/{s}/">{escape(b)}</a>' for s, b, *_ in HIZMETLER)
    cz = "".join(f'<a href="/{s}/">{escape(b)}</a>' for s, b, *_ in ALT_HIZMETLER)
    alt = f'<div><span class="acilir-bas">Ana hizmetler</span>{ana}</div><div><span class="acilir-bas">Havalandırma çözümleri</span>{cz}</div>' 
    return f'''<nav class="menu" id="menu" aria-label="Ana menü">
<a href="/"{' aria-current="page"' if aktif == "ana" else ""}>Ana sayfa</a>
<div class="acilir"><button type="button" aria-expanded="false">Hizmetler</button><div class="acilir-ic">{alt}</div></div>
{ISLER_MENU if galeri_fotolari("is-") else ""}<a href="/hizmet-bolgeleri/"{' aria-current="page"' if aktif == "bolge" else ""}>Hizmet bölgeleri</a>
<a href="/hakkimizda/"{' aria-current="page"' if aktif == "hakkimizda" else ""}>Hakkımızda</a>
<a href="/iletisim/"{' aria-current="page"' if aktif == "iletisim" else ""}>İletişim</a>
</nav>'''

def footer_html():
    avr = "".join(f'<a href="{ilce_url(s)}">{escape(a)}</a>' for s, a, e, y, *_ in ILCELER if y == "Avrupa")
    and_ = "".join(f'<a href="{ilce_url(s)}">{escape(a)}</a>' for s, a, e, y, *_ in ILCELER if y == "Anadolu")
    hz = "".join(f'<li><a href="/{s}/">{escape(b)}</a></li>' for s, b, *_ in HIZMETLER)
    cz = "".join(f'<li><a href="/{s}/">{escape(b)}</a></li>' for s, b, *_ in ALT_HIZMETLER)
    return f'''<footer class="alt"><div class="kap">
<div class="alt-ust">
<div><a class="logo logo-acik" href="/">{LOGO}<span><b>BİN-KAR</b><small>Havalandırma</small></span></a>
<p>Isıtma, soğutma, havalandırma, klima, baca, izolasyon ve sac kaplama. İstanbul'un tüm ilçelerinde keşif ve montaj.</p></div>
<div><h3>Hizmetler</h3><ul>{hz}</ul></div>
<div><h3>Çözümler</h3><ul>{cz}</ul></div>
<div><h3>İletişim</h3><ul class="iletisim-list">
<li>{ikon("tel")}<a href="tel:{FIRMA["tel"]}">{FIRMA["tel_goster"]}</a></li>
<li>{WA_SVG}<a href="{wa_link("Merhaba, havalandırma için bilgi almak istiyorum.")}" rel="noopener">WhatsApp ile yazın</a></li>
<li>{ikon("konum")}<span>{escape(FIRMA["adres_satir"])}<br>{escape(FIRMA["adres_ilce"])} / {escape(FIRMA["adres_il"])}</span></li>
</ul></div>
</div>
<div class="alt-ilce"><h3>Avrupa Yakası</h3><div>{avr}</div><h3>Anadolu Yakası</h3><div>{and_}</div></div>
<p class="telif">© {date.today().year} {escape(FIRMA["ad"])} · istanbulhavalandirma.com.tr</p>
</div></footer>'''

def sablon(c):
    url = FIRMA["alan"] + c["path"]
    SAYFALAR.append((c["path"], c.get("oncelik", "0.7")))
    yol_html, sema = "", []
    sema.append({
        "@context": "https://schema.org", "@type": "HVACBusiness", "@id": FIRMA["alan"] + "/#isletme",
        "name": FIRMA["ad"], "url": FIRMA["alan"] + "/", "telephone": FIRMA["tel"],
        "image": FIRMA["alan"] + "/assets/og-kapak.png",
        "address": {"@type": "PostalAddress", "streetAddress": FIRMA["adres_satir"], "addressLocality": "Küçükçekmece",
                    "addressRegion": "İstanbul", "addressCountry": "TR"},
        "areaServed": c.get("area", {"@type": "City", "name": "İstanbul"}),
        "makesOffer": [{"@type": "Offer", "itemOffered": {"@type": "Service", "name": b}} for _, b, *_ in HIZMETLER],
    })
    if c.get("yol"):
        yol_html = '<nav class="yol" aria-label="Sayfa yolu"><a href="/">Ana sayfa</a> › ' + " › ".join(
            (f'<a href="{u}">{escape(a)}</a>' if u else f'<span>{escape(a)}</span>') for a, u in c["yol"]) + "</nav>"
        items = [{"@type": "ListItem", "position": 1, "name": "Ana sayfa", "item": FIRMA["alan"] + "/"}]
        for i, (a, u) in enumerate(c["yol"], 2):
            items.append({"@type": "ListItem", "position": i, "name": a, "item": FIRMA["alan"] + (u or c["path"])})
        sema.append({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": items})
    if c.get("sss"):
        sema.append({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": s, "acceptedAnswer": {"@type": "Answer", "text": a}} for s, a in c["sss"]]})
    sema_html = "".join(f'<script type="application/ld+json">{json.dumps(s, ensure_ascii=False)}</script>' for s in sema)
    gtm = ""
    if FIRMA["gtm"]:
        gtm = f'''<script>(function(w,d,s,l,i){{w[l]=w[l]||[];w[l].push({{'gtm.start':new Date().getTime(),event:'gtm.js'}});var f=d.getElementsByTagName(s)[0],j=d.createElement(s);j.async=true;j.src='https://www.googletagmanager.com/gtm.js?id='+i;f.parentNode.insertBefore(j,f)}})(window,document,'script','dataLayer','{FIRMA["gtm"]}');</script>'''
    robots = "noindex,nofollow" if NOINDEX else "index,follow,max-image-preview:large"
    ids = [x for x in (FIRMA.get("aw"), FIRMA.get("ga4")) if x]
    if ids:
        cfg = "".join(f"gtag('config','{x}');" for x in ids)
        gtm += (f'<script async src="https://www.googletagmanager.com/gtag/js?id={ids[0]}"></script>'
                f"<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments)}}gtag('js',new Date());{cfg}"
                "document.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('a[href]');if(!a)return;var h=a.getAttribute('href'),t=null;"
                "if(h.indexOf('tel:')==0)t=['" + FIRMA["aw_tel"] + "','telefon_tiklama'];else if(h.indexOf('wa.me/')>-1)t=['" + FIRMA["aw_wa"] + "','whatsapp_tiklama'];if(!t)return;"
                "gtag('event','conversion',{send_to:'" + FIRMA["aw"] + "/'+t[0],value:1,currency:'TRY'});gtag('event',t[1],{link_url:h});},true);</script>")
    wa = wa_link(c.get("wa_metin", "Merhaba, havalandırma için bilgi ve keşif randevusu almak istiyorum."))
    return f'''<!doctype html>
<html lang="tr"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
{gtm}<title>{escape(c["title"])}</title>
<meta name="description" content="{escape(c["desc"])}">
<link rel="canonical" href="{url}">
<meta name="robots" content="{robots}">
<meta name="theme-color" content="#15181d">
<meta property="og:type" content="website"><meta property="og:locale" content="tr_TR">
<meta property="og:site_name" content="{escape(FIRMA["ad"])}">
<meta property="og:title" content="{escape(c["title"])}"><meta property="og:description" content="{escape(c["desc"])}">
<meta property="og:url" content="{url}"><meta property="og:image" content="{FIRMA["alan"]}/assets/og-kapak.png">
<meta name="twitter:card" content="summary_large_image">
<meta name="geo.region" content="TR-34"><meta name="geo.placename" content="{escape(c.get("yer", "İstanbul"))}">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@600;700&family=Barlow:wght@400;500;600&display=swap" media="print" onload="this.media='all'">
<link rel="stylesheet" href="/assets/stil.css?v={STIL_SURUM}">
{sema_html}
</head><body class="{c.get("govde", "")}">
<a class="atla" href="#icerik">İçeriğe geç</a>
<div class="ust-serit"><div class="kap"><span>{ikon("konum")} Atölye: {escape(FIRMA["adres_ilce"])}</span><span>İstanbul'un 39 ilçesinde keşif ve montaj</span><a href="tel:{FIRMA["tel"]}">{ikon("tel")} {FIRMA["tel_goster"]}</a></div></div>
<header class="ust"><div class="kap">
<a class="logo" href="/" aria-label="{escape(FIRMA["ad"])} ana sayfa">{LOGO}<span><b>BİN-KAR</b><small>Havalandırma</small></span></a>
{menu_html(c.get("aktif"))}
<a class="dugme dugme-mavi ust-ara" href="tel:{FIRMA["tel"]}">{ikon("tel")} Hemen ara</a>
<button class="menu-ac" type="button" aria-controls="menu" aria-expanded="false" aria-label="Menüyü aç"><span></span><span></span><span></span></button>
</div></header>
<main id="icerik">
{yol_html}
{c["govde_html"]}
</main>
{footer_html()}
<div class="sabit-cta"><a class="dugme dugme-mavi" href="tel:{FIRMA["tel"]}">{ikon("tel")} Ara</a><a class="dugme dugme-wa" href="{wa}" rel="noopener">{WA_SVG} WhatsApp</a></div>
<script src="/assets/site.js?v={STIL_SURUM}" defer></script>
</body></html>
'''

# ---------- ortak bölümler ----------
FAN_SVG = '''<svg class="fan" viewBox="0 0 200 200" aria-hidden="true">
<circle cx="100" cy="100" r="96" fill="none" stroke="currentColor" stroke-width="3" opacity=".35"/>
<circle cx="100" cy="100" r="84" fill="none" stroke="currentColor" stroke-width="1.5" stroke-dasharray="3 7" opacity=".35"/>
<g class="kanat">
<path d="M100 100C92 70 96 34 118 26c16-6 26 10 18 26-8 16-22 32-36 48z"/>
<path d="M100 100C92 70 96 34 118 26c16-6 26 10 18 26-8 16-22 32-36 48z" transform="rotate(72 100 100)"/>
<path d="M100 100C92 70 96 34 118 26c16-6 26 10 18 26-8 16-22 32-36 48z" transform="rotate(144 100 100)"/>
<path d="M100 100C92 70 96 34 118 26c16-6 26 10 18 26-8 16-22 32-36 48z" transform="rotate(216 100 100)"/>
<path d="M100 100C92 70 96 34 118 26c16-6 26 10 18 26-8 16-22 32-36 48z" transform="rotate(288 100 100)"/>
</g><circle cx="100" cy="100" r="13" fill="#15181d" stroke="currentColor" stroke-width="3"/></svg>'''

def hero(h1, giris, etiket, rozetler, wa_metin, ikincil=None, foto_slot=None, foto_alt=""):
    rz = "".join(f"<li>{ikon('kontrol')}{r}</li>" for r in rozetler)
    ik = f'<a class="dugme dugme-cizgi" href="{ikincil[1]}">{ikincil[0]}</a>' if ikincil else ""
    return f'''<section class="hero"><div class="kap hero-ic">
<div class="hero-yazi"><span class="etiket">{etiket}</span>
<h1>{h1}</h1><p class="giris">{giris}</p>
<div class="dugmeler"><a class="dugme dugme-mavi buyuk" href="tel:{FIRMA["tel"]}">{ikon("tel")} {FIRMA["tel_goster"]}</a>
<a class="dugme dugme-wa buyuk" href="{wa_link(wa_metin)}" rel="noopener">{WA_SVG} WhatsApp'tan yazın</a>{ik}</div>
<ul class="rozetler">{rz}</ul></div>
{hero_gorsel(foto_slot, foto_alt)}
</div></section>'''

def hero_gorsel(slot, alt):
    for s in ([slot] if isinstance(slot, str) else (slot or [])):
        img = foto(s, alt, "hero-foto", eager=True, boyut="(max-width:980px) 100vw, 45vw")
        if img:
            return f'<div class="hero-gorsel foto-var">{img}<span class="fan-rozet">{FAN_SVG}</span></div>'
    return f'<div class="hero-gorsel">{FAN_SVG}</div>'

def alt_kartlari(sluglar, ilce=None):
    out = []
    for s in sluglar:
        _, b, k, ik, ac, ust = AHZ[s]
        out.append(f'<a class="mini-kart" href="/{s}/">{ikon(ik)}<span><b>{escape(b)}</b><small>{escape(ac)}</small></span></a>')
    return '<div class="mini-kartlar">' + "".join(out) + "</div>"

def hizmet_kartlari(sira=None, ilce=None):
    sira = sira or [h[0] for h in HIZMETLER]
    out = []
    for s in sira:
        _, b, k, ik, ac = HZ[s]
        kf = foto("kart-" + s, b, "kart-foto", boyut="(max-width:640px) 100vw, 25vw") or foto("hero-" + s, b, "kart-foto", boyut="(max-width:640px) 100vw, 25vw")
        out.append(f'<a class="kart{" kart-fotolu" if kf else ""}" href="/{s}/">{kf}{ikon(ik, "kart-ik")}<h3>{escape(b)}{(" — " + escape(ilce)) if ilce else ""}</h3><p>{escape(ac)}</p><span class="devam">Ayrıntılar →</span></a>')
    return '<div class="izgara kartlar">' + "".join(out) + "</div>"

def surec():
    adim = [("tel", "Arayın ya da yazın", "İşi ve adresi kısaca anlatın; varsa mekânın fotoğraflarını WhatsApp'tan gönderin."),
            ("olcu", "Yerinde keşif ve ölçü", "Mekânı görüp kanal güzergâhını, fan ve menfez yerlerini belirliyoruz."),
            ("imalat", "Teklif ve imalat", "Onaydan sonra kanal ve sac parçalar ölçüye göre atölyede hazırlanıyor."),
            ("montaj", "Montaj ve deneme", "Sistemi kurup çalıştırıyor, hava akışını birlikte kontrol ediyoruz.")]
    li = "".join(f'<li><span class="no">{i}</span>{ikon(a)}<h3>{b}</h3><p>{t}</p></li>' for i, (a, b, t) in enumerate(adim, 1))
    return f'''<section class="bolum koyu"><div class="kap"><div class="bolum-bas"><span class="etiket">Nasıl çalışıyoruz?</span><h2>Keşiften montaja dört adım</h2></div><ol class="surec">{li}</ol></div></section>'''

def sss_bolum(sorular, baslik="Sık sorulan sorular"):
    d = "".join(f'<details><summary>{escape(s)}</summary><p>{escape(c)}</p></details>' for s, c in sorular)
    return f'<section class="bolum"><div class="kap dar"><div class="bolum-bas"><span class="etiket">SSS</span><h2>{baslik}</h2></div><div class="sss">{d}</div></div></section>'

def cta_bant(yer="İstanbul"):
    return f'''<section class="cta-bant"><div class="kap"><div><h2>{escape(yer)} için keşif randevusu alın</h2><p>{escape(FIRMA["yetkili"])} ile doğrudan görüşün; işinizi dinleyip keşif gününü birlikte planlayalım.</p></div>
<div class="dugmeler"><a class="dugme dugme-beyaz buyuk" href="tel:{FIRMA["tel"]}">{ikon("tel")} {FIRMA["tel_goster"]}</a><a class="dugme dugme-wa buyuk" href="{wa_link(yer + " için havalandırma keşfi istiyorum.")}" rel="noopener">{WA_SVG} WhatsApp</a></div></div></section>'''

def bolge_listesi(haric=None):
    def grup(yaka):
        return "".join(f'<a href="{ilce_url(s)}">{escape(a)}</a>' for s, a, e, y, *_ in ILCELER if y == yaka and s != haric)
    return f'''<div class="bolgeler"><div><h3>Avrupa Yakası</h3><div class="ilce-bulut">{grup("Avrupa")}</div></div>
<div><h3>Anadolu Yakası</h3><div class="ilce-bulut">{grup("Anadolu")}</div></div></div>'''

HESAP = '''<section class="bolum gri" id="hesap"><div class="kap"><div class="hesap">
<div><span class="etiket">Hızlı hesap</span><h2>Ne kadar hava debisi gerekir?</h2>
<p>Mekânın ölçülerini ve türünü seçin; saatte kaç metreküp havanın değişmesi gerektiğine dair <strong>yaklaşık</strong> bir değer görün. Kesin fan seçimi kanal uzunluğu ve dirençle birlikte keşifte yapılır.</p></div>
<form class="hesap-form" onsubmit="return false">
<label>Uzunluk (m)<input type="number" inputmode="decimal" min="1" step="0.5" value="10" data-h="u"></label>
<label>Genişlik (m)<input type="number" inputmode="decimal" min="1" step="0.5" value="8" data-h="g"></label>
<label>Tavan yüksekliği (m)<input type="number" inputmode="decimal" min="2" step="0.1" value="3" data-h="y"></label>
<label>Mekân türü<select data-h="t">
<option value="8">Ofis / mağaza (≈ 6–10 değişim)</option>
<option value="12">Atölye / imalathane (≈ 10–15)</option>
<option value="25" selected>Restoran mutfağı (≈ 20–30)</option>
<option value="12">Banyo / WC (≈ 10–15)</option>
<option value="6">Depo (≈ 4–8)</option>
<option value="20">Kaynak / boya alanı (≈ 15–30)</option>
</select></label>
<output class="sonuc" data-h="s" aria-live="polite"></output>
</form></div></div></section>'''

# ---------- sayfalar ----------
def ana_sayfa():
    g = hero("İstanbul <span>Havalandırma</span> Sistemleri",
             "Fabrika, atölye, restoran, otopark ve ofisler için havalandırma; baca ve davlumbaz, klima, ısıtma-soğutma, izolasyon ve sac kaplama işlerini tek elden yapıyoruz.",
             "Bin-Kar Havalandırma · İkitelli", ["İstanbul'un 39 ilçesinde keşif", "Ölçüye özel sac kanal imalatı", "Kurulumdan sonra çalıştırıp teslim"],
             "Merhaba, havalandırma için bilgi ve keşif randevusu almak istiyorum.", ("Hizmetleri gör", "#hizmetler"),
             foto_slot="hero-ana", foto_alt="Bin-Kar Havalandırma kanal ve fan montajı")
    g += f'''<section class="bolum" id="hizmetler"><div class="kap"><div class="bolum-bas"><span class="etiket">Hizmetlerimiz</span><h2>Isıtmadan sac kaplamaya yedi ana iş</h2>
<p>Bir hizmeti seçerek ayrıntılarına bakabilirsiniz.</p></div>{hizmet_kartlari()}</div></section>'''
    g += f'''<section class="bolum gri"><div class="kap"><div class="bolum-bas"><span class="etiket">Havalandırma çözümleri</span><h2>İhtiyacınıza göre çözüm</h2>
<p>Restoran bacasından otopark fanına, toz toplamadan elektrostatik filtreye kadar sık sorulan işler.</p></div>{alt_kartlari([h[0] for h in ALT_HIZMETLER])}</div></section>'''
    isler = galeri_fotolari("is-")[:8]
    if isler:
        g += f'''<section class="bolum"><div class="kap"><div class="bolum-bas"><span class="etiket">İşlerimiz</span><h2>Sahadan son işler</h2></div>{galeri_html(isler)}
<p class="orta"><a class="dugme dugme-mavi" href="/islerimiz/">Tüm işler →</a></p></div></section>'''
    g += '''<section class="bolum gri"><div class="kap iki-kolon"><div><span class="etiket">Neden havalandırma?</span><h2>Doğru havalandırma, sağlıklı ve verimli çalışma alanı demek</h2>
<p>Kapalı bir mekânda duman, toz, nem, koku ve ısı birikir. Bunlar hem çalışanların sağlığını hem de makinelerin, ürünlerin ve binanın ömrünü etkiler. İyi kurulmuş bir havalandırma sistemi kirli havayı kaynağından alır, yerine kontrollü şekilde temiz hava verir.</p>
<p>Sistem sadece güçlü bir fandan ibaret değildir: kanalın kesiti, dirsek sayısı, menfezlerin yeri ve temiz hava girişi birlikte hesaplanmazsa fan boşuna çalışır, ses yapar ve beklenen sonucu vermez.</p></div>
<ul class="liste-kutu"><li><b>Mutfak:</b> yağ buharı ve kokunun yayılmaması</li><li><b>Atölye:</b> kaynak dumanı, toz ve ısının tahliyesi</li><li><b>Otopark:</b> egzoz gazının birikmemesi</li><li><b>Ofis:</b> taze hava ve sessiz çalışma</li><li><b>Islak hacim:</b> nem, küf ve kokunun önlenmesi</li></ul></div></section>'''
    g += surec()
    g += f'''<section class="bolum"><div class="kap"><div class="bolum-bas"><span class="etiket">Hizmet bölgeleri</span><h2>İstanbul'un tüm ilçelerinde</h2>
<p>Atölyemiz Küçükçekmece İkitelli'de. İlçenizi seçerek o bölgeye özel sayfaya ulaşabilirsiniz.</p></div>{bolge_listesi()}</div></section>'''
    g += sss_bolum(ANA_SSS)
    g += cta_bant()
    return sablon({"path": "/", "title": "İstanbul Havalandırma | Baca, Davlumbaz, Klima, Sac Kanal | Bin-Kar",
                   "desc": "İstanbul havalandırma sistemleri: fabrika, restoran, otopark ve ofis havalandırması, baca-davlumbaz, klima, ısıtma-soğutma, izolasyon, sac kaplama. 0539 229 03 58",
                   "aktif": "ana", "sss": ANA_SSS, "govde_html": g, "oncelik": "1.0"})

def rehber_bolum(slug, ad):
    ek = HIZMET_EK.get(slug)
    if not ek:
        return ""
    ic = "".join(f"<h2>{escape(b)}</h2><p>{escape(p)}</p>" for b, p in ek)
    return f'<section class="bolum"><div class="kap metin-dar"><span class="etiket">{escape(ad)} rehberi</span>{ic}</div></section>'

def hizmet_sayfasi(slug):
    _, b, k, ik, ac = HZ[slug]
    m = HIZMET_METIN[slug]
    g = hero(escape(m["h1"]), escape(m["giris"]), f"Hizmetlerimiz · {escape(k)}",
             ["İstanbul geneli yerinde keşif", "Ölçüye özel imalat", "Montaj ve çalıştırma"],
             f"Merhaba, {b} için bilgi almak istiyorum.", foto_slot="hero-" + slug, foto_alt=b)
    bol = ""
    for i, (bas, maddeler) in enumerate(m["bolumler"]):
        li = "".join(f"<li>{ikon('kontrol')}<span>{x}</span></li>" for x in maddeler)
        bol += f'<div class="icerik-blok"><h2>{escape(bas)}</h2><ul class="tikli">{li}</ul></div>'
    g += f'<section class="bolum"><div class="kap iki-kolon genis">{bol}</div></section>'
    g += rehber_bolum(slug, b)
    altlar = [h[0] for h in ALT_HIZMETLER if h[5] == slug]
    if altlar:
        g += f'<section class="bolum gri"><div class="kap"><div class="bolum-bas"><span class="etiket">{escape(k)} çözümleri</span><h2>{escape(b)} kapsamındaki işler</h2></div>{alt_kartlari(altlar)}</div></section>'
    g += f'<section class="bolum"><div class="kap">{galeri_html(galeri_fotolari(slug + "-"), lambda x: b + " uygulaması")}</div></section>' if galeri_fotolari(slug + "-") else ""
    if m.get("hesap"):
        g += HESAP
    g += surec()
    diger = [h[0] for h in HIZMETLER if h[0] != slug]
    g += f'<section class="bolum gri"><div class="kap"><div class="bolum-bas"><span class="etiket">Diğer hizmetler</span><h2>Birlikte sık istenen işler</h2></div>{hizmet_kartlari(diger)}</div></section>'
    g += f'<section class="bolum"><div class="kap"><div class="bolum-bas"><span class="etiket">Bölgeler</span><h2>{escape(b)}: hizmet verdiğimiz ilçeler</h2></div>{bolge_listesi()}</div></section>'
    g += sss_bolum(m["sss"])
    g += cta_bant()
    return sablon({"path": f"/{slug}/", "title": m["title"], "desc": m["desc"], "sss": m["sss"],
                   "yol": [("Hizmetler", None), (b, None)], "govde_html": g, "oncelik": "0.9",
                   "wa_metin": f"Merhaba, {b} için bilgi almak istiyorum."})

def ilce_sayfasi(il):
    s, a, de, yaka, prof, mah, notu = il
    sira, mekan = PROFIL[prof]
    ilk = HZ[sira[0]][1]
    g = hero(f"{escape(a)} <span>Havalandırma</span> Sistemleri",
             f"{escape(de)} {mekan} için havalandırma, baca ve davlumbaz, klima, ısıtma-soğutma, izolasyon ve sac kaplama. Yerinde keşif ve ölçüyle, işe özel çözüm.",
             f"{escape(yaka)} Yakası · {escape(a)}", [f"{escape(a)} ve tüm mahallelerinde keşif", "Ölçüye özel sac kanal", "Montaj ve çalıştırma"],
             f"Merhaba, {a} için havalandırma keşfi istiyorum.",
             foto_slot=["hero-ilce-" + s, "hero-profil-" + prof], foto_alt=f"{a} havalandırma uygulaması")
    mah_html = "".join(f"<li>{escape(x)}</li>" for x in mah)
    g += f'''<section class="bolum"><div class="kap iki-kolon"><div><span class="etiket">{escape(a)} hakkında</span><h2>{escape(de)} havalandırma ihtiyacı</h2>
<p>{escape(notu)}</p>
<p>Bu tür mekânlarda öne çıkan iş genellikle <strong>{escape(ilk)}</strong> oluyor; yine de keşifte mekânın tamamına bakıp havalandırma, klima ve baca işlerini birbirini bozmayacak şekilde birlikte planlıyoruz.</p></div>
<div class="kutu"><h3>{ikon("konum")} Hizmet verdiğimiz bazı mahalleler</h3><ul class="mahalle">{mah_html}</ul><p class="kucuk">Listede olmayan mahalleler dahil {escape(a)} ilçesinin tamamına gidiyoruz.</p></div></div></section>'''
    rb, rp, rl = PROFIL_REHBER[prof]
    ek = ILCE_EK.get(s, "")
    rli = "".join(f"<li>{ikon('kontrol')}<span>{escape(x)}</span></li>" for x in rl)
    g += f'''<section class="bolum"><div class="kap iki-kolon"><div><span class="etiket">{escape(a)} bölge rehberi</span><h2>{escape(de)} {escape(rb)}</h2>
<p>{escape(ek)}</p><p>{escape(rp)}</p></div>
<div class="kutu"><h3>{escape(a)} keşfinde kontrol ettiklerimiz</h3><ul class="tikli">{rli}</ul></div></div></section>'''
    g += f'''<section class="bolum gri"><div class="kap"><div class="bolum-bas"><span class="etiket">{escape(a)} hizmetleri</span><h2>{escape(de)} yaptığımız işler</h2></div>{hizmet_kartlari(sira, a)}
<h3 class="ara-bas">{escape(a)} için öne çıkan çözümler</h3>{alt_kartlari(PROFIL_ALT[prof])}</div></section>'''
    ilce_is = galeri_fotolari("ilce-" + s + "-")
    if ilce_is:
        g += f'<section class="bolum"><div class="kap"><div class="bolum-bas"><span class="etiket">{escape(a)}</span><h2>{escape(de)} yaptığımız işlerden</h2></div>{galeri_html(ilce_is, lambda x: a + " havalandırma uygulaması")}</div></section>'
    g += surec()
    sss = [
        (f"{de} havalandırma keşfi için ne yapmalıyım?", f"{FIRMA['tel_goster']} numarasını arayabilir ya da WhatsApp'tan yazabilirsiniz. Adresinizi ve işin ne olduğunu kısaca anlatmanız, mümkünse mekânın birkaç fotoğrafını göndermeniz yeterli; keşif gününü birlikte planlarız."),
        (f"{de} hangi mekânlarda çalışıyorsunuz?", f"{a} genelinde {mekan} başta olmak üzere konut, işyeri ve sanayi tesislerinde havalandırma, baca-davlumbaz, klima ve sac kanal işleri yapıyoruz."),
        (f"{a} havalandırma fiyatları neye göre değişiyor?", "Kanal metrajı ve kesiti, galvaniz ya da paslanmaz sac seçimi, fan kapasitesi, izolasyon ihtiyacı ve montaj yüksekliği fiyatı belirler. Net fiyatı yerinde keşif ve ölçüden sonra veriyoruz."),
        (f"{', '.join(mah[:3])} gibi mahallelere de geliyor musunuz?", f"Evet. {', '.join(mah)} başta olmak üzere {a} ilçesinin tüm mahallelerinde keşif ve montaj yapıyoruz. Adresinizi iletmeniz yeterli."),
        (f"{a} keşfinde nelere bakıyorsunuz?", f"Mekânın hacmi, kullanım şekli, mevcut baca ve kanal güzergâhı, dış ünite ve fan için uygun yerler ile elektrik altyapısına bakıyoruz. {rp.split('. ')[0]}."),
        (f"{a} dışındaki ilçelere de geliyor musunuz?", "Evet. Atölyemiz Küçükçekmece İkitelli'de; Avrupa ve Anadolu yakasındaki 39 ilçenin tamamında hizmet veriyoruz."),
    ]
    komsu = "".join(f'<a href="{ilce_url(x[0])}">{escape(x[1])} havalandırma</a>' for x in ILCELER if x[3] == yaka and x[0] != s)
    g += f'<section class="bolum"><div class="kap"><div class="bolum-bas"><span class="etiket">{escape(yaka)} Yakası</span><h2>Yakın ilçeler</h2></div><div class="ilce-bulut">{komsu}</div></div></section>'
    g += sss_bolum(sss, f"{escape(a)} havalandırma hakkında sorular")
    g += cta_bant(a)
    return sablon({"path": ilce_url(s), "title": f"{a} Havalandırma | Baca, Davlumbaz, Klima | Bin-Kar",
                   "desc": f"{de} fabrika, restoran, otopark ve ofis havalandırması; baca-davlumbaz, klima, izolasyon ve sac kanal imalatı. Yerinde keşif: {FIRMA['tel_goster']}",
                   "yer": a, "area": {"@type": "AdministrativeArea", "name": f"{a}, İstanbul"}, "sss": sss,
                   "yol": [("Hizmet bölgeleri", "/hizmet-bolgeleri/"), (a, None)], "govde_html": g, "oncelik": "0.8",
                   "aktif": "bolge", "wa_metin": f"Merhaba, {a} için havalandırma keşfi istiyorum."})

def alt_sayfa(slug):
    _, b, k, ik, ac, ust = AHZ[slug]
    m = ALT_METIN[slug]
    ub = HZ[ust][1]
    g = hero(escape(m["h1"]), escape(m["giris"]), f"{escape(ub)} · {escape(k)}",
             ["İstanbul geneli yerinde keşif", "Ölçüye özel imalat", "Montaj ve çalıştırma"],
             f"Merhaba, {b} için bilgi almak istiyorum.", foto_slot="hero-" + slug, foto_alt=b)
    bol = ""
    for bas, maddeler in m["bolumler"]:
        li = "".join(f"<li>{ikon('kontrol')}<span>{x}</span></li>" for x in maddeler)
        bol += f'<div class="icerik-blok"><h2>{escape(bas)}</h2><ul class="tikli">{li}</ul></div>'
    g += f'<section class="bolum"><div class="kap iki-kolon genis">{bol}</div></section>'
    g += rehber_bolum(slug, b)
    gal = galeri_fotolari(slug + "-")
    if gal:
        g += f'<section class="bolum"><div class="kap">{galeri_html(gal, lambda x: b + " uygulaması")}</div></section>'
    kardes = [h[0] for h in ALT_HIZMETLER if h[5] == ust and h[0] != slug]
    g += f'''<section class="bolum gri"><div class="kap"><div class="bolum-bas"><span class="etiket">İlgili işler</span><h2>{escape(ub)} kapsamında diğer çözümler</h2></div>{alt_kartlari(kardes)}
<p class="orta"><a class="dugme dugme-mavi" href="/{ust}/">{escape(ub)} sayfasına git →</a></p></div></section>'''
    g += surec()
    g += f'<section class="bolum"><div class="kap"><div class="bolum-bas"><span class="etiket">Bölgeler</span><h2>{escape(b)}: hizmet verdiğimiz ilçeler</h2></div>{bolge_listesi()}</div></section>'
    g += sss_bolum(m["sss"])
    g += cta_bant()
    return sablon({"path": f"/{slug}/", "title": m["title"], "desc": m["desc"], "sss": m["sss"],
                   "yol": [(ub, f"/{ust}/"), (b, None)], "govde_html": g, "oncelik": "0.8",
                   "wa_metin": f"Merhaba, {b} için bilgi almak istiyorum."})

def hakkimizda_sayfasi():
    img = foto("atolye", "Bin-Kar Havalandırma atölyesi, İkitelli", "yuvarlak-foto") or foto("usta", f"{FIRMA['yetkili']}", "yuvarlak-foto")
    yan = img or f'''<div class="kutu kart-bilgi"><div class="logo">{LOGO}<span><b>BİN-KAR</b><small>Havalandırma</small></span></div>
<ul class="tikli"><li>{ikon("kontrol")}<span>Yetkili: {escape(FIRMA["yetkili"])}</span></li><li>{ikon("kontrol")}<span>Atölye: {escape(FIRMA["adres_ilce"])}</span></li><li>{ikon("kontrol")}<span>Hizmet alanı: İstanbul'un 39 ilçesi</span></li></ul></div>'''
    hz = "".join(f"<li>{ikon('kontrol')}<span><a href='/{s}/'>{escape(b)}</a></span></li>" for s, b, *_ in HIZMETLER)
    g = f'''<section class="sayfa-bas"><div class="kap"><span class="etiket">Hakkımızda</span><h1>Bin-Kar Havalandırma</h1>
<p>Isıtma, soğutma, havalandırma, klima, baca, izolasyon ve sac kaplama işlerini İkitelli'deki atölyemizden İstanbul'un her ilçesine götürüyoruz.</p></div></section>
<section class="bolum"><div class="kap iki-kolon"><div><span class="etiket">Biz kimiz?</span><h2>Keşiften montaja tek muhatap</h2>
<p>Bin-Kar Havalandırma'nın yetkilisi {escape(FIRMA["yetkili"])}. Keşif, ölçü, hazırlık ve montaj boyunca muhatabınız aynı kişi olur; sorularınızı doğrudan iletebilirsiniz.</p>
<p>Restoran mutfağından fabrikaya, otoparktan ofise kadar farklı mekânlarda çalışıyoruz. Her işte önce mekânı görüyor, havanın nereden girip nereden çıkacağını planlıyor, sonra kanal, fan ve menfezleri buna göre hazırlıyoruz.</p>
<h3>Yaptığımız işler</h3><ul class="tikli iki-sutun">{hz}</ul></div>{yan}</div></section>''' + surec() + cta_bant()
    return sablon({"path": "/hakkimizda/", "title": "Hakkımızda | Bin-Kar Havalandırma İkitelli, İstanbul",
                   "desc": f"Bin-Kar Havalandırma: yetkili {FIRMA['yetkili']}, atölye Küçükçekmece İkitelli. Isıtma, soğutma, havalandırma, klima, baca, izolasyon, sac kaplama.",
                   "aktif": "hakkimizda", "yol": [("Hakkımızda", None)], "govde_html": g, "oncelik": "0.5"})

def islerimiz_sayfasi(isler):
    g = f'''<section class="sayfa-bas"><div class="kap"><span class="etiket">İşlerimiz</span><h1>Sahadan uygulama fotoğrafları</h1>
<p>İstanbul'un farklı ilçelerinde yaptığımız havalandırma, baca, davlumbaz ve sac kanal işlerinden kareler.</p></div></section>
<section class="bolum"><div class="kap">{galeri_html(isler)}</div></section>''' + cta_bant()
    return sablon({"path": "/islerimiz/", "title": "İşlerimiz | Havalandırma ve Baca Uygulamaları | Bin-Kar",
                   "desc": "Bin-Kar Havalandırma'nın İstanbul'da yaptığı havalandırma, baca, davlumbaz ve sac kanal uygulamalarından fotoğraflar.",
                   "yol": [("İşlerimiz", None)], "govde_html": g, "oncelik": "0.6"})

def bolgeler_sayfasi():
    g = f'''<section class="sayfa-bas"><div class="kap"><span class="etiket">Hizmet bölgeleri</span><h1>İstanbul'da hizmet verdiğimiz ilçeler</h1>
<p>Avrupa ve Anadolu yakasındaki 39 ilçenin tamamında havalandırma, baca-davlumbaz, klima ve sac kanal işleri yapıyoruz. Atölyemiz Küçükçekmece İkitelli'de.</p></div></section>
<section class="bolum"><div class="kap">{bolge_listesi()}</div></section>
<section class="bolum gri"><div class="kap metin-dar">{"".join(f"<h2>{escape(b)}</h2><p>{escape(p)}</p>" for b, p in BOLGE_GIRIS)}</div></section>''' + cta_bant()
    return sablon({"path": "/hizmet-bolgeleri/", "title": "Hizmet Bölgeleri | İstanbul 39 İlçe Havalandırma | Bin-Kar",
                   "desc": "Bin-Kar Havalandırma İstanbul'un Avrupa ve Anadolu yakasındaki 39 ilçede havalandırma, baca, klima ve sac kanal hizmeti veriyor.",
                   "aktif": "bolge", "yol": [("Hizmet bölgeleri", None)], "govde_html": g})

def iletisim_sayfasi():
    from urllib.parse import quote
    adres = f'{FIRMA["adres_satir"]}, {FIRMA["adres_ilce"]}, {FIRMA["adres_il"]}'
    harita = "https://www.google.com/maps/search/?api=1&query=" + quote(adres)
    g = f'''<section class="sayfa-bas"><div class="kap"><span class="etiket">İletişim</span><h1>Bin-Kar Havalandırma iletişim</h1>
<p>Keşif randevusu, fiyat bilgisi ya da teknik soru için doğrudan arayabilir veya WhatsApp'tan yazabilirsiniz.</p></div></section>
<section class="bolum"><div class="kap iletisim-izgara">
<a class="iletisim-kart" href="tel:{FIRMA["tel"]}">{ikon("tel", "kart-ik")}<h2>Telefon</h2><p class="buyuk-yazi">{FIRMA["tel_goster"]}</p><p>{escape(FIRMA["yetkili"])}</p></a>
<a class="iletisim-kart" href="{wa_link("Merhaba, havalandırma için bilgi almak istiyorum.")}" rel="noopener"><span class="kart-ik wa-ik">{WA_SVG}</span><h2>WhatsApp</h2><p class="buyuk-yazi">Mesaj gönderin</p><p>Mekânın fotoğraflarını da ekleyebilirsiniz.</p></a>
<a class="iletisim-kart" href="{harita}" rel="noopener" target="_blank">{ikon("konum", "kart-ik")}<h2>Atölye adresi</h2><p>{escape(FIRMA["adres_satir"])}<br>{escape(FIRMA["adres_ilce"])} / {escape(FIRMA["adres_il"])}</p><p class="devam">Haritada aç →</p></a>
</div></section>
<section class="bolum gri"><div class="kap"><div class="harita"><iframe title="Bin-Kar Havalandırma konumu" loading="lazy" referrerpolicy="no-referrer-when-downgrade" src="https://www.google.com/maps?q={quote(adres)}&output=embed"></iframe></div></div></section>'''
    return sablon({"path": "/iletisim/", "title": "İletişim | Bin-Kar Havalandırma İkitelli, İstanbul",
                   "desc": f"Bin-Kar Havalandırma: {FIRMA['tel_goster']} · {FIRMA['adres_satir']}, Küçükçekmece İkitelli / İstanbul.",
                   "aktif": "iletisim", "yol": [("İletişim", None)], "govde_html": g, "oncelik": "0.6"})

def bulunamadi():
    g = f'''<section class="sayfa-bas"><div class="kap"><span class="etiket">404</span><h1>Aradığınız sayfa bulunamadı</h1>
<p>Sayfa taşınmış ya da kaldırılmış olabilir. <a href="/">Ana sayfaya</a> dönebilir veya doğrudan arayabilirsiniz: <a href="tel:{FIRMA["tel"]}">{FIRMA["tel_goster"]}</a></p></div></section>'''
    html = sablon({"path": "/404.html", "title": "Sayfa bulunamadı | Bin-Kar Havalandırma", "desc": "Sayfa bulunamadı.", "govde_html": g})
    SAYFALAR.pop()
    return html.replace('content="index,follow,max-image-preview:large"', 'content="noindex"')

# ---------- yazma ----------
def yaz(path, html):
    hedef = os.path.join(KOK, path.strip("/"), "index.html") if not path.endswith(".html") else os.path.join(KOK, path.strip("/"))
    os.makedirs(os.path.dirname(hedef), exist_ok=True)
    with open(hedef, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)

def temizle():
    for ad in os.listdir(KOK):
        if ad in ("_kaynak", ".git", ".gitignore", "README.md"):
            continue
        p = os.path.join(KOK, ad)
        shutil.rmtree(p) if os.path.isdir(p) else os.remove(p)

def main():
    global STIL_SURUM
    import hashlib
    css = open(os.path.join(KAYNAK, "stil.css"), encoding="utf-8").read()
    js = open(os.path.join(KAYNAK, "site.js"), encoding="utf-8").read()
    STIL_SURUM = hashlib.md5((css + js).encode()).hexdigest()[:8]
    temizle()
    os.makedirs(os.path.join(KOK, "assets"), exist_ok=True)
    open(os.path.join(KOK, "assets", "stil.css"), "w", encoding="utf-8", newline="\n").write(css)
    open(os.path.join(KOK, "assets", "site.js"), "w", encoding="utf-8", newline="\n").write(js)
    og = os.path.join(KAYNAK, "og-kapak.png")
    if os.path.exists(og):
        shutil.copy(og, os.path.join(KOK, "assets", "og-kapak.png"))
    open(os.path.join(KOK, "favicon.svg"), "w", encoding="utf-8").write(LOGO.replace('class="logo-im" ', 'xmlns="http://www.w3.org/2000/svg" '))

    yaz("/", ana_sayfa())
    for h in HIZMETLER:
        yaz(f"/{h[0]}/", hizmet_sayfasi(h[0]))
    for il in ILCELER:
        yaz(ilce_url(il[0]), ilce_sayfasi(il))
    for h in ALT_HIZMETLER:
        yaz(f"/{h[0]}/", alt_sayfa(h[0]))
    yaz("/hakkimizda/", hakkimizda_sayfasi())
    isler = galeri_fotolari("is-")
    if isler:
        yaz("/islerimiz/", islerimiz_sayfasi(isler))
    yaz("/hizmet-bolgeleri/", bolgeler_sayfasi())
    yaz("/iletisim/", iletisim_sayfasi())
    yaz("/404.html", bulunamadi())

    sm = "".join(f"<url><loc>{FIRMA['alan']}{p}</loc><lastmod>{BUGUN}</lastmod><priority>{o}</priority></url>\n" for p, o in SAYFALAR)
    open(os.path.join(KOK, "sitemap.xml"), "w", encoding="utf-8", newline="\n").write(
        f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{sm}</urlset>\n')
    open(os.path.join(KOK, "robots.txt"), "w", encoding="utf-8", newline="\n").write(
        ("User-agent: *\nDisallow: /\n" if NOINDEX else "User-agent: *\nAllow: /\n") + f"\nSitemap: {FIRMA['alan']}/sitemap.xml\n")
    open(os.path.join(KOK, "CNAME"), "w", encoding="utf-8").write("istanbulhavalandirma.com.tr\n")
    open(os.path.join(KOK, ".nojekyll"), "w").close()
    print(f"{len(SAYFALAR)} sayfa üretildi.")

STIL_SURUM = "0"
if __name__ == "__main__":
    main()
