# Allopleuron hofmanni, carapace de 1,4 m. Squelettes montés de Bruxelles (E. Solà, CC BY 3.0 ; Metalerke, CC BY 3.0 ; Ghedoghedo, CC BY-SA 3.0) et de Maastricht, crâne de Rotterdam (Ghedoghedo, CC BY-SA 4.0), tous sur Commons :
# plaque centrale à carène, huit paires de côtes libres, anneau au bord, crâne haut et bombé, museau court. Pas d'écailles de corne mais une peau épaisse (Scheyer 2007) ; balanes possibles sur la carapace (Janssen et al. 2013).
# Supposés : longueur des palettes, chair, bec, queue, couleurs.
import sys,os
OUTILS,OUT,H=sys.argv[-3],sys.argv[-2],float(sys.argv[-1]);sys.path[:0]=[os.path.dirname(os.path.abspath(__file__)),OUTILS]
from bipede import *
from mosasaures import lame,plan
U=.50;LO=Loupe((1.540,0,.062),(1.600,0,.110),1.9,1.39,1.52);s=Bete(-.26,2.30,1.17,-.40,.46,H,U);deux=(1,-1);CARA,BALA=(0,1,0),(0,0,1)
XW=(0,.02,.06,.13,.25,.40,.58,.78,.95,1.10,1.20,1.28,1.34,1.38,1.40);WW=(.02,.075,.135,.205,.295,.372,.432,.468,.474,.452,.405,.332,.250,.170,.105)
XZ=(0,.10,.25,.50,.80,1.05,1.25,1.40);ZH=(.030,.080,.138,.205,.240,.232,.192,.140);ZR=(.020,.014,.004,-.012,-.022,-.006,.030,.070);ZL=(-.010,-.050,-.098,-.150,-.178,-.172,-.140,-.090)
XF=np.linspace(-.1,1.5,641)
def li(X,P,l=41):q=np.interp(XF,X,P);n=np.hanning(l);return np.convolve(np.pad(q,l//2,mode='edge'),n/n.sum(),'valid')
WL,HL,RL,BL=li(XW,WW,25),li(XZ,ZH,91),li(XZ,ZR,91),li(XZ,ZL,91);f_=lambda x,P:np.interp(x,XF,P)
def dessin(x,y):                                                 # ce que l'os dessine sous la peau : plaque centrale, côtes, anneau, carène
    a=np.abs(y);w=f_(x,WL);c=x+a*(.06+.62*ss(1.0,.15,x));v=(c-.045)/.142;co=np.abs(v-np.round(v));cr=ss(.40,.13,co)                 # une côte tous les 14 cm, de plus en plus couchée vers l'arrière
    lp=np.interp(x,(0,.12,.35,.8,1.15,1.30,1.40),(.045,.085,.150,.185,.215,.300,.30))+.030*(cr-.5);pl=ss(.018,-.018,a-lp);b=w-a;an=ss(.092,.066,b);q=np.arctan2(a/.47,(x-.70)/.70)*11/np.pi*1.0;su=pli(q,.055)*an
    return w,pl,cr*(1-pl)*(1-an)*ss(1.30,1.20,x),an,su,np.exp(-(a/.020)**2)*ss(0,.12,x)*ss(1.40,1.25,x)
def dome(x,y):
    w,pl,cr,an,su,ca=dessin(x,y);u=np.clip(np.abs(y)/np.maximum(w,.02),0,1.4);zr=f_(x,RL);bo=1-np.minimum(u,1)**2.15
    return zr+(f_(x,HL)-zr)*np.clip(bo,0,1)**.80+(.0100*pl+.0085*cr+.0075*an-.0030*su+.0170*ca)*ss(1.,.93,u),u,w
x,y=np.meshgrid(s.ax[0],s.ax[1],indexing='ij');zu,u,w=dome(x,y);gx,gy=np.gradient(zu,H);pe_=1/np.sqrt(1+np.clip(gx*gx+gy*gy,0,9));z=s.ax[2][None,None,:]
fr=x-(1.385-.055*np.clip(1-(y/.21)**2,0,1));zl=f_(x,RL)-.012-.020*np.clip(1-u,0,1)**.5+(f_(x,BL)-f_(x,RL)+.03)*np.clip(1-np.minimum(u*1.10,1)**2.6,0,1)**.60
bord=np.maximum(np.maximum((np.abs(y)-w)*.85,fr),-x);d=np.maximum(np.maximum((z-zu[...,None])*pe_[...,None],(zl[...,None]-z)*.7),bord[...,None]);s.mix((slice(None),)*3,d.astype(np.float32),.012,CARA);del d
s.ell((.72,0,-.075),(.60,.33,.105),k=.05)                         # ventre
# ---------- cou, épaules, queue
cou=[(1.18,-.010,.165),(1.30,.010,.160),(1.40,.030,.148),(1.49,.050,.138),(1.58,.066,.130)];cou_vrai(s,LO,cou,1.18,1.72,1.570,.05,1.14)
AVO,AVU,AVV=(1.150,.330,-.045),(-.20,1.,-.30),(1.,.20,.10);ARO,ARU,ARV=(.235,.205,-.050),(-.86,.62,-.16),(.62,.86,.05)
AVP=[(-.06,-.10),(-.06,.11),(.08,.135),(.22,.155),(.35,.150),(.47,.108),(.60,.040),(.72,-.035),(.82,-.110),(.885,-.180),(.880,-.212),(.830,-.208),(.72,-.180),(.58,-.152),(.42,-.140),(.24,-.135),(.08,-.120)]
ARP=[(-.05,-.06),(-.05,.06),(.08,.078),(.20,.104),(.31,.118),(.385,.085),(.410,.020),(.385,-.045),(.29,-.082),(.17,-.085),(.05,-.072)]
for g in deux:
    f=lambda q:(q[0],g*q[1],q[2])
    lame(s,f(AVO),f(AVU),f(AVV),AVP,.040,.030,.34,.075);O,Uu,Vv,_=plan(f(AVO),f(AVU),f(AVV))
    s.chain([(1.16,g*.17,-.030,.135,1.1),(1.16,g*.29,-.045,.108,1.1),(*(O+Uu*.06+Vv*.02),.086),(*(O+Uu*.20+Vv*.045),.058),(*(O+Uu*.34+Vv*.060),.040)],k=.06)
    for P in(((.30,.105,.034),(.42,.085,.030),(.56,.022,.024),(.70,-.050,.018),(.83,-.140,.011)),((.32,.055,.031),(.46,.030,.026),(.60,-.030,.021),(.74,-.100,.015),(.84,-.170,.009)),((.32,.0,.027),(.46,-.030,.022),(.60,-.078,.016),(.70,-.125,.010)),((.30,-.055,.022),(.42,-.082,.017),(.53,-.110,.010))):s.chain([(*(O+Uu*a+Vv*b),r) for a,b,r in P],k=.028)      # doigts devinés sous la peau
    lame(s,f(ARO),f(ARU),f(ARV),ARP,.032,.030,.36,.05);O,Uu,Vv,_=plan(f(ARO),f(ARU),f(ARV));s.chain([(.33,g*.13,-.050,.095),(*(O+Uu*.02),.066),(*(O+Uu*.14),.042)],k=.05)
    for b0,b1 in((.045,.085),(.012,.035),(-.022,-.018),(-.045,-.055)):s.chain([(*(O+Uu*.12+Vv*b0),.026),(*(O+Uu*.25+Vv*(b0*.4+b1*.6)),.019),(*(O+Uu*.355+Vv*b1),.010)],k=.022)
s.chain([(.16,0,-.050,.080,1.2),(.02,0,-.052,.050),(-.09,0,-.060,.029),(-.19,0,-.072,.010)],k=.04)
# ---------- balanes : une couronne de plaques autour d'un creux
R0=np.random.default_rng(4);BA=[(.98,.055,.022),(.93,.092,.016),(1.03,.100,.014),(.44,-.120,.021),(.40,-.080,.014),(.62,.300,.018),(.57,.325,.014),(.90,-.385,.019),(.84,-.400,.014),(.27,.060,.015)]
for a,b,r in BA:zz,_,_=dome(np.array([a]),np.array([b]));q=(a,b,float(zz[0]));s.ell((q[0],q[1],q[2]-.001),(r,r,r*.62),BALA,.004);s.ell((q[0],q[1],q[2]+r*.62),(r*.42,r*.34,r*.40),BALA,.003,cut=True)
# ---------- tête : profil du crâne de Rotterdam, lèvre à l'horizontale
t=Tete(s,(1.600,0,.110),.325*1.9,-.10,.28,(.12,-.05))
X=(.0,.10,.22,.36,.50,.64,.76,.86,.93,.975);TO=(.330,.400,.452,.480,.490,.468,.415,.330,.235,.150);WI=(.300,.335,.355,.348,.318,.268,.212,.164,.124,.088);LI=(-.03,-.01,.0,.008,.016,.020,.016,.002,-.026,-.060)
t.machoires(X,TO,WI,LI,[(-.02,-.030,-.170,.250),(.10,-.022,-.190,.290),(.22,-.016,-.196,.305),(.36,-.008,-.185,.288),(.52,-.004,-.165,.240),(.68,.000,-.150,.160),(.80,-.004,-.135,.112),(.88,-.016,-.120,.074),(.925,-.030,-.106,.046)])
for g in deux:
    t.ch([(.06,g*.255,.16,.095),(.18,g*.290,.10,.090),(.32,g*.270,.055,.065)],k=.08);t.ch([(.10,g*.200,.335,.050),(.26,g*.225,.385,.055),(.42,g*.215,.410,.050),(.56,g*.180,.390,.040),(.68,g*.13,.35,.030)],k=.06)      # joue, tempe, arcade
    t.ch([(x_,g*float(np.interp(x_,X,WI))*q,float(np.interp(x_,X,LI))+.034-e_,r) for x_,q,r,e_ in((.18,.94,.026,.020),(.30,.94,.026,.020),(.40,.94,.026,.016),(.50,.93,.026,.018),(.62,.92,.026,.020),(.74,.92,.026,.020),(.85,.90,.026,.018),(.93,.74,.026,.014))]+[(.965,g*.022,-.034,.026)],k=.034)      # bec de corne : il recouvre la mâchoire du bas
    if g>0:t.ch([(.880,0,.190,.110,1.25),(.915,0,.110,.088,1.25),(.935,0,.030,.062,1.15),(.958,0,-.040,.034,1.),(.972,0,-.088,.013)],k=.05)
    t.ch([(.900,g*.046,.205,.015),(.960,g*.054,.212,.017),(1.03,g*.062,.220,.018)],k=.010,cut=True);t.el((.02,g*.15,.05),(.22,.170,.21),k=.16)
t.nar=(.945,.050,.215,.026);t.oeil(.515,.284,.232,.112);s.chain([(*t.w(.36,0,-.13),.095*t.L,2.2),(*t.w(.12,0,-.10),.165*t.L,1.5),(*t.w(-.02,0,-.06),.190*t.L,1.3)],k=.08*t.L)
# ---------- os
q_=lambda p:tuple(LO(np.array([p],np.float32))[0]);inv=lambda p:tuple(LO.inv(p)[0]);s.os('carapace',(.25,0,.03),(1.12,0,.03),'',.40);s.os('cou',(1.26,0,.005),inv((1.480,0,.048)),'carapace',.125)
s.os('tete',tuple(t.w(.0,0,.16)),tuple(t.w(.95,0,.12)),'cou',.15);s.os('machoire',tuple(t.w(.12,0,-.05)),tuple(t.w(.90,0,-.08,True)),'tete',.070);s.os('mandibule',tuple(t.w(.16,.22,-.09,True)),tuple(t.w(.85,.08,-.07,True)),'machoire',.075,True);s.os('joue',tuple(t.w(.12,.22,.10)),tuple(t.w(.92,.06,.06)),'tete',.060,True)
for n,o,uu,vv,l,m,r in(('avant',AVO,AVU,AVV,.88,.40,.125),('arriere',ARO,ARU,ARV,.40,.22,.085)):
    O,Uu,Vv,_=plan(o,uu,vv)
    if n=='avant':s.os('avant1',tuple(O-Uu*.04),tuple(O+Uu*m+Vv*.02),'carapace',r,True);s.os('avant2',tuple(O+Uu*m+Vv*.02),tuple(O+Uu*l-Vv*.18),'avant1',.13,True)
    else:s.os('arriere',tuple(O),tuple(O+Uu*l),'carapace',r,True)
s.os('bordav',(1.33,.29,.05),(1.00,.462,-.005),'carapace',.085,True);s.os('bordar',(1.00,.462,-.005),(.14,.20,.01),'carapace',.085,True);s.os('queue1',(.04,0,-.05),(-.18,0,-.07),'carapace',.06)
def peau_(V,N,mat):
    x,y,z=V.T;gu,ca,ba=mat.T;nn=len(V);n=lambda f,o=3,g=1:fbm(V*f/U,o,g);f1,f2,f3,f4=n(2.2,4,1),n(7,4,5),n(20,3,3),n(52,2,9);a=np.abs(y);lx,ly,lz=t.loc(V);te=ss(-.10,.06,lx);pe=(1-gu)*(1-ba);ca=ca*(1-te)
    w,pl,cr,an,su,ke=dessin(x,y);haut_=ss(-.05,.25,N[:,2]);dos=ca*haut_;hh=.5+.5*N[:,2];pal=(1-ca)*(1-te)*ss(.40,.52,a);dep=np.zeros(nn,np.float32)
    # plis du cou, de l'épaule et de la gorge ; rides fines du cuir sur la carapace
    pc=pli((x+.35*np.abs(z-.03)+.030*f1)/.040,.17)*ss(1.24,1.34,x)*(1-te)*(1-ca);O,Uu,Vv,_=plan(AVO,AVU,AVV);r_=(np.stack([x,a,z],1)-O);lu,lv=r_@Uu,r_@Vv;pa=pli((lu+.30*lv+.030*f1)/.036,.17)*ss(.22,.06,lu)*ss(1.42,1.30,x)*ss(.85,1.0,x)*(1-ca)*(1-te);go=pli((lx+.03*f1)/.050,.17)*ss(-.05,-.13,lz)*ss(.55,.30,lx)*te
    cu=1-np.abs(2*fbm(V/U*A(6,17,17),4,21)-1)**.7;dep+=pe*(.0060*(f2-.5)+.0032*(f3-.5)-.0042*pc-.0040*pa-.0040*go/1.);dep-=dos*pe*.0045*cu*ss(.2,.7,1-pl*.4)
    d1,t1=centres(V/U/.052,5,.85);d2,t2=centres(V/U/.030,8,.85)
    NUIT,ARD,BLEU,BRON,CREM,ROSE,NOIR=A(.013,.017,.020),A(.036,.047,.050),A(.075,.105,.108),A(.215,.128,.052),A(.560,.490,.360),A(.430,.300,.225),A(.008,.008,.008)
    k=hh+.35*(f1-.5)+.18*(f2-.5);c=mel(np.broadcast_to(CREM,(nn,3)),ROSE,ss(.5,.75,f1)*.35);c=mel(c,BLEU,ss(.16,.38,k));c=mel(c,ARD,ss(.38,.62,k));c=mel(c,NUIT,ss(.68,1.0,k)*.75)
    # dos : os clairs devinés sous le cuir sombre
    q=mel(np.broadcast_to(ARD,(nn,3)),NUIT,ss(.35,.65,f1+.3*(f2-.5))*.8);q=mel(q,BRON,np.clip(.62*pl*ss(.30,.60,f2+.2*(f1-.5))+.80*cr*ss(.25,.55,f2)+.60*an,0,1)*.75);q=mel(q,NUIT,su*.6);q=mel(q,A(.40,.27,.12),ke*.65);q=mel(q,NUIT,ss(.55,.95,cu)*.30);c=c*(1-dos[:,None])+q*dos[:,None]
    # taches crème : petites et serrées sur la tête, le cou et les palettes, rares sur le dos
    m1=ss(.40,.24,d1+.12*(f3-.5))*(t1>.52);m2=ss(.40,.24,d2+.12*(f3-.5))*(t2>.58);so=ss(.30,.55,k);c=mel(c,CREM,(m1*.72*(1-te)*(1-ca*.65)+m2*.62*(1-ca*.7))*so*pe)
    c=mel(c,CREM*1.05,te*ss(.12,-.06,lz+.25*(f1-.5)+.10*(f2-.5))*.70*pe);c=mel(c,BRON*1.2,te*np.exp(-((lz-.33-.06*(f1-.5))/.05)**2)*ss(.70,.25,lx)*.30);c=mel(c,NOIR,te*np.exp(-(np.hypot((lx-.520)/1.45,lz-.232)/.122)**4)*.60*pe)
    c=mel(c,BRON,pal*ss(.10,.13,lv)*0)
    # bec de corne : lisse, plus brun
    x0,z0=t.h;co,si=math.cos(t.an),math.sin(t.an);xf,zf=x0+(lx-x0)*co-(lz-z0)*si,z0+(lx-x0)*si+(lz-z0)*co;bb=(lz-z0)<-(lx-x0)*math.tan(t.an/2);xb,zb=np.where(bb,xf,lx),np.where(bb,zf,lz)
    zq=zb-np.interp(xb,X,LI);bec=te*ss(.36,.44,xb)*ss(.012,-.004,np.maximum(zq-(.052+.110*ss(.50,.93,xb)),-zq-(.055+.050*ss(.55,.92,xb)))+.018*(f2-.5));cb=mel(np.broadcast_to(A(.150,.092,.042),(nn,3)),A(.040,.026,.016),ss(.35,.7,fbm(V/U*A(5,5,26),3,31)));c=c*(1-(bec*pe*.92)[:,None])+cb*(bec*pe*.92)[:,None];dep=dep*(1-.8*bec)
    c=c*(.66+.44*f2+.26*f3)[:,None]*(1-.42*np.clip(pc+pa+go,0,1))[:,None];c=mel(c,NOIR,np.exp(-(np.hypot(np.abs(ly)-.054,lz-.212)/.023)**4)*ss(.90,.93,lx)*.95*pe)
    b=mel(np.broadcast_to(A(.50,.46,.38),(nn,3)),A(.20,.17,.13),ss(.4,.7,f4));c=c*(1-ba[:,None])+b*ba[:,None];dep+=ba*.0022*(f4-.5)
    lv_=mel(np.broadcast_to(A(.40,.19,.15),(nn,3)),(.13,.04,.035),ss(.40,.18,lx));c=mel(c,lv_*(.8+.4*f2)[:,None],ss(.3,.7,gu))
    return c,dep.astype(np.float32),np.clip(.45*pe*(1-.6*bec),0,1),np.clip(.9*te+.7*(1-ca),0,1)
finit(s,'allopleuron',peau_,.90,OUT,H>.006,lambda c:c[:,0]>1.53,tris=28000,rough=.52,relief=.0022,grain=(46.,96.),ombre=.22,iris=(.115,.062,.026),pupille=(1.25,1.25),teteuv=1.8,post=LO)
