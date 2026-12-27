from PIL import Image,ImageFilter
import numpy as np,os
D=__import__("os").path.dirname(__import__("os").path.abspath(__file__))+"/../voyage-des-continents/3d/decor/";os.makedirs(D,exist_ok=True)
for n,s in(('fond-cretace',(2048,1152)),('sol',(1024,1024)),('ecorce',(768,768))):Image.open(f'dec/{n}.png').convert('RGB').resize(s,Image.LANCZOS).save(D+n+'.webp',quality=80)
for n in('fronde','feuilles','palme','rameau'):
    im=Image.open(f'dec/{n}.png').convert('RGBA');b=im.getchannel('A').point(lambda v:255 if v>40 else 0).getbbox();im=im.crop(b);im.thumbnail((640,1024));a=np.array(im).astype(np.float32);al=a[...,3]/255
    # couleur prolongée sous le bord, pour éviter le liseré clair
    m=(al>.93).astype(np.float32);C=a[...,:3]*m[...,None];o=C.copy();w=m.copy()
    for r in(2,5,12,40):
        fl=lambda x:np.array(Image.fromarray(x.astype(np.uint8)).filter(ImageFilter.BoxBlur(r))).astype(np.float32)
        c=np.stack([fl(C[...,k]) for k in range(3)],-1);q=fl(m*255)/255;h=(w<=0)&(q>.02);o[h]=c[h]/q[h][:,None];w[h]=1
    Image.fromarray(np.concatenate([np.clip(o,0,255),a[...,3:]],-1).astype(np.uint8)).save(D+n+'.webp',quality=84,exact=True);print(n,im.size)
