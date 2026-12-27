from PIL import Image,ImageFilter
import numpy as np,os
D=__import__("os").path.dirname(__import__("os").path.abspath(__file__))+"/../voyage-des-continents/3d/decor/"
for d in('pal','qua'):os.makedirs(D+d,exist_ok=True)
for n,s,q in(('pal/fond',(2048,1152),80),('qua/fond',(2048,1152),80),('qua/sol',(1024,1024),74),('pal/ecorce',(768,768),76)):Image.open('dec/'+n.replace('/','-')+'.png').convert('RGB').resize(s,Image.LANCZOS).save(D+n+'.webp',quality=q)
for n in('qua/saule',):
    im=Image.open('dec/'+n.replace('/','-')+'.png').convert('RGBA');im=im.crop(im.getchannel('A').point(lambda v:255 if v>40 else 0).getbbox());im.thumbnail((640,900));a=np.array(im).astype(np.float32);al=a[...,3]/255
    m=(al>.8).astype(np.float32);C=a[...,:3]*m[...,None];o=C.copy();w=m.copy()
    for r in(2,5,12,40,120):
        fl=lambda x:np.array(Image.fromarray(x.astype(np.uint8)).filter(ImageFilter.BoxBlur(r))).astype(np.float32);c=np.stack([fl(C[...,k]) for k in range(3)],-1);q=fl(m*255)/255;h=(w<=0)&(q>.02);o[h]=c[h]/q[h][:,None];w[h]=1
    Image.fromarray(np.concatenate([np.clip(o,0,255),np.clip(a[...,3:]*1.25,0,255)],-1).astype(np.uint8)).save(D+n+'.webp',quality=80,exact=True)
