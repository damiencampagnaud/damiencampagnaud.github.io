import sys;sys.path.insert(0,sys.argv[-1]);import trilo_commun as C;from trilo_commun import *
# Paladin (P. eichwaldi shunnerensis), sculpté sur 8 unités puis réduit à 3 cm dans especes3d/paladin.js. 9 segments, 14 anneaux et 9 côtes à la queue, glabelle presque droite puis élargie devant, très grands yeux
L,XC,XP=8.,5.05,2.25
wf=lambda x:np.interp(x,(2.2,3.,4.,5.05),(1.8,1.98,2.06,2.04))
C.larg=lambda P:([0,.05,.3,.8,1.5,2.2,3.,4.,5.05,5.8,6.6,7.2,7.7,7.95,8],[0,.35,.9,1.36,1.66,1.8,1.98,2.06,2.2,2.24,1.98,1.55,1.,.4,0])      # largeur sans les pointes
lisse=lambda Q:[(float(a),abs(float(b))) for a,b in cat(Q,6)]
P=lisse([(8,0),(7.93,.45),(7.68,1.),(7.2,1.55),(6.6,1.97),(5.9,2.27),(5.2,2.44),(4.5,2.5),(3.75,2.44)])+lisse([(3.75,2.42),(4.4,2.33),(4.8,2.24),(4.98,2.1)])+[(5.,1.96)]+bords(XC,XP,9,wf)
P+=lisse([(2.1,1.79),(1.5,1.66),(.8,1.36),(.3,.9),(.05,.4),(0,0)])
axe=lambda x:np.interp(x,(.3,.42,1.2,2.25,3.6,5.05,5.45,5.95,6.6,7.2,7.6,7.82),(.03,.17,.4,.6,.72,.76,.72,.68,.8,.97,.75,.03))
def relief_(x,y,D,w,u,t,th):
    b=np.clip(-D/1.35,0,1);H=.04+.62*(1-(1-b)**2)**.7;ce=u>XC;q=u<=XP;a=axe(x);ep=(y>w+.02)&(x<XC)
    dome=np.sqrt(np.clip(1-(y/np.maximum(a,.02))**2,0,1))
    H=H+dome*np.where(ce,.36*ss(7.88,7.0,x),.3*ss(.3,.8,x))-.07*g(y,a,.06)*(x>.4)*ss(7.4,7.0,x)
    H=H-ce*(.1*g(-D,.3,.07)-.05*g(-D,.13,.1))*(y>.5)                                          # bourrelet du bord
    H=H-ce*.11*g(x,5.42,.055)*(y<1.95)                                                        # sillon arrière et anneau occipital
    H=H-ce*sum(p*g(x-.55*(y-.4),c,.05)*(y>r)*(y<a) for c,p,r in((5.78,.1,.3),(6.2,.04,.45),(6.6,.03,.52)))      # sillons de la glabelle, le premier détache un petit lobe
    H=H+th*(.1*t*ss(1,.86,t)-.07*g(t,.45,.13)*(y>a+.05)*ss(w-.05,w-.35,y))-.05*g(u,XC,.04)-.04*g(u,XP,.035)
    H=H+q*(.03*np.sin((XP-x)/1.85*14*2*np.pi)*(x>.4)*(y<a-.03)-.05*g(((XP-x+.38*(y-a))/1.95*9)%1,.5,.17)*(y>a+.03)*ss(.22,.4,-D))-q*.06*g(-D,.24,.06)
    H=H+ce*.3*np.exp(-(((x-5.98-.3*(y-1.2))/.5)**2+((y-1.2)/.3)**2)**2)                        # socle de l'oeil
    return np.where(ep,.06+.15*np.sqrt(1-(1-np.clip(-D/.09,0,1))**2),H)
R=[[.95,.3,0],[-.3,.95,0],[0,0,1]]
def peau(p,n,c,champ):
    x,y,z=p.T;Y,w,u,t,th,D=champ(x,y);f=fbm(p*1.4,5);m=fbm(p*6+3,4,2);car=(z>SOL-.02)&(c.sum(1)>.2);d=cell(p*13);a=axe(x)
    k=mel(np.broadcast_to(A(.36,.21,.09),c.shape),(.2,.11,.05),ss(.42,.65,f));k=mel(k,(.55,.38,.18),ss(.35,.05,D)*.6);k=mel(k,(.17,.08,.045),ss(1.05,.8,Y/np.maximum(a,.05))*.45)
    k=mel(k,(.07,.035,.02),th*ss(.82,1.,t)*.7);k=k*(.5+.4*m)[:,None];gr=ss(.12,.45,d)*((x>5.4)|(Y<a))
    return np.where((c.sum(1)<.06)[:,None],c,np.where(car[:,None],k,c*(.7+.6*m)[:,None])),np.where(car,.008*gr*ss(.15,.35,D)+.004*(m-.5)+.005*np.sin(D*95)*ss(.26,.12,D),0)      # tubercules fins, lignes en terrasses sur le bord
trilobite('paladin',L,P,XC,XP,9,axe,relief_,dict(corps=(.36,.21,.09),patte=(.34,.22,.12),peau=peau),[((5.98,1.26,SOL+.7),(.46,.21,.24),R),((5.96,1.08,SOL+.83),(.44,.24,.13),R,(.36,.21,.09))],.0175,1.,rough=.5)
