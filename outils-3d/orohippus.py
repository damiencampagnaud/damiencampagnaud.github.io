# Orohippus, 30 cm au garrot. Silhouette et pattes mesurées de profil sur le squelette du musée de New York (« Orohippus pumilus - AMNH - DSC06339 », Commons, CC0), dos bombé et croupe plus haute que le garrot ; tête et doigts vérifiés sur celui de Washington (« Orohippus pumilus - National Museum of Natural History », Commons, domaine public) et sur Hyracotherium vasacciense (Commons, CC BY 2.0).
# Quatre doigts devant, trois derrière, chacun avec un petit sabot ; coussinet sous le pied. Cou un peu redressé par rapport au montage. Pelage, taches, crinière courte, oreilles et touffe de la queue : supposés.
import sys,os
OUTILS,OUT,H=sys.argv[-3],sys.argv[-2],float(sys.argv[-1]);sys.path[:0]=[os.path.dirname(os.path.abspath(__file__)),OUTILS]
from bipede import *
E=.204;U=.70;s=Bete(-.17,3.02,.36,-.03,2.10,H,U);deux=(1,-1);SABOT=(0,0,1);CRIN=(0,1,0)
corps=croupe([(.03,1.41,1.16,.07),(.11,1.50,1.05,.145),(.25,1.565,1.02,.195),(.43,1.605,1.03,.210),(.66,1.615,1.03,.210),(.90,1.600,1.00,.220),(1.15,1.560,.945,.235),(1.40,1.515,.865,.240),(1.62,1.485,.815,.230),(1.80,1.455,.830,.198),(1.93,1.42,.915,.150),(2.02,1.38,1.04,.10)],0.1,0.14)
s.chain([tb(x,t,b,w) for x,t,b,w in corps],k=.05,n=6);cou=[(1.76,0,1.22,.215,.78),(1.94,0,1.335,.168,.76),(2.09,0,1.44,.140,.76),(2.21,0,1.555,.115,.80),(2.30,0,1.64,.105,.85)];s.chain(cou,k=.06,n=6);Q=axe([(x,0,(t+b)/2,(t-b)/2) for x,t,b,w in corps[:9]]+[c[:4] for c in cou[1:]],8)
AR,AV=((.36,.125,1.23),(.56,.180,.90),(.20,.160,.53)),((1.755,.140,.98),(1.63,.172,.67),(1.70,.160,.345))
m_=lambda P,y:tuple((a,b*y,c) for a,b,c in P)
def pied(b,cap,D):                                               # boule du pied ; D : doigts (angle, longueur, hauteur en plus), du dedans vers le dehors
    x,y,z=b;sg=np.sign(y);s.ell((x+.026,y,.054),(.050,.034,.032),k=.045)
    for a,l,up in D:
        a_=cap+sg*math.radians(a);d=A(math.cos(a_),math.sin(a_),0);p=lambda v,h,r:(x+d[0]*v*l,y+sg*a*.00100+d[1]*v*l,h+up,r);s.chain([p(-.01,z,.030),p(.050,.072,.0205),p(.092,.042,.0180)],k=.012,n=4)
        s.chain([p(.106,.036,.0190),p(.128,.024,.0205),p(.158,.010,.0105)],SABOT,.005,4)
for y in deux:
    s.membre(m_(AR,y),(.200,.155,.098,.082,.047,.045));fesse(s,m_(AR,y),.185);s.membre(m_(AV,y),(.135,.108,.070,.058,.040,.041))
    s.chain([(.60,y*.15,1.20,.10),(.60,y*.18,1.00,.09)],k=.09);s.chain([(.23,y*.160,.545,.040),(.178,y*.160,.575,.029),(.162,y*.160,.605,.019)],k=.03)      # croupe, cuisse, talon
    s.chain([(1.64,y*.120,1.36,.055),(1.72,y*.150,1.14,.090),(1.77,y*.148,.98,.090)],k=.07);s.chain([(1.62,y*.180,.69,.055),(1.565,y*.178,.735,.034)],k=.03)                                                   # omoplate, coude
    s.chain([(.20,y*.160,.53,.045),(.225,y*.160,.40,.035),(.255,y*.160,.24,.033),(.275,y*.160,.125,.043)],k=.02,n=5);s.chain([(1.70,y*.160,.345,.041),(1.708,y*.160,.24,.031),(1.720,y*.160,.120,.041)],k=.02,n=5)
    pied((.275,y*.160,.110),.04,((-17,.86,.006),(0,1.,0),(17,.86,.006)));pied((1.720,y*.160,.105),.05,((-18,.84,.006),(-1,1.,0),(16,.88,.005),(34,.68,.020)))
s.chain([(0.17,0,1.40,.062),(0.09,0,1.36,.043),(0.035,0,1.24,.033),(0.015,0,1.08,.031),(0.015,0,.94,.041),(0.025,0,.82,.043),(0.038,0,.71,.012)],k=.03,n=6)
# ---------- tête : 0 = articulation de la mâchoire, 1 = bout du museau
t=Tete(s,(2.36,0,1.625),.585,.44,0,(0,0));L=t.L
t.X=(-.16,-.05,.10,.25,.40,.55,.70,.85,.95,1.0);t.TO=(.235,.285,.300,.290,.255,.215,.180,.152,.122,.085);t.WI=(.105,.150,.168,.162,.130,.102,.086,.080,.074,.052);LI=(-.02,-.03,-.04,-.05,-.055,-.060,-.066,-.072,-.076,-.070)
t.ch([(x,0,(a+b)/2,(a-b)/2,2*w/(a-b)) for x,a,w,b in zip(t.X,t.TO,t.WI,LI)],k=.05,n=6)
t.ch([(x,0,(a+b)/2,(a-b)/2,2*w/(a-b)) for x,a,b,w in((-.02,.0,-.225,.110),(.10,-.02,-.255,.122),(.25,-.03,-.228,.108),(.40,-.04,-.190,.088),(.55,-.050,-.165,.073),(.70,-.055,-.152,.064),(.84,-.062,-.146,.058),(.93,-.068,-.130,.044))],k=.035,n=6)
t.el((.985,0,-.015),(.050,.056,.060),k=.03);t.el((.905,0,-.118),(.050,.044,.034),k=.03)
for y in deux:
    t.el((.09,y*.098,-.095),(.150,.050,.135),k=.05);t.ch([(.47,y*.106,.040,.036),(.32,y*.136,.052,.040),(.16,y*.148,.070,.040),(.0,y*.135,.09,.036)],k=.055);t.ch([(.56,y*.072,-.020,.050),(.40,y*.092,-.010,.066),(.24,y*.108,-.005,.080)],k=.06)      # joue, pommette
    t.ch([(1.06,y*.030,-.070,.013),(1.00,y*.058,-.070,.013),(.93,y*.078,-.072,.015),(.82,y*.084,-.067,.014)],k=.012,cut=True)               # fente des lèvres
    t.ch([(1.012,y*.036,.050,.020),(.985,y*.062,.072,.018),(.955,y*.078,.088,.012)],GUEULE,.012,4,True);t.ch([(1.0,y*.052,.098,.016),(.955,y*.066,.112,.018),(.90,y*.064,.10,.018)],k=.022)      # narine en virgule
    l_=A(-.12,y*.48,.90);l_/=np.linalg.norm(l_);n_=A(.80,y*.62,0);n_-=l_*(n_@l_);n_/=np.linalg.norm(n_);R_=np.stack([n_,np.cross(l_,n_),l_],1);b=t.w(-.085,y*.108,.215)      # oreilles en feuille
    s.chain([(*b,.044),(*(b+l_*.05),.038)],k=.025);s.ell(tuple(b+l_*.135),(.026,.068,.120),k=.018,rot=R_);s.chain([(*(b+l_*.19),.030),(*(b+l_*.265),.010)],k=.02,n=3);s.ell(tuple(b+l_*.145+n_*.026),(.026,.050,.096),GUEULE,.008,R_,True)
t.nar=(.985,.060,.070,.022);t.oeil(.330,.160,.158,.052)
crin=[tuple(t.w(-.06,0,.275))+(.022,.8),tuple(t.w(-.17,0,.265))+(.044,.42),(2.155,0,1.690,.052,.36),(2.03,0,1.585,.052,.36),(1.90,0,1.510,.046,.40),(1.76,0,1.470,.030,.55)];s.chain(crin,CRIN,.014,7)
# ---------- os
for n in(('bassin',(.20,0,1.32),(.74,0,1.32),'',.25),('torse',(.74,0,1.30),(1.72,0,1.18),'bassin',.27),('cou1',(1.84,0,1.27),(2.05,0,1.42),'torse',.16),('cou2',(2.05,0,1.42),(2.26,0,1.62),'cou1',.12),('tete',tuple(t.w(-.05,0,.14)),tuple(t.w(.95,0,.05)),'cou2',.105),('queue1',(0.15,0,1.40),(0.03,0,1.20),'bassin',.05),('queue2',(0.03,0,1.20),(0.03,0,.75),'queue1',.05)):s.os(*n)
s.os('machoire',tuple(t.w(.14,0,-.20)),tuple(t.w(.92,0,-.135)),'tete',.038)
s.os('oreille',tuple(t.w(-.09,.15,.27)),tuple(t.w(-.13,.28,.62)),'tete',.036,True)
for noms,P,b,pa,R in((('cuisse','jambe','canon','pied'),AR,(.275,.160,.125),'bassin',(.19,.095,.055,.05)),(('epaule','avantbras','canonav','main'),AV,(1.720,.160,.120),'torse',(.14,.075,.05,.05))):
    a,g,c=P;s.os(noms[0],a,g,pa,R[0],True);s.os(noms[1],g,c,noms[0],R[1],True);s.os(noms[2],c,b,noms[1],R[2],True);s.os(noms[3],b,(b[0]+.14,b[1],.03),noms[2],R[3],True)
FO,SO,CL,NO,TA=A(.265,.118,.044),A(.090,.040,.018),A(.560,.400,.235),A(.020,.014,.011),A(.640,.450,.255)
def peau_(V,N,mat):
    s.u=U;n_=len(V);gu,cr,co=[np.clip(m,0,1) for m in mat.T];co=ss(.35,.65,co);x,y,z=V.T;ay=np.abs(y);sg=np.sign(y);lx,ly,lz=t.loc(V);D,K,JO,JU,AT=reperes(s,V);n=lambda q,o=3,g=1:fbm(V*q,o,g)
    bd=np.full(n_,1e9);h=np.zeros(n_);arc=np.zeros(n_);l0=0.
    for a,b in zip(Q[:-1],Q[1:]):v=(b-a)[[0,2]];l=float(np.linalg.norm(v))+1e-9;v/=l;tt=np.clip(((x-a[0])*v[0]+(z-a[2])*v[1])/l,0,1);r=a[3]+tt*(b[3]-a[3]);dx,dz=x-a[0]-tt*l*v[0],z-a[2]-tt*l*v[1];d=np.hypot(dx,dz)/r;m=d<bd;bd=np.where(m,d,bd);h=np.where(m,.5+.5*(dz*v[0]-dx*v[1])/r,h);arc=np.where(m,l0+tt*l,arc);l0+=l
    f1,f2,f3=n(6,4,1),n(34,3,5),n(2.4,3,3);te=ss(-.26,-.06,lx)*ss(-.45,-.35,lz);mb=ss(1.75,1.15,D)*ss(.12,.45,K)*(1-te);ex_=ss(1.02,1.14,bd)*(1-te)*(z<np.interp(x,Q[:,0],Q[:,2]))*(x>.02)*ss(1.86,1.76,x);K=np.where(mb>.05,K,0);K=np.where(z<.17,2.6,K);K=np.maximum(K,1.5*ex_*(z<.80));mb=np.maximum(np.maximum(mb,ex_),(z<.40)*1.);pe=(1-gu)*(1-co);cou_=ss(1.72,1.95,x)*(1-te)
    def meche(d,k):d=A(*d);d/=np.linalg.norm(d);q=V@d;return fbm((V-q[:,None]*d)*78+(q*7)[:,None]*d+1.6*A(1,.5,1)*(n(5,2,k+40)-.5)[:,None],3,k)
    st=meche((-1,0,-.38),11);st=st*(1-cou_)+meche((-.62,0,-.78),12)*cou_;st=st*(1-mb)+meche((.08,0,-1),13)*mb;st=st*(1-te)+meche(t.R@A(-1,0,.12),14)*te;st=st*(1-cr)+meche((-.35,0,1),15)*cr      # sens du poil
    cu=(x<.03)*(z<1.36);st=st*(1-cu)+meche((0,0,-1),16)*cu
    c=np.broadcast_to(FO,(n_,3)).copy();c=mel(c,SO,ss(.62,1.0,h+.30*(f1-.5))*.72*(1-te)*(1-mb));c=mel(c,A(.340,.150,.050),np.exp(-((h-.48+.2*(f3-.5))/.16)**2)*.55*(1-te)*(1-mb))
    c=mel(c,CL,ss(.24,.05,h+.20*(f1-.5))*ss(.46,.62,x)*.92*(1-te)*(1-mb));dd=ay-.17;c=mel(c,CL,mb*ss(.15,.6,-N[:,1]*sg)*ss(1.55,.9,K)*.70)                              # ventre, gorge et dedans des pattes clairs
    a=arc/.120;b=(h-.50)/.135;d,q=centres(np.stack([a+.5*np.floor(b)+.35*(f1-.5),b+.30*(n(8,3,23)-.5),0*a+.5],1),3,.42);ta=ss(.36,.22,d*(.92+.3*q))*ss(.50,.58,h)*ss(.99,.93,h)*ss(.10,.22,arc)*ss(1.80,1.52,arc)*(1-mb)*(1-te);c=mel(c,TA,ta*.68)      # rangées de taches pâles
    c=mel(c,NO*1.6,ss(.034,.014,ay)*ss(.90,.97,h)*(1-te)*.88);c=mel(c,NO*1.5,cr*.95);c=mel(c,NO*1.5,ss(1.02,.84,z)*(x<0)*(z>.6))                      # raie du dos, crinière, bout de la queue
    c=mel(c,SO*.75,mb*ss(1.35,2.05,K+.25*(f1-.5))*.88);c=mel(c,CL,mb*ss(2.62,2.72,K)*ss(.5,.9,f2)*.0)
    # tête : chanfrein sombre, tour de l'oeil et joues clairs, museau clair, nez noir
    ex,ey,ez,er=t.ye;lh=np.interp(lx,t.X,t.TO);al=np.abs(ly);c=mel(c,SO,te*ss(.72,.98,lz/lh+.15*(f1-.5))*ss(.95,.80,lx)*.80);c=mel(c,CL,te*ss(.03,-.10,lz+.05*(f1-.5))*ss(.62,.30,lx)*.60);c=mel(c,CL,te*np.exp(-(np.hypot((lx-ex)/2.1,(lz-ez-.004)/1.75)/er)**4)*.75)
    c=mel(c,CL*1.05,te*ss(.72,.86,lx)*.88);nz=te*ss(.925,.975,lx+.25*(lz-.05))*ss(-.040,-.015,lz);c=mel(c,NO*1.5,nz*.95);c=mel(c,NO*1.3,te*np.exp(-(np.hypot((lx-ex)/1.42,(lz-ez)/1.10)/er)**6)*.95);c=mel(c,NO*1.6,te*np.exp(-(np.hypot(lx-ex-1.55*er,lz-ez+.45*er)/(er*.42))**2)*.8)
    li=te*ss(.018,.007,np.abs(lz-np.interp(lx,t.X,LI)))*ss(.66,.72,lx);c=mel(c,NO*1.5,li*.85)
    ore=ss(.24,.33,lz)*(lx<.12)*(np.abs(ly)>.07);c=mel(c,SO,ore*pe*ss(.40,.62,lz)*.75);poil=pe*(1-nz)
    c=c*(1-poil+poil*(.52+.96*st))[:,None]*(.80+.40*f2)[:,None];c=mel(c,A(.330,.170,.115)*(.6+.8*f2)[:,None],gu*(lz>.15)*.95);c=mel(c,A(.012,.008,.007),gu*(lz<.15)*.95)
    ks=mel(np.broadcast_to(A(.040,.031,.025),(n_,3)),A(.014,.012,.010),f1);c=c*(1-co[:,None])+ks*(.7+.6*f2)[:,None]*co[:,None]
    dep=poil*(.0105*(st-.5)*(1-.45*te)*(1+1.4*cr+.6*cu)+.006*(f1-.5)*(1-te))-.004*nz*pli(lx/.016,.25)*.4
    s.u=U*E;return c,dep,.12*pe,.9*pe
s.u=U*E
finit(s,'orohippus',peau_,1.25*E,OUT,H>.0080,lambda c:t.loc(c/E)[0]>-.20,tris=30000,rough=.86,ombre=.25,relief=.0012,grain=(150.,260.),iris=(.060,.026,.012),pupille=(1.45,.62),teteuv=1.7,post=lambda V:V*E)
