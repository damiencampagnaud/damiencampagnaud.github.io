from PIL import Image,ImageFilter
import numpy as np,os
D=__import__("os").path.dirname(__import__("os").path.abspath(__file__))+"/../voyage-des-continents/3d/decor/"
for i in('ord','sil','dev'):
    os.makedirs(D+i,exist_ok=True);Image.open(f'decmer/{i}-fond.png').convert('RGB').resize((2048,1152),Image.LANCZOS).save(D+i+'/fond.webp',quality=80)
    Image.open(f'decmer/{i}-sol.png').convert('RGB').save(D+i+'/sol.webp',quality=76)
Image.open('decmer/sil-corail.png').convert('RGB').resize((768,768),Image.LANCZOS).save(D+'sil/corail.webp',quality=78)
for i,n in(('ord','algue'),('sil','bras'),('dev','rameau')):
    im=Image.open(f'decmer/{i}-{n}.png').convert('RGBA');im=im.crop(im.getchannel('A').point(lambda v:255 if v>40 else 0).getbbox());a=np.array(im).astype(np.float32)
    m=(a[...,3]>237).astype(np.float32);C=a[...,:3]*m[...,None];o=C.copy();w=m.copy()      # couleur prolongée sous le bord
    for r in(2,5,12,40):
        fl=lambda x:np.array(Image.fromarray(x.astype(np.uint8)).filter(ImageFilter.BoxBlur(r))).astype(np.float32)
        c=np.stack([fl(C[...,k]) for k in range(3)],-1);q=fl(m*255)/255;h=(w<=0)&(q>.02);o[h]=c[h]/q[h][:,None];w[h]=1
    Image.fromarray(np.concatenate([np.clip(o,0,255),a[...,3:]],-1).astype(np.uint8)).save(D+f'{i}/{n}.webp',quality=84,exact=True)
os.system(f'du -k "{D}"ord/* "{D}"sil/* "{D}"dev/*')
