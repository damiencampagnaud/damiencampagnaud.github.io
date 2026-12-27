# Poissons à mâchoires et à épines (« acanthodiens ») : un même patron, chaque espèce donne ses profils. Longueur 1, museau vers +x, y à gauche, z vers le haut.
# La bouche est une vraie fente : la peau passe les lèvres et tapisse une cavité ; la mâchoire du bas tourne autour des coins de la bouche, sans rien déchirer.
from pieces import *
IVOIRE,NUIT,GUEULE=A(.60,.50,.33),A(.014,.017,.020),A(.23,.055,.045)
class Corps(Nappe):
    # haut, bas : profils (x,z) de la lèvre à la queue ; nb : combien de points jusqu'au coin de la bouche ; milieu (x,z) et large (x,y) ; ouies(x) : épaisseur ajoutée sur les côtés ; arc : courbure des ouïes
    def __init__(s,haut,bas,nb,milieu,large,cav=.016,ex=.92,ouies=None,arc=(.26,.035)):
        s.xc=haut[nb-1][0];s.zm=haut[0][1];s.cav,s.ex,s.ouies,s.arc=cav,ex,ouies,arc;s.tau=np.linspace(0,1,160);s.F=[]
        for H in(haut,bas):
            C=cat([(x,z,0) for x,z in H],24).astype(float);T=C[:(nb-1)*24+1];d=np.r_[0,np.cumsum(np.hypot(*np.diff(T[:,:2],axis=0).T))];K=C[(nb-1)*24:];s.F.append((np.interp(s.tau,d/d[-1],T[:,0]),np.interp(s.tau,d/d[-1],T[:,1]),K[::-1,0],K[::-1,1],d[-1]))
        s.xf=haut[-1][0];g=lambda q:cat([(x,z,0) for x,z in q],24).astype(float)[::-1];s.M,s.W=g(milieu),g(large);a,b,c=.030,(s.F[0][4]+s.F[1][4])/2,s.xc-s.xf;t=a+b+c;s.ua,s.ub=a/t,(a+b)/t
        super().__init__(s.surf,t,2.4*(s.W[:,1].max()+(np.array(haut)[:,1].max()-np.array(bas)[:,1].min())/2),(.5,.02,(0,0,-1)))
    haut=lambda s,x:np.interp(x,s.F[0][2],s.F[0][3]);bas=lambda s,x:np.interp(x,s.F[1][2],s.F[1][3]);mil=lambda s,x:np.interp(x,s.M[:,0],s.M[:,1]);lar=lambda s,x:np.maximum(np.interp(x,s.W[:,0],s.W[:,1]),1e-5)
    def x0(s,u):return s.xc-(s.xc-s.xf)*np.clip((u-s.ub)/(1-s.ub),0,1)            # abscisse avant courbure des ouïes : les bords des ouïes suivent le maillage
    def u_de(s,x):return s.ub+(1-s.ub)*(s.xc-x)/(s.xc-s.xf)
    def surf(s,u,v):
        th=2*np.pi*(v-.25);co,si=np.cos(th),np.sin(th);k=np.abs(si)**s.ex;cy=np.sign(co)*np.abs(co)**s.ex;up=si>=0;hy=s.lar(s.xc)
        w=np.clip(u/s.ua,0,1);q=np.interp(w,(0,.3,.55,.75,.88,1),(0,.55,.84,.92,.96,1));e=np.interp(w,(0,.3,.55,.75,.88,1),(.7,1,.9,.45,0,0))*s.cav;t=np.clip((u-s.ua)/(s.ub-s.ua),0,1);X,Z=[np.where(up,np.interp(t,s.tau,s.F[0][i]),np.interp(t,s.tau,s.F[1][i])) for i in(0,1)]
        av=np.stack([s.xc+(X-s.xc)*k*q,hy*cy*q,s.zm+(Z-s.zm)*k+np.where(up,1,-1)*e*np.abs(si)**.6],1)
        y0=s.x0(u);x=y0+s.arc[1]*np.exp(-((y0-s.arc[0])/.055)**2)*si*si*ss(s.xc,s.xc-.03,y0);zc=s.mil(x);p=s.ouies(y0)*ss(.94,.55,np.abs(si)) if s.ouies else 0*x
        ar=np.stack([x,(s.lar(x)+p)*cy,zc+(np.where(up,s.haut(x),s.bas(x))-zc)*k],1);return np.where((u<s.ub)[:,None],av,ar)
    def cote(s,x,z):                                                         # point du flanc gauche le plus proche de (x,z), et sa normale
        U,Q=[m.ravel() for m in np.meshgrid(np.linspace(s.ua,s.u_de(x-.1),500),np.linspace(.255,.495,200))];P=s(U,Q);i=np.argmin((P[:,0]-x)**2+(P[:,2]-z)**2);return P[i],s.normale(U[i:i+1],Q[i:i+1])[0]
    def us(s,serre=()):                                                      # tranches : serrées aux lèvres, au museau et aux ouïes
        return np.unique(np.r_[s.ua*np.r_[0,.3,.5,.65,.78,.9,1],s.ua+(s.ub-s.ua)*np.r_[.03,.07,np.linspace(.12,1,15)],s.u_de(np.linspace(s.xc-.012,s.xf+.012,44)),s.u_de(np.array(serre)) if len(serre) else [],1])
VS=np.unique(np.r_[0,np.linspace(.02,.23,8),.243,.257,np.linspace(.27,.48,9),.5,1-np.r_[np.linspace(.02,.23,8),.243,.257,np.linspace(.27,.48,9)],1])
def rig(a,c,X,cou,nag):                                                      # X : coupures des os de la queue, de l'arrière vers l'avant ; cou : début de la tête
    z=lambda x:float(c.mil(x));Y=X[::-1];a.os('tronc',(Y[0],0,z(Y[0])),(cou,0,z(cou)));a.os('tete',(cou,0,z(cou)),(c.xc+.07,0,z(c.xc)),'tronc');a.os('machoire',(c.xc,0,c.zm),(c.xc+.06,0,c.zm-.01),'tete')
    for i in range(5):b=Y[i+1] if i<4 else c.xf;a.os(f'queue{i+1}',(Y[i],0,z(Y[i])),(b,0,z(b)),f'queue{i}' if i else 'tronc')
    a.os('nageoire',*nag,'tronc',sym=True);w=chaine([c.xf-.1,*X,cou,.7],['queue5','queue4','queue3','queue2','queue1','tronc','tete'])
    def corps(u,P):
        d=w(P[:,0]);t=(u-c.ua)/(c.ub-c.ua);d['tete']=np.where(u<c.ub,1.,d['tete']);[d.__setitem__(k,np.where(u<c.ub,0,z)) for k,z in list(d.items()) if k!='tete'];v=np.tile(VS,len(u)//len(VS));m=((v<.25)|(v>.75))*np.where(u<c.ub,1-.55*ss(.35,1.,t),.45*ss(c.xc-.07,c.xc,P[:,0]))
        d={k:z*(1-m) for k,z in d.items()};d['machoire']=m;return d
    return w,corps
bouche=lambda c:(lambda u:.12+.88*ss(c.ua*.93,c.ua*1.05,u))                   # l'intérieur de la bouche garde peu d'ombre cuite
fixe=lambda w,x:(lambda u,P:w(np.full(len(u),float(x))))
def voile(LE,TE,ep,cote=(0,1,0)):                                            # membrane entre un bord avant et un bord arrière, de la base à la pointe
    F,B=[cat([tuple(p) for p in q],20).astype(float) for q in(LE,TE)];tF,tB=[np.linspace(0,1,len(q)) for q in(F,B)];n=np.array(cote,float);n/=np.linalg.norm(n);I=lambda u,t,Q:np.stack([np.interp(u,t,Q[:,i]) for i in range(3)],1)
    def f(u,v):k=(1-np.cos(2*np.pi*v))/2;return I(u,tF,F)+(I(u,tB,B)-I(u,tF,F))*k[:,None]+n*(np.sin(2*np.pi*v)*(1-.72*k)*ep*(1-.75*u))[:,None]
    return Nappe(f,float(np.linalg.norm(np.diff(F,axis=0),axis=1).sum()),2*float(np.linalg.norm(F-B if len(F)==len(B) else F[:1]-B[:1],axis=1).max()),(.4,.2,n))
def epine(P,r,plat=.62,cote=(1,0,0)):                                        # épine effilée ; large d'avant en arrière
    m=len(P)-1;return Tube([(*p,r*(1-(i/m)**1.35)*(1 if i else .92)+(.0004 if i<m else 0),(r*(1-(i/m)**1.35)+(.0004 if i<m else 0))*plat) for i,p in enumerate(P)],large=cote)
def courbe(a,b,c,n=6):a,b,c=[np.array(q,float) for q in(a,b,c)];return [a+(b-a)*t+c*4*t*(1-t) for t in np.linspace(0,1,n+1)]
def p_epine(pale,brun,n=9,noeuds=1.,rel=.0016):                              # crêtes en long, garnies de petits nodules vers la base (relevés sur les fossiles de Fanjingshania)
    def peau(u,v,P,no):
        q=v*n;f=np.abs(q%1-.5)*2;cr=ss(1.,.35,f);nd=.5+.5*np.sin(u*95+np.floor(q)*2.1);g=cr*(1-noeuds*.55*(1-nd)*ss(.75,.2,u));N1,N2=fbm(P*60,3,5),fbm(P*300,3,6);c=mel(np.broadcast_to(pale*1.,(len(u),3)),brun,ss(.35,.75,N1)*.45+.35*ss(.25,.0,u));c=mel(c,brun*.35,(1-cr)*.75);c=mel(c,pale*1.35,ss(.7,1.,g)*.45);c=mel(c,brun*.6,ss(.80,1.,u)*.5);return c*(.75+.5*N2)[:,None],rel*g+.0003*N2
    return peau
def p_voile(base,rayon,bord,motif=None,rangs=26,pas=.0075):                  # petites écailles en rangées parallèles au bord avant, bord arrière plus sombre
    def peau(u,v,P,n):
        k=(1-np.cos(2*np.pi*v))/2;N1,N2=fbm(P*40,3,7),fbm(P*260,3,8);q=k*rangs*(1-.35*u);f=np.abs(q%1-.5)*2;g=np.abs(((u*.2)/pas+.5*(np.floor(q)%2))%1-.5)*2;b=ss(1.,.35,f)*ss(1.,.5,g);c=mel(np.broadcast_to(base*1.,(len(u),3)),rayon,b*.55);c=mel(c,bord,ss(.45,1.,k*.85+.35*u+.45*(N1-.5))*.80);c=mel(c,NUIT,(1-b)*.30)
        if motif is not None:c=mel(c,NUIT,motif(P)*.55)
        return c*(.72+.56*N2)[:,None],.0011*b
    return peau
def p_corps(c,dos,flanc,ventre,tache,motif,pas=.0088,N=78,tess=46.,pal=GUEULE,plus=None):  # écailles en losange, tête en petites plaques, contre-ombre
    def peau(u,v,P,n):
        x,y,z=P.T;N1,N2,N3=fbm(P*A(9,16,16),4,2),fbm(P*70,3,3),fbm(P*330,2,4);hh=np.where(u<c.ub,(z-c.zm)/(c.haut(c.xc)-c.zm),(z-c.mil(x))/(c.haut(np.maximum(x,c.xf))-c.mil(x)+1e-4));h=.55*n[:,2]+.45*np.clip(hh,-1,1)+.45*(N1-.5)
        q=mel(np.broadcast_to(ventre*1.,(len(u),3)),flanc,ss(-.55,.05,h));q=mel(q,dos,ss(.05,.70,h));q=mel(q,tache,motif(P,h,N1,N2)*ss(-.35,.25,h))
        a,b=x/pas+v*N,x/pas-v*N;fa,fb=a%1,b%1;al=(np.sin(np.floor(a)*12.9898+np.floor(b)*78.233)*43758.5)%1;m=np.minimum(np.minimum(fa,1-fa),np.minimum(fb,1-fb));jt=ss(.13,.02,m);bo=ss(0,.34,m)*(.55+.45*(1-(fa+fb)/2));st=.5+.5*np.sin((fa-fb)*13);ec=ss(c.arc[0]+.002,c.arc[0]-.004,c.x0(u))
        e=cell(P*tess);jh=ss(.10,.02,e);d,t=centres(P*tess*3.6,6,.85);tb=ss(.44,.16,d);joint=jt*ec+jh*(1-ec);q=q*(1+(.38*(al-.5)*ec+.30*(t-.5)*(1-ec)))[:,None];q=mel(q,NUIT,joint*.46);q=mel(q,ventre*1.15,(bo*st*ec*.16+tb*(1-ec)*.20)*ss(-.6,.4,h));r=.0016*bo*(.72+.28*st)*ec+(1-ec)*(.0010*ss(.02,.3,e)+.0007*tb)
        L=np.abs(z-(c.mil(x)+.22*(c.haut(x)-c.mil(x))))/pas;li=ss(.55,.2,L)*ss(c.arc[0],c.arc[0]-.05,x)*ss(-.40,-.30,x)*ss(.35,.6,np.abs(n[:,1]));q=mel(q,NUIT,li*.55);r=r-.0009*li
        if plus:q,r=plus(q,r,u,v,P,n,h,N2)
        w=ss(c.ua*1.02,c.ua*.94,u);t_=(u-c.ua)/(c.ub-c.ua);q=mel(q,flanc*.8,ss(.45,.10,np.abs(t_))*.75);q=mel(q,NUIT,ss(.035,.0,np.abs(t_))*.60*ss(.0,.012,np.abs(y-np.sign(y)*c.lar(c.xc))+np.abs(x-c.xc)));q=mel(q,pal,w);q=mel(q,NUIT,ss(c.ua*.45,c.ua*.1,u)*.85);return q*(.68+.64*N2)[:,None]*(.88+.24*N3)[:,None],r*(1-w)
    return peau
def oeil(a,c,x,z,r,iris,peau,anneau=1.45,plaques=0,enf=.42):
    E,D=c.cote(x,z);D=D*A(.75,1,.8);D/=np.linalg.norm(D);E=E-D*r*enf;e1=np.cross(D,A(0,0,1));e1/=np.linalg.norm(e1);e2=np.cross(D,e1)
    def p_o(u,v,P,n):w=P-E;q=np.arccos(np.clip(w@D/(np.linalg.norm(w,axis=1)+1e-12),-1,1));s=np.arctan2(w@e1,w@e2);st=.5+.5*np.sin(s*30+5*fbm(P*300,2,3));k=mel(np.broadcast_to(iris*.45,(len(u),3)),iris*1.25,st*ss(1.02,.74,q));k=mel(k,NUIT,ss(.86,1.05,q));return mel(k,NUIT*.2,ss(.74,.67,q)),0*u
    def p_a(u,v,P,n):w=P-E;s=np.arctan2(w@e1,w@e2);R=np.hypot(w@e1,w@e2)/(r*anneau);N=fbm(P*200,3,5);j=ss(.80,.97,np.abs((s/(2*np.pi)*plaques)%1-.5)*2) if plaques else 0*u;k=mel(np.broadcast_to(peau*1.,(len(u),3)),NUIT,np.maximum(j*.6,ss(.78,.66,R)*.85));return k*(.7+.6*N)[:,None],-.0012*j
    a.piece(boule(E,D,r,.95),14,20,'tete',p_o,sym=True,dens=2.2,mat='oeil');a.piece(boule(E-D*r*.42,D,r*anneau,.72),10,22,'tete',p_a,sym=True,dens=1.5)
