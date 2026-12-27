# Goniatites crenistria, 7 cm de diamètre. Coquille presque ronde, tours qui se recouvrent, ombilic étroit mais ouvert, stries de croissance ondulées croisées par de fines lignes en spirale (Wikipédia, Goniatites) ;
# proportions relevées sur la photo de la fiche et sur « Goniatitidae - Goniatites species » (Commons). Corps, dix bras, yeux, entonnoir et couleurs supposés : seule la coquille est connue. Mêmes os que les autres ammonites (3d/ammonite.js).
import sys,os
OUTILS,OUT,TX=sys.argv[-3],sys.argv[-2],int(sys.argv[-1]);sys.path[:0]=[os.path.dirname(os.path.abspath(__file__)),OUTILS]
from pieces import *
R,WER,HR,WR,PHI,NS,HC,SC=4.02,1.82,.875,.96,math.radians(-62),120,.50,.74;K=1/7;a=Animal('goniatites');H=np.random.default_rng(5)
CREME,OCRE,ROUX,BRUN,NUIT=A(.56,.45,.29),A(.36,.21,.085),A(.215,.090,.034),A(.075,.036,.022),A(.022,.014,.014)
CHAIR,PALE,SOMBRE=A(.23,.105,.115),A(.62,.44,.35),A(.065,.030,.050)
rho=lambda t:R*WER**t
def coupe(v):                                                                # tour de la section : v=0 au milieu du bord intérieur ; -> (hauteur, largeur), de -1 à 1 ; plus large vers l'ombilic
    th=2*np.pi*(v-.25);c,s=np.cos(th),np.sin(th);n=2.12;q=(np.abs(c)**n+np.abs(s)**n)**(-1/n);h,l=s*q,c*q;return h,l*(1-.10*h)
angle=lambda h,l:np.arctan2(np.abs(l),h)                                     # 0 au milieu du dos, pi à l'ombilic
def lag(h,l):k=angle(h,l);return .0135*np.exp(-(k/.30)**2)-.0065*np.exp(-((k-.72)/.34)**2)+.0075*np.exp(-((k-1.45)/.42)**2)      # stries en vague : creux au milieu du dos, avancée, creux sur le flanc
def place(t,h,l,k=1.):
    al=PHI+2*np.pi*t;r=rho(t);hh=r*HR/2;x=r-hh+h*hh*k;return np.stack([x*np.cos(al),l*r*WR/2*k,x*np.sin(al)],1)*K
def surface(t0,t1):
    def f(u,v):h,l=coupe(v);return place(t0+(t1-t0)*u-lag(h,l),h,l)
    return f
def p_coq(t0,t1):
    def f(u,v,P,n):
        P=P/K;h,l=coupe(v);t=t0+(t1-t0)*u;k=angle(h,l);N1,N2,N3=fbm(P*1.3,4,3),fbm(P*7,3,8),fbm(P*26,2,9)
        q=t*13+.30*np.sin(k*2.6+.6)+.8*(fbm(P*1.0+3,3,6)-.5);w=np.abs((q%1)-.5)*2+.38*(N2-.5)+.25*(N1-.5);lar=.50+.16*np.cos(k*2.)-.22*np.exp(-((k-.85)/.17)**2);ba=ss(lar-.07,lar+.07,1-w)      # flammes rousses qui partent de l'ombilic, presque coupées sur l'épaule
        c=mel(np.broadcast_to(CREME,(len(u),3)),OCRE,ss(.35,.7,N1)*.45+.12);c=mel(c,OCRE,ss(.55,.0,k)*.30);c=mel(c,ROUX,ba*.94);c=mel(c,BRUN,ba*ss(.30,.0,w)*.70);c=mel(c,BRUN,ss(2.35,2.85,k)*.55)
        s=t*NS*2*np.pi+.8*(fbm(P*1.6,2,4)-.5);st=np.sin(s);fo=.6+.4*np.sin(np.floor(s/(2*np.pi))*2.4);sp=np.sin(k*62+1.5*(N1-.5));gr=ss(.0,.9,st)*fo;c=mel(c,CREME,gr*.20*(.6+.4*sp));c=mel(c,BRUN,ss(.1,1.,-st)*.24);c=mel(c,BRUN,ss(.3,1.,-sp)*.12)
        c=mel(c,A(.20,.22,.13),ss(.60,.76,fbm(P*2.6,4,12))*.30);c=mel(c,CREME*1.1,ss(-.02,.0,t)*.5);e=np.clip(rho(t)/R*1.4,.2,1)
        return c*(.66+.68*N2)[:,None]*(.86+.28*N3)[:,None],(.016*gr*(1+.45*sp)*e+.0045*sp*e+.008*(N2-.5)+.004*(N3-.5))*K
    return f
for t0,t1,nu,nv in((-.25,0,24,48),(-.5,-.25,22,48),(-.75,-.5,22,44),(-1.05,-.75,24,40),(-1.5,-1.05,24,28),(-2.1,-1.5,20,20),(-2.9,-2.1,18,14)):      # les tours cachés n'ont que peu de facettes
    tm=(t0+t1)/2;e=place(np.array([tm]),np.array([1.]),np.array([0.]))[0];a.piece(Nappe(surface(t0,t1),2*np.pi*.8*rho(tm)*K*(t1-t0),2.9*rho(tm)*HR*K*.95,(.5,.5,e)),nu,nv,'coquille',p_coq(t0,t1),dens=1.2 if tm>-.8 else .45,ombre=lambda u:.80+0*u)
a.piece(boule((0,0,0),(0,1,0),.21*K),10,14,'coquille',lambda u,v,P,n:(np.broadcast_to(BRUN*.8,(len(u),3))*1.,0*u),dens=.4)      # la toute première loge, ronde, ferme le centre de l'enroulement
# lèvre, puis intérieur nacré de la loge
LO=.36;UU=(0,.03,.06,.09,1)
def dedans(u,v):h,l=coupe(v);t=np.interp(u,UU,(0,.0030,.0030,0,-LO));k=np.interp(u,UU,(1.,.988,.968,.950,.94));return place(t-lag(h,l),h,l,k)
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
# pivot du corps cherché pour que rien ne traverse la coquille quand il rentre de 0,542 rad
a.os('coquille',(0,0,0),(0,0,R*.5*K));a.os('corps',A(.8,0,0)*K,A(.8,0,2.)*K,'coquille');a.os('tete',mo((.1,0,0)),mo((1.9,0,0)),'corps')
def p_chair(k):
    def f(u,v,P,n):
        N1,N2,N3=fbm(P*1.4,4,k),fbm(P*6,3,k+2),fbm(P*21,2,k+4);h=n[:,2];c=mel(np.broadcast_to(CHAIR,(len(u),3)),SOMBRE,ss(.42,.66,N1)*.65*ss(-.4,.5,h));c=mel(c,PALE,ss(.1,-.75,h+.3*(N2-.5))*.75);d,t=centres(P*4.,k+5,.9);g=ss(.40,.24,d);c=mel(c,NUIT,g*(t<.5)*.6*ss(-.5,.3,h));c=mel(c,PALE,g*(t>.80)*.55);pl=np.abs(np.sin(P[:,0]*8+2*N1+np.arctan2(P[:,2],P[:,1])))
        c=mel(c,PALE,ss(.55,.25,P[:,0])*.35);return c*(.66+.68*N2)[:,None]*(.84+.32*N3)[:,None],.034*g*(t<.5)+.018*(N2-.5)+.011*(N3-.5)-.011*(1-pl)*ss(1.1,.4,P[:,0])
    return f
TE=[(*ce(-.16),0,0),(*ce(-.155),1.05,.62),(*ce(-.13),1.62,.96),(*ce(-.075),1.84,1.06),(.02,0,.02,1.80,1.06),(.35,0,.0,1.52,1.04),(.70,0,-.02,1.18,1.02),(1.10,0,0,.98,.98),(1.55,0,.04,.94,.96),(2.00,0,.04,.86,.88),(2.40,0,.02,.72,.74),(2.68,0,.0,.52,.54),(2.80,0,.0,.24,.25),(2.82,0,0,0,0)]
melC=lambda x0,x1:(lambda u,P:(lambda k:{'corps':1-k,'tete':k})(ss(x0,x1,P[:,0])))
corps(Tube(TE),26,26,melC(.2,1.1),p_chair(20),dens=1.3)
EY=A(1.55,.90,.26);DY=A(.16,.96,.20)/np.linalg.norm(A(.16,.96,.20));niv=lambda c,d,r,P:((P-c)@d)/r;RO=.34
def p_oeil(u,v,P,n):q=niv(EY,DY,RO,P);g=np.arctan2(P[:,2]-EY[2],P[:,0]-EY[0]);c=mel(np.broadcast_to(A(.40,.27,.08),(len(u),3)),A(.09,.035,.012),.55*np.abs(np.sin(g*17))+.3*ss(.90,.80,q));c=mel(c,NUIT*.4,ss(.945,.955,q));return mel(c,NUIT,ss(.76,.70,q)),0*u
def p_paup(u,v,P,n):c,r=p_chair(33)(u,v,P,n);q=niv(EY-DY*.12,DY,.49,P);return mel(mel(c,PALE,ss(.60,.82,q)*.5),NUIT,ss(.88,.95,q)*.8),r
corps(boule(EY-DY*.12,DY,.49,.80),12,20,'tete',p_paup,sym=True,dens=1.4);corps(boule(EY+DY*.03,DY,RO),14,20,'tete',p_oeil,sym=True,dens=3.,mat='oeil')
EN=[(.5,0,-.55,.28,.18),(.85,0,-.68,.40,.26),(1.25,0,-.78,.38,.28),(1.7,0,-.85,.30,.26),(2.05,0,-.88,.24,.23),(2.20,0,-.89,.26,.25),(2.25,0,-.892,.22,.21),(2.26,0,-.893,.12,.12),(2.262,0,-.894,0,0)]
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
