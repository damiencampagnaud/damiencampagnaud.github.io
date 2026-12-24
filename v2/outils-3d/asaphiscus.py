import sys;sys.path.insert(0,sys.argv[-1]);from trilo_commun import *
# Asaphiscus wheeleri, 8 cm, 9 segments, tête 40 %, queue 30 % à large rebord plat
L,XC,XP=8.,4.8,2.45
wf=lambda x:np.interp(x,(2.2,3.2,4.2,4.9),(2.2,2.42,2.54,2.6))
P=[(8,0)]+[(5.05+2.95*math.cos(a),2.68*math.sin(a)) for a in np.linspace(.1,1.5,18)]+[(4.86,2.7),(4.68,2.66),(4.6,2.5)]+bords(XC,XP,9,wf)[1:]
P+=[(2.02,2.2)]+[(2.0-2.0*math.sin(a),2.2*math.cos(a)) for a in np.linspace(.12,1.5,14)]+[(0,0)]
axe=lambda x:np.interp(x,(.45,.6,1.2,2.45,4.8,4.95,6.2,7.0,7.2),(.03,.36,.45,.55,.84,.9,.7,.52,.03))
def relief_(x,y,D,w,u,t,th):
    b=np.clip(-D/1.5,0,1);H=.03+.46*(1-(1-b)**2)**.8;ce=u>XC;q=u<=XP;a=axe(x)
    H=H+.24*np.sqrt(np.clip(1-(y/np.maximum(a,.02))**2,0,1))*np.where(ce,ss(7.25,6.9,x),ss(.4,.9,x))-.05*g(y,a,.07)*(x>.5)*(x<7.1)
    H=H-ce*(.09*g(-D,.44,.09))+ce*.035*g(-D,.22,.14)-.05*g(x,7.15,.09)*(y<.45)*ce                      # bourrelet du bord, champ devant la glabelle
    H=H-ce*sum(.035*g(x-.35*y,c,.05)*(y>.22)*(y<a) for c in(5.45,5.85,6.25))-.055*g(x,5.02,.06)*(y<2.1)*ce
    H=H+th*(.07*t*ss(1,.88,t)-.06*g(t,.42,.13)*(y>a+.04)*ss(w-.05,w-.35,y))-.035*g(u,XC,.035)-.035*g(u,XP,.035)
    ar=np.sin((XP-x)*13)*(x>.65);H=H+q*(.018*ar*(y<a))-q*.022*g((((XP-x+.42*y)*2.6)%1),.5,.16)*(y>a)*(-D>.5)       # anneaux et côtes effacées de la queue
    H=np.where(q,H-.09*ss(.62,.42,-D)+.02*g(-D,.05,.06),H)                                           # large rebord plat
    return H+ce*.17*np.sqrt(np.clip(1-((x-6.2+.3*(y-1.2))/.4)**2-((y-1.2)/.2)**2,0,1))           # lobes des yeux
def peau(p,n,c,champ):
    x,y,z=p.T;Y,w,u,t,th,D=champ(x,y);f=fbm(p*1.6,5);m=fbm(p*5+3,4,2);car=(z>SOL-.02)&(c.sum(1)>.2);ax_=ss(1.12,.9,Y/np.maximum(axe(x),.05))
    k=mel(np.broadcast_to(A(.2,.25,.2),c.shape),(.09,.12,.12),ss(.42,.62,f));k=mel(k,(.42,.4,.25),ss(.55,.72,m)*.5);k=mel(k,(.36,.36,.26),ax_*.35)
    k=mel(k,(.46,.43,.28),ss(.42,.1,D)*np.where(x>4.7,.75,np.where(x<2.4,.7,.35)));k=mel(k,(.05,.06,.06),th*ss(.8,1.0,t)*.7);k=k*(.24+.3*m)[:,None]
    k=np.where(car[:,None],k,c*(.7+.6*m)[:,None]);return np.where((c.sum(1)<.06)[:,None],c,k),np.where(car,.007*(m-.5)+.004*(fbm(p*22,2)-.5),0)
trilobite('asaphiscus',L,P,XC,XP,9,axe,relief_,dict(corps=(.2,.25,.2),patte=(.3,.23,.15),peau=peau),[((6.2,1.31,SOL+.5),(.3,.1,.085),[[.96,.28,0],[-.28,.96,0],[0,0,1]])],.0175,1.05,rough=.6)
