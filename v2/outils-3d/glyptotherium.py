# 1) python3 grille.py glyptotherium 2 ; 2) python3 glyptotherium.py (redessine la carapace : plaques à la bonne taille) ; 3) python3 prep.py glyptotherium ; 4) Blender
import sys
if '-P' not in sys.argv:      # la planche peinte montre des plaques trop grandes : grille d'hexagones en rosette, environ 1 800 sur toute la carapace
    from PIL import Image,ImageFilter;import numpy as np,json
    f=json.load(open('ref/glyptotherium.json'));im=Image.open('ref/glyptotherium.png').convert('RGBA').transpose(Image.FLIP_LEFT_RIGHT);I=np.array(im).astype(np.float32);H,W=I.shape[:2];X,Z=np.meshgrid((np.arange(W)-f['x0'])*f['s'],(f['y1']-np.arange(H))*f['s'])
    rng=np.random.default_rng(5);P=.042;q0=X/P;r0=Z/P/.8660254;b=[]
    for o in(0,.5):      # deux réseaux rectangulaires imbriqués : le centre d'hexagone le plus proche
        r=(np.round((r0-2*o)/2)*2+2*o);q=np.round(q0-o)+o;b.append((np.hypot(q0-q,(r0-r)*.8660254),q,r))
    m=b[0][0]<b[1][0];q=np.where(m,b[0][1],b[1][1]);r=np.where(m,b[0][2],b[1][2]);dx,dz=q0-q,(r0-r)*.8660254;d=np.hypot(dx,dz);an=np.arctan2(dz,dx)
    bord=.5-np.max([np.abs(dx*np.cos(t)+dz*np.sin(t)) for t in(0,np.pi/3,2*np.pi/3)],0)      # distance au bord de l'hexagone
    j=np.random.default_rng(9).random((400,400));v=j[(r.astype(int)+60)%400,((q*2).astype(int)+60)%400]
    rel=.62+.38*np.clip(bord/.05,0,1)-.3*np.exp(-((d-.235)/.03)**2)-.22*np.exp(-((((an/(2*np.pi)*8)%1)-.5)/.09)**2)*(d>.25)*np.clip(bord/.05,0,1)*0-.2*np.exp(-(((an/(2*np.pi)*8)%1-.5)/.1)**2)*(d>.25)+.14*np.clip(1-d/.22,0,1)
    g=np.array(im.convert('RGB').filter(ImageFilter.GaussianBlur(45))).astype(np.float32);fin=np.array(Image.fromarray((rng.random((H//2,W//2))*255).astype(np.uint8)).resize((W,H),3)).astype(np.float32)/255
    c=np.array([150,127,97])*.55+g*.45;c=c*(1.08*rel*(.86+.24*v)*(.88+.24*fin))[...,None];c+=(np.clip(1-d/.22,0,1)*16)[...,None]*np.array([1,.8,.5])
    u=np.clip((X-.23)/1.46,0,1);bas=np.interp(X,[.3,.42,.55,.7,.85,1.3,1.5,1.62,1.68],[.66,.54,.45,.39,.365,.365,.4,.5,.62]);w=np.clip((Z-bas)/.012,0,1)*np.clip((X-.34)/.01,0,1)*np.clip((1.69-X)/.01,0,1)*(I[...,3]>0)
    I[...,:3]=I[...,:3]*(1-w[...,None])+c*w[...,None];Image.fromarray(I.clip(0,255).astype(np.uint8)).save('ref/glyptotherium-f.png');sys.exit()
sys.path.insert(0,sys.argv[-1]);import poils;exec(poils.source((.05,.025,.012)))
C=(.13,.12,.11);J=lambda z,a,b,y,w=.9,k=1.:((a+b)/2,y,z,(b-a)/2*k,w)
s=S2(-.05,2.08,.6,-.02,1.16,.0052)
def ys(x,z):
    i,k=int((x-s.o[0])/s.h),int((z-s.o[2])/s.h);j=np.nonzero(s.d[i,:,k]<0)[0];return float(s.ax[1][j.max()])
XC,RX,RY=1.03,.715,.5
s.ell((XC,0,.5),(RX,RY,.604),None,.02);zc=lambda x:.345+.36*(x-XC)**2+.22*np.abs(x-XC)**6      # carapace, coupée par un bord qui remonte aux deux bouts
ax=s.ax;s.d=np.maximum(s.d,(zc(ax[0])[:,None,None]-ax[2][None,None,:])*.92).astype(np.float32)
s.ell((XC,0,.44),(.6,.4,.16),(.09,.075,.058),.03)                                                          # ventre sombre sous le bord
for t in np.linspace(0,math.pi,25):      # cônes osseux du bord
    c,n=math.cos(t),math.sin(t);x=XC+RX*.93*c;z=float(zc(x))+.006;k=math.sqrt(max(.02,1-((z-.5)/.604)**2));x=XC+RX*c*k;s.ell((x,RY*n*k,float(zc(x))+.004),(.035,.035,.034),None,.008)
s.chain([(.46,0,.6,.125,1.),(.36,0,.56,.115,1.),(.26,0,.507,.086,1.),(.15,0,.457,.056,1.),(.075,0,.43,.042,1.),(.03,0,.418,.034,1.)],None,.02,6)
for i in range(9):      # anneaux de la queue
    x=.09+i*.036;r=np.interp(x,[.03,.075,.15,.26,.36,.46],[.034,.042,.056,.086,.115,.125]);z=np.interp(x,[.03,.075,.15,.26,.36,.46],[.418,.43,.457,.507,.56,.6]);s.ell((x,0,z),(.017,r*1.07,r*1.07),None,.008)
s.ell((-.004,0,.413),(.012,.02,.02),C,.006,cut=True)
s.chain([(1.5,0,.55,.16,1.),(1.66,0,.575,.145,.95),(1.78,0,.565,.158,.92),(1.86,0,.553,.158,.9),(1.9,0,.535,.12,1.)],None,.03,6)
s.chain([(1.7,0,.67,.055,2.3),(1.8,0,.675,.05,2.4),(1.88,0,.645,.045,2.3),(1.945,0,.59,.035,2.2)],None,.015)            # casque osseux
s.ell((1.985,.04,.475),(.02,.022,.016),C,.01,cut=True);s.chain([(1.9,0,.425,.003,45),(2.05,0,.44,.003,45)],C,.006,cut=True)
e=A(1.885,ys(1.885,.566)-.01,.566);s.ell(e+A(0,-.007,0),(.03,.016,.024),None,.012);s.eyes2=[(e+A(.004,0,0),.0145)]
s.chain([J(.45,1.34,1.6,.26,.8),J(.35,1.35,1.575,.275,.86),J(.3,1.341,1.559,.28,.9),J(.243,1.36,1.551,.285),J(.188,1.379,1.556,.285),J(.133,1.387,1.57,.285),J(.07,1.39,1.58,.285)],None,.04,6);s.ell((1.5,.285,.045),(.105,.088,.05),None,.03)
s.chain([J(.45,.5,.86,.24,.8),J(.35,.56,.85,.265,.86),J(.3,.583,.805,.28,.92),J(.243,.573,.777,.285),J(.188,.56,.75,.285),J(.133,.565,.745,.285),J(.07,.58,.76,.285)],None,.04,6);s.ell((.68,.285,.045),(.105,.09,.05),None,.03)
for x in(1.5,.68):
    for a in(-52,-17,17,52):a=math.radians(a);c,n=math.cos(a),math.sin(a);s.chain([(x+.085*c,.285+.07*n,.05,.027),(x+.125*c,.285+.09*n,.038,.022),(x+.165*c,.285+.108*n,.01,.005)],C,.006,4)
for n,a,b,p,r in(('bassin',(.55,0,.62),(1.0,0,.65),'',.5),('torse',(1.0,0,.65),(1.5,0,.6),'bassin',.5),('tete',(1.62,0,.57),(1.95,0,.55),'torse',.13),('queue1',(.36,0,.555),(.2,0,.48),'bassin',.085),('queue2',(.2,0,.48),(.03,0,.418),'queue1',.075)):s.os(n,a,b,p,r)
s.os('cuisse',(.68,.27,.36),(.66,.285,.2),'bassin',.1,True);s.os('pied',(.66,.285,.15),(.78,.285,.03),'cuisse',.11,True)
s.os('epaule',(1.46,.27,.36),(1.46,.285,.2),'torse',.1,True);s.os('main',(1.46,.285,.15),(1.6,.285,.03),'epaule',.11,True)
post=lambda v:v-A(1.0,0,0)
p1=poils.prj(e,.05,.02)
finit2(s,'glyptotherium',post,sys.argv[-1]+'/out',proj=p1,bosse=.012,rough=.82,tris=17000)
