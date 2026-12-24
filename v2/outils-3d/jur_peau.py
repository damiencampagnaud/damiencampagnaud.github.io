# python3 jur_peau.py <nom> : après prep.py, prolonge la peau hors de la silhouette par symétrie (au lieu d'aplats)
from PIL import Image,ImageFilter
from scipy.ndimage import distance_transform_edt as edt
import numpy as np,sys
n=sys.argv[1];a=np.array(Image.open(f'ref/{n}-f.png').convert('RGBA').getchannel('A').point(lambda v:255 if v>250 else 0).filter(ImageFilter.MinFilter(9)))>0
c=np.array(Image.open(f'ref/{n}-c.png'));_,(iy,ix)=edt(~a,return_indices=True);H,W=a.shape;y,x=np.mgrid[:H,:W]
ry=np.clip(2*iy-y,0,H-1);rx=np.clip(2*ix-x,0,W-1);ok=a[ry,rx];ry=np.where(ok,ry,iy);rx=np.where(ok,rx,ix);o=Image.fromarray(np.where(a[...,None],c,c[ry,rx]));o.save(f'ref/{n}-c.png')
L=o.convert('L');hp=np.array(L,np.float32)-np.array(L.filter(ImageFilter.GaussianBlur(14)),np.float32);Image.fromarray(np.clip(128+hp*1.1,0,255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(.8)).save(f'ref/{n}-h.png')
