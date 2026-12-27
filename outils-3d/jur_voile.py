# Ailes d'après la vue de dessus préparée par jur_ailes.py : feuille mince au contour exact de la planche, peau projetée d'en haut
from sculpte2 import *
class Dessus:
    def __init__(s,nom,X):s.j=json.load(open(f'{HERE}/ref/{nom}.json'));s.m=np.load(f'{HERE}/ref/{nom}-aile.npy');s.X=X      # X : x du modèle -> hauteur sur la planche
    def pose(s,S_,lo,hi,z,ep,garde,k):      # z(x,y) : surface moyenne ; ep(x,y) : demi-épaisseur ; garde(u,v) : partie de la planche à retenir
        sl,(x,y,Z)=S_.box(A(*lo),A(*hi));x2,y2=np.broadcast_arrays(x[:,:,0],y[:,:,0]);u=s.X(x2,y2);j=s.j
        a=np.clip((j['yb']-u/j['s2'])/2,0,s.m.shape[0]-1);b=np.clip((j['cx']-y2/j['s2'])/2,0,s.m.shape[1]-1);d=s.m[a.astype(int),b.astype(int)];d=np.maximum(d,np.where(garde(u,y2),-9,.6))
        S_.tag=1;S_.R=.01;S_.mix(sl,np.maximum(d[...,None],np.abs(Z-z(x,y))-ep(x,y)).astype(np.float32),k,None);S_.tag=0
    def proj(s,V,N,tag,xz):
        j=s.j;v=np.abs(V[:,1]);px=j['cx']-v/j['s2'];py=j['h0']+j['yb']-s.X(V[:,0],v)/j['s2'];g=np.stack([(px-j['x0'])*j['s'],(j['y1']-py)*j['s']],1);return np.where((tag>.5)[:,None],g,xz)
