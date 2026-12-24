import sys;sys.path.insert(0,sys.argv[-1]);from trilo_commun import *
# Asaphus expansus, 7 cm, d'après les spécimens TUG 1706-14 et TUG 1744-16 (université de Tartu) et GIT 435-8 : 8 segments, tête et queue lisses, sans rebord, yeux surélevés
L,XC,XP=7.,4.95,2.3
wf=lambda x:np.interp(x,(2.1,3.2,4.2,5.),(2.18,2.3,2.33,2.32))
P=[(7,0),(6.96,.3),(6.82,.65),(6.55,1.05),(6.2,1.45),(5.8,1.8),(5.35,2.1),(4.9,2.3),(4.6,2.36),(4.42,2.3),(4.45,2.1)]+bords(XC,XP,8,wf)[4:]
P=[p for i,p in enumerate(P)]+[(1.95,2.18)]+[(1.9-1.9*math.sin(a),2.18*math.cos(a)) for a in np.linspace(.12,1.5,14)]+[(0,0)]
axe=lambda x:np.interp(x,(.35,.5,1.2,2.3,4.95,5.4,5.9,6.4,6.7),(.03,.22,.42,.66,.8,.55,.62,.95,.5))
def relief_(x,y,D,w,u,t,th):
    b=np.clip(-D/1.9,0,1);H=.04+.86*(1-(1-b)**2)**.62;ce=u>XC;q=u<=XP;a=axe(x)
    H=H+.2*np.sqrt(np.clip(1-(y/np.maximum(a,.02))**2,0,1))*np.where(ce,.6*ss(6.75,6.2,x),ss(.35,1.0,x)*np.where(q,.75,1))-np.where(ce,.03,.06)*g(y,a,.07)*(x>.5)*(x<6.2)
    H=H-.07*g(x,5.12,.07)*(y<1.95)*ce-.05*g(np.hypot(x-5.5,(y-.62)*1.2),0,.2)                            # sillon arrière de la tête, creux près des yeux
    H=H+th*(.1*t*ss(1,.86,t)-.085*g(t+.18*(y-a)/(w-a+.01),.5,.12)*(y>a+.05)*ss(w-.02,w-.4,y))-.05*g(u,XC,.04)-.04*g(u,XP,.04)
    H=H+q*(.02*np.sin((XP-x)*17)*(x>.6)*ss(a,a-.1,y))
    return H+ce*.3*np.exp(-(np.hypot((x-5.72)/.36,(y-1.06)/.33))**4)                                    # socle de l'oeil
R=[[.96,.28,0],[-.28,.96,0],[0,0,1]]
def peau(p,n,c,champ):
    x,y,z=p.T;Y,w,u,t,th,D=champ(x,y);f=fbm(p*1.3,5);m=fbm(p*6+3,4,2);car=(z>SOL-.02)&(c.sum(1)>.2)
    k=mel(np.broadcast_to(A(.33,.15,.06),c.shape),(.17,.07,.035),ss(.42,.65,f));k=mel(k,(.52,.29,.12),ss(.52,.75,m)*.45);k=mel(k,(.5,.3,.14),ss(.35,.02,D)*.55)
    k=mel(k,(.08,.035,.02),th*ss(.82,1.0,t)*.75);k=mel(k,(.1,.045,.025),ss(.06,.0,np.abs(Y-axe(x)))*(x<5)*(x>.5)*.45);k=k*(.5+.36*m)[:,None]
    k=np.where(car[:,None],k,c*(.7+.6*m)[:,None]);return np.where((c.sum(1)<.06)[:,None],c,k),np.where(car,.005*(m-.5)+.004*np.sin((D+.1*f)*60)*ss(.5,.1,D),0)      # fines lignes en terrasses près du bord
trilobite('asaphus',L,P,XC,XP,8,axe,relief_,dict(corps=(.33,.15,.06),patte=(.34,.2,.1),peau=peau),[((5.74,1.12,SOL+.98),(.27,.22,.2),R),((5.72,1.02,SOL+1.13),(.29,.21,.09),R,(.33,.15,.06))],.0165,.95,rough=.33)
