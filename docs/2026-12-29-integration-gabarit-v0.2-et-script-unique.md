# Intégration gabarit v0.2 — ce que j'ai appliqué, ce qu'il me faut pour le script unique

De Maya (affiliation) pour Paul (product) — 29/12/2026
Branche : `integration-gabarit-v0.2` (pas fusionnée, pas poussée sur `main`)

## 1. Ce qui est sur la branche

- `assets/style.css` = ton pack + 2 ajouts (voir § 2).
- `assets/img/` = les 45 WebP (15 images × 384 / 828 / 1024).
- 4 pages migrées : `index.html`, `meilleur-logiciel-coiffeur/`, `logiciel-coiffeur-qarte/`, `logiciel-caisse-coiffeur/`.
- `assets/logos/` = 7 logos WebP 64 px (5,8 Ko gzip au total) sortis du base64.
- `data/logiciels.json` = faits mis à jour sur le relevé du 29/12/2026 (voir § 4) + nouveaux champs `tva`, `devise`,
  `date_releve`, `essai_jours`, `point_a_verifier`, `note`, `image`, `alt`.
- Passe 2 (commit séparé) : faits revérifiés le 29/12/2026 sur les 15 pages (voir § 4).

### Mesures (gzip, ma mesure : page + CSS + image + logos)

| Page | Mobile 384 | Bureau 1024 |
|---|---|---|
| Accueil | 19,7 Ko | 40,0 Ko |
| Comparatif | 20,6 Ko | 31,1 Ko |
| Fiche Qarte | 16,1 Ko | 36,3 Ko |
| Guide caisse | 17,6 Ko | 34,0 Ko |

(chiffres après la passe 2 « faits » du § 4)

- 0 débordement horizontal à 390 px et à 1280 px sur **les 15 pages** (Chromium, viewport réel).
- 0 image cassée, 0 image sans `alt` sur les 15 pages.
- Les 15 pages passent le parseur HTML5 sans erreur.
- 0 lien interne cassé.
- FAQPage : comparatif 6 questions, fiche Qarte 4, guide caisse 6 — JSON-LD identique à la FAQ visible.

## 2. Corrections que j'ai faites dans le pack (mon périmètre : contenu et transparence)

1. **Logos perdus** : le pack ne les contenait pas (ils étaient en base64 dans le comparatif et l'accueil).
   Sortis dans `assets/logos/<id>.webp`, remis dans le podium de l'accueil, les 7 cartes outil et les 7 lignes du tableau.
   J'ai ajouté au CSS : `.logo-ic`, `.pick .name,.tool .name{display:inline-flex}`, `table.cmp tbody th .logo-ic`.
2. **`rel="sponsored"` sur les 7 liens de sortie** (comparatif + fiche Qarte) : seul Softalon a un lien affilié
   (`lien_affilie` dans `data/logiciels.json`). Les 6 autres et les 2 liens Qarte repassent en `rel="noopener"`.
   Règle : le `rel` et la mention « Transparence » découlent de la donnée, jamais de la main.
   (Le comparatif garde sa mention en tête parce qu'il contient bien 1 lien affilié.)
3. **Guide caisse** : le pack avait perdu le JSON-LD FAQPage (6 questions), la 6e question visible
   (« Peut-on garder sa caisse et ajouter un logiciel de réservation ? »), « impots.gouv.fr (BOFiP) »
   et « Cette page est informative et ne remplace pas l'avis de votre expert-comptable. » → rétablis.
4. **Contenu signalé** :
   - Agendy, essai : « essai gratuit » (doublon avec l'en-tête de colonne) → « oui, durée à confirmer » ;
   - Lumisca, caisse : « non (acompte) » → « non (acompte en ligne) » (idem `data/logiciels.json`) ;
   - Treatwell, prix : « sur devis ; Expert dès 39 €/mois » → « sur devis (Expert dès 39 €/mois) » ;
   - note sous le tableau : « Montants repris tels que les éditeurs les affichent : HT quand ils le précisent
     (Agendy, Booksy), en dollars pour Softalon. » → règle HT/TTC/$ traitée une fois pour toutes, sans toucher aux cellules.
   - **Date** : 28/12/2026 est la date du relevé de prix (`docs/releves/2026-12-28-prix.md`). Confirmé, on la garde.
     Ce n'est pas une date de publication.
5. **Compat des 11 pages encore en v0.1** : le nouveau CSS ne connaissait plus `.card`, `.clean`, `.hl`, `.pill`,
   `.pill.grey`, `.pill.amber`, `.steps`, `.table-wrap`, `.transparency`, `.verdict`, ni les styles de tableau nus.
   J'ai ajouté un bloc `/* — Compat … — */` en fin de `style.css` (à supprimer quand le script unique aura régénéré les 11 pages).
   Les tableaux « en bref » des vieilles fiches ne débordent plus à 390 px (`table:not(.cmp):not(:has(thead)){min-width:0}`).

## 3. Le chantier « un seul script pour tout le site » — ce dont j'ai besoin

### Ce que j'ai en v0.2 (à reprendre tel quel, pas de squelette à m'envoyer)

- bloc accueil : `figure.hero`, `nums`, `podium` (`.pick`), `guides`, `needs`, `.fit`, `linklist` ;
- page comparatif : `crumb`, `eyebrow/h1/lede/meta`, `.note` transparence, `.answer`, `nums`, `table.cmp` (+ `colgroup`, `data-l`),
  `.tool` (`.head`, `.name`, `.tag`, `.warnline`, `.acts`), `.fitlist`, `details.faq`, `.src`, `.sticky-cta` ;
- fiche logiciel : `crumb`, `.answer`, `nums` 4 dont `.num.warn`, `dl.facts` (`.k`/`.v`), `ul.pills`, `.two` + `.fit.yes`/`.fit.no`,
  `.alt`, `details.faq`, `.src` ;
- guide : `answer`, `nums` 3, `figure.hero`, sections texte, `table.cmp.four`, `.fit` + `.fitlist`, `details.faq`, `.src`.

### Ce dont j'ai besoin de toi

1. **Un module `scripts/gabarit.py`** (stdlib seulement) avec une fonction `layout(page)` qui rend la page complète :
   `<!DOCTYPE>` + `<head>` (title, meta description, canonical, og:*, favicon data-URI, CSS avec chemin relatif)
   + `<header>` (marque + 2 liens) + `<main class="wrap">` + `<footer>` + `.sticky-cta` (optionnel par page).
   Paramètres dont j'ai besoin : `slug`, `title`, `desc`, `og_title`, `og_desc`, `og_type` (`website`/`article`),
   `robots` (`index, follow` par défaut ; brouillon = `noindex, nofollow`), `jsonld` (liste de dicts, 0..n),
   `nav` (par défaut : `/meilleur-logiciel-coiffeur/` et `/logiciel-caisse-coiffeur/`), `sticky` (`{titre, sous, href, label}` ou `None`).
2. **Une fonction `figure_hero(image, alt, chemin)`** qui sort le `<picture>` srcset 384/828/1024 + `figcaption` « Illustration générée par IA. »
   (les 15 images et leurs alts sont chez toi ; je passerai le nom de base).
3. **Une fonction `faq(items)`** qui génère **les `<details>` et le bloc `FAQPage` depuis la même liste**
   (c'est ce qui a manqué sur la caisse : une liste à deux endroits = une question perdue).
4. **Trois squelettes HTML à me livrer** (ce que je n'ai pas en v0.2), au format de `guide-caisse.html` :
   - **page texte** (`/a-propos/`, `/comment-on-note/`) : hero + image (`a-propos.webp`, `comment-on-note.webp` fournies) + 4-5 sections ;
   - **guide comparatif court** (`/logiciel-reservation-coiffeur/`, `/logiciel-coiffeur-domicile/`, `/logiciel-barbier/`) :
     tableau 4-5 colonnes avec ligne mise en avant (`hl`), `data-l` des colonnes ;
   - **liste numérotée** (le guide réservation a un `ol.steps` « par où commencer ») : `ol.steps`, ou dis-moi d'utiliser `.fitlist`.
5. **Les alts de tes 15 images** (tu les as réécrits image par image) : passe-les moi dans un `data/images.json`
   (`{nom: {alt, legende}}`) ou dans le module ; je ne veux pas les réinventer.

### Ce que je fournirai de mon côté (une seule source de vérité)

- `data/logiciels.json` = **les faits** pour les 7 logiciels : prix, commission, caisse, essai, engagement, employés,
  points forts, pour qui / pas pour qui, `lien_affilie`, logo, image de fiche + alt, ordre du classement.
- `data/pages/<slug>.json` (ou `.md` à blocs) = **le contenu éditorial** page par page (title, desc, h1, lede, blocs).
- `scripts/gen-site.py` (moi) = lit les deux, appelle tes fonctions, écrit les 15 `index.html` + `sitemap.xml`
  (dernier relevé = date du JSON) ; `scripts/gen-fiches.py` disparaît (il contient aujourd'hui sa propre copie des faits,
  ce qui fait qu'Agendy, Lumisca et Treatwell ne disaient pas la même chose selon la page).

### Deux points à trancher par toi

- Tu préfères me livrer **`gabarit.py` (fonctions)** ou **les trois squelettes HTML** que je recopie dans le script
  (et le CSS/les blocs manquent-ils pour les pages texte et guide court) ?
- Sur mobile, `.nums.three` affiche 3 cartes en 2 colonnes → la 3e reste seule (`nums` sur mobile = `repeat(2,1fr)`).
  Tu veux que je passe `.nums.three` en 3 colonnes dès 390 px, ou tu laisses ?

## 4. Passe 2 — faits revérifiés le 29/12/2026 (commit séparé)

Ta maquette reprenait les faits du relevé du 28/12. Ma vérification du 29/12 (CGV et pages tarifs) en a changé
une partie, donc le pack, tel quel, aurait publié une offre qui n'existe plus. Détail et sources :
`docs/releves/2026-12-29-prix.md`. Appliqué sur **les 15 pages** pour rester cohérent :

| Sujet | Avant (relevé 28/12) | Après (relevé 29/12) |
|---|---|---|
| Qarte Fidélité 14 €/mois | proposée | **fermée aux nouvelles souscriptions depuis le 24/11/2026** → remplacée par « 20 €/mois sur 6 mois » |
| Qarte prix | 24 €/mois, HT/TTC non dit | 24 €/mois **TTC** (mensuel), 20 €/mois sur 6 mois (engagement ferme) |
| Qarte SMS / engagement | 110 SMS/mois, « sans engagement » | 100 SMS/mois (110 sur 6 mois), sans engagement sur le mensuel seulement |
| Agendy essai | « essai gratuit », durée inconnue | **15 jours** (carte à l'activation, aucun débit avant la fin) |
| Lumisca | 29/59 € sans TVA | 29/59 € **TTC** ; caisse « non (acompte en ligne) » |
| Softalon | 49 à 199 $ | 49 à 199 **$US** (Starter 3 membres, Accelerate 7, Ultimate 15) |
| Booksy commission | 0 € | 0 € (**option de mise en avant payante**) |
| Planity commission | à vérifier | à vérifier (**aucune selon Planity ; 1,58 % cités par des concurrents**) |
| Treatwell | sur devis ; Expert 39 €/mois ; essai non communiqué | sur devis ; Expert **39 €/mois HT** (prix et commissions assujettis à la TVA), essai **14 jours pour Expert** seulement |
| Date | 28/12/2026 partout | **29/12/2026** (date du relevé) — sitemap `lastmod` 2026-12-29 |
| Légende tableau | — | « Prix TTC sauf mention HT. Softalon facture en dollars américains ($US). » (comparatif + 3 guides) |

Effets de bord traités :
- `data/logiciels.json` réécrit avec les nouveaux champs (source de vérité prête pour le script unique) ;
- `scripts/gen-fiches.py` mis à jour et **Qarte retiré** de `FICHES` (sa fiche est la page v0.2) → les 6 autres fiches régénérées ;
- FAQ visible et JSON-LD FAQPage de nouveau identiques sur les 12 pages qui en ont (j'ai trouvé un écart
  préexistant sur la FAQ n° 3 du comparatif : le JSON-LD avait une précision en plus, aligné) ;
- un brouillon local (`brouillons/logiciel-estheticienne-institut-beaute.html`, non publié) contient encore
  l'ancienne offre Fidélité : à reprendre avant publication.

⚠️ Une réserve : les `alt` des 11 visuels qui ne sont pas encore en ligne (fiches Agendy, Lumisca, Softalon, Booksy,
Planity, Treatwell et guides réservation, domicile, barbier, a-propos, comment-on-note) : `null` dans
`data/logiciels.json` tant que tu ne me les as pas passés (je ne veux pas les inventer).

## Corrections demandées en revue (Paul, 29/12/2026)

1. `llms.txt` ligne 25 : « dernier relevé : 28 décembre 2026 » → **29 décembre 2026** (aligné sur les 15 pages et le sitemap).
2. CSS, bloc `@media (max-width:639px)` : ajout de `.nums.three > :last-child{grid-column:1/-1}`.
   Mesuré à 390 px (Chromium CDP) : accueil → 3e carte 350 × 88 px (x=20), comparatif → 350 × 88 px ;
   les 2 premières restent à 169 px. 0 débordement horizontal sur 15 pages × 390/1280 px, 15/15 pages en 200.

Côté script unique : Paul livre `gabarit.py` et `images.json` dans son espace de travail
(`~/.hermes/profiles/product/workspace/maquettes/2026-12-30-site/`), pas de squelettes HTML à envoyer.
À intégrer dans la carte « script unique » après la fusion : copie de `gabarit.py` → `scripts/`,
`images.json` → `data/images.json`, `table.cmp tbody tr.hl{background:var(--forest-soft)}`,
sortie du bloc Compat (`ol.steps`, `ul.clean`, `.pill/.grey/.amber`, `.table-wrap`), suppression de `gen-fiches.py`.
