# python3 grille.py <nom> <longueur réelle> : retourne la planche (l'animal regarde vers +x), mesure, dessine la grille
from PIL import Image,ImageDraw,ImageFont
import numpy as np,json,sys,os
H=os.path.dirname(os.path.abspath(__file__));n,Lm=sys.argv[1],float(sys.argv[2])
im=Image.open(f'{H}/ref/{n}.png').convert('RGBA').transpose(Image.FLIP_LEFT_RIGHT);a=np.array(im)[...,3]>128;ys,xs=np.where(a);x0,x1,y0,y1=xs.min(),xs.max(),ys.min(),ys.max();s=Lm/(x1-x0)
json.dump(dict(s=float(s),x0=float(x0),y1=float(y1),w=im.width,h=im.height,L=Lm),open(f'{H}/ref/{n}.json','w'));im.save(f'{H}/ref/{n}-f.png')
b=Image.new('RGBA',im.size,(255,255,255,255));b.alpha_composite(im);d=ImageDraw.Draw(b);f=ImageFont.truetype('/System/Library/Fonts/Helvetica.ttc',22)
haut=(y1-y0)*s;pas=next(p for p in(.01,.02,.05,.1,.25,.5,1,2,5,10,20,50) if Lm/p<=26)
for k in np.arange(0,Lm+pas,pas):
    X=x0+k/s;g=round(k/pas)%2==0;d.line([(X,y0-20),(X,y1+10)],fill=(255,0,0,255) if g else (0,120,255,255),width=2 if g else 1);d.text((X+2,y0-44),f'{k:g}',fill='red',font=f)
for k in np.arange(0,haut+pas/2,pas/2):
    Y=y1-k/s;g=round(k/(pas/2))%2==0;d.line([(x0-10,Y),(x1+10,Y)],fill=(255,0,0,255) if g else (0,120,255,160),width=2 if g else 1);d.text((max(0,x0-60),Y-12),f'{k:g}',fill='red',font=f)
b.crop((max(0,x0-64),max(0,y0-50),min(b.width,x1+20),min(b.height,y1+14))).convert('RGB').save(f'{H}/ref/{n}-g.png');print(n,'longueur',Lm,'hauteur',round(haut,3),'grille',pas)
