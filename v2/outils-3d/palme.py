# Nageoire à plat : comme aile() de nageoire.py, mais le contour est lu dans le plan (x,y) et l'épaisseur est verticale ; z = z0 - m*(y-y0)
from nageoire import *
def palme(s,P,e,z0=0.,y0=0.,m=0.,k=.03,bord=4.):
    P=np.array(P,np.float32);lo,hi=P.min(0)-3*k-4*s.h,P.max(0)+3*k+4*s.h;Z_=[z0-m*(y-y0) for y in(lo[1],hi[1])]
    sl,(X,Y,Z)=s.box(A(lo[0],lo[1],min(Z_)-6*e-3*k),A(hi[0],hi[1],max(Z_)+6*e+3*k));x,y=np.broadcast_arrays(X[:,:,0],Y[:,:,0])
    d=contour(P,x,y)[:,:,None];q=np.abs(Z-z0+m*(Y-y0))/math.hypot(1,m)-e*np.clip(-d/(bord*e),.3,1)
    s.R=e;s.mix(sl,np.maximum(d,q).astype(np.float32),k,None);s.R=.1
