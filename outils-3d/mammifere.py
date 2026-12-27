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
def meches(p,t,q=(-.5,0,-1),xq=0.,zq=1.,f=100):                    # sens du poil : vers l'arrière et le bas ; q : la queue ; -> 0 à 1
    V=p.V
    def m(d,k):d=A(*d);d/=np.linalg.norm(d);u=V@d;return fbm((V-u[:,None]*d)*f+(u*f/11)[:,None]*d+1.6*A(1,.5,1)*(p.n(5,2,k+40)-.5)[:,None],3,k)
    st=m((-1,0,-.38),11);st=st*(1-p.cou)+m((-.62,0,-.78),12)*p.cou;st=st*(1-p.mb)+m((.08,0,-1),13)*p.mb;st=st*(1-p.te)+m(t.R@A(-1,0,.12),14)*p.te;st=st*(1-p.cr)+m((-.45,0,1),15)*p.cr;cu=(p.x<xq)*(p.z<zq);p.cu=cu;return st*(1-cu)+m(q,16)*cu
def plis(p,e,cou=.07,force=1.):                                   # plis de la peau sous le poil : cou, aisselles, coudes et genoux, flancs
    d=.0085*pli((p.arc+.05*p.f1)/cou)*p.cou*ss(1.02,.7,p.h)*(.3+.7*ss(.42,.6,p.n(5,2,21)))+.0070*pli((p.AT+.05*p.f1)/.045)*ss(.10,.15,p.AT)*ss(.36,.22,p.AT)*(1-p.te)*ss(.98,.7,p.h)+.0055*pli((p.JU+.014*p.f2)/.030)*ss(1.6,.7,p.JO)*p.mb
    return -e*force*d*p.pe
def tache(p,x,y,z,r,q=4):return np.exp(-(np.sqrt((p.lx-x)**2+(np.abs(p.ly)-y)**2+(p.lz-z)**2)/r)**q)      # tache ronde sur la tête (oeil, narine)
