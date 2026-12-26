# Isotelus rex, 72 cm (modèle en décimètres) : holotype de 72 cm de long, 40 de large, 7 de haut à l'arrière de la tête ; 8 segments ; tête et queue lisses, sillons presque effacés, pas de pointes
# aux joues chez l'adulte (Rudkin et al. 2003, Wikipédia) ; proportions relevées sur le moulage de la fiche. 26 paires de pattes : minimum connu chez Isotelus maximus. Antennes et couleurs supposées.
import sys,os
OUTILS,OUT,TX=sys.argv[-3],sys.argv[-2],int(sys.argv[-1]);sys.path[:0]=[os.path.dirname(os.path.abspath(__file__)),OUTILS]
from trilos import *
class E:
    nom='isotelus';taille=7.2;xc=.150;xp=-.185;n=8;z0=.036;W=.278;xg=.215;ex=1.92;dome=.046;pente=.20;grain=1.7;efface=(.30,.75,.22)
    large=((-.19,-.05,.08,.16),(.258,.268,.274,.275));axe=((-.19,0,.16),(.112,.126,.128));glab=profil(*((.14,.21,.29,.38,.44,.468),(.120,.104,.096,.116,.106,.080)))
    arr=staticmethod(lambda y:.150+.004*np.clip(y/.278,0,1)**2+.060*(1-np.sqrt(np.clip(1-np.clip((y-.215)/.0635,0,1)**2,0,1))));rentre=None;flanc=[]
    suture=lisse([(.498,.003),(.470,.060),(.430,.108),(.385,.128),(.340,.128),(.312,.160),(.270,.160),(.240,.160),(.205,.195),(.170,.232)])
    oeil=(.300,.146,.036,.024,(.975,.22));ho=.024;hoe=.015;crete=0;hg=.014;ha=.014;lb=.045;rebord=.0025;sillon=.0035;sp=.022;sg=()
    biais=.014;pointe=.18;arrondi=.30;tubercule=0;Wq=.262;qa=-.030;exq=1.80;encoche=0;axq=profil(*((-.40,-.38,-.30,-.18),(.045,.060,.088,.110)));lbq=.048;plat=.004;nq=1;rq=0;nc=1;rc=0;npq=14;pq=.0195;nu=26;nt=28;ntq=24
    yeux='peau'
    granule=-.0003;fond,sombre,clair,or_,nuit=A(.110,.092,.072),A(.040,.032,.028),A(.30,.205,.085),A(.36,.215,.070),A(.010,.008,.007);patte,branchie=A(.15,.085,.045),A(.22,.09,.065);teinte,reflet=(.05,.045,.03),(.17,.15,.08);rough=.40
trilobite(E,OUT,TX)
