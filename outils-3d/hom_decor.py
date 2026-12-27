# images des décors maurice, ardi et lucy : dec/*.png -> 3d/decor/<vitrine>/*.webp
from PIL import Image,ImageFilter
import numpy as np,os,sys
D=sys.argv[2];S=sys.argv[1]
for n in('maurice','ardi','lucy'):
    os.makedirs(f'{D}/{n}',exist_ok=True);Image.open(f'{S}/{n}.png').convert('RGB').resize((2048,1152),Image.LANCZOS).save(f'{D}/{n}/fond.webp',quality=80)
im=Image.open(f'{S}/acacia.png').convert('RGBA');im=im.crop(im.getchannel('A').point(lambda v:255 if v>40 else 0).getbbox());im.thumbnail((640,640));a=np.array(im).astype(np.float32);m=(a[...,3]>230).astype(np.float32);C=a[...,:3]*m[...,None];o=C.copy();w=m.copy()
for r in(2,5,12,40,120):      # la couleur déborde sous la découpe : pas de liseré clair
    fl=lambda x:np.array(Image.fromarray(x.astype(np.uint8)).filter(ImageFilter.BoxBlur(r))).astype(np.float32);c=np.stack([fl(C[...,k]) for k in range(3)],-1);q=fl(m*255)/255;h=(w<=0)&(q>.02);o[h]=c[h]/q[h][:,None];w[h]=1
Image.fromarray(np.concatenate([np.clip(o,0,255),np.clip(a[...,3:]*1.25,0,255)],-1).astype(np.uint8)).save(f'{D}/lucy/acacia.webp',quality=80,exact=True)
