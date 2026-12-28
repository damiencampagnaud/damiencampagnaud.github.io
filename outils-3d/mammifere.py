# Mammifères à poil : repères du corps, sens du poil, mèches, plis. S'utilise avec bipede.py (tête, pattes) ; chaque animal ajoute ensuite ses couleurs.
from bipede import *
from types import SimpleNamespace
def oreille(s,b,l,n,L,W,ep,k=.018):                               # coupe ouverte : b attache, l direction, n côté ouvert, L longueur, W largeur, ep épaisseur
    l=A(*l)/np.linalg.norm(l);n=A(*n);n=n-l*(n@l);n/=np.linalg.norm(n);R=np.stack([n,np.cross(l,n),l],1);b=A(*b)
    s.chain([(*b,W*.68),(*(b+l*L*.20),W*.60)],k=k*1.3);s.ell(tuple(b+l*L*.55),(ep,W,L*.47),k=k,rot=R);s.ell(tuple(b+l*L*.60+n*ep),(ep,W*.72,L*.36),GUEULE,.008,R,True)
def reperes_(s,t,Q,V,N,mat,te=(-.26,-.06),tz=(-.45,-.35),zj=.40,zp=.17,xc=1.86):      # zj : sous cette hauteur, tout est patte ; zp : pied ; xc : début du cou
    p=SimpleNamespace();p.V,p.N=V,N;p.gu,p.cr,p.co=[np.clip(m,0,1) for m in mat.T];p.co=ss(.35,.65,p.co);p.x,p.y,p.z=x,y,z=V.T;p.ay=np.abs(y);p.sg=np.sign(y);p.lx,p.ly,p.lz=t.loc(V);D,K,JO,JU,AT=reperes(s,V);p.JO,p.JU,p.AT=JO,JU,AT;n=len(V)
    p.n=lambda q,o=3,g=1:fbm(V*q,o,g);bd=np.full(n,1e9);h=np.zeros(n);arc=np.zeros(n);L=0.
    for a,b in zip(Q[:-1],Q[1:]):v=(b-a)[[0,2]];l=float(np.linalg.norm(v))+1e-9;v/=l;tt=np.clip(((x-a[0])*v[0]+(z-a[2])*v[1])/l,0,1);r=a[3]+tt*(b[3]-a[3]);dx,dz=x-a[0]-tt*l*v[0],z-a[2]-tt*l*v[1];d=np.hypot(dx,dz)/r;m=d<bd;bd=np.where(m,d,bd);h=np.where(m,.5+.5*(dz*v[0]-dx*v[1])/r,h);arc=np.where(m,L+tt*l,arc);L+=l
    p.h,p.arc,p.L=h,arc,L;p.te=ss(*te,p.lx)*ss(*tz,p.lz);mb=ss(1.75,1.15,D)*ss(.12,.45,K)*(1-p.te);ex=ss(1.02,1.14,bd)*(1-p.te)*(z<np.interp(x,Q[:,0],Q[:,2]))*ss(-.04,.10,x)*ss(xc,xc-.10,x)
    K=np.where(mb>.05,K,0);K=np.where(z<zp,2.6,K);p.K=np.maximum(np.maximum(K,1.5*ex*(z<2*zj)),2.2*ss(zj+.05,zj-.05,z));p.mb=np.maximum(np.maximum(mb,ex),ss(zj+.05,zj-.05,z))*(1-p.te);p.cou=ss(xc-.14,xc+.09,x)*(1-p.te);p.pe=(1-p.gu)*(1-p.co);p.f1,p.f2,p.f3=p.n(6,4,1),p.n(34,3,5),p.n(2.4,3,3);p.bas=p.mb*ss(zj+.18,zj-.20,z+.26*(p.f1-.5)+.10*(p.f2-.5));return p      # bas : pattes sombres, en dégradé irrégulier
def couche(p):                                                    # poids des sens « cou » et « vers le bas » : le poil reste couché, jamais planté droit dans la peau
    n=lambda d:ss(.62,.86,np.abs(p.N@(A(*d)/np.linalg.norm(d))));a=np.maximum(p.cou,n((-1,0,-.38)));return a,np.maximum(p.mb,a*n((-.62,0,-.78)))
def meches(p,t,q=(-.5,0,-1),xq=0.,zq=1.,f=100):                    # sens du poil : vers l'arrière et le bas ; q : la queue ; -> 0 à 1
    V=p.V
    def m(d,k):d=A(*d);d/=np.linalg.norm(d);u=V@d;return fbm((V-u[:,None]*d)*f+(u*f/11)[:,None]*d+1.6*A(1,.5,1)*(p.n(5,2,k+40)-.5)[:,None],3,k)
    a,b=couche(p);st=m((-1,0,-.38),11);st=st*(1-a)+m((-.62,0,-.78),12)*a;st=st*(1-b)+m((.08,0,-1),13)*b;st=st*(1-p.te)+m(t.R@A(-1,0,.12),14)*p.te;st=st*(1-p.cr)+m((-.45,0,1),15)*p.cr;cu=(p.x<xq)*(p.z<zq);p.cu=cu;return st*(1-cu)+m(q,16)*cu
def sens(p,t,f,q=(-.5,0,-1),xq=0.,zq=1.):                          # pour les poils fins de detail_commun : mêmes sens que les mèches ; f : force, 0 sur la peau nue
    c=((p.x<xq)*(p.z<zq)).astype(np.float32);a,b=couche(p);D=[(-1,0,-.38),(-.62,0,-.78),(.08,0,-1),tuple(t.R@A(-1,0,.12)),q];w=[(1-a)*(1-b)*(1-p.te),a*(1-b)*(1-p.te),b*(1-p.te),p.te]
    return D,np.stack([v*(1-c)*f for v in w]+[c*f],1).astype(np.float32)
def plis(p,e,cou=.07,force=1.):                                   # plis de la peau sous le poil : cou, aisselles, coudes et genoux, flancs
    d=.0085*pli((p.arc+.05*p.f1)/cou)*p.cou*ss(1.02,.7,p.h)*(.3+.7*ss(.42,.6,p.n(5,2,21)))+.0070*pli((p.AT+.05*p.f1)/.045)*ss(.10,.15,p.AT)*ss(.36,.22,p.AT)*(1-p.te)*ss(.98,.7,p.h)+.0055*pli((p.JU+.014*p.f2)/.030)*ss(1.6,.7,p.JO)*p.mb
    return -e*force*d*p.pe
def patte_(s,b,cap,l,w,h,co='',g=None,k=.22):                      # patte à quatre doigts et coussinets, posée au sol : b appui (x,y), l longueur devant l'appui, w demi-largeur, h hauteur ; g : longueur et grosseur des griffes
    x,y=b;d=A(math.cos(cap),math.sin(cap),0);o=A(-d[1],d[0],0);B=A(x,y,0);r=w*.33;s.ell((x-d[0]*l*.12,y-d[1]*l*.12,h*.52),(l*.62,w*.86,h*.52),k=.6*r,rot=np.stack([d,o,A(0,0,1)],1))
    for i in(-1.5,-.5,.5,1.5):
        a=i*.11;e=d*math.cos(a)+o*math.sin(a);q=1. if abs(i)<1 else .80;P=lambda t,z,m:(*(B+o*i*w*.53+e*l*t*q+A(0,0,max(z*h,r*m))),r*m);s.chain([P(-.10,.62,1.),P(.28,.74,1.02),P(.58,.70,1.04),P(.84,.46,1.02),P(1.02,.30,.84)],k=k*r,n=5)
        if g:c=A(*P(1.02,.30,.84)[:3])+A(0,0,r*.30)+e*r*.45;s.griffes.append((co,c,e+A(0,0,-.10),g[0],g[1],A(0,0,-.45)))
def fourrure(s,D,amp,L=.11,l=.034,ep=.03):                       # mèches en relief dans le volume : pointues, couchées, en tuiles ; D : [(direction, poids(P))] ; amp(P) : hauteur en mètres
    pas=max(1,s.n[0]//8);D0=s.d.copy()
    for i0 in range(0,s.n[0],pas):                                 # par tranches, pour la mémoire
        T=s.d[i0:i0+pas];I=np.nonzero(np.abs(T)<ep)
        if not len(I[0]):continue
        P=np.stack([s.ax[0][i0+I[0]],s.ax[1][I[1]],s.ax[2][I[2]]],1).astype(np.float32);a=amp(P);m=a>2e-4;I=tuple(q[m] for q in I);P,a=P[m],a[m]
        if not len(P):continue
        J=[i0+I[0],I[1],I[2]];g=lambda k,o:D0[tuple(np.clip(J[n]+(o if n==k else 0),0,s.n[n]-1) for n in range(3))];N=np.stack([g(k,2)-g(k,-2) for k in range(3)],1);N/=np.linalg.norm(N,axis=1,keepdims=True)+1e-9;P=P-N*np.clip(D0[tuple(J)],-ep,ep)[:,None]      # ramené à la surface : pas de touffe détachée
        h=np.zeros(len(P),np.float32);tw=np.zeros(len(P),np.float32)+1e-6
        for j,(d,w) in enumerate(D):
            d=A(*d)/np.linalg.norm(d);ww=w(P);pl=ss(.92,.60,np.abs(N@d));u=P@d;q=(P-u[:,None]*d)/l+1.1*(fbm(P*9,2,60+j)[:,None]-.5)*A(1,.6,1)
            for z,(f,v) in enumerate(((1.,1.),(1.7,.45))):
                d1,t1=centres(q*f,70+7*j+z,.85);ph=(u*f/L+t1*7.31)%1.;la=.80*np.sqrt(1-ph)+.10;h+=pl*ww*v*ph*np.clip(1-(d1/la)**2,0,1);tw+=ww*v
        T[I]-=a*(h/tw-.10)*1.6
def tache(p,x,y,z,r,q=4):return np.exp(-(np.sqrt((p.lx-x)**2+(np.abs(p.ly)-y)**2+(p.lz-z)**2)/r)**q)      # tache ronde sur la tête (oeil, narine)
