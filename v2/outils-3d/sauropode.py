# Grands herbivores à long cou : cou en tube incliné, pieds en colonne, épines. S'utilise avec bipede.py.
from bipede import *
def tube(s,LO,C,x0,x1,xf,k=.03):                                 # C : x, z, rayon, largeur relative, mesurés à la vraie taille même là où la tête est grossie ; le tube s'efface après xf
    Q=cat([(x,0,z,r,l) for x,z,r,l in C],5);i0,i1=np.searchsorted(s.ax[0],(x0,x1));zz=[LO.inv((x,0,z))[0][2] for x,z,r,l in C if x>=x0-1];k0,k1=np.searchsorted(s.ax[2],(min(zz)-3,max(zz)+2))
    X=[q.ravel() for q in np.meshgrid(s.ax[0][i0:i1],s.ax[1],s.ax[2][k0:k1],indexing='ij')];q=LO(np.stack(X,1).astype(np.float32));d=np.full(len(q),9.,np.float32)
    for a,b in zip(Q[:-1],Q[1:]):
        if b[0]<x0-1:continue
        v=(b-a)[[0,2]];t=np.clip(((q[:,0]-a[0])*v[0]+(q[:,2]-a[2])*v[1])/(v@v+1e-12),0,1);r=a[3]+t*(b[3]-a[3]);l=a[4]+t*(b[4]-a[4]);d=np.minimum(d,(np.sqrt((q[:,0]-a[0]-t*v[0])**2+(q[:,2]-a[2]-t*v[1])**2+(q[:,1]/l)**2)-r)*l)
    d=d*(1+(LO.k-1)*ss(LO.xa,LO.xb,X[0]))+.75*np.maximum(X[0]-xf,0);s.mix((slice(i0,i1),slice(None),slice(k0,k1)),d.astype(np.float32).reshape(i1-i0,len(s.ax[1]),k1-k0),k,CHAIR)
def pied_arriere(s,c,cap,r,l,co):                                # coussin sous le talon, cinq doigts courts, trois griffes tournées vers l'extérieur
    x,y,z=c;sg=np.sign(y);f=A(math.cos(cap),math.sin(cap),0);w=A(-f[1],f[0],0)*sg;o=A(x,y,0)
    s.chain([(x,y,z,r*.92),(*(o+f*.03*r+A(0,0,z*.55)),r*1.02),(*(o+f*.10*r+A(0,0,r*.55)),r*1.14)],k=.12,n=4);s.ell(tuple(o-f*.22*r+A(0,0,r*.36)),(r*1.0,r*.98,r*.38),k=.12);s.ell(tuple(o+f*.40*r+A(0,0,r*.34)),(r*1.02,r*1.10,r*.36),k=.12)
    for i,a in enumerate((-46,-20,6,34,62)):
        a=math.radians(a);d=f*math.cos(a)+w*math.sin(a);q=.36 if i<3 else .30;s.chain([(*(o+f*.25*r+d*r*v+A(0,0,r*h)),r*q*e) for v,h,e in((.45,.52,1.),(.85,.40,1.),(1.12,.30,.86))],k=.05,n=4)
        if i<3:e=f*math.cos(a+.45)+w*math.sin(a+.45);s.griffes.append(('pied'+co,o+f*.25*r+d*r*1.16+A(0,0,r*.36),e+A(0,0,-.18),l*(1,.9,.72)[i],l*.27,A(0,0,-.30)))
def pied_avant(s,c,cap,r,l,co):                                  # colonne : doigts réunis en fer à cheval, une seule griffe, au pouce
    x,y,z=c;sg=np.sign(y);f=A(math.cos(cap),math.sin(cap),0);w=A(-f[1],f[0],0)*sg;o=A(x,y,0)
    s.chain([(x,y,z,r*.95),(*(o+A(0,0,z*.55)),r*.96),(*(o+f*.05*r+A(0,0,r*.60)),r*1.10)],k=.08,n=4);s.ell(tuple(o+f*.08*r+A(0,0,r*.36)),(r*1.18,r*1.16,r*.38),k=.08)
    for a in(-52,-18,16,50):a=math.radians(a);d=f*math.cos(a)+w*math.sin(a);s.chain([(*(o+d*r*v+A(0,0,r*h)),r*.30) for v,h in((.80,.95),(.98,.55),(1.04,.28))],k=.05,n=3)
    d=f*.62-w*.78;s.chain([(*(o+d*r*.75+A(0,0,r*.80)),r*.34),(*(o+d*r*1.12+A(0,0,r*.58)),r*.27)],k=.05,n=3);s.griffes.append(('main'+co,o+d*r*1.10+A(0,0,r*.56),d+f*.6+A(0,0,-.22),l,l*.25,A(0,0,-.22)))
def os_pattes(s,L):
    for g,P,noms,pa,r in L:a,b,c=P;s.os(noms[0]+g,a,b,pa,r[0]);s.os(noms[1]+g,b,c,noms[0]+g,r[1]);s.os(noms[2]+g,(c[0],c[1],c[2]*.8),(c[0]+.05,c[1],.05),noms[1]+g,r[2])
AV,AR=('bras','avantbras','main'),('cuisse','jambe','pied')
def naseaux(t,x,z,r):                                            # cherche la surface de la tête à cet endroit puis y creuse la narine, bordée d'un bourrelet
    s=t.s;Y=np.linspace(.34,.02,130);P=np.stack([t.w(x,y,z) for y in Y]);d=lit(s.d,(P-s.o)/s.h);y=float(Y[np.argmax(d<0)])
    for g in(1,-1):t.ch([(x-1.5*r,g*(y-.35*r),z+.55*r,r*.75),(x-.2*r,g*(y-.25*r),z+1.25*r,r*.75),(x+1.3*r,g*(y-.7*r),z+.5*r,r*.6)],k=1.1*r);t.ch([(x-1.1*r,g*(y+.15*r),z+.1*r,r*.50),(x,g*(y+.05*r),z+.1*r,r*.80),(x+1.0*r,g*(y-.45*r),z-.35*r,r*.45)],k=.8*r,cut=True)
    t.nar=(x,y-.35*r,z,r*1.15)
def robe(base,LO,t,cou,x0,pas,coul,force):                       # anneaux sombres sur le dessus du cou, perpendiculaires à lui
    X,Z,R,_=(A(*c) for c in zip(*cou));L=np.r_[0,np.cumsum(np.hypot(np.diff(X),np.diff(Z)))];S=np.interp(np.linspace(0,1,len(X)),np.linspace(0,1,len(X)),np.gradient(Z)/np.hypot(np.gradient(X),np.gradient(Z)))
    def f(V,N,mat):
        c,dep,e,g=base(V,N,mat);q=LO(V);x,y,z=q.T;sn=np.interp(x,X,S);dz=z-np.interp(x,X,Z);h=dz*np.sqrt(1-sn**2)/np.interp(x,X,R);a=np.interp(x,X,L)+dz*sn;f1=fbm(q*3.1,3,81);f2=fbm(q*9,3,82);lx,_,lz=t.loc(V)
        w=.5+.5*np.cos(2*np.pi*(a+.55*(f1-.5))/pas);m=ss(.50,.82,w+.5*(f2-.5))*ss(-.45,.20,h+.5*(f1-.5))*ss(x0-.3,x0+.3,x)*ss(.02,-.25,lx)*(1-mat[:,0]);return mel(c,A(*coul)*(.7+.6*f2)[:,None],m*force),dep,e,g
    return f
