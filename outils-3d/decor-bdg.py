from PIL import Image,ImageFilter
import numpy as np,os,sys
D=sys.argv[1]+'/'
for n,s in(('bahariya-fond',(2048,1152)),('dinopark-fond',(2048,1152)),('gobi-fond',(2048,1152)),('gobi-sol',(1024,1024)),('bahariya-sol',(1024,1024))):
    a,b=n.split('-');os.makedirs(D+a,exist_ok=True);Image.open(f'dec-bdg/{n}.png').convert('RGB').resize(s,Image.LANCZOS).save(f'{D}{a}/{b}.webp',quality=80 if b=='fond' else 74)
for n in('bahariya-weichselia','bahariya-nelumbites'):
    im=Image.open(f'dec-bdg/{n}.png').convert('RGBA');b=im.getchannel('A').point(lambda v:255 if v>40 else 0).getbbox();im=im.crop(b);im.thumbnail((640,1024));a=np.array(im).astype(np.float32);al=a[...,3]/255
    m=(al>.93).astype(np.float32);C=a[...,:3]*m[...,None];o=C.copy();w=m.copy()
    for r in(2,5,12,40):
        fl=lambda x:np.array(Image.fromarray(x.astype(np.uint8)).filter(ImageFilter.BoxBlur(r))).astype(np.float32)
        c=np.stack([fl(C[...,k]) for k in range(3)],-1);q=fl(m*255)/255;h=(w<=0)&(q>.02);o[h]=c[h]/q[h][:,None];w[h]=1
    x,y=n.split('-');Image.fromarray(np.concatenate([np.clip(o,0,255),a[...,3:]],-1).astype(np.uint8)).save(f'{D}{x}/{y}.webp',quality=84,exact=True)
