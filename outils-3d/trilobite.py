# Elrathia kingii, 6 cm : contours, glabelle, yeux et sutures relevés sur les photos de Commons (ElrathiakingiUtahWheelerCambrian, Elrathia_kingii_growth_series).
# 13 segments, queue à 4 anneaux avec une encoche au bord arrière (Wikipédia). Pattes, antennes et couleurs supposées (pattes : plan général des trilobites, schéma de Junnn11).
import sys,os
OUTILS,OUT,TX=sys.argv[-3],sys.argv[-2],int(sys.argv[-1]);sys.path[:0]=[os.path.dirname(os.path.abspath(__file__)),OUTILS]
from trilos import *
class E:
    nom='trilobite';taille=6.;xc=.19;xp=-.352;n=13;z0=.050;W=.352;xg=.20;ex=2.12;dome=.052;pente=.17;grain=1.
    large=((-.36,-.29,-.18,-.05,.08,.19),(.205,.243,.292,.322,.328,.320));axe=((-.36,-.2,0,.19),(.046,.060,.072,.078));glab=((.18,.24,.32,.375,.395),(.083,.079,.066,.052,.035))
    arr=staticmethod(lambda y:.19+.012*np.clip(y/.25,0,1)-.135*ss(.245,.352,y)**1.35);rentre=staticmethod(lambda x:1-.045*np.clip((.20-x)/.13,0,1)**1.6);flanc=[(.12,.348),(.055,.337)]
    suture=[(.5,.150),(.44,.165),(.375,.128),(.345,.150),(.315,.152),(.30,.135),(.262,.185),(.235,.235),(.20,.262)]
    oeil=(.335,.128,.030,.017,(.985,.17));ho=.020;crete=.372;hg=.030;ha=.024;lb=.034;rebord=.005;sillon=.007;sp=.020;sg=(.255,.292,.330)
    biais=.020;pointe=.62;arrondi=.10;tubercule=0;Wq=.205;qa=-.018;exq=2.15;encoche=.013;axq=((-.462,-.45,-.40,-.34),(.020,.032,.038,.046));lbq=.018;plat=.004;nq=4;rq=.0050;nc=15;rc=.0045;npq=3;nu=26;nt=26;ntq=14
    yeux='peau'                                                              # yeux dans le même maillage : fige() ne copie que lui pour semer d'autres Elrathia
    granule=.0006;fond,sombre,clair,or_,nuit=A(.125,.070,.032),A(.038,.021,.016),A(.40,.27,.12),A(.36,.185,.055),A(.010,.007,.006);patte,branchie=A(.17,.085,.045),A(.24,.10,.075);teinte,reflet=(.06,.05,.045),(.15,.11,.05);rough=.58
trilobite(E,OUT,TX)
