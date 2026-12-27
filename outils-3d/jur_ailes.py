# python3 jur_ailes.py <nom> <envergure> : après grille.py, colle la vue de dessus sous le profil (couleur des ailes) et mesure le contour des ailes
from PIL import Image
from scipy.ndimage import distance_transform_edt as edt
import numpy as np,sys,json
n,U=sys.argv[1],float(sys.argv[2]);p=Image.open(f'ref/{n}-f.png').convert('RGBA');d=Image.open(f'ref/{n}-dessus.png').convert('RGBA');a=np.array(d)[...,3]>128;ys,xs=np.where(a);j=json.load(open(f'ref/{n}.json'))
cx=(xs.min()+xs.max())/2;s=U/(xs.max()-xs.min());h0=j.get('h0',p.height);c=Image.new('RGBA',(p.width,h0+d.height));c.paste(p.crop((0,0,p.width,h0)),(0,0));c.paste(d.crop((0,0,int(cx)+60,d.height)),(0,h0));c.save(f'ref/{n}-f.png')
b=a[:,:int(cx)+1];np.save(f'ref/{n}-aile.npy',((edt(~b)-edt(b))*s).astype(np.float32)[::2,::2])
j.update(h0=h0,h=c.height,s2=s,cx=cx,yb=int(ys.max()));json.dump(j,open(f'ref/{n}.json','w'))
