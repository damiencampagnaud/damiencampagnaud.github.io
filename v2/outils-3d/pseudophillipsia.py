# Pseudophillipsia qinglongensis, 3 cm (taille estimée). Forme relevée sur la photo de P. artiensis de la fiche (Jonathan Chen, Commons), espèce voisine : gros lobe rond et lisse à l'avant de la tête, trois petits lobes derrière,
# yeux en tourelle entourés de sillons ronds, joues prolongées en lames jusqu'au 5e segment, rangées de petits nodules sur les anneaux. 9 segments, 25 anneaux et 12 côtes à la queue (voir A-VERIFIER.md). Pattes, antennes et couleurs supposées.
import sys,os
OUTILS,OUT,TX=sys.argv[-3],sys.argv[-2],int(sys.argv[-1]);sys.path[:0]=[os.path.dirname(os.path.abspath(__file__)),OUTILS]
from trilos import *
rond=lambda q:np.sqrt(np.clip(1-q*q,0,1))
perles=lambda y,pas:ss(.15,.95,.5+.5*np.cos(2*np.pi*(y/pas-.5)))              # nodules en travers d'un anneau
def tete(x,y,D,z,f):
    d=np.hypot((x-.354)/.119,y/.142);z=np.maximum(z,.074*np.clip(1-d*d,0,1)**.55)                                                                                        # gros lobe avant
    m=y<E.glab_(x)*1.05;z=z-.018*ss(.250,.232,x)*ss(.178,.190,x)*(y<.112);l=np.hypot((x-.212)/.024,(y-.078)/.027);k=np.hypot((x-.210)/.020,y/.042);z=z+.022*rond(l)+.018*rond(k);f=f-.006*bosse(np.minimum(l,k),1.05,.16)*(y<.115)      # deux lobes latéraux, un au milieu
    z=z+.012*rond((x-.156)/.021)*(y<.105);f=f-.009*bosse(x,.181,.0055)*(y<.108)+.0030*bosse(x,.150,.007)*perles(y,.024)*(y<.092)                                           # anneau de la nuque
    ex,ey,el,ew,_=E.oeil;q=np.hypot((x-ex)/1.15,(y-ey));f=f-(.0050*bosse(q,.053,.0045)+.0028*bosse(q,.066,.0040))*(y>E.glab_(x)*1.02);return z,f                              # sillons ronds autour de l'oeil
def anneau(t,y,A_,W,pl,z,f):
    b=rond((t-.52)/.50)*(t>0);return z+(1-pl)*(.014*b-.004)+pl*.0105*rond((t-.58)/.46)*ss(1.,.80,y/W)-.014*ss(.84,1.08,t),f+(1-pl)*.0032*bosse(t,.62,.15)*perles(y,.024)*(y<A_*.92)-.002*pl*bosse(t,.30,.07)*ss(.95,.75,y/W)
def bout(x,y,D,t,z,f):                                                       # 25 anneaux garnis de nodules, 12 côtes effacées vers le bord, bourrelet au bord
    aq=E.axq_(x);T=np.clip(t,0,1);q=T**.90*25.2;a=q%1;k=1-.55*T;an=np.arctan2(np.maximum(y-aq*.55,0),np.maximum(x+.476,1e-3))*7.9;g=ss(aq*1.05,aq*1.05+.016,y)*ss(E.lbq*.9,E.lbq*1.9,D);u=(y<aq)*(t>0)*(t<.95)
    return z+.004*bosse(D,.007,.006),f+u*k*(.0062*rond((a-.5)/.50)-.0052+.0034*bosse(a,.55,.22)*perles(y,.0195*(1-.45*T))*(y<aq*.9))-.0060*g*(.5+.5*np.cos(2*np.pi*an))**1.4
class E:
    nom='pseudophillipsia';taille=3.;xc=.140;xp=-.170;n=9;z0=.050;W=.374;xg=.175;ex=2.0;dome=.098;pente=.20;grain=1.1;efface=(.9,1.,1.)
    large=((-.18,-.10,0,.145),(.256,.268,.274,.268));axe=((-.18,-.10,0,.145),(.088,.095,.100,.102));glab=profil(*((.10,.14,.185,.212,.238,.28,.33,.38,.425,.457,.474),(.105,.105,.103,.098,.090,.110,.135,.140,.122,.086,.045)));glab_=staticmethod(lambda x:np.interp(x,*E.glab))
    arr=staticmethod(lambda y:.140-.014*ss(.10,.14,y)-.180*ss(.268,.374,y)**1.15);rentre=staticmethod(lambda x:1-.055*np.clip((.17-x)/.22,0,1)**1.6);flanc=[(.08,.372),(.02,.367),(-.035,.357)]
    suture=lisse([(.474,.140),(.410,.156),(.345,.144),(.312,.138),(.300,.178),(.255,.192),(.208,.176),(.185,.182),(.145,.225)])
    oeil=(.248,.150,.046,.030,(.965,.262));ho=.027;hoe=.027;crete=0;hg=.040;ha=.034;lb=.025;rebord=.012;sillon=.010;sp=.020;sg=(.285,.322,.356)
    biais=.018;pointe=.40;arrondi=.30;tubercule=0;Wq=.250;qa=-.012;exq=1.86;encoche=0;axq_=staticmethod(lambda x:np.interp(x,*E.axq));axq=profil(*((-.474,-.458,-.39,-.17),(.010,.028,.055,.088)));lbq=.024;plat=.004;nq=25;rq=0;nc=1;rc=0;npq=6;pq=.042;nu=36;nt=40;ntq=40
    plus_t,plus_s,plus_q=staticmethod(tete),staticmethod(anneau),staticmethod(bout);yeux='oeil'
    granule=.0005;fond,sombre,clair,or_,nuit=A(.088,.104,.108),A(.024,.032,.040),A(.36,.34,.25),A(.42,.235,.095),A(.008,.010,.012);patte,branchie=A(.15,.110,.080),A(.22,.115,.09);teinte,reflet=(.045,.036,.030),(.22,.17,.09);rough=.60
trilobite(E,OUT,TX)
