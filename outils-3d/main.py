# Repère d'échelle des petites vitrines : une main droite de 18 cm (du pli du poignet au bout du majeur), paume vers le visiteur. Unité : le centimètre
import sys;sys.path.insert(0,sys.argv[-1]);from ammo_commun import *
PEAU,ONGLE=(1,0,0),(0,1,0);s=plein(-3.4,4.2,9.2,-1.3,18.4,.062)
# doigts : base (y,z), bout (y,z), grosseur ; x se courbe un peu vers la paume
D=(((2.75,8.8),(3.75,17.15),1.),((.75,9.2),(.95,18.),1.04),((-1.25,8.8),(-1.85,17.05),.98),((-3.,7.9),(-4.45,14.75),.84));AXE=[]
for (y0,z0),(y1,z1),g in D:
    L=math.hypot(y1-y0,z1-z0)-.6*g;u=((y1-y0)/math.hypot(y1-y0,z1-z0),(z1-z0)/math.hypot(y1-y0,z1-z0));q=lambda f,x,r,w=1.08:(x,y0+u[0]*L*f,z0+u[1]*L*f,r*g,w);AXE.append((y0,z0,u,L))
    s.chain([q(-1.02 if z0>8 else -.95,-.1,1.2,1.2),q(-.5,-.25,1.12,1.1),q(0,-.3,1.06,1.02)],PEAU,1.3,6)
    s.chain([q(0,-.28,1.02,1.),q(.24,-.12,.86),q(.42,0,.83),q(.51,.05,.87),q(.6,.12,.8),q(.72,.24,.76),q(.8,.34,.77),q(.9,.48,.72),q(1,.62,.6)],PEAU,.42,7)
    for f,x,l in((.3,.42,.95),(.655,.62,.7),(.93,.86,.55)):s.ell(q(f,x,1)[:3],(.42*g,.64*g,l*g),PEAU,.45)      # coussinets
    for f,x in((0,-1.12),(.505,-.62)):s.ell(q(f,x,1)[:3],(.34*g,.6*g,.62*g),PEAU,.55)                         # articulations, côté dos
    R=np.array([[.96,0,.27],[0,1,0],[-.27,0,.96]]);c=q(.95,-.03,1)[:3];s.ell(c,(.17,.56*g,.74*g),ONGLE,.05,R)
# paume : talon, éminences, creux
s.chain([(0,0,-1.6,1.85,1.42),(.02,0,.2,1.85,1.45),(.05,.1,2.2,1.55,2.1),(.0,.0,4.6,1.35,2.75),(-.1,-.1,7.,1.2,3.05)],PEAU,1.1,6)
R=lambda a:np.array([[1,0,0],[0,math.cos(a),-math.sin(a)],[0,math.sin(a),math.cos(a)]])
s.ell((.95,2.35,3.5),(1.25,1.55,2.9),PEAU,1.1,R(-.42));s.ell((.75,-2.35,3.3),(1.15,1.35,2.9),PEAU,1.1,R(.08));s.ell((.75,-.2,8.2),(.75,3.5,.95),PEAU,.9,R(.12))
s.ell((2.35,.1,5.6),(1.15,1.5,2.4),PEAU,1.3,cut=True)
# pouce
s.chain([(.5,2.2,2.,1.55),(.95,3.7,4.1,1.42),(1.05,5.05,6.2,1.13),(1.,5.95,7.8,.98),(.9,6.5,8.85,1.02),(.95,7.05,10.,.94),(1.05,7.45,11.,.7)],PEAU,.9,8)
s.chain([(.1,3.,7.6,.75),(.45,4.1,6.5,.6),(.8,5.,6.5,.6)],PEAU,1.)      # peau entre le pouce et l'index
s.ell((.55,7.5,10.6),(.5,.24,.85),ONGLE,.05,np.array([[1,0,0],[0,.93,-.37],[0,.37,.93]])@np.array([[.8,.6,0],[-.6,.8,0],[0,0,1]]))
X,Y,Z=np.meshgrid(*s.ax,indexing='ij',sparse=True);s.d=np.maximum(s.d,-1-Z).astype(np.float32)      # coupée net sous le poignet
def ligne(p,P):
    P=cat([(a,b) for a,b in P],6);d=np.full(len(p),9.,np.float32)
    for a,b in zip(P[:-1],P[1:]):v=b-a;t=np.clip((p-a)@v/(v@v+1e-9),0,1);d=np.minimum(d,np.linalg.norm(p-a-t[:,None]*v,axis=1))
    return d
def peau(p,n,c):
    x,y,z=p.T;o=np.clip(c[:,1],0,1);f=fbm(p*1.6,4);fin=fbm(p*7,3,4);d=.035*(f-.45)+.03*(fin-.45);pli=np.zeros(len(p),np.float32);av=ss(.05,.5,n[:,0]);ar=ss(.05,.5,-n[:,0]);yz=np.stack([y,z],1)
    for P,l in((((-3.9,6.7),(-1.6,7.1),(.6,8.),(1.7,9.)),.11),(((3.3,6.9),(1.4,6.3),(-.8,5.5),(-2.7,4.4)),.1),(((3.2,7.1),(1.7,5.7),(.8,3.6),(1.,1.)),.13),(((-2.6,.35),(0,.2),(2.6,.45)),.1)):pli+=av*np.exp(-(ligne(yz,P)/l)**2)
    B=[]
    for y0,z0,u,L in AXE:
        a=(y-y0)*u[0]+(z-z0)*u[1];t=np.abs((y-y0)*u[1]-(z-z0)*u[0]);B.append((a/L,np.where((a>-1)&(a<L+1.5),t,9.)))
    k=np.argmin(np.stack([b[1] for b in B]),0);fr=np.stack([b[0] for b in B])[k,np.arange(len(p))];t=np.stack([b[1] for b in B])[k,np.arange(len(p))];sur=t<1.15
    for g,l in((.155,.011),(.5,.009),(.53,.007),(.8,.008)):pli+=av*sur*np.exp(-((fr-g)/l)**2)
    for g in(.47,.49,.51,.53,.55,.79,.81):pli+=.55*ar*sur*(1-o)*np.exp(-((fr-g+.004*np.sin(t*4))/.0055)**2)
    pouce=(y>4.6)&(x>-1);a=(y-5.05)*.52+(z-6.2)*.854
    for g in(0,2.75,3.):pli+=pouce*av*.8*np.exp(-((a-g)/.09)**2)
    pli=np.clip(pli,0,1);d-=.075*pli*(1-o);d+=.03*o
    col=mel(np.tile(np.array((.6,.56,.5),np.float32),(len(p),1)),(.72,.69,.63),o);col=mel(col,(.36,.3,.26),pli*.55*(1-o));return (col*(.92+.16*f)[:,None]).astype(np.float32),d
s.poids=lambda v,W,corps:W
s.os('corps',(0,0,0),(0,0,9),'',1)
finit(s,'main',peau,12000,1024,.72,sys.argv[-1]+'/out')
