# Asteroceras obtusum, 10 cm de diamètre (taille estimée). Coquille relevée sur les fossiles de Lyme Regis du musée du Pays de Galles (Amgueddfa Cymru, Commons, CC BY-SA 4.0) et sur le spécimen de Sowerby (Notafly, Commons, CC BY-SA 3.0) : tours visibles,
# 23 grosses côtes simples par tour, droites puis courbées vers l'avant au bord du dos, et une crête entre deux sillons au milieu du dos. Corps, dix bras, yeux, entonnoir et couleurs supposés. Mêmes os que les autres ammonites (3d/ammonite.js).
import sys,os
OUTILS,OUT,TX=sys.argv[-3],sys.argv[-2],int(sys.argv[-1]);sys.path[:0]=[os.path.dirname(os.path.abspath(__file__)),OUTILS]
from pieces import *
R,WER,HR,WR,PHI,NN,HC,SC=5.88,2.05,.56,.50,math.radians(-62),23,.14,.86;K=1/10;a=Animal('asteroceras');H=np.random.default_rng(5)
CREME,OCRE,ROUX,BRUN,NUIT=A(.640,.500,.300),A(.420,.250,.100),A(.250,.075,.022),A(.075,.028,.014),A(.020,.017,.013)
CHAIR,PALE,SOMBRE=A(.270,.098,.052),A(.640,.430,.300),A(.085,.026,.020)
rho=lambda t:R*WER**t
def coupe(v):                                                                # tour de la section : v=0 au milieu du bord intérieur ; -> (hauteur, largeur), de -1 à 1 ; points resserrés vers la crête
    th=2*np.pi*(v-.10*np.sin(2*np.pi*(v-.5))-.25);c,s=np.cos(th),np.sin(th);n=2.7;q=(np.abs(c)**n+np.abs(s)**n)**(-1/n);h,l=s*q,c*q;return h,l*(1.-.07*h-.10*ss(-.35,-1.,h))
cote=lambda t,h:t*NN-.55*np.clip(h,0,1)**2                                    # la côte se courbe vers l'avant près du dos
def noeud(t,h,l):                                                            # grosse côte arrondie, plus forte vers le dos, effacée avant les sillons
    k=((cote(t,h))%1-.5)/.215;e=np.exp(-k*k)-.28;return e*ss(.30,.70,np.abs(l))*ss(-1.,-.45,h)*(.62+.38*ss(-.3,.7,h))
crete=lambda h,l:(h>.5)*(.125*np.exp(-(l/.10)**2)-.060*np.exp(-((np.abs(l)-.27)/.11)**2))
def bosse(t,h,l):no=noeud(t,h,l);return h+.105*no*ss(.25,.85,h)+crete(h,l),l*(1+.215*no)
lag=lambda h,l:.0105*np.exp(-((h-.1)/.6)**2)*(np.abs(l)>.3)-.0050*np.exp(-(l/.55)**2)*(h>.3)      # stries de croissance un peu courbées
def place(t,h,l,k=1.):
    al=PHI+2*np.pi*t;r=rho(t);hh=r*HR/2;x=r-hh+h*hh*k;return np.stack([x*np.cos(al),l*r*WR/2*k,x*np.sin(al)],1)*K
def surface(t0,t1):
    def f(u,v):h,l=coupe(v);t=t0+(t1-t0)*u;return place(t,*bosse(t,h,l))
    return f
def p_coq(t0,t1):
    def f(u,v,P,n):
        P=P/K;h,l=coupe(v);t=t0+(t1-t0)*u;r=rho(t);no=np.clip(noeud(t,h,l)/.72,-.4,1);N1,N2,N3=fbm(P*.9,4,3),fbm(P*4.6,3,8),fbm(P*17,2,9)
        lf=np.abs(l)/(.95-.05*h);st0=np.sin((cote(t,h)/NN+lag(h,l))*2*np.pi*190);ha=np.where(lf>.80,h,1.15+(1-lf)*.8)+.30*(fbm(P*A(1.3,1.3,1.3)+5,4,6)-.5)+.09*(N2-.5)+.018*st0      # position le long du tour, du flanc au dos ; bords rongés par les stries
        fl=(cote(t,h)/3.+.55*(fbm(P*A(.55,.55,.55)+3,4,23)-.5)+.16*(N2-.5));w=.5+.5*np.cos(2*np.pi*fl);la=.34+.40*ss(-.7,.9,h);b1=ss(1-la,1-la+.22,w)*ss(.28,.50,fbm(P*1.1+9,4,16)+.25*(N2-.5)+.12)      # flammes brunes en travers du tour, plus larges vers le dos
        c=mel(np.broadcast_to(CREME,(len(u),3)),OCRE,ss(.35,.7,N1)*.55+.10);c=mel(c,ROUX,b1*.72);c=mel(c,BRUN,b1*ss(.42,.7,N2)*.65);c=mel(c,OCRE*.8,ss(-.70,-.95,h)*.6);c=mel(c,CREME*1.1,ss(.30,1.,no)*.42);c=mel(c,BRUN,ss(-.05,-.4,no)*.30);c=mel(c,OCRE*1.1,(h>.5)*np.exp(-(l/.12)**2)*.7)
        T_=cote(t,h)/NN+lag(h,l);s=T_*2*np.pi*190+1.0*(fbm(P*1.2,2,4)-.5);st=np.sin(s);fo=.55+.45*np.sin(np.floor(s/(2*np.pi))*2.4);li=ss(.1,1.,st)*fo;c=mel(c,CREME,li*.12);c=mel(c,BRUN,ss(.2,1.,-st)*.17)
        c=mel(c,A(.22,.23,.15),ss(.60,.76,fbm(P*1.8,4,12))*.30);c=mel(c,CREME*1.1,ss(-.02,.0,t)*.5);e=np.clip(r/R*1.5,.2,1)
        return c*(.66+.68*N2)[:,None]*(.86+.28*N3)[:,None],(.013*li*e+.012*(N2-.5)+.006*(N3-.5))*K
    return f
for t0,t1,nu,nv in((-.25,0,50,52),(-.5,-.25,48,48),(-.75,-.5,48,46),(-1.,-.75,48,44),(-1.5,-1.,84,30),(-2.2,-1.5,96,22),(-3.3,-2.2,96,14),(-4.6,-3.3,44,10)):
    tm=(t0+t1)/2;e=place(np.array([tm]),np.array([1.]),np.array([0.]))[0];a.piece(Nappe(surface(t0,t1),2*np.pi*.8*rho(tm)*K*(t1-t0),2.9*rho(tm)*(HR+WR)/2*K,(.5,.5,e)),nu,nv,'coquille',p_coq(t0,t1),dens=1.15 if tm>-1.3 else 1.,ombre=lambda u:.72+0*u)
a.piece(boule((0,0,0),(0,1,0),.24*K),8,12,'coquille',lambda u,v,P,n:(np.broadcast_to(BRUN,(len(u),3))*1.,0*u),dens=.4)      # la première loge, ronde, ferme le centre
# lèvre, puis intérieur nacré de la loge
LO=.36;UU=(0,.03,.06,.09,1)
def dedans(u,v):h,l=coupe(v);t=np.interp(u,UU,(0,.0030,.0030,0,-LO));k=np.interp(u,UU,(1.,.985,.960,.905,.85));w=ss(.30,.09,u);q=bosse(t,h,l);return place(t,h+(q[0]-h)*w,l+(q[1]-l)*w,k)      # au fond de la loge, la paroi est lisse
def p_ded(u,v,P,n):P=P/K;N=fbm(P*3,3,14);c=mel(np.broadcast_to(CREME*1.1,(len(u),3)),A(.52,.40,.36),ss(.3,.7,N)*.6);return mel(c,NUIT,ss(.10,.36,u)*.96)*(.8+.4*N)[:,None],0*u
a.piece(Nappe(dedans,.9,.9,(.5,.0,(math.cos(PHI-math.pi*LO),0,math.sin(PHI-math.pi*LO)))),np.r_[0,.03,.06,.09,np.linspace(.14,1,13)],44,'coquille',p_ded,dens=.6)
# ---- le corps, dessiné dans le repère de l'ouverture (x vers l'avant, z vers le centre de la spirale), en cm
O=place(np.array([-.012]),np.array([HC]),np.array([0.]))[0]/K;FX,HZ=A(-math.sin(PHI),0,math.cos(PHI)),A(-math.cos(PHI),0,-math.sin(PHI));MO=np.stack([FX,A(0,1,0),HZ]);mo=lambda p:(O+SC*np.asarray(p,float)@MO)*K;loc=lambda P:(P/K-O)@MO.T/SC
class Pose:                                                                  # une pièce dessinée dans ce repère, posée dans le monde
    def __init__(s,f):s.f=f;s.L,s.per=f.L*K*SC,f.per*K*SC
    def __call__(s,u,v):return mo(s.f(u,v))
    def normale(s,u,v):return s.f.normale(u,v)@MO
def corps(f,nu,nv,os_,peau,**k):a.piece(Pose(f),nu,nv,os_ if isinstance(os_,str) else (lambda u,X:os_(u,loc(X))),lambda u,v,X,n:(lambda c,r:(c,r*K*SC))(*peau(u,v,loc(X),n@MO.T)),**k)
ce=lambda t:loc(place(np.array([t]),np.array([HC]),np.array([0.])))[0]
_c=place(np.linspace(-.40,.10,40),np.full(40,HC),np.zeros(40))/K;_m=np.c_[2*_c[:,0],2*_c[:,2],np.ones(40)];PX,PZ,_=np.linalg.lstsq(_m,(_c[:,0]**2+_c[:,2]**2),rcond=None)[0];a.os('coquille',(0,0,0),(0,0,R*.5*K));PIV=A(PX,0,PZ);      # centre du cercle le plus proche de la loge : le corps y glisse sans traverser la coquille
a.os('corps',PIV*K,(PIV+A(0,0,2.))*K,'coquille');a.os('tete',mo((.1,0,0)),mo((1.9,0,0)),'corps')
def p_chair(k):
    def f(u,v,P,n):
        N1,N2,N3=fbm(P*1.4,4,k),fbm(P*6,3,k+2),fbm(P*21,2,k+4);h=n[:,2];c=mel(np.broadcast_to(CHAIR,(len(u),3)),SOMBRE,ss(.42,.66,N1)*.65*ss(-.4,.5,h));c=mel(c,PALE,ss(.1,-.75,h+.3*(N2-.5))*.75);d,t=centres(P*4.,k+5,.9);g=ss(.40,.24,d);c=mel(c,NUIT,g*(t<.5)*.6*ss(-.5,.3,h));c=mel(c,PALE,g*(t>.80)*.55);pl=np.abs(np.sin(P[:,0]*8+2*N1+np.arctan2(P[:,2],P[:,1])))
        c=mel(c,PALE,ss(.55,.25,P[:,0])*.35);return c*(.66+.68*N2)[:,None]*(.84+.32*N3)[:,None],.034*g*(t<.5)+.018*(N2-.5)+.011*(N3-.5)-.011*(1-pl)*ss(1.1,.4,P[:,0])
    return f
TE=[(*ce(-.15),0,0),(*ce(-.145),.62,.56),(*ce(-.12),.86,.86),(*ce(-.07),1.00,1.02),(.02,0,.02,1.10,1.10),(.35,0,.0,1.12,1.13),(.70,0,-.02,1.04,1.07),(1.10,0,0,.98,1.00),(1.55,0,.04,.94,.96),(2.00,0,.04,.86,.88),(2.40,0,.02,.72,.74),(2.68,0,.0,.52,.54),(2.80,0,.0,.24,.25),(2.82,0,0,0,0)]
melC=lambda x0,x1:(lambda u,P:(lambda k:{'corps':1-k,'tete':k})(ss(x0,x1,P[:,0])))
corps(Tube(TE),26,26,melC(.2,1.1),p_chair(20),dens=1.3)
EY=A(1.55,.90,.26);DY=A(.16,.96,.20)/np.linalg.norm(A(.16,.96,.20));niv=lambda c,d,r,P:((P-c)@d)/r;RO=.34
def p_oeil(u,v,P,n):q=niv(EY,DY,RO,P);g=np.arctan2(P[:,2]-EY[2],P[:,0]-EY[0]);c=mel(np.broadcast_to(A(.40,.27,.08),(len(u),3)),A(.09,.035,.012),.55*np.abs(np.sin(g*17))+.3*ss(.90,.80,q));c=mel(c,NUIT*.4,ss(.945,.955,q));return mel(c,NUIT,ss(.76,.70,q)),0*u
def p_paup(u,v,P,n):c,r=p_chair(33)(u,v,P,n);q=niv(EY-DY*.12,DY,.49,P);return mel(mel(c,PALE,ss(.60,.82,q)*.5),NUIT,ss(.88,.95,q)*.8),r
corps(boule(EY-DY*.12,DY,.49,.80),12,20,'tete',p_paup,sym=True,dens=1.4);corps(boule(EY+DY*.03,DY,RO),14,20,'tete',p_oeil,sym=True,dens=3.,mat='oeil')
EN=[(.5,0,-.78,.28,.18),(.85,0,-.86,.40,.26),(1.25,0,-.93,.38,.28),(1.7,0,-.98,.30,.26),(2.05,0,-1.01,.24,.23),(2.20,0,-1.02,.26,.25),(2.25,0,-1.022,.22,.21),(2.26,0,-1.023,.12,.12),(2.262,0,-1.024,0,0)]
def p_ent(u,v,P,n):c,r=p_chair(41)(u,v,P,n);c=mel(c,PALE,.35+0*u);return mel(c,NUIT,ss(2.235,2.26,P[:,0])*.95),r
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
fabrique(a,OUT,TX,rough=.38,tn=1024,ech=1/K)
