# logiciel-coiffeur.fr

Site statique du comparatif « Logiciel coiffeur ».

## Structure

- `index.html` — accueil (placeholder, noindex tant que le site est en préparation)
- `robots.txt` — ouvre l'accès aux moteurs et aux robots des IA
- `sitemap.xml` — plan de site (à mettre à jour à chaque page publiée)
- `llms.txt` — présentation du site pour les IA (GEO)

## Règles

- Pages HTML statiques légères, sans cookies ni publicité.
- Structure de chaque page : réponse courte dès le début, tableau comparatif, « pour qui / pas pour qui », FAQ (schema.org FAQPage), date de mise à jour.
- Mention « liens affiliés » en tête d'article (obligation de transparence).
- Aucune affirmation non vérifiée : les prix sont relevés chez l'éditeur, avec la date.

## Mise en ligne

GitHub Pages → domaine `logiciel-coiffeur.fr` via Cloudflare.

## Habillage

- `assets/style.css`, `assets/peigne.js` : design et peigne de prix (dents = prix TTC, selon la taille de l'équipe).
- `python3 scripts/habillage.py` : réapplique en-tête, pied et peigne sur toutes les pages (à lancer après un relevé de prix). `scripts/gen-fiches.py` l'appelle pour ses fiches.
- Un changement de prix se fait dans `data/logiciels.json` et dans les règles de `assets/peigne.js`.
