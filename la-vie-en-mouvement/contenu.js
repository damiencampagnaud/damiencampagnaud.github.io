/*! © 2026 Damien Campagnaud. Tous droits réservés, hors contenus d'autres auteurs cités dans les crédits.
    Copie, modification ou republication interdites sans son autorisation écrite.
    Original : https://damiencampagnaud.github.io/la-vie-en-mouvement/ */
/* =====================================================================
   CONTENU DE L'ACTIVITÉ — c'est le seul fichier à modifier pour changer
   les textes, les quiz et les énigmes. Le moteur est dans app.js.
   ===================================================================== */

/* ---------- 1. La frise (dates en millions d'années, charte ICS) ---------- */
const PERIODES = [
  { id: "cam", nom: "Cambrien",    de: 538.8, a: 486.85, couleur: "#7FA056", ere: "Ère primaire" },
  { id: "ord", nom: "Ordovicien",  de: 486.85, a: 443.1, couleur: "#009270", ere: "Ère primaire" },
  { id: "sil", nom: "Silurien",    de: 443.1, a: 419.62, couleur: "#B3E1B6", ere: "Ère primaire" },
  { id: "dev", nom: "Dévonien",    de: 419.62, a: 358.9, couleur: "#CB8C37", ere: "Ère primaire" },
  { id: "car", nom: "Carbonifère", de: 358.9, a: 298.9, couleur: "#67A599", ere: "Ère primaire" },
  { id: "per", nom: "Permien",     de: 298.9, a: 251.9, couleur: "#F04028", ere: "Ère primaire" },
  { id: "tri", nom: "Trias",       de: 251.9, a: 201.4, couleur: "#812B92", clair: true, ere: "Ère secondaire" },
  { id: "jur", nom: "Jurassique",  de: 201.4, a: 143.1, couleur: "#34B2C9", ere: "Ère secondaire" },
  { id: "cre", nom: "Crétacé",     de: 143.1, a: 66,    couleur: "#7FC64E", ere: "Ère secondaire" },
  { id: "pal", nom: "Paléogène",   de: 66,    a: 23.04, couleur: "#FD9A52", ere: "Ère tertiaire" },
  { id: "neo", nom: "Néogène",     de: 23.04, a: 2.58,  couleur: "#FFE619", ere: "Ère tertiaire" },
  { id: "qua", nom: "Quaternaire", de: 2.58,  a: 0,     couleur: "#F9F97F", ere: "Ère quaternaire" }
];
const ERES = [
  { nom: "Ère primaire", de: 538.8, a: 251.9 }, { nom: "Ère secondaire", de: 251.9, a: 66 },
  { nom: "Tertiaire", de: 66, a: 2.58 }, { nom: "", de: 2.58, a: 0 }
];
/* Grandes extinctions : une barre rouge à la limite entre deux périodes. */
const CRISES = [
  { date: 443.1, nom: "Extinction de la fin de l'Ordovicien" }, { date: 358.9, nom: "Extinctions de la fin du Dévonien (de −372 à −359 Ma)" },
  { date: 251.9, nom: "Extinction de la fin du Permien, la plus grande connue" }, { date: 201.4, nom: "Extinction de la fin du Trias" },
  { date: 66, nom: "Extinction de la fin du Crétacé" }
];

/* Cartes utilisées pour calculer l'animation (ne pas modifier : les films en dépendent). */
const CARTES = [600,560,540,500,470,450,430,400,370,340,300,280,260,240,220,200,170,150,120,105,90,65,50,35,20,0.05,0];

/* ---------- 2. Les étapes du voyage ----------
   carte : âge de la carte affichée. gisements : dans l'ordre d'affichage.
   vitrines   : les écosystèmes de la période, une image ronde chacun. Au plus deux, trois si les milieux n'ont rien à voir.
     id    : son fichier 3d/vitrines/<id>.js, et son image milieux/v-<id>.webp (outils-test/vignettes.js)
     nom   : sur la carte · titre : dans la vitrine
     lieu  : le gisement qui place le point sur la carte ancienne
   ecosysteme : textes et image de la vitrine qui porte le nom de la période.
     image  : fichier à déposer dans milieux/ (format paysage 16/9, idéalement 1600 x 900), ou null
     credit : auteur et licence de l'image */
const ETAPES = [
  { id: "cam", periode: "cam", nom: "Cambrien", carte: 500,
    ecosysteme: { image: "milieux/cambrien.webp", credit: "Faune de Burgess, diorama (photo James St. John), CC BY 2.0",
      climat: "Chaud. Aucune calotte de glace aux pôles.",
      mer: "La plupart des grands groupes d'animaux apparaissent : arthropodes, mollusques, premiers chordés. Les trilobites sont partout.",
      terre: "De la roche nue et quelques voiles de microbes. Ni plante, ni animal." },
    monde: "Toute la vie connue est dans l'eau. Les continents sont nus : ni plantes, ni animaux.",
    gisements: ["burgess", "wheeler"],
    vitrines: [
      { id: "cam", nom: "Mer", titre: "Mer d'Amérique du Nord", lieu: "burgess" }] },
  { id: "ord", periode: "ord", nom: "Ordovicien", carte: 470,
    ecosysteme: { image: "milieux/ordovicien.webp", credit: "Nautiloïde dévorant un trilobite, diorama (photo James St. John), CC BY 2.0",
      climat: "Chaud pendant presque toute la période. Une forte glaciation, à la fin, entraîne une grande extinction.",
      mer: "La mer est très haute. Nautiloïdes, trilobites et coraux y vivent, avec les premiers poissons sans mâchoires.",
      terre: "Sans doute les toutes premières petites plantes, proches des mousses, au bord de l'eau." },
    monde: "Les mers peu profondes recouvrent une grande partie des continents. La vie marine se diversifie.‍‌‌‌‍‌‌‍‌‌‌‌‍‍‌‍‍‌‌‍‌‌‍‍‌‍‍‌",
    gisements: ["decorah", "baltique", "alice", "churchill"],
    vitrines: [
      { id: "ord", nom: "Mer chaude", titre: "Mers chaudes d'Amérique du Nord et d'Australie", lieu: "decorah",
        note: "Isotelus vivait environ 20 millions d'années après Pentecopterus." },
      { id: "baltique", nom: "Mer froide", titre: "Mer froide d'Europe du Nord", lieu: "baltique" }] },
  { id: "sil", periode: "sil", nom: "Silurien", carte: 430,
    ecosysteme: { image: "milieux/silurien.webp", credit: "Euryptérides, diorama (photo James St. John), CC BY 2.0",
      climat: "Il se réchauffe après la glaciation. La fonte des glaces fait remonter la mer.",
      mer: "Des récifs de coraux se développent. Les euryptérides, ou « scorpions de mer », chassent près des côtes.",
      terre: "Des plantes de quelques centimètres et les premiers mille-pattes. Pas encore d'arbres." },
    monde: "Les premières petites plantes colonisent les rivages. Dans l'eau, les poissons à mâchoires apparaissent.",
    gisements: ["guizhou", "dudley"],
    vitrines: [
      { id: "sil", nom: "Mer", titre: "Mers tropicales de Chine et d'Angleterre", lieu: "guizhou",
        note: "Calymène vivait en Angleterre, environ 10 millions d'années après les trois poissons de Chine." }] },
  { id: "dev", periode: "dev", nom: "Dévonien", carte: 370,
    ecosysteme: { image: "milieux/devonien.webp", credit: "Récif dévonien, diorama (photo James St. John), CC BY 2.0",
      climat: "Chaud, puis plus frais à la fin de la période.",
      mer: "D'immenses récifs. Des poissons cuirassés dominent, à côté des premiers requins. Beaucoup d'espèces marines disparaissent à la fin.",
      terre: "Les premières forêts poussent. Des vertébrés à pattes apparaissent, encore très liés à l'eau." },
    monde: "Les poissons dominent les mers, les premières forêts poussent et des vertébrés à pattes apparaissent.",
    gisements: ["cleveland", "ellesmere", "groenland_d", "zguilma", "filondouze"],
    vitrines: [
      { id: "dev", nom: "Mer", titre: "Mers d'Amérique du Nord et du Maroc", lieu: "cleveland",
        note: "Erbenochile et Erbenoceras vivaient environ 40 millions d'années avant Dunkleosteus." },
      { id: "dev_rivieres", nom: "Rivières", titre: "Rivières d'Amérique du Nord et du Groenland", lieu: "ellesmere",
        note: "Tiktaalik et Laccognathus vivaient 10 à 15 millions d'années avant Acanthostega et Ichthyostega." }] },
  { id: "car", periode: "car", nom: "Carbonifère", carte: 300,
    ecosysteme: { image: "milieux/carbonifere.webp", credit: "Forêt carbonifère, Charles R. Knight, vers 1932, domaine public",
      climat: "Chaud et humide à l'équateur, mais une grande calotte de glace couvre le pôle Sud.",
      mer: "Requins nombreux et variés dans les mers. De grands amphibiens dans les marais.",
      terre: "Des forêts de prêles et de fougères géantes. Insectes géants et tout premiers reptiles. Il n'y a encore aucune fleur." },
    monde: "Les continents se rassemblent. Près de l'équateur, d'immenses forêts humides donneront le charbon.",
    gisements: ["massifcentral", "shunner", "bowland"],
    vitrines: [
      { id: "car", nom: "Forêt", titre: "Forêt humide de France", lieu: "massifcentral" },
      { id: "car_mer", nom: "Mer", titre: "Mer chaude d'Angleterre", lieu: "shunner",
        note: "Goniatites vivait quelques millions d'années avant Paladin." }] },
  { id: "per", periode: "per", nom: "Permien", carte: 280,
    ecosysteme: { image: "milieux/permien.webp", credit: "Dimetrodon et Edaphosaurus, Charles R. Knight, 1931, domaine public",
      climat: "Les glaces du pôle Sud fondent. L'intérieur de la Pangée devient de plus en plus sec.",
      mer: "Un seul immense océan. Les derniers trilobites disparaissent à la fin de la période.",
      terre: "Les conifères s'étendent. Des cousins lointains des mammifères, comme Dimetrodon, dominent." },
    monde: "Presque toutes les terres forment un seul supercontinent : la Pangée.",
    gisements: ["texas_p", "qinglong", "baghuk", "whitehill", "irati"],
    vitrines: [
      { id: "per", nom: "Plaine rouge", titre: "Plaine rouge du Texas", lieu: "texas_p" },
      { id: "per_mer", nom: "Mer", titre: "Mers de Chine et d'Iran, juste avant la grande crise", lieu: "baghuk",
        note: "Pseudophillipsia vivait en Chine et Paratirolites en Iran, à la même époque." },
      { id: "mesosaure", nom: "Mer intérieure", titre: "Mer intérieure entre le Brésil et l'Afrique du Sud", lieu: "whitehill",
        note: "On trouve Mesosaurus au Brésil et en Afrique du Sud : ces terres étaient réunies." }] },
  { id: "tri", periode: "tri", nom: "Trias", carte: 220,
    ecosysteme: { image: "milieux/trias.webp", credit: "Paysage du Trias, LiterallyMiguel, CC BY 4.0",
      climat: "Chaud. Le cœur de la Pangée est très sec. Pas de glace aux pôles.",
      mer: "La vie marine se reconstitue après la crise. Les ichtyosaures apparaissent.",
      terre: "Fougères et conifères. Les premiers dinosaures vivent à côté des tout premiers cousins des mammifères." },
    monde: "La vie se remet de la plus grande extinction connue. Les premiers dinosaures parcourent la Pangée.",
    gisements: ["karoo", "ischigualasto", "trossingen", "jameson", "gottwollshausen", "bayreuth"],
    vitrines: [
      { id: "karoo", nom: "Après la crise", titre: "Plaine d'Afrique du Sud, juste après la crise du Permien", lieu: "karoo" },
      { id: "tri", nom: "Premiers dinosaures", titre: "Les premiers dinosaures, en Argentine et en Allemagne", lieu: "ischigualasto",
        note: "Eoraptor vivait 15 à 25 millions d'années avant Plateosaurus." },
      { id: "tri_mer", nom: "Mer", titre: "Mer peu profonde d'Allemagne", lieu: "gottwollshausen" }] },
  { id: "jur", periode: "jur", nom: "Jurassique", carte: 150,
    ecosysteme: { image: "milieux/jurassique.webp", credit: "Stegosaurus, Charles R. Knight, vers 1927, domaine public",
      climat: "Chaud, plus humide qu'au Trias. Pas de grande calotte de glace.",
      mer: "Ammonites, ichtyosaures et plésiosaures. La mer s'avance entre les continents qui s'écartent.",
      terre: "Forêts de conifères et de fougères, sans herbe. Dinosaures géants et premiers oiseaux." },
    monde: "La Pangée se déchire : l'Atlantique commence à s'ouvrir. Les dinosaures géants dominent sur terre.",
    gisements: ["morrison", "lyme", "solnhofen"],
    vitrines: [
      { id: "jur", nom: "Plaine", titre: "Plaine d'Amérique du Nord", lieu: "morrison" },
      { id: "lyme", nom: "Mer", titre: "Mer d'Angleterre", lieu: "lyme",
        note: "Sous le tronc flottant : des lys de mer. Ce sont des animaux, cousins des étoiles de mer, accrochés la tête en bas." },
      { id: "solnhofen", nom: "Lagune et îles", titre: "Lagune et îles d'Allemagne", lieu: "solnhofen" }] },
  { id: "cr1", periode: "cre", nom: "Crétacé", precision: "milieu de la période", carte: 105,
    ecosysteme: { image: null, credit: "",
      climat: "Très chaud. La mer est très haute et couvre de grandes plaines.",
      mer: "De nombreuses ammonites et de grands reptiles marins. L'Atlantique Sud s'ouvre.",
      terre: "Les plantes à fleurs se répandent parmi les conifères et les fougères. Les dinosaures sont très variés." },
    monde: "L'Amérique du Sud et l'Afrique se séparent. La mer est très haute et inonde les plaines.",
    gisements: ["bernissart", "bahariya", "kemkem", "montsec", "rouen"],
    vitrines: [
      { id: "cr1", nom: "Lac", titre: "Lacs de Belgique et d'Espagne", lieu: "bernissart",
        note: "À Bernissart, en Belgique, on a trouvé une trentaine d'Iguanodon au même endroit." },
      { id: "bahariya", nom: "Côte", titre: "Côte d'Afrique du Nord", lieu: "bahariya",
        note: "Turrilites vivait au large. Sa fiche montre un fossile de Rouen, mais on l'a aussi trouvé en Algérie." }] },
  { id: "cr2", periode: "cre", nom: "Crétacé", precision: "fin de la période", carte: 65,
    ecosysteme: { image: "milieux/cretace.webp", credit: "Triceratops et Tyrannosaurus, Charles R. Knight, vers 1928, domaine public",
      climat: "Chaud. Il y a 66 Ma, un astéroïde frappe le Mexique, alors que d'immenses volcans sont actifs en Inde.",
      mer: "Les mosasaures sont les grands prédateurs. Ils disparaissent avec les ammonites pendant la crise.",
      terre: "Les plantes à fleurs dominent. Tous les dinosaures disparaissent, sauf les oiseaux." },
    monde: "L'Atlantique est ouvert. L'Inde est une île. C'est la fin des grands dinosaures, il y a 66 Ma.",
    gisements: ["hellcreek", "dinopark", "bigbend", "maastricht", "gobi"],
    vitrines: [
      { id: "dinopark", nom: "Avant T. rex", titre: "Amérique du Nord, avant T. rex", lieu: "dinopark" },
      { id: "cr2", nom: "Derniers dinosaures", titre: "Les derniers dinosaures d'Amérique du Nord", lieu: "hellcreek",
        note: "Alamosaurus et Quetzalcoatlus vivaient plus au sud que T. rex." },
      { id: "gobi", nom: "Désert", titre: "Désert d'Asie", lieu: "gobi" },
      { id: "maastricht", nom: "Mer", titre: "Mer d'Europe", lieu: "maastricht" }] },
  { id: "pal", periode: "pal", nom: "Paléogène", carte: 50,
    ecosysteme: { image: "milieux/paleogene.webp", credit: "Uintatherium et premiers chevaux, Charles R. Knight, 1931, domaine public",
      climat: "Très chaud : des crocodiles et des palmiers vivent près du cercle polaire.",
      mer: "Les ancêtres des baleines, encore munis de pattes, commencent à vivre dans l'eau.",
      terre: "Des forêts denses presque partout. Les mammifères se diversifient et de grands oiseaux marchent au sol." },
    monde: "Le climat est très chaud. Les mammifères se diversifient et l'Inde entre en collision avec l'Asie.",
    gisements: ["bridger", "paris", "hitan"],
    vitrines: [
      { id: "pal", nom: "Forêt", titre: "Forêt d'Amérique du Nord", lieu: "bridger",
        note: "Coryphodon vivait quelques millions d'années avant Uintatherium. La fiche de Gastornis parle d'un gisement français : un proche parent vivait en Amérique." },
      { id: "hitan", nom: "Mer", titre: "Mer d'Égypte", lieu: "hitan",
        note: "Ces baleines ont vécu entre −41 et −34 Ma, donc 10 à 15 millions d'années après la carte affichée." }] },
  { id: "neo", periode: "neo", nom: "Néogène", carte: 20,
    ecosysteme: { image: "milieux/neogene.webp", credit: "Mammifères des plaines, Charles R. Knight, vers 1929, domaine public",
      climat: "Il se refroidit et devient plus sec. Une calotte de glace couvre l'Antarctique.",
      mer: "Les baleines et les dauphins se diversifient. Le mégalodon les chasse.",
      terre: "Les prairies gagnent du terrain, avec de grands troupeaux d'herbivores. La lignée humaine apparaît en Afrique, vers −7 Ma." },
    monde: "Les continents sont presque à leur place. Les prairies s'étendent. La lignée humaine apparaît en Afrique.",
    gisements: ["agate", "calvert", "djourab", "aramis", "hadar", "sterkfontein"],
    vitrines: [
      { id: "neo", nom: "Savane", titre: "Savane d'Amérique du Nord", lieu: "agate" },
      { id: "calvert", nom: "Mer", titre: "Mer d'Amérique du Nord", lieu: "calvert" },
      { id: "afrique", nom: "Lignée humaine", titre: "Afrique de la lignée humaine", lieu: "hadar",
        note: "Plus d'un million d'années séparent Ardi de Lucy : elles ne se sont jamais croisées." }] },
  { id: "qua", periode: "qua", nom: "Quaternaire", carte: 0.05,
    ecosysteme: { image: "milieux/quaternaire.webp", credit: "Mammouths laineux, Charles R. Knight, vers 1929, domaine public",
      climat: "Des périodes glaciaires et plus douces se succèdent. Il y a 50 000 ans, le climat est froid.",
      mer: "La mer est plusieurs dizaines de mètres plus basse. Les animaux marins sont presque tous ceux d'aujourd'hui.",
      terre: "Mammouths, bisons et lions des cavernes dans de grandes steppes. Plusieurs espèces humaines existent encore." },
    monde: "Des périodes glaciaires se succèdent. Le niveau des mers baisse quand les glaces s'étendent.",
    gisements: ["labrea", "floride", "iakoutie", "maurice"],
    vitrines: [
      { id: "qua", nom: "Prairie froide", titre: "Prairie glaciaire d'Amérique du Nord", lieu: "labrea",
        note: "On a trouvé les deux espèces de mammouths au même endroit, dans le Dakota du Sud." },
      { id: "floride", nom: "Floride", titre: "Plaine de Floride", lieu: "floride" },
      { id: "maurice", nom: "Île Maurice", titre: "Forêt de l'île Maurice", lieu: "maurice" }] },
  { id: "auj", periode: "qua", nom: "Aujourd'hui", carte: 0, final: true,
    monde: "Tous les fossiles du voyage, près de l'endroit où on les trouve aujourd'hui. Clique sur un point pour revoir ses fossiles. Et les plaques bougent toujours !",
    gisements: [] }
];

/* ---------- 3. Les gisements ----------
   « Et aujourd'hui ? » en fait un point chacun, avec l'image de sa première espèce. Les positions des points
   sont dans geo.js (GEO.sites, repère 1200 x 600). */
const GISEMENTS = {
  burgess: { nom: "Schistes de Burgess", pays: "Canada (Colombie-Britannique)", especes: ["anomalocaris", "pikaia", "hallucigenia", "opabinia"],
    milieu: "Une mer chaude, au pied d'une falaise sous-marine. Des coulées de boue ont enseveli les animaux d'un coup : même les parties molles sont conservées, ce qui est très rare." },
  wheeler: { nom: "Schistes de Wheeler", pays: "États-Unis (Utah)", especes: ["trilobite", "gogia"],
    milieu: "Le fond calme et vaseux d'une mer, dans des eaux assez profondes. On y trouve des trilobites par milliers, souvent entiers." },
  decorah: { nom: "Cratère de Decorah", pays: "États-Unis (Iowa)", especes: ["pentecopterus", "ceratiocaris", "iowagnathus"],
    milieu: "Un cratère creusé par une météorite, puis envahi par une eau de mer peu profonde et sans doute peu salée. Le calme du fond a protégé les restes." },
  baltique: { nom: "Calcaires de la Baltique", pays: "Suède et Estonie", especes: ["orthoceras", "asaphus", "echinosphaerites"],
    milieu: "Une mer peu profonde et assez froide, loin de l'équateur. Les coquilles se sont accumulées dans la boue calcaire. Cette roche sert aujourd'hui de pierre à bâtir." },
  alice: { nom: "Région d'Alice Springs", pays: "Australie", especes: ["arandaspis", "cyrtodonta"],
    milieu: "Le bord sableux d'une mer peu profonde qui traversait l'Australie. Le désert d'aujourd'hui était alors un rivage." },
  churchill: { nom: "Côte de la baie d'Hudson, Churchill", pays: "Canada (Manitoba)", especes: ["isotelus"],
    milieu: "Une mer peu profonde, près de l'équateur, au fond couvert d'une boue calcaire. Ces fossiles ont environ 450 millions d'années : ils sont plus récents que la carte affichée d'environ 20 millions d'années." },
  guizhou: { nom: "Guizhou", pays: "Chine", especes: ["fanjingshania", "qianodus", "ozarkodina"],
    milieu: "Une mer tropicale peu profonde. Les os y sont en miettes : il a fallu trier des milliers de fragments pour reconnaître un nouvel animal." },
  dudley: { nom: "Wren's Nest, Dudley", pays: "Angleterre", especes: ["calymene"],
    milieu: "Une mer peu profonde, avec des récifs de coraux et des lis de mer, parfois remuée par les tempêtes." },
  cleveland: { nom: "Schistes de Cleveland", pays: "États-Unis (Ohio)", especes: ["dunkleosteus", "cladoselache", "titanichthys"],
    milieu: "Une mer intérieure où vivaient de nombreux poissons. Le fond, sans dioxygène, éloignait les charognards : les carapaces se sont bien conservées." },
  ellesmere: { nom: "Île d'Ellesmere", pays: "Canada (Nunavut)", especes: ["tiktaalik", "laccognathus"],
    milieu: "Des rivières lentes et peu profondes, bordées de plantes, sous un climat chaud. L'île est aujourd'hui dans l'Arctique : le continent a voyagé !" },
  groenland_d: { nom: "Est du Groenland", pays: "Groenland", especes: ["ichthyostega", "acanthostega"],
    milieu: "Une plaine parcourue de rivières et de marécages, tout près de l'équateur. Difficile à croire en voyant les glaces actuelles." },
  zguilma: { nom: "Jbel Gara el Zguilma", pays: "Maroc", especes: ["erbenochile"],
    milieu: "Une mer peu profonde, sous le niveau des marées basses. Ces fossiles ont environ 395 millions d'années : ils sont plus anciens que la carte affichée d'environ 25 millions d'années." },
  filondouze: { nom: "Filon Douze, Tafilalt", pays: "Maroc", especes: ["erbenoceras"],
    milieu: "Une mer ouverte, au large des côtes. Ces fossiles ont environ 405 millions d'années : ils sont plus anciens que la carte affichée d'environ 35 millions d'années." },
  massifcentral: { nom: "Commentry et Montceau-les-Mines", pays: "France (Allier et Saône-et-Loire)", especes: ["meganeura", "arthropleura", "actinodon", "lepidodendron"],
    milieu: "Une forêt équatoriale humide, avec des fougères arborescentes et des prêles géantes, au pied d'une grande chaîne de montagnes. Les végétaux enfouis sont devenus du charbon." },
  shunner: { nom: "Great Shunner Fell", pays: "Angleterre (Yorkshire)", especes: ["paladin"],
    milieu: "Le fond d'une mer où se déposait du calcaire. Ces fossiles ont environ 325 millions d'années : ils sont plus anciens que la carte affichée d'environ 25 millions d'années." },
  bowland: { nom: "Région de Bowland", pays: "Angleterre (Lancashire)", especes: ["goniatites"],
    milieu: "Une mer dont le fond se couvrait d'une boue sombre, riche en restes d'êtres vivants. Ces fossiles ont environ 335 millions d'années : ils sont plus anciens que la carte affichée d'environ 35 millions d'années." },
  texas_p: { nom: "Couches rouges du Texas", pays: "États-Unis (Texas)", especes: ["dimetrodon", "eryops", "seymouria"],
    milieu: "Une plaine chaude avec des rivières et des mares qui s'asséchaient une partie de l'année. Le fer rouillé donne à la roche sa couleur rouge." },
  qinglong: { nom: "Qinglong, Guizhou", pays: "Chine", especes: ["pseudophillipsia"],
    milieu: "Une mer proche de la côte. Ces fossiles datent de la toute fin du Permien, vers −252 Ma : ils sont plus récents que la carte affichée d'environ 30 millions d'années." },
  baghuk: { nom: "Mont Baghuk", pays: "Iran", especes: ["paratirolites"],
    milieu: "Une mer assez profonde et bien oxygénée, au fond presque sans lumière. Il s'y déposait un calcaire rougeâtre. Ces fossiles datent de la toute fin du Permien, vers −252 Ma : ils sont plus récents que la carte affichée d'environ 30 millions d'années." },
  whitehill: { nom: "Formation de Whitehill", pays: "Afrique du Sud", especes: ["mesosaurus", "palaeoniscum", "notocaris"],
    milieu: "Une grande mer fermée et très salée, au milieu des terres. Au fond, l'eau manquait souvent de dioxygène. La même mer s'étendait jusqu'au Brésil." },
  irati: { nom: "Formation d'Irati", pays: "Brésil", especes: ["mesosaurus"],
    milieu: "La même mer fermée et très salée qu'en Afrique du Sud. Des microbes y ont construit des colonnes de calcaire de plus de 3 m de haut : des stromatolites." },
  karoo: { nom: "Bassin du Karoo", pays: "Afrique du Sud", especes: ["lystrosaurus", "proterosuchus"],
    milieu: "Une grande plaine aride, juste après la crise de la fin du Permien. Peu d'espèces ont survécu, mais Lystrosaurus y est partout. Ces fossiles sont plus anciens que la carte affichée d'environ 30 millions d'années." },
  ischigualasto: { nom: "Vallée d'Ischigualasto", pays: "Argentine", especes: ["eoraptor"],
    milieu: "Une plaine inondable avec des volcans actifs au loin. Les couches de cendres permettent de dater précisément ces roches. Ces fossiles sont plus anciens que la carte affichée d'environ 10 millions d'années." },
  trossingen: { nom: "Trossingen", pays: "Allemagne", especes: ["plateosaurus", "proganochelys"],
    milieu: "Une plaine semi-aride. De lourds animaux se seraient enlisés dans la boue : on y a trouvé des dizaines de squelettes." },
  jameson: { nom: "Terre de Jameson", pays: "Groenland", especes: ["haramiyida"],
    milieu: "Les rives d'un grand lac peu profond, au cœur de la Pangée, où vivaient de très petits animaux à poils." },
  gottwollshausen: { nom: "Gottwollshausen", pays: "Allemagne (Bade-Wurtemberg)", especes: ["ceratites"],
    milieu: "Une mer peu profonde et salée, qui recouvrait une grande partie de l'Allemagne. Ces fossiles sont plus anciens que la carte affichée d'environ 20 millions d'années." },
  bayreuth: { nom: "Bayreuth", pays: "Allemagne (Bavière)", especes: ["nothosaurus"],
    milieu: "Une mer chaude et peu profonde, qui recouvrait une grande partie de l'Allemagne. Ces fossiles sont plus anciens que la carte affichée d'environ 20 millions d'années." },
  morrison: { nom: "Formation de Morrison", pays: "États-Unis (Colorado, Utah, Wyoming)", especes: ["diplodocus", "brachiosaurus", "stegosaurus", "allosaurus"],
    milieu: "Une immense plaine avec une saison sèche, des rivières bordées de conifères et de fougères. Les herbivores géants y nourrissaient de grands carnivores." },
  lyme: { nom: "Lyme Regis", pays: "Angleterre", especes: ["ichtyosaure", "asteroceras", "plesiosaurus", "dimorphodon", "pentacrinites"],
    milieu: "Une mer chaude et peu profonde, riche en ammonites et en poissons. Ces fossiles sont plus anciens que la carte affichée (début du Jurassique)." },
  solnhofen: { nom: "Solnhofen", pays: "Allemagne (Bavière)", especes: ["archaeopteryx", "rhamphorhynchus", "compsognathus", "mesolimulus"],
    milieu: "Des lagunes calmes et très salées entre des îles et des récifs. La boue calcaire très fine a conservé jusqu'aux empreintes de plumes." },
  bernissart: { nom: "Mine de Bernissart", pays: "Belgique", especes: ["iguanodon", "bernissartia"],
    milieu: "Un lac bordé de marécages, de fougères et de conifères. En 1878, des mineurs ont découvert une trentaine de squelettes à plus de 300 m de profondeur. Ces fossiles sont plus anciens que la carte affichée d'environ 20 millions d'années." },
  bahariya: { nom: "Oasis de Bahariya", pays: "Égypte", especes: ["spinosaurus", "paralititan"],
    milieu: "Une côte chaude avec des chenaux et une végétation de type mangrove, pleine de très gros poissons. C'est aujourd'hui le Sahara." },
  kemkem: { nom: "Roches de Kem Kem", pays: "Maroc", especes: ["carcharodontosaurus"],
    milieu: "Une grande plaine traversée par des rivières, qui rejoignaient la mer par un delta. On y trouve de gros poissons, des crocodiles et beaucoup de grands carnivores. C'est aujourd'hui le bord du Sahara." },
  montsec: { nom: "Serra del Montsec", pays: "Espagne (Catalogne)", especes: ["montsechia"],
    milieu: "Un grand lac d'eau douce. Ce gisement est loin de Bernissart : il est montré ici parce qu'on y a trouvé l'une des plus anciennes plantes à fleurs. Ces fossiles sont plus anciens que la carte affichée d'environ 20 millions d'années." },
  rouen: { nom: "Rouen", pays: "France (Normandie)", especes: ["turrilites"],
    milieu: "Une mer qui recouvrait la Normandie. Au fond se déposait une boue blanche, devenue de la craie. Ces fossiles sont un peu plus récents que la carte affichée." },
  hellcreek: { nom: "Hell Creek", pays: "États-Unis (Montana)", especes: ["trex", "triceratops", "ankylosaurus", "metasequoia"],
    milieu: "Une plaine côtière chaude et humide, avec des forêts de plantes à fleurs. C'est l'un des derniers écosystèmes à dinosaures avant la crise. La carte affichée (−65 Ma) montre la Terre juste après cette crise." },
  dinopark: { nom: "Parc des dinosaures", pays: "Canada (Alberta)", especes: ["parasaurolophus", "centrosaurus", "gorgosaurus"],
    milieu: "Une plaine côtière au bord d'une mer qui coupait l'Amérique du Nord en deux. Plus de 40 espèces de dinosaures y ont été découvertes." },
  bigbend: { nom: "Big Bend", pays: "États-Unis (Texas)", especes: ["quetzalcoatlus", "alamosaurus"],
    milieu: "Une plaine avec des rivières et des lacs peu profonds, où les ptérosaures géants pouvaient chercher leur nourriture à pied." },
  maastricht: { nom: "Maastricht", pays: "Pays-Bas", especes: ["mosasaure", "hoploscaphites", "plioplatecarpus", "allopleuron"],
    milieu: "Une mer chaude et peu profonde couvrait une grande partie de l'Europe. Elle a laissé d'épaisses couches de craie." },
  gobi: { nom: "Désert de Gobi", pays: "Mongolie", especes: ["velociraptor", "protoceratops", "pinacosaurus"],
    milieu: "Déjà un désert, avec des dunes et quelques points d'eau. Des animaux ensevelis par le sable sont restés dans leur dernière position." },
  bridger: { nom: "Bassin de Bridger", pays: "États-Unis (Wyoming)", especes: ["uintatherium", "orohippus"],
    milieu: "Une forêt chaude et humide autour de grands lacs, avec des palmiers et des crocodiles. Le Wyoming actuel a des hivers glacials." },
  paris: { nom: "Bassin parisien", pays: "France (Meudon)", especes: ["gastornis", "coryphodon"],
    milieu: "Une basse plaine subtropicale, avec des rivières, des deltas et des eaux saumâtres. Une forêt suivait les cours d'eau, entourée d'une végétation plus sèche. Un arbre de la famille des légumineuses produisait de l'ambre. L'Europe était alors un archipel." },
  hitan: { nom: "Wadi al-Hitan, la vallée des baleines", pays: "Égypte", especes: ["basilosaurus", "dorudon"],
    milieu: "Une mer côtière chaude, avec des herbiers marins, des requins et des tortues. On y a trouvé des centaines de fossiles de baleines et de cousins des lamantins. C'est aujourd'hui un désert. Ces fossiles sont plus récents que la carte affichée d'environ 10 à 15 millions d'années." },
  agate: { nom: "Agate Fossil Beds", pays: "États-Unis (Nebraska)", especes: ["daeodon", "moropus", "menoceras", "parahippus", "oxydactylus"],
    milieu: "Une savane avec des points d'eau. Pendant une sécheresse, les animaux se sont rassemblés et sont morts autour des dernières mares." },
  calvert: { nom: "Falaises de Calvert", pays: "États-Unis (Maryland)", especes: ["megalodon", "squalodon"],
    milieu: "Une mer côtière chaude, riche en dauphins et en petites baleines : le garde-manger du mégalodon. On trouve ses dents dans le monde entier." },
  djourab: { nom: "Désert du Djourab", pays: "Tchad", especes: ["toumai"],
    milieu: "Le bord d'un très grand lac, avec des arbres, des prairies et des crocodiles. C'est aujourd'hui un désert de sable." },
  aramis: { nom: "Aramis, région de l'Afar", pays: "Éthiopie", especes: ["ardi", "kuseracolobus"],
    milieu: "Il y a 4,4 millions d'années : un bois frais et humide sur une plaine inondable, au bord d'une rivière. Des figuiers, des micocouliers et des palmiers y poussaient, avec de l'herbe entre les arbres. Certains chercheurs pensent que le paysage était plus ouvert. Ici, trois plaques s'écartent : la croûte s'enfonce, les sédiments s'accumulent et conservent les fossiles." },
  hadar: { nom: "Hadar, région de l'Afar", pays: "Éthiopie", especes: ["lucy", "deinotherium"],
    milieu: "Il y a 3,2 millions d'années : la rive d'un lac et une rivière, avec des roseaux, des herbes et des acacias dispersés. Il y faisait environ 6 °C de moins qu'aujourd'hui, et il pleuvait davantage. Ici, trois plaques s'écartent : la croûte s'enfonce, les sédiments s'accumulent et conservent les fossiles." },
  sterkfontein: { nom: "Grotte de Sterkfontein", pays: "Afrique du Sud", especes: ["littlefoot", "parapapio"],
    milieu: "Un paysage de prairies et de bois, percé de grottes calcaires. Little Foot serait tombé dans l'une d'elles." },
  labrea: { nom: "Rancho La Brea", pays: "États-Unis (Los Angeles)", especes: ["smilodon", "aenocyon", "columbi"],
    milieu: "Des mares de bitume collant. Un herbivore s'y englue, ses cris attirent les carnivores, qui se retrouvent piégés à leur tour." },
  floride: { nom: "Rivière Santa Fe", pays: "États-Unis (Floride)", especes: ["titanis", "glyptotherium", "nannippus"],
    milieu: "Des os déplacés puis déposés dans le lit d'une rivière. On ne sait pas à quoi ressemblait le paysage : aucune plante n'y est signalée. Quand l'isthme de Panama relie les deux Amériques, les animaux passent d'un continent à l'autre. Ces fossiles ont entre 2,6 et 2,3 millions d'années : ils sont bien plus anciens que la carte affichée." },
  iakoutie: { nom: "Iakoutie", pays: "Russie (Sibérie)", especes: ["mammouth"],
    milieu: "La « steppe à mammouths » : une immense prairie froide et sèche. Le sol gelé a conservé des corps entiers, avec la peau et les poils." },
  maurice: { nom: "Mare aux Songes", pays: "Île Maurice", especes: ["dodo", "cylindraspis"],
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
  trilobite: { nom: "Elrathia", sci: "Elrathia kingii", age: "≈ −507 Ma", taille: "3 à 10 cm de long", max: .1, sens: "long", cf: "John Alan Elson, CC BY-SA 4.0", cr: "Qohelet12, CC BY-SA 4.0",
    txt: "Un arthropode, comme les crabes et les insectes. Son corps est divisé en trois lobes. Les trilobites ont vécu environ 270 millions d'années avant de disparaître à la fin du Permien. À ne pas confondre avec la limule, vivante aujourd'hui." },
  gogia: { nom: "Gogia", sci: "Gogia spiralis", age: "≈ −507 Ma", taille: "corps et tige : ≈ 3 cm ; bras : ≈ 5 cm", max: .08, sens: "haut", cf: "Stickpen, domaine public", cr: "Damien Campagnaud, couleurs supposées",
    txt: "Un cousin des étoiles de mer et des oursins, fixé au fond par une petite tige. Son corps en forme de vase était couvert de petites plaques. Ses bras enroulés en spirale lui ont donné son nom." },
  orthoceras: { nom: "Orthoceras", sci: "Orthoceras", age: "−470 à −458 Ma", taille: "taille estimée : au moins 12 cm de long", max: .12, sens: "long", cf: "OrthocerasSB, CC BY-SA 4.0", cr: "Nobu Tamura, CC BY 3.0",
    txt: "Un cousin des nautiles et des calmars, à la coquille droite. Elle était divisée en loges remplies de gaz, qui l'aidaient à flotter." },
  asaphus: { nom: "Asaphus", sci: "Asaphus expansus", age: "−470 à −458 Ma", taille: "≈ 5,5 à 8,5 cm de long", max: .085, sens: "long", cf: "Tomleetaiwan, domaine public", cr: "Damien Campagnaud, couleurs supposées",
    txt: "Un trilobite de la mer Baltique, au corps large et lisse. Ses yeux dépassaient du dessus de sa tête. Il sert aux géologues à reconnaître l'âge des roches." },
  echinosphaerites: { nom: "Echinosphaerites", sci: "Echinosphaerites aurantium", age: "−470 à −458 Ma", taille: "1,6 à 4,6 cm de diamètre", max: .046, sens: "long", cf: "Wilson44691, domaine public", cr: "Damien Campagnaud, couleurs supposées",
    txt: "Une boule couverte de petites plaques, cousine des oursins et des étoiles de mer. Elle vivait posée au fond de la mer. Des petits bras entouraient sa bouche, tout en haut." },
  arandaspis: { nom: "Arandaspis", sci: "Arandaspis prionotolepis", age: "−469 à −458 Ma", taille: "12 à 14 cm de long", max: .14, sens: "long", cf: "Michal Maňas, domaine public", cr: "Nobu Tamura, CC BY-SA 3.0",
    txt: "L'un des plus anciens vertébrés connus. Il n'avait ni mâchoires ni nageoires sur les côtés, mais une carapace de plaques osseuses protégeait sa tête." },
  cyrtodonta: { nom: "Cyrtodonta", sci: "Cyrtodonta carberryi", age: "−469 à −458 Ma", taille: "≈ 4,2 cm de long", max: .042, sens: "long", cf: "une espèce voisine d'Estonie : Tõnis Saadre, CC BY-SA 4.0", cr: "Damien Campagnaud, couleurs supposées",
    txt: "Un coquillage à deux valves bombées, comme les palourdes. Il vivait sans doute enfoui dans le sable. On ne le connaît que dans cette région d'Australie." },
  pentecopterus: { nom: "Pentecopterus", sci: "Pentecopterus decorahensis", age: "≈ −467 Ma", taille: "jusqu'à 1,7 m de long", max: 1.7, sens: "long", cr: "Patrick Lynch, CC0",
    txt: "L'un des plus anciens « scorpions de mer » connus, aussi long qu'un humain est grand. Ce prédateur porte le nom d'un navire de guerre grec." },
  ceratiocaris: { nom: "Ceratiocaris", sci: "Ceratiocaris winneshiekensis", age: "≈ −467 Ma", taille: "bouclier de 2,5 mm à 1 cm de long", max: .01, sens: "long", cf: "D. Briggs, H. Liu, R. McKay et B. Witzke, CC BY 3.0", cr: "genre Ceratiocaris : Fossiladder13, CC BY-SA 4.0",
    txt: "Un petit crustacé, protégé par une carapace en deux parties. Au bout de son corps, trois pointes forment sa queue. C'est l'arthropode le plus fréquent de ce gisement." },
  iowagnathus: { nom: "Iowagnathus", sci: "Iowagnathus grandis", age: "≈ −467 Ma", taille: "plus de 50 cm de long (estimation)", max: .5, sens: "long", cf: "D. Briggs, H. Liu, R. McKay et B. Witzke, CC BY 3.0",
    txt: "Un conodonte géant : un animal sans mâchoires, au corps allongé. On ne connaît de lui que les petites pièces pointues de sa bouche. Son corps en forme d'anguille est reconstitué d'après des cousins mieux conservés." },
  isotelus: { nom: "Isotelus", sci: "Isotelus rex", age: "−451 à −445 Ma", taille: "jusqu'à 72 cm de long", max: .72, sens: "long", cf: "Chris Woodrich, CC BY-SA 4.0", cr: "Isotelus maximus, une espèce voisine : Prehistorica CM, CC BY 4.0",
    txt: "Le plus grand trilobite complet connu. Sa tête et sa queue sont larges et lisses. Il vivait sans doute à moitié enfoui dans le fond marin." },
  fanjingshania: { nom: "Fanjingshania", sci: "Fanjingshania renovata", age: "≈ −439 Ma", taille: "taille estimée : 10 à 15 cm de long", max: .15, sens: "long", cf: "Plamsome, CC BY-SA 4.0", sansR: true,
    txt: "L'un des plus anciens vertébrés à mâchoires connus, décrit en 2022. Il ressemblait à un petit requin épineux. Avec une mâchoire, on peut saisir et découper : une vraie révolution." },
  qianodus: { nom: "Qianodus", sci: "Qianodus duplicis", age: "≈ −439 Ma", taille: "taille estimée : 10 à 15 cm de long", max: .15, sens: "long", cf: "spirale de dents : Plamsome, CC BY-SA 4.0", cr: "Apokryltaros, CC BY-SA 4.0",
    txt: "On ne connaît de ce poisson que de minuscules dents rangées en spirale. Ces dents de 2,5 mm sont parmi les plus anciennes connues. On ne sait pas à quoi ressemblait son corps : celui du modèle 3D est supposé." },
  ozarkodina: { nom: "Ozarkodina", sci: "Ozarkodina guizhouensis", age: "≈ −439 Ma", taille: "taille estimée : 4 à 5 cm de long", max: .05, sens: "long",
    txt: "Un conodonte : un petit animal sans mâchoires. On ne connaît de lui que de minuscules pièces dures. Ces pièces aident les géologues à dater les roches. Son corps est supposé, d'après des conodontes voisins mieux conservés." },
  calymene: { nom: "Calymène", sci: "Calymene blumenbachii", age: "−431 à −427 Ma", taille: "souvent 2 à 5 cm de long", max: .05, sens: "long", cf: "James St. John, CC BY 2.0", sansR: true,
    txt: "Ce trilobite pouvait s'enrouler en boule, un peu comme un cloporte. Les carriers anglais en trouvaient tant qu'il figure sur les armoiries de la ville de Dudley." },
  dunkleosteus: { nom: "Dunkleosteus", sci: "Dunkleosteus terrelli", age: "≈ −360 Ma", taille: "≈ 3,4 m de long", max: 3.4, sens: "long", cf: "Tim Evanson, CC BY-SA 2.0", cr: "Russell K. Engelman, CC BY 4.0",
    txt: "Un poisson cuirassé. À la place des dents, des lames d'os tranchantes. On lui donnait autrefois jusqu'à 8 m ou plus ; une étude de 2023 a fortement réduit sa taille." },
  cladoselache: { nom: "Cladoselache", sci: "Cladoselache", age: "≈ −360 Ma", taille: "jusqu'à 2 m de long", max: 2, sens: "long", cf: "Cladoselache fyleri, Ohio : James St. John, CC BY 2.0", cr: "Cladoselache fyleri : EvolutionIncarnate, CC BY-SA 4.0",
    txt: "Un cousin ancien des requins, au corps fuselé et aux grands yeux. Des restes de poissons retrouvés dans son ventre montrent ce qu'il mangeait." },
  titanichthys: { nom: "Titanichthys", sci: "Titanichthys", age: "≈ −360 Ma", taille: "environ 4 à 7 m de long (estimations discutées)", max: 7, sens: "long", cf: "Titanichthys agassizi, Maroc (image recadrée) : CryolophosaurusEllioti, CC BY 4.0", cr: "Titanichthys clarkii : PlacodermReconstructions, CC BY-SA 4.0",
    txt: "Un grand poisson cuirassé, aux mâchoires longues et fines. Il filtrait sans doute de petites proies, un peu comme le requin pèlerin aujourd'hui." },
  erbenochile: { nom: "Erbenochile", sci: "Erbenochile erbeni", age: "−400 à −393 Ma", taille: "taille estimée : ≈ 4 cm de long", max: .04, sens: "long", cf: "Daderot, CC0", sansR: true,
    txt: "Un trilobite aux yeux dressés comme des tours, qui voyaient tout autour de lui. Une petite visière les protégeait de la lumière venant d'en haut." },
  erbenoceras: { nom: "Erbenoceras", sci: "Erbenoceras advolvens", age: "−410 à −400 Ma", taille: "jusqu'à ≈ 16 cm de diamètre", max: .156, sens: "long", cf: "ammonite du Maroc du même âge, espèce non précisée : Steve Jurvetson, CC BY 2.0", cr: "Damien Campagnaud, couleurs supposées",
    txt: "L'une des plus anciennes du grand groupe des ammonites. Les tours de sa coquille ne se touchent pas : elle cassait plus facilement que les coquilles bien enroulées apparues ensuite." },
  tiktaalik: { nom: "Tiktaalik", sci: "Tiktaalik roseae", age: "≈ −375 Ma", taille: "1,25 à 2,75 m de long", max: 2.75, sens: "long", cf: "Eduard Solà, CC BY-SA 3.0", cr: "Zina Deretsky (NSF), domaine public",
    txt: "Un poisson avec un cou et des nageoires assez solides pour prendre appui au fond. Les chercheurs l'ont trouvé en 2004 en cherchant exprès dans des roches du bon âge et du bon milieu." },
  laccognathus: { nom: "Laccognathus", sci: "Laccognathus embryi", age: "≈ −375 Ma", taille: "≈ 1,8 m de long", max: 1.8, sens: "long", cf: "une espèce voisine de Lettonie : Musée suédois d'histoire naturelle, CC BY 4.0", cr: "Damien Campagnaud, couleurs supposées",
    txt: "Un grand poisson à nageoires charnues et à tête très large. Il guettait ses proies au fond de l'eau." },
  ichthyostega: { nom: "Ichthyostega", sci: "Ichthyostega", age: "−365 à −360 Ma", taille: "≈ 1,5 m de long", max: 1.5, sens: "long", cf: "OlegTarabanov, CC BY-SA 3.0", cr: "DBCLS, CC BY 4.0",
    txt: "L'un des premiers vertébrés à quatre pattes, avec sept doigts aux pattes arrière. Il gardait une nageoire sur la queue et passait encore beaucoup de temps dans l'eau." },
  acanthostega: { nom: "Acanthostega", sci: "Acanthostega gunnari", age: "−365 à −360 Ma", taille: "≈ 60 cm de long", max: .6, sens: "long", cf: "Neil Pezzoni, CC BY-SA 4.0", cr: "Damien Campagnaud, couleurs supposées",
    txt: "Un cousin d'Ichthyostega, qui avait huit doigts à chaque main. Ses pattes lui servaient surtout dans l'eau : elles ne pouvaient pas le porter sur la terre ferme." },
  meganeura: { nom: "Meganeura", sci: "Meganeura monyi", age: "≈ −300 Ma", taille: "65 à 75 cm d'envergure", max: .75, sens: "env", cf: "G. Doitteau et S. Daillie, CC BY 4.0", cr: "Qohelet12, CC BY-SA 4.0",
    txt: "Un cousin géant des libellules, aussi large qu'un pigeon ailes ouvertes. L'air était plus riche en dioxygène qu'aujourd'hui, ce qui pourrait expliquer en partie sa taille." },
  arthropleura: { nom: "Arthropleura", sci: "Arthropleura", age: "−344 à −292 Ma", taille: "≈ 2 à 2,6 m de long", max: 2.6, sens: "long", cr: "Prehistorica CM, CC BY 4.0",
    txt: "Le plus grand arthropode terrestre connu, cousin des mille-pattes. Sa tête est restée un mystère jusqu'en 2024 : elle a été décrite grâce à des fossiles de Montceau-les-Mines." },
  actinodon: { nom: "Actinodon", sci: "Actinodon frossardi", age: "vers −300 à −290 Ma", taille: "au moins 80 cm de long", max: .8, sens: "long", cf: "Ghedoghedo, CC BY-SA 3.0", cr: "Dmitry Bogdanov, CC BY-SA 3.0",
    txt: "Un animal à quatre pattes, proche des amphibiens. À Montceau-les-Mines, on n'a trouvé que des fragments, attribués avec réserve. Son fossile le plus connu vient du bassin d'Autun, au début du Permien." },
  lepidodendron: { nom: "Lépidodendron", sci: "Lepidodendron", age: "Carbonifère", taille: "jusqu'à 30 à 40 m de haut", max: 40, sens: "haut", cf: "cicatrices des feuilles : C. Pott et L. Schöllmann, CC BY 4.0", cr: "Tim Bertelink, CC BY-SA 4.0",
    txt: "Un arbre géant, cousin des petits lycopodes actuels. Il se reproduisait par des spores et son tronc était couvert de cicatrices en losange laissées par les feuilles. Ses fossiles viennent surtout des mines de charbon du Nord de la France : à Montceau-les-Mines, on a trouvé des plantes de son groupe." },
  paladin: { nom: "Paladin", sci: "Paladin eichwaldi shunnerensis", age: "−327 à −324 Ma", taille: "taille estimée : ≈ 3 cm de long", max: .03, sens: "long", cf: "Paladin bedici, une espèce voisine : Ghedo, CC BY-SA 4.0", cr: "Paladin morrowensis, une espèce voisine : Apokryltaros, CC BY-SA 4.0",
    txt: "Un petit trilobite qui vivait sur le fond de la mer. Il appartient aux proétidés : autant qu'on le sache, c'est le seul groupe de trilobites à avoir survécu aux crises de la fin du Dévonien." },
  goniatites: { nom: "Goniatites", sci: "Goniatites crenistria", age: "−340 à −330 Ma", taille: "jusqu'à 7 cm de diamètre", max: .07, sens: "long", cf: "Ghedo, CC BY-SA 4.0", cr: "Damien Campagnaud, couleurs supposées",
    txt: "Une ammonite ancienne, enroulée si serré qu'elle ressemble à une boule. Sa coquille est divisée en loges : sur certains fossiles, le bord des cloisons dessine une ligne en zigzag." },
  dimetrodon: { nom: "Dimetrodon", sci: "Dimetrodon", age: "−294 à −271 Ma", taille: "1,7 à 4,6 m de long", max: 4.6, sens: "long", cf: "Ninjatacoshell, CC BY-SA 3.0", cr: "DiBgd, CC BY 2.5",
    txt: "Ce n'est pas un dinosaure ! Il a disparu des dizaines de millions d'années avant eux, et il est plus proche des mammifères. Le rôle de sa voile est encore discuté." },
  eryops: { nom: "Eryops", sci: "Eryops megacephalus", age: "≈ −293 Ma", taille: "1,5 à 2 m de long", max: 2, sens: "long", cf: "Jonathan Chen, CC BY-SA 4.0", cr: "Dmitry Bogdanov, CC BY-SA 3.0",
    txt: "Un cousin éloigné des amphibiens actuels, avec une tête énorme. Il guettait sans doute ses proies dans l'eau ou sur la rive." },
  seymouria: { nom: "Seymouria", sci: "Seymouria", age: "−293 à −274 Ma", taille: "≈ 60 cm de long au maximum", max: .6, sens: "long", cf: "James St. John, CC BY 2.0", cr: "Dmitry Bogdanov, CC BY 3.0",
    txt: "Un petit vertébré bien adapté à la terre ferme. On le trouve aux États-Unis et aussi en Allemagne : à l'époque, on pouvait aller de l'un à l'autre à pied." },
  pseudophillipsia: { nom: "Pseudophillipsia", sci: "Pseudophillipsia qinglongensis", age: "−254 à −252 Ma", taille: "taille estimée : ≈ 3 cm de long", max: .03, sens: "long", cf: "Pseudophillipsia artiensis, une espèce voisine : Jonathan Chen, CC BY-SA 4.0", sansR: true,
    txt: "Un des tout derniers trilobites. Son groupe disparaît à la fin du Permien, lors de la plus grande extinction connue." },
  paratirolites: { nom: "Paratirolites", sci: "Paratirolites kittli", age: "−254 à −252 Ma", taille: "≈ 13 cm de diamètre", max: .13, sens: "long", cf: "Korn et ses collègues, CC BY 4.0 (image recadrée)", cr: "Damien Campagnaud, couleurs supposées",
    txt: "Elle vivait juste avant la plus grande extinction connue. Quelques groupes d'ammonites y ont survécu : au Trias, leurs descendants sont vite redevenus nombreux et variés." },
  mesosaurus: { nom: "Mesosaurus", sci: "Mesosaurus tenuidens", age: "≈ −278 Ma", taille: "70 à 90 cm de long", max: .9, sens: "long", cf: "Ghedo, CC BY-SA 4.0", cr: "Damien Campagnaud, couleurs supposées",
    txt: "Un petit reptile qui nageait avec sa longue queue et ses pattes palmées. On le trouve au Brésil et en Afrique du Sud, mais il ne pouvait pas traverser un océan. C'est un indice de la dérive des continents." },
  palaeoniscum: { nom: "Palaeoniscum", sci: "Palaeoniscum capensis", age: "≈ −278 Ma", taille: "≈ 30 cm de long", max: .3, sens: "long", cf: "une espèce voisine d'Allemagne : H. Zell, CC BY-SA 3.0", cr: "Damien Campagnaud, couleurs supposées",
    txt: "Un poisson couvert d'écailles épaisses et brillantes. Ses fossiles viennent des mêmes roches d'Afrique du Sud que Mesosaurus. On ne sait pas s'ils nageaient au même endroit." },
  notocaris: { nom: "Notocaris", sci: "Notocaris tapscotti", age: "≈ −278 Ma", taille: "taille estimée : 1 à 2 cm de long", max: .02, sens: "long", cf: "un crustacé voisin, Mamayocaris : Ta-tea-two-te-to, CC BY 4.0", cr: "Damien Campagnaud, couleurs supposées",
    txt: "Un petit crustacé qui ressemble à une crevette. Mesosaurus mangeait des crustacés de ce groupe." },
  lystrosaurus: { nom: "Lystrosaurus", sci: "Lystrosaurus", age: "−251 à −249 Ma", taille: "50 cm à 1 m de long selon les espèces", max: 1, sens: "long", cf: "Ghedoghedo, CC BY-SA 3.0", cr: "Dmitry Bogdanov, CC BY-SA 3.0",
    txt: "Un herbivore à deux défenses, survivant de la crise de la fin du Permien. Il ne pouvait pas traverser un océan ; pourtant on le trouve en Afrique, en Inde et en Antarctique. Un argument fort pour la Pangée." },
  proterosuchus: { nom: "Proterosuchus", sci: "Proterosuchus fergusi", age: "≈ −251 Ma", taille: "jusqu'à 3,5 m de long", max: 3.5, sens: "long", cf: "Foth et al., CC BY-SA 4.0", cr: "Damien Campagnaud, couleurs supposées",
    txt: "Un grand prédateur au museau recourbé vers le bas. Il chassait peut-être des Lystrosaurus." },
  eoraptor: { nom: "Eoraptor", sci: "Eoraptor lunensis", age: "−231 à −228 Ma", taille: "1,2 à 1,3 m de long", max: 1.3, sens: "long", cf: "Kumiko, CC BY-SA 2.0",
    txt: "L'un des plus anciens dinosaures connus, pas plus lourd qu'un chien de taille moyenne. Ses dents de plusieurs formes font penser à un omnivore." },
  plateosaurus: { nom: "Plateosaurus", sci: "Plateosaurus trossingensis", age: "−214 à −204 Ma", taille: "4,8 à 10 m de long", max: 10, sens: "long", cf: "FunkMonk, CC BY-SA 3.0", cr: "L. Walters, P. Senter, J. H. Robins, CC BY 2.5",
    txt: "Un des premiers grands dinosaures herbivores. Il marchait sur deux pattes et utilisait son long cou pour atteindre les feuilles." },
  proganochelys: { nom: "Proganochelys", sci: "Proganochelys quenstedtii", age: "−214 à −204 Ma", taille: "≈ 1 m de long", max: 1, sens: "long", cf: "Jonathan Chen, CC BY-SA 4.0", cr: "Damien Campagnaud, couleurs supposées",
    txt: "L'une des plus anciennes tortues à carapace complète. Sa bouche formait un bec et ses mâchoires n'avaient pas de dents. Sa queue, couverte de piquants, se terminait par une massue." },
  nothosaurus: { nom: "Nothosaurus", sci: "Nothosaurus mirabilis", age: "≈ −240 Ma", taille: "≈ 3 m de long", max: 3.2, sens: "long", cf: "une espèce voisine, Nothosaurus raabi : FunkMonk, CC BY-SA 3.0", cr: "Damien Campagnaud, couleurs supposées",
    txt: "Un reptile marin qui attrapait des poissons avec ses longues dents croisées. Ce n'est pas un dinosaure. Il respirait de l'air, comme tous les reptiles : il devait donc remonter à la surface." },
  ceratites: { nom: "Ceratites", sci: "Ceratites nodosus", age: "−241 à −237 Ma", taille: "≈ 13 à 17 cm de diamètre", max: .17, sens: "long", cf: "Didier Descouens, CC BY-SA 4.0", cr: "Damien Campagnaud, couleurs supposées",
    txt: "Une ammonite aux grosses côtes terminées par des bosses. Sur les fossiles, le bord des cloisons dessine des vagues aux creux dentelés, plus découpées que chez Goniatites." },
  haramiyida: { nom: "Haramiyidé", sci: "Haramiyida, cousins des premiers mammifères", age: "≈ −210 Ma", taille: "taille estimée : 50 à 70 g, avec une mâchoire de 2,8 cm", max: null, cf: "Jonathan Chen, CC BY-SA 4.0", cr: "Zhe-Xi Luo, ill. April Neander, CC BY 4.0",
    txt: "De tout petits animaux, proches de l'origine des mammifères. Pendant que les dinosaures grandissaient, ils vivaient discrètement, sans doute la nuit." },
  diplodocus: { nom: "Diplodocus", sci: "Diplodocus carnegii", age: "−152 à −149 Ma", taille: "24 à 26 m de long", max: 26, sens: "long", regime: "herbivore", cf: "ScottRobertAnselmo, CC BY-SA 3.0", cr: "Fred Wierum, CC BY-SA 4.0",
    txt: "Un herbivore plus long que deux autobus. Son moulage est exposé à Paris, au Muséum national d'Histoire naturelle, depuis 1908." },
  brachiosaurus: { nom: "Brachiosaurus", sci: "Brachiosaurus altithorax", age: "−155,6 à −145,5 Ma", taille: "18 à 22 m de long", max: 22, sens: "long", regime: "herbivore", cf: "AStrangerintheAlps, CC BY-SA 3.0", cr: "Nobu Tamura, CC BY-SA 4.0",
    txt: "Ses pattes avant étaient plus longues que ses pattes arrière. Il broutait le haut des arbres, là où les autres herbivores n'arrivaient pas." },
  stegosaurus: { nom: "Stegosaurus", sci: "Stegosaurus stenops", age: "−155 à −145 Ma", taille: "≈ 6,5 m de long, jusqu'à 9 m pour les plus grands", max: 9, sens: "long", regime: "herbivore", cf: "Evolutionnumber9, CC BY-SA 4.0", cr: "Fred Wierum, CC BY-SA 4.0",
    txt: "De grandes plaques sur le dos et quatre pics au bout de la queue. Il broutait les plantes basses. Il s'est écoulé plus de temps entre lui et T. rex qu'entre T. rex et nous !" },
  allosaurus: { nom: "Allosaurus", sci: "Allosaurus fragilis", age: "−155 à −143 Ma", taille: "7,5 à 8 m de long", max: 8, sens: "long", regime: "carnivore", cf: "ScottRobertAnselmo, CC BY-SA 3.0", cr: "Fred Wierum, CC BY-SA 4.0",
    txt: "Le grand prédateur de cette plaine. Un de ses os porte un trou qui correspond au pic de queue d'un Stegosaurus : la trace d'un combat." },
  ichtyosaure: { nom: "Ichtyosaure", sci: "Ichthyosaurus communis", age: "−201 à −184 Ma", taille: "jusqu'à 2 m de long", max: 2, sens: "long", regime: "carnivore", cf: "Gary Todd, CC0", cr: "Nobu Tamura, CC BY 3.0",
    txt: "Un reptile marin, pas un dinosaure. Il ressemble à un dauphin parce qu'il vivait de la même façon. À Lyme Regis, Mary Anning a découvert plusieurs de ces animaux au XIXe siècle." },
  asteroceras: { nom: "Asteroceras", sci: "Asteroceras obtusum", age: "−199 à −193 Ma", taille: "taille estimée : ≈ 10 cm de diamètre", max: .1, sens: "long", cf: "Amgueddfa Cymru – Museum Wales, CC BY-SA 4.0", cr: "Nobu Tamura, CC BY 3.0",
    txt: "Une ammonite à fortes côtes, avec une crête au bord de la coquille. L'animal n'occupait que la dernière loge : les autres, remplies de gaz, l'aidaient à flotter." },
  plesiosaurus: { nom: "Plésiosaure", sci: "Plesiosaurus dolichodeirus", age: "−201 à −184 Ma", taille: "2,9 à 3,5 m de long", max: 3.5, sens: "long", cf: "the paleobear, CC BY 2.0", cr: "Damien Campagnaud, couleurs supposées",
    txt: "Un reptile marin, pas un dinosaure. Il avait un long cou, une petite tête et quatre grandes nageoires. Mary Anning a découvert des fossiles de plésiosaures à Lyme Regis." },
  dimorphodon: { nom: "Dimorphodon", sci: "Dimorphodon macronyx", age: "−201 à −184 Ma", taille: "≈ 1,45 m d'envergure", max: 1.45, sens: "env", cf: "Tim Evanson, CC BY-SA 2.0", cr: "Damien Campagnaud, couleurs supposées",
    txt: "Un ptérosaure à grosse tête et à longue queue, qui volait au bord de cette mer. Il avait deux sortes de dents : de longs crocs à l'avant et beaucoup de petites dents derrière." },
  pentacrinites: { nom: "Lys de mer", sci: "Pentacrinites fossilis", age: "−199 à −193 Ma", taille: "taille estimée : bras de ≈ 15 cm de long", max: .36, sens: "haut", cf: "Ghedo, CC BY-SA 4.0", cr: "Damien Campagnaud, couleurs supposées",
    txt: "Il ressemble à une plante, mais c'est un animal, cousin des étoiles de mer et des oursins. Accroché à un tronc flottant, la tête en bas, il attrapait de minuscules êtres vivants avec ses bras très ramifiés." },
  archaeopteryx: { nom: "Archaeopteryx", sci: "Archaeopteryx lithographica", age: "≈ −150 Ma", taille: "≈ 50 cm de long au maximum", max: .5, sens: "long", regime: "carnivore", cf: "H. Raab, CC BY-SA 3.0", cr: "Durbed, CC BY-SA 3.0",
    txt: "Des plumes comme un oiseau, mais des dents, des griffes et une longue queue osseuse. Il montre la parenté entre les oiseaux et les autres dinosaures." },
  rhamphorhynchus: { nom: "Ptérosaure", sci: "Rhamphorhynchus muensteri", age: "≈ −150 Ma", taille: "jusqu'à 1,8 m d'envergure", max: 1.8, sens: "env", regime: "carnivore", cf: "M0tty, CC BY-SA 3.0", cr: "ДиБгд, domaine public",
    txt: "Un reptile volant, ni oiseau ni dinosaure. Ses dents pointées vers l'avant retenaient les poissons." },
  compsognathus: { nom: "Compsognathus", sci: "Compsognathus longipes", age: "≈ −150 Ma", taille: "≈ 90 cm de long (un jeune), jusqu'à 1,25 m", max: .9, sens: "long", cf: "MatthiasKabel, CC BY 2.5", cr: "Damien Campagnaud, couleurs supposées",
    txt: "Un petit dinosaure carnivore, qui courait sur ses deux pattes arrière. Sa longue queue l'aidait à garder l'équilibre. Dans le ventre d'un fossile, on a retrouvé un lézard." },
  mesolimulus: { nom: "Mesolimulus", sci: "Mesolimulus walchi", age: "≈ −150 Ma", taille: "10 à 22 cm de long", max: .22, sens: "long", cf: "Raimond Spekking, CC BY-SA 4.0", cr: "Damien Campagnaud, couleurs supposées",
    txt: "Une limule, cousine de celles qui vivent encore aujourd'hui. Dans la boue de la lagune, on a retrouvé ses traces de pas avec l'animal mort au bout." },
  iguanodon: { nom: "Iguanodon", sci: "Iguanodon bernissartensis", age: "≈ −125 Ma", taille: "9 à 11 m de long", max: 11, sens: "long", cf: "Aimé Rutot, domaine public", cr: "Davide Bonadonna, CC BY 4.0",
    txt: "Un grand herbivore avec un pouce en forme de pointe. Au début, on avait placé cette pointe sur son nez, comme une corne !" },
  bernissartia: { nom: "Bernissartia", sci: "Bernissartia fagesii", age: "≈ −125 Ma", taille: "≈ 60 cm de long", max: .6, sens: "long", cf: "Ghedoghedo, CC BY-SA 4.0", cr: "Damien Campagnaud, couleurs supposées",
    txt: "Un des plus petits cousins des crocodiles. Ses dents pointues, à l'avant, attrapaient les poissons. Celles du fond, larges et arrondies, pouvaient écraser des coquillages. Il vivait sans doute entre l'eau et la terre." },
  montsechia: { nom: "Montsechia", sci: "Montsechia vidalii", age: "≈ −125 Ma", taille: "taille estimée : rameaux de moins de 15 cm de long", max: .15, sens: "long", cf: "Luis Fernández García, CC BY-SA 4.0", sansR: true,
    txt: "Une des plus anciennes plantes à fleurs connues. Elle vivait entièrement sous l'eau d'un lac et ses fleurs n'avaient pas de pétales. Elle vient d'Espagne : à Bernissart, on n'a trouvé que du pollen de plantes à fleurs." },
  turrilites: { nom: "Turrilites", sci: "Turrilites costatus", age: "−100 à −94 Ma", taille: "taille estimée : ≈ 11 cm de haut", max: .11, sens: "haut", cf: "Hectonichus, CC BY-SA 3.0", cr: "Damien Campagnaud, couleurs supposées",
    txt: "Une ammonite enroulée en tour, comme un escargot pointu. La spirale plate n'est donc pas la seule forme possible : celle-ci rappelle que le groupe a pris des allures très variées." },
  spinosaurus: { nom: "Spinosaurus", sci: "Spinosaurus aegyptiacus", age: "−100 à −94 Ma", taille: "≈ 14 m de long", max: 14, sens: "long", cf: "3blindMies, CC BY-SA 4.0", cr: "Connor Ashbridge, CC BY 4.0",
    txt: "L'un des plus longs dinosaures carnivores, avec un museau de crocodile adapté à la pêche. Les premiers fossiles ont été détruits à Munich en 1944, pendant la guerre." },
  paralititan: { nom: "Paralititan", sci: "Paralititan stromeri", age: "−100 à −94 Ma", taille: "≈ 26 m de long (estimation)", max: 26, sens: "long", cr: "Damien Campagnaud, couleurs supposées",
    txt: "Un sauropode géant dont on ne connaît qu'une petite partie du squelette. Son os du bras mesure à lui seul 1,69 m. Sa tête et son cou sont dessinés d'après d'autres sauropodes." },
  carcharodontosaurus: { nom: "Carcharodontosaurus", sci: "Carcharodontosaurus saharicus", age: "−100 à −94 Ma", taille: "≈ 12,5 m de long", max: 12.5, sens: "long", cf: "Matthew Deery, CC BY 2.0", cr: "Damien Campagnaud, couleurs supposées",
    txt: "Un grand carnivore avec un crâne d'environ 1,6 m et des dents tranchantes comme celles d'un requin. Il vivait dans la même région que le spinosaure." },
  trex: { nom: "Tyrannosaurus rex", sci: "Tyrannosaurus rex", age: "−69 à −66 Ma", taille: "≈ 12,5 m de long", max: 12.5, sens: "long", cf: "Evolutionnumber9, CC BY-SA 4.0", cr: "Matt Martyniuk, CC BY-SA 3.0",
    txt: "Sa morsure est l'une des plus puissantes connues chez un animal terrestre : elle broyait les os. Il fait partie des derniers dinosaures non aviens." },
  triceratops: { nom: "Triceratops", sci: "Triceratops", age: "−69 à −66 Ma", taille: "8 à 9 m de long", max: 9, sens: "long", cf: "Daderot, domaine public", cr: "Connor Ashbridge, CC BY-SA 4.0",
    txt: "Trois cornes et une grande collerette. Cet herbivore vivait au même endroit et au même moment que T. rex, et certains os portent des traces de ses dents." },
  ankylosaurus: { nom: "Ankylosaurus", sci: "Ankylosaurus magniventris", age: "−70 à −66 Ma", taille: "≈ 8 m de long", max: 8, sens: "long", cf: "W. D. Matthew, domaine public", cr: "Emily Willoughby, CC BY-SA 3.0",
    txt: "Un herbivore blindé de plaques osseuses, avec une massue au bout de la queue capable de casser des os." },
  metasequoia: { nom: "Métaséquoia", sci: "Metasequoia occidentalis", age: "≈ −67 à −66 Ma", taille: "taille estimée : jusqu'à 50 m de haut, comme l'espèce actuelle", max: 50, sens: "haut", cf: "rameau, État de Washington : Kevmin, CC BY-SA 4.0",
    txt: "Un conifère cousin des séquoias, qui perdait ses petites feuilles en saison. Ses fossiles sont des rameaux et des cônes. Une espèce proche pousse encore à l'état sauvage en Chine." },
  parasaurolophus: { nom: "Parasaurolophus", sci: "Parasaurolophus walkeri", age: "≈ −76 Ma", taille: "7,5 à 9,5 m de long", max: 9.5, sens: "long", cf: "Zissoudisctrucker, CC BY-SA 4.0", cr: "Connor Ashbridge, CC BY-SA 4.0",
    txt: "Sa longue crête creuse servait sans doute de caisse de résonance pour produire des sons graves et communiquer dans le troupeau." },
  centrosaurus: { nom: "Centrosaurus", sci: "Centrosaurus apertus", age: "−76,5 à −75 Ma", taille: "≈ 6 m de long", max: 6, sens: "long", cf: "Daderot, CC0", cr: "Damien Campagnaud, couleurs supposées",
    txt: "Un herbivore à quatre pattes avec une grande corne sur le nez et une collerette bordée de pointes. Il mesurait environ 6 m." },
  gorgosaurus: { nom: "Gorgosaurus", sci: "Gorgosaurus libratus", age: "−76,5 à −75 Ma", taille: "≈ 8,5 m de long", max: 8.5, sens: "long", cf: "Etemenanki3, CC BY-SA 4.0", cr: "Damien Campagnaud, couleurs supposées",
    txt: "Un cousin du tyrannosaure, long d'environ 8,5 m. Ses petits bras n'avaient que deux doigts." },
  quetzalcoatlus: { nom: "Quetzalcoatlus", sci: "Quetzalcoatlus northropi", age: "−67 à −66 Ma", taille: "10 à 11 m d'envergure", max: 11, sens: "env", cf: "Eduard Solà, CC BY-SA 3.0", cr: "Connor Ashbridge, CC BY 4.0",
    txt: "L'un des plus grands animaux volants de tous les temps, large comme un petit avion. Debout au sol, il était haut comme une girafe." },
  alamosaurus: { nom: "Alamosaurus", sci: "Alamosaurus sanjuanensis", age: "−70 à −66 Ma", taille: "≈ 26 m de long (estimation)", max: 26, sens: "long", cf: "Geekgecko, CC BY 4.0", cr: "Damien Campagnaud, couleurs supposées",
    txt: "Un sauropode d'environ 26 m, l'un des plus grands animaux d'Amérique du Nord. Il vivait dans les mêmes plaines que le quetzalcoatlus. Sa tête est mal connue : elle est dessinée d'après d'autres sauropodes." },
  mosasaure: { nom: "Mosasaure", sci: "Mosasaurus hoffmannii", age: "−72 à −66 Ma", taille: "jusqu'à 12 m de long", max: 12, sens: "long", cf: "Ghedoghedo, CC BY-SA 4.0", cr: "Jonagold2000, CC BY-SA 4.0",
    txt: "Un reptile marin géant, parent des varans et des serpents. En étudiant son crâne, Georges Cuvier a défendu une idée neuve : des espèces peuvent disparaître." },
  hoploscaphites: { nom: "Hoploscaphites", sci: "Hoploscaphites constrictus", age: "−72 à −66 Ma", taille: "3 à 5 cm de diamètre", max: .051, sens: "long", cf: "une espèce voisine des États-Unis : DanielCD, CC BY-SA 3.0", cr: "El fosilmaníaco, CC BY-SA 4.0",
    txt: "L'une des toutes dernières ammonites. À Maastricht, on la trouve jusque dans les dernières couches du Crétacé, juste avant la crise qui a mis fin à son groupe." },
  plioplatecarpus: { nom: "Plioplatecarpus", sci: "Plioplatecarpus marshi", age: "un peu avant −66 Ma", taille: "≈ 5,5 m de long", max: 5.5, sens: "long", cf: "une espèce voisine d'Amérique du Nord : Ballista, CC BY-SA 3.0", cr: "Damien Campagnaud, couleurs supposées",
    txt: "Un cousin du mosasaure, deux fois plus petit environ. Il vivait dans la même mer chaude. Son crâne était court et ses palettes avant très puissantes." },
  allopleuron: { nom: "Allopleuron", sci: "Allopleuron hofmanni", age: "un peu avant −66 Ma", taille: "carapace ≈ 1,4 m de long", max: 1.4, sens: "long", cf: "EdiaKra, CC BY-SA 4.0", cr: "Damien Campagnaud, couleurs supposées",
    txt: "Une tortue marine géante dont la carapace mesurait souvent environ 1,4 m. On en a trouvé plusieurs fossiles à Maastricht, presque tous adultes." },
  velociraptor: { nom: "Velociraptor", sci: "Velociraptor mongoliensis", age: "−75 à −71 Ma", taille: "1,5 à 2 m de long", max: 2, sens: "long", cf: "Yuya Tamai, CC BY 2.0", cr: "Fred Wierum, CC BY-SA 4.0",
    txt: "Oublie les films : il n'était pas plus haut qu'une dinde et il avait des plumes. Un fossile célèbre le montre en plein combat avec un Protoceratops." },
  protoceratops: { nom: "Protoceratops", sci: "Protoceratops andrewsi", age: "−75 à −71 Ma", taille: "≈ 2 m de long", max: 2, sens: "long", cf: "Daderot, CC0", cr: "Damien Campagnaud, couleurs supposées",
    txt: "Un herbivore à quatre pattes, avec un bec de perroquet et une collerette. Un fossile le montre en plein combat avec un vélociraptor." },
  pinacosaurus: { nom: "Pinacosaurus", sci: "Pinacosaurus grangeri", age: "−75 à −71 Ma", taille: "≈ 5 m de long", max: 5, sens: "long", cf: "un jeune : Morosaurus millenii, CC BY-SA 4.0", cr: "Damien Campagnaud, couleurs supposées",
    txt: "Un dinosaure cuirassé d'environ 5 m, avec une petite massue au bout de la queue. On a surtout trouvé des jeunes." },
  uintatherium: { nom: "Uintatherium", sci: "Uintatherium anceps", age: "−50,5 à −39,7 Ma", taille: "≈ 1,5 m de haut au garrot", max: 1.5, sens: "haut", cf: "Shadowgate, CC BY 2.0", cr: "Dmitry Bogdanov, CC BY-SA 3.0",
    txt: "Un herbivore de la taille d'un rhinocéros, avec six bosses sur le crâne et de longues canines. Sans les grands dinosaures, les mammifères ont pu devenir géants." },
  orohippus: { nom: "Orohippus", sci: "Orohippus, un cousin ancien du cheval", age: "≈ −50 Ma", taille: "≈ 30 cm de haut au garrot", max: .3, sens: "haut", cf: "Smithsonian (NMNH), CC0", cr: "Charles R. Knight, 1896, domaine public",
    txt: "Un parent du cheval pas plus haut qu'un petit chien, avec quatre doigts à l'avant et trois à l'arrière. Il mangeait des feuilles en forêt." },
  basilosaurus: { nom: "Basilosaurus", sci: "Basilosaurus isis", age: "−41 à −34 Ma", taille: "15 à 18 m de long", max: 18, sens: "long", cf: "Ghedoghedo, CC BY-SA 3.0", cr: "Damien Campagnaud, couleurs supposées",
    txt: "C'est une baleine, mais on l'a d'abord prise pour un reptile : son nom veut dire « roi des lézards ». Ses pattes arrière mesuraient seulement 35 cm et ne lui servaient plus à nager. Elle mangeait des poissons et de jeunes Dorudon." },
  dorudon: { nom: "Dorudon", sci: "Dorudon atrox", age: "−41 à −34 Ma", taille: "≈ 5 m de long", max: 5, sens: "long", cf: "EvaK, CC BY-SA 2.5", cr: "Damien Campagnaud, couleurs supposées",
    txt: "Une petite baleine à dents, avec de minuscules pattes arrière héritées de ses ancêtres qui marchaient sur terre. Ses narines étaient au milieu du museau. Des os de jeunes Dorudon portent des traces de dents de Basilosaurus." },
  gastornis: { nom: "Gastornis", sci: "Gastornis", age: "Paléocène à −45 Ma", taille: "1,75 à 2,15 m de haut selon les espèces", max: 2.15, sens: "haut", cf: "DagdaMor, CC BY-SA 4.0", cr: "W. D. Matthew et W. Granger, domaine public",
    txt: "Un oiseau géant incapable de voler, découvert à Meudon en 1855. On l'a longtemps pris pour un prédateur ; l'analyse de ses os montre qu'il mangeait plutôt des végétaux." },
  coryphodon: { nom: "Coryphodon", sci: "Coryphodon oweni", age: "Début de l'Éocène", taille: "≈ 2,5 m de long", max: 2.5, sens: "long", cf: "une espèce voisine des États-Unis, vue de dessous : Michael Brett-Surman, Smithsonian, CC0", cr: "Damien Campagnaud, couleurs supposées",
    txt: "Un mammifère trapu d'environ 2,5 m, avec de courtes défenses. Il mangeait des plantes au bord des marais." },
  daeodon: { nom: "Daeodon", sci: "Daeodon (Dinohyus), le « cochon terrible »", age: "−29 à −19 Ma", taille: "≈ 1,8 m de haut au garrot", max: 1.8, sens: "haut", cf: "James St. John, CC BY 2.0", cr: "Max Bellomio, CC BY-SA 4.0",
    txt: "Malgré son surnom, ce n'est pas un cochon : il serait plus proche des hippopotames. Cet omnivore pouvait broyer des os." },
  moropus: { nom: "Moropus", sci: "Moropus elatus, un mammifère à griffes", age: "−20,4 à −13,6 Ma", taille: "jusqu'à 2,4 m de haut au garrot", max: 2.4, sens: "haut", cf: "Ryan Somma, CC BY-SA 2.0", cr: "Nobu Tamura, CC BY-SA 4.0",
    txt: "Un parent des chevaux et des rhinocéros, mais avec des griffes ! Elles lui servaient sans doute à attirer les branches vers sa bouche." },
  menoceras: { nom: "Menoceras", sci: "Menoceras arikarense, un rhinocéros à deux cornes", age: "−23,1 à −12,5 Ma", taille: "≈ 1,5 m de long", max: 1.5, sens: "long", cf: "James St. John, CC BY 2.0", cr: "Nobu Tamura, CC BY-SA 4.0",
    txt: "Un petit rhinocéros qui vivait en grands troupeaux. Les mâles avaient deux cornes côte à côte sur le nez." },
  parahippus: { nom: "Parahippus", sci: "Parahippus, un cheval à trois doigts", age: "−24 à −17 Ma", taille: "≈ 1 m de haut au garrot", max: 1, sens: "haut", cf: "Geekgecko, CC BY 4.0", cr: "National Park Service, domaine public",
    txt: "Plus grand qu'Orohippus, avec trois doigts et des dents plus résistantes, utiles pour brouter dans des paysages plus ouverts." },
  oxydactylus: { nom: "Oxydactylus", sci: "Oxydactylus, un chameau à long cou", age: "−28,4 à −13,7 Ma", taille: "taille estimée : ≈ 1,4 m au garrot", max: 1.4, sens: "haut", cf: "Jonathan Chen, CC BY-SA 4.0", cr: "R. Bruce Horsfall, 1913, domaine public",
    txt: "Un chameau… en Amérique ! C'est là que les camélidés sont apparus. Ils ont ensuite gagné l'Asie, l'Afrique et l'Amérique du Sud, où vivent les lamas." },
  megalodon: { nom: "Mégalodon", sci: "Otodus megalodon", age: "−23 à −3,6 Ma", taille: "souvent ≈ 10,5 m de long ; 18 à 24 m au maximum (discuté)", max: 10.5, sens: "long", cf: "Kate W, CC BY 2.0", cr: "EvolutionIncarnate, CC0",
    txt: "Un requin géant aux dents de plus de 15 cm. Son squelette de cartilage se conserve mal : on connaît surtout ses dents, donc sa taille reste une estimation." },
  squalodon: { nom: "Squalodon", sci: "Squalodon calvertensis", age: "à partir de −18 Ma", taille: "≈ 3 m de long", max: 3, sens: "long", cf: "Smithsonian, CC0", cr: "Damien Campagnaud, couleurs supposées",
    txt: "Un cousin disparu des dauphins, dont les dents du fond ressemblaient à des dents de requin. Il mesurait environ 3 m." },
  toumai: { nom: "Toumaï", sci: "Sahelanthropus tchadensis, le plus ancien de la lignée humaine ?", age: "≈ −7 Ma", taille: "taille estimée : 1,05 à 1,2 m de haut", max: 1.2, sens: "haut", cf: "Didier Descouens, CC BY-SA 4.0", cr: "Bjoertvedt, CC BY-SA 4.0",
    txt: "Ce crâne a été découvert en 2001 par l'équipe de Michel Brunet. Marchait-il sur deux jambes ? Les scientifiques en discutent encore." },
  ardi: { nom: "Ardi", sci: "Ardipithecus ramidus", age: "≈ −4,4 Ma", taille: "≈ 1,2 m de haut", max: 1.2, sens: "haut", cf: "Sailko, CC BY 3.0", cr: "Keith Chan, CC BY-SA 4.0",
    txt: "Elle marchait sur deux jambes au sol, mais son gros orteil écarté lui permettait aussi de saisir les branches." },
  kuseracolobus: { nom: "Kuseracolobus", sci: "Kuseracolobus aramisi", age: "≈ −4,4 Ma", taille: "≈ 18 kg pour un mâle", max: null, sansF: true, cr: "Damien Campagnaud, couleurs supposées",
    txt: "Un singe qui se nourrissait de plantes dans la même forêt qu'Ardi. Ses fossiles sont parmi les plus nombreux du site." },
  lucy: { nom: "Lucy", sci: "Australopithecus afarensis", age: "≈ −3,2 Ma", taille: "≈ 1,1 m de haut", max: 1.1, sens: "haut", cf: "Radosław Botev, CC BY 3.0", cr: "Gerbil, CC BY-SA 3.0",
    txt: "Découverte en 1974 avec environ 40 % de son squelette. Son bassin et son genou montrent qu'elle marchait debout. Son surnom vient d'une chanson des Beatles." },
  deinotherium: { nom: "Deinotherium", sci: "Deinotherium bozasi", age: "≈ −3,2 Ma", taille: "≈ 3,6 m au garrot", max: 3.6, sens: "haut", cf: "Ghedo, CC BY-SA 4.0", cr: "Damien Campagnaud, couleurs supposées",
    txt: "Un cousin des éléphants dont les deux défenses partaient de la mâchoire du bas et se courbaient vers le sol. Il mangeait les feuilles des arbres." },
  littlefoot: { nom: "Little Foot", sci: "Australopithecus", age: "≈ −3,67 Ma (âge discuté)", taille: "1,2 à 1,3 m de haut", max: 1.3, sens: "haut", cf: "V. Mourre, CC BY-SA 3.0", cr: "Vicpeters, CC BY 4.0",
    txt: "Tout a commencé par quatre petits os de pied retrouvés dans une boîte de fossiles. Il a fallu ensuite plus de dix ans pour dégager le squelette de la roche." },
  parapapio: { nom: "Parapapio", sci: "Parapapio broomi", age: "≈ −3,67 Ma (âge discuté)", taille: "≈ 15 kg pour une femelle, 21 kg pour un mâle", max: null, cf: "deux individus : Brasil et al., CC BY 4.0", cr: "Damien Campagnaud, couleurs supposées",
    txt: "Un singe disparu, proche des babouins, au museau court et large. Ses fossiles ont été trouvés dans la même couche que Little Foot." },
  smilodon: { nom: "Smilodon", sci: "Smilodon fatalis", age: "−1,6 Ma à −10 000 ans", taille: "≈ 1 m de haut au garrot", max: 1, sens: "haut", cf: "Ryan Somma, CC BY-SA 2.0", cr: "Dantheman9758, CC BY 3.0",
    txt: "On l'appelle « tigre à dents de sabre », mais ce n'est pas un tigre. Il plaquait sa proie au sol avant d'utiliser ses longues canines, assez fragiles." },
  aenocyon: { nom: "Loup terrible", sci: "Aenocyon dirus", age: "Fin du Pléistocène", taille: "≈ 97 cm de haut au garrot", max: .97, sens: "haut", cf: "Jonathan Chen, CC BY-SA 4.0", cr: "Damien Campagnaud, couleurs supposées",
    txt: "Un grand canidé, aux dents plus robustes que celles du loup actuel. Des milliers d'entre eux ont été piégés dans l'asphalte." },
  columbi: { nom: "Mammouth de Colomb", sci: "Mammuthus columbi", age: "Fin du Pléistocène", taille: "≈ 4 m de haut au garrot", max: 4, sens: "haut", cf: "Jonathan Chen, CC BY-SA 4.0", cr: "Damien Campagnaud, couleurs supposées",
    txt: "Un cousin de l'éléphant, haut d'environ 4 m à l'épaule. Ses défenses pouvaient dépasser 4 m. C'est une autre espèce que le mammouth laineux de Sibérie." },
  titanis: { nom: "Oiseau terreur", sci: "Titanis walleri", age: "−5 à −1,8 Ma", taille: "1,4 à 2 m de haut", max: 2, sens: "haut", cf: "Amanda, CC BY 2.0", cr: "Dmitry Bogdanov, CC BY-SA 3.0",
    txt: "Un grand oiseau carnivore incapable de voler. Sa famille vient d'Amérique du Sud : il est la preuve que des animaux ont pu passer au nord." },
  glyptotherium: { nom: "Glyptotherium", sci: "Glyptotherium arizonae", age: "−2,6 à −2,3 Ma", taille: "≈ 2 m de long", max: 2, sens: "long", cf: "Sheri (Fort Myers), CC BY-SA 2.0", cr: "Damien Campagnaud, couleurs supposées",
    txt: "Un cousin géant des tatous, avec une carapace faite de plus de 1 800 petites plaques. Il mesurait environ 2 m." },
  nannippus: { nom: "Nannippus", sci: "Nannippus peninsulatus", age: "−2,6 à −2,3 Ma", taille: "≈ 60 kg", max: null, cf: "une espèce voisine de Floride : Geekgecko, CC BY 4.0", cr: "Damien Campagnaud, couleurs supposées",
    txt: "Un petit cheval aux longues pattes fines, d'environ 60 kg. Il avait encore trois doigts à chaque pied, mais il s'appuyait surtout sur celui du milieu." },
  mammouth: { nom: "Mammouth laineux", sci: "Mammuthus primigenius", age: "−400 000 à −4 000 ans", taille: "2,7 à 3,5 m de haut au garrot", max: 3.5, sens: "haut", cf: "Lou.gruber, domaine public", cr: "Mauricio Antón, CC BY 2.5",
    txt: "Longs poils, petites oreilles, couche de graisse : tout limite les pertes de chaleur. Nos ancêtres l'ont dessiné, par exemple dans la grotte de Rouffignac. Les derniers vivaient encore quand les pyramides d'Égypte existaient déjà." },
  dodo: { nom: "Dodo", sci: "Raphus cucullatus", age: "disparu vers 1662", taille: "63 à 75 cm de haut", max: .75, sens: "haut", cf: "Heinz-Josef Lücking, CC BY-SA 2.5", cr: "Julian P. Hume, CC BY 4.0",
    txt: "Un gros pigeon qui ne volait pas. Il a disparu moins d'un siècle après l'arrivée des marins : chasse, forêt détruite et animaux importés qui mangeaient ses œufs." },
  cylindraspis: { nom: "Tortue géante", sci: "Cylindraspis triserrata", age: "il y a ≈ 4 200 ans", taille: "carapace de 60 à 70 cm", max: .7, sens: "long", cf: "une tortue géante de Maurice, espèce non précisée : Peter Maas, CC BY-SA 3.0", cr: "Damien Campagnaud, couleurs supposées",
    txt: "Une tortue géante à la carapace basse et arrondie. Elle broutait l'herbe et mangeait les fruits tombés au sol. Elle a disparu, comme le dodo." }
};

/* ---------- 5. Les petits quiz (facultatifs, sans note) ----------
   q : question, r : réponses, ok : numéro de la bonne réponse (0 = la première),
   aide : message si on se trompe, e : explication. */
const QUIZ = {
  cam: [
    { q: "Où vivaient les animaux du Cambrien ?", r: ["Dans les forêts", "Dans la mer", "Un peu partout sur terre"], ok: 1, aide: "Regarde la couleur des continents : y a-t-il des plantes ?", e: "Au Cambrien, les animaux connus sont marins. Les continents n'ont pas encore de végétation." },
    { q: "Pourquoi les fossiles de Burgess sont-ils exceptionnels ?", r: ["Ils sont géants", "Ils sont en or", "Même les parties molles sont conservées"], ok: 2, aide: "Pense à la coulée de boue.", e: "À Burgess, un enfouissement très rapide a protégé même les animaux sans coquille ni os." },
    { q: "Au Cambrien, le Canada actuel se trouvait…", r: ["près de l'équateur", "au pôle Nord", "déjà à sa place actuelle"], ok: 0, aide: "Ouvre la fiche d'Anomalocaris et compare les deux latitudes.", e: "Au Cambrien, le gisement de Burgess, au Canada, était tout près de l'équateur. Depuis, la plaque a beaucoup voyagé." },
    { q: "Gogia était fixé au fond de la mer par une petite tige. C'était…", r: ["une algue", "un cousin des étoiles de mer", "un corail"], ok: 1, aide: "Relis sa fiche : de quels animaux est-il cousin ?", e: "Gogia est un animal, cousin des étoiles de mer et des oursins. Vivre fixé ne suffit pas pour être une plante." }
  ],
  ord: [
    { q: "Quel caractère ne possède pas Arandaspis ?", r: ["Des écailles", "Des plaques osseuses", "Des mâchoires"], ok: 2, aide: "Relis sa fiche.", e: "Arandaspis est un vertébré sans mâchoires. Des plaques osseuses protégeaient sa tête." },
    { q: "Orthoceras est un cousin…", r: ["des calmars et des nautiles", "des poissons", "des escargots de jardin"], ok: 0, aide: "Observe ses tentacules.", e: "Orthoceras est un céphalopode, comme les calmars, les pieuvres et les nautiles." },
    { q: "Des fossiles marins se trouvent dans le désert australien. Pourquoi ?", r: ["Des humains les ont transportés", "La mer recouvrait cette région", "Ces animaux vivaient dans le sable"], ok: 1, aide: "Sur la carte, que montre le bleu clair ?", e: "Une mer peu profonde recouvrait la région du désert australien. Les fossiles renseignent sur le milieu de l'époque." },
    { q: "À quoi les trilobites comme Asaphus servent-ils aux géologues ?", r: ["À reconnaître l'âge des roches", "À mesurer la profondeur de la mer", "À trouver du charbon"], ok: 0, aide: "Relis la fin de la fiche d'Asaphus.", e: "Certaines espèces de trilobites n'ont vécu que peu de temps. Les trouver dans une roche renseigne sur son âge." }
  ],
  sil: [
    { q: "Quelle nouveauté importante montre Fanjingshania ?", r: ["Des ailes", "Des poumons", "Des mâchoires"], ok: 2, aide: "C'est utile pour manger.", e: "Fanjingshania est l'un des plus anciens vertébrés à mâchoires connus." },
    { q: "Que voit-on apparaître sur les rivages ?", r: ["De grandes forêts", "De petites plantes", "Des dinosaures"], ok: 1, aide: "On commence toujours petit !", e: "Les premières plantes terrestres connues mesurent quelques centimètres." },
    { q: "Comment a-t-on reconnu Fanjingshania ?", r: ["Grâce à un squelette complet", "Grâce à des milliers de fragments", "Grâce à des traces de pas"], ok: 1, aide: "Relis la fiche de Fanjingshania.", e: "Pour reconnaître Fanjingshania, les paléontologues ont trié et rassemblé des milliers de petits fragments." },
    { q: "On n'a retrouvé que des dents de Qianodus. Que sait-on de la forme de son corps ?", r: ["Il avait des pattes", "Il ressemblait à une anguille", "Rien de sûr : elle est supposée"], ok: 2, aide: "Peut-on dessiner un animal entier à partir de ses dents ?", e: "Les dents de Qianodus mesurent 2,5 mm et sont parmi les plus anciennes connues. Le corps du modèle 3D est une supposition." }
  ],
  dev: [
    { q: "Pourquoi Tiktaalik est-il célèbre ?", r: ["Il mélange des caractères de poisson et d'animal à pattes", "C'est le plus gros poisson", "C'est le premier oiseau"], ok: 0, aide: "Il a des écailles, mais aussi un cou.", e: "Tiktaalik aide à comprendre comment des vertébrés sont passés de l'eau à la terre ferme." },
    { q: "Au Dévonien, l'est du Groenland était…", r: ["couvert de glace", "près de l'équateur", "au pôle Sud"], ok: 1, aide: "Regarde la ligne horizontale au milieu de la carte.", e: "Au Dévonien, l'est du Groenland se trouvait à environ 5° de l'équateur, dans des plaines chaudes." },
    { q: "Avec quoi Dunkleosteus mordait-il ?", r: ["De vraies dents", "Un bec corné", "Des lames d'os"], ok: 2, aide: "Regarde bien la photo du crâne.", e: "Les plaques osseuses des mâchoires de Dunkleosteus formaient des lames coupantes." },
    { q: "À quoi servaient surtout les pattes d'Acanthostega ?", r: ["À courir sur la terre ferme", "À se déplacer dans l'eau", "À creuser des terriers"], ok: 1, aide: "Ses pattes pouvaient-elles le porter hors de l'eau ?", e: "Les pattes d'Acanthostega ne pouvaient pas le porter sur la terre ferme. Des pattes existaient donc avant la vie hors de l'eau." }
  ],
  car: [
    { q: "D'où vient une grande partie du charbon ?", r: ["Des volcans", "Des végétaux enfouis", "Des os de dinosaures"], ok: 1, aide: "« Carbonifère » veut dire « qui porte du charbon ».", e: "Les végétaux des forêts humides, enfouis puis transformés, ont donné le charbon." },
    { q: "Où se trouvait la France au Carbonifère ?", r: ["Près de l'équateur", "Au pôle Nord", "Sous 5 000 m d'eau"], ok: 0, aide: "Quel climat faut-il pour ces forêts ?", e: "Au Carbonifère, le futur Massif central était à environ 2° de l'équateur." },
    { q: "Meganeura et Arthropleura sont…", r: ["des reptiles", "des dinosaures", "des arthropodes"], ok: 2, aide: "Pattes articulées, pas d'os…", e: "Meganeura et Arthropleura sont des arthropodes, comme les insectes et les mille-pattes." },
    { q: "Pourquoi Paladin est-il un trilobite remarquable ?", r: ["Son groupe a survécu aux crises de la fin du Dévonien", "C'est le premier trilobite", "Il vivait hors de l'eau"], ok: 0, aide: "Que sont devenus les autres groupes de trilobites ?", e: "Autant qu'on le sache, le groupe de Paladin est le seul groupe de trilobites à avoir survécu aux crises de la fin du Dévonien." }
  ],
  per: [
    { q: "Comment s'appelle le supercontinent ?", r: ["La Pangée", "L'Atlantide", "L'Eurasie"], ok: 0, aide: "En grec, son nom veut dire « toute la terre ».", e: "La Pangée rassemblait presque toutes les terres émergées." },
    { q: "Dimetrodon est-il un dinosaure ?", r: ["Oui, le premier", "Non, il est plus proche des mammifères", "Oui, un dinosaure volant"], ok: 1, aide: "Relis sa fiche.", e: "Dimetrodon a vécu bien avant les dinosaures et appartient à la lignée qui mène aux mammifères." },
    { q: "On trouve Mesosaurus au Brésil et en Afrique du Sud. Pourquoi ?", r: ["Il a traversé l'océan à la nage", "Des humains l'ont transporté", "Ces terres étaient réunies"], ok: 2, aide: "Cherche l'océan Atlantique sur la carte…", e: "Mesosaurus ne pouvait pas traverser un océan. C'est un indice de la dérive des continents, déjà utilisé par Wegener." }
  ],
  tri: [
    { q: "Que s'est-il passé juste avant le Trias ?", r: ["La plus grande extinction connue", "L'apparition de l'Homme", "L'ouverture de l'Atlantique"], ok: 0, aide: "Pense aux trilobites : ils n'ont pas passé cette limite.", e: "La crise de la fin du Permien a fait disparaître la grande majorité des espèces marines." },
    { q: "Pourquoi Lystrosaurus est-il un indice de la Pangée ?", r: ["Il est très gros", "On le trouve sur des continents aujourd'hui séparés", "Il savait nager loin"], ok: 1, aide: "Afrique, Inde, Antarctique…", e: "Lystrosaurus était un animal terrestre, qui ne traverse pas un océan : les terres où on le trouve étaient donc réunies." },
    { q: "Les premiers dinosaures étaient…", r: ["tous géants", "tous volants", "souvent assez petits"], ok: 2, aide: "Compare Eoraptor avec l'humain.", e: "Eoraptor mesurait un peu plus d'un mètre de long, queue comprise." },
    { q: "Nothosaurus vivait dans la mer. Comment respirait-il ?", r: ["Avec des branchies, dans l'eau", "Il remontait respirer de l'air", "Il ne respirait pas"], ok: 1, aide: "C'est un reptile.", e: "Comme tous les reptiles, Nothosaurus respirait de l'air : il devait remonter à la surface." }
  ],
  jur: [
    { q: "Que se passe-t-il pour la Pangée au Jurassique ?", r: ["Elle se forme", "Elle se déchire", "Elle ne bouge pas"], ok: 1, aide: "Compare avec la carte du Trias.", e: "L'Atlantique commence à s'ouvrir entre l'Amérique du Nord et l'Afrique." },
    { q: "Lequel est un dinosaure ?", r: ["L'ichtyosaure", "Le ptérosaure", "Stegosaurus"], ok: 2, aide: "Les dinosaures ne sont ni les reptiles marins, ni les reptiles volants.", e: "Stegosaurus est un dinosaure. Les ichtyosaures et les ptérosaures sont d'autres groupes de reptiles." },
    { q: "Archaeopteryx a des plumes, mais aussi…", r: ["des dents", "des branchies", "une carapace"], ok: 0, aide: "Aucun oiseau actuel n'en a.", e: "Archaeopteryx avait des plumes, mais aussi des dents, des griffes et une longue queue osseuse : il montre le lien entre dinosaures et oiseaux." },
    { q: "Dans la coquille de l'ammonite Asteroceras, à quoi servaient les loges remplies de gaz ?", r: ["À flotter", "À stocker de la nourriture", "À protéger ses œufs"], ok: 0, aide: "L'animal n'occupait que la dernière loge.", e: "Les loges remplies de gaz de sa coquille aidaient l'ammonite Asteroceras à flotter, comme chez le nautile actuel." }
  ],
  cr1: [
    { q: "Quel océan s'ouvre entre l'Amérique du Sud et l'Afrique ?", r: ["Le Pacifique", "L'Atlantique Sud", "L'océan Indien"], ok: 1, aide: "Regarde entre les deux continents.", e: "L'Atlantique Sud s'ouvre au Crétacé." },
    { q: "Que mangeait surtout Spinosaurus ?", r: ["Des poissons", "Des fougères", "Des insectes"], ok: 0, aide: "Son museau ressemble à celui d'un crocodile.", e: "Les dents coniques et le long museau de Spinosaurus étaient adaptés à la pêche." },
    { q: "Au début, où avait-on placé le pouce pointu d'Iguanodon ?", r: ["Sur sa queue", "Sur son dos", "Sur son nez"], ok: 2, aide: "Comme un rhinocéros…", e: "On avait d'abord placé le pouce pointu d'Iguanodon sur son nez. La science avance en se corrigeant : les squelettes de Bernissart ont montré l'erreur." },
    { q: "Qu'est-ce que Montsechia ?", r: ["Une algue", "Une des plus anciennes plantes à fleurs connues", "Un conifère"], ok: 1, aide: "Ses fleurs n'avaient pas de pétales.", e: "Montsechia est l'une des plus anciennes plantes à fleurs connues. Elle vivait entièrement sous l'eau d'un lac, et ses fleurs n'avaient pas de pétales." }
  ],
  cr2: [
    { q: "Il y a environ 66 millions d'années, qu'est-ce qui a frappé la Terre ?", r: ["Un astéroïde", "La Lune", "Rien du tout"], ok: 0, aide: "Il a laissé un cratère au Mexique.", e: "L'impact d'un astéroïde, dans une période déjà perturbée par un volcanisme intense en Inde, a provoqué une crise mondiale." },
    { q: "Tous les dinosaures ont-ils disparu ?", r: ["Oui, tous", "Non : les oiseaux sont leurs descendants", "Non : les crocodiles en sont"], ok: 1, aide: "Regarde par la fenêtre !", e: "Les oiseaux font partie des dinosaures. Ce sont les dinosaures « non aviens » qui ont disparu." },
    { q: "Où se trouvait l'Inde ?", r: ["Collée à l'Asie", "Au pôle Nord", "C'était une île"], ok: 2, aide: "Cherche une grande île à l'est de l'Afrique.", e: "À la fin du Crétacé, l'Inde était une île qui remontait vers le nord. Sa collision avec l'Asie viendra ensuite." },
    { q: "Hoploscaphites est l'une des toutes dernières ammonites. Quand son groupe a-t-il disparu ?", r: ["À la fin du Permien", "À l'arrivée de l'Homme", "Pendant la crise, il y a 66 Ma"], ok: 2, aide: "Jusqu'où la trouve-t-on dans les roches de Maastricht ?", e: "La crise n'a pas touché que les dinosaures : en mer, les ammonites, comme Hoploscaphites, et les mosasaures ont aussi disparu." }
  ],
  pal: [
    { q: "Pourquoi les mammifères deviennent-ils plus gros et plus variés ?", r: ["Ils ont mangé les dinosaures", "Des milieux de vie sont devenus libres", "Il faisait très froid"], ok: 1, aide: "Qui occupait la place avant ?", e: "Après la disparition des grands dinosaures, des milieux et des ressources étaient disponibles pour les mammifères." },
    { q: "Que provoque la collision de l'Inde avec l'Asie ?", r: ["Un océan", "Un désert de glace", "L'Himalaya"], ok: 2, aide: "Quand deux continents se heurtent, ça plisse !", e: "La collision de l'Inde avec l'Asie a formé l'Himalaya, qui s'élève encore aujourd'hui." },
    { q: "Que mangeait Gastornis, d'après l'analyse de ses os ?", r: ["Plutôt des végétaux", "Des chevaux", "Des poissons"], ok: 0, aide: "Les apparences sont trompeuses.", e: "Les analyses chimiques des os de Gastornis indiquent un régime végétal : une hypothèse ancienne a été abandonnée." },
    { q: "Orohippus est un parent du cheval. Combien de doigts avait-il à chaque patte avant ?", r: ["Un seul", "Deux", "Quatre"], ok: 2, aide: "Relis sa fiche, ou regarde ses pattes en grand.", e: "Orohippus avait quatre doigts à chaque patte avant et trois à chaque patte arrière. Le cheval actuel n'en a plus qu'un par patte, protégé par le sabot." }
  ],
  neo: [
    { q: "Où a-t-on trouvé Toumaï, Ardi, Lucy et Little Foot ?", r: ["En Europe", "En Afrique", "En Amérique"], ok: 1, aide: "Appuie sur « Et aujourd'hui ? » et regarde leurs points.", e: "Les plus anciens fossiles de la lignée humaine viennent tous d'Afrique." },
    { q: "Comment sait-on que Lucy marchait debout ?", r: ["Grâce à ses os (bassin, genou)", "Grâce à ses dents", "Grâce à des outils trouvés près d'elle"], ok: 0, aide: "Le squelette raconte beaucoup de choses.", e: "La forme du bassin et du genou de Lucy montre une marche sur deux jambes." },
    { q: "Pourquoi connaît-on surtout les dents du mégalodon ?", r: ["Il n'avait pas de corps", "On a jeté le reste", "Son squelette en cartilage se conserve mal"], ok: 2, aide: "C'est un requin.", e: "Le squelette du mégalodon était en cartilage, qui se décompose vite, alors que ses dents sont très résistantes." },
    { q: "À quoi servaient les dents plus résistantes de Parahippus ?", r: ["À casser des os", "À brouter dans des paysages plus ouverts", "À se battre"], ok: 1, aide: "À cette époque, les prairies s'étendent.", e: "Avec ses dents plus résistantes, Parahippus broutait dans des paysages plus ouverts. Il ne vivait plus dans les mêmes paysages qu'Orohippus, qui mangeait des feuilles en forêt." }
  ],
  qua: [
    { q: "Pendant une glaciation, le niveau des mers…", r: ["monte", "baisse", "ne change pas"], ok: 1, aide: "Où est stockée toute cette eau gelée ?", e: "Pendant une glaciation, l'eau stockée dans les glaciers manque dans les océans : leur niveau baisse." },
    { q: "Qui est responsable de la disparition du dodo ?", r: ["Un astéroïde", "Une glaciation", "L'Homme"], ok: 2, aide: "Des bateaux sont arrivés vers 1600…", e: "Le dodo a disparu à cause de l'Homme : chasse, destruction de la forêt et animaux importés." },
    { q: "Entre −50 000 ans et aujourd'hui, les continents…", r: ["ont presque la même position", "ont formé une nouvelle Pangée", "ont changé d'hémisphère"], ok: 0, aide: "Quelques centimètres par an pendant 50 000 ans…", e: "Depuis −50 000 ans, à quelques centimètres par an, les continents n'ont bougé que d'un à quelques kilomètres." },
    { q: "Longs poils, petites oreilles, couche de graisse : à quoi cela servait-il au mammouth laineux ?", r: ["À perdre moins de chaleur", "À courir plus vite", "À nager"], ok: 0, aide: "Dans quel milieu vivait-il ?", e: "Les longs poils, les petites oreilles et la couche de graisse du mammouth laineux limitaient ses pertes de chaleur dans la prairie froide où il vivait." }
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
    especes: ["orthoceras", "arandaspis", "asaphus", "echinosphaerites"],
    indices: ["Cherche la forme générale : allongée, ovale, en trois lobes, en boule…", "La pierre rouge vient d'Australie : c'est le vertébré aux plaques osseuses."],
    bravo: "C'est le travail des paléontologues : passer de la trace dans la roche à l'animal vivant." },
  sil: { type: "ordre", lettre: "T", titre: "Vers la mâchoire",
    consigne: "Clique sur ces animaux du plus ancien au plus récent.",
    items: [ { img: "pikaia-n", t: "Pikaïa", s: "tige souple dans le dos" }, { img: "arandaspis-n", t: "Arandaspis", s: "plaques osseuses, sans mâchoires" }, { img: "fanjingshania-n", t: "Fanjingshania", s: "premières mâchoires" }, { img: "dunkleosteus-n", t: "Dunkleosteus", s: "mâchoires géantes" } ],
    indices: ["Tu as rencontré Pikaïa au Cambrien et Arandaspis à l'Ordovicien.", "Dunkleosteus t'attend à la prochaine étape."],
    bravo: "Une tige souple, puis des plaques osseuses, puis des mâchoires : ces caractères sont apparus les uns après les autres." },
  dev: { type: "tri", lettre: "A", titre: "Poisson ou quatre pattes ?",
    consigne: "Tiktaalik mélange deux types de caractères. Classe chacun d'eux.",
    groupes: ["Comme un poisson", "Comme un animal à pattes"], image: "tiktaalik-n",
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
  tri: { type: "carte", lettre: "I", titre: "Où vont se séparer l'Amérique du Sud et l'Afrique ?",
    consigne: "La Pangée va se déchirer. Clique à l'endroit où l'Amérique du Sud et l'Afrique se sépareront, bien plus tard.",
    carte: 220, cibles: [[545,336],[568,340],[590,350],[589,374],[586,397],[579,420],[566,440]], rayon: 32,
    indices: ["Cherche dans la moitié sud de la Pangée.", "Pense à la forme des deux côtes : le Brésil s'emboîte dans le creux de l'Afrique."],
    bravo: "Au Crétacé, la croûte va s'étirer et se casser ici. De la lave remontera, un océan va naître." },
  jur: { type: "tri", lettre: "G", titre: "Qui mange quoi ?",
    consigne: "Classe ces animaux du Jurassique selon leur régime alimentaire.",
    groupes: ["Mange des végétaux", "Mange des animaux"],
    items: [ { img: "diplodocus-n", t: "Diplodocus", g: 0 }, { img: "allosaurus-n", t: "Allosaurus", g: 1 }, { img: "stegosaurus-n", t: "Stegosaurus", g: 0 }, { img: "ichtyosaure-n", t: "Ichtyosaure", g: 1 }, { img: "brachiosaurus-n", t: "Brachiosaurus", g: 0 }, { img: "rhamphorhynchus-n", t: "Ptérosaure", g: 1 } ],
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
    items: [ { img: "daeodon-n", t: "Daeodon" }, { img: "trex-n", t: "T. rex", ok: true }, { img: "megalodon-n", t: "Mégalodon" }, { img: "dimetrodon-n", t: "Dimetrodon", ok: true }, { img: "lucy-n", t: "Lucy" }, { img: "dunkleosteus-n", t: "Dunkleosteus", ok: true }, { img: "moropus-n", t: "Moropus" }, { img: "ardi-n", t: "Ardi" } ],
    indices: ["Aucun humain n'a jamais croisé T. rex.", "Les deux autres vivaient avant les dinosaures. L'un avait une voile, l'autre une cuirasse."],
    bravo: "Près de 60 millions d'années séparent T. rex de Toumaï. Les films mélangent souvent tout !" },
  qua: { type: "choix", lettre: "O", titre: "Qui a fait disparaître le dodo ?",
    consigne: "Sélectionne les trois causes réelles de sa disparition au XVIIe siècle.",
    image: "dodo-n",
    items: [ { t: "La chasse par les marins", ok: true }, { t: "Un astéroïde" }, { t: "Les rats, cochons et singes amenés par bateau", ok: true }, { t: "Une glaciation" }, { t: "La destruction de la forêt", ok: true }, { t: "Un manque de dioxygène dans la mer" } ],
    indices: ["Le dodo vivait depuis longtemps sans prédateur sur son île.", "Les trois causes sont liées à l'arrivée de l'Homme."],
    bravo: "Une espèce qui vivait depuis des milliers d'années a disparu en moins d'un siècle à cause de l'Homme." }
};
const MOT_FINAL = { mot: "PALEONTOLOGIE", indice: "C'est la science qui étudie les fossiles.", bravo: "Tu as traversé plus de 500 millions d'années ! Grâce à la paléontologie, on sait que les espèces changent, que des continents entiers se déplacent, et que les deux histoires sont liées." };

/* ---------- 7. Textes des boutons de l'accueil ---------- */
/* Les deux façons de jouer (bouton « Paramètres »). La première est celle de départ */
const MODES = {
  classique: { nom: "Mode classique", texte: "Les périodes s'ouvrent une par une : réussis le petit quiz et l'énigme pour avancer." },
  exploration: { nom: "Mode exploration", texte: "Tout est ouvert : tu passes d'une période à l'autre comme tu veux, avec la frise." }
};
const TEXTES = {
  explications: `<p>Tu embarques pour un voyage de <strong>500 millions d'années</strong>. À chaque étape, la carte montre la position des continents à cette époque.</p>
  <ol><li><strong>Explore</strong> les écosystèmes posés sur la carte. Dans chacun, clique sur un animal pour le découvrir.</li>
  <li><strong>Appuie</strong> sur « Et aujourd'hui ? » pour voir où l'on trouve les fossiles, et ouvrir leur fiche.</li>
  <li><strong>Teste-toi</strong> avec le petit quiz. Il n'y a pas de note.</li>
  <li><strong>Résous l'énigme</strong> pour avancer dans le temps. Chacune te donne une lettre du mot final.</li></ol>
  <p>En <strong>mode classique</strong>, il faut réussir le petit quiz et l'énigme pour ouvrir la période suivante. En <strong>mode exploration</strong>, tout est ouvert. Tu choisis avec le bouton « Paramètres » de l'accueil.</p>
  <p><strong>Attention !</strong> Un écosystème n'est pas affiché là où on trouve ses fossiles aujourd'hui, mais là où ce morceau de continent était à l'époque. Le bouton « Et aujourd'hui ? » montre sa position actuelle.</p>`,
  aide: `<dl><dt>Avancer et reculer</dt><dd>Utilise les deux grands boutons en bas de l'écran. Tu peux aussi cliquer sur la frise pour revenir à une période déjà visitée.</dd>
  <dt>Et aujourd'hui ?</dt><dd>La carte passe au présent et chaque gisement voyage jusqu'à sa place actuelle. Clique dessus pour voir ses fossiles.</dd>
  <dt>Contours actuels</dt><dd>Trace les côtes d'aujourd'hui sur la carte ancienne, pour reconnaître les continents. Disponible à partir de −300 Ma. Ce repère est approximatif.</dd>
  <dt>Images rondes sur la carte</dt><dd>Les écosystèmes : ils montrent des animaux de l'époque dans leur milieu.</dd>
  <dt>Barres rouges sur la frise</dt><dd>Grandes extinctions : beaucoup d'espèces disparaissent. Elles séparent deux périodes.</dd>
  <dt>Horloge de 24 h</dt><dd>Au-dessus de la frise, toute l'histoire de la Terre (4,6 milliards d'années) est ramenée à une seule journée.</dd>
  <dt>Bloqué sur une énigme ?</dt><dd>Demande un indice, autant d'essais que tu veux. Si tu ne trouves pas, tu peux voir la solution et continuer.</dd>
  <dt>Lire la carte</dt><dd>Bleu foncé : océan profond. Bleu clair : mer peu profonde. Blanc : glace. La ligne horizontale du milieu est l'équateur.</dd>
  <dt>Ma</dt><dd>« Millions d'années ». −150 Ma veut dire « il y a 150 millions d'années ».</dd>
  <dt>Sauvegarde</dt><dd>Ta progression reste sur cet ordinateur, dans ce navigateur.</dd></dl>`,
  sources: `<p><strong>© 2026 Damien Campagnaud. Tous droits réservés.</strong><br>Les textes, les questions, les énigmes, les modèles 3D et le programme de cette activité ne peuvent pas être copiés, modifiés ou republiés sans son autorisation écrite. Les cartes, les images et les données d'autres auteurs gardent leurs propres droits, indiqués ci-dessous.</p>
  <h3>Cartes</h3><p>Ron Blakey, Colorado Plateau Geosystems, images extraites de la vidéo « Dérive des continents » et réduites à 1200 × 600 px. D'après Wikimedia Commons, ces versions basse définition sont diffusées sous licence CC BY-SA.</p>
  <h3>Animation des continents</h3><p>Entre deux cartes de R. Blakey, chaque bloc continental est déplacé selon le modèle PALEOMAP, puis ajusté au dessin. Les positions intermédiaires sont une estimation.</p>
  <h3>Position des gisements et contours</h3><p>Calculés avec le modèle de plaques PALEOMAP (C. R. Scotese) et le logiciel pyGPlates. Côtes actuelles : Natural Earth, domaine public. Marge d'erreur : plusieurs degrés, surtout avant −300 Ma.</p>
  <h3>Dates et couleurs</h3><p>Charte chronostratigraphique internationale (ICS), version 2026/06, stratigraphy.org.</p>
  <h3>Roches de la frise</h3><p>Chaque période porte le figuré d'une roche qui lui est liée. Cambrien : schiste (les schistes de Burgess, au Canada). Ordovicien et Silurien : calcaire (le calcaire à orthocères de la Baltique, les récifs de l'île de Gotland). Dévonien : grès (les « vieux grès rouges » de Grande-Bretagne). Carbonifère : charbon, qui lui donne son nom. Permien : sel (laissé par la mer du Zechstein, en Europe du Nord). Trias : grès (le grès bigarré des Vosges, l'une des trois couches qui donnent son nom au Trias). Jurassique : calcaire (ceux du Jura, qui lui donnent son nom). Crétacé : craie, qui lui donne son nom. Paléogène : argile (l'argile plastique du Bassin parisien, où Gastornis a été découvert à Meudon). Néogène : sable (les faluns de Touraine, des sables pleins de coquilles). Quaternaire : galets (les moraines des glaciers et les graviers des rivières).</p>
  <h3>Tailles et âges des espèces</h3><p>Articles Wikipédia de chaque espèce, repris du diaporama « Les espèces fossiles au fil des temps géologiques ».</p>
  <h3>Modèles 3D</h3><p>Modèles faits pour ce site. Les proportions de certains animaux ont été mesurées sur ces travaux, puis adaptées ; les couleurs sont supposées.</p>
  <ul><li><strong>Pentecopterus</strong> : Lamsdell et ses collègues, 2015, CC BY 4.0</li>
  <li><strong>Fanjingshania</strong> : Andreev et ses collègues, CC BY 4.0</li>
  <li><strong>Dunkleosteus</strong> : Russell K. Engelman, 2024, CC BY 4.0</li>
  <li><strong>Acanthostega et Ichthyostega</strong> : Per E. Ahlberg, CC BY 4.0</li>
  <li><strong>Arthropleura</strong> : Lhéritier et ses collègues, 2024, CC BY 4.0 ; Junnn11, CC BY-SA 4.0</li>
  <li><strong>Proterosuchus</strong> : Jaime A. Headden, CC BY 3.0 ; Terras et ses collègues, CC BY 4.0</li>
  <li><strong>Diplodocus</strong> : Gunnar Bivens, CC BY 3.0</li>
  <li><strong>Brachiosaurus</strong> : Gunnar Bivens, CC BY-SA 4.0</li>
  <li><strong>Stegosaurus</strong> : Fred Wierum, CC BY-SA 4.0</li>
  <li><strong>Allosaurus</strong> : Scott Hartman, modifié par Chure et Loewen, CC BY 4.0</li>
  <li><strong>Archaeopteryx</strong> : Jaime A. Headden, CC BY 3.0 ; Conty, CC BY 3.0</li>
  <li><strong>Rhamphorhynchus</strong> : Jaime A. Headden, CC BY 3.0 ; Ernst Stromer, 1910, domaine public</li>
  <li><strong>Compsognathus</strong> : MatthiasKabel, CC BY 2.5</li>
  <li><strong>Mesolimulus</strong> : Daderot, CC0</li>
  <li><strong>Ichtyosaure</strong> : Red Natters, CC BY-SA 4.0 ; Gary Todd, CC0</li>
  <li><strong>Asteroceras</strong> : Amgueddfa Cymru – Museum Wales, CC BY-SA 4.0 ; Notafly, CC BY-SA 3.0</li>
  <li><strong>Plésiosaure</strong> : the paleobear, CC BY 2.0 ; MUSE, CC BY-SA 3.0 ; J. Dinkel, domaine public</li>
  <li><strong>Dimorphodon</strong> : J. A. Headden, CC BY 3.0 ; H. G. Seeley et R. Owen, domaine public</li>
  <li><strong>Iguanodon</strong> : Slate Weasel, CC BY-SA 4.0</li>
  <li><strong>Spinosaurus</strong> : P. C. Sereno et al. 2022, CC BY 4.0 ; C. Hendrickx, CC BY-SA 3.0 ; PaleoGeekSquared, CC BY-SA 4.0</li>
  <li><strong>Paralititan</strong> : Steveoc 86, CC BY-SA 4.0 ; Gunnar Bivens, CC BY-SA 4.0</li>
  <li><strong>Carcharodontosaurus</strong> : Marco Auditore et Carol Abraczinskas (Ibrahim et al. 2020), CC BY 4.0 ; Eotyrannu5, CC BY-SA 4.0 ; Kenneth Carpenter, CC BY-SA 4.0</li>
  <li><strong>Turrilites</strong> : Cangadoba, CC BY-SA 4.0 ; Hectonichus, CC BY-SA 3.0 ; Marie-Lan Taÿ Pamart, domaine public</li>
  <li><strong>Montsechia</strong> : mesures d'après B. Gomez et al. 2015 (PNAS) ; Luis Fernández García, CC BY-SA 4.0</li></ul>`
};
