# Erbenoceras advolvens, 15,6 cm de diamètre (Klug 2007). Coquille relevée sur les morceaux de l'espèce figurés par Klug 2007 (fig. 4, A, B, D : section plus haute que large, bord extérieur plat, côtes larges penchées vers l'arrière,
# renflées en bosses au bord, effacées vers l'intérieur) et sur la photo de la fiche (enroulement, hauteur du tour, une cinquantaine de côtes par tour). Les tours se frôlent sans se toucher.
# Corps, dix bras, yeux, entonnoir et couleurs supposés : seule la coquille est connue. Mêmes os et mêmes noms que les autres ammonites (3d/ammonite.js).
import sys,os
OUTILS,OUT,TX=sys.argv[-3],sys.argv[-2],int(sys.argv[-1]);sys.path[:0]=[os.path.dirname(os.path.abspath(__file__)),OUTILS]
from pieces import *
R,WER,TOURS,HR,WR,NC,PHI=9.23,2.1,3.45,.45,.295,54,math.radians(-62);K=1/16;a=Animal('erbenoceras');H=np.random.default_rng(5)
CREME,OCRE,ROUX,BRUN,NUIT=A(.60,.50,.36),A(.40,.25,.12),A(.20,.085,.045),A(.085,.040,.030),A(.022,.014,.014)
CHAIR,PALE,SOMBRE=A(.27,.105,.085),A(.64,.44,.31),A(.080,.030,.040)
rho=lambda t:R*WER**t
def coupe(v):                                                                # tour de la section : v=0 au milieu du bord intérieur ; -> (hauteur, largeur), de -1 à 1 ; bord extérieur aplati
    th=2*np.pi*(v-.25);c,s=np.cos(th),np.sin(th);n=2.45;q=(np.abs(c)**n+np.abs(s)**n)**(-1/n);h,l=s*q,c*q;return np.where(h>0,h*(1-.10*(h>.0)*ss(.5,1.,h)*(1-l*l)),h),l*(1-.10*h*h+.05*h)
pente=lambda h,l:(1.05*np.clip((h+1)/2,0,1)**1.35+.30*ss(.55,.95,h)*(1-l*l))/NC   # retard des côtes : elles reculent vers le bord extérieur, et forment un creux au milieu
def cote(t,h,l):                                                             # relief d'une côte, en part de la demi-hauteur du tour
    k=(t*NC)%1;b=(.5+.5*np.cos(2*np.pi*k))**1.35;am=ss(-.95,-.1,h)*(.070+.075*np.exp(-((h-.80)/.30)**2)*ss(.30,.80,np.abs(l))-.012*ss(.8,1.,h));return b,am*(.86+.14*np.sin(np.floor(t*NC+.5)*2.4))
def place(t,h,l,k=1.):                                                       # point du monde : t tours (0 à l'ouverture), h et l dans la section
    al=PHI+2*np.pi*t;r=rho(t);hh=r*HR/2;x=r-hh+h*hh*k;return np.stack([x*np.cos(al),l*r*WR/2*k,x*np.sin(al)],1)*K
def surface(t0,t1):
    def f(u,v):h,l=coupe(v);tr=t0+(t1-t0)*u;b,am=cote(tr,h,l);bout=np.sqrt(np.clip(1-np.clip((-TOURS+.05-tr)/.05,0,1)**2,0,1)) if t0<=-TOURS else 1.;return place(tr-pente(h,l),h,l,(1+am*b)*bout)
    return f
def p_coq(t0,t1):
    def f(u,v,P,n):
        P=P/K;h,l=coupe(v);t=t0+(t1-t0)*u;r=rho(t);b,am=cote(t,h,l);N1,N2,N3=fbm(P*.75,4,3),fbm(P*4,3,8),fbm(P*15,2,9);dos=ss(-.95,-.2,h)
        q=t*NC/3.+.16*np.sin(np.arctan2(l,h)*3+1.)+.9*(fbm(P*A(.6,.9,.6)+3,3,6)-.5);ba=ss(.42,.60,(np.abs((q%1)-.5)*2)+.35*(N2-.5)+.3*(N1-.5))
        c=mel(np.broadcast_to(CREME,(len(u),3)),OCRE,ss(.35,.7,N1)*.5+.15);c=mel(c,ROUX,ba*dos*.97);c=mel(c,BRUN,ba*dos*(1-b)*.85);c=mel(c,OCRE*.62,(1-b)*dos*.42);c=mel(c,CREME*1.15,b*ss(-.5,.6,h)*.50)
        s=t*NC*2*np.pi*7+1.2*(fbm(P*1.1,2,4)-.5);li=ss(.3,1.,np.sin(s));c=mel(c,CREME,li*.14);c=mel(c,BRUN,ss(.2,1.,-np.sin(s))*.16);c=mel(c,A(.24,.25,.17),ss(.60,.76,fbm(P*1.6,4,12))*.35);c=mel(c,CREME*1.1,ss(-.03,.0,t)*.5)
        return c*(.66+.68*N2)[:,None]*(.86+.28*N3)[:,None],(.012*li*np.clip(r/R*1.6,.2,1)+.012*(N2-.5)+.006*(N3-.5))*K
    return f
for t0,t1,par,nv in((-.25,0,4,36),(-.5,-.25,4,28),(-.75,-.5,4,28),(-1.,-.75,4,26),(-1.5,-1.,3,22),(-2.2,-1.5,2.4,18),(-TOURS,-2.2,.85,14)):      # en morceaux, pour que chaque tour garde une texture fine
    f=surface(t0,t1);tm=(t0+t1)/2;n=int((t1-t0)*NC*par);us=np.linspace(0,1,n+1);us=np.unique(np.r_[us,(np.r_[.004,.012,.025,.04]*(1/(t1-t0)) if t0<=-TOURS else [])])
    e=place(np.array([tm]),np.array([1.]),np.array([0.]))[0];a.piece(Nappe(f,2*np.pi*.8*rho(tm)*K*(t1-t0),2.9*rho(tm)*HR*K*.9,(.5,.5,e)),us,nv,'coquille',p_coq(t0,t1),dens=1.15 if tm>-1 else 1.)
# lèvre, puis intérieur nacré de la loge
LO=.36;UU=(0,.03,.06,.09,1)
def dedans(u,v):h,l=coupe(v);t=np.interp(u,UU,(0,.0022,.0022,0,-LO));b,am=cote(t,h,l);k=np.interp(u,UU,(1.,.985,.955,.935,.915));return place(t-pente(h,l),h,l,k+am*b*np.interp(u,(0,.09,.3),(1,.8,0)))*np.where(u>=1,1.,1.)[:,None]
def p_ded(u,v,P,n):P=P/K;N=fbm(P*2,3,14);c=mel(np.broadcast_to(CREME*1.1,(len(u),3)),A(.55,.42,.38),ss(.3,.7,N)*.6);return mel(c,NUIT,ss(.12,.42,u)*.96)*(.8+.4*N)[:,None],0*u
a.piece(Nappe(dedans,.9,.6,(.5,.0,(math.cos(PHI-math.pi*LO),0,math.sin(PHI-math.pi*LO)))),np.r_[0,.03,.06,.09,np.linspace(.14,1,13)],36,'coquille',p_ded,dens=.6)
# ---- le corps, dessiné dans le repère de l'ouverture (x vers l'avant, z vers le centre de la spirale), en cm
O=place(np.array([-.012]),np.array([0.]),np.array([0.]))[0]/K;FX,HZ=A(-math.sin(PHI),0,math.cos(PHI)),A(-math.cos(PHI),0,-math.sin(PHI));MO=np.stack([FX,A(0,1,0),HZ]);mo=lambda p:(O+np.asarray(p,float)@MO)*K;loc=lambda P:(P/K-O)@MO.T
class Pose:                                                                  # une pièce dessinée dans ce repère, posée dans le monde
    def __init__(s,f):s.f=f;s.L,s.per=f.L*K,f.per*K
    def __call__(s,u,v):return mo(s.f(u,v))
    def normale(s,u,v):return s.f.normale(u,v)@MO
def corps(f,nu,nv,os_,peau,**k):a.piece(Pose(f),nu,nv,os_ if isinstance(os_,str) else (lambda u,X:os_(u,loc(X))),lambda u,v,X,n:(lambda c,r:(c,r*K))(*peau(u,v,loc(X),n@MO.T)),**k)
ce=lambda t:loc(place(np.array([t]),np.array([0.]),np.array([0.])))[0]
p,q,r=[ce(t)@MO+O for t in(0,-.09,-.18)];u1,u2=q-p,r-p;nn=np.cross(u1,u2);PIV=p+(np.cross(nn,u1)*(u2@u2)+np.cross(u2,nn)*(u1@u1))/(2*(nn@nn));print('pivot',PIV.round(2),'rayon',round(float(np.linalg.norm(p-PIV)),2))
a.os('coquille',(0,0,0),(0,0,R*.5*K));a.os('corps',PIV*K,(PIV+A(0,0,2.))*K,'coquille');a.os('tete',mo((.1,0,0)),mo((1.9,0,0)),'corps')
def p_chair(k):
    def f(u,v,P,n):
        N1,N2,N3=fbm(P*1.4,4,k),fbm(P*6,3,k+2),fbm(P*21,2,k+4);h=n[:,2];c=mel(np.broadcast_to(CHAIR,(len(u),3)),SOMBRE,ss(.42,.66,N1)*.65*ss(-.4,.5,h));c=mel(c,PALE,ss(.1,-.75,h+.3*(N2-.5))*.75);d,t=centres(P*4.,k+5,.9);g=ss(.40,.24,d);c=mel(c,NUIT,g*(t<.5)*.6*ss(-.5,.3,h));c=mel(c,PALE,g*(t>.80)*.55);pl=np.abs(np.sin(P[:,0]*8+2*N1+np.arctan2(P[:,2],P[:,1])))
        c=mel(c,PALE,ss(.55,.25,P[:,0])*.35);return c*(.66+.68*N2)[:,None]*(.84+.32*N3)[:,None],.034*g*(t<.5)+.018*(N2-.5)+.011*(N3-.5)-.011*(1-pl)*ss(1.1,.4,P[:,0])
    return f
TE=[(*ce(-.105),0,0),(*ce(-.10),.55,.90),(*ce(-.085),.92,1.42),(*ce(-.05),1.02,1.56),(.05,0,.02,1.06,1.60),(.35,0,.0,1.04,1.52),(.70,0,-.02,.90,1.26),(1.10,0,0,.88,1.08),(1.55,0,.04,.92,1.02),(2.00,0,.04,.86,.92),(2.40,0,.02,.72,.76),(2.68,0,.0,.52,.54),(2.80,0,.0,.24,.25),(2.82,0,0,0,0)]
melC=lambda x0,x1:(lambda u,P:(lambda k:{'corps':1-k,'tete':k})(ss(x0,x1,P[:,0])))
corps(Tube(TE),26,26,melC(.2,1.1),p_chair(20),dens=1.3)
EY=A(1.55,.90,.26);DY=A(.16,.96,.20)/np.linalg.norm(A(.16,.96,.20));niv=lambda c,d,r,P:((P-c)@d)/r;RO=.34
def p_oeil(u,v,P,n):q=niv(EY,DY,RO,P);g=np.arctan2(P[:,2]-EY[2],P[:,0]-EY[0]);c=mel(np.broadcast_to(A(.40,.27,.08),(len(u),3)),A(.09,.035,.012),.55*np.abs(np.sin(g*17))+.3*ss(.90,.80,q));c=mel(c,NUIT*.4,ss(.945,.955,q));return mel(c,NUIT,ss(.76,.70,q)),0*u
def p_paup(u,v,P,n):c,r=p_chair(33)(u,v,P,n);q=niv(EY-DY*.12,DY,.49,P);return mel(mel(c,PALE,ss(.60,.82,q)*.5),NUIT,ss(.88,.95,q)*.8),r
corps(boule(EY-DY*.12,DY,.49,.80),12,20,'tete',p_paup,sym=True,dens=1.4);corps(boule(EY+DY*.03,DY,RO),14,20,'tete',p_oeil,sym=True,dens=3.,mat='oeil')
EN=[(.2,0,-1.0,.30,.22),(.6,0,-1.20,.46,.32),(1.1,0,-1.30,.44,.33),(1.7,0,-1.36,.34,.30),(2.15,0,-1.40,.27,.26),(2.30,0,-1.42,.29,.28),(2.35,0,-1.427,.25,.24),(2.36,0,-1.428,.13,.13),(2.362,0,-1.429,0,0)]
def p_ent(u,v,P,n):c,r=p_chair(41)(u,v,P,n);c=mel(c,PALE,.35+0*u);return mel(c,NUIT,ss(2.335,2.36,P[:,0])*.95),r
corps(Tube(EN),16,16,melC(.2,1.1),p_ent,dens=1.1)
def p_bras(l,d):                                                             # face interne claire et plissée, sans ventouses (rien n'est connu)
    dd=A(0,math.cos(d),math.sin(d))
    def f(u,v,P,n):
        N1,N2,N3=fbm(P*1.8,3,50),fbm(P*7,3,51),fbm(P*22,2,52);di=ss(.25,.75,-(n@dd));an=np.sin(u*l*2*np.pi/.15+.5*n[:,1]);c=mel(np.broadcast_to(CHAIR,(len(u),3)),SOMBRE,ss(.4,.65,N1)*.65);c=mel(c,OCRE,ss(.55,1,u)*.35);e,q=centres(P*4.6,9,.9);g=ss(.40,.25,e);c=mel(c,NUIT,g*(q<.5)*.55);c=mel(c,PALE,di*.85);c=mel(c,SOMBRE,di*ss(.2,-.9,an)*.45)
        return c*(.66+.68*N2)[:,None]*(.86+.28*N3)[:,None],.018*di*an*(1-.6*u)+.020*g*(q<.5)*(1-di)+.012*(N2-.5)
    return f
for i,d in enumerate((78,42,6,-30,-64)):
    d=math.radians(d);c,s=math.cos(d),math.sin(d);l=(.90,1.,1.05,1.,.88)[i];w=H.uniform(-.14,.14,4);RR=lambda t:.42+.85*t-.16*t*t+.07*math.sin(t*5+i)
    Q=[(2.25+4.0*l*t,RR(t)*.92*c+w[0]*t*t,.02+RR(t)*s+w[1]*math.sin(t*3.1)*t-.16*t*t,q,q*.92) for t,q in((0,.15),(.06,.25),(.15,.245),(.3,.212),(.45,.176),(.6,.140),(.75,.100),(.88,.063),(.96,.036),(.995,.016),(1.,0))]
    t=Tube(Q,large=(0,-s,c));P=lambda k:mo([np.interp(k,t.S,t.D[:,j]) for j in range(3)]);a.os(f'bras{i}a',P(.05),P(.48),'tete',True);a.os(f'bras{i}b',P(.48),P(1.),f'bras{i}a',True)
    corps(t,20,10,lambda u,P,i=i:{'tete':1-ss(.03,.20,u),f'bras{i}a_G':ss(.03,.20,u)*(1-ss(.36,.60,u)),f'bras{i}b_G':ss(.36,.60,u)},p_bras(4.2*l,d),sym=True,dens=1.)
fabrique(a,OUT,TX,rough=.40,tn=1024,ech=1/K)
