/* L'île des mini-jeux (section « Mini-jeux » du site) : les codes donnés en fin d'activité et la liste des jeux ouverts sur cet ordinateur.
   Même fichier dans les quatre activités et dans site-principal/mini-jeux/ : corriger tout ensemble.
   Rien n'est envoyé : la liste reste dans le navigateur (clé « mini-jeux »). « Nouvelle partie » n'y touche pas.
   Essais : node outils/mini-jeux/essai-regles.mjs */
window.ILE = (() => {
  const CLE = "mini-jeux", CODES = {
    "nouveaux-alleles": "SE1RNjM=",
    "apocalypse": "Tk5YMzQ=",
    "monsieur-lapin": "WFpXNDI=",
    "pokemon-evolution": "Tk5YNTU=",
  };
  const code = (id) => Object.hasOwn(CODES, id) ? atob(CODES[id]) : "";
  /* majuscules, accents, espaces et tirets n'ont pas d'importance */
  const simplifier = (t) => t.normalize("NFD").toUpperCase().replace(/[^A-Z0-9]/g, "");
  const ouverts = () => { try { const t = JSON.parse(localStorage.getItem(CLE)); return Array.isArray(t) ? t.filter((x) => typeof x === "string") : []; } catch { return []; } };
  const contient = (id) => ouverts().includes(id);
  return {
    code, simplifier, ouverts, contient,
    juste: (id, saisie) => !!code(id) && simplifier(saisie) === code(id),
    /* rend faux si le navigateur ne garde rien */
    ajouter(id) { if (!contient(id)) try { localStorage.setItem(CLE, JSON.stringify([...ouverts(), id])); } catch { /* mémoire indisponible */ } return contient(id); },
    /* vrai si le jeu a été lancé depuis l'île */
    depuis: new URLSearchParams(location.search).has("ile"),
  };
})();
