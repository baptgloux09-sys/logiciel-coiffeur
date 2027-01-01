// Le peigne de prix : recalcule chaque dent selon la taille de l'équipe.
// Montants TTC par mois (TVA 20 % ajoutée aux prix HT). Mêmes règles que scripts/habillage.py.
{
  const regles = {
    qarte: n => [24, n > 1 ? 'tarif d’équipe à vérifier' : ''],
    agendy: () => [34.8, ''],
    lumisca: n => n === 1 ? [29, ''] : n <= 5 ? [59, 'formule Pro'] : [null, '5 employés maximum'],
    softalon: n => n <= 3 ? [49, 'Starter', '$US'] : n <= 7 ? [99, 'Accelerate', '$US'] : [199, 'Ultimate', '$US'],
    booksy: n => [(59 + 10 * (n - 1)) * 1.2, 'caisse incluse'],
    planity: () => [null, 'prix non publié', 'devis'],
    treatwell: n => [46.8, n > 1 ? '+ commission' : '+ commission'],
  };
  const boite = document.querySelector('[data-equipe]');
  if (boite) {
    const sortie = boite.querySelector('output'), [moins, plus] = boite.querySelectorAll('button');
    const lignes = [...document.querySelectorAll('.peigne li')];
    let n = 1;
    const format = v => Number.isInteger(v) ? String(v) : v.toFixed(2).replace('.', ',');
    const dessine = () => {
      const etat = lignes.map(li => {
        const [prix, note, unite = '€'] = regles[li.dataset.id](n);
        return { li, prix, note, unite };
      });
      const max = Math.max(...etat.map(e => e.prix || 0));
      etat.sort((a, b) => (a.prix ?? 1e6) - (b.prix ?? 1e6));
      // Un tarif non confirmé pour cette taille d'équipe n'est jamais mis en avant
      const moinsCher = etat.find(e => e.prix !== null && !/vérifier|commission/.test(e.note));
      etat.forEach((e, i) => {
        e.li.style.setProperty('--i', i);
        e.li.style.setProperty('--v', (e.prix || 0) / max);
        e.li.classList.toggle('casse', e.prix === null);
        e.li.classList.toggle('ici', e === moinsCher);
        e.li.querySelector('b').textContent = e.prix === null ? (e.unite === 'devis' ? 'Sur devis' : 'Non') : `${format(e.prix)} ${e.unite}`;
        e.li.querySelector('small').textContent = e.note;
      });
      sortie.textContent = n;
      moins.disabled = n === 1;
      plus.disabled = n === 15;
    };
    moins.addEventListener('click', () => { n--; dessine(); });
    plus.addEventListener('click', () => { n++; dessine(); });
    boite.hidden = false;
    dessine();
  }
}
