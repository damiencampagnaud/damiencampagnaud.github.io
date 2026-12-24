# décor du Jurassique : mêmes traitements que decor.py
from PIL import Image,ImageFilter
import numpy as np,os
D=__import__("os").path.dirname(__import__("os").path.abspath(__file__))+"/../voyage-des-continents/3d/decor/jur/";os.makedirs(D,exist_ok=True)
for n,s,q in(('fond',(2048,1152),80),('sol',(1024,1024),68)):Image.open(f'dec/jur/{n}.png').convert('RGB').resize(s,Image.LANCZOS).save(D+n+'.webp',quality=q)
for n in('araucaria','ginkgo','cycas'):
    im=Image.open(f'dec/jur/{n}.png').convert('RGBA');im=im.crop(im.getchannel('A').point(lambda v:255 if v>40 else 0).getbbox());im.thumbnail((512,768));a=np.array(im).astype(np.float32);al=a[...,3]/255
    m=(al>.93).astype(np.float32);C=a[...,:3]*m[...,None];o=C.copy();w=m.copy()
    for r in(2,5,12,40):
        fl=lambda x:np.array(Image.fromarray(x.astype(np.uint8)).filter(ImageFilter.BoxBlur(r))).astype(np.float32)
        c=np.stack([fl(C[...,k]) for k in range(3)],-1);q=fl(m*255)/255;h=(w<=0)&(q>.02);o[h]=c[h]/q[h][:,None];w[h]=1
    Image.fromarray(np.concatenate([np.clip(o,0,255),a[...,3:]],-1).astype(np.uint8)).save(D+n+'.webp',quality=82,exact=True);print(n,im.size)
