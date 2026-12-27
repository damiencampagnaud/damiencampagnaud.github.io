# Turrilites costatus, 11 cm de haut (taille estimée). Coquille relevée sur le spécimen de Rouen (Cangadoba, Commons, CC BY-SA 4.0), sur celui de la fiche (Hectonichus, CC BY-SA 3.0) et sur une base vue de dessous (M.-L. Taÿ Pamart, domaine public) :
# tour enroulée vers la gauche, 22 côtes par tour gonflées en tubercule vers le milieu, puis deux rangs de petits tubercules ronds ; le second est caché dans la suture, sauf au dernier tour. Corps et couleurs supposés.
import sys,os
OUTILS,OUT,TX=sys.argv[-3],sys.argv[-2],int(sys.argv[-1]);sys.path[:0]=[os.path.dirname(os.path.abspath(__file__)),OUTILS]
from cephalopode import *
RC,HW,HH,ZC,WER,PHI,NC,NN=1.12,1.12,1.50,9.6,1.30,-math.pi/2,22,2.6;K=1/10;a=Animal('turrilites')
CREME,OCRE,ROUX,BRUN,NUIT=A(.600,.530,.400),A(.400,.290,.150),A(.260,.090,.040),A(.085,.036,.024),A(.020,.016,.015)
rho=lambda t:WER**np.asarray(t,float)
def coupe(v):                                                                # tour de la section : v=0 contre l'axe, .5 au milieu de la face visible, .75 en haut ; -> (haut, dehors), de -1 à 1
    th=2*np.pi*(v-.5);c,s=np.cos(th),np.sin(th);q=(np.abs(c)**NN+np.abs(s)**NN)**(-1/NN);return s*q,c*q
cote=lambda t,h:t*NC+.22*h+.10*h*h                                           # côtes un peu penchées
onde=lambda t,h,l:np.exp(-(((cote(t,h))%1-.5)/l)**2)
dehors=lambda l:ss(-.10,.45,l)
G=lambda h,c,l:np.exp(-((h-c)/l)**2)
def relief(t,h,l):                                                           # en fraction de la demi-largeur du tour
    b=onde(t,h,.21)-.25;r=onde(t,h,.23)-.12
    return dehors(l)*(b*(.105*ss(.97,.62,h)*ss(-.20,.02,h)+.115*G(h,.10,.17))+r*(.165*G(h,-.42,.105)+.120*G(h,-.70,.085))-.045*G(h,-.17,.07))+b*.030*ss(-.72,-.93,h)*ss(-.75,-.2,l)
def place(t,h,l,k=1.):
    q=rho(t);al=PHI+2*np.pi*t;r=RC+l*HW*k;z=h*HH*k;w=WER;zb=ZC*(1-1/w)-HH/w*np.clip(1-np.clip(np.abs(r-RC/w)/(HW/w),0,1)**NN,0,1)**(1/NN)-(1-k)*HH;d=(z-zb)/.05;z=z-.05*np.where(d>30,d,np.log1p(np.exp(np.clip(d,-60,30))))      # le dessus se creuse sous le tour précédent
    return np.stack([q*r*np.cos(al),q*r*np.sin(al),ZC*(1-q)+q*z],1)*K
def surface(t0,t1,v0,v1):
    def f(u,v):v=v0+(v1-v0)*v;h,l=coupe(v);t=t0+(t1-t0)*u;b=relief(t,h,l);return place(t,h*(1+.35*b),l+b)
    return f
def p_coq(t0,t1,v0,v1):
    def f(u,v,P,n):
        P=P/K;v=v0+(v1-v0)*v;h,l=coupe(v);t=t0+(t1-t0)*u;q=rho(t);e=np.clip(q*1.5,.2,1);b=onde(t,h,.21)*dehors(l);N1,N2,N3=fbm(P*1.1,4,3),fbm(P*5,3,8),fbm(P*18,2,9)
        c=mel(np.broadcast_to(CREME,(len(u),3)),OCRE,ss(.35,.7,N1)*.6+.08);fl=cote(t,h)/2.75+.9*(fbm(P*A(.7,.7,.7)+3,4,23)-.5)+.18*(N2-.5);w=.5+.5*np.cos(2*np.pi*fl);m=ss(.52,.72,w)*ss(.30,.52,fbm(P*1.2+9,4,16)+.2*(N2-.5)+.10)*ss(-.98,-.6,h+.25*N2)      # flammes brunes, le long des côtes
        c=mel(c,ROUX,m*.78);c=mel(c,BRUN,m*ss(.42,.7,N2)*.6);tb=np.maximum(G(h,-.42,.10)*onde(t,h,.2),G(h,.10,.16)*onde(t,h,.19))*dehors(l);c=mel(c,CREME*1.25,np.clip(tb*.62+b*ss(0,.4,h)*.22,0,1));c=mel(c,BRUN,dehors(l)*(1-onde(t,h,.34))*ss(-.1,.1,h)*.55);c=mel(c,BRUN,(G(h,-.17,.06)+G(h,-.57,.05))*dehors(l)*.45)
        s=(cote(t,h)/NC+.006*np.sin(h*4))*2*np.pi*230+1.*(fbm(P*1.2,2,4)-.5);st=np.sin(s);fo=.55+.45*np.sin(np.floor(s/(2*np.pi))*2.4);li=ss(.1,1.,st)*fo;c=mel(c,CREME*1.1,li*.13);c=mel(c,BRUN,ss(.2,1.,-st)*.16);c=mel(c,A(.20,.23,.15),ss(.60,.76,fbm(P*1.9,4,12))*.32);c=mel(c,CREME*1.1,ss(-.012,.0,t)*.5)
        return c*(.66+.68*N2)[:,None]*(.86+.28*N3)[:,None],(.011*li+.012*(N2-.5)+.006*(N3-.5))*e*K
    return f
VV=np.r_[0,.08,.16,np.linspace(.24,.74,29),.82,.91,1]                          # mêmes points sur la face visible que le tour précédent : aucune fente à la jonction
def pas_(t0,t1,ph):k=np.array([(n+p)/NC for n in range(math.floor(t0*NC)-1,1) for p in ph]);k=k[(k>t0+.003)&(k<t1-.003)];return np.r_[0,(k-t0)/(t1-t0),1]      # tranches calées sur les côtes : arêtes nettes
P6,P4=(0,.22,.36,.5,.64,.78),(0,.30,.5,.70)
for t0,t1,ph,nv,v0,v1 in((-.5,0,P6,VV,0,1),(-1.,-.5,P6,VV,0,1),(-1.5,-1.,P6,28,.24,.74),(-2.5,-1.502,P4,28,.24,.74),(-3.5,-2.502,P4,20,.24,.74),(-5.5,-3.502,P4,14,.24,.74),(-7.5,-5.502,(0,.5),10,.24,.74),(-10.5,-7.502,(.25,),7,.24,.74)):
    nu=pas_(t0,t1,ph)
    tm=(t0+t1)/2;q=float(rho(tm));al=PHI+2*math.pi*tm;a.piece(Nappe(surface(t0,t1,v0,v1),2*np.pi*(RC+.8*HW)*q*K*(t1-t0),8.4*q*K*(v1-v0),(.5,(.5-v0)/(v1-v0),(math.cos(al),math.sin(al),0))),nu,nv,'coquille',p_coq(t0,t1,v0,v1),dens=1.2 if tm>-1.6 else 1.)
q=float(rho(-10.5));a.piece(boule((0,0,ZC*(1-q)*K+.3*q*K),(0,0,1),1.7*q*K),8,12,'coquille',lambda u,v,P,n:(np.broadcast_to(BRUN*1.6,(len(u),3))*1.,0*u),dens=.6)      # la première loge ferme la pointe
# lèvre, puis intérieur nacré de la loge
LO=.36;UU=(0,.03,.06,.09,1)
def dedans(u,v):h,l=coupe(v);t=np.interp(u,UU,(0,.004,.004,0,-LO));k=np.interp(u,UU,(1.,.985,.955,.90,.86));w=ss(.30,.09,u);b=relief(t,h,l)*w;return place(t,h*(1+.35*b),l+b,k)
def p_ded(u,v,P,n):P=P/K;N=fbm(P*3,3,14);c=mel(np.broadcast_to(CREME*1.15,(len(u),3)),A(.52,.38,.40),ss(.3,.7,N)*.6);return mel(c,NUIT,ss(.10,.36,u)*.96)*(.8+.4*N)[:,None],0*u
al=PHI-math.pi*LO;a.piece(Nappe(dedans,.45,.85,(.5,.5,(-math.cos(al),-math.sin(al),0))),np.r_[0,.03,.06,.09,np.linspace(.14,1,13)],44,'coquille',p_ded,dens=.8)
# le corps
MI=-.16;centre=lambda t:(lambda q,al:A(q*RC*math.cos(al),q*RC*math.sin(al),ZC*(1-q)+q*MI))(WER**t,PHI+2*math.pi*t)
F_=centre(.004)-centre(-.004);F_/=np.linalg.norm(F_);H_=A(0,0,1)-F_*F_[2];H_/=np.linalg.norm(H_);MO=np.stack([F_,np.cross(H_,F_),H_])
corps(a,centre(-.012),MO,.80,K,centre,(A(.255,.085,.095),A(.640,.440,.360),A(.080,.022,.034),A(.420,.220,.100),NUIT),graine=9,bras=.92)
fabrique(a,OUT,TX,rough=.40,tn=1024,ech=1/K)
