#!/usr/bin/env python3
"""Habillage commun des pages : en-tête, pied, tête de page, peigne de prix.

Usage : python3 scripts/habillage.py      (toutes les pages ; relançable sans effet de bord)
gen-fiches.py l'applique aussi aux fiches qu'il écrit.
Le peigne reprend data/logiciels.json ; les règles par taille d'équipe sont dans assets/peigne.js.
"""
import hashlib
import json
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent
DATA = json.loads((ROOT / "data/logiciels.json").read_text(encoding="utf-8"))["logiciels"]

NAV = [("/meilleur-logiciel-coiffeur/", "Comparatif", ""), ("/logiciel-caisse-coiffeur/", "Caisse", ""),
       ("/logiciel-reservation-coiffeur/", "Réservation", "l"), ("/comment-on-note/", "Méthode", "l")]
MENU = [("/", "Accueil"), ("/meilleur-logiciel-coiffeur/", "Comparatif des 7 logiciels"), ("/logiciel-caisse-coiffeur/", "Caisse NF525"),
        ("/logiciel-reservation-coiffeur/", "Réservation en ligne"), ("/logiciel-coiffeur-domicile/", "Coiffeur à domicile"),
        ("/logiciel-barbier/", "Barbier"), ("/comment-on-note/", "Notre méthode"), ("/a-propos/", "À propos")]
NOTES = {"booksy": "caisse incluse", "softalon": "Starter", "treatwell": "+ commission", "planity": "prix non publié"}


def entete(slug):
    liens = "".join(
        f'<a href="{h}"{f" class={chr(34)}{c}{chr(34)}" if c else ""}{" aria-current=" + chr(34) + "page" + chr(34) if h.strip("/") == slug else ""}>{t}</a>'
        for h, t, c in NAV)
    menu = "".join(f'<a href="{h}"{" aria-current=" + chr(34) + "page" + chr(34) if h.strip("/") == slug else ""}>{x}</a>' for h, x in MENU)
    return f'''<header class="site">
  <div class="wrap">
    <a class="logo" href="/"><img src="/assets/logo.svg" width="178" height="32" alt="Logiciel Coiffeur"></a>
    <nav class="top" aria-label="Navigation principale">{liens}</nav>
    <details class="menu"><summary><span class="ico" aria-hidden="true"><i></i><i></i><i></i></span>Menu</summary><nav aria-label="Menu mobile">{menu}</nav></details>
  </div>
</header>'''


def pied():
    fiches = "".join(f'<a href="/logiciel-coiffeur-{d["id"]}/">{d["nom"]}</a>' for d in DATA)
    return f'''<footer class="site">
  <div class="wrap">
    <div><strong>Logiciel Coiffeur</strong><p>Comparatifs indépendants pour les salons de coiffure, barbiers et instituts de beauté. Sans publicité. Certains liens sont affiliés et signalés.</p></div>
    <nav aria-label="Guides"><a href="/meilleur-logiciel-coiffeur/">Comparatif des 7 logiciels</a><a href="/logiciel-caisse-coiffeur/">Caisse NF525</a><a href="/logiciel-reservation-coiffeur/">Réservation en ligne</a><a href="/logiciel-coiffeur-domicile/">Coiffeur à domicile</a><a href="/logiciel-barbier/">Barbier</a><a href="/comment-on-note/">Comment on note</a><a href="/a-propos/">À propos</a></nav>
    <nav aria-label="Fiches">{fiches}</nav>
  </div>
</footer>'''


def prix_ttc(d):
    p = d["prix_numerique"]
    return round(p * 1.2, 2) if p and d["tva"] == "HT" else p


def peigne(actif=None):
    """Une dent par logiciel, pour une personne seule. `actif` = fiche en cours."""
    rangs = sorted(DATA, key=lambda d: prix_ttc(d) or 1e6)
    maxi = max(prix_ttc(d) or 0 for d in DATA)
    lignes = []
    for i, d in enumerate(rangs):
        p = prix_ttc(d)
        texte = "Sur devis" if p is None else (f"{p:.2f}".replace(".", ",") if p % 1 else str(int(p))) + (" $US" if d["devise"] == "USD" else " €")
        classes = " ".join(c for c, ok in (("ici", d["id"] == actif if actif else i == 0), ("casse", p is None)) if ok)
        lignes.append(f'<li data-id="{d["id"]}" class="{classes}" style="--i:{i};--v:{(p or 0) / maxi:.3f}"><a href="/logiciel-coiffeur-{d["id"]}/">'
                      f'<span class="nom">{d["nom"]}</span><span class="dent"></span><span class="prix"><b>{texte}</b><small>{NOTES.get(d["id"], "")}</small></span></a></li>')
    return ('<!-- peigne -->\n<div class="peigne"><ol aria-label="Prix mensuels, du moins cher au plus cher">\n'
            + "\n".join(lignes) + "\n</ol></div>\n"
            '<div class="sous-peigne"><div class="wrap"><p>Prix TTC par mois relevés le 29/12/2026, TVA de 20 % ajoutée aux prix affichés HT. '
            "Softalon facture en dollars, sans conversion ici. Treatwell : formule Expert, les deux autres sont sur devis. Booksy : 10 € HT par membre supplémentaire.</p></div></div>\n<!-- /peigne -->")


def habille(t, slug):
    # Empreinte du fichier : un style modifié est rechargé aussitôt par les navigateurs
    for f in ("style.css", "peigne.js"):
        v = hashlib.sha1((ROOT / "assets" / f).read_bytes()).hexdigest()[:8]
        t = re.sub(rf"assets/{re.escape(f)}(\?v=\w+)?\"", f'assets/{f}?v={v}"', t)
    t = re.sub(r'<header class="site">.*?</header>', lambda _: entete(slug), t, flags=re.S)
    t = re.sub(r'<footer class="site">.*?</footer>', lambda _: pied(), t, flags=re.S)
    t = re.sub(r"<!-- peigne -->.*?<!-- /peigne -->",
               lambda _: peigne(slug.replace("logiciel-coiffeur-", "") if slug.startswith("logiciel-coiffeur-") and slug != "logiciel-coiffeur-domicile" else None), t, flags=re.S)
    # Espaces insécables avant ? et : dans les titres
    t = re.sub(r"<(h1|h2|summary)\b.*?</\1>", lambda m: re.sub(r" ([?:!])", r"&nbsp;\1", m.group(0)), t, flags=re.S)
    if not slug or 'class="tete' in t:
        return t

    # Ce qui sentait le gabarit : pastilles, minutes de lecture, photos générées
    t = re.sub(r'\s*<p class="eyebrow">.*?</p>', "", t)
    t = re.sub(r'\s*<figure class="hero">.*?</figure>', "", t, flags=re.S)
    t = re.sub(r" · Lecture \d+ min|<span>Lecture \d+ min</span>", "", t)
    t = t.replace('<span class="dot" aria-hidden="true"></span>', "")
    t = t.replace("La réponse en 30 secondes", "L'essentiel")
    t = re.sub(r"(?:&nbsp;| )→", "", t)
    t = re.sub(r' <span style="[^"]*">Trouvez le bon logiciel en un clic</span>', "", t)
    t = re.sub(r'(class="tag") style="[^"]*"', r"\1", t)
    t = t.replace(" — voir sa fiche</li>", " : voir sa fiche</li>")

    corps = re.search(r'<main class="wrap">(.*?)</main>', t, flags=re.S).group(1)
    nom = {"comment-on-note": "Méthode", "a-propos": "À propos", "logiciel-barbier": "Barbier",
           "logiciel-coiffeur-domicile": "Coiffeur à domicile", "logiciel-reservation-coiffeur": "Réservation en ligne"}.get(slug)
    fiche = next((d for d in DATA if slug == "logiciel-coiffeur-" + d["id"]), None)

    m = re.search(r'\s*<nav class="crumb".*?</nav>', corps, flags=re.S)
    if m:
        fil = m.group(0).strip()
        corps = corps.replace(m.group(0), "", 1)
    else:
        milieu = '<a href="/meilleur-logiciel-coiffeur/">Comparatif</a><span aria-hidden="true">›</span>' if fiche else ""
        fil = f'<nav class="crumb" aria-label="Fil d\'Ariane"><a href="/">Accueil</a><span aria-hidden="true">›</span>{milieu}{fiche["nom"] if fiche else nom}</nav>'
    tete = [fil]
    for motif in (r"<h1>.*?</h1>", r'<p class="lede">.*?</p>', r'<p class="meta">.*?</p>',
                  r'<(p|div) class="cta-row">.*?</\1>'):
        m = re.search(motif, corps, flags=re.S)
        if m:
            tete.append(m.group(0).strip())
            corps = corps.replace(m.group(0), "", 1)
    corps = re.sub(r'<section class="hero">\s*</section>', "", corps)
    corps = corps.replace('<section id="tableau"', '<section class="large" id="tableau"')
    corps = corps.replace('<section class="card" id="tableau"', '<section class="large" id="tableau"')
    corps = corps.replace('<section id="caisse-logiciels"', '<section class="large" id="caisse-logiciels"')
    corps = corps.replace('<section aria-labelledby="outils-titre"', '<section class="large" aria-labelledby="outils-titre"')
    corps = etiquettes(corps)
    bloc = ""
    if fiche:
        bloc = "\n" + peigne(fiche["id"])
    elif slug == "meilleur-logiciel-coiffeur":
        corps = re.sub(r'\s*<div class="nums three".*?</div>', "", corps, count=1, flags=re.S)
        bloc = "\n" + OUTIL + peigne()
        t = t.replace("</body>", '<script src="/assets/peigne.js" defer></script>\n</body>')
    classe = "tete avec-peigne" if bloc else "tete"
    neuf = (f'<main>\n<div class="{classe}"><div class="wrap">\n  ' + "\n  ".join(tete) + f"\n</div></div>{bloc}\n"
            f'<div class="corps wrap">\n  {corps.strip()}\n</div>\n</main>')
    return re.sub(r'<main class="wrap">.*?</main>', lambda _: neuf, t, flags=re.S)


OUTIL = '''<div class="reglage"><div class="wrap"><div class="equipe" data-equipe hidden><span id="equipe-l">Personnes au salon</span><div class="pas" role="group" aria-labelledby="equipe-l"><button type="button" aria-label="Une personne de moins">−</button><output aria-live="polite">1</output><button type="button" aria-label="Une personne de plus">+</button></div></div></div></div>
'''


def etiquettes(h):
    """Recopie les intitulés de colonnes sur chaque cellule (affichage mobile)."""
    def tableau(m):
        tab = m.group(0)
        tetes = [re.sub("<.*?>", "", x) for x in re.findall(r"<th[^>]*>(.*?)</th>", tab.split("</thead>")[0])]
        if "</thead>" not in tab:
            return tab
        avant, apres = tab.split("</thead>")

        def ligne(l):
            i = iter(range(20))
            return re.sub(r"<(td|th)([^>]*)>", lambda c: (lambda k: c.group(0) if k == 0 or "data-l" in c.group(2)
                          else f'<{c.group(1)} data-l="{tetes[k]}"{c.group(2)}>')(next(i)), l.group(0))
        return avant + "</thead>" + re.sub(r"<tr.*?</tr>", ligne, apres, flags=re.S)
    return re.sub(r"<table.*?</table>", tableau, h, flags=re.S)


def main():
    for p in sorted(ROOT.glob("*/index.html")) + [ROOT / "index.html"]:
        slug = "" if p.parent == ROOT else p.parent.name
        avant = p.read_text(encoding="utf-8")
        apres = habille(avant, slug)
        if apres != avant:
            p.write_text(apres, encoding="utf-8")
            print("habillé", slug or "accueil")


if __name__ == "__main__":
    main()
