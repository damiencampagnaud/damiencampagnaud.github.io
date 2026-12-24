import sys;sys.path.insert(0,sys.argv[-1]);import trilo_commun as C;from trilo_commun import *
# Pseudophillipsia (P. qinglongensis), sculpté sur 8 unités puis réduit à 3 cm dans especes3d/pseudophillipsia.js. Tête et queue de même longueur, 9 segments, 25 anneaux à deux nodules et 12 côtes à la queue, glabelle en poire, pointes en lame jusqu'au 5e segment
L,XC,XP=8.,5.2,2.8
wf=lambda x:np.interp(x,(2.7,3.6,4.5,5.2),(1.62,1.72,1.76,1.74))
C.larg=lambda P:([0,.08,.4,1.,1.8,2.8,3.6,4.5,5.2,5.9,6.6,7.2,7.7,7.95,8],[0,.35,.82,1.24,1.5,1.62,1.72,1.76,2.05,2.05,1.85,1.45,.92,.35,0])
lisse=lambda Q:[(float(a),abs(float(b))) for a,b in cat(Q,6)]
P=lisse([(8,0),(7.93,.42),(7.68,.95),(7.2,1.45),(6.6,1.87),(5.9,2.18),(5.2,2.38),(4.5,2.47),(3.85,2.45)])+lisse([(3.72,2.28),(4.3,2.17),(4.8,2.04),(5.06,1.88)])+[(5.14,1.68)]+bords(XC,XP,9,wf)
P+=lisse([(2.65,1.61),(1.8,1.5),(1.,1.24),(.4,.82),(.08,.38),(0,0)])
axe=lambda x:np.interp(x,(.28,.4,1.4,2.8,4.,5.2,5.5,5.62,5.95,6.3,6.8,7.2,7.6,7.88),(.03,.14,.36,.55,.6,.62,.6,.52,.42,.62,.95,1.08,.86,.03))
def relief_(x,y,D,w,u,t,th):
    b=np.clip(-D/.95,0,1);H=.04+.72*(1-(1-b)**2)**.62;ce=u>XC;q=u<=XP;a=axe(x);ep=(y>w+.02)&(x<XC)      # flancs repliés presque à la verticale
    dome=np.sqrt(np.clip(1-(y/np.maximum(a,.02))**2,0,1))
    H=H+dome*np.where(ce,.2+.26*ss(5.9,6.9,x)*ss(7.95,7.2,x),.34*ss(.25,.7,x))-.08*g(y,a,.055)*(x>.38)*ss(7.4,7.0,x)
    H=H-ce*(.13*g(-D,.33,.07)-.05*g(-D,.16,.1))*(y>.55)                                       # bord net sur les côtés, presque nul devant
    H=H-ce*(.11*g(x,5.5,.05)*(y<1.75)+.12*g(x+.1*np.cos(y*5),5.98,.05)*(y<a+.12))                 # anneau occipital, puis sillon qui traverse la glabelle
    H=H-ce*.09*g(y,.27,.045)*(x>5.52)*(x<5.88)                                                 # lobes préoccipitaux : un au milieu, un de chaque côté
    H=H+ce*sum(h_*np.exp(-(((x-c)/.13)**2+((y-r)/.13)**2)) for c,r,h_ in((6.14,.4,.13),(6.44,.56,.09),(6.7,.72,.06)))      # feston : trois paires de lobes
    H=H+th*(.1*t*ss(1,.86,t)-.05*g(t,.5,.12)*(y>a+.3)*ss(w-.02,w-.3,y))-.05*g(u,XC,.04)-.04*g(u,XP,.035)
    r=((XP-x)/2.45*25)%1;H=H+q*(x>.35)*(y<a)*(-.07*g(np.abs(r-.5),.5,.16)+.05*np.exp(-((r-.5)/.25)**2-((y-.55*a)/.05)**2))      # anneaux et leurs deux nodules
    H=H-q*.07*g(((XP-x+.42*(y-a))/2.55*12)%1,.5,.17)*(y>a+.03)*ss(.28,.44,-D);bd=.12+.2*ss(.3,2.,x);H=H-q*.05*ss(bd+.08,bd-.02,-D)      # côtes, bord large qui s'amincit derrière
    H=H+ce*.26*np.exp(-(((x-6.0-.2*(y-1.1))/.36)**2+((y-1.08)/.27)**2)**2)
    return np.where(ep,.06+.17*np.sqrt(1-(1-np.clip(-D/.13,0,1))**2),H)
R=[[.97,.24,0],[-.24,.97,0],[0,0,1]]
def peau(p,n,c,champ):
    x,y,z=p.T;Y,w,u,t,th,D=champ(x,y);f=fbm(p*1.5+7,5);m=fbm(p*6+3,4,2);car=(z>SOL-.02)&(c.sum(1)>.2);a=axe(x);q=u<=XP
    k=mel(np.broadcast_to(A(.15,.19,.24),c.shape),(.07,.09,.13),ss(.42,.65,f));k=mel(k,(.42,.42,.38),ss(.34,.08,D)*.6);k=mel(k,(.27,.24,.24),ss(1.,.8,Y/np.maximum(a,.05))*.4)
    k=mel(k,(.025,.03,.045),th*ss(.82,1.,t)*.75);r=((XP-x)/2.45*25)%1;k=mel(k,(.55,.5,.4),q*(x>.35)*np.exp(-((r-.5)/.25)**2-((Y-.55*a)/.06)**2)*.8);k=k*(.55+.45*m)[:,None]
    return np.where((c.sum(1)<.06)[:,None],c,np.where(car[:,None],k,c*(.7+.6*m)[:,None])),np.where(car,.004*(m-.5)+.005*np.sin(D*85)*ss(.3,.12,D),0)
trilobite('pseudophillipsia',L,P,XC,XP,9,axe,relief_,dict(corps=(.15,.19,.24),patte=(.25,.22,.2),peau=peau),[((6.0,1.12,SOL+.84),(.32,.2,.22),R),((5.99,.97,SOL+.96),(.31,.21,.12),R,(.15,.19,.24))],.0165,1.,rough=.42)
