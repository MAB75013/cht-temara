# CHT — Centre d'Hémodialyse Témara

Site vitrine statique (HTML/CSS/JS, sans dépendance ni build) — français, darija, tamazight (tifinagh + latin).

## Structure
- `index.html`, `ar/`, `zgh/` : pages générées, ne pas les modifier à la main
- `tools/template.html` : structure de la page ; `tools/T.json` : textes ; `tools/build_seo.py` : génération
- `assets/css/style.css` — styles (mobile-first)
- `assets/js/app.js` — traductions, choix de langue, menu, animations
- `assets/img/` : photos (voir « Photos »), favicon

## Réglages rapides (dans `assets/js/app.js`)
- `const WA=""` → numéro WhatsApp du centre au format international sans « + » (ex. `2126XXXXXXXX`). Vide = bouton masqué.
- Textes : objets `T.fr`, `T.ary`, `T.zgh` (et `X` pour les ajouts).

## À valider par le centre avant mise en production
- Jours et heures d'ouverture ; conventions (la CNOPS a été transférée à la CNSS, loi 54-23)
- Logo : étoile de l'en-tête ou emblème CHT du hall
- Photo du secrétariat : retirée de la galerie en attendant l'accord des deux salariées
- Orthographe du prénom de la directrice médicale (Sofia / Safia)
- Services annoncés, liste des documents « dialyse de passage », FAQ
- Mentions légales : directeur de la publication
- Relecture des textes en tamazight par un locuteur natif

- Contenus repris de hemodialysetemara.com : conventions (CNOPS, CNSS, FAR, PPP), date d'ouverture, confort, e-mail, fax
- « Fauteuil » ou « lit » dans le déroulé d'une séance : les photos montrent des lits
- Tamazight : les textes ajoutés sont masqués (classe `.ntz`) en attendant une traduction

## Photos
Style commun : lumière de fin de journée, hautes lumières dorées, ombres bleu nuit, matières et gestes plutôt que sourires de banque d'images. Seul le portrait est en noir et blanc.

**Le centre** (`jardin`, `salle-dialyse`, `salle-haut`, `hall`, `facade`, `directrice`) : versions retouchées fournies par MAB, d'après hemodialysetemara.com. La ligne arabe de l'enseigne, déformée par l'IA, a été remplacée par celle de la photo d'origine sur `facade` et `partage`. Pas de photo d'équipe sans version fidèle des visages.

**Images d'ambiance** (`ambiance-*`, `zellige-*`) : elles ne montrent ni le centre, ni son équipe, ni ses patients.
- `ambiance-olivier` : Angèle Kamp, https://unsplash.com/photos/Frs2rFxGjec (licence Unsplash, usage commercial permis)
- `ambiance-mains` : National Cancer Institute, https://unsplash.com/photos/person-wearing-gold-wedding-band-BxXgTQEw1M4 (licence Unsplash)
- `zellige-large`, `zellige-haut` : image de synthèse, `tools/zellige.py` (Blender, `pip install bpy`)

## Référencement
- Une page par langue : `/` (FR), `/ar/` (darija), `/zgh/` (tamazight), avec balises hreflang et canonical
- Textes pré-rendus dans le HTML (lisibles sans JavaScript par Google et les IA)
- Données structurées : MedicalClinic, FAQPage, WebSite ; `sitemap.xml`, `robots.txt`, `llms.txt`
- **Aperçu** : `PREVIEW = True` dans `tools/build_seo.py` → pages en `noindex`. Pour la mise en ligne officielle : passer à `False`, relancer `python3 tools/build_seo.py`, puis déclarer le site dans Google Search Console et l'ajouter à la fiche Google Business du centre.
- Pour modifier un texte : `tools/T.json` puis relancer le script.

## Publication
GitHub Pages : *Settings → Pages → Deploy from a branch → `main` / root*.
