# Asaphiscus wheeleri, 8 cm : corps 1,5 fois plus long que large, tête 40 %, 9 segments à bouts arrondis, queue 30 % à large rebord plat (Wikipédia) ;
# glabelle, yeux et sutures relevés sur les photos de Commons (Asaphiscus_wheeleri_red_CRF et _grey_CRF). Pattes, antennes et couleurs supposées.
import sys,os
OUTILS,OUT,TX=sys.argv[-3],sys.argv[-2],int(sys.argv[-1]);sys.path[:0]=[os.path.dirname(os.path.abspath(__file__)),OUTILS]
from trilos import *
class E:
    nom='asaphiscus';taille=8.;xc=.105;xp=-.20;n=9;z0=.046;W=.335;xg=.19;ex=2.0;dome=.050;pente=.19;grain=1.25
    large=((-.21,-.12,0,.11),(.268,.292,.308,.310));axe=((-.21,-.05,.11),(.070,.086,.100));glab=((.09,.17,.27,.35,.392),(.112,.106,.088,.066,.040))
    arr=staticmethod(lambda y:.105+.006*np.clip(y/.335,0,1)**2+.074*(1-np.sqrt(np.clip(1-np.clip((y-.275)/.0605,0,1)**2,0,1))));rentre=None;flanc=[]
    suture=[(.5,.150),(.45,.158),(.40,.150),(.345,.140),(.315,.168),(.275,.185),(.235,.172),(.215,.185),(.185,.245),(.155,.285)]
    oeil=(.275,.158,.040,.022,(.985,.12));ho=.021;crete=0;hg=.036;ha=.030;lb=.046;rebord=.005;sillon=.009;sp=.024;sg=(.185,.235,.285)
    biais=.018;pointe=.55;arrondi=.42;tubercule=0;Wq=.268;qa=-.030;exq=2.0;encoche=0;axq=((-.425,-.41,-.32,-.19),(.032,.044,.054,.069));lbq=.052;plat=.014;nq=6;rq=.0022;nc=14;rc=.0016;npq=6;nu=26;nt=28;ntq=20
    yeux='oeil'
    granule=.0004;fond,sombre,clair,or_,nuit=A(.065,.100,.095),A(.018,.032,.038),A(.30,.33,.22),A(.27,.21,.095),A(.006,.009,.011);patte,branchie=A(.12,.10,.065),A(.20,.10,.085);teinte,reflet=(.05,.055,.05),(.12,.14,.08);rough=.56
trilobite(E,OUT,TX)
