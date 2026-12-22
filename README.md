# CHT — Centre d'Hémodialyse Témara

Site vitrine statique (HTML/CSS/JS, sans dépendance ni build) — français, darija, tamazight (tifinagh + latin).

## Structure
- `index.html` — page unique
- `assets/css/style.css` — styles (mobile-first)
- `assets/js/app.js` — traductions, choix de langue, menu, animations
- `assets/img/` — photos (grand format + `-800` pour mobile), favicon

## Réglages rapides (dans `assets/js/app.js`)
- `const WA=""` → numéro WhatsApp du centre au format international sans « + » (ex. `2126XXXXXXXX`). Vide = bouton masqué.
- Textes : objets `T.fr`, `T.ary`, `T.zgh` (et `X` pour les ajouts).

## À valider par le centre avant mise en production
- Orthographe du prénom de la directrice médicale (Sofia / Safia)
- Services annoncés, liste des documents « dialyse de passage », FAQ
- Mentions légales : directeur de la publication, hébergeur
- Relecture des textes en tamazight par un locuteur natif

- Contenus repris de hemodialysetemara.com (photos de 2017) : conventions (CNOPS, CNSS, FAR, PPP), horaires, équipements, salariés visibles sur la photo d'équipe
- Tamazight : les textes ajoutés s'affichent en français en attendant une traduction

## Photos
Versions retouchées fournies par MAB (IA), d'après la galerie de hemodialysetemara.com. La ligne arabe de l'enseigne, déformée par l'IA, a été remplacée par celle des photos d'origine sur `facade`, `facade-rue` et `partage`. Les visages de `equipe` ont été redessinés par l'IA : à valider par les personnes concernées.

## Référencement
- Une page par langue : `/` (FR), `/ar/` (darija), `/zgh/` (tamazight), avec balises hreflang et canonical
- Textes pré-rendus dans le HTML (lisibles sans JavaScript par Google et les IA)
- Données structurées : MedicalClinic, FAQPage, WebSite ; `sitemap.xml`, `robots.txt`, `llms.txt`
- **Aperçu** : `PREVIEW = True` dans `tools/build_seo.py` → pages en `noindex`. Pour la mise en ligne officielle : passer à `False`, relancer `python3 tools/build_seo.py`, puis déclarer le site dans Google Search Console et l'ajouter à la fiche Google Business du centre.
- Pour modifier un texte : `tools/T.json` puis relancer le script.

## Publication
GitHub Pages : *Settings → Pages → Deploy from a branch → `main` / root*.
