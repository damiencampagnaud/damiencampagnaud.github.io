# Ozarkodina guizhouensis, 4,5 cm (taille estimée). Connu seulement par les minuscules pièces de sa bouche ; trouvé avec Qianodus dans la formation de Rongxi (Andreev et al. 2022).
# TOUT LE CORPS EST SUPPOSÉ, d'après les conodontes d'Écosse, longs d'environ 4 cm (Aldridge et al. 1993, résumé) : tête courte, deux grands yeux, muscles en V, nageoire de queue à rayons, plus longue sur le dos, aucune autre nageoire.
# Même méthode que iowagnathus.py ; chair claire, presque transparente, corde du dos visible : couleurs supposées. Yeux plus grands en proportion, comme chez les petits animaux (supposé).
import sys,os
OUTILS,OUT,TX=sys.argv[-3],sys.argv[-2],int(sys.argv[-1]);sys.path[:0]=[os.path.dirname(os.path.abspath(__file__)),OUTILS]
from pieces import *
K=2.;a=Animal('ozarkodina')
OLIVE,SARCELLE,NUIT,BRONZE,NACRE,PALE,AMBRE=A(.36,.20,.145),A(.23,.095,.080),A(.035,.016,.018),A(.53,.36,.26),A(.72,.60,.50),A(.82,.74,.62),A(.62,.27,.050)
# x, z du centre, demi-largeur, demi-hauteur, pente de la tranche (la bouche regarde vers l'avant et le bas)
ST=cat([(.2435,-.0030,0,0,.2),(.2442,-.0032,.0024,.0020,.3),(.2500,-.0038,.0034,.0026,.7),(.2560,-.0042,.0036,.0028,.92),(.2580,-.0041,.0043,.0036,.95),(.2576,-.0032,.0060,.0055,.90),(.2545,-.0018,.0078,.0078,.70),(.2490,-.0006,.0090,.0097,.42),(.2420,.0002,.0094,.0111,.18),(.2320,.0002,.0089,.0123,.04),(.2150,0,.0086,.0133,0),(.18,0,.0085,.0142,0),(.12,0,.0085,.0148,0),(.05,0,.0083,.0148,0),(-.02,0,.0080,.0144,0),(-.09,0,.0070,.0132,0),(-.15,0,.0054,.0110,0),(-.20,0,.0036,.0078,0),(-.235,0,.0021,.0046,0),(-.255,0,.0011,.0022,0),(-.264,0,0,0,0)],14).astype(float);ST[:,2:4]=np.maximum(ST[:,2:4],0)
_l=np.r_[0,np.cumsum(np.linalg.norm(np.diff(ST[:,:4],axis=0),axis=1))];LG=_l[-1];_l/=LG;ULE=float(_l[14*4]);dessus=lambda x:np.interp(-x,-ST[14*8:,0],ST[14*8:,3])
def corps(u,v):
    x,zc,hy,hz,sh=[np.interp(u,_l,ST[:,i]) for i in range(5)];t=2*np.pi*(v-.25);c,s=np.cos(t),np.sin(t);tr=ss(.225,.18,x);y=hy*np.sign(c)*np.abs(c)**(1+.18*tr);z=hz*s*(1+.05*tr*(np.abs(s)>.9)*0);return np.stack([x+sh*z,y,zc+z],1)*K
def p_corps(u,v,P,n):
    P=P/K;x,y,z=P.T;r=np.interp(u,_l,ST[:,3])+1e-5;zn=np.clip(z/r,-1,1);N1,N2,N3=fbm(P*A(45,90,90),4,2),fbm(P*260,3,3),fbm(P*900,2,4);h=zn+.55*(N1-.5)
    c=mel(np.broadcast_to(NACRE,(len(u),3)),BRONZE,ss(-.75,-.15,h));c=mel(c,OLIVE,ss(-.15,.35,h));c=mel(c,SARCELLE,ss(.35,.85,h)*.85);sel=np.sin(x*2*np.pi/.031+2.2*(fbm(P*A(60,30,30),3,7)-.5)*2+1);c=mel(c,NUIT,ss(.10,.75,sel+.6*(N2-.5))*ss(-.10,.60,h)*.26*ss(.262,.235,x))
    tr=ss(.232,.212,x)*ss(-.262,-.235,x);q=(x+.0125*np.abs(zn)**1.15-.0045*ss(.62,1.,np.abs(zn)))/.0074;f=q%1;jt=ss(.13,.02,np.minimum(f,1-f))*tr;mu=np.sqrt(np.clip(1-(2*f-1)**2,0,1))*tr;fl=ss(1.,.86,np.abs(zn));jt,mu=jt*fl,mu*fl;c=mel(c,NUIT,jt*.42);c=mel(c,c*1.55,mu*ss(.5,.95,mu)*.45);ax=np.exp(-((zn-.06)/.045)**2)*tr;c=mel(c,PALE*1.1,np.exp(-((zn-.16)/.13)**2)*tr*.55);c=mel(c,NUIT,np.exp(-((zn+.42)/.10)**2)*tr*ss(-.13,-.08,x)*.34);c=mel(c,NUIT,ax*.30)
    d,t=centres(P*620,5,.9);dos=ss(-.35,.35,h);c=mel(c,NUIT,ss(.36,.18,d)*(t<.30)*.55*dos);c=mel(c,PALE,ss(.30,.14,d)*(t>.86)*.60*dos);w=ss(ULE*1.12,ULE*.80,u);c=mel(c,PALE*.8,np.exp(-((u-ULE)/(ULE*.16))**2)*.45);c=mel(c,A(.20,.050,.040),w);c=mel(c,NUIT*.5,ss(ULE*.75,ULE*.30,u))
    pt=ss(.30,.18,centres(P*A(210,210,210),9,.6)[0])*ss(.236,.244,x)*ss(.0,.4,h);c=mel(c,NUIT,pt*.5);return c*(.72+.56*N2)[:,None]*(.90+.2*N3)[:,None],(.00050*mu-.00050*jt-.00022*ax+.00012*(N3-.5)-.0003*pt)*(1-w)*K
for i in range(7):a.os(f'corps{i}',((.22-.066*i)*K,0,0),((.154-.066*i)*K,0,0),f'corps{i-1}' if i else '')
a.os('tete',(.222*K,0,.002*K),(.258*K,0,.003*K),'corps0');a.os('levre',(.2520*K,0,-.0080*K),(.2590*K,0,-.0040*K),'tete')
wc=chaine([x*K for x in(-.31,-.176,-.11,-.044,.022,.088,.154,.22,.30)],[f'corps{i}' for i in range(6,-1,-1)]+['tete'])
a.piece(Nappe(corps,LG*K,.072*K,(.5,.0,(0,0,-1))),np.unique(np.r_[0,np.linspace(.004,ULE*1.0,7),ULE*1.12,ULE*1.3,ULE*1.55,ULE*1.9,ULE*2.3,np.linspace(ULE*2.8,.97,52),.985,1]),24,lambda u,P:wc(np.where(u<ULE*1.6,.25*K,P[:,0])),p_corps,dens=1.)
# ---- nageoire de la queue
def nage(E,s,k):
    st=[(x*K,0,s*(dessus(x)*(1-.35)+(e+.35*dessus(x))/2-.0)*K,(e+.35*dessus(x))/2*K,t*K) for x,e,t in E];X_=np.array([q[0] for q in E][::-1]);E_=np.array([q[1] for q in E][::-1])
    def peau(u,v,P,n):
        P=P/K;x,z=P[:,0],np.abs(P[:,2]);dz=(z-dessus(x))/(np.interp(x,X_,E_)+1e-4);N1,N2=fbm(P*120,3,k),fbm(P*500,2,k+1);q=(x-.95*(z-dessus(x)))/.0030;f=np.abs(q%1-.5)*2;r=ss(.45,.92,f)*ss(.04,.2,dz);c=mel(np.broadcast_to(BRONZE,(len(u),3)),PALE,.35+.25*N1);c=mel(c,OLIVE,ss(.35,-.05,dz)*.8);c=mel(c,NUIT,r*.62);c=mel(c,SARCELLE*.6,ss(.70,1.,dz+.4*(N1-.5))*.75);c=mel(c,NUIT,ss(.55,.70,N1)*.45);return c*(.8+.4*N2)[:,None],.00030*r*K
    a.piece(Tube(st,large=(0,0,1)),34,10,lambda u,P:wc(P[:,0]),peau,dens=.85)
nage([(-.045,.0002,.0002),(-.065,.0030,.0008),(-.095,.0075,.0010),(-.135,.0130,.0010),(-.175,.0175,.0009),(-.215,.0195,.0008),(-.245,.0180,.0007),(-.266,.0125,.0006),(-.277,.0060,.0004),(-.281,.0001,.0001)],1,11);nage([(-.120,.0002,.0002),(-.138,.0030,.0007),(-.165,.0072,.0009),(-.195,.0105,.0008),(-.225,.0115,.0007),(-.248,.0098,.0006),(-.264,.0060,.0005),(-.274,.0001,.0001)],-1,12)
# ---- yeux
E_=A(.2440,.0066,.0046);D=A(.30,.92,.20);D/=np.linalg.norm(D)
def p_oeil(u,v,P,n):
    w=P/K-E_;q=np.arccos(np.clip(w@D/(np.linalg.norm(w,axis=1)+1e-12),-1,1));e1=np.cross(D,A(0,0,1));e1/=np.linalg.norm(e1);s=np.arctan2(w@e1,w@np.cross(D,e1));st=.5+.5*np.sin(s*34+5*fbm(P/K*700,2,3));c=mel(np.broadcast_to(A(.060,.075,.080),(len(u),3)),A(.24,.33,.34),st*ss(.95,.55,q));c=mel(c,NUIT,ss(.72,.98,q)*.95);return mel(c,NUIT*.25,ss(.62,.56,q)),0*u
def p_pau(u,v,P,n):c=mel(np.broadcast_to(OLIVE*.9,(len(u),3)),NUIT,.45*fbm(P/K*300,3,5));q=((P/K-E_)@D)/.0071;return mel(c,NUIT,ss(.35,.62,q)*.7),0*u
a.piece(boule(E_*K,D,.0067*K,.92),14,20,'tete',p_oeil,sym=True,dens=2.4,mat='oeil');a.piece(boule((E_-D*.0025)*K,D,.0078*K,.80),10,18,'tete',p_pau,sym=True,dens=1.2)
# ---- lèvre du bas
def p_lev(u,v,P,n):N=fbm(P/K*300,3,8);de=n[:,2]*.75-n[:,0]*.4>.15;c=mel(np.broadcast_to(NACRE*.85,(len(u),3)),BRONZE,ss(.4,.7,N)*.6);c=mel(c,NUIT,ss(.55,.68,N)*.35);return np.where(de[:,None],mel(c,A(.22,.060,.045),.85+0*u),c)*(.8+.4*N)[:,None],0*u
a.piece(Tube([(.2475*K,0,-.0080*K,.0026*K,.0006*K),(.2500*K,0,-.0086*K,.0040*K,.0011*K),(.2530*K,0,-.0082*K,.0044*K,.0013*K),(.2560*K,0,-.0069*K,.0040*K,.0013*K),(.2580*K,0,-.0055*K,.0030*K,.0011*K),(.2590*K,0,-.0047*K,.0016*K,.0007*K),(.2593*K,0,-.0045*K,0,0)]),12,12,'levre',p_lev,dens=1.4)
# ---- pièces de la bouche, en peigne
def p_dent(u,v,P,n):return mel(np.broadcast_to(AMBRE*1.7,(len(u),3)),PALE*1.4,ss(.35,1,u)*.55)*(.75+.5*fbm(P/K*1500,2,3))[:,None],0*u
DE=[]
def piece_(st,os_,nu,nv):DE.append(a.piece(Tube([tuple(np.array(q)*K) for q in st]),nu,nv,os_,p_dent,dens=1.,ile=DE[0] if DE else None))
def peigne(p,q,bo,di,n,l,r):                                                 # barre de p à q bombée de bo, n dents dans la direction di
    p,q,bo,di=[np.array(z,float) for z in(p,q,bo,di)];f=lambda t:p+(q-p)*t+bo*4*t*(1-t);piece_([(*f(t),r*k,r*k) for t,k in((0,.3),(.2,.9),(.5,1.2),(.8,.9),(1,.3))],'tete',5,5)
    for i in range(n):t=(i+.5)/n;b=f(t);L_=l*(1.7 if i==n//2 else .8+.3*math.sin(i*2.1)**2);piece_([(*b,r*.8,r*.8),(*(b+di*L_*.55),r*.5,r*.5),(*(b+di*L_),0,0)],'tete',2,4)
peigne((.2578,-.0030,-.0024),(.2578,.0030,-.0024),(.0008,0,.0010),(-.10,0,-.99),7,.0021,.00040)
for g in(1,-1):
    for j in range(4):x=.2566-.0021*j;y=g*(.0033-.0003*j);peigne((x+.0008,y*.92,-.0026),(x-.0016,y*.72,-.0066),(0,g*.0005,0),(-.15,-g*.97,-.15),5,.0017,.00036)
    peigne((.2558,g*.0005,-.0066),(.2532,g*.0026,-.0072),(0,0,-.0002),(.05,-g*.15,.98),4,.0018,.00038)
fabrique(a,OUT,TX,rough=.26,ao=.75,tn=1024 if TX>1024 else None,ech=4.5/(.541*K))
