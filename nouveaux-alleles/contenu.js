/*! © 2026 Damien Campagnaud. Tous droits réservés, hors contenus d'autres auteurs cités dans les crédits.
    Copie, modification ou republication interdites sans son autorisation écrite.
    Original : https://damiencampagnaud.github.io/nouveaux-alleles/ */
/* Tous les textes de l'activité. C'est le seul fichier à modifier pour changer un dialogue,
   une question ou un crédit. <r>…</r> = rouge, <v>…</v> = vert, <b>…</b> = bleu.
   notion = ligne du bilan de fin ; relire = document indiqué à l'élève après une erreur. */

const CREDITS = [
  { quoi: "Personnages, décors et extraits de My Hero Academia",
    source: "Manga : © Kōhei Horikoshi / Shūeisha. Anime : © K. Horikoshi / Shūeisha, My Hero Academia Production Committee, studio Bones." },
  { quoi: "Illustration d'Izuku en action (problématique)", source: "Rendu mis en ligne par « aaliez » (DeviantArt), d'après My Hero Academia." },
  { quoi: "Illustration d'Izuku en costume (page de fin)", source: "Rendu mis en ligne par « dglproductions » (DeviantArt), d'après My Hero Academia." },
  { quoi: "Décor du laboratoire", source: "Samuel Inkiläinen." },
  { quoi: "Silhouette du père (Hisashi Midoriya)", source: "iStock, image n° 1326561610." },
  { quoi: "Photographies des drosophiles et schéma de la transmission d'une mutation", source: "lelivrescolaire.fr" },
  { quoi: "Photographie d'hétérochromie", source: "Rakesh Ahuja, MD, <a href='https://commons.wikimedia.org/wiki/File:Heterochromia_Iridis.jpg' target='_blank' rel='noopener'>Wikimedia Commons</a>, licence <a href='https://creativecommons.org/licenses/by-sa/3.0/deed.fr' target='_blank' rel='noopener'>CC BY-SA 3.0</a>, image réduite" },
  { quoi: "Photographie de la vache Blanc Bleu Belge", source: "Stoolhog, <a href='https://commons.wikimedia.org/wiki/File:Belgische_blauwe.jpg' target='_blank' rel='noopener'>Wikimedia Commons</a>, licence <a href='https://creativecommons.org/licenses/by-sa/3.0/deed.fr' target='_blank' rel='noopener'>CC BY-SA 3.0</a>, image réduite" },
  { quoi: "Radiographie de la maladie des os de verre", source: "Hellerhoff, <a href='https://commons.wikimedia.org/wiki/File:Osteogenesis_imperfecta_Roentgenaufnahmen_bei_einem_Neugeborenen_0W_-_CR_-_001.jpg' target='_blank' rel='noopener'>Wikimedia Commons</a>, licence <a href='https://creativecommons.org/licenses/by-sa/4.0/deed.fr' target='_blank' rel='noopener'>CC BY-SA 4.0</a>, image recadrée" },
  { quoi: "Photographie de polydactylie", source: "Wilhelmy, <a href='https://commons.wikimedia.org/wiki/File:6_Finger.JPG' target='_blank' rel='noopener'>Wikimedia Commons</a>, licence <a href='https://creativecommons.org/licenses/by-sa/4.0/deed.fr' target='_blank' rel='noopener'>CC BY-SA 4.0</a>, image recadrée" },
  { quoi: "Photographie de Fedor Jeftichew, atteint d'hypertrichose (XIXe siècle)", source: "Charles Eisenmann, <a href='https://commons.wikimedia.org/wiki/File:Fedor_Jeftichew_portrait.jpg' target='_blank' rel='noopener'>Wikimedia Commons</a>, domaine public, image recadrée" },
  { quoi: "Photographie du syndrome de l'homme-arbre", source: "Monirul Alam, <a href='https://commons.wikimedia.org/wiki/File:World%27s_4th_a_Tree_Man.jpg' target='_blank' rel='noopener'>Wikimedia Commons</a>, licence <a href='https://creativecommons.org/licenses/by-sa/4.0/deed.fr' target='_blank' rel='noopener'>CC BY-SA 4.0</a>, image recadrée, éclaircie et mise en couleur (original en noir et blanc)" },
  { quoi: "Photographies des yeux", source: "LeuschteLampe, <a href='https://commons.wikimedia.org/wiki/File:Farbverlauf_Augenfarben.jpg' target='_blank' rel='noopener'>Wikimedia Commons</a>, domaine public" },
  { quoi: "Photographies des cheveux", source: "Montage de Jujutacular, <a href='https://commons.wikimedia.org/wiki/File:Hair_colors.jpg' target='_blank' rel='noopener'>Wikimedia Commons</a>, licence <a href='https://creativecommons.org/licenses/by-sa/3.0/deed.fr' target='_blank' rel='noopener'>CC BY-SA 3.0</a>, image recomposée" },
  { quoi: "Vidéo bonus", source: "My Hero Academia, saison 1, épisode 1, chaîne YouTube Crunchyroll / Kazé." },
  { quoi: "Bonus « Copie conforme »", source: "Jeu, dessins et musique faits pour cette activité. Il simplifie la réalité : les deux brins de l'ADN sont complémentaires et sont copiés tous les deux, et une cellule se trompe beaucoup moins souvent qu'un joueur." },
];

const AVERTISSEMENT = `
  <p>Cette activité a été conçue par <strong>Damien Campagnaud</strong>, collège Jean Jaurès de Cenon, pour un cours de SVT de 3ème. Elle est gratuite et sans but commercial.</p>
  <p>Elle compare les super-pouvoirs de <strong>My Hero Academia</strong> à de vraies mutations humaines. Les images servent uniquement à illustrer ce cours et restent la propriété de leurs auteurs.</p>
  <p><strong>My Hero Academia</strong> © Kōhei Horikoshi / Shūeisha. Anime © My Hero Academia Production Committee, studio Bones.<br>Ce site n'est ni affilié à ces ayants droit, ni approuvé par eux.</p>
  <p class="attention">Certaines pages montrent des photographies de personnes atteintes de maladies génétiques. Elles sont à regarder avec respect.</p>`;

/* Affiché en haut de « Sources et crédits ». */
const DROITS = `
  <p><strong>© 2026 Damien Campagnaud. Tous droits réservés.</strong><br>Les textes, les questions, le scénario et le programme de cette activité ne peuvent pas être copiés, modifiés ou republiés sans son autorisation écrite. Les personnages, les images, les vidéos et les polices d'autres auteurs gardent leurs propres droits, indiqués ci-dessous.</p>`;

const APPART = "fond-appartement.jpg", COULOIR = "fond-couloir.jpg", LABO = "fond-labo-documents.jpg";
const IZUKU = "izuku", AIZAWA = "aizawa", DUO = "duo";

const SCENES = {
  accueil: { type: "titre", titre: "L'apparition de nouveaux allèles", haut: "Campagnaud Damien", bas: "Collège Jean Jaurès – Cenon", slogan: "Are you ready ? Plus ultraaaaa !", suivant: "avertissement" },
  avertissement: { type: "avertissement", precedent: "accueil", suivant: "intro" },
  intro: { type: "video", titre: "Watch me !", nom: "Google Drive", url: "https://drive.google.com/file/d/1UNcXPhaIADCpx3xuDA8azREvtVjldNue/preview", precedent: "avertissement", suivant: "problematique" },
  problematique: { type: "problematique", texte: "Les super-héros avec des super-pouvoirs pourront-ils exister un jour ?", suivant: "ua" },

  ua: { type: "dialogue", fond: "fond-ua.jpg", perso: IZUKU, texte: "Bienvenue à l'U.A., l'académie des super-héros, je m'appelle Midoriya Izuku.<br>Je serai ton guide pour aujourd'hui !", suivant: "couloir" },
  couloir: { type: "dialogue", fond: COULOIR, perso: IZUKU, texte: "Le but de cette journée est de savoir s'il est possible d'obtenir des super-pouvoirs dans ton monde. Dans le mien on les appelle des « alters ». Ici c'est ma classe !", precedent: "ua", suivant: "aizawa" },
  aizawa: { type: "dialogue", fond: COULOIR, perso: AIZAWA, texte: "Yo, je suis Aizawa le prof principal de la 1-A, mais tu peux m'appeler Eraserhead.<br>Viens avec moi que je t'en apprenne un peu plus<br>sur le mécanisme qu'on appelle mutation.", precedent: "couloir", suivant: "labo-intro" },
  "labo-intro": { type: "dialogue", fond: LABO, perso: AIZAWA, texte: "Bienvenue au labo, ici tu vas pouvoir en apprendre plus sur la mutation.<br>Je te laisse faire tes recherches, reviens vers moi quand tu as fini.", precedent: "aizawa", suivant: "labo" },

  labo: { type: "exploration", fond: LABO, consigne: "Ouvre les 3 documents qui brillent : la flèche apparaîtra ensuite.", consigneFin: "Tu as tout ouvert ! Clique sur la flèche quand tu as fini de lire.",
    zones: [
      { nom: "Document 1 : les drosophiles", vers: "doc1", forme: "671,59 948,2 964,252 684,271" },
      { nom: "Document 2 : la transmission d'une mutation", vers: "doc2", forme: "1053,535 1132,523 1157,576 1081,594" },
      { nom: "Quelques exemples de mutations", vers: "ex1", forme: "157,281 267,281 303,257 343,245 405,249 405,261 379,273 377,297 337,297 273,337 353,341 395,363 363,400 328,413 327,467 133,467 137,400 150,333 127,327 127,303 157,303", lumiere: "341,297 375,297 474,466 262,466" },
    ], precedent: "labo-intro", suivant: "avant-test" },
  doc1: { type: "drosophiles", texte: `
      <p>Le gène Antennapedia est porté par la troisième paire de chromosomes chez la drosophile. Il contrôle la formation des pattes chez les insectes. Chez la <b>drosophile mutante</b>, ce <r>gène</r> a subi une <r>modification</r> qu'on appelle une <r>mutation</r>. Cette mutation a créé un <r>nouvel allèle du gène</r>, ce qui peut entraîner la formation de pattes sur la tête de la drosophile.</p>
      <p>Les mutations apparaissent <r>au hasard</r> lorsque les cellules se multiplient ou à cause de <r>facteurs</r> présents dans l'environnement comme le Soleil ou certains produits chimiques.</p>
      <p>À l'inverse, d'autres mutations peuvent faire disparaître des membres, c'est pour cela que les serpents n'ont pas de pattes, alors qu'ils possèdent normalement les gènes pour en avoir.</p>
      <p>Les mutations ne peuvent modifier que des <r>caractères biologiques</r> et ne peuvent malheureusement <strong>pas</strong> donner de super-pouvoirs.</p>`, suivant: "labo" },
  doc2: { type: "schema", texte: "À chaque division cellulaire, la cellule recopie son ADN : il y a une chance sur un milliard qu'elle se trompe et provoque une mutation.<br>La majorité des mutations ne sont pas transmises à la descendance, et ne forment donc pas de nouveaux allèles dans la population.",
    bulles: ["Au niveau des cellules du corps", "Au niveau des cellules des gonades"], suivant: "labo" },
  ex1: { type: "comparaison", titre: "Quelques exemples de mutations", fictif: { image: "shoji.png", alt: "Mezo Shoji et ses bras multiples", nom: "Mezo Shoji – Tentapoulpe", texte: "Alter : bras cloneurs – il peut modifier la structure de ses bras comme bon lui semble (oreilles, yeux, autres bras...)" },
    reel: { image: "polydactylie.jpg", contexte: "Cette personne a six doigts à chaque main.", alt: "Main portant six doigts", nom: "Polydactylie", texte: "Symptôme : se manifeste par la présence d'un ou plusieurs doigts supplémentaires au niveau de la main ou d'un ou plusieurs orteils au niveau des pieds" }, suivant: "ex2" },
  ex2: { type: "comparaison", fictif: { image: "shishida.png", alt: "Jurota Shishida, couvert de fourrure", nom: "Jurota Shishida", texte: "Alter : Beast – il peut se transformer en bête monstrueuse, augmentant ainsi sa taille, sa puissance et ses sens" },
    reel: { image: "hypertrichose.jpg", contexte: "Fedor Jeftichew, artiste de cirque russe photographié vers 1880 : son père avait la même maladie.‍‌‌‌‍‌‌‍‌‌‌‌‍‍‌‍‍‌‌‍‌‌‍‍‌‍‍‌", alt: "Homme atteint d'hypertrichose, le visage couvert de poils", nom: "Hypertrichose – syndrome du loup-garou", texte: "Symptôme : se manifeste par une pilosité envahissante sur une partie du corps ou sa totalité" }, precedent: "ex1", suivant: "ex3" },
  ex3: { type: "comparaison", fictif: { image: "kamui.png", alt: "Shinji Nishiya, dont le corps est en bois", nom: "Shinji Nishiya – le dieu sylvestre", texte: "Alter : arborescence – lui permet de manipuler le bois de son corps de la manière dont il le souhaite" },
    reel: { image: "homme-arbre.jpg", contexte: "Abul Bajandar, un Bangladais de 25 ans, photographié à l'hôpital en 2016.", alt: "Homme atteint d'épidermodysplasie verruciforme, les mains levées et couvertes de cornes", nom: "Épidermodysplasie verruciforme – syndrome de l'homme-arbre", texte: "Symptôme : se manifeste par une poussée anarchique de cornes cutanées" }, precedent: "ex2", suivant: "ex4" },
  ex4: { type: "comparaison", fictif: { image: "todoroki.png", alt: "Shoto Todoroki, un œil gris et un œil bleu", nom: "Shoto Todoroki", texte: "Alter : moitié glace, moitié feu – son corps est partagé en deux, jusqu'à la couleur de ses cheveux et de ses yeux" },
    reel: { image: "heterochromie.jpg", contexte: "Photo prise par un médecin : cette personne a un œil bleu et un œil marron.", alt: "Un œil bleu et un œil marron chez la même personne", nom: "Hétérochromie", texte: "Symptôme : se manifeste par deux yeux de couleurs différentes. Une mutation peut en être la cause" }, precedent: "ex3", suivant: "ex5" },
  ex5: { type: "comparaison", fictif: { image: "all-might.png", alt: "All Might, aux muscles gigantesques", nom: "All Might", texte: "Alter : One For All – lui donne une force immense et des muscles gigantesques" },
    reel: { image: "vache-blanc-bleu.jpg", contexte: "Une vache Blanc Bleu Belge : une mutation empêche son corps de limiter la taille de ses muscles.", alt: "Vache Blanc Bleu Belge, aux muscles très développés", nom: "Hypertrophie musculaire", texte: "Symptôme : se manifeste par des muscles très développés. Fréquente chez cette race de vache, elle existe aussi chez l'humain, mais elle est très rare" }, precedent: "ex4", suivant: "ex6" },
  ex6: { type: "comparaison", fictif: { image: "izuku-action.png", alt: "Izuku Midoriya en plein combat", nom: "Izuku Midoriya", texte: "Alter : One For All – trop puissant pour son corps au début, il lui brise les os quand il l'utilise" },
    reel: { image: "os-de-verre.jpg", contexte: "Radiographie d'un nouveau-né : plusieurs de ses os sont déjà cassés.", alt: "Radiographie du bras d'un nouveau-né, dont les os sont déformés et cassés", nom: "Ostéogenèse imparfaite – maladie des os de verre", texte: "Symptôme : se manifeste par des os très fragiles, qui cassent au moindre choc" }, precedent: "ex5", suivant: "labo" },

  "avant-test": { type: "dialogue", fond: COULOIR, perso: AIZAWA, texte: "C'est bon, tu as fini tes recherches ? C'est l'heure pour toi de passer au test.", precedent: "labo", suivant: "bosse" },
  bosse: { type: "dialogue", fond: "aizawa-sourire.gif", texte: "J'espère pour toi que tu as bien bossé !", grand: true, suivant: "q1" },

  /* Questions : « bonnes » donne la position des bonnes réponses, en comptant à partir de 0. */
  q1: { type: "question", notion: "Définition d'une mutation", relire: "Document 1", fond: "fond-classe.jpg", etiquette: "Question 1", question: "Qu'est-ce qu'une mutation ?", reponses: ["Une modification d'un alter", "Une modification d'un gène", "Une modification d'une drosophile", "Affectation d'un employé à un autre poste"], bonnes: [1], suivant: "q2", faux: "faux" },
  q2: { type: "question", notion: "Origine des mutations", relire: "Document 1", fond: "fond-classe.jpg", etiquette: "Question 2", question: "Comment apparaissent les mutations ? (2 bonnes réponses)", reponses: ["Par hasard", "Parce que l'individu en a besoin", "À cause de facteurs environnementaux", "En buvant un agent de mutation"], bonnes: [0, 2], suivant: "q3", faux: "faux" },
  q3: { type: "question", notion: "Exemples de mutations humaines", relire: "les exemples de mutations", fond: "fond-classe.jpg", etiquette: "Question 3", question: "Qu'est-ce qui n'existe pas dans la réalité ?", reponses: ["Le syndrome du loup-garou", "Le syndrome de l'homme-arbre", "Le syndrome du dauphin", "La polydactylie"], bonnes: [2], suivant: "q4", faux: "faux" },
  q4: { type: "question", notion: "Transmission d'un nouvel allèle", relire: "Document 2", fond: "fond-classe.jpg", etiquette: "Question 4", question: "Quelles sont les 2 conditions pour qu'un nouvel allèle apparaisse dans la population ?", reponses: ["La mutation doit apparaître dans n'importe quelle cellule du corps", "La mutation doit apparaître dans les cellules des gonades", "Il faut que le gamète portant la mutation soit à l'origine d'une fécondation", "Il faut que le gamète portant la mutation soit à l'origine d'une méiose"], bonnes: [1, 2], suivant: "q5", faux: "faux" },
  q5: { type: "question", notion: "Fréquence des mutations", relire: "Document 2", fond: "fond-classe.jpg", etiquette: "Question 5", question: "Quand une cellule recopie son ADN, quelle est la probabilité<br>pour qu'elle se trompe et provoque une mutation ?", reponses: ["1 chance sur 1 000", "1 chance sur 1 000 000", "1 chance sur 1 000 000 000", "1 chance sur 1 000 000 000 000"], bonnes: [2], suivant: "reussi", faux: "faux" },
  faux: { type: "dialogue", fond: "classe.gif", enHaut: true, grand: true, texte: "Wrong answer", indice: true, suivant: "echec" },
  echec: { type: "minuteur", fond: COULOIR, perso: AIZAWA, secondes: 10, son: "minuteur.mp3", texte: "T'as pas bossé du tout en fait... Tu veux te faire virer ?<br>Je te conseille de retourner au labo pour en apprendre plus,<br>sinon retente le test depuis le début.", gauche: ["Retour au labo", "labo"], droite: ["Recommencer le test", "q1"] },
  reussi: { type: "dialogue", fond: "aizawa-sourire.gif", grand: true, texte: "Bien joué, tu t'en sors pour cette fois.", suivant: "felicitations" },

  felicitations: { type: "dialogue", fond: COULOIR, perso: IZUKU, texte: "Toutes mes félicitations pour ta réussite au test !<br>Suis-moi, j'aimerais te parler de quelque chose...", suivant: "appart1" },
  appart1: { type: "dialogue", fond: APPART, perso: IZUKU, texte: "Voilà, j'habite ici. J'voulais t'emmener ici pour te parler un peu de mon passé.<br>Comme tu le sais certainement déjà, je suis né sans alter.", precedent: "felicitations", suivant: "appart2" },
  appart2: { type: "dialogue", fond: APPART, perso: IZUKU, texte: "Pourtant mes deux parents ont des pouvoirs... Et la plupart de mes camarades aussi.<br>Je ne comprends pas du tout pourquoi...", precedent: "appart1", suivant: "cabinet-intro" },
  "cabinet-intro": { type: "dialogue", fond: "fond-cabinet.jpg", texte: "Je me souviens encore du moment où le docteur me l'a annoncé...<br>Peut-être qu'en t'expliquant ce qu'il s'est passé,<br>tu pourrais m'expliquer pourquoi je suis né comme ça ?", precedent: "appart2", suivant: "cabinet" },
  cabinet: { type: "exploration", fond: "fond-cabinet.jpg", consigne: "Clique sur la radio, le docteur et la famille, puis sur la flèche quand tu as fini.",
    zones: [
      { nom: "Document 3 : la radio du pied", vers: "doc3", forme: "232,66 305,80 305,195 232,188" },
      { nom: "Le docteur : le savais-tu ?", vers: "savais-tu", bulle: "parole", forme: "171,268 182,248 212,233 287,226 341,231 353,248 359,262 361,316 378,319 384,346 385,401 395,428 429,440 440,456 474,469 489,496 487,513 496,520 487,571 458,611 457,645 489,669 487,681 457,685 423,679 419,691 401,689 390,678 360,687 362,706 345,710 336,683 324,669 249,679 247,696 229,700 226,669 260,652 313,638 314,574 226,557 195,435 175,319" },
      { nom: "Document 4 : l'arbre généalogique", fenetre: "arbre", bulle: "pensee", forme: "632,408 633,374 657,370 667,350 682,348 701,355 708,367 731,370 734,414 725,435 711,443 718,454 742,435 786,380 803,350 789,319 789,272 803,250 840,241 864,239 874,255 871,340 873,408 871,462 870,526 880,533 878,545 837,550 835,608 871,622 874,645 857,653 813,635 806,659 783,662 759,655 776,615 759,543 743,509 730,540 728,554 698,557 698,605 738,625 738,638 708,638 667,632 643,644 633,638 635,618 677,605 679,564 664,560 657,590 645,588 647,560 635,530 643,506 660,479 667,452 657,442 657,425" },
    ], precedent: "cabinet-intro", suivant: "aide" },
  doc3: { type: "radio", texte: `
      <p>Les super-pouvoirs dans My Hero Academia, qu'on appelle des « <r>alters</r> », sont apparus <r>par hasard</r> sur Terre. Puis, ils se sont répandus un peu partout dans le monde jusqu'à ce que presque 80 % de la population en présente un.</p>
      <p>Les individus disposant de ces super-pouvoirs ont aussi une particularité physique. Ils n'ont plus d'articulation sur le petit orteil.</p>
      <p>On note « <r>P</r> » l'allèle portant la <r>mutation</r>.<br>Et « <v>N</v> » l'allèle <v>normal</v>.</p>
      <p>De plus, il apparaît que la mutation entraînant ce nouveau caractère est <r>dominante</r> par rapport à l'allèle « normal ».</p>
      <p>Le jeune Midoriya, lui, fait partie des 20 % de la population sans alter. Le médecin lui indique qu'il dispose aussi d'une articulation à son petit orteil.</p>`, suivant: "cabinet" },
  "savais-tu": { type: "savaistu", titre: "Le savais-tu ?", texte: `
      <p>Toute la diversité des <r>phénotypes</r> qui existe chez l'être humain est due aux différents <r>allèles</r>. Ces allèles sont apparus grâce à des <r>mutations</r> des <r>gènes</r> préexistants.</p>
      <p>De nombreux nouveaux phénotypes sont apparus au cours de l'<r>évolution</r> comme les yeux bleus ou la couleur des cheveux blonds.</p>
      <p>De plus, chaque être humain actuel possède dans son <r>génotype</r> des allèles issus de mutations antérieures.</p>`, chute: "Nous sommes donc tous des mutants !", suivant: "cabinet" },
  aide: { type: "dialogue", fond: APPART, perso: IZUKU, texte: "Voilà, c'est tout ce dont je me souviens...<br>Tu penses pouvoir m'aider ?", precedent: "cabinet", suivant: "arbre" },
  arbre: { type: "arbre", notion: "Génotype et phénotype", relire: "Document 3", reponses: { mere: ["P//N", "N//P"], pere: ["P//N", "N//P"], enfant: ["N//N"] }, precedent: "aide", suivant: "pourquoi" },
  pourquoi: { type: "dialogue", fond: APPART, perso: IZUKU, texte: "Alors pourquoi je suis né comme ça ?", precedent: "arbre", suivant: "qa" },
  qa: { type: "question", notion: "Allèles dominants et récessifs", relire: "Documents 3 et 4", fond: APPART, etiquette: "Question", question: "Pourquoi Midoriya Izuku est-il né sans alter ?", reponses: ["Ses parents lui ont transmis 2 allèles dominants avec la mutation", "Ses parents lui ont transmis 2 allèles dominants sans la mutation", "Ses parents lui ont transmis 2 allèles récessifs avec la mutation", "Ses parents lui ont transmis 2 allèles récessifs sans la mutation"], bonnes: [3], suivant: "proba", faux: "qa-non" },
  "qa-non": { type: "dialogue", indice: true, fond: APPART, perso: IZUKU, texte: "Non non, ce n'est pas possible ça... As-tu une autre idée ?", suivant: "qa" },
  proba: { type: "dialogue", fond: APPART, perso: IZUKU, texte: "Wow... Ok... Mais quelle est la probabilité que cela arrive ?<br>Je n'en reviens pas d'être aussi malchanceux !", suivant: "allmight1" },
  allmight1: { type: "dialogue", fond: APPART, perso: DUO, texte: "Plus ultraaaaaaaaa !<br>Laisse-moi t'expliquer, jeune Midoriya !", precedent: "proba", suivant: "allmight2" },
  allmight2: { type: "dialogue", fond: APPART, perso: DUO, texte: "Pour connaître la réponse, il faut faire un tableau de croisement !", precedent: "allmight1", suivant: "tab1" },

  tab1: { type: "tableau", etape: 0, texte: "Voici un tableau de croisement, il permet de calculer la probabilité qu'un enfant issu d'un croisement entre 2 parents possède un phénotype particulier.", precedent: "allmight2", suivant: "tab2" },
  tab2: { type: "tableau", etape: 1, texte: "Dans un premier temps, on note le génotype et le phénotype des parents dans les cases les plus à l'extérieur du tableau.", precedent: "tab1", suivant: "tab3" },
  tab3: { type: "tableau", etape: 2, texte: "Dans un second temps, on note toutes les possibilités des génotypes des gamètes appartenant aux parents dans les cases associées.", precedent: "tab2", suivant: "tab4" },
  tab4: { type: "tableau", etape: 3, texte: "Enfin, on réalise les croisements/fécondations entre les différents gamètes en notant le génotype et le phénotype de la cellule-œuf obtenue dans les cases associées.", precedent: "tab3", suivant: "exercice" },
  exercice: { type: "exercice", notion: "Tableau de croisement", relire: "les étapes du tableau de croisement", texte: "À toi de jouer ! Réalise le tableau de croisement avec les parents du jeune Midoriya.", aide: "Glisse une carte dans une case, ou clique sur la carte puis sur la case. Pour la retirer, glisse-la hors du tableau.", precedent: "tab4", suivant: "tab-ok" },
  "tab-ok": { type: "calcul", notion: "Lecture du tableau de croisement", relire: "Document 3", consigne: "Clique dans le tableau sur les enfants nés sans super-pouvoir, puis complète :", cases: [3], sur: 4, texte: "Bien joué ! Tu n'as plus qu'à calculer la probabilité que le jeune Midoriya avait d'être né sans super-pouvoir avant de continuer !", suivant: "alors" },
  alors: { type: "dialogue", fond: APPART, perso: IZUKU, texte: "Alors, quelle était la probabilité ?", precedent: "tab-ok", suivant: "qb" },
  qb: { type: "question", notion: "Calcul d'une probabilité", relire: "ton tableau de croisement", fond: APPART, etiquette: "Question", question: "Quelle était la probabilité que le jeune Midoriya Izuku soit né sans alter ?", reponses: ["1 chance sur 4 soit 25 %", "2 chances sur 4 soit 50 %", "3 chances sur 4 soit 75 %", "4 chances sur 4 soit 100 %"], bonnes: [0], suivant: "merci", faux: "qb-non" },
  "qb-non": { type: "dialogue", indice: true, fond: APPART, perso: IZUKU, texte: "Non non, ce n'est pas possible ça... As-tu une autre idée ?", suivant: "qb" },

  merci: { type: "dialogue", fond: APPART, perso: IZUKU, texte: "D'accord, bon... Merci de ton aide dans tous les cas !", suivant: "allmight3" },
  allmight3: { type: "dialogue", fond: APPART, perso: DUO, texte: "Plus ultraaaaaaaaa !<br>Jeune Midoriya, j'ai à te parler, viens avec moi s'il te plaît.", precedent: "merci", suivant: "adieu" },
  adieu: { type: "dialogue", fond: APPART, perso: IZUKU, texte: "Bon, il faut que j'y aille ! J'espère que cette journée t'a plu !<br>Merci encore pour ton aide, à la prochaine !", precedent: "allmight3", suivant: "bilan" },
  bilan: { type: "bilan", texte: `
      <p>Les <r>mutations</r> sont des modifications de l'<r>ADN</r> qui apparaissent très rarement par <r>hasard</r> ou à cause de <r>facteurs environnementaux</r>.</p>
      <p>Mais lorsqu'elles apparaissent dans un <r>gamète</r> et que celui-ci permet la formation d'un nouvel individu lors de la <r>fécondation</r>, alors un <r>nouvel allèle</r> apparaît dans la population.</p>
      <p>Malheureusement, il est <r>impossible</r> d'obtenir des super-pouvoirs comme dans nos films et nos animés favoris !</p>`, suivant: "resultats" },
  resultats: { type: "resultats", titre: "Ton parcours", precedent: "bilan", suivant: "completer" },

  /* « fiche » : questions de la fiche élève concernées ; « avant » : exercice à réussir pour ouvrir la page corrigée. */
  completer: { type: "completer", titre: "Ta fiche est-elle complète ?", texte: "S'il te manque quelque chose, clique sur l'endroit où tu veux retourner. Sinon, continue avec la flèche.",
    liens: [
      { nom: "Document 1", detail: "Les mutations", fiche: "Questions 1, 2 et 3", vers: "doc1" },
      { nom: "Document 2", detail: "La transmission d'une mutation", fiche: "Questions 1, 2 et 4", vers: "doc2" },
      { nom: "Exemples", detail: "Pouvoirs et maladies réelles", fiche: "Question 8", vers: "ex1" },
      { nom: "Document 3", detail: "Les alters", fiche: "Questions 5 et 6", vers: "doc3" },
      { nom: "Document 4", detail: "L'arbre généalogique", fiche: "Question 6", vers: "arbre" },
      { nom: "Méthode", detail: "Construire un tableau de croisement", fiche: "Question 7", vers: "tab1" },
      { nom: "Tableau", detail: "Le tableau de la famille Midoriya", fiche: "Question 7", vers: "tab-ok", avant: "exercice" },
      { nom: "Le savais-tu ?", detail: "Tous mutants !", fiche: "Pour aller plus loin", vers: "savais-tu" },
      { nom: "Bilan", detail: "Répondre à la problématique", fiche: "Question 8", vers: "bilan" },
    ], precedent: "resultats", suivant: "fin" },
  fin: { type: "titre", fin: true, titre: "Winner", slogan: "Merci d'avoir joué !", signature: "Campagnaud Damien – Collège Jean Jaurès – Cenon", precedent: "completer", suivant: "memory", bonus: { texte: "Bonus : Copie conforme", vers: "copie" } },
  /* Bonus « Copie conforme » (bonus.js). {mot} est remplacé par un nombre ou un nom ; les listes de deux mots sont [singulier, pluriel]. */
  copie: { type: "copie", titre: "Copie conforme", precedent: "fin", image: "L'intérieur d'une cellule : un ADN défile et se copie, bande par bande.",
    regle: "Tu es la cellule : avant de te diviser, recopie ton ADN sans te tromper.<br>Chaque erreur est une mutation. Trop d'erreurs, et la cellule s'autodétruit.",
    modes: {
      classique: { nom: "Classique", aide: "Copie la bande entourée.<br>Tu peux prendre un peu d'avance.", depart: "Prends ton temps, le ruban t'attend" },
      rythme: { nom: "En rythme", aide: "Appuie sur le temps de la musique.<br>Les bandes grises se copient toutes seules.", depart: "Appuie quand la bande arrive dans le cadre, en rythme" },
    },
    niveaux: {
      facile: { nom: "Facile", aide: "Plus lent. Les couleurs changent." },
      normal: { nom: "Normal", aide: "Les couleurs changent, des bandes se cachent." },
      difficile: { nom: "Difficile", aide: "Et parfois, plus de flèches !" },
    },
    effets: {
      soleil: { nom: "Coup de soleil !", aide: "Les bandes sont cachées jusqu'au dernier moment" },
      fumee: { nom: "Fumée de tabac !", aide: "Plus de flèches : fie-toi aux couleurs" },
      rayons: { nom: "Rayons X !", aide: "Les couleurs mentent : fie-toi aux flèches" },
    },
    clavier: "Clavier : Z Q S D ou les flèches. Sinon, la souris ou le doigt.", sansSon: "Active le son pour entendre la musique.", directions: ["Gauche", "Haut", "Bas", "Droite"],
    lancer: "C'est parti !", retour: "Retour", pause: "Pause", reprendre: "Reprendre", changerMode: "Changer de mode", quitter: "Quitter le bonus", rejouer: "Rejouer",
    etat: "État de la cellule", original: "ADN d'origine", copie: "Ta copie", divisionSur: "Division {n} sur {total}", divisionSansFin: "Division {n}, sans fin", serie: "Série", points: ["point", "points"], cellules: ["cellule", "cellules"], bandes: ["bande copiée", "bandes copiées"], mutations: ["mutation", "mutations"], heritent: ["en a hérité", "en ont hérité"],
    echauffement: "Échauffement", division: "Division", essai: "Essai raté, ça ne compte pas", mutation: "Mutation !", serieDe: "Série de {n} !", deux: "{avant} → {apres}", detruite: "La cellule s'autodétruit…",
    continuer: "Continuer sans fin", invitation: "Sans faute ! Continue si tu veux : la copie accélère à chaque division.", sansFin: "Sans fin", sansFinAide: "De plus en plus vite : jusqu'où iras-tu ?", atteinte: "Division {n} atteinte !",
    terminee: "Copie terminée !", perdue: "Cellule détruite", nouveau: "nouveau record !", compte: "{quoi} : {bandes}, <r>{mutations}</r>, meilleure série : {serie}.",
    toi: "Toi : 1 erreur sur {n}.", toiParfait: "Toi : aucune erreur sur {n} bandes.", taCellule: "Ta cellule : une chance sur un milliard.",
    lecons: {
      mutations: "Ta première mutation date de la division {division} : <r>{touchees} sur {total}</r> {heritent}.<br>Plus une mutation arrive tôt, plus elle est transmise.",
      parfaite: "Tes {total} cellules ont toutes le même ADN.",
      perdue: "Quand son ADN est trop abîmé, une cellule peut s'autodétruire :<br>cela protège le reste du corps.",
    },
    hasard: "Les mutations arrivent par hasard. Les UV du soleil, la fumée du tabac<br>et les rayons X à forte dose les rendent plus fréquentes.<br>La plupart n'ont aucun effet visible.",
    records: "Records", aucun: "Aucun record pour l'instant.", pseudo: "Ton pseudo :", changer: "Changer de pseudo", pseudos: ["Hélice", "Noyau", "Gène", "Allèle", "Chromosome", "Ruban", "Membrane", "Jumelle", "Bobine", "Spirale", "Copie", "Clone"] },
  /* Mémory facultatif : « dessin » est le nom d'un dessin de DESSINS (app.js), « mot » s'affiche quand la paire est trouvée. */
  memory: { type: "memory", titre: "Le mémory des mutations", texte: "Associe chaque super-pouvoir au caractère réel qui lui ressemble.",
    paires: [
      { nom: "Mezo Shoji", image: "shoji.png", pouvoir: "Des bras en plus", reel: "Polydactylie", caractere: "Des doigts en plus", dessin: "doigts", mot: "La polydactylie : une mutation peut donner un doigt ou un orteil en plus." },
      { nom: "Jurota Shishida", image: "shishida.png", pouvoir: "Se couvre de fourrure", reel: "Hypertrichose", caractere: "Une pilosité très forte", dessin: "poils", mot: "L'hypertrichose : des poils poussent sur une partie du corps ou sa totalité." },
      { nom: "Shinji Nishiya", image: "kamui.png", pouvoir: "Un corps en bois", reel: "Syndrome de l'homme-arbre", caractere: "Des cornes sur la peau", dessin: "ecorce", mot: "Le syndrome de l'homme-arbre : une mutation rend la peau très sensible à certains virus." },
      { nom: "Shoto Todoroki", image: "todoroki.png", pouvoir: "Moitié glace, moitié feu", reel: "Hétérochromie", caractere: "Deux yeux différents", dessin: "yeux", mot: "L'hétérochromie : les deux yeux n'ont pas la même couleur, comme ceux de Shoto." },
      { nom: "All Might", image: "all-might.png", pouvoir: "Une force immense", reel: "Hypertrophie musculaire", caractere: "Des muscles très développés", dessin: "muscle", mot: "L'hypertrophie musculaire : une mutation très rare lève le frein qui limite la taille des muscles." },
      { nom: "Izuku Midoriya", image: "izuku-action.png", pouvoir: "Son pouvoir lui brise les os", reel: "Maladie des os de verre", caractere: "Des os très fragiles", dessin: "os", mot: "La maladie des os de verre : une mutation rend les os si fragiles qu'ils cassent au moindre choc." },
    ], precedent: "fin", suivant: "bonus" },
  bonus: { type: "video", titre: "Bonus !", nom: "YouTube", url: "https://www.youtube-nocookie.com/embed/FIRb2OF0T1E", precedent: "memory", accueil: true },
};
