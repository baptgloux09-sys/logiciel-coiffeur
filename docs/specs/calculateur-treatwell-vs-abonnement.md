# Spécification — calculateur du seuil Treatwell vs abonnement fixe

Statut : à implémenter. Aucun calculateur interactif n’est livré dans les pages du 30/12/2026.
Emplacement prévu : brouillon `/alternative-a-treatwell/`, commentaire HTML `<!-- CALCULATEUR_TREATWELL_VS_ABONNEMENT -->`.

Objectif : dire à un salon déjà sur Treatwell Connect (Starter ou Advanced) à partir de quel volume de **nouveaux clients marketplace** les commissions dépassent un abonnement fixe sans commission.

Hors périmètre : estimation du chiffre d’affaires, conversion $US, prix Planity, commission Treatwell Expert (non publiée), conseil fiscal.

## 1. Entrées

Toutes les entrées monétaires sont en euros. L’interface doit afficher l’unité et si le montant est HT ou TTC.

| Id | Libellé | Type | Obligatoire | Défaut | Source du défaut |
| --- | --- | --- | --- | --- | --- |
| `abo_treatwell_ht` | Abonnement mensuel Treatwell HT | nombre ≥ 0 ou vide | non | vide | Montant Starter/Advanced **non publié** au 30/12/2026 ([tarifs](https://www.treatwell.fr/partenaires/tarifs/)). L’utilisateur saisit le montant de **son** contrat. |
| `n_nouveaux` | Nouveaux clients marketplace dans le mois | entier ≥ 0 | oui | `8` | Valeur d’exemple uniquement, **pas** une moyenne de marché. À libeller « exemple ». |
| `panier_premiere_visite` | Montant moyen de la 1re réservation d’un nouveau client | nombre > 0 | oui | vide | Aucun panier moyen officiel Treatwell. Ne pas préremplir avec une estimation. |
| `taux_commission` | Commission nouveau client | nombre entre 0 et 1 | oui | `0.25` | 25 % ([tarifs Treatwell](https://www.treatwell.fr/partenaires/tarifs/), relevé 30/12/2026). |
| `part_prepayee` | Part des premières visites prépayées en ligne | nombre entre 0 et 1 | oui | `0` | Hypothèse prudente : le salon n’active pas le prépaiement. Le 2 % ne s’applique que si le client paie en ligne à l’avance. |
| `taux_prepaye` | Frais de prépaiement | nombre entre 0 et 1 | oui | `0.02` | 2 % + TVA ([tarifs Treatwell](https://www.treatwell.fr/partenaires/tarifs/)). |
| `tva` | Taux de TVA applicable aux prix Treatwell | nombre entre 0 et 1 | oui | `0.20` | Taux normal français. Treatwell indique seulement que prix et commissions sont assujettis à la TVA, sans écrire 20 % sur la page tarifs. L’utilisateur peut corriger. |
| `abo_fixe_ttc` | Abonnement mensuel de l’alternative, TTC | nombre ≥ 0 | oui | `34.80` | Agendy 34,80 € TTC, collaborateurs illimités ([tarifs Agendy](https://www.agendy.fr/tarifs), 30/12/2026). Alternative de comparaison, pas un conseil. |
| `tva_incluse_alternative` | L’alternative est-elle déjà TTC ? | booléen | oui | `true` | Agendy publie le TTC. Si l’utilisateur choisit Booksy, il saisit le HT et le calcul convertit. |

Entrées avancées, masquées par défaut :

| Id | Libellé | Défaut | Source |
| --- | --- | --- | --- |
| `n_prepayes_fideles` | Réservations prépayées de clients déjà connus, dans le mois | `0` | Le 2 % s’applique à toute réservation prépayée, pas seulement aux nouveaux clients. |
| `panier_prepaye_fidele` | Montant moyen de ces prépaiements | vide | Saisie utilisateur. |

## 2. Formules

Notation : `HT` = hors taxes, `TTC = HT × (1 + tva)`.

Commission nouveau client, pour un mois :

```
commission_ht = n_nouveaux × panier_premiere_visite × taux_commission
```

Frais de prépaiement sur les premières visites :

```
prepaye_nouveaux_ht = n_nouveaux × part_prepayee × panier_premiere_visite × taux_prepaye
```

Frais de prépaiement sur les clients déjà connus :

```
prepaye_fideles_ht = n_prepayes_fideles × panier_prepaye_fidele × taux_prepaye
```

Si `n_prepayes_fideles > 0` et `panier_prepaye_fidele` est vide, bloquer le calcul et demander le panier.

Coût Treatwell du mois :

```
treatwell_ht = abo_treatwell_ht + commission_ht + prepaye_nouveaux_ht + prepaye_fideles_ht
treatwell_ttc = treatwell_ht × (1 + tva)
```

Si `abo_treatwell_ht` est vide, calculer quand même `commission_ht` et afficher : « abonnement Treatwell non inclus : montant non publié, saisissez celui de votre contrat ». Ne pas inventer 0 € comme prix d’abonnement.

Coût de l’alternative :

```
si tva_incluse_alternative : alternative_ttc = abo_fixe_ttc
sinon : alternative_ttc = abo_fixe_ht × (1 + tva_alternative)
```

Écart mensuel :

```
ecart_ttc = treatwell_ttc - alternative_ttc
```

- `ecart_ttc > 0` : l’abonnement fixe coûte moins cher ce mois-ci.
- `ecart_ttc = 0` : égalité.
- `ecart_ttc < 0` : Treatwell coûte moins cher ce mois-ci, commissions comprises.

Seuil de rentabilité, en nombre de nouveaux clients marketplace, abonnement Treatwell connu :

```
cout_unitaire_ht = panier_premiere_visite × (taux_commission + part_prepayee × taux_prepaye)
si cout_unitaire_ht = 0 : seuil indéfini
sinon :
  budget_commission_ttc = alternative_ttc - (abo_treatwell_ht × (1 + tva)) - (prepaye_fideles_ht × (1 + tva))
  si budget_commission_ttc ≤ 0 : seuil = 0
    (l’abonnement Treatwell seul dépasse déjà l’alternative)
  sinon :
    seuil = budget_commission_ttc / (cout_unitaire_ht × (1 + tva))
```

Afficher le seuil avec deux décimales, puis le plus petit entier `n` tel que `n ≥ seuil` : « à partir de N nouveaux clients marketplace par mois ».

Si `abo_treatwell_ht` est vide, calculer un seuil **hors abonnement Treatwell** :

```
seuil_commissions_seules = alternative_ttc / (cout_unitaire_ht × (1 + tva))
```

et écrire que l’abonnement Treatwell, une fois connu, abaisse ce seuil.

## 3. Sorties

Afficher, dans cet ordre :

1. Coût mensuel Treatwell TTC, avec le détail : abonnement, commissions, prépaiements.
2. Coût mensuel de l’alternative TTC.
3. Écart en euros TTC et phrase de lecture (moins cher / égal / plus cher).
4. Seuil en nouveaux clients par mois.
5. Rappel des hypothèses : 25 %, 2 %, 0 % sur les clientes fidèles hors prépaiement, date des taux (30/12/2026), liens sources.
6. Phrase fixe : « Calcul indicatif. Les taux Treatwell peuvent changer ; vérifiez votre contrat. »

Ne pas afficher d’économie annuelle tant que l’utilisateur n’a pas coché « projeter sur 12 mois identiques ». La projection annuelle = 12 × le mois saisi, sans saisonnalité.

## 4. Valeurs par défaut sourcées (30/12/2026)

| Paramètre | Valeur | URL |
| --- | --- | --- |
| Commission nouveau client | 25 % | https://www.treatwell.fr/partenaires/tarifs/ |
| Commission client fidèle | 0 % | https://www.treatwell.fr/partenaires/tarifs/ |
| Frais de prépaiement | 2 % + TVA | https://www.treatwell.fr/partenaires/tarifs/ |
| Définition d’un nouveau client | pas de rendez-vous confirmé via Treatwell sur 365 jours, selon les CG partenaires | https://www.treatwell.fr/info/termes-et-conditions-salons-partenaires/ |
| Abonnement Starter / Advanced | non publié | https://www.treatwell.fr/partenaires/tarifs/ |
| Alternative par défaut | Agendy 34,80 € TTC | https://www.agendy.fr/tarifs |
| Autre alternative sélectionnable | Qarte 24 € prix net | https://getqarte.com/cgv |
| Autre alternative sélectionnable | Lumisca Solo 29 € TTC ou Pro 59 € TTC | https://www.lumisca.eu/create-salon |
| Autre alternative sélectionnable | Booksy 59 € HT + 10 € HT par utilisateur supplémentaire | https://biz.booksy.com/fr-fr/tarifs |

Ne pas proposer Planity ni Treatwell Expert comme alternative chiffrée par défaut : Planity est sur devis ; Expert n’est plus le modèle « commission marketplace obligatoire ».

## 5. Cas limites

| Cas | Comportement attendu |
| --- | --- |
| `n_nouveaux = 0` | Commission = 0. Comparer uniquement abonnement Treatwell (s’il est saisi) + prépaiements des fidèles, contre l’alternative. |
| Panier de première visite vide ou ≤ 0 | Bloquer. Message : « Indiquez le montant moyen de la première visite. » |
| `part_prepayee` hors [0, 1] ou `taux_commission` hors [0, 1] | Bloquer. |
| Abonnement Treatwell vide | Calculer les commissions seules. Ne pas traiter l’abonnement comme 0 €. |
| Abonnement Treatwell déjà supérieur à l’alternative | Seuil = 0. Phrase : « Même sans nouveau client, l’abonnement saisi dépasse l’alternative. » |
| `cout_unitaire_ht = 0` (taux à 0 et pas de prépaiement) | Seuil indéfini. Phrase : « Avec une commission à 0 %, le seuil dépend seulement des abonnements. » |
| Résultat non fini (division) | Ne rien afficher d’autre que le message d’erreur. |
| Montants négatifs | Refuser la saisie. |
| Softalon choisi comme alternative | Afficher le prix en euros **ou** en dollars, sans conversion. Si l’utilisateur laisse les dollars, ne pas calculer d’écart en euros. |
| Utilisateur change la TVA | Recalculer TTC. Ne pas modifier les taux 25 % et 2 %. |
| Arrondi | Calcul interne non arrondi. Affichage à 2 décimales, arrondi commercial (0,005 → 0,01). |

## 6. Exemple de contrôle (à transformer en test)

Hypothèses : `abo_treatwell_ht` vide, `n_nouveaux = 8`, `panier_premiere_visite = 50`, `taux_commission = 0.25`, `part_prepayee = 0`, `tva = 0.20`, alternative Agendy `34.80` TTC.

```
commission_ht = 8 × 50 × 0.25 = 100
commission_ttc = 100 × 1.20 = 120
seuil_commissions_seules = 34.80 / (50 × 0.25 × 1.20) = 34.80 / 15 = 2.32
```

Lecture attendue : hors abonnement Treatwell, 8 nouveaux clients à 50 € génèrent 120 € TTC de commission, au-dessus des 34,80 € TTC d’Agendy. Le seuil hors abonnement est 2,32, donc 3 nouveaux clients.

Deuxième contrôle, abonnement saisi : `abo_treatwell_ht = 40`.

```
treatwell_ttc = (40 + 100) × 1.20 = 168
ecart = 168 - 34.80 = 133.20
budget_commission_ttc = 34.80 - (40 × 1.20) = 34.80 - 48 = -13.20 → seuil = 0
```

## 7. Accessibilité et contenu

- Un `form` avec `label` visible pour chaque entrée.
- Résultat dans une zone `aria-live="polite"`.
- Pas de graphique obligatoire.
- Textes en français.
- Lien vers la page tarifs Treatwell et vers la date du relevé.

## 8. Ce que l’implémentation ne doit pas faire

- Estimer l’abonnement Starter ou Advanced.
- Convertir les dollars Softalon.
- Présenter le défaut `n_nouveaux = 8` comme une statistique.
- Envoyer les saisies à un serveur.
- Remplacer le tableau et la FAQ déjà présents sur la page.
