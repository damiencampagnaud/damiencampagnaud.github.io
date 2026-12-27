import sys;sys.path.insert(0,sys.argv[-1]);from neo_commun import *
# Australopithecus de Sterkfontein : jambes un peu plus longues que les bras
hominine('littlefoot',sys.argv[-1]+'/out',1.25,
 torse=((.51,.008,.178,1.15),(.56,.022,.215,1.08),(.61,.036,.238,1.04),(.67,.024,.232,1.08),(.74,.012,.224,1.1),(.79,.03,.19,1.1)),
 jambe=((.5,.006,.172,.72),(.42,.016,.176,.7),(.35,.024,.172,.7),(.29,.036,.156,.74),(.24,.026,.139,.78),(.2,.016,.129,.8),(.16,.02,.124,.78),(.12,.026,.116,.8),(.075,.028,.117,.85)),
 arriere=.062,brow=(.241,1.174),oeil=(.224,1.156),nez=(.254,1.124),levres=(.263,1.086),menton=(.23,1.049),oreille=(.14,1.156),
 epaule=(.08,.985),coude=(.105,.75),poignet=(.137,.515),doigts=.385)
