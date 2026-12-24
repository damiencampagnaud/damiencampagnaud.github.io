import sys;sys.path.insert(0,sys.argv[-1]);from neo_commun import *
# Australopithecus afarensis : jambes courtes, pied au gros orteil aligné
hominine('lucy',sys.argv[-1]+'/out',1.1,
 torse=((.5,.012,.172,1.25),(.55,.022,.195,1.2),(.6,.038,.226,1.12),(.66,.034,.227,1.12),(.73,.03,.226,1.15),(.79,.05,.2,1.12)),
 jambe=((.485,.012,.168,.72),(.42,.02,.168,.7),(.35,.034,.168,.7),(.29,.045,.16,.74),(.24,.044,.152,.78),(.2,.034,.136,.8),(.16,.032,.133,.78),(.12,.038,.124,.8),(.075,.042,.119,.85)),
 arriere=.081,brow=(.255,1.042),oeil=(.238,1.022),nez=(.272,.99),levres=(.283,.96),menton=(.25,.92),oreille=(.15,1.02),
 epaule=(.1,.865),coude=(.125,.655),poignet=(.158,.45),doigts=.325)
