# CHT — Centre d'Hémodialyse Témara

Site vitrine statique (HTML/CSS/JS, sans dépendance ni build) — français, darija, tamazight (tifinagh + latin).

## Structure
- `index.html` — page unique
- `assets/css/style.css` — styles (mobile-first)
- `assets/js/app.js` — traductions, choix de langue, menu, animations
- `assets/img/` — photo de façade, favicon

## Réglages rapides (dans `assets/js/app.js`)
- `const WA=""` → numéro WhatsApp du centre au format international sans « + » (ex. `2126XXXXXXXX`). Vide = bouton masqué.
- Textes : objets `T.fr`, `T.ary`, `T.zgh` (et `X` pour les ajouts).

## À valider par le centre avant mise en production
- Orthographe du prénom de la directrice médicale (Sofia / Safia)
- Services annoncés, liste des documents « dialyse de passage », FAQ
- Mentions légales : directeur de la publication, hébergeur
- Relecture des textes en tamazight par un locuteur natif

- Contenus repris de hemodialysetemara.com : conventions (CNOPS, CNSS, FAR, PPP), date d'ouverture, confort, e-mail, fax
- « Fauteuil » ou « lit » dans le déroulé d'une séance : les photos montrent des lits
- Tamazight : les textes ajoutés sont masqués (classe `.ntz`) en attendant une traduction

## Photos
Versions retouchées fournies par MAB (IA), d'après la galerie de hemodialysetemara.com, ramenées à deux formats (3:2 et 4:5) et étalonnées sur la palette du site (ciel vers le bleu acier, blancs bleutés, verts sauge, rose adouci). La ligne arabe de l'enseigne, déformée par l'IA, a été remplacée par celle de la photo d'origine sur `facade` et `partage`. Pas de photo d'équipe : l'IA avait redessiné les visages.

## Référencement
- Une page par langue : `/` (FR), `/ar/` (darija), `/zgh/` (tamazight), avec balises hreflang et canonical
- Textes pré-rendus dans le HTML (lisibles sans JavaScript par Google et les IA)
- Données structurées : MedicalClinic, FAQPage, WebSite ; `sitemap.xml`, `robots.txt`, `llms.txt`
- **Aperçu** : `PREVIEW = True` dans `tools/build_seo.py` → pages en `noindex`. Pour la mise en ligne officielle : passer à `False`, relancer `python3 tools/build_seo.py`, puis déclarer le site dans Google Search Console et l'ajouter à la fiche Google Business du centre.
- Pour modifier un texte : `tools/T.json` puis relancer le script.

## Publication
GitHub Pages : *Settings → Pages → Deploy from a branch → `main` / root*.
