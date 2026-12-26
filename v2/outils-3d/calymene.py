# Calymene blumenbachii, 5 cm (« souvent 2 à 5 cm »). Relevé sur les photos de Commons : Wren's Nest 6 et 7 (James St. John), Musée d'histoire naturelle de Londres (Captmondo), Calymene blumenbachii 2 (Micktherocktapper) ;
# profil et enroulement d'après C. clavicula et C. celebra, espèces proches. 13 segments, corps très bombé, anneaux gonflés, glabelle en cloche avec trois paires de lobes ronds, bourrelet épais autour de la tête, joues sans pointes, petits yeux perchés,
# queue courte en triangle arrondi qui vient se loger sous le bord de la tête. Pattes et antennes : plan général de C. senaria (Raymond 1920). Couleurs supposées.
import sys,os
OUTILS,OUT,TX=sys.argv[-3],sys.argv[-2],int(sys.argv[-1]);sys.path[:0]=[os.path.dirname(os.path.abspath(__file__)),OUTILS]
from trilos import *
rond=lambda q:np.sqrt(np.clip(1-q*q,0,1))
def lobes(x,y,D,z,f):                                                        # devant bulbeux de la glabelle, anneau de la nuque, sillon le long du bord arrière des joues ; les lobes ronds sont des pièces à part (lobules)
    d=np.hypot((x-.392)/.070,y/.094);z=np.maximum(z*ss(.462,.440,x),.056*np.clip(1-d*d,0,1)**.55);f=f-.014*bosse(d,1.05,.09)*(x>.36)
    for cx,cy,r,m in E.lobules:f=f-.012*bosse(np.hypot(x-cx,y-cy)/r,1.0,.22)
    m=1-ss(.094,.106,y);z=z*(1-m*ss(.232,.226,x))+m*(.034*rond(y/.106)+.013*rond((x-.204)/.024))*ss(.234,.226,x);f=f-.012*bosse(x,.231,.0055)*m;k=x-E.arr(y);f=f-.012*bosse(k,.034,.008)*ss(.100,.125,y)*ss(.30,.27,y);z=z+.007*rond((k-.012)/.018)*ss(.100,.125,y);return z,f
def anneau(t,y,A_,W,pl,z,f):                                                 # anneaux en boudin, un peu renflés aux deux bouts ; côtes bombées creusées d'un sillon
    b=rond((t-.52)/.50)*(t>0);z=z+(1-pl)*(.017*b*(1+.35*bosse(y,A_*.86,A_*.16))-.010*(t<0)-.004)+pl*.0075*rond((t-.52)/.52)*(t>0)*ss(1.,.8,y/W);return z,f-.0035*pl*bosse(t,.40,.07)*ss(.92,.7,y/W)
def bout(x,y,D,t,z,f):                                                       # la queue continue le thorax : six anneaux qui rapetissent
    q=np.clip(t,0,1)*6.2;a=q%1;r=.0105*(1-.55*np.clip(t,0,1))*rond((a-.5)/.52)*(y<E.axq0(x))*(t>.0)*(t<.93);aq=E.axq0(x);an=np.arctan2(np.maximum(y-aq*.5,0),np.maximum(x+.488,1e-3))*4.4;g=ss(aq*1.05,aq*1.05+.02,y)*ss(.006,.030,D);k=an%1;return z+r+.008*(.5-.5*np.cos(2*np.pi*k))**.7*g,f-.006*(y<aq)*ss(.12,.02,np.minimum(a,1-a))*(t<.9)-.004*g*ss(.16,.02,np.minimum(k,1-k))
class E:
    nom='calymene';taille=5.;xc=.185;xp=-.335;n=13;z0=.040;W=.315;xg=.168;ex=2.08;dome=.108;pente=.21;grain=1.1;enroule=(.155,.80);efface=(1.,1.1,1.)
    large=((-.34,-.28,-.18,-.05,.08,.19),(.200,.222,.250,.268,.278,.280));axe=((-.34,-.2,0,.19),(.066,.080,.094,.100));glab=profil(*((.17,.225,.245,.285,.335,.375,.42,.455,.476),(.100,.098,.076,.060,.062,.074,.088,.080,.060)))
    arr=staticmethod(lambda y:.185-.050*ss(.13,.30,y)+.028*(1-np.sqrt(np.clip(1-np.clip((y-.240)/.0752,0,1)**2,0,1))));rentre=None;flanc=[]
    suture=lisse([(.497,.085),(.455,.125),(.405,.150),(.383,.168),(.360,.164),(.342,.190),(.31,.235),(.25,.275),(.17,.312)])
    oeil=(.362,.168,.024,.015,(.97,.24));ho=.026;hoe=.011;crete=0;hg=.046;ha=.024;lb=.036;rebord=.017;sillon=.013;sp=.022;sg=()
    biais=.012;pointe=.30;arrondi=.46;tubercule=0;Wq=.196;qa=-.022;exq=1.75;encoche=0;axq=profil(*((-.482,-.47,-.42,-.33),(.014,.026,.044,.066)));axq0=staticmethod(lambda x:np.interp(x,*E.axq));lbq=.012;plat=0;nq=1;rq=0;nc=1;rc=0;lobules=((.284,.092,.042,-.36),(.354,.090,.027,-.30),(.402,.089,.014,-.05));npq=4;pq=.024;nu=36;nt=38;ntq=30
    plus_t,plus_s,plus_q=staticmethod(lobes),staticmethod(anneau),staticmethod(bout);yeux='peau'
    granule=.0007;fond,sombre,clair,or_,nuit=A(.130,.066,.044),A(.040,.023,.024),A(.36,.160,.065),A(.50,.255,.090),A(.010,.007,.007);patte,branchie=A(.17,.085,.050),A(.24,.10,.08);teinte,reflet=(.06,.05,.045),(.16,.12,.06);rough=.40
trilobite(E,OUT,TX)
