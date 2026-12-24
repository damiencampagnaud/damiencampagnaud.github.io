# images des décors paris, labrea, floride : dec/pcl/*.png -> 3d/decor/<gisement>/*.webp
from PIL import Image,ImageFilter
import numpy as np,os
D=__import__("os").path.dirname(__import__("os").path.abspath(__file__))+"/../voyage-des-continents/3d/decor/"
for g in('paris','labrea','floride'):os.makedirs(D+g,exist_ok=True);Image.open(f'dec/pcl/{g}-fond.png').convert('RGB').resize((2048,1152),Image.LANCZOS).save(D+g+'/fond.webp',quality=80)
for g,n in(('paris','feuille'),('labrea','chene'),('labrea','genevrier')):
    im=Image.open(f'dec/pcl/{g}-{n}.png').convert('RGBA');im=im.crop(im.getchannel('A').point(lambda v:255 if v>40 else 0).getbbox());im.thumbnail((640,900));a=np.array(im).astype(np.float32);al=a[...,3]/255
    m=(al>.8).astype(np.float32);C=a[...,:3]*m[...,None];o=C.copy();w=m.copy()
    for r in(2,5,12,40,120):      # couleur prolongée sous le bord, sinon liseré clair
        fl=lambda x:np.array(Image.fromarray(x.astype(np.uint8)).filter(ImageFilter.BoxBlur(r))).astype(np.float32);c=np.stack([fl(C[...,k]) for k in range(3)],-1);q=fl(m*255)/255;h=(w<=0)&(q>.02);o[h]=c[h]/q[h][:,None];w[h]=1
    Image.fromarray(np.concatenate([np.clip(o,0,255),np.clip(a[...,3:]*1.25,0,255)],-1).astype(np.uint8)).save(D+g+'/'+n+'.webp',quality=80,exact=True)
