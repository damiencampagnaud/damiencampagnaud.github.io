import sys;sys.path.insert(0,sys.argv[-1]);from trilo_commun import *;import trilo_commun as T
# Erbenochile erbeni, 3,8 cm environ sans les épines (modelé à 7,6, remis à l'échelle dans erbenochile.js). 11 segments, une épine par anneau, 11 paires d'épines à la queue plus une au milieu
# Yeux : tours aux parois droites, 35 files de 18 lentilles, visière. Proportions, pointes des côtes et des joues lues sur especes/erbenochile-f.webp. Pattes et antennes comme trilobite.py
L,XC,XP,Q0=8.2,5.7,2.5,.6
wf=lambda x:np.interp(x,(2.2,3.2,4.4,5.7),(1.95,2.3,2.5,2.6))
P=[(8.2,0),(8.18,.3),(8.02,.55)]+[(5.55+2.5*math.cos(a),2.85*math.sin(a)) for a in np.linspace(.26,1.5,16)]+[(5.5,2.85),(5.2,2.8),(4.95,2.74)]+[q for q in bords(XC,XP,11,wf) if q[0]<4.85]
P+=[(2.2,1.95)]+[(2.2-1.6*math.sin(a),1.93*math.cos(a)) for a in np.linspace(.12,1.5,14)]+[(Q0,0)]
axe=lambda x:np.interp(x,(.85,1.1,2.5,5.7,5.95,6.6,7.3,7.75,7.95),(.05,.2,.5,.72,.66,.74,1.0,.8,.05))
def relief_(x,y,D,w,u,t,th):
    b=np.clip(-D/1.9,0,1);H=.05+.74*(1-(1-b)**2)**.65;ce=u>XC;q=u<=XP;a=axe(x);v=np.clip(1-(y/np.maximum(a,.02))**2,0,1)
    H=H+np.where(ce,.45*v**.45*ss(8.0,7.5,x),.36*np.sqrt(v)*ss(.8,1.5,x))-.08*g(y,a+.03,.07)*(x>1.0)*(x<7.6)
    i,j=np.floor(x*5.2),np.floor(y*5.2+.5);dx,dy=x*5.2-i-.5-.25*np.sin(i*7+j*3),y*5.2-j-.25*np.sin(i*5+j*11)
    H=H+ce*(y<a-.05)*(x>6.1)*(x<7.8)*.07*np.sqrt(np.clip(1-(dx*dx+dy*dy)/.13,0,1))              # tubercules de la glabelle
    H=H-ce*(.1*g(x,5.98,.05)*(y<2.0)+.08*g(x-.25*(y-.3),6.35,.05)*(y>.3)*(y<a)+.07*g(x-.25*(y-.3),6.72,.05)*(y>.35)*(y<a))-.05*ce*g(-D,.42,.1)
    dent=np.sqrt(np.clip(1-(((y*7)%1-.5)/.42)**2,0,1))
    H=H+th*np.where(y<a,.13*np.sqrt(np.clip(1-((t-.5)/.48)**2,0,1))-.09,-.07*g(t,.45,.1)-.06*ss(.16,.0,t)-.05*ss(.88,1,t)+.07*g(t,.72,.13)*(.35+dent)*ss(w-.05,w-.4,y))      # bande arrière des côtes : une rangée de petites pointes
    r=(XP-x)*6.6;H=H+q*(x>.95)*(y<a)*(.07*np.abs(np.sin(r*math.pi))-.05)
    return H+q*(y>a)*(-D>.18)*(-.05*ss(-.2,.8,np.cos(2*math.pi*11*np.arctan2(XP+.1-x,y+.05)/1.5)))
CX,CY,RO,ZB,ZH=6.25,1.42,.6,SOL+.5,SOL+1.72           # la tour de l'oeil : centre, rayon, base, sommet (sans la visière)
fin=T.finit
def ajoute(s,*a):
    d0=L/2;X=lambda x:x-d0;pe=(.42,.27,.11)
    x,y,z=np.meshgrid(*s.ax,indexing='ij',sparse=True);tout=(slice(None),)*3;e_=lambda y0,b:np.where(y>y0,y-y0,(y-y0)*b);r=np.hypot(x-X(CX),e_(CY,1.9))
    s.mix(tout,np.maximum.reduce(np.broadcast_arrays(r-RO,ZB-z,z-ZH)).astype(np.float32),.03,(.05,.04,.035))
    e=np.maximum.reduce(np.broadcast_arrays(np.hypot(x-X(CX),e_(CY+.03,2.3))-(RO+.15),np.abs(z-(ZH+.05)+.10*np.clip(r-.45,0,1))-.075));s.mix(tout,e.astype(np.float32),.05,(.25,.18,.1))      # visière, qui déborde au-dessus des lentilles
    s.ell((X(CX),CY-.1,ZH+.18),(.42,.42,.16),(.25,.18,.1),.05,cut=True)                          # dessus creusé, comme sur le fossile
    top=lambda x_:float(s.ax[2][np.nonzero(s.d[int((X(x_)-s.o[0])/s.h),2]<0)[0].max()])
    B=np.linspace(XC,XP,12)
    EP=[(5.86,.95)]+[((B[i]+B[i+1])/2-.05,.95-.03*i) for i in range(11)]+[(2.35-.15*i,.55-.045*i) for i in range(10)];ZT=[top(x_)-.06 for x_,_ in EP]
    for (x_,h),z_ in zip(EP,ZT):s.chain([(X(x_),0,z_,.075),(X(x_-.18*h),0,z_+.45*h,.05),(X(x_-.55*h),0,z_+.72*h,.032),(X(x_-1.0*h),0,z_+.86*h,.014)],pe,.05,5)      # épines du dos
    for i in range(11):                                                                           # bouts des côtes, en pointes tournées vers l'arrière
        b_=B[i]-.2;w=float(wf(b_));q=.75+.04*i;s.chain([(X(b_+.02),w-.28,SOL+.17,.1),(X(b_-.22),w-.02,SOL+.1,.07),(X(b_-.22-.45*q),w+.13,SOL+.05,.042),(X(b_-.22-q),w+.17,SOL+.02,.015)],pe,.05,5)
    s.chain([(X(5.1),2.6,SOL+.13,.14),(X(4.7),2.72,SOL+.1,.1),(X(4.2),2.8,SOL+.07,.06),(X(3.7),2.8,SOL+.04,.018)],(.3,.21,.12),.06,6)      # pointe de la joue
    for i in range(12):                                                                           # queue : 11 paires et une au milieu
        an=.1+(math.pi/2-.1)*i/11;x_,y_=2.2-1.6*math.sin(an),1.93*math.cos(an);l=.5+.35*(1-i/11);u=np.array([-math.sin(an)-.55,math.cos(an)*.55]);u/=np.linalg.norm(u)
        s.chain([(X(x_)-.12*u[0],max(0,y_-.12*u[1]),SOL+.1,.075),(X(x_)+.4*l*u[0],y_+.4*l*u[1],SOL+.07,.045),(X(x_)+l*u[0],y_+l*u[1],SOL+.03,.014)],pe,.04,4)
    for i in range(7):s.ell((X(8.12-.05*(i*.16)**2*6),i*.13,SOL+.24),(.05,.05,.12),(.25,.18,.1),.03)      # petites pointes au bord avant de la tête
    fin(s,*a)
T.finit=ajoute
grille=T.S;T.S=lambda x0,x1,y1,z0,z1,h:grille(x0,x1,y1,z0,z1+.55,h)
def peau(p,n,c,champ):
    x,y,z=p.T;Y,w,u,t,th,D=champ(x,y);f=fbm(p*1.5,5);m=fbm(p*8+3,4,2);car=(z>SOL-.02)&(c.sum(1)>.2)
    k=mel(np.broadcast_to(A(.2,.17,.11),c.shape),(.09,.075,.06),ss(.42,.62,f));k=mel(k,(.42,.32,.17),ss(.52,.75,m)*.5);k=mel(k,(.4,.3,.15),th*g(t,.72,.14)*(Y>axe(x))*.6)
    k=mel(k,(.035,.03,.025),th*np.maximum(ss(.88,1.0,t),ss(.12,.0,t))*.7);k=k*(.45+.6*m)[:,None];ep=(c[:,0]>.33)&(c[:,2]<.17)&(z>SOL);k=np.where(ep[:,None],c*(.6+.7*m)[:,None],k)
    k=np.where(car[:,None],k,c*(.7+.6*m)[:,None]);dep=np.where(car,.006*(m-.5),0)
    r=np.hypot(x-CX,Y-CY);o=(np.abs(r-RO)<.05)&(z>ZB+.12)&(z<ZH-.02)&(Y>CY-.1);a=(np.arctan2(x-CX,Y-CY)/3.3+.5)*35;h=(z-ZB-.12)/(ZH-.02-ZB-.12)*18;h=h+.5*(np.floor(a)%2);l=np.clip(1-((a%1-.5)**2+(h%1-.5)**2)/.21,0,1)
    k=np.where(o[:,None],mel(np.broadcast_to(A(.3,.23,.14),c.shape),(.03,.022,.02),ss(.05,.3,l)),k);return k,np.where(o,.03*np.sqrt(l),dep)
trilobite('erbenochile',L,P,XC,XP,11,axe,relief_,dict(corps=(.25,.18,.1),patte=(.25,.18,.1),peau=peau),[],.0125,1.,tris=20000,rough=.4)
