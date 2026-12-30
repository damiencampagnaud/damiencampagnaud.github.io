/*! © 2026 Damien Campagnaud. Tous droits réservés, hors contenus d'autres auteurs cités dans les crédits.
    Copie, modification ou republication interdites sans son autorisation écrite.
    Original : https://damiencampagnaud.github.io/monsieur-lapin/ */
/* Tout le contenu de « Qui a tué Monsieur Lapin ? » : textes, questions, réponses, crédits et ordre des pages. C'est le seul fichier à modifier pour changer le contenu.
   Couleurs des mots : <r>important</r>, <c>femme, bleu</c>, <v>homme, vert</v>. */

const IA = "Image générée par une intelligence artificielle, choisie par Damien Campagnaud.";
const CC = (v, nom) => `<a href='https://creativecommons.org/licenses/${v}/deed.fr' target='_blank' rel='noopener'>${nom}</a>`;
const COMMONS = (page, nom) => `<a href='https://commons.wikimedia.org/wiki/File:${page}' target='_blank' rel='noopener'>${nom}, Wikimedia Commons</a>`;
const CREDITS = [
  { quoi: "Monsieur Lapin, les suspects, leurs silhouettes et les barreaux de la prison", source: IA + " Ces personnes n'existent pas." },
  { quoi: "Caryotypes de la femme, de l'homme, de la trisomie 21 et de Damien, chromosomes de la question 1", source: COMMONS("Human_chromosomesXXY01.png", "Nami-ja") + ", domaine public. Montages pour ce cours : la photo d'origine montre une cellule à 47 chromosomes (XXY). Un chromosome sexuel a été retiré et, pour la trisomie, le chromosome 21 a été copié une fois." },
  { quoi: "Caryotype de papa", source: COMMONS("Karyotype_(normal).jpg", "National Cancer Institute") + ", domaine public." },
  { quoi: "Caryotype de maman et chromosome tordu", source: COMMONS("47,XXY.jpg", "The cat") + ", licence " + CC("by-sa/3.0", "CC BY-SA 3.0") + ". Montage : le chromosome Y a été retiré. L'image modifiée garde la même licence." },
  { quoi: "Caryotype du syndrome de Turner", source: COMMONS("45,X.jpg", "The cat") + ", licence " + CC("by-sa/3.0", "CC BY-SA 3.0") + "." },
  { quoi: "Caryotype du chien", source: "H. Luo, D. Li, Z. Chen, B. Wang, S. Chen, <a href='https://doi.org/10.1186/s12917-021-02791-3' target='_blank' rel='noopener'>BMC Veterinary Research, 2021</a>, figure 5, licence " + CC("by/4.0", "CC BY 4.0") + ". La paire 39 est renommée X et Y." },
  { quoi: "Mise en page des caryotypes", source: "Pour qu'ils soient lisibles, les chromosomes de toutes ces photos ont été découpés, contrastés, reposés sur une même grille et renumérotés. Leur forme et leurs tailles relatives n'ont pas changé." },
  { quoi: "Caryotype du porc", source: COMMONS("Karyotype_of_normal_male_pig.png", "Yu-Jing Liao et ses collègues, 2014") + ", licence " + CC("by/4.0", "CC BY 4.0") + "." },
  { quoi: "Chromosomes en vrac au microscope", source: COMMONS("Human_karyotype_(259_35)_Karyotype_Human_46,XY_(man).jpg", "Josef Reischig") + ", licence " + CC("by-sa/3.0", "CC BY-SA 3.0") + ". Image recadrée." },
  { quoi: "Accueil, tableau de liège, photos épinglées, chromosomes de la scène de crime et pancarte « Coupable »", source: "Images de synthèse 3D créées pour cette activité, avec l'aide d'une intelligence artificielle." },
  { quoi: "Dessins des étapes du caryotype, punaises et fil rouge", source: "Dessins créés pour cette activité, avec l'aide d'une intelligence artificielle." },
  { quoi: "Bonus « Caryotypes, s'il vous plaît » : dessins, sons et programme", source: "Créés pour cette activité, avec l'aide d'une intelligence artificielle. Le nombre de chromosomes est réel pour chaque espèce. Les formes et les bandes sont simplifiées ; seules les tailles des chromosomes humains sont réelles, arrondies." },
  { quoi: "Bonus : nombre de chromosomes de chaque espèce", source: "Drosophile, <a href='https://pmc.ncbi.nlm.nih.gov/articles/PMC7700478/' target='_blank' rel='noopener'>PMC7700478</a> ; pois, <a href='https://pubmed.ncbi.nlm.nih.gov/11344039/' target='_blank' rel='noopener'>PubMed 11344039</a> ; maïs, <a href='https://pmc.ncbi.nlm.nih.gov/articles/PMC5749775/' target='_blank' rel='noopener'>PMC5749775</a> ; chat, <a href='https://pubmed.ncbi.nlm.nih.gov/13776765/' target='_blank' rel='noopener'>Science, 1961</a> ; lapin, <a href='https://fb.cuni.cz/Data/files/Folia%20Biologica/Volume%2050%20(2004)%20No.%206/2004-50-194-199.pdf' target='_blank' rel='noopener'>Folia Biologica, 2004</a> ; chimpanzé, <a href='https://pubmed.ncbi.nlm.nih.gov/11196135/' target='_blank' rel='noopener'>Chromosome Research, 2000</a> ; cheval, <a href='https://pubmed.ncbi.nlm.nih.gov/42623319/' target='_blank' rel='noopener'>Cytogenetic and Genome Research, 2026</a> ; chien, <a href='https://pmc.ncbi.nlm.nih.gov/articles/PMC8066086/' target='_blank' rel='noopener'>PMC8066086</a>." },
  { quoi: "Bonus : anomalies chromosomiques chez les animaux", source: "Seulement des cas publiés : chats mâles à 39 chromosomes, <a href='https://pubmed.ncbi.nlm.nih.gov/13776765/' target='_blank' rel='noopener'>Science, 1961</a> ; juments à un seul X, <a href='https://pubmed.ncbi.nlm.nih.gov/3479571/' target='_blank' rel='noopener'>Journal of Reproduction and Fertility, 1987</a> ; chiennes à un ou trois X, <a href='https://pmc.ncbi.nlm.nih.gov/articles/PMC8066086/' target='_blank' rel='noopener'>revue de 2021</a> ; trisomie 22 du chimpanzé, <a href='https://pubmed.ncbi.nlm.nih.gov/28220267/' target='_blank' rel='noopener'>Primates, 2017</a>." },
];

const AVERTISSEMENT = `
  <p>Cette activité a été conçue par <strong>Damien Campagnaud</strong>, collège Jean Jaurès de Cenon, pour un cours de SVT de 3ème. Elle est gratuite et sans but commercial.</p>
  <p>L'histoire est une fiction : aucun animal n'a été blessé. Les suspects n'existent pas : leurs portraits ont été générés par une intelligence artificielle. Les notions scientifiques, elles, sont bien réelles.</p>`;

/* Affiché en haut de « Sources et crédits ». */
const DROITS = `
  <p><strong>© 2026 Damien Campagnaud. Tous droits réservés.</strong><br>Les textes, les questions, le scénario et le programme de cette activité ne peuvent pas être copiés, modifiés ou republiés sans son autorisation écrite. Les images et les polices d'autres auteurs gardent leurs propres droits, indiqués ci-dessous.</p>`;

/* ---------- emplacements des paires sur les caryotypes ----------
   Pour chaque image, les paires 1 à 22 puis les chromosomes sexuels (23) : [gauche, haut, largeur, hauteur] en % de l'image.
   Liste écrite par outils/monsieur-lapin/caryotypes.swift : la recopier si une image change. */
const ZONES = {
  "caryotype-femme.webp": [[3.2,0.4,9.8,31.9],[24.5,2.7,9.2,29.6],[45.3,6.3,9.3,26.0],[66.1,7.3,9.6,25.0],[86.8,8.8,10.1,23.5],[2.7,33.3,9.3,25.0],[17.0,36.0,9.1,22.3],[31.0,37.2,9.5,21.1],[45.5,39.0,8.9,19.3],[59.7,38.9,9.0,19.4],[73.5,38.5,9.8,19.8],[88.2,36.6,8.8,21.7],[3.8,60.7,8.6,18.1],[20.4,60.5,9.0,18.3],[37.3,62.0,8.7,16.8],[53.7,63.3,9.3,15.5],[70.8,62.8,8.7,16.1],[87.5,62.8,8.7,16.1],[4.4,88.2,7.5,11.4],[20.6,86.1,8.6,13.6],[37.6,88.4,8.0,11.2],[54.3,86.5,8.1,13.1],[75.5,78.9,9.5,20.7]],
  "caryotype-homme.webp": [[3.2,0.4,9.8,31.9],[24.5,2.7,9.2,29.6],[45.3,6.3,9.3,26.0],[66.1,7.3,9.6,25.0],[86.8,8.8,10.1,23.5],[2.7,33.3,9.3,25.0],[17.0,36.0,9.1,22.3],[31.0,37.2,9.5,21.1],[45.5,39.0,8.9,19.3],[59.7,38.9,9.0,19.4],[73.5,38.5,9.8,19.8],[88.2,36.6,8.8,21.7],[3.8,60.7,8.6,18.1],[20.4,60.5,9.0,18.3],[37.3,62.0,8.7,16.8],[53.7,63.3,9.3,15.5],[70.8,62.8,8.7,16.1],[87.5,62.8,8.7,16.1],[4.4,88.2,7.5,11.4],[20.6,86.1,8.6,13.6],[37.6,88.4,8.0,11.2],[54.3,86.5,8.1,13.1],[78.5,78.8,9.3,20.8]],
  "caryotype-trisomie.webp": [[3.2,0.4,9.8,31.9],[24.5,2.7,9.2,29.6],[45.3,6.3,9.3,26.0],[66.1,7.3,9.6,25.0],[86.8,8.8,10.1,23.5],[2.7,33.3,9.3,25.0],[17.0,36.0,9.1,22.3],[31.0,37.2,9.5,21.1],[45.5,39.0,8.9,19.3],[59.7,38.9,9.0,19.4],[73.5,38.5,9.8,19.8],[88.2,36.6,8.8,21.7],[3.8,60.7,8.6,18.1],[20.4,60.5,9.0,18.3],[37.3,62.0,8.7,16.8],[53.7,63.3,9.3,15.5],[70.8,62.8,8.7,16.1],[87.5,62.8,8.7,16.1],[4.4,88.2,7.5,11.4],[20.6,86.1,8.6,13.6],[36.0,88.4,11.2,11.2],[54.3,86.5,8.1,13.1],[75.5,78.9,9.5,20.7]],
  "caryotype-turner.webp": [[0.2,5.2,16.5,27.1],[22.9,1.0,12.4,31.3],[44.2,4.8,11.6,27.5],[65.5,7.7,10.8,24.6],[86.2,8.0,11.4,24.3],[2.5,32.5,9.7,25.8],[17.0,34.5,9.1,23.8],[31.5,36.2,8.6,22.1],[45.4,37.5,9.2,20.8],[59.6,36.7,9.2,21.6],[74.3,37.8,8.3,20.5],[88.4,38.0,8.5,20.3],[3.1,60.2,10.1,18.7],[20.8,59.7,8.2,19.2],[37.2,60.0,8.8,18.8],[54.5,61.7,7.8,17.2],[70.9,61.8,8.5,17.0],[87.9,62.3,8.0,16.5],[3.9,85.0,8.5,14.6],[20.9,84.2,8.0,15.5],[37.8,86.5,7.6,13.1],[54.6,85.8,7.6,13.8],[75.8,77.4,14.4,22.2]],
};

const FEMME = ["caryotype-femme.webp", "Caryotype d'une femme : 22 paires de chromosomes numérotées, puis deux chromosomes X"];
const HOMME = ["caryotype-homme.webp", "Caryotype d'un homme : 22 paires de chromosomes numérotées, puis un chromosome X et un chromosome Y"];
const TRISOMIE = ["caryotype-trisomie.webp", "Caryotype avec trois chromosomes 21"], TURNER = ["caryotype-turner.webp", "Caryotype avec un seul chromosome sexuel : un chromosome X, et rien à l'emplacement du Y"];

/* ---------- les suspects ---------- */
const SUSPECTS = [
  { cle: "papa", nom: "Papa", photo: "papa.webp", caryotype: "caryotype-papa.webp", alt: "Un homme roux à la barbe courte", lignes: ["Espèce : <b>humaine</b>", "Sexe : <b>masculin</b>", "<b>Pas d'anomalie</b> chromosomique", "Cheveux <b>roux</b>"] },
  { cle: "maman", nom: "Maman", photo: "maman.webp", caryotype: "caryotype-maman.webp", alt: "Une femme aux longs cheveux roux", lignes: ["Espèce : <b>humaine</b>", "Sexe : <b>féminin</b>", "<b>Pas d'anomalie</b> chromosomique", "Cheveux <b>roux</b>"] },
  { cle: "damien", nom: "Damien", photo: "damien.webp", caryotype: "caryotype-damien.webp", alt: "Un petit garçon roux qui sourit", lignes: ["Espèce : <b>humaine</b>", "Sexe : <b>masculin</b>", "Dispose d'une <b>anomalie chromosomique</b>", "Cheveux <b>roux</b>"] },
  { cle: "tassa", nom: "Tassa", photo: "tassa.webp", caryotype: "caryotype-turner.webp", alt: "Une petite fille rousse qui sourit", lignes: ["Espèce : <b>humaine</b>", "Sexe : <b>féminin</b>", "Dispose d'une <b>anomalie chromosomique</b>", "Cheveux <b>roux</b>"] },
  { cle: "fox", nom: "Fox", photo: "fox.webp", caryotype: "caryotype-chien.webp", alt: "Un grand chien au poil roux, assis", lignes: ["Espèce : <b>Canis familiaris</b>", "Sexe : <b>masculin</b>", "Nombre de chromosomes <b>supérieur</b> à l'être humain", "Poils <b>roux</b>"] },
];

const CONSIGNE_CLIC = "Clique sur les photos pour innocenter les personnes.";

/* ---------- les pages ---------- */
const SCENES = {
  /* le titre et la signature sont écrits dans l'image de l'accueil (outils/monsieur-lapin/feuilles-accueil.swift) */
  accueil: { type: "titre", titre: "Qui a tué Monsieur Lapin ?", auteur: "CAMPAGNAUD Damien, collège Jean Jaurès", suivant: "avertissement" },
  avertissement: { type: "avertissement", suivant: "crime" },

  /* la scène de crime */
  /* les photos et la ficelle sont dans l'image du tableau (outils/monsieur-lapin/crime.py) ; le texte des papiers se change ici */
  crime: { type: "crime", suivant: "mission", image: "scene-crime.webp", photos: [
    ["Un lapin en peluche allongé sur le sol, le ventre ouvert, à côté d'un long poil roux", "Identification de la victime", "Monsieur Lapin<br>Âge : 5 ans"],
    ["Le ventre déchiré du lapin laisse sortir la mousse", "Cause du décès", "Éventration abdominale"],
    ["Une mèche de poils roux sur le sol", "Indice", "Poils ou cheveux roux, <r>avec leur racine</r>, retrouvés proche de la victime"]] },
  mission: { type: "note", texte: "Avant de pouvoir identifier le coupable, nous devons en apprendre plus sur les <r>chromosomes</r> et les <r>caryotypes</r> !", precedent: "crime", suivant: "noyau" },

  /* les deux informations, puis le test */
  noyau: { type: "planche", images: [["chromosomes-en-vrac.webp", "Chromosomes d'une cellule humaine, en vrac, vus au microscope", "Chromosomes d'une cellule humaine (microscope)"]],
    texte: "<p>Le noyau de chaque cellule d'un organisme contient des <r>chromosomes</r>. En fonction de l'espèce, le <r>nombre de chromosomes</r> par noyau est différent.</p><p>Pour étudier le contenu du noyau, on range les chromosomes <r>du plus grand au plus petit</r> et <r>par paires</r> (deux chromosomes de même taille et de même forme), si c'est possible.</p><p>On obtient alors le <r>caryotype</r> de l'espèce.</p>", precedent: "mission", suivant: "fabrication" },
  fabrication: { type: "fabrication", titre: "Comment obtenir un caryotype ?", precedent: "noyau", suivant: "document1", etapes: [
    ["culture", "Prélèvement des cellules et mise en culture"],
    ["arret", "Ajout d'une substance arrêtant la division cellulaire au moment où les chromosomes sont visibles"],
    ["pipette", "Prélèvement de la préparation"],
    ["lame", "Étalement et ajout d'un colorant spécifique des chromosomes"],
    ["microscope", "Observation au microscope"],
    ["chromosomes-en-vrac.webp", "Photographie du contenu d'une cellule et agrandissement"],
    ["caryotype-homme.webp", "Rangement par paires selon la taille : le caryotype peut être analysé"]] },
  document1: { type: "planche", titre: "Document 1", large: true, images: [[...FEMME, "Caryotype d'une <c>femme</c>"], [...HOMME, "Caryotype d'un <v>homme</v>"]],
    texte: "<p>Voici les caryotypes d'une <c>femme</c> et d'un <v>homme</v> de l'espèce humaine.</p>", precedent: "fabrication", suivant: "test" },
  test: { type: "note", titre: "Test du laboratoire", texte: "Pense à compléter la <r>fiche activité</r> en même temps !", choix: [["Commencer le test", "trous"]], precedent: "document1" },

  trous: { type: "trous", titre: "Caryotype", texte: "<p>[Photographie] de l'ensemble des [chromosomes] d'une [cellule] rangés du plus [grand] au plus [petit] et par [paires], si c'est possible.</p>", suivant: "rappel" },
  rappel: { type: "planche", images: [[...FEMME, ""], [...HOMME, ""]],
    texte: "<p><r>Caryotype</r> : <r>photographie</r> de l'ensemble des <r>chromosomes</r> d'une <r>cellule</r> rangés du plus <r>grand</r> au plus <r>petit</r> et par <r>paires</r>, si c'est possible.</p><p>Nous avons ici 2 caryotypes différents : celui d'une <c>femme</c> et celui d'un <v>homme</v> de l'espèce humaine.</p>", suivant: "q-un" },

  /* partie 1 */
  "q-un": { type: "choix-image", question: "Sélectionne l'image qui représente <r>1 SEUL</r> chromosome.", images: [["chromosome-un.webp", "Image A"], ["chromosome-paire.webp", "Image B"]], bonnes: [0], suivant: "q-paire", faux: "perdu" },
  "q-paire": { type: "choix-image", question: "Sélectionne l'image qui représente <r>1 PAIRE</r> de chromosomes.", images: [["chromosome-un.webp", "Image A"], ["chromosome-paire.webp", "Image B"]], bonnes: [1], suivant: "q-nombre", faux: "perdu" },
  "q-nombre": { type: "nombre", question: "De combien de chromosomes se compose l'espèce humaine ?", unite: "chromosomes", reponse: 46, image: HOMME, suivant: "q-paires", faux: "perdu" },
  "q-paires": { type: "nombre", question: "En effet, l'espèce humaine est composée de <r>46 chromosomes</r>. Ce qui constitue combien de paires ?", unite: "paires", reponse: 23, image: HOMME, suivant: "nombre-ok", faux: "perdu" },
  "nombre-ok": { type: "planche", images: [[...HOMME, ""]], texte: "<p>En effet, l'espèce humaine est donc composée de <r>23 paires de chromosomes</r>, soit <r>46 chromosomes</r>.‍‌‌‌‍‌‌‍‌‌‌‌‍‍‌‍‍‌‌‍‌‌‍‍‌‍‍‌</p>", suivant: "q-sexe" },

  /* partie 2 */
  "q-sexe": { type: "paires", question: "Quelle différence chromosomique existe-t-il entre le caryotype de la <c>femme</c> et celui de l'<v>homme</v> ?<br>Clique sur les paires de chromosomes concernées.", images: [{ image: FEMME, nom: "Femme", bonne: 23 }, { image: HOMME, nom: "Homme", bonne: 23 }], suivant: "sexe-ok", faux: "perdu" },
  "sexe-ok": { type: "planche", images: [[...FEMME, "<c>Paire XX</c>", 23], [...HOMME, "<v>Paire XY</v>", 23]], texte: "<p>En effet, la <r>dernière paire de chromosomes</r> est différente chez la femme (paire <c>XX</c>) et l'homme (paire <v>XY</v>). On les appelle les <r>chromosomes sexuels</r>.</p>", suivant: "q-21" },

  /* partie 3 */
  "q-21": { type: "paires", question: "Regarde attentivement ce caryotype et retrouve l'<r>anomalie chromosomique</r> en cliquant dessus.", images: [{ image: ["caryotype-trisomie.webp", "Caryotype humain à observer"], nom: "Caryotype", bonne: 21 }], suivant: "21-ok", faux: "perdu" },
  "21-ok": { type: "planche", images: [[...TRISOMIE, "", 21]], texte: "<p>Bien vu ! Il y a <r>trois chromosomes</r> sur cette paire !</p><p>Regarde le numéro de la paire, cela ne te dit rien ?</p>", suivant: "q-x" },
  "q-x": { type: "paires", question: "On continue ! Regarde attentivement ce caryotype et retrouve l'<r>anomalie chromosomique</r> en cliquant dessus.", images: [{ image: ["caryotype-turner.webp", "Caryotype humain à observer"], nom: "Caryotype", bonne: 23 }], suivant: "x-ok", faux: "perdu" },
  "x-ok": { type: "planche", images: [[...TURNER, "", 23]], texte: "<p>En effet, il n'y a qu'<r>un seul chromosome X</r> sur cette paire et pas de chromosome Y.</p>", suivant: "q-trisomie" },

  /* partie 4 */
  "q-trisomie": { type: "choix-image", question: "Sélectionne l'image qui représente une <r>TRISOMIE</r>.", images: [["caryotype-trisomie.webp", "Caryotype A"], ["caryotype-turner.webp", "Caryotype B"]], bonnes: [0], suivant: "down", faux: "perdu" },
  down: { type: "planche", titre: "Document 2", images: [[...TRISOMIE, "", 21]], texte: "<p>Bien, c'est le <r>syndrome de Down</r> (trisomie 21).</p><p>Caractéristiques de ce syndrome : déficience intellectuelle, membres courts, face aplatie et malformations digestives, cardiaques et des mains.</p>", suivant: "q-monosomie" },
  "q-monosomie": { type: "choix-image", question: "Sélectionne l'image qui représente une <r>MONOSOMIE</r>.", images: [["caryotype-trisomie.webp", "Caryotype A"], ["caryotype-turner.webp", "Caryotype B"]], bonnes: [1], suivant: "turner", faux: "perdu" },
  turner: { type: "planche", titre: "Document 2", images: [[...TURNER, "", 23]], texte: "<p>Bien, c'est le <r>syndrome de Turner</r> (monosomie sexuelle).</p><p>Caractéristiques de ce syndrome : retard de croissance, problème de fertilité, risque élevé de présenter des malformations congénitales et des anomalies de type cardiovasculaires, rénales et osseuses.</p><p>C'est un syndrome présent seulement chez les <c>filles</c> puisqu'il n'y a pas de chromosome Y !</p>", suivant: "anomalie" },

  anomalie: { type: "anomalie", texte: "<p><r>Anomalie chromosomique</r> : c'est une <r>erreur</r> au niveau du <r>nombre</r> de chromosomes sur une paire.</p>", images: [["chromosome-tordu.webp", "Un chromosome replié"], ["chromosome-droit.webp", "Un chromosome droit"]],
    attention: "<p><r>ATTENTION</r> : ces deux chromosomes forment une paire normale. Ce n'est <r>PAS une anomalie</r> !</p><p>Pense bien que les caryotypes sont des photographies : les chromosomes sont pris dans la position dans laquelle ils sont, puis ils sont réarrangés sur un logiciel de retouche photo.</p><p>Donc un chromosome tordu n'est pas anormal, juste pris malencontreusement dans cette position lors de la photo !</p>", precedent: "turner", suivant: "bravo" },
  /* sommaire : 7 = les sept premières lignes de la page « completer » */
  bravo: { type: "note", titre: "Bravo !", texte: "J'espère que tu as complété ta fiche, sinon tu peux <r>revenir en arrière</r> :<br>clique sur ce qu'il te manque.", sommaire: 7, choix: [["Passer aux suspects", "enquete"]], precedent: "anomalie" },

  /* les suspects : deux caryotypes par suspect, le premier est toujours le bon (l'ordre est mélangé à l'écran) */
  enquete: { type: "mur", montres: 0, texte: "Je dois maintenant retrouver le caryotype qui était présent sur les cellules des cheveux ou des poils présents sur la <r>scène de crime</r>. Malheureusement, j'ai <r>mélangé</r> les caryotypes de ma famille, il va falloir les réarranger.", precedent: "bravo", suivant: "papa" },
  papa: { type: "suspect", qui: 0, question: "Sélectionne le bon caryotype pour <r>papa</r>.", autre: "caryotype-maman.webp", suivant: "mur1", faux: "perdu" },
  mur1: { type: "mur", montres: 1, suivant: "maman" },
  maman: { type: "suspect", qui: 1, question: "Sélectionne le bon caryotype pour <r>maman</r>.", autre: "caryotype-papa.webp", suivant: "mur2", faux: "perdu" },
  mur2: { type: "mur", montres: 2, suivant: "damien" },
  damien: { type: "suspect", qui: 2, question: "Sélectionne le bon caryotype pour <r>Damien</r>.", autre: "caryotype-turner.webp", suivant: "damien-nom", faux: "perdu" },
  "damien-nom": { type: "suspect-question", qui: 2, question: "Bien ! Damien est donc atteint du :", reponses: ["Syndrome de Down", "Syndrome de Turner"], bonnes: [0], suivant: "mur3", faux: "perdu" },
  mur3: { type: "mur", montres: 3, suivant: "tassa" },
  tassa: { type: "suspect", qui: 3, question: "Sélectionne le bon caryotype pour <r>Tassa</r>.", autre: "caryotype-damien.webp", suivant: "tassa-nom", faux: "perdu" },
  "tassa-nom": { type: "suspect-question", qui: 3, question: "Bien ! Tassa est donc atteinte du :", reponses: ["Syndrome de Down", "Syndrome de Turner"], bonnes: [1], suivant: "mur4", faux: "perdu" },
  mur4: { type: "mur", montres: 4, suivant: "fox" },
  fox: { type: "suspect", qui: 4, question: "Sélectionne le bon caryotype pour <r>Fox</r>.", autre: "caryotype-porc.webp", suivant: "fox-nombre", faux: "perdu" },
  "fox-nombre": { type: "suspect-question", qui: 4, question: "Combien y a-t-il de chromosomes chez le chien ?", reponses: ["76", "78", "38", "39"], bonnes: [1], suivant: "mur5", faux: "perdu" },

  /* le coupable */
  mur5: { type: "mur", montres: 5, texte: "Ok, maintenant que j'ai tout le monde, voyons ensemble quelles sont les caractéristiques du <r>caryotype retrouvé</r> sur les poils ou cheveux roux qui étaient sur la scène de crime.", suivant: "indice1" },
  indice1: { type: "accuse", innocents: [], cibles: ["tassa", "maman"], image: ["indice-xy.webp", "Un grand chromosome et un tout petit, notés X et Y, modélisés en 3D"], noms: ["X", "Y"], texte: "La paire de <r>chromosomes sexuels</r> retrouvés sur la scène de crime :", consigne: CONSIGNE_CLIC, suivant: "indice2", faux: "perdu" },
  indice2: { type: "accuse", innocents: ["maman", "tassa"], cibles: ["damien"], image: ["indice-21.webp", "Deux chromosomes de même taille, modélisés en 3D"], noms: ["21"], texte: "Voici la paire de <r>chromosomes N°21</r> du coupable :", consigne: CONSIGNE_CLIC, suivant: "indice3", faux: "perdu" },
  indice3: { type: "accuse", innocents: ["maman", "tassa", "damien"], cibles: ["papa"], image: ["indice-complet.webp", "Des chromosomes modélisés en 3D : 38 paires numérotées, puis un chromosome X et un chromosome Y"], loupe: true, texte: "Voici le <r>caryotype complet</r> du coupable :", consigne: CONSIGNE_CLIC, suivant: "indice4", faux: "perdu" },
  indice4: { type: "accuse", innocents: ["maman", "tassa", "damien", "papa"], cibles: ["fox"], coupable: true, texte: "Clique sur la photo du <r>coupable</r>, vite !", suivant: "prison", faux: "perdu" },
  prison: { type: "prison", qui: 4, tampon: "Coupable", suivant: "bilan1" },

  /* le bilan */
  bilan1: { type: "planche", titre: "Bilan", images: [[...FEMME, "<c>XX : femme</c>", 23], [...HOMME, "<v>XY : homme</v>", 23]],
    texte: "<p>Chaque cellule d'un être humain possède <r>23 paires de chromosomes</r> dans son noyau. La 23ème paire est différente selon le sexe. Une paire de chromosomes <c>XX</c> correspond à une <c>femme</c>, une paire de chromosomes <v>XY</v> correspond à un <v>homme</v>.</p>", precedent: "prison", suivant: "bilan2" },
  bilan2: { type: "planche", titre: "Bilan", images: [[...TRISOMIE, "Trisomie 21", 21]],
    texte: "<p>Un <r>nombre anormal</r> de chromosomes (trisomie, monosomie) empêche le développement de l'embryon ou entraine une <r>modification</r> de certains caractères chez l'individu concerné (ex : T21).</p><p>L'<r>ADN</r> constituant les chromosomes est donc le <r>support de l'information</r> qui détermine les <r>caractères héréditaires</r>.</p>", precedent: "bilan1", suivant: "completer" },

  perdu: { type: "minuteur", secondes: 10, labo: { titre: "Test du laboratoire", texte: "Faux" }, enquete: { titre: "Non, non, non et non !", texte: "Ce n'est pas ça...<br>Il faut que je recommence !" } },

  /* les numéros suivent la fiche papier */
  completer: { type: "completer", titre: "Complète ta fiche activité", texte: "Une question sans réponse ? Clique dessus pour revoir la bonne page.", liens: [
    { nom: "Question 1", detail: "Définition du caryotype", vers: "rappel" },
    { nom: "Question 2", detail: "Document 1 :<br>deux caryotypes humains", vers: "document1" },
    { nom: "Question 3", detail: "Nombre de chromosomes et de paires", vers: "nombre-ok" },
    { nom: "Question 4", detail: "Différence entre la femme et l'homme", vers: "sexe-ok" },
    { nom: "Question 5", detail: "Document 2 :<br>syndrome de Down", vers: "down" },
    { nom: "Question 5", detail: "Document 2 :<br>syndrome de Turner", vers: "turner" },
    { nom: "Question 6", detail: "Définition de l'anomalie chromosomique", vers: "anomalie" },
    { nom: "Question 7", detail: "Chromosomes et caractères héréditaires", vers: "bilan2" },
    { nom: "Question 8", detail: "Qui a tué Monsieur Lapin ?", vers: "prison" },
    { nom: "Bilan", detail: "Les chromosomes sexuels", vers: "bilan1" }] },

  /* Bonus en pixel art, ouvert une fois l'enquête finie. Espèces, durées et règles : en tête de bonus.js.
     pixels : titres dessinés en pixels, en majuscules. Une lettre nouvelle doit être ajoutée à LETTRES ou ACCENTS (bonus.js). */
  bonus: { type: "bonus", titre: "Caryotypes, s'il vous plaît", precedent: "completer", bouton: "Bonus : Caryotypes, s'il vous plaît",
    pixels: { titre: "CARYOTYPES,", suite: "S'IL VOUS PLAÎT", jour: "JOUR", rendu: "COMPTE RENDU", conforme: "CONFORME", erreur: "ERREUR", blame: "BLÂME !", pause: "PAUSE", soir: "18 HEURES", renvoye: "RENVOYÉ !" },
    histoire: "Te voilà au laboratoire. Tes collègues sont fatigués : certains comptes rendus sont <r>faux</r>.",
    modeles: "Modèles simplifiés : le nombre de chromosomes est réel, leur forme est simplifiée.",
    /* consignes du matin : jours 1, 2, 3, puis tous les suivants */
    matins: [
      ["<r>Range</r> les chromosomes en vrac avec leur paire.", "<r>Compte</r> les chromosomes et les paires.", "<r>Tamponne</r> : « Conforme » si le compte rendu est juste,<br>« Erreur » s'il est faux. Dans ce cas, clique aussi sur la ligne fausse."],
      ["<r>Nouvelle consigne</r> : vérifie aussi l'<r>espèce</r><br>et la <r>dernière paire</r>, XX ou XY.", "La <r>paire sexuelle</r> est toujours la dernière.<br><r>Y</r> est toujours plus petit que <r>X</r>.", "Un pense-bête donne le nombre de chromosomes de chaque espèce."],
      ["<r>Nouvelle consigne</r> : cherche les <r>anomalies chromosomiques</r>.", "<r>Trisomie</r> : un chromosome en trop. <r>Monosomie</r> : un chromosome manquant.", "Une anomalie bien notée est <r>conforme</r> : tu vérifies le compte rendu, pas la personne."],
      ["Toutes les espèces se mélangent.", "Les journées sont <r>de plus en plus courtes</r>."]],
    objectif: "Au moins {n} dossiers justes avant 18 h.<br>Au troisième blâme, tu es renvoyé.",
    /* phrases du soir : jours 1, 2 et 3 */
    soirs: ["Chaque espèce a son nombre de chromosomes : 8 chez la drosophile, 20 chez le maïs.", "Le lapin a 44 chromosomes, l'être humain 46, le chimpanzé 48 : ce nombre ne dit pas si une espèce est plus complexe qu'une autre.", "Les anomalies chromosomiques existent aussi chez les animaux : certains chats mâles sont XXY."],
    lignes: { espece: "Espèce", nombre: "Nombre de chromosomes", paires: "Nombre de paires", anomalie: "Anomalie", sexe: "Dernière paire" }, notes: { sexe: "Y est plus petit que X" },
    aides: { ranger: "Range les chromosomes en vrac.", non: "Ce n'est pas sa place.", tamponner: "Compare, puis tamponne.", ligne: "Clique sur la ligne fausse." },
    range: "Tout est rangé.<br>Le compte rendu est-il juste ?", revoir: "Ligne à revoir :", suivant: "Dossier suivant", continuer: "Continuer",
    commencer: "Commencer la journée", reprendre: "Reprendre", demain: "Jour suivant", retour: "Retour à la fiche", arret: "L'horloge est arrêtée.",
    dossiers: "Dossiers justes", minimum: "minimum {n}", blames: "Blâmes", total: "Dossiers justes en tout :", trop: "C'est ton troisième blâme.", peu: "Il fallait au moins {n} dossiers justes.",
    records: "Records de cet ordinateur", vide: "Aucun record pour l'instant.", nouveau: "Nouveau record !", pseudo: "Ton pseudo :", changer: "Changer",
    pseudos: ["Loupe", "Indice", "Microscope", "Enquêteur", "Détective", "Chromosome", "Caryotype", "Pipette", "Laborantin", "Éprouvette", "Drosophile", "Tampon"] },
};
