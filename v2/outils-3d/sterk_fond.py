# fond sans symétrie : les deux bords sont ramenés à la même hauteur d'horizon puis fondus, l'image se répète au lieu de se refléter
from PIL import Image
import numpy as np,sys
a=np.array(Image.open(sys.argv[1]).convert('RGB').resize((2048,1152),Image.LANCZOS)).astype(np.float32);h,w=a.shape[:2];B=300
Y=np.arange(h)[:,None]+0.;x=np.arange(w);f=lambda d,l:.5+.5*np.cos(np.pi*np.clip(d/l,0,1))
d=(-55*f(np.maximum(x-B/2,0),600)+55*f(np.maximum(w-1-B/2-x,0),500))[None]      # skyline 555 a gauche, 665 a droite -> 610
amp=np.where(Y<610,Y/610,(h-Y)/(h-610));y=np.clip(Y+d*amp,0,h-1.001);i=y.astype(int);t=(y-i)[...,None];X=np.broadcast_to(x[None],i.shape);b=a[i,X]*(1-t)+a[i+1,X]*t
k=np.arange(B)/(B-1);r=np.random.default_rng(2).normal(size=(h//24+2,B//24+2));n=np.array(Image.fromarray(r.astype(np.float32)).resize((B,h),Image.BICUBIC));m=np.clip((k[None]-.5)*3+n*.45*(1-np.abs(2*k-1))[None]+.5,0,1);c=np.clip((600-np.arange(h))/50,0,1)[:,None];m=(m*(1-c)+(.5-.5*np.cos(np.pi*k))[None]*c)[...,None]      # ciel : fondu large ; terre : fondu étroit et irrégulier
o=b[:,B:].copy();o[:,-B:]=b[:,-B:]*(1-m)+b[:,:B]*m      # bord droit fondu vers le bord gauche
im=Image.fromarray(o.clip(0,255).astype(np.uint8)).resize((2048,1152),Image.LANCZOS);im.save(sys.argv[2],quality=80)
e=np.array(im);Image.fromarray(np.roll(e,1024,1)).save(sys.argv[3])
