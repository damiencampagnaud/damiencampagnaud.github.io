# Commun aux modèles isolés du Néogène : couleur des yeux, et corps d'un homininé debout à partir de repères lus sur la planche
from sculpte2 import *
import struct
def yeux(f,rgb):                     # l'iris ambré de finit2 devient rgb
    b=open(f,'rb').read();n=struct.unpack('<I',b[12:16])[0];j=json.loads(b[20:20+n]);k=[m for m in j['materials'] if m['name'].startswith('oeil(0.5')];assert k,'iris introuvable'
    for m in k:m['pbrMetallicRoughness']['baseColorFactor']=[*rgb,1]
    t=json.dumps(j,separators=(',',':')).encode();t+=b' '*(-len(t)%4);r=b[20+n:];open(f,'wb').write(struct.pack('<4sIIII',b'glTF',2,20+len(t)+len(r),len(t),0x4E4F534A)+t+r)
def hominine(nom,out,H,torse,jambe,arriere,brow,oeil,nez,levres,menton,oreille,epaule,coude,poignet,doigts,ecarte=False):
    C=(.03,.022,.018);u=H/1.2;s=S2(-.05,.36,.24,-.001,H+.03,.0031*u);pt=lambda q,a,b,w,y=0:((a+b)/2,y,q*H,(b-a)/2,w)
    s.chain([pt(*q) for q in torse],None,.03*u,7)
    ex,ez=epaule;s.chain([(ex-.005,.02,ez-.01,.058*u,1.),(ex,.085*u,ez-.012,.05*u,1.)],None,.03*u)      # ceinture d'épaule
    s.chain([(ex+.025,0,ez,.066*u,1.),((arriere+brow[0])/2-.02,0,menton[1]+.045,.056*u,1.)],None,.035*u)   # cou
    s.chain([(ex+.012,.03*u,ez+.05*u,.04*u),(ex+.004,.09*u,ez+.004,.042*u)],None,.05*u)      # trapèzes
    # tête
    cx=(arriere+brow[0]-.008)/2;s.ell((cx,0,H-.072*u),((brow[0]-arriere-.008)/2,.064*u,.072*u),None,.02*u)
    s.chain([(cx+.03*u,0,(levres[1]+oeil[1])/2,.05*u,1.05),(nez[0]-.032*u,0,levres[1]+.012*u,.04*u,1.05),(levres[0]-.02*u,0,levres[1]+.002,.0205*u,1.5)],None,.02*u)
    s.chain([(cx-.005,0,menton[1]+.034*u,.032*u,1.55),(menton[0]-.02*u,0,menton[1]+.022*u,.022*u,1.6),(menton[0]+.006,0,menton[1]+.018*u,.016*u,1.5)],None,.018*u)
    s.chain([(brow[0]-.011*u,0,brow[1]-.004,.0105*u),(brow[0]-.014*u,.028*u,brow[1]-.004,.0105*u),(brow[0]-.032*u,.05*u,brow[1]-.009,.009*u)],None,.012*u)
    s.chain([(oeil[0]-.004,.05*u,oeil[1]-.022*u,.013*u),(oeil[0]-.04*u,.058*u,oeil[1]-.018*u,.012*u)],None,.018*u)      # pommettes
    s.ell((nez[0]-.012*u,0,nez[1]),(.012*u,.0175*u,.011*u),None,.012*u);s.ell((nez[0]-.002,.0075*u,nez[1]-.004*u),(.006*u,.0045*u,.0035*u),C,.003,cut=True)
    s.ell((oeil[0]+.004,.029*u,oeil[1]),(.012*u,.0145*u,.0095*u),None,.008*u,cut=True);s.ell((oeil[0]-.007*u,.029*u,oeil[1]),(.0125*u,.0155*u,.0125*u),None,.004*u);s.eyes2=[(A(oeil[0]-.002*u,.029*u,oeil[1]),.0082*u)]
    s.chain([(levres[0]-.02*u,.026*u,levres[1],.0016),(levres[0]-.003,.012*u,levres[1],.0016),(levres[0]+.002,0,levres[1],.0016)],C,.003*u,cut=True)
    s.ell((oreille[0],.066*u,oreille[1]),(.015*u,.008*u,.023*u),None,.006*u,np.array([[.94,.34,0],[-.34,.94,0],[0,0,1]]).T);s.ell((oreille[0]+.003,.076*u,oreille[1]),(.008*u,.006*u,.014*u),None,.004*u,cut=True)
    s.chain([((torse[0][1]+torse[0][2])/2+.012*u,0,.5*H,.078*u,.95),((torse[0][1]+torse[0][2])/2+.006*u,0,.45*H,.066*u,.95)],None,.03*u)      # pelage épais du bassin
    # jambes et pieds
    Y=.062*u;s.chain([pt(*q,Y) for q in jambe],None,.018*u,7);a0=(jambe[-1][1]+jambe[-1][2])/2
    s.chain([(a0-.028*u,Y,.026*u,.026*u,.95),(a0+.02*u,Y,.036*u,.032*u,.95),(a0+.075*u,Y+.003,.024*u,.021*u,1.7),(a0+.108*u,Y+.004,.016*u,.0145*u,2.3)],None,.016*u)
    for i,(dy,l) in enumerate(((-.024,.044),(-.009,.043),(.004,.039),(.0165,.034),(.028,.028))):
        if ecarte and i==0:s.chain([(a0+.03*u,Y-.016*u,.024*u,.017*u),(a0+.066*u,Y-.036*u,.019*u,.0125*u),(a0+.1*u,Y-.05*u,.013*u,.0105*u)],None,.008*u);continue
        x=a0+.105*u;r=(.0118 if i==0 else .0088)*u;s.chain([(x-.01*u,Y+dy*u,.0135*u,r),(x+l*u*.55,Y+dy*u*1.05,.0135*u,r*.92),(x+l*u,Y+dy*u*1.05,.009*u,r*.85)],None,.004*u,4)
    # bras, main, doigts
    s.tag=1;B=.16*u;ax=lambda a,b,t:(a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t);P=[]
    for (x,z),y,r in((epaule,.118,.046),(ax(epaule,coude,.45),.145,.04),(ax(epaule,coude,.85),.157,.033),(ax(coude,poignet,.12),.161,.033),(ax(coude,poignet,.45),.164,.031),(ax(coude,poignet,.85),.166,.023),(poignet,.167,.0205)):P.append((x,y*u,z,r*u,.92))
    s.chain(P[:3],None,.016*u,7);s.chain(P[2:],None,.003*u,7);y=.167*u;px,pz=poignet;l=pz-doigts;s.chain([(px,y,pz,.02*u,.8),(px+.002,y,pz-l*.25,.027*u,.55),(px,y,pz-l*.5,.028*u,.48)],None,.01*u)
    for i,(dx,k) in enumerate(((.021,.93),(.0075,1.),(-.006,.97),(-.0185,.86))):s.chain([(px+dx*u,y,pz-l*.47,.0088*u),(px+dx*u*1.05,y-.001,pz-l*(.47+.53*k*.55),.0082*u),(px+dx*u-.005*u,y-.007*u,pz-l*(.47+.53*k),.0066*u)],None,.003*u,5)
    s.chain([(px+.018*u,y-.006*u,pz-l*.16,.0105*u),(px+.034*u,y-.012*u,pz-l*.36,.0092*u),(px+.036*u,y-.014*u,pz-l*.54,.0072*u)],None,.005*u);s.tag=0
    hx,hz=(jambe[0][1]+jambe[0][2])/2,.5*H;gx,gz=(jambe[3][1]+jambe[3][2])/2,.285*H;tz=.8*H
    for n,a,b,p,r in(('bassin',(hx,0,hz),(.115*u,0,.63*H),'',.09*u),('torse',(.115*u,0,.63*H),(ex+.02,0,ez-.02),'bassin',.105*u),('cou',(ex+.025,0,ez+.01),(cx-.015,0,menton[1]+.035),'torse',.065*u),('tete',(cx,0,menton[1]+.05),(cx+.03,0,H-.03),'cou',.1*u)):s.os(n,a,b,p,r)
    s.os('cuisse',(hx,Y,hz),(gx,Y,gz),'bassin',.075*u,True);s.os('jambe',(gx,Y,gz),(a0,Y,.09*H/1.2),'cuisse',.06*u,True);s.os('pied',(a0,Y,.05*u),(a0+.1*u,Y,.018*u),'jambe',.045*u,True)
    s.os('bras',(ex,.12*u,ez),(coude[0],B,coude[1]),'torse',.042*u,True);s.os('avantbras',(coude[0],B,coude[1]),(px,y,pz),'bras',.034*u,True);s.os('main',(px,y,pz-.005),(px,y,doigts),'avantbras',.034*u,True)
    def proj(V,N,tag,xz):            # la main peinte devant la cuisse ne se dépose pas sur elle
        w=((1-ss(.35,.65,tag))*ss(doigts-.06,doigts,V[:,2])*(1-ss(pz,pz+.09*u,V[:,2]))*ss(px-.09*u,px-.03*u,xz[:,0]))[:,None];return xz-np.stack([w[:,0]*.068*u+ss(.105*u,.15*u,xz[:,0])*ss(.42*H,.5*H,V[:,2])*(1-ss(.8*H,.84*H,V[:,2]))*(1-ss(.35,.65,tag))*(1-w[:,0])*.1*u,0*w[:,0]],1)     # poitrine et ventre : la fourrure du flanc
    def poil(col,V):                 # mèches en relief, sauf visage, mains et pieds
        f=ss(.075*u,.11*u,V[:,2])*(1-ss(menton[1]-.01,menton[1]+.02,V[:,2])*ss(oreille[0]-.02*u,oreille[0]+.03*u,V[:,0])*(1-ss(brow[1]+.004,brow[1]+.03*u,V[:,2])))*(1-ss(.105*u,.12*u,np.abs(V[:,1]))*(1-ss(pz-.01,pz+.03*u,V[:,2])))
        q=V/u;n=bruit(np.stack([q[:,0]*95+q[:,2]*14,q[:,1]*95,q[:,2]*26],1),1)+.6*bruit(np.stack([q[:,0]*190,q[:,1]*190+q[:,2]*30,q[:,2]*55],1),2);return f*(n-.45)*.0085*u
    def post(v):v=v.copy();v[:,0]-=.12*u;return v
    finit2(s,nom,post,out,proj=proj,plaques=poil,bosse=.006,rough=.92,tris=13000);yeux(f'{out}/{nom}.glb',(.13,.055,.02))
