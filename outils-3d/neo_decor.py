# images du décor neo : dec/neo/*.png -> 3d/decor/neo/*.webp
from PIL import Image,ImageFilter
import numpy as np,os
D=__import__("os").path.dirname(__import__("os").path.abspath(__file__))+"/../voyage-des-continents/3d/decor/neo/";os.makedirs(D,exist_ok=True)
for n,s,q in(('fond',(2048,1152),80),('sol',(1024,1024),72),('ecorce',(512,512),72)):Image.open(f'dec/neo/{n}.png').convert('RGB').resize(s,Image.LANCZOS).save(D+n+'.webp',quality=q)
for n in('herbe','branche'):
    im=Image.open(f'dec/neo/{n}.png').convert('RGBA');b=im.getchannel('A').point(lambda v:255 if v>40 else 0).getbbox();im=im.crop(b);im.thumbnail((640,1024));a=np.array(im).astype(np.float32);al=a[...,3]/255
    m=(al>.93).astype(np.float32);C=a[...,:3]*m[...,None];o=C.copy();w=m.copy()
    for r in(2,5,12,40):
        fl=lambda x:np.array(Image.fromarray(x.astype(np.uint8)).filter(ImageFilter.BoxBlur(r))).astype(np.float32)
        c=np.stack([fl(C[...,k]) for k in range(3)],-1);q=fl(m*255)/255;h=(w<=0)&(q>.02);o[h]=c[h]/q[h][:,None];w[h]=1
    Image.fromarray(np.concatenate([np.clip(o,0,255),a[...,3:]],-1).astype(np.uint8)).save(D+n+'.webp',quality=80,exact=True);print(n,im.size)
