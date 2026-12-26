/* =====================================================================
   CONTENU DE L'ACTIVITÉ — c'est le seul fichier à modifier pour changer
   les textes, les quiz et les énigmes. Le moteur est dans app.js.
   ===================================================================== */

/* ---------- 1. La frise (dates en millions d'années, charte ICS) ---------- */
const PERIODES = [
  { id: "cam", nom: "Cambrien",    de: 538.8, a: 485.4, couleur: "#7FA056", ere: "Ère primaire" },
  { id: "ord", nom: "Ordovicien",  de: 485.4, a: 443.8, couleur: "#009270", ere: "Ère primaire" },
  { id: "sil", nom: "Silurien",    de: 443.8, a: 419.2, couleur: "#B3E1B6", ere: "Ère primaire" },
  { id: "dev", nom: "Dévonien",    de: 419.2, a: 358.9, couleur: "#CB8C37", ere: "Ère primaire" },
  { id: "car", nom: "Carbonifère", de: 358.9, a: 298.9, couleur: "#67A599", ere: "Ère primaire" },
  { id: "per", nom: "Permien",     de: 298.9, a: 251.9, couleur: "#F04028", ere: "Ère primaire" },
  { id: "tri", nom: "Trias",       de: 251.9, a: 201.4, couleur: "#812B92", clair: true, ere: "Ère secondaire" },
  { id: "jur", nom: "Jurassique",  de: 201.4, a: 145,   couleur: "#34B2C9", ere: "Ère secondaire" },
  { id: "cre", nom: "Crétacé",     de: 145,   a: 66,    couleur: "#7FC64E", ere: "Ère secondaire" },
  { id: "pal", nom: "Paléogène",   de: 66,    a: 23.03, couleur: "#FD9A52", ere: "Ère tertiaire" },
  { id: "neo", nom: "Néogène",     de: 23.03, a: 2.58,  couleur: "#FFE619", ere: "Ère tertiaire" },
  { id: "qua", nom: "Quaternaire", de: 2.58,  a: 0,     couleur: "#F9F97F", ere: "Ère quaternaire" }
];
const ERES = [
  { nom: "Ère primaire", de: 538.8, a: 251.9 }, { nom: "Ère secondaire", de: 251.9, a: 66 },
  { nom: "Tertiaire", de: 66, a: 2.58 }, { nom: "", de: 2.58, a: 0 }
];
/* Grandes extinctions : une barre rouge à la limite entre deux périodes. */
const CRISES = [
  { date: 443.8, nom: "Extinction de la fin de l'Ordovicien" }, { date: 358.9, nom: "Extinctions de la fin du Dévonien (de −372 à −359 Ma)" },
  { date: 251.9, nom: "Extinction de la fin du Permien, la plus grande connue" }, { date: 201.4, nom: "Extinction de la fin du Trias" },
  { date: 66, nom: "Extinction de la fin du Crétacé" }
];

/* Cartes utilisées pour calculer l'animation (ne pas modifier : les films en dépendent). */
const CARTES = [600,560,540,500,470,450,430,400,370,340,300,280,260,240,220,200,170,150,120,105,90,65,50,35,20,0.05,0];

/* ---------- 2. Les étapes du voyage ----------
   carte : âge de la carte affichée. gisements : dans l'ordre d'affichage.
   ecosysteme : fenêtre ouverte par le point vert de la carte.
     image  : fichier à déposer dans milieux/ (format paysage 16/9, idéalement 1600 x 900), ou null
     credit : auteur et licence de l'image
     lieu   : gisement où se trouve le point vert, ou null pour une vignette libre */
const ETAPES = [
  { id: "cam", periode: "cam", nom: "Cambrien", carte: 500,
    ecosysteme: { image: "milieux/cambrien.webp", credit: "Faune de Burgess, diorama (photo James St. John), CC BY 2.0", lieu: "burgess",
      climat: "Chaud. Aucune calotte de glace aux pôles.",
      mer: "La plupart des grands groupes d'animaux apparaissent : arthropodes, mollusques, premiers chordés. Les trilobites sont partout.",
      terre: "De la roche nue et quelques voiles de microbes. Ni plante, ni animal." },
    monde: "Toute la vie connue est dans l'eau. Les continents sont nus : ni plantes, ni animaux.",
    gisements: ["burgess", "wheeler"] },
  { id: "ord", periode: "ord", nom: "Ordovicien", carte: 470,
    ecosysteme: { image: "milieux/ordovicien.webp", credit: "Nautiloïde dévorant un trilobite, diorama (photo James St. John), CC BY 2.0", lieu: "decorah",
      climat: "Chaud pendant presque toute la période. Une forte glaciation, à la fin, entraîne une grande extinction.",
      mer: "La mer est très haute. Nautiloïdes, trilobites et coraux y vivent, avec les premiers poissons sans mâchoires.",
      terre: "Sans doute les toutes premières petites plantes, proches des mousses, au bord de l'eau." },
    monde: "Les mers peu profondes recouvrent une grande partie des continents. La vie marine se diversifie.",
    gisements: ["decorah", "baltique", "alice"] },
  { id: "sil", periode: "sil", nom: "Silurien", carte: 430,
    ecosysteme: { image: "milieux/silurien.webp", credit: "Euryptérides, diorama (photo James St. John), CC BY 2.0", lieu: null,
      climat: "Il se réchauffe après la glaciation. La fonte des glaces fait remonter la mer.",
      mer: "Des récifs de coraux se développent. Les euryptérides, ou « scorpions de mer », chassent près des côtes.",
      terre: "Des plantes de quelques centimètres et les premiers mille-pattes. Pas encore d'arbres." },
    monde: "Les premières petites plantes colonisent les rivages. Dans l'eau, les poissons à mâchoires apparaissent.",
    gisements: ["guizhou"] },
  { id: "dev", periode: "dev", nom: "Dévonien", carte: 370,
    ecosysteme: { image: "milieux/devonien.webp", credit: "Récif dévonien, diorama (photo James St. John), CC BY 2.0", lieu: "cleveland",
      climat: "Chaud, puis plus frais à la fin de la période.",
      mer: "D'immenses récifs. Des poissons cuirassés dominent, à côté des premiers requins. Beaucoup d'espèces marines disparaissent à la fin.",
      terre: "Les premières forêts poussent. Des vertébrés à pattes apparaissent, encore très liés à l'eau." },
    monde: "Les poissons dominent les mers, les premières forêts poussent et des vertébrés à pattes apparaissent.",
    gisements: ["cleveland", "ellesmere", "groenland_d"] },
  { id: "car", periode: "car", nom: "Carbonifère", carte: 300,
    ecosysteme: { image: "milieux/carbonifere.webp", credit: "Forêt carbonifère, Charles R. Knight, vers 1932, domaine public", lieu: "massifcentral",
      climat: "Chaud et humide à l'équateur, mais une grande calotte de glace couvre le pôle Sud.",
      mer: "Requins nombreux et variés dans les mers. De grands amphibiens dans les marais.",
      terre: "Des forêts de prêles et de fougères géantes. Insectes géants et tout premiers reptiles. Il n'y a encore aucune fleur." },
    monde: "Les continents se rassemblent. Près de l'équateur, d'immenses forêts humides donneront le charbon.",
    gisements: ["massifcentral"] },
  { id: "per", periode: "per", nom: "Permien", carte: 280,
    ecosysteme: { image: "milieux/permien.webp", credit: "Dimetrodon et Edaphosaurus, Charles R. Knight, 1931, domaine public", lieu: "texas_p",
      climat: "Les glaces du pôle Sud fondent. L'intérieur de la Pangée devient de plus en plus sec.",
      mer: "Un seul immense océan. Les derniers trilobites disparaissent à la fin de la période.",
      terre: "Les conifères s'étendent. Des cousins lointains des mammifères, comme Dimetrodon, dominent." },
    monde: "Presque toutes les terres forment un seul supercontinent : la Pangée.",
    gisements: ["texas_p"] },
  { id: "tri", periode: "tri", nom: "Trias", carte: 220,
    ecosysteme: { image: "milieux/trias.webp", credit: "Paysage du Trias, LiterallyMiguel, CC BY 4.0", lieu: "ischigualasto",
      climat: "Chaud. Le cœur de la Pangée est très sec. Pas de glace aux pôles.",
      mer: "La vie marine se reconstitue après la crise. Les ichtyosaures apparaissent.",
      terre: "Fougères et conifères. Les premiers dinosaures vivent à côté des tout premiers cousins des mammifères." },
    monde: "La vie se remet de la plus grande extinction connue. Les premiers dinosaures parcourent la Pangée.",
    gisements: ["karoo", "ischigualasto", "trossingen", "jameson"] },
  { id: "jur", periode: "jur", nom: "Jurassique", carte: 150,
    ecosysteme: { image: "milieux/jurassique.webp", credit: "Stegosaurus, Charles R. Knight, vers 1927, domaine public", lieu: "morrison",
      climat: "Chaud, plus humide qu'au Trias. Pas de grande calotte de glace.",
      mer: "Ammonites, ichtyosaures et plésiosaures. La mer s'avance entre les continents qui s'écartent.",
      terre: "Forêts de conifères et de fougères, sans herbe. Dinosaures géants et premiers oiseaux." },
    monde: "La Pangée se déchire : l'Atlantique commence à s'ouvrir. Les dinosaures géants dominent sur terre.",
    gisements: ["morrison", "lyme", "solnhofen"] },
  { id: "cr1", periode: "cre", nom: "Crétacé", precision: "première partie", carte: 105,
    ecosysteme: { image: null, credit: "", lieu: "bernissart",
      climat: "Très chaud. La mer est très haute et couvre de grandes plaines.",
      mer: "De nombreuses ammonites et de grands reptiles marins. L'Atlantique Sud s'ouvre.",
      terre: "Les plantes à fleurs se répandent parmi les conifères et les fougères. Les dinosaures sont très variés." },
    monde: "L'Amérique du Sud et l'Afrique se séparent. La mer est très haute et inonde les plaines.",
    gisements: ["bernissart", "bahariya"] },
  { id: "cr2", periode: "cre", nom: "Crétacé", precision: "fin de la période", carte: 65,
    ecosysteme: { image: "milieux/cretace.webp", credit: "Triceratops et Tyrannosaurus, Charles R. Knight, vers 1928, domaine public", lieu: "hellcreek",
      climat: "Chaud. Il y a 66 Ma, un astéroïde frappe le Mexique, alors que d'immenses volcans sont actifs en Inde.",
      mer: "Les mosasaures sont les grands prédateurs. Ils disparaissent avec les ammonites pendant la crise.",
      terre: "Les plantes à fleurs dominent. Tous les dinosaures disparaissent, sauf les oiseaux." },
    monde: "L'Atlantique est ouvert. L'Inde est une île. C'est la fin des grands dinosaures, il y a 66 Ma.",
    gisements: ["hellcreek", "dinopark", "bigbend", "maastricht", "gobi"] },
  { id: "pal", periode: "pal", nom: "Paléogène", carte: 50,
    ecosysteme: { image: "milieux/paleogene.webp", credit: "Uintatherium et premiers chevaux, Charles R. Knight, 1931, domaine public", lieu: "bridger",
      climat: "Très chaud : des crocodiles et des palmiers vivent près du cercle polaire.",
      mer: "Les ancêtres des baleines, encore munis de pattes, commencent à vivre dans l'eau.",
      terre: "Des forêts denses presque partout. Les mammifères se diversifient et de grands oiseaux marchent au sol." },
    monde: "Le climat est très chaud. Les mammifères se diversifient et l'Inde entre en collision avec l'Asie.",
    gisements: ["bridger", "paris"] },
  { id: "neo", periode: "neo", nom: "Néogène", carte: 20,
    ecosysteme: { image: "milieux/neogene.webp", credit: "Mammifères des plaines, Charles R. Knight, vers 1929, domaine public", lieu: "agate",
      climat: "Il se refroidit et devient plus sec. Une calotte de glace couvre l'Antarctique.",
      mer: "Les baleines et les dauphins se diversifient. Le mégalodon les chasse.",
      terre: "Les prairies gagnent du terrain, avec de grands troupeaux d'herbivores. La lignée humaine apparaît en Afrique, vers −7 Ma." },
    monde: "Les continents sont presque à leur place. Les prairies s'étendent. La lignée humaine apparaît en Afrique.",
    gisements: ["agate", "calvert", "djourab", "afar", "sterkfontein"] },
  { id: "qua", periode: "qua", nom: "Quaternaire", carte: 0.05,
    ecosysteme: { image: "milieux/quaternaire.webp", credit: "Mammouths laineux, Charles R. Knight, vers 1929, domaine public", lieu: "iakoutie",
      climat: "Des périodes glaciaires et plus douces se succèdent. Il y a 50 000 ans, le climat est froid.",
      mer: "La mer est plusieurs dizaines de mètres plus basse. Les animaux marins sont presque tous ceux d'aujourd'hui.",
      terre: "Mammouths, bisons et lions des cavernes dans de grandes steppes. Plusieurs espèces humaines existent encore." },
    monde: "Des périodes glaciaires se succèdent. Le niveau des mers baisse quand les glaces s'étendent.",
    gisements: ["labrea", "floride", "iakoutie", "maurice"] },
  { id: "auj", periode: "qua", nom: "Aujourd'hui", carte: 0, final: true,
    monde: "Tous les fossiles du voyage, près de l'endroit où on les trouve aujourd'hui. Clique sur un point pour revoir l'espèce. Et les plaques bougent toujours !",
    gisements: [] }
];

/* ---------- 3. Les gisements ----------
   Chaque espèce a sa propre vignette. Les positions des points et des vignettes
   sont dans geo.js (GEO.sites et GEO.bulles, repère 1200 x 600). */
const GISEMENTS = {
  burgess: { nom: "Schistes de Burgess", pays: "Canada (Colombie-Britannique)", especes: ["anomalocaris", "pikaia", "hallucigenia", "opabinia"],
    milieu: "Une mer chaude, au pied d'une falaise sous-marine. Des coulées de boue ont enseveli les animaux d'un coup : même les parties molles sont conservées, ce qui est très rare." },
  wheeler: { nom: "Schistes de Wheeler", pays: "États-Unis (Utah)", especes: ["trilobite"],
    milieu: "Le fond calme et vaseux d'une mer peu profonde, pauvre en dioxygène. On y trouve des trilobites par milliers, souvent entiers." },
  decorah: { nom: "Cratère de Decorah", pays: "États-Unis (Iowa)", especes: ["pentecopterus"],
    milieu: "Un cratère creusé par une météorite, puis envahi par une eau de mer peu profonde et sans doute peu salée. Le calme du fond a protégé les restes." },
  baltique: { nom: "Calcaires de la Baltique", pays: "Suède et Estonie", especes: ["orthoceras"],
    milieu: "Une mer peu profonde et assez froide, loin de l'équateur. Les coquilles se sont accumulées dans la boue calcaire. Cette roche sert aujourd'hui de pierre à bâtir." },
  alice: { nom: "Région d'Alice Springs", pays: "Australie", especes: ["arandaspis"],
    milieu: "Le bord sableux d'une mer peu profonde qui traversait l'Australie. Le désert d'aujourd'hui était alors un rivage." },
  guizhou: { nom: "Guizhou", pays: "Chine", especes: ["fanjingshania"],
    milieu: "Une mer tropicale peu profonde. Les os y sont en miettes : il a fallu trier des milliers de fragments pour reconnaître un nouvel animal." },
  cleveland: { nom: "Schistes de Cleveland", pays: "États-Unis (Ohio)", especes: ["dunkleosteus"],
    milieu: "Une mer intérieure où vivaient de nombreux poissons. Le fond, sans dioxygène, éloignait les charognards : les carapaces se sont bien conservées." },
  ellesmere: { nom: "Île d'Ellesmere", pays: "Canada (Nunavut)", especes: ["tiktaalik"],
    milieu: "Des rivières lentes et peu profondes, bordées de plantes, sous un climat chaud. L'île est aujourd'hui dans l'Arctique : le continent a voyagé !" },
  groenland_d: { nom: "Est du Groenland", pays: "Groenland", especes: ["ichthyostega"],
    milieu: "Une plaine parcourue de rivières et de marécages, tout près de l'équateur. Difficile à croire en voyant les glaces actuelles." },
  massifcentral: { nom: "Commentry et Montceau-les-Mines", pays: "France (Allier et Saône-et-Loire)", especes: ["meganeura", "arthropleura"],
    milieu: "Une forêt équatoriale humide, avec des fougères arborescentes et des prêles géantes, au pied d'une grande chaîne de montagnes. Les végétaux enfouis sont devenus du charbon." },
  texas_p: { nom: "Couches rouges du Texas", pays: "États-Unis (Texas)", especes: ["dimetrodon", "eryops", "seymouria"],
    milieu: "Une plaine chaude avec des rivières et des mares qui s'asséchaient une partie de l'année. Le fer rouillé donne à la roche sa couleur rouge." },
  karoo: { nom: "Bassin du Karoo", pays: "Afrique du Sud", especes: ["lystrosaurus"],
    milieu: "Une grande plaine aride, juste après la crise de la fin du Permien. Peu d'espèces ont survécu, mais Lystrosaurus y est partout." },
  ischigualasto: { nom: "Vallée d'Ischigualasto", pays: "Argentine", especes: ["eoraptor"],
    milieu: "Une plaine inondable avec des volcans actifs au loin. Les couches de cendres permettent de dater précisément ces roches." },
  trossingen: { nom: "Trossingen", pays: "Allemagne", especes: ["plateosaurus"],
    milieu: "Une plaine semi-aride. De lourds animaux se seraient enlisés dans la boue : on y a trouvé des dizaines de squelettes." },
  jameson: { nom: "Terre de Jameson", pays: "Groenland", especes: ["haramiyida"],
    milieu: "Les rives d'un grand lac peu profond, au cœur de la Pangée, où vivaient de très petits animaux à poils." },
  morrison: { nom: "Formation de Morrison", pays: "États-Unis (Colorado, Utah, Wyoming)", especes: ["diplodocus", "brachiosaurus", "stegosaurus", "allosaurus"],
    milieu: "Une immense plaine avec une saison sèche, des rivières bordées de conifères et de fougères. Les herbivores géants y nourrissaient de grands carnivores." },
  lyme: { nom: "Lyme Regis", pays: "Angleterre", especes: ["ichtyosaure"],
    milieu: "Une mer chaude et peu profonde, riche en ammonites et en poissons. Ces fossiles sont plus anciens que la carte affichée (début du Jurassique)." },
  solnhofen: { nom: "Solnhofen", pays: "Allemagne (Bavière)", especes: ["archaeopteryx", "rhamphorhynchus"],
    milieu: "Des lagunes calmes et très salées entre des îles et des récifs. La boue calcaire très fine a conservé jusqu'aux empreintes de plumes." },
  bernissart: { nom: "Mine de Bernissart", pays: "Belgique", especes: ["iguanodon"],
    milieu: "Un lac bordé de marécages, de fougères et de conifères. En 1878, des mineurs ont découvert une trentaine de squelettes à plus de 300 m de profondeur." },
  bahariya: { nom: "Oasis de Bahariya", pays: "Égypte", especes: ["spinosaurus"],
    milieu: "Une côte chaude avec des chenaux et une végétation de type mangrove, pleine de très gros poissons. C'est aujourd'hui le Sahara." },
  hellcreek: { nom: "Hell Creek", pays: "États-Unis (Montana)", especes: ["trex", "triceratops", "ankylosaurus"],
    milieu: "Une plaine côtière chaude et humide, avec des forêts de plantes à fleurs. C'est l'un des derniers écosystèmes à dinosaures avant la crise." },
  dinopark: { nom: "Parc des dinosaures", pays: "Canada (Alberta)", especes: ["parasaurolophus"],
    milieu: "Une plaine côtière au bord d'une mer qui coupait l'Amérique du Nord en deux. Plus de 40 espèces de dinosaures y ont été découvertes." },
  bigbend: { nom: "Big Bend", pays: "États-Unis (Texas)", especes: ["quetzalcoatlus"],
    milieu: "Une plaine avec des rivières et des lacs peu profonds, où les ptérosaures géants pouvaient chercher leur nourriture à pied." },
  maastricht: { nom: "Maastricht", pays: "Pays-Bas", especes: ["mosasaure"],
    milieu: "Une mer chaude et peu profonde couvrait une grande partie de l'Europe. Elle a laissé d'épaisses couches de craie." },
  gobi: { nom: "Désert de Gobi", pays: "Mongolie", especes: ["velociraptor"],
    milieu: "Déjà un désert, avec des dunes et quelques points d'eau. Des animaux ensevelis par le sable sont restés dans leur dernière position." },
  bridger: { nom: "Bassin de Bridger", pays: "États-Unis (Wyoming)", especes: ["uintatherium", "orohippus"],
    milieu: "Une forêt chaude et humide autour de grands lacs, avec des palmiers et des crocodiles. Le Wyoming actuel a des hivers glacials." },
  paris: { nom: "Bassin parisien", pays: "France (Meudon)", especes: ["gastornis"],
    milieu: "Une forêt subtropicale près d'une mer peu profonde. L'Europe était alors un archipel." },
  agate: { nom: "Agate Fossil Beds", pays: "États-Unis (Nebraska)", especes: ["daeodon", "moropus", "menoceras", "parahippus", "oxydactylus"],
    milieu: "Une savane avec des points d'eau. Pendant une sécheresse, les animaux se sont rassemblés et sont morts autour des dernières mares." },
  calvert: { nom: "Falaises de Calvert", pays: "États-Unis (Maryland)", especes: ["megalodon"],
    milieu: "Une mer côtière chaude, riche en dauphins et en petites baleines : le garde-manger du mégalodon. On trouve ses dents dans le monde entier." },
  djourab: { nom: "Désert du Djourab", pays: "Tchad", especes: ["toumai"],
    milieu: "Le bord d'un très grand lac, avec des arbres, des prairies et des crocodiles. C'est aujourd'hui un désert de sable." },
  afar: { nom: "Région de l'Afar", pays: "Éthiopie", especes: ["ardi", "lucy"],
    milieu: "Des zones boisées et des prairies près de rivières. Ici, trois plaques s'écartent : la croûte s'enfonce, les sédiments s'accumulent et conservent les fossiles." },
  sterkfontein: { nom: "Grotte de Sterkfontein", pays: "Afrique du Sud", especes: ["littlefoot"],
    milieu: "Un paysage de prairies et de bois, percé de grottes calcaires. Little Foot serait tombé dans l'une d'elles." },
  labrea: { nom: "Rancho La Brea", pays: "États-Unis (Los Angeles)", especes: ["smilodon"],
    milieu: "Des mares de bitume collant. Un herbivore s'y englue, ses cris attirent les carnivores, qui se retrouvent piégés à leur tour." },
  floride: { nom: "Rivière Santa Fe", pays: "États-Unis (Floride)", especes: ["titanis"],
    milieu: "Une plaine herbeuse avec des bosquets. Quand l'isthme de Panama relie les deux Amériques, les animaux passent d'un continent à l'autre." },
  iakoutie: { nom: "Iakoutie", pays: "Russie (Sibérie)", especes: ["mammouth"],
    milieu: "La « steppe à mammouths » : une immense prairie froide et sèche. Le sol gelé a conservé des corps entiers, avec la peau et les poils." },
  maurice: { nom: "Mare aux Songes", pays: "Île Maurice", especes: ["dodo"],
    milieu: "Une île volcanique isolée et boisée, sans mammifère prédateur. C'est ce qui explique qu'un oiseau y ait perdu l'usage de ses ailes." }
};

/* ---------- 4. Les espèces ----------
   max : plus grande taille en mètres (null si inconnue). sens : "long", "haut" ou "env" (envergure).
   cf / cr : crédits du fossile et de la reconstitution. sansF / sansR : image manquante. */
const ESPECES = {
  anomalocaris: { nom: "Anomalocaris", sci: "Anomalocaris canadensis", age: "−508 à −505 Ma", taille: "≈ 38 cm de long au maximum", max: .38, sens: "long", cf: "Chris Woodrich, CC BY-SA 4.0", cr: "Junnn11, CC BY-SA 4.0",
    txt: "L'un des plus grands prédateurs de son époque. Il attrapait ses proies avec deux bras épineux. On a d'abord cru que ses morceaux venaient de trois animaux : une crevette, une méduse et un concombre de mer." },
  pikaia: { nom: "Pikaïa", sci: "Pikaia gracilens", age: "−508 à −505 Ma", taille: "1,5 à 6 cm de long", max: .06, sens: "long", cf: "Chip Clark, CC0", cr: "DBCLS, CC BY 4.0",
    txt: "Un petit nageur souple, avec une tige de soutien le long du dos. Il appartient au grand groupe des chordés, comme les vertébrés… et donc comme toi." },
  hallucigenia: { nom: "Hallucigenia", sci: "Hallucigenia sparsa", age: "−508 à −505 Ma", taille: "0,5 à 5,5 cm de long", max: .055, sens: "long", cf: "Han Zeng, CC0", cr: "Junnn11, CC BY-SA 4.0",
    txt: "Un animal si étrange que les scientifiques l'ont d'abord dessiné à l'envers, marchant sur ses épines ! De nouveaux fossiles ont permis de corriger l'erreur." },
  opabinia: { nom: "Opabinia", sci: "Opabinia regalis", age: "−508 à −505 Ma", taille: "4 à 7 cm de long", max: .07, sens: "long", cf: "Han Zeng, CC0", cr: "Junnn11, CC BY-SA 4.0",
    txt: "Cinq yeux et une trompe terminée par une pince. Quand sa reconstitution a été présentée en 1972, la salle a éclaté de rire." },
  trilobite: { nom: "Trilobite", sci: "Elrathia kingii", age: "≈ −507 Ma", taille: "3 à 10 cm de long", max: .1, sens: "long", cf: "John Alan Elson, CC BY-SA 4.0", cr: "Qohelet12, CC BY-SA 4.0",
    txt: "Un arthropode, comme les crabes et les insectes. Son corps est divisé en trois lobes. Les trilobites ont vécu environ 270 millions d'années avant de disparaître à la fin du Permien. À ne pas confondre avec la limule, vivante aujourd'hui." },
  orthoceras: { nom: "Orthoceras", sci: "Orthoceras", age: "−470 à −458 Ma", taille: "taille non précisée par la source", max: null, cf: "OrthocerasSB, CC BY-SA 4.0", cr: "Nobu Tamura, CC BY 3.0",
    txt: "Un cousin des nautiles et des calmars, à la coquille droite. Elle était divisée en loges remplies de gaz, qui l'aidaient à flotter." },
  arandaspis: { nom: "Arandaspis", sci: "Arandaspis prionotolepis", age: "−469 à −458 Ma", taille: "12 à 14 cm de long", max: .14, sens: "long", cf: "Michal Maňas, domaine public", cr: "Nobu Tamura, CC BY-SA 3.0",
    txt: "L'un des plus anciens vertébrés connus. Il n'avait ni mâchoires ni nageoires sur les côtés, mais une carapace de plaques osseuses protégeait sa tête." },
  pentecopterus: { nom: "Pentecopterus", sci: "Pentecopterus decorahensis", age: "≈ −467 Ma", taille: "≈ 1,7 m de long", max: 1.7, sens: "long", sansF: true, cr: "Patrick Lynch, CC0",
    txt: "Le plus ancien « scorpion de mer » connu, aussi long qu'un humain est grand. Ce prédateur porte le nom d'un navire de guerre grec." },
  fanjingshania: { nom: "Fanjingshania", sci: "Fanjingshania renovata", age: "≈ −439 Ma", taille: "connu seulement par des fragments", max: null, cf: "Plamsome, CC BY-SA 4.0", sansR: true,
    txt: "L'un des plus anciens vertébrés à mâchoires connus, décrit en 2022. Il ressemblait à un petit requin épineux. Avec une mâchoire, on peut saisir et découper : une vraie révolution." },
  dunkleosteus: { nom: "Dunkleosteus", sci: "Dunkleosteus terrelli", age: "−382 à −358 Ma", taille: "≈ 3,4 m de long", max: 3.4, sens: "long", cf: "Tim Evanson, CC BY-SA 2.0", cr: "Russell K. Engelman, CC BY 4.0",
    txt: "Un poisson cuirassé. À la place des dents, des lames d'os tranchantes. On lui donnait autrefois jusqu'à 8 m ou plus ; une étude de 2023 a fortement réduit sa taille." },
  tiktaalik: { nom: "Tiktaalik", sci: "Tiktaalik roseae", age: "≈ −375 Ma", taille: "1,25 à 2,75 m de long", max: 2.75, sens: "long", cf: "Eduard Solà, CC BY-SA 3.0", cr: "Zina Deretsky (NSF), domaine public",
    txt: "Un poisson avec un cou et des nageoires assez solides pour prendre appui au fond. Les chercheurs l'ont trouvé en 2004 en cherchant exprès dans des roches du bon âge et du bon milieu." },
  ichthyostega: { nom: "Ichthyostega", sci: "Ichthyostega", age: "−365 à −360 Ma", taille: "≈ 1,5 m de long", max: 1.5, sens: "long", cf: "OlegTarabanov, CC BY-SA 3.0", cr: "DBCLS, CC BY 4.0",
    txt: "L'un des premiers vertébrés à quatre pattes, avec sept doigts aux pattes arrière. Il gardait une nageoire sur la queue et passait encore beaucoup de temps dans l'eau." },
  meganeura: { nom: "Meganeura", sci: "Meganeura monyi", age: "≈ −300 Ma", taille: "65 à 75 cm d'envergure", max: .75, sens: "env", cf: "G. Doitteau et S. Daillie, CC BY 4.0", cr: "Qohelet12, CC BY-SA 4.0",
    txt: "Un cousin géant des libellules, aussi large qu'un pigeon ailes ouvertes. L'air était plus riche en dioxygène qu'aujourd'hui, ce qui pourrait expliquer en partie sa taille." },
  arthropleura: { nom: "Arthropleura", sci: "Arthropleura", age: "−344 à −292 Ma", taille: "≈ 2 à 2,6 m de long", max: 2.6, sens: "long", sansF: true, cr: "Prehistorica CM, CC BY 4.0",
    txt: "Le plus grand arthropode terrestre connu, cousin des mille-pattes. Sa tête est restée un mystère jusqu'en 2024 : elle a été décrite grâce à des fossiles de Montceau-les-Mines." },
  dimetrodon: { nom: "Dimetrodon", sci: "Dimetrodon", age: "−294 à −271 Ma", taille: "1,7 à 4,6 m de long", max: 4.6, sens: "long", cf: "Ninjatacoshell, CC BY-SA 3.0", cr: "DiBgd, CC BY 2.5",
    txt: "Ce n'est pas un dinosaure ! Il a disparu des dizaines de millions d'années avant eux, et il est plus proche des mammifères. Le rôle de sa voile est encore discuté." },
  eryops: { nom: "Eryops", sci: "Eryops megacephalus", age: "≈ −293 Ma", taille: "1,5 à 2 m de long", max: 2, sens: "long", cf: "Jonathan Chen, CC BY-SA 4.0", cr: "Dmitry Bogdanov, CC BY-SA 3.0",
    txt: "Un cousin éloigné des amphibiens actuels, avec une tête énorme. Il guettait sans doute ses proies dans l'eau ou sur la rive." },
  seymouria: { nom: "Seymouria", sci: "Seymouria", age: "−293 à −274 Ma", taille: "≈ 60 cm de long au maximum", max: .6, sens: "long", cf: "James St. John, CC BY 2.0", cr: "Dmitry Bogdanov, CC BY 3.0",
    txt: "Un petit vertébré bien adapté à la terre ferme. On le trouve aux États-Unis et aussi en Allemagne : à l'époque, on pouvait aller de l'un à l'autre à pied." },
  lystrosaurus: { nom: "Lystrosaurus", sci: "Lystrosaurus murrayi", age: "≈ −248 Ma", taille: "≈ 1 m de long", max: 1, sens: "long", cf: "Ghedoghedo, CC BY-SA 3.0", cr: "Dmitry Bogdanov, CC BY-SA 3.0",
    txt: "Un herbivore à deux défenses, survivant de la crise de la fin du Permien. Il ne pouvait pas traverser un océan ; pourtant on le trouve en Afrique, en Inde et en Antarctique. Un argument fort pour la Pangée." },
  eoraptor: { nom: "Eoraptor", sci: "Eoraptor lunensis", age: "−231 à −228 Ma", taille: "1,2 à 1,3 m de long", max: 1.3, sens: "long", cf: "Kumiko, CC BY-SA 2.0", sansR: true,
    txt: "L'un des plus anciens dinosaures connus, pas plus lourd qu'un chien de taille moyenne. Ses dents de plusieurs formes font penser à un omnivore." },
  plateosaurus: { nom: "Plateosaurus", sci: "Plateosaurus trossingensis", age: "−214 à −204 Ma", taille: "4,8 à 10 m de long", max: 10, sens: "long", cf: "FunkMonk, CC BY-SA 3.0", cr: "L. Walters, P. Senter, J. H. Robins, CC BY 2.5",
    txt: "Un des premiers grands dinosaures herbivores. Il marchait sur deux pattes et utilisait son long cou pour atteindre les feuilles." },
  haramiyida: { nom: "Haramiyidé", sci: "Haramiyida, cousins des premiers mammifères", age: "−237 à −201 Ma", taille: "taille non précisée par la source", max: null, cf: "Jonathan Chen, CC BY-SA 4.0", cr: "Zhe-Xi Luo, ill. April Neander, CC BY 4.0",
    txt: "De tout petits animaux, proches de l'origine des mammifères. Pendant que les dinosaures grandissaient, ils vivaient discrètement, sans doute la nuit." },
  diplodocus: { nom: "Diplodocus", sci: "Diplodocus carnegii", age: "−152 à −149 Ma", taille: "24 à 26 m de long", max: 26, sens: "long", regime: "herbivore", cf: "ScottRobertAnselmo, CC BY-SA 3.0", cr: "Fred Wierum, CC BY-SA 4.0",
    txt: "Un herbivore plus long que deux autobus. Son moulage est exposé à Paris, au Muséum national d'Histoire naturelle, depuis 1908." },
  brachiosaurus: { nom: "Brachiosaurus", sci: "Brachiosaurus altithorax", age: "−155,6 à −145,5 Ma", taille: "18 à 22 m de long", max: 22, sens: "long", regime: "herbivore", cf: "AStrangerintheAlps, CC BY-SA 3.0", cr: "Nobu Tamura, CC BY-SA 4.0",
    txt: "Ses pattes avant étaient plus longues que ses pattes arrière. Il broutait le haut des arbres, là où les autres herbivores n'arrivaient pas." },
  stegosaurus: { nom: "Stegosaurus", sci: "Stegosaurus stenops", age: "−155 à −145 Ma", taille: "jusqu'à 9 m de long", max: 9, sens: "long", regime: "herbivore", cf: "Evolutionnumber9, CC BY-SA 4.0", cr: "Fred Wierum, CC BY-SA 4.0",
    txt: "De grandes plaques sur le dos et quatre pics au bout de la queue. Il broutait les plantes basses. Il s'est écoulé plus de temps entre lui et T. rex qu'entre T. rex et nous !" },
  allosaurus: { nom: "Allosaurus", sci: "Allosaurus fragilis", age: "−155 à −143 Ma", taille: "7,5 à 8 m de long", max: 8, sens: "long", regime: "carnivore", cf: "ScottRobertAnselmo, CC BY-SA 3.0", cr: "Fred Wierum, CC BY-SA 4.0",
    txt: "Le grand prédateur de cette plaine. Un de ses os porte un trou qui correspond au pic de queue d'un Stegosaurus : la trace d'un combat." },
  ichtyosaure: { nom: "Ichtyosaure", sci: "Ichthyosaurus communis", age: "−201 à −184 Ma", taille: "jusqu'à 2 m de long", max: 2, sens: "long", regime: "carnivore", cf: "Gary Todd, CC0", cr: "Nobu Tamura, CC BY 3.0",
    txt: "Un reptile marin, pas un dinosaure. Il ressemble à un dauphin parce qu'il vivait de la même façon. À Lyme Regis, Mary Anning a découvert plusieurs de ces animaux au XIXe siècle." },
  archaeopteryx: { nom: "Archaeopteryx", sci: "Archaeopteryx lithographica", age: "≈ −150 Ma", taille: "≈ 50 cm de long au maximum", max: .5, sens: "long", regime: "carnivore", cf: "H. Raab, CC BY-SA 3.0", cr: "Durbed, CC BY-SA 3.0",
    txt: "Des plumes comme un oiseau, mais des dents, des griffes et une longue queue osseuse. Il montre la parenté entre les oiseaux et les autres dinosaures." },
  rhamphorhynchus: { nom: "Ptérosaure", sci: "Rhamphorhynchus muensteri", age: "≈ −150 Ma", taille: "jusqu'à 1,8 m d'envergure", max: 1.8, sens: "env", regime: "carnivore", cf: "M0tty, CC BY-SA 3.0", cr: "ДиБгд, domaine public",
    txt: "Un reptile volant, ni oiseau ni dinosaure. Ses dents pointées vers l'avant retenaient les poissons." },
  iguanodon: { nom: "Iguanodon", sci: "Iguanodon bernissartensis", age: "−130 à −120 Ma", taille: "9 à 11 m de long", max: 11, sens: "long", cf: "Aimé Rutot, domaine public", cr: "Davide Bonadonna, CC BY 4.0",
    txt: "Un grand herbivore avec un pouce en forme de pointe. Au début, on avait placé cette pointe sur son nez, comme une corne !" },
  spinosaurus: { nom: "Spinosaurus", sci: "Spinosaurus aegyptiacus", age: "−100 à −94 Ma", taille: "≈ 14 m de long", max: 14, sens: "long", cf: "3blindMies, CC BY-SA 4.0", cr: "Connor Ashbridge, CC BY 4.0",
    txt: "L'un des plus longs dinosaures carnivores, avec un museau de crocodile adapté à la pêche. Les premiers fossiles ont été détruits à Munich en 1944, pendant la guerre." },
  trex: { nom: "Tyrannosaurus rex", sci: "Tyrannosaurus rex", age: "−69 à −66 Ma", taille: "≈ 12,5 m de long", max: 12.5, sens: "long", cf: "Evolutionnumber9, CC BY-SA 4.0", cr: "Matt Martyniuk, CC BY-SA 3.0",
    txt: "Sa morsure est l'une des plus puissantes connues chez un animal terrestre : elle broyait les os. Il fait partie des derniers dinosaures non aviens." },
  triceratops: { nom: "Triceratops", sci: "Triceratops", age: "−69 à −66 Ma", taille: "8 à 9 m de long", max: 9, sens: "long", cf: "Daderot, domaine public", cr: "Connor Ashbridge, CC BY-SA 4.0",
    txt: "Trois cornes et une grande collerette. Cet herbivore vivait au même endroit et au même moment que T. rex, et certains os portent des traces de ses dents." },
  ankylosaurus: { nom: "Ankylosaurus", sci: "Ankylosaurus magniventris", age: "−70 à −66 Ma", taille: "6 à 10 m de long", max: 10, sens: "long", cf: "W. D. Matthew, domaine public", cr: "Emily Willoughby, CC BY-SA 3.0",
    txt: "Un herbivore blindé de plaques osseuses, avec une massue au bout de la queue capable de casser des os." },
  parasaurolophus: { nom: "Parasaurolophus", sci: "Parasaurolophus walkeri", age: "−76,5 à −73 Ma", taille: "7,5 à 9,5 m de long", max: 9.5, sens: "long", cf: "Zissoudisctrucker, CC BY-SA 4.0", cr: "Connor Ashbridge, CC BY-SA 4.0",
    txt: "Sa longue crête creuse servait sans doute de caisse de résonance pour produire des sons graves et communiquer dans le troupeau." },
  quetzalcoatlus: { nom: "Quetzalcoatlus", sci: "Quetzalcoatlus northropi", age: "−67 à −66 Ma", taille: "10 à 11 m d'envergure", max: 11, sens: "env", cf: "Eduard Solà, CC BY-SA 3.0", cr: "Connor Ashbridge, CC BY 4.0",
    txt: "L'un des plus grands animaux volants de tous les temps, large comme un petit avion. Debout au sol, il était haut comme une girafe." },
  mosasaure: { nom: "Mosasaure", sci: "Mosasaurus hoffmannii", age: "−82 à −66 Ma", taille: "jusqu'à 12 m de long", max: 12, sens: "long", cf: "Ghedoghedo, CC BY-SA 4.0", cr: "Jonagold2000, CC BY-SA 4.0",
    txt: "Un reptile marin géant, parent des varans et des serpents. En étudiant son crâne, Georges Cuvier a défendu une idée neuve : des espèces peuvent disparaître." },
  velociraptor: { nom: "Velociraptor", sci: "Velociraptor mongoliensis", age: "−75 à −71 Ma", taille: "1,5 à 2 m de long", max: 2, sens: "long", cf: "Yuya Tamai, CC BY 2.0", cr: "Fred Wierum, CC BY-SA 4.0",
    txt: "Oublie les films : il n'était pas plus haut qu'une dinde et il avait des plumes. Un fossile célèbre le montre en plein combat avec un Protoceratops." },
  uintatherium: { nom: "Uintatherium", sci: "Uintatherium anceps", age: "−50,5 à −39,7 Ma", taille: "≈ 1,5 m de haut au garrot", max: 1.5, sens: "haut", cf: "Shadowgate, CC BY 2.0", cr: "Dmitry Bogdanov, CC BY-SA 3.0",
    txt: "Un herbivore de la taille d'un rhinocéros, avec six bosses sur le crâne et de longues canines. Sans les grands dinosaures, les mammifères ont pu devenir géants." },
  orohippus: { nom: "Orohippus", sci: "Orohippus, un cousin ancien du cheval", age: "≈ −50 Ma", taille: "≈ 30 cm de haut au garrot", max: .3, sens: "haut", cf: "Smithsonian (NMNH), CC0", cr: "Charles R. Knight, 1896, domaine public",
    txt: "Un parent du cheval pas plus haut qu'un petit chien, avec quatre doigts à l'avant et trois à l'arrière. Il mangeait des feuilles en forêt." },
  gastornis: { nom: "Gastornis", sci: "Gastornis", age: "Paléocène à −45 Ma", taille: "≈ 2,15 m de haut", max: 2.15, sens: "haut", cf: "DagdaMor, CC BY-SA 4.0", cr: "W. D. Matthew et W. Granger, domaine public",
    txt: "Un oiseau géant incapable de voler, découvert à Meudon en 1855. On l'a longtemps pris pour un prédateur ; l'analyse de ses os montre qu'il mangeait plutôt des végétaux." },
  daeodon: { nom: "Daeodon", sci: "Daeodon (Dinohyus), le « cochon terrible »", age: "−29 à −19 Ma", taille: "≈ 1,8 m de haut au garrot", max: 1.8, sens: "haut", cf: "James St. John, CC BY 2.0", cr: "Max Bellomio, CC BY-SA 4.0",
    txt: "Malgré son surnom, ce n'est pas un cochon : il serait plus proche des hippopotames. Cet omnivore pouvait broyer des os." },
  moropus: { nom: "Moropus", sci: "Moropus elatus, un mammifère à griffes", age: "−20,4 à −13,6 Ma", taille: "jusqu'à 2,4 m de haut au garrot", max: 2.4, sens: "haut", cf: "Ryan Somma, CC BY-SA 2.0", cr: "Nobu Tamura, CC BY-SA 4.0",
    txt: "Un parent des chevaux et des rhinocéros, mais avec des griffes ! Elles lui servaient sans doute à attirer les branches vers sa bouche." },
  menoceras: { nom: "Menoceras", sci: "Menoceras arikarense, un rhinocéros à deux cornes", age: "−23,1 à −12,5 Ma", taille: "≈ 1,5 m de long", max: 1.5, sens: "long", cf: "James St. John, CC BY 2.0", cr: "Nobu Tamura, CC BY-SA 4.0",
    txt: "Un petit rhinocéros qui vivait en grands troupeaux. Les mâles avaient deux cornes côte à côte sur le nez." },
  parahippus: { nom: "Parahippus", sci: "Parahippus, un cheval à trois doigts", age: "−24 à −17 Ma", taille: "≈ 1 m de haut au garrot", max: 1, sens: "haut", cf: "Geekgecko, CC BY 4.0", cr: "National Park Service, domaine public",
    txt: "Plus grand qu'Orohippus, avec trois doigts et des dents plus résistantes, utiles pour brouter dans des paysages plus ouverts." },
  oxydactylus: { nom: "Oxydactylus", sci: "Oxydactylus, un chameau à long cou", age: "−28,4 à −13,7 Ma", taille: "taille non précisée par la source", max: null, cf: "Jonathan Chen, CC BY-SA 4.0", cr: "R. Bruce Horsfall, 1913, domaine public",
    txt: "Un chameau… en Amérique ! C'est là que les camélidés sont apparus. Ils ont ensuite gagné l'Asie, l'Afrique et l'Amérique du Sud, où vivent les lamas." },
  megalodon: { nom: "Mégalodon", sci: "Otodus megalodon", age: "−23 à −3,6 Ma", taille: "≈ 10,5 m de long", max: 10.5, sens: "long", cf: "Kate W, CC BY 2.0", cr: "EvolutionIncarnate, CC0",
    txt: "Un requin géant aux dents de plus de 15 cm. Son squelette de cartilage se conserve mal : on connaît surtout ses dents, donc sa taille reste une estimation." },
  toumai: { nom: "Toumaï", sci: "Sahelanthropus tchadensis, le plus ancien de la lignée humaine ?", age: "≈ −7 Ma", taille: "connu surtout par son crâne", max: null, cf: "Didier Descouens, CC BY-SA 4.0", cr: "Bjoertvedt, CC BY-SA 4.0",
    txt: "Ce crâne a été découvert en 2001 par l'équipe de Michel Brunet. Marchait-il sur deux jambes ? Les scientifiques en discutent encore." },
  ardi: { nom: "Ardi", sci: "Ardipithecus ramidus", age: "≈ −4,4 Ma", taille: "≈ 1,2 m de haut", max: 1.2, sens: "haut", cf: "Sailko, CC BY 3.0", cr: "Keith Chan, CC BY-SA 4.0",
    txt: "Elle marchait sur deux jambes au sol, mais son gros orteil écarté lui permettait aussi de saisir les branches." },
  lucy: { nom: "Lucy", sci: "Australopithecus afarensis", age: "≈ −3,2 Ma", taille: "≈ 1,1 m de haut", max: 1.1, sens: "haut", cf: "Radosław Botev, CC BY 3.0", cr: "Gerbil, CC BY-SA 3.0",
    txt: "Découverte en 1974 avec environ 40 % de son squelette. Son bassin et son genou montrent qu'elle marchait debout. Son surnom vient d'une chanson des Beatles." },
  littlefoot: { nom: "Little Foot", sci: "Australopithecus", age: "≈ −3,67 Ma (âge discuté)", taille: "1,2 à 1,3 m de haut", max: 1.3, sens: "haut", cf: "V. Mourre, CC BY-SA 3.0", cr: "Vicpeters, CC BY 4.0",
    txt: "Tout a commencé par quatre petits os de pied retrouvés dans une boîte de fossiles. Il a fallu ensuite plus de dix ans pour dégager le squelette de la roche." },
  smilodon: { nom: "Smilodon", sci: "Smilodon fatalis", age: "−2,5 Ma à −8 200 ans", taille: "≈ 1 m de haut au garrot", max: 1, sens: "haut", cf: "Ryan Somma, CC BY-SA 2.0", cr: "Dantheman9758, CC BY 3.0",
    txt: "On l'appelle « tigre à dents de sabre », mais ce n'est pas un tigre. Il plaquait sa proie au sol avant d'utiliser ses longues canines, assez fragiles." },
  titanis: { nom: "Oiseau terreur", sci: "Titanis walleri", age: "−5 à −1,8 Ma", taille: "1,4 à 2 m de haut", max: 2, sens: "haut", cf: "Amanda, CC BY 2.0", cr: "Dmitry Bogdanov, CC BY-SA 3.0",
    txt: "Un grand oiseau carnivore incapable de voler. Sa famille vient d'Amérique du Sud : il est la preuve que des animaux ont pu passer au nord." },
  mammouth: { nom: "Mammouth laineux", sci: "Mammuthus primigenius", age: "−400 000 à −4 000 ans", taille: "2,7 à 3,5 m de haut au garrot", max: 3.5, sens: "haut", cf: "Lou.gruber, domaine public", cr: "Mauricio Antón, CC BY 2.5",
    txt: "Longs poils, petites oreilles, couche de graisse : tout limite les pertes de chaleur. Nos ancêtres l'ont dessiné, par exemple dans la grotte de Rouffignac. Les derniers vivaient encore quand les pyramides d'Égypte existaient déjà." },
  dodo: { nom: "Dodo", sci: "Raphus cucullatus", age: "disparu vers 1662", taille: "63 à 75 cm de haut", max: .75, sens: "haut", cf: "Heinz-Josef Lücking, CC BY-SA 2.5", cr: "Julian P. Hume, CC BY 4.0",
    txt: "Un gros pigeon qui ne volait pas. Il a disparu moins d'un siècle après l'arrivée des marins : chasse, forêt détruite et animaux importés qui mangeaient ses œufs." }
};

/* ---------- 5. Les petits quiz (facultatifs, sans note) ----------
   q : question, r : réponses, ok : numéro de la bonne réponse (0 = la première),
   aide : message si on se trompe, e : explication. */
const QUIZ = {
  cam: [
    { q: "Où vivaient les animaux du Cambrien ?", r: ["Dans les forêts", "Dans la mer", "Un peu partout sur terre"], ok: 1, aide: "Regarde la couleur des continents : y a-t-il des plantes ?", e: "Au Cambrien, les animaux connus sont marins. Les continents n'ont pas encore de végétation." },
    { q: "Pourquoi les fossiles de Burgess sont-ils exceptionnels ?", r: ["Ils sont géants", "Ils sont en or", "Même les parties molles sont conservées"], ok: 2, aide: "Pense à la coulée de boue.", e: "Un enfouissement très rapide a protégé même les animaux sans coquille ni os." },
    { q: "Au Cambrien, le Canada actuel se trouvait…", r: ["près de l'équateur", "au pôle Nord", "déjà à sa place actuelle"], ok: 0, aide: "Ouvre la fiche de Burgess et compare les deux latitudes.", e: "Burgess était tout près de l'équateur. Depuis, la plaque a beaucoup voyagé." }
  ],
  ord: [
    { q: "Quel caractère possède Arandaspis ?", r: ["Des mâchoires", "Des plaques osseuses", "Des pattes"], ok: 1, aide: "Il est très ancien : les mâchoires viendront plus tard.", e: "Arandaspis est un vertébré sans mâchoires, protégé par des plaques osseuses." },
    { q: "Orthoceras est un cousin…", r: ["des calmars et des nautiles", "des poissons", "des escargots de jardin"], ok: 0, aide: "Observe ses tentacules.", e: "C'est un céphalopode, comme les calmars, les pieuvres et les nautiles." },
    { q: "Des fossiles marins se trouvent dans le désert australien. Pourquoi ?", r: ["Des humains les ont transportés", "La mer recouvrait cette région", "Ces animaux vivaient dans le sable"], ok: 1, aide: "Sur la carte, que montre le bleu clair ?", e: "Une mer peu profonde recouvrait la région. Les fossiles renseignent sur le milieu de l'époque." }
  ],
  sil: [
    { q: "Quelle nouveauté importante montre Fanjingshania ?", r: ["Des ailes", "Des poumons", "Des mâchoires"], ok: 2, aide: "C'est utile pour manger.", e: "C'est l'un des plus anciens vertébrés à mâchoires connus." },
    { q: "Que voit-on apparaître sur les rivages ?", r: ["De grandes forêts", "De petites plantes", "Des dinosaures"], ok: 1, aide: "On commence toujours petit !", e: "Les premières plantes terrestres connues mesurent quelques centimètres." },
    { q: "Comment a-t-on reconnu Fanjingshania ?", r: ["Grâce à un squelette complet", "Grâce à des milliers de fragments", "Grâce à une photo"], ok: 1, aide: "Relis la fiche de Fanjingshania.", e: "Les paléontologues ont trié et rassemblé des milliers de petits fragments." }
  ],
  dev: [
    { q: "Pourquoi Tiktaalik est-il célèbre ?", r: ["Il mélange des caractères de poisson et d'animal à pattes", "C'est le plus gros poisson", "C'est le premier oiseau"], ok: 0, aide: "Il a des écailles, mais aussi un cou.", e: "Il aide à comprendre comment des vertébrés sont passés de l'eau à la terre ferme." },
    { q: "Au Dévonien, l'est du Groenland était…", r: ["couvert de glace", "près de l'équateur", "au pôle Sud"], ok: 1, aide: "Regarde la ligne horizontale au milieu de la carte.", e: "Il se trouvait à environ 5° de l'équateur, dans des plaines chaudes." },
    { q: "Avec quoi Dunkleosteus mordait-il ?", r: ["De vraies dents", "Un bec corné", "Des lames d'os"], ok: 2, aide: "Regarde bien la photo du crâne.", e: "Les plaques osseuses de ses mâchoires formaient des lames coupantes." }
  ],
  car: [
    { q: "D'où vient une grande partie du charbon ?", r: ["Des volcans", "Des végétaux enfouis", "Des os de dinosaures"], ok: 1, aide: "« Carbonifère » veut dire « qui porte du charbon ».", e: "Les végétaux des forêts humides, enfouis puis transformés, ont donné le charbon." },
    { q: "Où se trouvait la France au Carbonifère ?", r: ["Près de l'équateur", "Au pôle Nord", "Sous 5 000 m d'eau"], ok: 0, aide: "Quel climat faut-il pour ces forêts ?", e: "Le futur Massif central était à environ 2° de l'équateur." },
    { q: "Meganeura et Arthropleura sont…", r: ["des reptiles", "des dinosaures", "des arthropodes"], ok: 2, aide: "Pattes articulées, pas d'os…", e: "Ce sont des arthropodes, comme les insectes et les mille-pattes." }
  ],
  per: [
    { q: "Comment s'appelle le supercontinent ?", r: ["La Pangée", "L'Atlantide", "L'Eurasie"], ok: 0, aide: "En grec, son nom veut dire « toute la terre ».", e: "La Pangée rassemblait presque toutes les terres émergées." },
    { q: "Dimetrodon est-il un dinosaure ?", r: ["Oui, le premier", "Non, il est plus proche des mammifères", "Oui, un dinosaure volant"], ok: 1, aide: "Relis sa fiche.", e: "Il a vécu bien avant les dinosaures et appartient à la lignée qui mène aux mammifères." },
    { q: "On trouve Seymouria aux États-Unis et en Allemagne. Pourquoi ?", r: ["Il nageait très bien", "Des marins l'ont transporté", "Ces terres étaient réunies"], ok: 2, aide: "Cherche l'océan Atlantique sur la carte…", e: "L'Atlantique n'existait pas : l'animal pouvait passer à pied." }
  ],
  tri: [
    { q: "Que s'est-il passé juste avant le Trias ?", r: ["La plus grande extinction connue", "L'apparition de l'Homme", "L'ouverture de l'Atlantique"], ok: 0, aide: "Pense aux trilobites : ils n'ont pas passé cette limite.", e: "La crise de la fin du Permien a fait disparaître la grande majorité des espèces marines." },
    { q: "Pourquoi Lystrosaurus est-il un indice de la Pangée ?", r: ["Il est très gros", "On le trouve sur des continents aujourd'hui séparés", "Il savait nager loin"], ok: 1, aide: "Afrique, Inde, Antarctique…", e: "Un animal terrestre ne traverse pas un océan : ces terres étaient donc réunies." },
    { q: "Les premiers dinosaures étaient…", r: ["tous géants", "tous volants", "souvent assez petits"], ok: 2, aide: "Compare Eoraptor avec l'humain.", e: "Eoraptor mesurait un peu plus d'un mètre de long, queue comprise." }
  ],
  jur: [
    { q: "Que se passe-t-il pour la Pangée au Jurassique ?", r: ["Elle se forme", "Elle se déchire", "Elle ne bouge pas"], ok: 1, aide: "Compare avec la carte du Trias.", e: "L'Atlantique commence à s'ouvrir entre l'Amérique du Nord et l'Afrique." },
    { q: "Lequel est un dinosaure ?", r: ["L'ichtyosaure", "Le ptérosaure", "Stegosaurus"], ok: 2, aide: "Les dinosaures ne sont ni les reptiles marins, ni les reptiles volants.", e: "Les ichtyosaures et les ptérosaures sont d'autres groupes de reptiles." },
    { q: "Archaeopteryx a des plumes, mais aussi…", r: ["des dents", "des branchies", "une carapace"], ok: 0, aide: "Aucun oiseau actuel n'en a.", e: "Des dents, des griffes et une longue queue osseuse : il montre le lien entre dinosaures et oiseaux." }
  ],
  cr1: [
    { q: "Quel océan s'ouvre entre l'Amérique du Sud et l'Afrique ?", r: ["Le Pacifique", "L'Atlantique Sud", "L'océan Indien"], ok: 1, aide: "Regarde entre les deux continents.", e: "L'Atlantique Sud s'ouvre au Crétacé." },
    { q: "Que mangeait surtout Spinosaurus ?", r: ["Des poissons", "Des fougères", "Des insectes"], ok: 0, aide: "Son museau ressemble à celui d'un crocodile.", e: "Ses dents coniques et son long museau étaient adaptés à la pêche." },
    { q: "Au début, où avait-on placé le pouce pointu d'Iguanodon ?", r: ["Sur sa queue", "Sur son dos", "Sur son nez"], ok: 2, aide: "Comme un rhinocéros…", e: "La science avance en se corrigeant : les squelettes de Bernissart ont montré l'erreur." }
  ],
  cr2: [
    { q: "Il y a environ 66 millions d'années, qu'est-ce qui a frappé la Terre ?", r: ["Un astéroïde", "La Lune", "Rien du tout"], ok: 0, aide: "Il a laissé un cratère au Mexique.", e: "L'impact, dans une période déjà perturbée par un volcanisme intense en Inde, a provoqué une crise mondiale." },
    { q: "Tous les dinosaures ont-ils disparu ?", r: ["Oui, tous", "Non : les oiseaux sont leurs descendants", "Non : les crocodiles en sont"], ok: 1, aide: "Regarde par la fenêtre !", e: "Les oiseaux font partie des dinosaures. Ce sont les dinosaures « non aviens » qui ont disparu." },
    { q: "Où se trouvait l'Inde ?", r: ["Collée à l'Asie", "Au pôle Nord", "C'était une île"], ok: 2, aide: "Cherche une grande île à l'est de l'Afrique.", e: "L'Inde remontait vers le nord. Sa collision avec l'Asie viendra ensuite." }
  ],
  pal: [
    { q: "Pourquoi les mammifères deviennent-ils plus gros et plus variés ?", r: ["Ils ont mangé les dinosaures", "Des milieux de vie sont devenus libres", "Il faisait très froid"], ok: 1, aide: "Qui occupait la place avant ?", e: "Après la disparition des grands dinosaures, des milieux et des ressources étaient disponibles." },
    { q: "Que provoque la collision de l'Inde avec l'Asie ?", r: ["Un océan", "Un désert de glace", "L'Himalaya"], ok: 2, aide: "Quand deux continents se heurtent, ça plisse !", e: "La collision a formé l'Himalaya, qui s'élève encore aujourd'hui." },
    { q: "Que mangeait Gastornis, d'après l'analyse de ses os ?", r: ["Plutôt des végétaux", "Des chevaux", "Des poissons"], ok: 0, aide: "Les apparences sont trompeuses.", e: "Les analyses chimiques indiquent un régime végétal : une hypothèse ancienne a été abandonnée." }
  ],
  neo: [
    { q: "Où a-t-on trouvé Toumaï, Ardi, Lucy et Little Foot ?", r: ["En Europe", "En Afrique", "En Amérique"], ok: 1, aide: "Regarde leurs points sur la carte.", e: "Les plus anciens fossiles de la lignée humaine viennent tous d'Afrique." },
    { q: "Comment sait-on que Lucy marchait debout ?", r: ["Grâce à ses os (bassin, genou)", "Grâce à une vidéo", "Grâce à ses vêtements"], ok: 0, aide: "Le squelette raconte beaucoup de choses.", e: "La forme du bassin et du genou montre une marche sur deux jambes." },
    { q: "Pourquoi connaît-on surtout les dents du mégalodon ?", r: ["Il n'avait pas de corps", "On a jeté le reste", "Son squelette en cartilage se conserve mal"], ok: 2, aide: "C'est un requin.", e: "Le cartilage se décompose vite, alors que les dents sont très résistantes." }
  ],
  qua: [
    { q: "Pendant une glaciation, le niveau des mers…", r: ["monte", "baisse", "ne change pas"], ok: 1, aide: "Où est stockée toute cette eau gelée ?", e: "L'eau stockée dans les glaciers manque dans les océans : leur niveau baisse." },
    { q: "Qui est responsable de la disparition du dodo ?", r: ["Un astéroïde", "Une glaciation", "L'Homme"], ok: 2, aide: "Des bateaux sont arrivés vers 1600…", e: "Chasse, destruction de la forêt et animaux importés : l'Homme en est la cause." },
    { q: "Entre −50 000 ans et aujourd'hui, les continents…", r: ["ont presque la même position", "ont formé une nouvelle Pangée", "ont changé d'hémisphère"], ok: 0, aide: "Quelques centimètres par an pendant 50 000 ans…", e: "À quelques centimètres par an, ils n'ont bougé que d'un à quelques kilomètres." }
  ]
};

/* ---------- 6. Les énigmes entre deux étapes ----------
   Une énigme par étape quittée. Types : temps, paires, ordre, tri, taille, puzzle, carte, code, choix. */
const ENIGMES = {
  cam: { type: "temps", lettre: "O", titre: "Régler la machine",
    consigne: "Place le curseur sur l'âge de la faune de Burgess. Elle a vécu environ 31 millions d'années après le début du Cambrien.",
    min: -540, max: 0, reponse: -508, tolerance: 4,
    indices: ["Le Cambrien commence il y a 539 millions d'années (Ma).", "Le temps avance vers aujourd'hui : −539 + 31 = ?"],
    bravo: "La faune de Burgess a environ 508 millions d'années. La machine est réglée." },
  ord: { type: "paires", lettre: "N", titre: "À qui est ce fossile ?",
    consigne: "Associe chaque fossile à l'animal reconstitué : clique sur un fossile, puis sur l'animal.",
    especes: ["orthoceras", "arandaspis", "trilobite", "anomalocaris"],
    indices: ["Cherche la forme générale : allongée, ovale, en trois lobes…", "La pierre rouge vient d'Australie : c'est le vertébré aux plaques osseuses."],
    bravo: "C'est le travail des paléontologues : passer de la trace dans la roche à l'animal vivant." },
  sil: { type: "ordre", lettre: "T", titre: "Vers la mâchoire",
    consigne: "Clique sur ces animaux du plus ancien au plus récent.",
    items: [ { img: "pikaia-r", t: "Pikaïa", s: "tige souple dans le dos" }, { img: "arandaspis-r", t: "Arandaspis", s: "plaques osseuses, sans mâchoires" }, { img: "fanjingshania-f", t: "Fanjingshania", s: "premières mâchoires" }, { img: "dunkleosteus-r", t: "Dunkleosteus", s: "mâchoires géantes" } ],
    indices: ["Tu as rencontré Pikaïa au Cambrien et Arandaspis à l'Ordovicien.", "Dunkleosteus t'attend à la prochaine étape."],
    bravo: "Une tige souple, puis des plaques osseuses, puis des mâchoires : ces caractères sont apparus les uns après les autres." },
  dev: { type: "tri", lettre: "A", titre: "Poisson ou quatre pattes ?",
    consigne: "Tiktaalik mélange deux types de caractères. Classe chacun d'eux.",
    groupes: ["Comme un poisson", "Comme un animal à pattes"], image: "tiktaalik-r",
    items: [ { t: "Des écailles", g: 0 }, { t: "Un cou mobile", g: 1 }, { t: "Des nageoires avec des rayons", g: 0 }, { t: "Une sorte de poignet", g: 1 }, { t: "Des branchies", g: 0 }, { t: "Des côtes solides", g: 1 } ],
    indices: ["Un poisson peut-il tourner la tête sans tourner le corps ?", "Sortir de l'eau demande de soutenir son poids."],
    bravo: "Un même animal peut réunir des caractères anciens et nouveaux. Tiktaalik éclaire la sortie de l'eau." },
  car: { type: "taille", lettre: "L", titre: "Un mille-pattes de quelle taille ?",
    consigne: "Règle la longueur d'Arthropleura avec le curseur. L'humain mesure 1,75 m.",
    min: .1, max: 4, depart: .3, reponse: [2, 2.6],
    indices: ["Il était plus long que l'humain n'est grand.", "Il dépasserait de ton lit (environ 2 m)."],
    bravo: "Entre 2 et 2,6 m : c'est le plus grand arthropode terrestre connu. Les grandes forêts lui offraient abri et nourriture." },
  per: { type: "puzzle", lettre: "E", titre: "Reconstituer le Gondwana",
    consigne: "Fais glisser les continents autour de l'Afrique. Les fossiles identiques doivent se retrouver proches.",
    indices: ["L'Amérique du Sud s'emboîte dans le creux de l'Afrique, à l'ouest.", "L'Inde se place entre l'Afrique et l'Antarctique. L'Australie touche l'Antarctique à l'est."],
    bravo: "Tu viens de refaire le raisonnement d'Alfred Wegener (1912) : la forme des continents et les fossiles montrent qu'ils étaient réunis." },
  tri: { type: "carte", lettre: "I", titre: "Où va s'ouvrir l'Atlantique ?",
    consigne: "La Pangée va se déchirer. Clique à l'endroit où l'Amérique du Nord va se séparer de l'Afrique.",
    carte: 220, contours: true, cibles: [[566,223],[549,243],[533,266],[525,289]], rayon: 38,
    indices: ["Aide-toi des contours actuels tracés sur la carte.", "Repère le nord-ouest de l'Afrique, puis la côte est de l'Amérique du Nord juste à côté."],
    bravo: "C'est là que la croûte s'étire et se casse. De la lave remonte, un océan naît." },
  jur: { type: "tri", lettre: "G", titre: "Qui mange quoi ?",
    consigne: "Classe ces animaux du Jurassique selon leur régime alimentaire.",
    groupes: ["Mange des végétaux", "Mange des animaux"],
    items: [ { img: "diplodocus-r", t: "Diplodocus", g: 0 }, { img: "allosaurus-r", t: "Allosaurus", g: 1 }, { img: "stegosaurus-r", t: "Stegosaurus", g: 0 }, { img: "ichtyosaure-r", t: "Ichtyosaure", g: 1 }, { img: "brachiosaurus-r", t: "Brachiosaurus", g: 0 }, { img: "rhamphorhynchus-r", t: "Ptérosaure", g: 1 } ],
    indices: ["Les géants au long cou broutent les arbres.", "Dans la mer ou au-dessus, il y a surtout du poisson à manger."],
    bravo: "Végétaux, herbivores, carnivores : les écosystèmes du passé fonctionnaient avec des réseaux alimentaires, comme aujourd'hui." },
  cr1: { type: "code", lettre: "O", titre: "Le code de l'Atlantique",
    consigne: "Entre −105 Ma et −65 Ma, l'Atlantique s'élargit en moyenne de 3 cm par an (valeur arrondie). De combien de kilomètres s'est-il élargi ?",
    reponse: 1200, unite: "km",
    indices: ["De −105 à −65 Ma, il s'écoule 40 millions d'années.", "3 cm par an, c'est 30 km par million d'années. Il reste à multiplier par 40."],
    bravo: "3 cm × 40 000 000 = 120 000 000 cm, soit 1 200 km. Un mouvement très lent, mais sur un temps très long." },
  cr2: { type: "carte", lettre: "P", titre: "Enquête sur un impact",
    consigne: "Un astéroïde a frappé la Terre il y a 66 Ma. Clique sur le lieu de l'impact grâce aux indices : l'iridium, rare sur Terre, est présent partout dans le monde ; des dépôts de tsunami entourent le golfe du Mexique ; plus on s'approche du sud du golfe, plus la couche de débris est épaisse.",
    carte: 65, contours: true, cibles: [[376,198]], rayon: 34,
    indices: ["Cherche une mer peu profonde (bleu clair), au sud de l'Amérique du Nord.", "Le cratère se trouve aujourd'hui au Mexique, dans la presqu'île du Yucatán."],
    bravo: "C'est le cratère de Chicxulub, large d'environ 180 km. L'impact a obscurci le ciel et bouleversé les chaînes alimentaires." },
  pal: { type: "ordre", lettre: "E", titre: "Le voyage de l'Inde",
    consigne: "Suis l'Inde. Clique sur ces cartes de la plus ancienne à la plus récente.",
    cartes: [105, 65, 50, 20], cadre: [560, 120, 420, 340],
    indices: ["Au début, l'Inde est près de Madagascar et de l'Antarctique.", "À la fin, elle est collée à l'Asie."],
    bravo: "L'Inde a parcouru des milliers de kilomètres vers le nord. Sa collision avec l'Asie a formé l'Himalaya." },
  neo: { type: "choix", lettre: "L", titre: "Trois intrus au Néogène",
    consigne: "Trois de ces animaux n'ont pas pu vivre au Néogène. Sélectionne-les.",
    items: [ { img: "daeodon-r", t: "Daeodon" }, { img: "trex-r", t: "T. rex", ok: true }, { img: "megalodon-r", t: "Mégalodon" }, { img: "dimetrodon-r", t: "Dimetrodon", ok: true }, { img: "lucy-r", t: "Lucy" }, { img: "dunkleosteus-r", t: "Dunkleosteus", ok: true }, { img: "moropus-r", t: "Moropus" }, { img: "ardi-f", t: "Ardi" } ],
    indices: ["Aucun humain n'a jamais croisé T. rex.", "Les deux autres vivaient avant les dinosaures. L'un avait une voile, l'autre une cuirasse."],
    bravo: "Près de 60 millions d'années séparent T. rex de Toumaï. Les films mélangent souvent tout !" },
  qua: { type: "choix", lettre: "O", titre: "Qui a fait disparaître le dodo ?",
    consigne: "Sélectionne les trois causes réelles de sa disparition au XVIIe siècle.",
    image: "dodo-r",
    items: [ { t: "La chasse par les marins", ok: true }, { t: "Un astéroïde" }, { t: "Les rats, cochons et singes amenés par bateau", ok: true }, { t: "Une glaciation" }, { t: "La destruction de la forêt", ok: true }, { t: "Un manque de dioxygène dans la mer" } ],
    indices: ["Le dodo vivait depuis longtemps sans prédateur sur son île.", "Les trois causes sont liées à l'arrivée de l'Homme."],
    bravo: "Une espèce qui vivait depuis des milliers d'années a disparu en moins d'un siècle à cause de l'Homme." }
};
const MOT_FINAL = { mot: "PALEONTOLOGIE", indice: "C'est la science qui étudie les fossiles.", bravo: "Tu as traversé plus de 500 millions d'années ! Grâce à la paléontologie, on sait que les espèces changent, que des continents entiers se déplacent, et que les deux histoires sont liées." };

/* ---------- 7. Textes des boutons de l'accueil ---------- */
const TEXTES = {
  explications: `<p>Tu embarques pour un voyage de <strong>500 millions d'années</strong>. À chaque étape, la carte montre la position des continents à cette époque.</p>
  <ol><li><strong>Explore</strong> les vignettes posées sur la carte. Chacune correspond à une espèce et montre où elle vivait.</li>
  <li><strong>Ouvre</strong> le point vert « Écosystème » pour voir à quoi ressemblait le monde à cette époque.</li>
  <li><strong>Teste-toi</strong> avec le petit quiz si tu en as envie. Il n'y a pas de note.</li>
  <li><strong>Résous l'énigme</strong> pour avancer dans le temps. Chacune te donne une lettre du mot final.</li></ol>
  <p><strong>Attention !</strong> Un fossile n'est pas affiché à l'endroit où on le trouve aujourd'hui, mais là où ce morceau de continent était à l'époque. Le bouton « Et aujourd'hui ? » montre sa position actuelle.</p>`,
  aide: `<dl><dt>Avancer et reculer</dt><dd>Utilise les deux grands boutons en bas de l'écran. Tu peux aussi cliquer sur la frise pour revenir à une période déjà visitée.</dd>
  <dt>Et aujourd'hui ?</dt><dd>La carte passe au présent et chaque fossile voyage jusqu'à l'endroit où on le trouve de nos jours.</dd>
  <dt>Contours actuels</dt><dd>Trace les côtes d'aujourd'hui sur la carte ancienne, pour reconnaître les continents. Disponible à partir de −300 Ma. Ce repère est approximatif.</dd>
  <dt>Point vert « Écosystème »</dt><dd>Montre un paysage de l'époque, avec le climat et la vie dans l'eau et sur terre.</dd>
  <dt>Barres rouges sur la frise</dt><dd>Grandes extinctions : beaucoup d'espèces disparaissent. Elles séparent deux périodes.</dd>
  <dt>Horloge de 24 h</dt><dd>Au-dessus de la frise, toute l'histoire de la Terre (4,6 milliards d'années) est ramenée à une seule journée.</dd>
  <dt>Bloqué sur une énigme ?</dt><dd>Demande un indice, autant d'essais que tu veux. Si tu ne trouves pas, tu peux voir la solution et continuer.</dd>
  <dt>Lire la carte</dt><dd>Bleu foncé : océan profond. Bleu clair : mer peu profonde. Blanc : glace. La ligne horizontale du milieu est l'équateur.</dd>
  <dt>Ma</dt><dd>« Millions d'années ». −150 Ma veut dire « il y a 150 millions d'années ».</dd>
  <dt>Sauvegarde</dt><dd>Ta progression reste sur cet ordinateur, dans ce navigateur.</dd></dl>`,
  sources: `<p><strong>© 2026 Damien Campagnaud. Tous droits réservés.</strong><br>Les textes, les questions, les énigmes et le programme de cette activité ne peuvent pas être copiés, modifiés ou republiés sans son autorisation écrite. Les cartes, les images et les données d'autres auteurs gardent leurs propres droits, indiqués ci-dessous.</p>
  <h3>Cartes</h3><p>Ron Blakey, Colorado Plateau Geosystems, images extraites de la vidéo « Dérive des continents » et réduites à 1200 × 600 px. D'après Wikimedia Commons, ces versions basse définition sont diffusées sous licence CC BY-SA.</p>
  <h3>Animation des continents</h3><p>Entre deux cartes de R. Blakey, chaque bloc continental est déplacé selon le modèle PALEOMAP, puis ajusté au dessin. Les positions intermédiaires sont une estimation.</p>
  <h3>Position des gisements et contours</h3><p>Calculés avec le modèle de plaques PALEOMAP (C. R. Scotese) et le logiciel pyGPlates. Côtes actuelles : Natural Earth, domaine public. Marge d'erreur : plusieurs degrés, surtout avant −300 Ma.</p>
  <h3>Dates et couleurs</h3><p>Charte chronostratigraphique internationale (ICS), stratigraphy.org.</p>
  <h3>Tailles et âges des espèces</h3><p>Articles Wikipédia de chaque espèce, repris du diaporama « Les espèces fossiles au fil des temps géologiques ».</p>`
};
