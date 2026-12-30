/*! © 2026 Damien Campagnaud. Tous droits réservés, hors contenus d'autres auteurs cités dans les crédits.
    Copie, modification ou republication interdites sans son autorisation écrite.
    Original : https://damiencampagnaud.github.io/la-vie-en-mouvement/ */
/* =====================================================================
   LES CINQ GRANDES EXTINCTIONS : textes affichés quand on clique sur une
   barre rouge de la frise. Dans le même ordre que CRISES, dans contenu.js.
   age    : date montrée sur la carte, en millions d'années
   perte  : part des espèces disparues (estimations de Barnosky et al., Nature, 2011)
   lieux  : où se trouvait la cause à cette date. px = position sur la carte
            (1200 x 600), calculée avec le modèle PALEOMAP : ne pas modifier à la main.
   ===================================================================== */
const EXTINCTIONS = [
  { titre: "Fin de l'Ordovicien", age: 445, perte: "≈ 86 % des espèces",
    victimes: "Presque toute la vie est alors dans la mer. Les trilobites, les brachiopodes et les graptolites sont durement touchés.",
    cause: "Une glaciation. Le Gondwana passe au-dessus du pôle Sud et se couvre de glace. Le niveau de la mer baisse, puis remonte, plusieurs fois.",
    carte: "Le point montre le centre de la calotte de glace, sur le Gondwana, près du pôle Sud.",
    lieux: [{ nom: "Calotte de glace", px: [815, 571] }] },
  { titre: "Fin du Dévonien", age: 370, perte: "≈ 75 % des espèces",
    victimes: "Les grands récifs s'effondrent. Les poissons cuirassés, comme Dunkleosteus, disparaissent.",
    cause: "Un refroidissement du climat, peut-être lié à l'essor des plantes sur les continents, et des mers qui manquent d'oxygène. Les causes sont encore discutées.",
    carte: "", lieux: [] },
  { titre: "Fin du Permien", age: 252, perte: "≈ 96 % des espèces",
    victimes: "C'est la plus grande extinction connue. Les trilobites disparaissent pour toujours.",
    cause: "D'immenses volcans en Sibérie. Le climat se réchauffe, les océans deviennent plus acides et manquent d'oxygène.",
    carte: "Le point montre les trapps de Sibérie : des coulées de lave sur une surface grande comme l'Europe de l'Ouest.",
    lieux: [{ nom: "Trapps de Sibérie", px: [692, 79] }] },
  { titre: "Fin du Trias", age: 201, perte: "≈ 80 % des espèces",
    victimes: "De nombreux grands reptiles disparaissent. Les dinosaures vont prendre leur place.",
    cause: "D'immenses volcans au centre de la Pangée, là où l'océan Atlantique va s'ouvrir. Le CO₂ qu'ils rejettent réchauffe le climat.",
    carte: "Le point montre la province magmatique de l'Atlantique central, au cœur de la Pangée.",
    lieux: [{ nom: "Volcans de l'Atlantique central", px: [568, 202] }] },
  { titre: "Fin du Crétacé", age: 66, perte: "≈ 76 % des espèces",
    victimes: "Tous les dinosaures disparaissent, sauf les oiseaux. Les ammonites et les mosasaures aussi.",
    cause: "Un astéroïde tombe au Mexique. D'immenses volcans sont déjà actifs en Inde, et le climat change.",
    carte: "Deux points : le cratère de Chicxulub, au Mexique, et les trapps du Deccan, en Inde, qui est alors une île.",
    lieux: [{ nom: "Impact de Chicxulub", px: [378, 197] }, { nom: "Trapps du Deccan", px: [781, 395] }] }
];
const SOURCE_EXTINCTIONS = "Chiffres et causes : Barnosky et al., Nature, 2011. Positions : modèle PALEOMAP, avec GPlates. Entre deux cartes, les continents sont une estimation.";
