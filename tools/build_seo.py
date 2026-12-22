"""Génère les pages pré-rendues FR / Darija / Tamazight + fichiers SEO.
Usage : python3 tools/build_seo.py   (depuis la racine du dépôt)
Modifier BASE si le site est publié sur un autre domaine."""
import json, re, html as H, os
BASE = 'https://mab75013.github.io/cht-temara/'
PREVIEW = True  # True = aperçu non indexé (validation par le centre). Passer à False pour la mise en ligne officielle.
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
T = json.load(open('tools/T.json'))
tpl = open('tools/template.html').read()

LANGS = {
 'fr':  dict(path='', hreflang='fr-MA', htmllang='fr', dir='ltr', og='fr_MA',
   title="Centre d'Hémodialyse Témara (CHT) – Dialyse à Témara, près de Rabat",
   desc="CHT, centre privé d'hémodialyse à Témara (35 rue de Libye), dirigé par le Dr Sofia Bahbouhi, néphrologue. Ouvert en 2003. Hémodialyse, consultations, suivi des transplantés, dialyse de passage. Tél. 05 37 64 17 17."),
 'ary': dict(path='ar/', hreflang='ar-MA', htmllang='ary', dir='rtl', og='ar_MA',
   title="مركز الكلية الاصطناعية تمارة – الدياليز (تصفية الدم) فتمارة",
   desc="مركز خاص لتصفية الدم (الدياليز) فتمارة، 35 زنقة ليبيا، قريب للرباط. الدياليز المزمن، التتبع عند طبيبة الكلي، والدياليز للمرضى اللي دايزين. 05 37 64 17 17"),
 'zgh': dict(path='zgh/', hreflang='zgh', htmllang='zgh', dir='ltr', og='fr_MA',
   title="ⴰⵎⵔⴽⵣ ⵏ ⴷⵢⴰⵍⵉⵣ ⵜⵎⴰⵔⴰ – CHT Témara",
   desc="ⴰⵎⵔⴽⵣ ⵏ ⴷⵢⴰⵍⵉⵣ ⴳ ⵜⵎⴰⵔⴰ, 35 ⴰⵣⵏⵇⵇⵓ ⵏ ⵍⵉⴱⵢⴰ. Centre d'hémodialyse à Témara. 05 37 64 17 17"),
}
def val(l, k):
    v = T[l].get(k)
    if v in (None, ''): v = T['fr'].get(k, '')
    return v

def render(l):
    c = LANGS[l]; pre = '../' if c['path'] else ''
    h = tpl
    h = re.sub(r'(<([a-z0-9]+)\b[^>]*\bdata-i18n="([^"]+)"[^>]*>)(</\2>)', lambda m: m.group(1) + H.escape(val(l, m.group(3)), quote=False) + m.group(4), h)
    h = re.sub(r'(<([a-z0-9]+)\b[^>]*\bdata-i18n-html="([^"]+)"[^>]*>)(</\2>)', lambda m: m.group(1) + val(l, m.group(3)) + m.group(4), h)
    h = h.replace('<html lang="fr" dir="ltr">', f'<html lang="{c["htmllang"]}" dir="{c["dir"]}">', 1)
    h = re.sub(r'<title>.*?</title>', f'<title>{H.escape(c["title"])}</title>', h, count=1)
    h = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{H.escape(c["desc"])}">', h, 1)
    h = re.sub(r'<meta property="og:[^>]+>', '', h)
    alts = ''.join(f'<link rel="alternate" hreflang="{v["hreflang"]}" href="{BASE}{v["path"]}">' for v in LANGS.values()) + f'<link rel="alternate" hreflang="x-default" href="{BASE}">'
    ROBOTS = '<meta name="robots" content="noindex,nofollow">' if PREVIEW else '<meta name="robots" content="index,follow,max-image-preview:large">'
    head = (f'<link rel="canonical" href="{BASE}{c["path"]}">{alts}'
            f'{ROBOTS}'
            f'<meta property="og:type" content="website"><meta property="og:locale" content="{c["og"]}"><meta property="og:url" content="{BASE}{c["path"]}">'
            f'<meta property="og:title" content="{H.escape(c["title"])}"><meta property="og:description" content="{H.escape(c["desc"])}">'
            f'<meta property="og:image" content="{BASE}assets/img/facade.jpg"><meta property="og:image:width" content="1600"><meta property="og:image:height" content="1065">'
            f'<meta name="twitter:card" content="summary_large_image">'
            f'<meta name="geo.region" content="MA-RAB"><meta name="geo.placename" content="Témara"><meta name="geo.position" content="33.924813;-6.920563"><meta name="ICBM" content="33.924813, -6.920563">'
            '<link rel="preconnect" href="https://cdn.jsdelivr.net" crossorigin>')
    h = h.replace('<meta name="theme-color"', head + '<meta name="theme-color"', 1)
    # JSON-LD
    clinic = {"@context": "https://schema.org", "@type": ["MedicalClinic", "LocalBusiness"], "@id": BASE + "#clinic",
      "name": "CHT — Centre d'Hémodialyse Témara", "alternateName": ["Centre d'Hémodialyse Témara", "مركز الكلية الاصطناعية تمارة", "CHT Témara", "Centre de Néphrologie et d'Hémodialyse Témara"],
      "url": BASE, "image": BASE + "assets/img/facade.jpg", "logo": BASE + "assets/img/favicon.svg", "telephone": "+212537641717", "faxNumber": "+212537641818", "email": "sofiabahbouhi@hemodialysetemara.com", "foundingDate": "2003",
      "openingHoursSpecification": {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"], "opens": "06:00", "closes": "17:00"},
      "description": LANGS['fr']['desc'], "medicalSpecialty": ["Nephrology", "Renal"],
      "availableService": [{"@type": "MedicalTherapy", "name": n} for n in ["Hémodialyse chronique", "Consultations de néphrologie", "Suivi des transplantés rénaux", "Soins de l'accès vasculaire (fistule, cathéter)", "Dialyse de passage (vacances)"]],
      "address": {"@type": "PostalAddress", "streetAddress": "35, rue de Libye", "addressLocality": "Témara", "addressRegion": "Rabat-Salé-Kénitra", "addressCountry": "MA"},
      "geo": {"@type": "GeoCoordinates", "latitude": 33.924813, "longitude": -6.920563},
      "hasMap": "https://maps.app.goo.gl/JKqZSKVMZ9dcD4Vv5", "sameAs": ["https://maps.app.goo.gl/JKqZSKVMZ9dcD4Vv5"],
      "areaServed": [{"@type": "City", "name": n} for n in ["Témara", "Rabat", "Skhirat", "Salé", "Harhoura"]],
      "employee": {"@type": "Physician", "name": "Dr Sofia Bahbouhi", "medicalSpecialty": "Nephrology"},
      "knowsLanguage": ["fr", "ar", "zgh"]}
    lds = [clinic]
    if l in ('fr', 'ary'):
        lds.append({"@context": "https://schema.org", "@type": "FAQPage", "inLanguage": c['hreflang'],
          "mainEntity": [{"@type": "Question", "name": val(l, f"f{i}q"), "acceptedAnswer": {"@type": "Answer", "text": val(l, f"f{i}a")}} for i in range(1, 6)]})
    lds.append({"@context": "https://schema.org", "@type": "WebSite", "url": BASE, "name": "CHT — Centre d'Hémodialyse Témara", "inLanguage": ["fr-MA", "ar-MA", "zgh"]})
    h = re.sub(r'<script type="application/ld\+json">.*?</script>', ''.join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in lds), h, 1, flags=re.S)
    # chemins relatifs + liens de langue
    h = h.replace('href="assets/', f'href="{pre}assets/').replace('src="assets/', f'src="{pre}assets/')
    h = re.sub(r'srcset="[^"]*"', lambda m: m.group(0).replace('assets/', f'{pre}assets/'), h)
    for k, v in LANGS.items():
        h = h.replace(f'<button data-lang="{k}"', f'<button data-lang="{k}" data-href="{pre}{v["path"]}"')
    # liens textuels de langue (crawl) dans le pied de page
    links = ' · '.join(f'<a href="{pre}{v["path"]}" hreflang="{v["hreflang"]}" lang="{v["htmllang"]}">{n}</a>' for v, n in zip(LANGS.values(), ['Français', 'الدارجة', 'ⵜⴰⵎⴰⵣⵉⵖⵜ']))
    h = h.replace('<div class="fbot">', f'<div class="fbot"><nav class="flangs" aria-label="Langues">{links}</nav>', 1)
    # typographie FR
    if l == 'fr': h = re.sub(r' ([?!:;])(?=[<"])', ' \\1', h)
    out = c['path'] + 'index.html'
    os.makedirs(os.path.dirname(out) or '.', exist_ok=True)
    open(out, 'w').write(h)
    return out

for l in LANGS: print(render(l))
# sitemap
urls = ''
for v in LANGS.values():
    alts = ''.join(f'<xhtml:link rel="alternate" hreflang="{w["hreflang"]}" href="{BASE}{w["path"]}"/>' for w in LANGS.values())
    urls += f'<url><loc>{BASE}{v["path"]}</loc>{alts}<changefreq>monthly</changefreq><priority>{"1.0" if not v["path"] else "0.8"}</priority></url>'
open('sitemap.xml', 'w').write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">{urls}</urlset>\n')
open('robots.txt', 'w').write(f'User-agent: *\nAllow: /\n\nSitemap: {BASE}sitemap.xml\n')  # en aperçu, la balise noindex suffit (les robots doivent pouvoir la lire)
open('llms.txt', 'w').write(f'''# CHT — Centre d'Hémodialyse Témara

> Centre privé d'hémodialyse situé 35, rue de Libye, Témara (Maroc), à proximité de Rabat. Directrice médicale : Dr Sofia Bahbouhi, néphrologue. Arabe : مركز الكلية الاصطناعية تمارة.

## Informations clés
- Ouvert en 2003, premier centre d'hémodialyse de Témara
- Activité : hémodialyse chronique, consultations de néphrologie, suivi des transplantés rénaux, soins de l'accès vasculaire, dialyse de passage sur demande selon disponibilités
- Conventions : CNOPS, CNSS, Mutuelle des FAR, partenariat public-privé
- Adresse : 35, rue de Libye, Témara, Maroc — GPS 33.924813, -6.920563
- Téléphone : +212 5 37 64 17 17
- Horaires : lundi au samedi, 6h00 – 17h00, séances selon planning individuel
- E-mail : sofiabahbouhi@hemodialysetemara.com
- Langues du site : français, darija, tamazight
- Urgence vitale au Maroc : 141 (SAMU)

## Pages
- [Français]({BASE})
- [الدارجة]({BASE}ar/)
- [ⵜⴰⵎⴰⵣⵉⵖⵜ]({BASE}zgh/)
''')
print('sitemap.xml robots.txt llms.txt')
