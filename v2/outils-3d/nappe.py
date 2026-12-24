# Nappe mince horizontale (aile étalée, éventail de plumes) : contour (x,y) du côté gauche, demi-épaisseur e, hauteur z = zf(x,y)
from sculpte2 import *
def nappe(s,P,e,zf,k=.01,col=None):
    P=np.array(P,np.float32);xx,yy=[s.ax[i] for i in(0,1)];x,y=np.meshgrid(xx,yy,indexing='ij');d=np.full(x.shape,9e9);g=np.zeros(x.shape,bool)
    for a,b in zip(P,np.roll(P,-1,0)):
        v=b-a;px,py=x-a[0],y-a[1];t=np.clip((px*v[0]+py*v[1])/(v@v+1e-12),0,1);d=np.minimum(d,np.hypot(px-t*v[0],py-t*v[1]))
        if v[1]:g^=((a[1]>y)!=(b[1]>y))&(x<v[0]*py/v[1]+a[0])
    d=np.where(g,-d,d);Zc=zf(x,y);lo=np.append(P.min(0)-3*k,Zc[d<2*k].min()-6*e-3*k);hi=np.append(P.max(0)+3*k,Zc[d<2*k].max()+6*e+3*k);sl,(X,Y,Z)=s.box(lo,hi);i=sl[:2]
    s.R=e;s.mix(sl,np.maximum(d[i][...,None],np.abs(Z-Zc[i][...,None])-e).astype(np.float32),k,col);s.R=.1
