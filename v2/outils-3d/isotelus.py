import sys;sys.path.insert(0,sys.argv[-1]);from trilo_commun import *
# Isotelus rex, unité : 10 cm. Holotype : 72 cm de long, 40 de large, 7 de haut à l'arrière de la tête ; 8 segments ; pas de pointes aux joues chez l'adulte.
# Proportions tête / thorax / queue, lobe central large et place des yeux : lues sur le moulage (especes/isotelus-f.webp). Pattes et antennes comme trilobite.py
L,XC,XP=7.2,4.6,2.2
wf=lambda x:np.interp(x,(2.1,3.2,4.2,4.8),(1.8,1.87,1.92,1.95))
P=[(7.2,0)]+[(4.7+2.5*math.cos(a)**.93,2.0*math.sin(a)**.93) for a in np.linspace(.09,1.5,18)]+[(4.5,1.99),(4.36,1.93),(4.33,1.82)]+bords(XC,XP,8,wf,.8)[3:]
P+=[(1.95,1.84)]+[(1.9-1.9*math.sin(a)**.95,1.84*math.cos(a)**.88) for a in np.linspace(.1,1.5,16)]+[(0,0)]
axe=lambda x:np.interp(x,(.5,.8,1.5,2.2,4.6,5.2,5.9,6.6,6.9),(.1,.45,.78,.92,1.03,.86,.78,.95,.6))
def relief_(x,y,D,w,u,t,th):
    b=np.clip(-D/1.55,0,1);H=.03+.5*(1-(1-b)**2)**.75;ce=u>XC;q=u<=XP;a=axe(x)
    H=H+.15*np.sqrt(np.clip(1-(y/np.maximum(a,.02))**2,0,1))*np.where(ce,.75*ss(6.95,6.2,x),ss(.5,1.6,x)*np.where(q,.5,1))-np.where(ce|q,.012,.05)*g(y,a,.08)*(x>.9)*(x<6.4)
    H=H-(ce|q)*.035*g(-D,.34,.1)+(ce|q)*.012*g(-D,.14,.1)                                       # rebord plat, à peine marqué
    H=H+th*(.075*t*ss(1,.88,t)-.05*g(t+.12*(y-a)/(w-a+.01),.45,.11)*(y>a+.05)*ss(w-.02,w-.35,y))-.05*g(u,XC,.035)-.04*g(u,XP,.035)
    return H+ce*.2*np.exp(-(np.hypot((x-5.78)/.36,(y-1.02)/.27))**4)-ce*.05*g(np.hypot(x-5.78,(y-.55)*1.4),0,.2)      # socle de l'oeil
R=[[.97,.24,0],[-.24,.97,0],[0,0,1]]
def peau(p,n,c,champ):
    x,y,z=p.T;Y,w,u,t,th,D=champ(x,y);f=fbm(p*1.1,5);m=fbm(p*7+3,4,2);car=(z>SOL-.02)&(c.sum(1)>.2)
    k=mel(np.broadcast_to(A(.27,.235,.2),c.shape),(.4,.25,.09),ss(.46,.62,f));k=mel(k,(.11,.085,.075),ss(.5,.68,m)*.6);k=mel(k,(.46,.32,.13),ss(.4,.03,D)*.5)
    k=mel(k,(.05,.035,.03),th*ss(.82,1.0,t)*.8);k=mel(k,(.42,.22,.07),th*ss(axe(x)+.1,axe(x)+.45,Y)*(1-ss(.8,1,t))*.45);k=k*(.42+.55*m)[:,None]
    k=np.where(car[:,None],k,c*(.7+.6*m)[:,None]);return np.where((c.sum(1)<.06)[:,None],c,k),np.where(car,.004*(m-.5)-.002*ss(.6,.75,bruit(p*26,5)),0)      # petits creux de la carapace
trilobite('isotelus',L,P,XC,XP,8,axe,relief_,dict(corps=(.3,.22,.12),patte=(.25,.15,.08),peau=peau),[((5.78,1.1,SOL+.56),(.23,.15,.12),R),((5.77,1.02,SOL+.625),(.25,.16,.06),R,(.3,.22,.12))],.0165,.9,rough=.34)
