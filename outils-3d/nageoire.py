# Nageoire mince : contour lu sur la planche (x,z), épaisseur e, y = y0 + pente*(z0-z)
from sculpte2 import *
IV=(.6,.48,.3)
def contour(P,x,z):                      # distance signée à un polygone (négative dedans)
    d=np.full(x.shape,9e9);sg=np.ones(x.shape)
    for a,b in zip(P,np.roll(P,-1,0)):
        v=b-a;px,pz=x-a[0],z-a[1];t=np.clip((px*v[0]+pz*v[1])/(v@v),0,1);d=np.minimum(d,(px-t*v[0])**2+(pz-t*v[1])**2)
        c=np.stack([z>=a[1],z<b[1],v[0]*pz>v[1]*px]);sg*=np.where(c.all(0)|(~c).all(0),-1,1)
    return sg*np.sqrt(d)
def aile(s,P,e,y0=0.,z0=0.,m=0.,k=.03,col=None,bord=8.):
    P=np.array(P,np.float32);lo,hi=P.min(0)-3*k-4*s.h,P.max(0)+3*k+4*s.h;Y=[y0+m*(z0-z) for z in(lo[1],hi[1])]
    sl,(X,Y_,Z)=s.box(A(lo[0],min(Y)-6*e-3*k,lo[1]),A(hi[0],max(Y)+6*e+3*k,hi[1]));x,z=np.broadcast_arrays(X[:,0,:],Z[:,0,:])
    d=contour(P,x,z)[:,None,:];th=e*np.clip(-d/(bord*e),.3,1);q=(np.abs(Y_-y0-m*(z0-Z))/math.hypot(1,m)-th)
    s.R=e;s.mix(sl,np.maximum(d,q).astype(np.float32),k,col);s.R=.1
def peau_y(s,x,z):                       # demi-largeur du corps en (x,z)
    i,k=round((x-s.o[0])/s.h),round((z-s.o[2])/s.h);return float(s.ax[1][np.nonzero(s.d[i,:,k]<0)[0].max()])
def sans_oeil(ex,ez,r,dx,dz=0.):         # l'oeil dessiné sur la planche ne doit pas se répéter sur le crâne : on prend la peau d'à côté
    def f(V,N,tag,xz):
        d=np.hypot(xz[:,0]-ex,xz[:,1]-ez)<r;return xz+np.where(d[:,None],A(dx,dz),0)
    return f
