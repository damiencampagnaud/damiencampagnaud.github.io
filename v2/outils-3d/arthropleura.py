import sys;sys.path.insert(0,sys.argv[-1]);from sculpte import *
T=(.17,.062,.028);U=(.16,.075,.045);L=(.12,.055,.035);C=(.05,.03,.025)
s=S(-1.36,1.44,.37,-.012,.27,.005)
N=28;P=.088                                       # 28 anneaux visibles, deux paires de pattes par anneau
XS=[1.10-P*i for i in range(N)]
def w(i):return .285*min(1,.62+.13*i)*(1 if i<17 else 1-.62*((i-17)/(N-18))**1.7)
s.chain([(1.12,0,.10,.05,1.8),(.9,0,.1,.062,2.0),(0,0,.1,.066,2.1),(-.8,0,.095,.055,1.9),(-1.24,0,.085,.03,1.4)],U,.02,6)
for i,x in enumerate(XS):
    a=w(i);h=.62+.38*a/.285;z=.095
    s.chain([(x,0,z+.075*h,.060),(x,a*.36,z+.07*h,.060),(x-.004,a*.44,z+.056*h,.060),(x-.012,a*.75,z+.045*h,.058),(x-.026,a*.93,z+.018*h,.05),(x-.036,a,z-.002,.036)],T,.006,5,sz=4.2)
    for j,q in enumerate((.022,-.022)):
        X=x+q-.012;o=.012*math.sin(i*1.3+j*2.1);s.chain([(X,a*.28,.085,.018),(X+.008+o,a*.62,.088,.016),(X+o,a*.9,.066,.0135),(X-.008+o*1.5,a*1.07,.034,.0105),(X-.004+o*1.7,a*1.13,.006,.006)],L,.006,4)
s.chain([(-1.30,0,.105,.05,1.3),(-1.335,0,.1,.03,1.2)],T,.01,4,sz=2.2)         # telson
# tête : disque arrondi, yeux pédonculés, antennes courtes, pièces buccales cachées dessous (Lhéritier et al. 2024)
s.ell((1.2,0,.125),(.09,.125,.05),T,.02);s.ell((1.2,0,.095),(.08,.105,.04),U,.02)
s.chain([(1.205,.1,.13,.014),(1.225,.137,.143,.012)],U,.008,4);s.ell((1.23,.145,.146),(.02,.019,.018),C,.004);s.oeil((1.232,.149,.147),.017,(.02,.012,.01))
s.chain([(1.27,.05,.115,.013),(1.31,.07,.112,.0125),(1.35,.084,.09,.0115),(1.375,.09,.06,.0105),(1.382,.092,.035,.007)],L,.008,5)
s.chain([(1.24,.03,.07,.018),(1.27,.03,.05,.012),(1.26,.012,.035,.006)],C,.008,4)
M=9                                                # chaîne d'os de l'arrière vers l'avant : l'animal peut soulever sa tête
for i in range(M):s.os('corps%d'%i,(-1.33+.274*i,0,.12),(-1.33+.274*(i+1),0,.12),'corps%d'%(i-1) if i else '',.13)
s.os('tete',(1.15,0,.12),(1.28,0,.12),'corps8',.1);s.os('antenne',(1.27,.05,.115),(1.38,.09,.035),'tete',.035,True)
for i,x in enumerate(XS):a=w(i);s.os('patte%02d'%i,(x-.012,a*.62,.07),(x-.012,a*1.13,.01),'corps%d'%int(np.clip((x+1.33)/.274,0,M-1)),.04,True)
def peau(p,n,c):
    x,y,z=p.T;ay=np.abs(y);i=np.clip((1.10-x)/P,-.5,N-.5);k=np.clip(np.round(i),0,N-1);u=i-k                     # u : -.5 avant, +.5 arrière de l'anneau
    a=np.array([w(j) for j in range(N)])[k.astype(int)];v=ay/a;pl=ss(.075,.095,z)*(n[:,2]>-.1)*(x<1.13)*(v<1.05);f=fbm(p*22,4);g=fbm(p*70,3,5)
    q=c*(.62+.75*f)[:,None];q=mel(q,(.36,.135,.05),pl*ss(.35,.7,f+.22*np.sin(v*9))*.8)
    q=mel(q,(.028,.018,.016),pl*(ss(.10,.05,np.abs(v-.40))+ss(.07,.03,np.abs(v-.74)))*.88)         # bandes sombres le long du corps
    q=mel(q,(.42,.2,.08),pl*ss(.88,1.0,v)*.6);q=mel(q,(.05,.03,.025),pl*ss(.40,.5,np.abs(u))*.85)
    # tubercules en rangées
    r=np.minimum(np.hypot((u+.18)*P,(ay+.012)%.034-.017),np.hypot((u-.2)*P,(ay+.029)%.034-.017));b=ss(.0085,.002,r)*pl;q=mel(q,(.46,.25,.11),b*.75)
    q=mel(q,(.10,.05,.035),(x>1.13)*ss(.55,.75,f)*.6);seg=ss(.0035,.0,np.abs((ay+.3*z)%.032-.016))*(z<.08)*(v>.55);q=mel(q,(.32,.15,.08),seg*.7)
    q=(q*.62)**1.12
    return q,pl*(.009*(u+.5)-.004*ss(.44,.5,np.abs(u)))+b*.0085+.002*(g-.45)
finit(s,'arthropleura',peau,13500,1024,.55,sys.argv[-1]+'/out')
