# python3 prep.py <nom> : couleur prolongée hors de l'animal (-c), relief des écailles (-h), masque clair/sombre (-m)
from PIL import Image,ImageFilter
import numpy as np,sys,os
H=os.path.dirname(os.path.abspath(__file__));n=sys.argv[1]
im=Image.open(f'{H}/ref/{n}-f.png').convert('RGBA');A=im.getchannel('A').point(lambda v:255 if v>250 else 0).filter(ImageFilter.MinFilter(9))
a=(np.array(A)>0).astype(np.float32);c=np.array(im)[...,:3].astype(np.float32);lv=[(c*a[...,None],a.copy())]
while min(lv[-1][1].shape)>2:
    C,W=lv[-1];h,w=W.shape;C=C[:h//2*2,:w//2*2];W=W[:h//2*2,:w//2*2];lv.append((C.reshape(h//2,2,w//2,2,3).sum((1,3)),W.reshape(h//2,2,w//2,2).sum((1,3))))
F=lv[-1][0]/np.maximum(lv[-1][1],1e-6)[...,None]
for C,W in lv[-2::-1]:
    h,w=W.shape;U=np.array(np.pad(F.repeat(2,0).repeat(2,1),((0,2),(0,2),(0,0)),mode='edge')[:h,:w]);F=np.where(W[...,None]>0,C/np.maximum(W,1e-6)[...,None],U)
o=Image.fromarray(np.clip(F,0,255).astype(np.uint8));o.save(f'{H}/ref/{n}-c.png')
L=o.convert('L');hp=np.array(L,np.float32)-np.array(L.filter(ImageFilter.GaussianBlur(14)),np.float32);Image.fromarray(np.clip(128+hp*1.1,0,255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(.8)).save(f'{H}/ref/{n}-h.png')
np.save(f'{H}/ref/{n}-m.npy',np.array(o.filter(ImageFilter.GaussianBlur(5)),np.float32)[::2,::2].astype(np.float16));print(n,'ok')
