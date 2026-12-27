# Plumes en pièces nettes : chaque grande plume a son os et sa base, donc l'aile se replie comme une vraie. S'utilise avec pieces.py.
from pieces import *
import json
un=lambda v:np.asarray(v,float)/(np.linalg.norm(v)+1e-12)
class Plume:                                                     # base, direction, dehors, longueur, demi-largeur ; asym : part du côté avant (étroit) ; arc : courbure de côté ; chute : courbure vers le bas ; bombe : creux ; bout : part arrondie ; doux : normale de la peau dessous
    def __init__(s,B,d,n,L,w,asym=1.,arc=0.,chute=.05,bombe=.18,bout=.35,doux=0.,base=.16):
        s.B,s.d=np.asarray(B,float),un(d);n=un(n);s.n=un(n-s.d*(n@s.d));s.e=np.cross(s.n,s.d);s.n0=n;s.L,s.per,s.w=L,2*w,w;s.asym,s.arc,s.chute,s.bombe,s.bout,s.doux=asym,arc,chute,bombe,bout,doux;s.base=base
    def __call__(s,u,v):
        u,t=np.asarray(u,float),2*np.asarray(v,float)-1;f=(s.base+(1-s.base)*ss(.0,.24,u))*np.sqrt(np.clip(1-np.maximum(0,(u-1+s.bout)/s.bout)**2.4,0,1));q=s.w*f*t*np.where(t<0,s.asym,1.)
        return s.B+s.d*(s.L*u)[:,None]+s.e*(q+s.arc*s.L*u*u)[:,None]-s.n*(s.chute*s.L*u*u+s.bombe*s.w*f*t*t)[:,None]
    def normale(s,u,v,e=4e-3):
        u=np.clip(u,.01,.93);v=np.clip(v,2*e,1-2*e);n=np.cross(s(u+e,v)-s(u-e,v),s(u,v+e)-s(u,v-e));n/=np.linalg.norm(n,axis=1,keepdims=True)+1e-15;n*=np.where(n@s.n<0,-1,1)[:,None]
        if s.doux:n=n*(1-s.doux)+s.n0*s.doux;n/=np.linalg.norm(n,axis=1,keepdims=True)
        return n
def barbes(L,w,C,k,dense=11.,duvet=0.,relief=.012):               # texture d'une plume ; C(u,t,b) -> couleur, b : bruit le long des barbes ; duvet : barbes désordonnées
    def f(u,v,P,n):
        t=2*v-1;a=np.abs(t);x=u*L-a*w*.95;g=(t>0)*1.;z=lambda fx,fa,s:fbm(np.stack([x*fx,a*fa+7*g,0*x+s],1),3,k+int(s))
        o=z(1.5,1.6,1);b=z(dense*.75,1.1,2);b2=z(dense*.28,.7,3);ph=x*dense+duvet*3*(o-.5);st=.5+.5*np.cos(2*np.pi*ph);fe=ss(.70,.77,b2)*ss(.25,.8,a)*ss(.12,.3,u)
        ra=ss(.085,.035,a*(1.15-.55*u)*w/.9)*ss(.99,.9,u);c=C(u,t,o)*(.72+.42*b+.16*st)[:,None];c=c*(1-.55*fe)[:,None];c=mel(c,c*.35+A(.05,.045,.04),ra*.75);c=c*(.80+.20*ss(0,.10,1-a))[:,None]
        return c,relief*(.35*st+.6*b-1.3*fe+1.7*ra)
    return f
def poils(C,k,brins=11):                                          # mèche de duvet : des brins découpés, inégaux et un peu courbés ; C(u,b) -> couleur
    R=np.random.default_rng(k);fin,off,cou,tei=R.uniform(.62,1.,brins),R.uniform(-.25,.25,brins),R.uniform(-.9,.9,brins),R.uniform(.7,1.25,brins)
    def f(u,v,P,n):
        x=v*brins;al=np.zeros(len(u));te=np.ones(len(u))
        for i in range(brins):d=np.abs(x-(i+.5+off[i]+cou[i]*u*u*(1-abs(2*i/brins-1)*.5)));w=.62*(1-np.clip(u/fin[i],0,1)**2.2);q=np.clip((w-d)*5+.5,0,1)*(u<fin[i]);te=np.where(q>al,tei[i]*(1-.25*d),te);al=np.maximum(al,q)
        b=fbm(np.stack([u*3,v*4,0*u+k],1),3,k);return C(u,b)*(te*(.60+.40*ss(0,.6,u))*(.75+.5*b))[:,None],.0*u,al
    return f
def rot(d0,n0,d1,n1):                                            # rotation qui amène (direction, dehors) sur (direction, dehors)
    def F(d,n):d=un(d);n=un(n);n=un(n-d*(n@d));return np.stack([d,np.cross(n,d),n],1)
    return F(d1,n1)@F(d0,n0).T
def axe_angle(R):                                                # -> axe dans le repère du jeu (x, z, -y), angle
    a=math.acos(max(-1,min(1,(np.trace(R)-1)/2)));v=un([R[2,1]-R[1,2],R[0,2]-R[2,0],R[1,0]-R[0,1]]);return [round(float(q),3) for q in(v[0],v[2],-v[1],a)]
def couvre(a,T,U,esp,L,w,poids,var,hasard,lever=.17,dire=None,garde=None,sym=True,rentre=.04,nu=(0,.45,.80,.94,1.),chute=.0,doux=.6,sens=-1,bout=.55,mat='peau',base=.16):   # tapis de petites plumes sur un tube ; U : rangs ; var(P,n,u) -> plume modèle ; poids(u) -> {os: poids}
    k=0
    for i,u in enumerate(U):
        vs=np.linspace(0,1,49);C=T(np.full(49,u),vs);m=max(3,int(round(np.linalg.norm(np.diff(C,axis=0),axis=1).sum()/(esp(u) if callable(esp) else esp))));v=(np.arange(m)+.5*(i%2)+.25)/m%1;P=T(np.full(m,u),v);N=T.normale(np.full(m,u),v);D=sens*(T(np.full(m,min(1,u+.01)),v)-T(np.full(m,max(0,u-.01)),v))
        for p,n,d,vv in zip(P,N,D,v):
            if (sym and p[1]<-1e-6) or (garde and not garde(p,n,u)):continue
            d=un(dire(p,n,u)) if dire else un(d);d=un(d-n*(d@n));r=hasard.random(4);l=L(u) if callable(L) else L;ww=w(u) if callable(w) else w;ly=(r[0]-.5)*.34;h=lever*(.6+.8*r[1]);u2=u+sens*l/T.L;q=[T(np.array([np.clip(u2+e,.004,.996)]),np.array([w_]))[0] for e,w_ in((0,vv),)][0];n2=T.normale(np.array([np.clip(u2,.02,.98)]),np.array([vv]))[0];d=un(q+n2*l*h*1.3-p+np.cross(n,d)*ly*l) if not dire else un(d*math.cos(h)+n*math.sin(h));z=poids(np.array([u]));z={q:float(np.ravel(b)[0]) for q,b in z.items()}
            a.piece(Plume(p-n*rentre,d,n,l*(.85+.3*r[2]),ww*(.9+.2*r[3]),chute=chute+h*.45,bombe=.32,bout=bout,doux=doux,base=base),list(nu),2,(lambda u_,X,z=z:{q:np.full(len(u_),b) for q,b in z.items()}),None,sym=sym,ile=var(p,n,u),mat=mat);k+=1
    return k
def lisse(X,Y):                                                  # courbe douce passant près des points relevés
    xs=np.linspace(X[0],X[-1],400);y=np.interp(xs,X,Y);k=np.exp(-(np.arange(-18,19)/9.)**2);k/=k.sum();z=np.convolve(np.pad(y,18,mode='reflect',reflect_type='odd'),k,'valid');z[-6:]=y[-6:];return lambda x:np.interp(x,xs,z)
class Crane:                                                     # tête : O jointure arrière, pente, L longueur ; x de l'arrière (0) au bout (1), z au-dessus de la ligne de la bouche ; T dessus, B demi-largeur, M dessous de la mâchoire, en longueurs de tête
    def __init__(s,O,pente,L,X,T,B,XM,M):s.O,s.L=np.array(O,float),L;p=math.radians(pente);s.a,s.h=np.array([math.cos(p),0,math.sin(p)]),np.array([-math.sin(p),0,math.cos(p)]);s.X,s.XM,s.top,s.lar,s.bas=X,XM,lisse(X,T),lisse(X,B),lisse(XM,M)
    def w(s,x,y,z):return s.O+s.a*(np.asarray(x,float)*s.L)[...,None]+np.array([0,1,0])*(np.asarray(y,float)*s.L)[...,None]+s.h*(np.asarray(z,float)*s.L)[...,None]
    def loc(s,P):return ((P-s.O)@s.a)/s.L,P[:,1]/s.L,((P-s.O)@s.h)/s.L
    def haut(s,u,v):
        x=s.X[0]+(s.X[-1]-s.X[0])*(1-(1-u)**1.35);t=2*np.pi*(v-.25);c,q=np.cos(t),np.sin(t);w,h=np.maximum(s.lar(x),0),np.maximum(s.top(x),0);return s.w(x,w*np.sign(c)*np.abs(c)**.88*(1-.16*np.maximum(q,0)),np.where(q>0,h*np.abs(q)**.95,.006*np.abs(q)*ss(1.,.9,x)))
    def mach(s,u,v):
        x=s.XM[0]+(s.XM[-1]-s.XM[0])*(1-(1-u)**1.35);t=2*np.pi*(v-.25);c,q=np.cos(t),np.sin(t);w,h=np.maximum(s.lar(np.minimum(x,.995)),0)*.95,np.maximum(s.bas(x),0);return s.w(x,w*np.sign(c)*np.abs(c)**.88,np.where(q<0,-h*np.abs(q)**.92-.0012,-.0012-.002*np.abs(q)))
def oeil(a,C,D,r,iris,paupiere,tour=.8,sens=1,h=np.array([0,0,1.])):   # globe peint et bourrelet des paupières ; C centre, D vers dehors, r rayon
    D=un(D);e1=un(np.cross(D,h));e2=np.cross(e1,D)
    def p(u,v,P,n):q=(P-C)@D/r;o=np.where(q>0,np.sqrt(np.maximum(1-q*q,0)),2);b=fbm(P*18/r,3,27);c=mel(np.broadcast_to(iris,(len(u),3))*(.55+.9*b)[:,None],A(.012,.008,.006),ss(.70,.80,o));return mel(c,A(.002,.002,.002),ss(.45,.40,o)),0*u
    a.piece(boule(C,D,r),16,18,'tete',p,sym=True,mat='oeil',dens=2.4/tour,ombre=lambda u:.2+0*u)
    def f(u,v):
        t,q=2*np.pi*u,2*np.pi*v;hb=ss(-.6,.6,np.sin(t));R=r*np.stack([np.cos(t),np.sin(t)*(.86-.06*hb)],1);g=.13*r*(1+.15*np.abs(np.cos(t)));E=e1*R[:,:1]+e2*R[:,1:];U=E/np.linalg.norm(E,axis=1,keepdims=True);return C+E+D*(r*(.47+.09*hb))[:,None]+U*(g*np.cos(q)*1.5)[:,None]+D*(g*np.sin(q))[:,None]
    a.piece(Nappe(f,6.5*r,1.4*r,(.25,.25,D)),22,7,'tete',lambda u,v,P,n:(np.broadcast_to(paupiere,(len(u),3))*(.6+.7*fbm(P*6/r,3,28))[:,None],.03*r*fbm(P*9/r,2,29)),sym=True,dens=1.8/tour)
