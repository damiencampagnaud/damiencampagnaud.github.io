import sys;sys.path.insert(0,sys.argv[-1]);from trilo_commun import *;import trilo_commun as T
# Calymene blumenbachii, 5 cm (modelé à 7,5, remis à l'échelle dans calymene.js). 13 segments, glabelle en cloche à lobes ronds, bord épais, joues sans pointe, petits yeux, queue courte sans pointe
# Contours, lobes, yeux et anneaux de la queue lus sur especes/calymene-f.webp (Wren's Nest). Hauteur du corps supposée. Pattes et antennes comme trilobite.py
L,XC,XP=7.5,5.15,1.0
wf=lambda x:np.interp(x,(.9,1.6,2.8,4.0,5.2),(1.35,1.75,2.1,2.25,2.3))
P=[(7.5,0)]+[(4.95+2.55*math.cos(a)**.9,2.5*math.sin(a)**1.02) for a in np.linspace(.09,1.5,18)]+[(4.85,2.5),(4.7,2.42),(4.66,2.25)]+bords(XC,XP,13,wf,.9)[6:]
P+=[(.72,1.2)]+[(.7-.7*math.sin(a),1.18*math.cos(a)) for a in np.linspace(.15,1.5,10)]+[(0,0)]
axe=lambda x:np.interp(x,(.12,.3,1.0,3,5.15,5.4,5.75,6.1,6.4,6.65,7.0,7.25,7.33),(.12,.32,.5,.7,.88,.86,.62,.58,.56,.62,.72,.5,.05))
boule=lambda x,y,cx,cy,r,h:h*np.clip(1-((x-cx)**2+(y-cy)**2)/r**2,0,1)**.8
def relief_(x,y,D,w,u,t,th):
    b=np.clip(-D/1.9,0,1);H=.05+.98*(1-(1-b)**2)**np.where(x>XC-.3,.85,.62);ce=u>XC;q=u<=XP;a=axe(x);v=np.clip(1-(y/np.maximum(a,.02))**2,0,1)
    H=H+np.where(ce,.42*v**.42*ss(7.36,7.0,x),.4*np.sqrt(v)*ss(.1,.6,x))-np.where(ce,.06,.13)*g(y,a+.03,.07)*(x>.3)*(x<7.1)
    H=H+ce*(np.maximum(boule(x,y,5.74,.8,.42,.21),boule(x,y,6.36,.73,.3,.16))-.1*g(np.hypot(x-5.74,y-.8),.41,.07)*ss(.6,.9,y)-.07*g(np.hypot(x-6.36,y-.73),.29,.06)*ss(.5,.8,y))      # lobes ronds de la glabelle
    H=H-ce*(.08*g(x,5.42,.05)*(y<1.0)+.12*g(x-.05*y,5.36,.07)*(y>1.0)*(y<2.1)+.06*g(x-.2*(y-.5),6.62,.04)*(y>.4)*(y<.8))
    H=H+ce*(.13*g(-D,.13,.13)-.15*g(-D,.36,.085))                                               # bord épais et son sillon
    an=np.sqrt(np.clip(1-((t-.5)/.47)**2,0,1))
    H=H+th*np.where(y<a,.17*an-.12+.05*g(y,a-.13,.1)*an,.1*np.sqrt(np.clip(1-((t-.5)/.5)**2,0,1))-.08-.075*g(t,.4,.1)*ss(a+.03,a+.15,y)*ss(w-.1,w-.45,y))      # anneaux bombés, côtes creusées d'un sillon
    r6=((XP-x)*7.2)%1;H=H+q*(y<a)*(x>.18)*(.09*np.sqrt(np.clip(1-((r6-.5)/.5)**2,0,1))-.07)-q*(y>a+.03)*.06*g(((XP-x+.35*y)*5)%1,.5,.13)*(-D>.12)
    return H+ce*.16*np.exp(-(np.hypot((x-6.42)/.3,(y-1.42)/.24))**4)                             # socle de l'oeil
def peau(p,n,c,champ):
    x,y,z=p.T;Y,w,u,t,th,D=champ(x,y);f=fbm(p*1.5,5);m=fbm(p*8+3,4,2);car=(z>SOL-.02)&(c.sum(1)>.2)
    k=mel(np.broadcast_to(A(.16,.13,.125),c.shape),(.3,.17,.1),ss(.44,.64,f));k=mel(k,(.34,.27,.2),ss(.55,.75,m)*.4);k=mel(k,(.36,.27,.18),ss(.3,.03,D)*(x>5)*.5)
    k=mel(k,(.035,.028,.028),th*np.maximum(ss(.86,1.0,t),ss(.14,.0,t))*.8);k=mel(k,(.04,.03,.03),g(Y,axe(x)+.03,.06)*(x<5.2)*.6);k=k*(.45+.6*m)[:,None]
    k=np.where(car[:,None],k,c*(.7+.6*m)[:,None]);return np.where((c.sum(1)<.06)[:,None],c,k),np.where(car,.012*ss(.6,.8,bruit(p*17,5))*(x>5.2)+.004*(m-.5),0)      # granules de la tête
# Pour l'enroulement : une articulation par segment, placée haut (les bords se rejoignent sous le ventre), et un levier invisible qui soulève la boule
fin=T.finit;HB=.8
def os_(s,*a):
    z=SOL+HB;B=np.linspace(XC,XP,14)-L/2;pat=[b for b in s.bones if not b[0].startswith('corps')];s.bones=[]
    s.os('leve1',(B[0]-6,0,z),(B[0],0,z),'',1e-6);s.os('leve2',(B[0],0,z),(B[0]+.3,0,z),'leve1',1e-6);s.os('corps00',(B[0],0,z),(L/2-.2,0,z),'leve2',.7)
    for i in range(14):s.os('corps%02d'%(i+1),(B[i],0,z),(B[i+1] if i<13 else -L/2+.15,0,z),'corps%02d'%i,.7)
    for n,h,t,pa,r in pat:s.bones.append((n,h,t,pa if n.startswith('antenne2') else 'corps%02d'%(0 if h[0]>B[0] else 1+min(13,int((B[0]-h[0])/(B[0]-B[1])))),r))
    fin(s,*a)
T.finit=os_
trilobite('calymene',L,P,XC,XP,13,axe,relief_,dict(corps=(.2,.15,.12),patte=(.27,.18,.11),peau=peau),[((6.44,1.47,SOL+.83),(.21,.14,.13),None)],.0175,.9,tris=15000,rough=.36)
