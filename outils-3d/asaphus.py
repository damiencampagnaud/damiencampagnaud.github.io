# Asaphus expansus, 7 cm : 8 segments, tête et queue en demi-cercle, de même taille, sans rebord ni pointes, corps bombé, yeux en cône court (Wikipédia, Asaphus) ;
# proportions relevées sur les fossiles de Tartu (TUG 1706-14, TUG 1744-16) et sur les photos de Commons (Tokyo DSC07747, Vienne 071, ventral). Pattes, antennes et couleurs supposées.
import sys,os
OUTILS,OUT,TX=sys.argv[-3],sys.argv[-2],int(sys.argv[-1]);sys.path[:0]=[os.path.dirname(os.path.abspath(__file__)),OUTILS]
from trilos import *
class E:
    nom='asaphus';taille=7.;xc=.200;xp=-.170;n=8;z0=.050;W=.333;xg=.262;ex=2.05;dome=.100;pente=.27;grain=1.2;efface=(.7,1.,.9)
    large=((-.18,-.05,.1,.21),(.314,.330,.333,.330));axe=((-.18,0,.21),(.098,.112,.114));glab=profil(*((.19,.25,.32,.40,.455,.478),(.104,.086,.078,.108,.112,.090)))
    arr=staticmethod(lambda y:.200+.004*np.clip(y/.333,0,1)**2+.058*(1-np.sqrt(np.clip(1-np.clip((y-.270)/.0635,0,1)**2,0,1))));rentre=None;flanc=[]
    suture=lisse([(.497,.004),(.480,.085),(.440,.150),(.395,.168),(.355,.142),(.325,.176),(.290,.176),(.268,.190),(.240,.235),(.215,.285)])
    oeil=(.318,.158,.032,.027,(.985,.15));ho=.050;hoe=.017;crete=0;hg=.030;ha=.026;lb=.030;rebord=0;sillon=0;sp=.024;sg=()
    biais=.012;pointe=.14;arrondi=.30;tubercule=0;Wq=.318;qa=-.030;exq=2.05;encoche=0;axq=profil(*((-.465,-.45,-.34,-.16),(.030,.040,.066,.096)));lbq=.035;plat=.002;nq=9;rq=.0015;nc=1;rc=0;npq=8;nu=26;nt=26;ntq=20
    yeux='peau'
    granule=.0002;fond,sombre,clair,or_,nuit=A(.185,.075,.030),A(.060,.022,.012),A(.40,.215,.085),A(.44,.25,.10),A(.016,.008,.006);patte,branchie=A(.17,.085,.045),A(.24,.10,.07);teinte,reflet=(.045,.03,.02),(.16,.12,.07);rough=.42
trilobite(E,OUT,TX)
