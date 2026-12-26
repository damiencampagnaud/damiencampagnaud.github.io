# Paladin eichwaldi shunnerensis, 3 cm (taille estimée). Forme générale et glabelle relevées sur la photo de P. bedici de la fiche (Commons) : glabelle étroite derrière, gonflée en poire devant, presque au bord ; joues finies en pointes.
# 9 segments, 14 anneaux et 9 côtes à la queue, bord lisse, petits tubercules, grands yeux (voir A-VERIFIER.md). Pattes, antennes et couleurs supposées.
import sys,os
OUTILS,OUT,TX=sys.argv[-3],sys.argv[-2],int(sys.argv[-1]);sys.path[:0]=[os.path.dirname(os.path.abspath(__file__)),OUTILS]
from trilos import *
rond=lambda q:np.sqrt(np.clip(1-q*q,0,1))
def tete(x,y,D,z,f):                                                         # devant de la glabelle en bulbe, petit lobe de chaque côté à l'arrière, anneau de la nuque
    d=np.hypot((x-.385)/.092,y/.131);z=np.maximum(z,.060*np.clip(1-d*d,0,1)**.55);m=y<E.glab_(x)*1.02
    l=np.hypot((x-.196)/.026,(y-.072)/.024);z=z+.010*rond(l);f=f-.007*bosse(l,1.05,.20)*m;z=z+.010*rond((x-.147)/.016)*m;return z,f-.010*bosse(x,.166,.0055)*m
def anneau(t,y,A_,W,pl,z,f):                                                 # anneaux en boudin ; côtes avec un sillon et un bord arrière relevé
    b=rond((t-.52)/.50)*(t>0);return z+(1-pl)*(.013*b-.004)+pl*.008*rond((t-.60)/.42)*ss(1.,.82,y/W)-.010*ss(.88,1.08,t),f-.002*pl*bosse(t,.36,.08)*ss(.95,.75,y/W)
def bout(x,y,D,t,z,f):                                                       # queue : 14 anneaux qui rapetissent, 9 côtes, bord lisse et en pente
    aq=E.axq_(x);q=np.clip(t,0,1)**.92*14.2;a=q%1;k=1-.55*np.clip(t,0,1);an=np.arctan2(np.maximum(y-aq*.55,0),np.maximum(x+.470,1e-3))*5.9;g=ss(aq*1.06,aq*1.06+.016,y)*ss(E.lbq*.85,E.lbq*1.4,D)
    return z+.0060*k*rond((a-.5)/.52)*(y<aq)*(t>0)*(t<.95),f-.005*k*(y<aq)*ss(.18,.03,np.minimum(a,1-a))*(t<.93)-.0085*g*(.5+.5*np.cos(2*np.pi*an))**1.4
class E:
    nom='paladin';taille=3.;xc=.131;xp=-.219;n=9;z0=.050;W=.312;xg=.170;ex=2.08;dome=.090;pente=.22;grain=1.15;efface=(1.,1.,1.)
    large=((-.225,-.12,0,.135),(.226,.250,.260,.256));axe=((-.22,-.1,0,.135),(.076,.086,.091,.094));glab=profil(*((.12,.15,.19,.225,.27,.32,.37,.42,.455,.474),(.097,.095,.090,.080,.084,.104,.124,.128,.106,.074)));glab_=staticmethod(lambda x:np.interp(x,*E.glab))
    arr=staticmethod(lambda y:.131-.014*ss(.09,.125,y)-.185*ss(.236,.312,y)**1.3);rentre=staticmethod(lambda x:1-.070*np.clip((.17-x)/.24,0,1)**1.7);flanc=[(.07,.308),(.0,.300),(-.065,.289)]
    suture=lisse([(.486,.10),(.430,.150),(.345,.152),(.310,.142),(.290,.170),(.240,.184),(.200,.158),(.175,.180),(.140,.235)])
    oeil=(.246,.146,.058,.027,(.975,.222));ho=.020;hoe=.026;crete=0;hg=.046;ha=.032;lb=.030;rebord=.010;sillon=.009;sp=.020;sg=(.262,.305)
    biais=.022;pointe=.42;arrondi=.30;tubercule=0;Wq=.238;qa=-.012;exq=1.72;encoche=0;axq_=staticmethod(lambda x:np.interp(x,*E.axq));axq=profil(*((-.462,-.45,-.39,-.22),(.012,.026,.050,.075)));lbq=.028;plat=.008;nq=14;rq=0;nc=1;rc=0;npq=4;pq=.040;nu=34;nt=38;ntq=44
    plus_t,plus_s,plus_q=staticmethod(tete),staticmethod(anneau),staticmethod(bout);yeux='oeil'
    granule=.0013;fond,sombre,clair,or_,nuit=A(.150,.100,.040),A(.034,.034,.026),A(.40,.29,.11),A(.46,.27,.060),A(.010,.009,.007);patte,branchie=A(.17,.100,.050),A(.24,.115,.08);teinte,reflet=(.050,.034,.020),(.26,.17,.06);rough=.67
trilobite(E,OUT,TX)
