# Hallucigenia sparsa. 10 paires de membres : 3 fines au cou, 7 de pattes (2 griffes aux 5 premières, 1 aux 2 dernières) ; 7 paires d'épines au-dessus des paires 3 à 9, aucune sur la dernière
# (Steiner 2012, Smith et Caron 2015, lus sur Wikipédia ; proportions et griffes d'après le schéma de Junnn11, Commons). Tronc lisse. Supposés : couleurs, écartement des épines, pose du cou.
import sys,os
OUTILS,OUT,TX=sys.argv[-3],sys.argv[-2],int(sys.argv[-1]);sys.path[:0]=[os.path.dirname(os.path.abspath(__file__)),OUTILS]
from pieces import *
a=Animal('hallucigenia')
CHAIR,SOMBRE,CLAIR,NUIT,OCRE=A(.30,.125,.105),A(.070,.022,.042),A(.62,.40,.27),A(.022,.010,.014),A(.55,.25,.075)
CO=[(-.495,0,-.020,0,0),(-.491,0,-.020,.011,.011),(-.473,0,-.017,.022,.021),(-.44,0,-.011,.029,.028),(-.37,0,-.001,.035,.034),(-.24,0,.010,.040,.039),(-.05,0,.016,.042,.041),(.10,0,.014,.041,.040),(.20,0,.012,.037,.037),(.28,0,.015,.029,.029),(.34,0,.026,.0225,.0225),(.41,0,.046,.0195,.0195),(.49,0,.061,.020,.020),(.57,0,.058,.0245,.0235),(.635,0,.040,.0290,.0270),(.68,0,.019,.0280,.0255),(.708,0,.004,.0200,.0180),(.719,0,-.003,.0095,.0085),(.722,0,-.005,0,0)]
corps=Tube(CO);tx=corps.D[:,0];zb=lambda x:[float(np.interp(x,[c[0] for c in CO],[c[k] for c in CO])) for k in(2,3,4)]
XE=[.304,.188,.071,-.050,-.168,-.283,-.400];XP=[.198,.074,-.048,-.166,-.286,-.405,-.468];XT=[.424,.366,.303]
def base(P,n,k,rides=0):                                                     # peau molle : marbrures, grain, petites rides en travers
    N1,N2,N3=fbm(P*A(13,18,18),4,k),fbm(P*42,3,k+4),fbm(P*150,2,k+7);h=n[:,2];c=np.broadcast_to(CHAIR,(len(P),3)).copy();c=mel(c,SOMBRE,ss(.47,.62,N1)*.80*ss(-.5,.3,h));c=mel(c,SOMBRE,ss(.25,.95,h+.5*(N1-.5))*.60);c=mel(c,OCRE,ss(.60,.72,fbm(P*30,3,k+9))*.45);c=mel(c,CLAIR,ss(.1,-.7,h+.3*(N2-.5))*.7);c=mouchete(c,P,120,NUIT,A(.80,.58,.40),k,ss(-.3,.3,h));c*=(.66+.68*N2)[:,None]*(.82+.36*N3)[:,None];return c,.0021*(N2-.5)+.0014*(N3-.5)+.0009*ss(.60,.72,fbm(P*85,2,k+12))
def p_corps(u,v,P,n):
    x,y,z=P.T;c,r=base(P,n,3);ri=np.sin(x*420+5*fbm(P*14,2,21));c=c*(1-.10*ss(.2,1,ri))[:,None];r=r+.0005*ri
    bou=np.exp(-(((x-.703)/.010)**2+(y/.009)**2))*(n[:,2]<.25);pli=np.abs(np.sin(np.arctan2(y,x-.703)*5));c=mel(c,NUIT,ss(.45,.85,bou));c=mel(c,SOMBRE,ss(.08,.4,bou)*(1-ss(.45,.8,bou))*(1-pli)*.8);return c,r-.007*ss(.4,.95,bou)
wc=chaine([-.50,.02,.30,.53,.73],['corps1','corps0','cou','tete']);us=np.unique(np.r_[np.interp(np.linspace(-.47,.69,56),tx,corps.S),0,.003,.009,.017,np.interp([.70,.708,.714,.718,.721],tx,corps.S),1]);a.piece(corps,us,28,lambda u,P:wc(P[:,0]),p_corps,dens=1.5)
a.os('corps0',(.02,0,.015),(.30,0,.018),'');a.os('corps1',(.02,0,.015),(-.47,0,-.012),'corps0');a.os('cou',(.30,0,.018),(.53,0,.062),'corps0');a.os('tete',(.53,0,.062),(.72,0,-.004),'cou')
# yeux simples, sur le dessus de la tête
a.piece(boule((.670,.0145,.0455),(.25,.45,.85),.0068,.85),10,14,'tete',lambda u,v,P,n:(np.broadcast_to(A(.012,.008,.010),(len(u),3)),0*u),sym=True,dens=1.2,mat='oeil')
def doux(s,b,u0=.03,u1=.16):return lambda u,P:{s:1-ss(u0,u1,u),b:ss(u0,u1,u)}
def p_bosse(u,v,P,n):c,r=base(P,n,30);return mel(mel(c,OCRE,ss(.45,.85,u)*.65),NUIT,ss(.84,.95,u)*.75),r
def ecailles(u,v,L,per,k):                                                   # petites écailles triangulaires, en quinconce, pointe vers le bout
    lig=u*L*k;i=np.floor(lig);f=lig-i;m=max(8,round(per*k));g=(v*m+.5*(i%2))%1;return ss(.02,.16,(1-f)*.5-np.abs(g-.5)+.05)
def p_epine(L,per):
    def peau(u,v,P,n):
        e=ecailles(u,v,L,per,330)*ss(.97,.85,u);N1,N2=fbm(P*A(60,60,22),3,40),fbm(P*70,3,41);c=mel(np.broadcast_to(A(.16,.050,.028),(len(u),3)),A(.50,.21,.065),ss(.05,.45,u)*.8);c=mel(c,A(.78,.60,.36),ss(.45,.95,u)*.85);c=mel(c,NUIT,ss(.5,.68,N1)*.55*(1-.6*u));c=c*(.50+.60*e)[:,None]*(.75+.5*N2)[:,None];return c,.0011*e+.0004*(N2-.5)
    return peau
DX=[.054,.018,-.004,-.036,-.066,-.098,-.140]
for i,x in enumerate(XE):
    z,w,b=zb(x);p=A(x,w*.45,z+b*.45);q=A(x+DX[i]*.10,w*.45+.017,z+b+.020);par='cou' if i==0 else 'corps0' if x>.02 else 'corps1';par='corps0' if i==0 else par;n='epine%d'%i
    t=Tube([(*(p+(q-p)*k),r,r) for k,r in((0,.034),(.30,.0325),(.52,.0265),(.70,.0205),(.88,.0160),(1.02,.0135),(1.05,.0075),(1.05,0))],large=(1,0,0));a.piece(t,11,18,doux(par,n+'_G',.25,.95),p_bosse,sym=True,dens=1.4)
    H=[.205,.225,.235,.240,.240,.230,.215][i];e=q+A(DX[i],.095,H);a.os(n,tuple(q-A(0,0,.012)),tuple(e),par,True);c=A(-.030,-.018,0)
    t=Tube([(*(q-(e-q)*.03+(e-q)*1.03*k+c*(k*k-k)*-1.),.0098*r,.0098*r) for k,r in((0,1.),(.15,.96),(.35,.84),(.55,.67),(.75,.45),(.90,.24),(.98,.09),(1.,0))],large=(1,0,0));a.piece(t,18,12,n+'_G',p_epine(t.L,t.per),sym=True,dens=1.5)
# pattes molles, en éventail ; griffes
def p_patte(u,v,P,n):
    c,r=base(P,n,50);ri=np.sin(u*105+1.5*fbm(P*30,2,52));c=mel(c,SOMBRE,ss(.3,1,-ri)*.16);c=mel(c,CLAIR,ss(.3,.9,u)*.30);return mel(c,NUIT,ss(.93,1.,u)*.6),r+.0005*ri
def p_griffe(u,v,P,n):return mel(np.broadcast_to(A(.050,.022,.018),(len(u),3)),A(.34,.17,.075),ss(.2,.9,u)*.7),0*u
ile=None;AV=[.090,.042,.012,-.012,-.046,-.066,-.092]
for i,x in enumerate(XP):
    z,w,b=zb(x);p=A(x,w*.55,z-b*.35);g=A(x+AV[i]*.45,.074,-.095);f=A(x+AV[i],.096-.012*(i==6),-.258);par='corps0' if x>.02 else 'corps1';n='patte%d'%i;sg=.010*(-1)**i
    t=Tube([(*p,.0190,.0190),(*(p+(g-p)*.45+A(0,.006,.012)),.0168,.0168),(*g,.0145,.0145),(*(g+(f-g)*.5+A(sg,.007,0)),.0126,.0126),(*(g+(f-g)*.85),.0116,.0116),(*f,.0108,.0108),(*(f+(f-g)*.045),.0070,.0070),(*(f+(f-g)*.052),0,0)],large=(1,0,0))
    a.os(n,tuple(p),tuple(g),par,True);a.os(n+'b',tuple(g),tuple(f),n,True);a.piece(t,np.r_[np.linspace(0,.92,22),.95,.965,.98,.99,1],14,lambda u,P,n=n,par=par:{par:1-ss(.02,.14,u),n+'_G':ss(.02,.14,u)*(1-ss(.36,.56,u)),n+'b_G':ss(.36,.56,u)},p_patte,sym=True,dens=1.2)
    for d in((-.0062,.0062) if i<5 else (0,)):
        s_=1 if AV[i]>-.02 else -1;c0=f+A(0,d,.004);t=Tube([(*(c0+A(s_*.020,.4*d,-.010)*k+A(0,0,-.020)*k*k),.0050*r,.0050*r) for k,r in((0,1.),(.3,.9),(.6,.62),(.85,.3),(1.,0))],large=(0,1,0));j=a.piece(t,6,8,n+'b_G',p_griffe,sym=True,dens=1.5,ile=ile);ile=j if ile is None else ile
# membres fins du cou
def p_tent(u,v,P,n):c,r=base(P,n,70);ri=np.sin(u*130);return mel(mel(c,CLAIR,.30+.3*u),SOMBRE,ss(.3,1,ri)*.22),r*.6+.0004*ri
for j,x in enumerate(XT):
    z,w,b=zb(x);p=A(x,w*.6,z-b*.4);D=[(.045,.030,-.050),(.105,.072,-.105),(.170,.085,-.120),(.215,.070,-.150)];k=1-.10*j;n='tentacule%d'%j
    q=[p]+[p+A(d[0]*(1-.18*j),d[1]*(1+.18*j),d[2]*k-.012*j) for d in D];t=Tube([(*q[0],.0085,.0085),(*q[1],.0068,.0068),(*q[2],.0056,.0056),(*q[3],.0046,.0046),(*q[4],.0030,.0030),(*(q[4]+(q[4]-q[3])*.05),0,0)],large=(1,0,0))
    a.os(n,tuple(p),tuple(q[2]),'cou',True);a.os(n+'b',tuple(q[2]),tuple(q[4]),n,True);a.piece(t,26,9,lambda u,P,n=n:{'cou':1-ss(.02,.15,u),n+'_G':ss(.02,.15,u)*(1-ss(.38,.62,u)),n+'b_G':ss(.38,.62,u)},p_tent,sym=True,dens=1.2)
fabrique(a,OUT,TX,rough=.42)
