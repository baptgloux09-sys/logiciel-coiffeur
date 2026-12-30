#!/usr/bin/env python3
"""Génère les fiches logiciels de logiciel-coiffeur.fr (une page par logiciel).

Usage : python3 scripts/gen-fiches.py
Écrit <slug>/index.html à partir des données ci-dessous (mêmes faits que data/logiciels.json).

La fiche Qarte n'est plus générée ici : elle est passée au gabarit v0.2 le 29/12/2026.
"""
import html
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent

ICON = ("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E"
        "%3Crect width='32' height='32' rx='9' fill='%235b21b6'/%3E%3Ctext x='16' y='22' "
        "font-family='Arial' font-weight='bold' font-size='16' fill='white' text-anchor='middle'%3ELC%3C/text%3E%3C/svg%3E")

# Qarte : fiche passée au gabarit v0.2 (29/12/2026), plus générée ici.
FICHES = [
    {
        "slug": "logiciel-coiffeur-agendy",
        "nom": "Agendy",
        "title": "Agendy (logiciel coiffeur) : prix et essai gratuit 2026",
        "desc": "Agendy en 2026 : 29 € HT/mois, 0 % de commission, collaborateurs illimités, sans engagement. Ce que fait le logiciel, pour qui, et ses alternatives.",
        "h1": "Agendy : 29 € HT/mois, collaborateurs illimités",
        "lede": "Un prix unique, des collaborateurs sans limite et pas de place de marché. À qui convient Agendy, et ce qu'il faut vérifier avant de signer.",
        "verdict": "Agendy, c'est un <strong>prix unique</strong> : 29 € HT/mois (34,80 € TTC), <strong>0 % de commission</strong>, collaborateurs, rendez-vous et fichier clients illimités, sans engagement. Un bon choix pour un salon de 3 à 5 coiffeurs qui veut un tarif simple.",
        "facts": [
            ("Prix", "29 € HT/mois (34,80 € TTC)"),
            ("Commission sur RDV", "0 %"),
            ("Caisse", "non précisée"),
            ("Essai gratuit", "15 jours (carte demandée à l'activation, aucun débit avant la fin)"),
            ("Engagement", "sans engagement, résiliable en un clic"),
            ("Inclus", "collaborateurs illimités, import des données"),
        ],
        "what": ["agenda et réservation en ligne", "fichier clients illimité", "import des données inclus", "sans place de marché"],
        "for": ["un salon de 3 à 5 coiffeurs", "ceux qui veulent un prix fixe et 15 jours d'essai", "ceux qui n'ont pas besoin d'une place de marché"],
        "notfor": ["un salon qui a besoin d'une caisse certifiée NF525 (non mentionnée)", "un coiffeur seul qui veut un essai très court et sans engagement (Qarte ou Lumisca sont plus simples)"],
        "alt": ["logiciel-coiffeur-qarte", "logiciel-coiffeur-lumisca"],
        "official": "https://www.agendy.fr/",
        "cta": "Voir Agendy (site officiel)",
        "aff": None,
        "faq": [
            ("Combien coûte Agendy ?", "29 € HT par mois, soit 34,80 € TTC, tout compris."),
            ("Agendy limite-t-il le nombre de collaborateurs ?", "Non : collaborateurs, rendez-vous et fichier clients sont illimités."),
            ("Agendy prend-il une commission ?", "Non, 0 % de commission sur les rendez-vous."),
            ("Y a-t-il un essai gratuit ?", "Oui, 15 jours. Une carte est demandée à l'activation, sans débit avant la fin de l'essai."),
        ],
    },
    {
        "slug": "logiciel-coiffeur-lumisca",
        "nom": "Lumisca",
        "title": "Lumisca (logiciel coiffeur) : prix 29 €, essai 14 jours",
        "desc": "Lumisca en 2026 : 29 €/mois en solo, 59 €/mois pour 5 employés, 0 % de commission, essai 14 jours sans carte. Avis, fonctions et alternatives.",
        "h1": "Lumisca : réservation sans commission, à partir de 29 €/mois",
        "lede": "Un éditeur français, deux formules, 14 jours d'essai sans carte. Voici ce que Lumisca propose à un coiffeur seul ou en équipe.",
        "verdict": "Lumisca propose deux formules : <strong>Solo à 29 €/mois TTC</strong> et <strong>Pro à 59 €/mois TTC</strong> (jusqu'à 5 employés), avec <strong>0 % de commission</strong> et <strong>14 jours d'essai</strong> sans carte bancaire. Un éditeur français, pensé pour les salons.",
        "facts": [
            ("Prix", "29 €/mois TTC (Solo) ; 59 €/mois TTC (Pro, jusqu'à 5 employés)"),
            ("Commission sur RDV", "0 %"),
            ("Caisse", "non (acompte en ligne)"),
            ("Essai gratuit", "14 jours, sans carte bancaire"),
            ("Engagement", "sans engagement"),
            ("Équipe", "jusqu'à 5 employés"),
        ],
        "what": ["réservation en ligne 24/7", "rappels automatiques par e-mail", "programme de fidélité", "acompte en ligne", "avis Google et migration offerte (Pro)"],
        "for": ["un coiffeur seul, un coiffeur à domicile ou une équipe jusqu'à 5", "ceux qui veulent tester 14 jours sans carte", "ceux qui préfèrent un éditeur français"],
        "notfor": ["une équipe de plus de 5 employés", "un besoin de caisse certifiée : Lumisca gère les acomptes, pas la caisse"],
        "alt": ["logiciel-coiffeur-qarte", "logiciel-coiffeur-agendy"],
        "official": "https://www.lumisca.eu/",
        "cta": "Voir Lumisca (site officiel)",
        "aff": None,
        "faq": [
            ("Combien coûte Lumisca ?", "29 €/mois pour la formule Solo, 59 €/mois pour la formule Pro (jusqu'à 5 employés)."),
            ("Lumisca est-il sans engagement ?", "Oui, sans engagement, avec 14 jours d'essai gratuit sans carte bancaire."),
            ("Combien d'employés peut gérer Lumisca ?", "Jusqu'à 5 employés sur la formule Pro."),
            ("Lumisca prend-il une commission sur les rendez-vous ?", "Non, 0 % de commission sur les réservations."),
        ],
    },
    {
        "slug": "logiciel-coiffeur-softalon",
        "nom": "Softalon",
        "title": "Softalon logiciel coiffeur : prix en dollars, essai 14 j",
        "desc": "Softalon en 2026 : de 49 à 199 $US/mois, site de réservation inclus, réceptionniste IA, 14 jours d'essai. Pour qui, et les prix en dollars.",
        "h1": "Softalon : le logiciel salon avec site de réservation inclus",
        "lede": "Site de réservation, agenda et réceptionniste IA : Softalon vise les salons de plusieurs postes. Prix en dollars, ce qu'il faut savoir.",
        "verdict": "Softalon est le choix des <strong>salons de plusieurs postes</strong> qui veulent un site de réservation à leur nom : à partir de <strong>49 $US/mois</strong> (3 membres), avec <strong>14 jours d'essai</strong>. Les prix sont en dollars américains ($US) ; vérifiez la conversion et le coût par membre.",
        "facts": [
            ("Prix", "49 $US/mois (Starter, 3 membres) ; 99 $US (Accelerate, 7 membres) ; 199 $US (Ultimate, 15 membres)"),
            ("Commission sur RDV", "0 %"),
            ("Caisse", "non précisée"),
            ("Essai gratuit", "14 jours, sans carte bancaire"),
            ("Engagement", "mensuel ou annuel (2 mois offerts sur l'annuel)"),
            ("Équipe", "3 à 15 membres selon la formule"),
        ],
        "what": ["site de réservation inclus", "agenda et planning", "paiements en ligne", "automatisations et rappels", "réceptionniste IA dès Accelerate", "domaine personnalisé"],
        "for": ["un salon de plusieurs postes", "un salon qui veut un site de réservation à son nom", "ceux qui veulent une réceptionniste IA"],
        "notfor": ["un coiffeur seul avec un petit budget", "ceux qui veulent payer en euros (les prix sont en dollars américains)"],
        "alt": ["logiciel-coiffeur-agendy", "logiciel-coiffeur-booksy"],
        "official": "https://www.softalon.com/fr/",
        "cta": "Voir Softalon (lien affilié)",
        "aff": "https://www.softalon.com/?ref=VO0T3OXV",
        "faq": [
            ("Combien coûte Softalon ?", "Starter 49 $US/mois pour 3 membres, Accelerate 99 $US/mois pour 7 membres, Ultimate 199 $US/mois pour 15 membres. Les prix sont en dollars américains."),
            ("Softalon inclut-il un site de réservation ?", "Oui, un site de réservation est inclus dans tous les forfaits, avec l'option domaine personnalisé."),
            ("Qu'est-ce que le réceptionniste IA ?", "Une option de Softalon, disponible à partir du forfait Accelerate, qui automatise les conversations et les réservations."),
            ("Y a-t-il un essai gratuit ?", "Oui, 14 jours, sans carte bancaire."),
        ],
    },
    {
        "slug": "logiciel-coiffeur-booksy",
        "nom": "Booksy",
        "title": "Booksy logiciel coiffeur : 59 € HT, NF525, essai 7 jours",
        "desc": "Booksy en 2026 : 59 € HT/mois plus 10 € HT par membre, caisse certifiée NF525 incluse, essai 7 jours. À qui ça convient et ce que ça coûte vraiment.",
        "h1": "Booksy : le logiciel coiffeur avec caisse NF525 incluse",
        "lede": "Caisse certifiée, application mobile complète, place de marché : ce que Booksy apporte à un salon — et son vrai prix quand l'équipe s'agrandit.",
        "verdict": "Booksy coûte <strong>59 € HT/mois</strong>, plus <strong>10 € HT par membre d'équipe</strong>. La <strong>caisse certifiée NF525 est incluse</strong> et l'essai dure 7 jours. Un bon choix si la caisse et une application mobile complète comptent ; le prix grimpe vite avec l'équipe.",
        "facts": [
            ("Prix", "59 € HT/mois + 10 € HT par membre d'équipe"),
            ("Commission sur RDV", "0 € sur les nouvelles clientes (une option de mise en avant payante existe)"),
            ("Caisse", "certifiée NF525, incluse"),
            ("Essai gratuit", "7 jours"),
            ("Engagement", "sans engagement"),
            ("Équipe", "tous les membres, + 10 € HT par membre"),
        ],
        "what": ["agenda et réservation en ligne", "caisse certifiée NF525", "paiements", "application mobile complète", "place de marché"],
        "for": ["un salon qui a besoin d'une caisse certifiée NF525", "une équipe de plusieurs coiffeurs, y compris un barbier qui encaisse avec une caisse", "ceux qui veulent une application mobile complète"],
        "notfor": ["un coiffeur seul avec un petit budget (Qarte à 24 € et Lumisca à 29 € sont moins chères)", "ceux qui ne veulent pas payer par membre"],
        "alt": ["logiciel-coiffeur-qarte", "logiciel-coiffeur-agendy"],
        "official": "https://biz.booksy.com/fr-fr",
        "cta": "Voir Booksy (site officiel)",
        "aff": None,
        "faq": [
            ("Combien coûte Booksy ?", "59 € HT par mois, plus 10 € HT par mois et par membre d'équipe supplémentaire."),
            ("Booksy inclut-il une caisse certifiée ?", "Oui, une caisse certifiée NF525 est incluse dans l'abonnement."),
            ("Y a-t-il un essai gratuit ?", "Oui, 7 jours."),
            ("Booksy prend-il une commission ?", "Booksy n'annonce pas de frais de réservation sur les nouvelles clientes ; une option payante de mise en avant existe."),
        ],
    },
    {
        "slug": "logiciel-coiffeur-planity",
        "nom": "Planity",
        "title": "Planity (logiciel coiffeur) : tarifs sur devis, avis 2026",
        "desc": "Planity en 2026 : prix sur devis, formules agenda et caisse, commission à vérifier. Ce que le leader de la réservation en ligne propose aux coiffeurs.",
        "h1": "Planity : le leader, sur devis — ce qu'il faut savoir",
        "lede": "Très connu des coiffeurs, Planity ne publie pas ses prix. Ce que comprennent ses formules, ce qui se dit sur la commission, et comment se décider.",
        "verdict": "Planity ne publie pas ses tarifs : ses formules (Agenda, Agenda + Caisse, Agenda + Caisse + TPE) s'obtiennent <strong>sur devis</strong>. Selon Planity, la réservation ne prend pas de commission ; des concurrents affirment le contraire. À vérifier avant de signer.",
        "facts": [
            ("Prix", "sur devis (Agenda, Agenda + Caisse, Agenda + Caisse + TPE)"),
            ("Commission sur RDV", "à vérifier (aucune selon Planity ; 1,58 % cités par des concurrents)"),
            ("Caisse", "oui, selon la formule"),
            ("Essai gratuit", "non communiqué"),
            ("Engagement", "non communiqué"),
            ("Équipe", "non communiqué"),
        ],
        "what": ["place de marché et notoriété locale", "agenda et réservation en ligne", "caisse selon la formule", "paiements et encaissement"],
        "for": ["un salon qui veut gagner en visibilité et trouver de nouveaux clients", "ceux qui veulent une offre complète (agenda, caisse, paiements)"],
        "notfor": ["ceux qui veulent un prix public et fixe (Qarte, Agendy, Lumisca l'affichent)", "un coiffeur seul avec un petit budget"],
        "alt": ["logiciel-coiffeur-qarte", "logiciel-coiffeur-agendy"],
        "official": "https://www.planity.com/",
        "cta": "Voir Planity (site officiel)",
        "aff": None,
        "faq": [
            ("Combien coûte Planity ?", "Planity ne publie pas ses prix : il faut demander un devis pour connaître les formules Agenda, Agenda + Caisse et Agenda + Caisse + TPE."),
            ("Planity prend-il une commission ?", "Selon Planity, la réservation ne prend pas de commission ; des concurrents citent 1,58 %. Demandez le détail écrit de votre offre avant de signer."),
            ("Planity propose-t-il une caisse ?", "Oui, selon la formule choisie."),
            ("Y a-t-il un essai gratuit ?", "Non communiqué publiquement : demandez-le au commercial."),
        ],
    },
    {
        "slug": "logiciel-coiffeur-treatwell",
        "nom": "Treatwell",
        "title": "Treatwell (logiciel coiffeur) : devis et commission 25 %",
        "desc": "Treatwell en 2026 : formule sur devis, Expert dès 39 €/mois HT, 25 % sur la première réservation d'une nouvelle cliente. À qui ça convient.",
        "h1": "Treatwell : la place de marché, 25 % sur la première nouvelle cliente",
        "lede": "Une place de marché pour trouver de nouveaux clients, une commission sur la première réservation. Pour qui ce modèle est rentable — et pour qui non.",
        "verdict": "Treatwell attire de nouveaux clients via sa place de marché et prend <strong>25 % sur la première réservation d'une nouvelle cliente</strong>, puis 0 % pour les clientes fidèles. Les formules sont sur devis ; la formule Expert démarre à 39 €/mois HT.",
        "facts": [
            ("Prix", "sur devis (Starter, Advanced) ; Expert dès 39 €/mois HT"),
            ("Commission sur RDV", "25 % sur la 1re réservation d'une nouvelle cliente ; 0 % ensuite ; 2 % sur les prépaiements"),
            ("Caisse", "tenue de caisse numérique"),
            ("Essai gratuit", "non communiqué pour Starter/Advanced ; 14 jours pour Expert, sans carte"),
            ("Engagement", "paiement annuel ou mensuel"),
            ("Équipe", "non communiqué"),
        ],
        "what": ["place de marché (nouveaux clients)", "agenda et réservation en ligne", "tenue de caisse numérique", "gestion des avis"],
        "for": ["un salon qui veut remplir son agenda avec de nouveaux clients", "ceux qui acceptent de payer 25 % une nouvelle cliente pour la gagner"],
        "notfor": ["ceux qui veulent zéro commission sur les nouveaux clients", "un coiffeur seul qui n'a pas besoin de place de marché"],
        "alt": ["logiciel-coiffeur-planity", "logiciel-coiffeur-qarte"],
        "official": "https://www.treatwell.fr/partenaires/tarifs/",
        "cta": "Voir Treatwell (site officiel)",
        "aff": None,
        "faq": [
            ("Combien coûte Treatwell ?", "Les formules Starter et Advanced sont sur devis ; la formule Expert démarre à 39 €/mois HT (prix et commissions assujettis à la TVA)."),
            ("Quelle commission prend Treatwell ?", "25 % sur la première réservation d'une nouvelle cliente, 0 % sur les clientes fidèles, et 2 % sur les prépaiements en ligne."),
            ("Treatwell propose-t-il une caisse ?", "Treatwell propose une tenue de caisse numérique."),
            ("Y a-t-il un essai gratuit ?", "Oui pour la formule Expert : 14 jours, sans carte bancaire. Rien n'est publié pour Starter et Advanced."),
        ],
    },
]

# Libellés des alternatives (nom lisible par slug)
NAMES = {
    "logiciel-coiffeur-qarte": "Qarte",
    "logiciel-coiffeur-agendy": "Agendy",
    "logiciel-coiffeur-lumisca": "Lumisca",
    "logiciel-coiffeur-softalon": "Softalon",
    "logiciel-coiffeur-booksy": "Booksy",
    "logiciel-coiffeur-planity": "Planity",
    "logiciel-coiffeur-treatwell": "Treatwell",
}


def page(f):
    faq_ld = {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [
            {"@type": "Question", "name": q,
             "acceptedAnswer": {"@type": "Answer", "text": a}}
            for q, a in f["faq"]
        ],
    }
    org = {
        "@type": "Organization",
        "name": "Logiciel Coiffeur",
        "url": "https://logiciel-coiffeur.fr/",
    }
    article_ld = {
        "@context": "https://schema.org",
        "@type": "Article",
        "headline": f["h1"],
        "datePublished": "2026-12-29",
        "dateModified": "2026-12-29",
        "author": org,
        "publisher": org,
        "mainEntityOfPage": f"https://logiciel-coiffeur.fr/{f['slug']}/",
        "inLanguage": "fr-FR",
    }
    breadcrumb_ld = {
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Accueil",
             "item": "https://logiciel-coiffeur.fr/"},
            {"@type": "ListItem", "position": 2, "name": "Comparatif",
             "item": "https://logiciel-coiffeur.fr/meilleur-logiciel-coiffeur/"},
            {"@type": "ListItem", "position": 3, "name": f["nom"],
             "item": f"https://logiciel-coiffeur.fr/{f['slug']}/"},
        ],
    }
    # CTA principal : lien affilié si disponible, sinon site officiel
    if f["aff"]:
        cta_primary = (f'<a class="cta" href="{f["aff"]}" rel="sponsored nofollow noopener" '
                       f'target="_blank">{html.escape(f["cta"])}</a>')
        transparency = ('<p class="transparency"><strong>Transparence :</strong> ce lien est un lien '
                        'd\'affiliation. Si vous souscrivez via lui, nous percevons une commission, sans '
                        'surcoût pour vous. Prix relevés le 29 décembre 2026.</p>')
    else:
        cta_primary = (f'<a class="cta" href="{f["official"]}" target="_blank" rel="noopener">'
                       f'{html.escape(f["cta"])}</a>')
        transparency = ""

    facts = "".join(
        f"<tr><th>{html.escape(k)}</th><td>{v}</td></tr>" for k, v in f["facts"]
    )
    what = "".join(f"<li>{html.escape(w)}</li>" for w in f["what"])
    forwho = "".join(f"<li>{html.escape(x)}</li>" for x in f["for"])
    notfor = "".join(f"<li>{html.escape(x)}</li>" for x in f["notfor"])
    alt = "".join(
        f'<li><a href="/{s}/">{html.escape(NAMES[s])}</a> — voir sa fiche</li>' for s in f["alt"]
    )
    faq = "\n".join(
        f'    <details class="faq"><summary>{html.escape(q)}</summary><p>{html.escape(a)}</p></details>'
        for q, a in f["faq"]
    )
    related_by_slug = {
        "logiciel-coiffeur-lumisca": '<p>Lumisca convient aussi à un <a href="/logiciel-coiffeur-domicile/">coiffeur à domicile</a>.</p>',
        "logiciel-coiffeur-booksy": '<p>Si vous êtes <a href="/logiciel-barbier/">barbier</a> et que la caisse est indispensable, Booksy est l\'offre du comparatif qui l\'inclut.</p>',
        "logiciel-coiffeur-planity": '<p>L\'autre place de marché du comparatif : <a href="/logiciel-coiffeur-treatwell/">Treatwell</a>. Si la caisse compte, voir aussi le <a href="/logiciel-caisse-coiffeur/">guide de la caisse NF525</a>.</p>',
        "logiciel-coiffeur-treatwell": '<p>Treatwell se compare surtout à <a href="/logiciel-coiffeur-planity/">Planity</a>, l\'autre place de marché. Pour un agenda sans commission, voir le <a href="/logiciel-reservation-coiffeur/">comparatif des logiciels de réservation</a>.</p>',
    }
    related = related_by_slug.get(f["slug"], "")

    return f"""<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(f["title"])}</title>
<meta name="description" content="{html.escape(f["desc"])}">
<link rel="canonical" href="https://logiciel-coiffeur.fr/{f["slug"]}/">
<meta name="robots" content="index, follow">
<meta property="og:title" content="{html.escape(f["title"])}">
<meta property="og:description" content="{html.escape(f["desc"])}">
<meta property="og:url" content="https://logiciel-coiffeur.fr/{f["slug"]}/">
<meta property="og:type" content="article">
<meta property="og:locale" content="fr_FR">
<meta name="theme-color" content="#5b21b6">
<link rel="icon" href="{ICON}">
<link rel="stylesheet" href="../assets/style.css">
<script type="application/ld+json">
{json.dumps(faq_ld, ensure_ascii=False)}
</script>
<script type="application/ld+json">
{json.dumps(article_ld, ensure_ascii=False, indent=2)}
</script>
<script type="application/ld+json">
{json.dumps(breadcrumb_ld, ensure_ascii=False, indent=2)}
</script>
</head>
<body>
<header class="site">
  <div class="wrap">
    <a class="logo" href="/"><span class="mark">LC</span> Logiciel&nbsp;Coiffeur</a>
    <nav class="top" aria-label="Navigation principale"><a href="/meilleur-logiciel-coiffeur/">Le comparatif</a><a href="/logiciel-caisse-coiffeur/">Caisse NF525</a></nav>
  </div>
</header>

<main class="wrap">
  <section class="hero">
    <p class="eyebrow">Fiche logiciel · {html.escape(f["nom"])} · 2026</p>
    <h1>{html.escape(f["h1"])}</h1>
    <p class="lede">{html.escape(f["lede"])}</p>
    <p class="meta">Mis à jour le 29 décembre 2026 · Lecture 2 min</p>
    <p class="cta-row">{cta_primary}<a class="cta ghost" href="/meilleur-logiciel-coiffeur/">Le comparatif des 7 logiciels</a></p>
  </section>

  {transparency}

  <section class="verdict" id="verdict">
    <h2>La réponse en 30 secondes</h2>
    <p>{f["verdict"]}</p>
  </section>

  <section class="card">
    <h2>{html.escape(f["nom"])} en bref</h2>
    <div class="table-wrap">
    <table>
    <tbody>
    {facts}
    </tbody>
    </table>
    </div>
    <p class="note">Prix relevé sur la page officielle de l'éditeur le 29/12/2026. Ils peuvent évoluer : vérifiez chez l'éditeur avant de souscrire.</p>
  </section>

  <section class="card">
    <h2>Ce que fait {html.escape(f["nom"])}</h2>
    <ul class="clean">
    {what}
    </ul>
  </section>

  <section class="card">
    <h2>Pour qui, pas pour qui</h2>
    <p><strong>Pour qui :</strong></p>
    <ul class="clean">
    {forwho}
    </ul>
    <p><strong>Pas pour qui :</strong></p>
    <ul class="clean">
    {notfor}
    </ul>
  </section>

  <section class="card">
    <h2>Les alternatives à {html.escape(f["nom"])}</h2>
    <ul class="clean">
    {alt}
    </ul>
    {related}
    <p><a href="/meilleur-logiciel-coiffeur/">Voir le comparatif complet des 7 logiciels →</a></p>
  </section>

  <section class="card" id="faq">
    <h2>Questions fréquentes</h2>
{faq}
  </section>

  <p class="small">Mise à jour : 29 décembre 2026 · Sources : page officielle de l'éditeur (prix et offres, relevé du 29/12/2026), <a href="/meilleur-logiciel-coiffeur/">notre comparatif</a>. Cette page est informative.</p>
</main>

<footer class="site">
  <div class="wrap">
    <p><strong>Logiciel Coiffeur</strong> — comparatifs indépendants pour les salons de coiffure, barbiers et instituts de beauté. Sans publicité ; certains liens sont affiliés.</p>
    <p><a href="/">Accueil</a> · <a href="/meilleur-logiciel-coiffeur/">Le comparatif</a> · <a href="/logiciel-caisse-coiffeur/">Caisse &amp; NF525</a></p>
  </div>
</footer>
</body>
</html>
"""


def main():
    for f in FICHES:
        d = ROOT / f["slug"]
        d.mkdir(exist_ok=True)
        (d / "index.html").write_text(page(f), encoding="utf-8")
        print("écrit", f["slug"])


if __name__ == "__main__":
    main()
