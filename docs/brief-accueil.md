# Brief — améliorer la page d'accueil de logiciel-coiffeur.fr

- **Chantier Orca :** `amelioration-site` (branche `baptgloux09-sys/amelioration-site`), dépôt `/home/dixo/projets/logiciel-coiffeur`
- **Date :** 2026-12-28
- **Demandeur :** Baptiste
- **Rôle de l'agent :** regarder la page d'accueil, donner son avis, puis l'améliorer dans la branche. Pas de commit final sans relecture. Ne pas toucher à `main`.

## 1. Le contexte

`logiciel-coiffeur.fr` est un site comparatif indépendant sur les logiciels pour salons de coiffure. En ligne aujourd'hui :

- `/` — page d'accueil (petite : hero, un lien vers le comparatif, un bloc caisse, un « bientôt »)
- `/meilleur-logiciel-coiffeur/` — comparatif 2026 de 7 logiciels (Qarte, Agendy, Lumisca, Softalon, Booksy, Planity, Treatwell)
- `/logiciel-caisse-coiffeur/` — guide caisse NF525

Le site est statique (HTML + une feuille `assets/style.css`), sur GitHub Pages. Pas de JavaScript, pas de police externe, pas d'image lourde. Objectif de légèreté : rester sous ~30 Ko de HTML + ~10 Ko de CSS par page.

## 2. La référence : quel-canape.fr

Site de comparatif construit par des agents IA, que Baptiste a montré. À analyser en s'en inspirant, sans le copier.

Ce qui fait sa force (à reprendre dans l'esprit) :
- une accroche chiffrée (nombre de modèles analysés, comparatif indépendant depuis 2021) ;
- une **recherche** dans le hero (« Ex. : canapé d'angle gris moins de 800 € ») ;
- une **navigation par critères** (par forme, usage, confort, taille, prix, marque…) ;
- des **classements** avec des compteurs par catégorie ;
- une vraie densité de contenu, mais rangée en cartes lisibles ;
- une page « Comment on note » : la méthode est affichée.

Ce qu'on ne peut pas transposer : eux ont 2 107 modèles et 7 529 formats. Nous avons **7 logiciels** et **3 pages**. Donc pas de faux compteurs, pas de milliers de pages : notre équivalent, c'est le nombre de logiciels, de critères comparés, de prix relevés et de questions traitées.

## 3. La demande

Dans la branche :

1. **D'abord un avis** — maximum 15 lignes, dans le compte rendu : ce qui ne va pas dans la page d'accueil actuelle par rapport à quel-canape.fr, ce que tu gardes, ce que tu changes. Sois franc, pas besoin de flatter.
2. **Ensuite la nouvelle page d'accueil** (`index.html`), avec l'existant `assets/style.css` (complété si besoin). Pistes, à toi de juger :
   - hero clair avec le titre, une phrase de promesse et 2 boutons (comparatif, caisse) ;
   - ligne de preuve : « 7 logiciels comparés · prix relevés le 28/12/2026 · 4 logiciels à 0 % » ;
   - les 3 logiciels de tête en cartes (Qarte, Agendy, Softalon) avec prix et lien vers leur fiche ;
   - les 2 guides (comparatif, caisse) ;
   - « Par besoin » (sans commission, caisse NF525, coiffeur seul, à domicile…) avec pictos SVG ;
   - un bloc « Comment on travaille » (prix relevés et datés, lien à indiquer en « bientôt ») ;
   - les pages à venir (« agenda/réservation », « coiffeur à domicile », « barbier ») ;
   - pas de faux chiffres, pas de faux avis, pas de notation inventée.

## 4. Contraintes non négociables

- **Ne pas modifier** : les textes, prix, liens (dont le lien affilié Softalon `https://www.softalon.com/?ref=VO0T3OXV`), `sitemap.xml`, `robots.txt`, `llms.txt`, `CNAME`, `data/logiciels.json`, ni les pages `meilleur-logiciel-coiffeur/` et `logiciel-caisse-coiffeur/`.
- **Pas** de JavaScript, pas de framework, pas de CDN, pas de police externe, pas de cookies, pas d'image binaire (SVG dans le HTML autorisés).
- **Tout le contenu utile doit être dans le HTML** (les IA et Google lisent le HTML).
- Liens de la home : uniquement `/meilleur-logiciel-coiffeur/`, `/logiciel-caisse-coiffeur/`, les ancres des pages existantes, ou `#` pour « bientôt » (jamais de lien mort).
- Style : garder la palette violet / ivoire, la typographie system-ui + titres serif, le mobile d'abord (375 px) et le grand écran (1280 px). Accessible : contrastes, `alt`/aria si nécessaire.
- Captures ou vérifications : donne dans le compte rendu le poids final de `index.html` et du CSS, et vérifie qu'aucune ressource externe n'est chargée.
- Ne pas commit sans le dire : laisse les modifications dans la branche, Dixo relit le diff et Baptiste fusionne.

## 5. Livrable attendu dans le compte rendu

- l'avis (15 lignes max) sur l'accueil actuel vs quel-canape.fr ;
- la structure retenue en 5 puces ;
- la liste des fichiers modifiés ;
- le poids de la page ;
- ce qui reste à faire (ex. captures d'écran à ajouter plus tard).
