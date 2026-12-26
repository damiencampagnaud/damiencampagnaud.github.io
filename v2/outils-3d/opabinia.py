# Opabinia regalis. Comptes : 15 segments, une paire de nageoires chacun, 5 yeux, trompe d'un tiers du corps avec une pince couchée sur le côté à 5 épines par mors, 3 paires de lames à la queue
# (Whittington 1975, Bergström 1986, Budd et Daley 2011, lus sur Wikipédia ; schémas de Junnn11 sur Commons). Branchies en lamelles sur les nageoires. Pattes sous le ventre : discutées, non représentées. Couleurs supposées.
import sys,os
OUTILS,OUT,TX=sys.argv[-3],sys.argv[-2],int(sys.argv[-1]);sys.path[:0]=[os.path.dirname(os.path.abspath(__file__)),OUTILS]
from pieces import *
a=Animal('opabinia');NF=15;X=np.linspace(.292,-.428,NF);PAS=X[0]-X[1]
DOS,SOMBRE,VENTRE,OR,NUIT,BLEU=A(.155,.205,.060),A(.035,.060,.030),A(.50,.50,.25),A(.52,.36,.075),A(.016,.024,.018),A(.055,.23,.21)
CO=[(-.545,0,.048,0,0),(-.54,0,.0475,.005,.005),(-.50,0,.044,.013,.013),(-.44,0,.040,.022,.022),(-.35,0,.038,.033,.032),(-.22,0,.041,.045,.043),(-.08,0,.047,.054,.053),(.06,0,.051,.060,.059),(.18,0,.051,.061,.060),(.27,0,.047,.057,.056),(.325,0,.043,.053,.053),(.37,0,.040,.052,.051),(.40,0,.037,.0455,.0445),(.420,0,.035,.0375,.0365),(.434,0,.0335,.0275,.027),(.442,0,.0325,.0165,.0165),(.4455,0,.032,.007,.007),(.4462,0,.032,0,0)]
corps=None
def seg(x):q=(X[0]+PAS*.60-x)/PAS;return q,q-np.floor(q),(q>0)&(q<NF)
def annele(u,th,C):q,f,o=seg(C[:,0]);return 1+o*(.085*f**1.5-.025)*(.3+.7*ss(-.6,.2,np.sin(th)))
corps=Tube(CO,prof=annele);tx=corps.D[:,0];zb=lambda x:[float(np.interp(x,[c[0] for c in CO],[c[k] for c in CO])) for k in(2,3,4)]
us=[0,.004,.012,.03]
for i in range(NF-1,-1,-1):
    for f in(.985,.7,.35,.015):us.append(float(np.interp(X[0]+PAS*.60-PAS*(i+f),tx,corps.S)))
us=np.unique(np.r_[us,np.interp([.335,.35,.37,.385,.40,.412,.424,.434,.441],tx,corps.S),1])
def p_corps(u,v,P,n):
    x,y,z=P.T;q,f,o=seg(x);h=n[:,2];N1,N2,N3=fbm(P*11,3,3),fbm(P*34,3,7),fbm(P*120,2,9);dos=ss(-.15,.35,h);marb=ss(.47,.60,fbm(P*A(14,20,20),4,11))
    c=np.broadcast_to(DOS,(len(u),3)).copy();c=mel(c,SOMBRE,np.maximum(ss(.4,.75,N1)*.45,marb*.75)*dos);c=mel(c,OR,ss(.60,.72,fbm(P*38,3,12))*dos*.40);c=mel(c,VENTRE,ss(.15,-.5,h+.25*(N2-.5))*.92);c=mel(c,OR,o*dos*ss(.6,.9,f)*(1-ss(.93,.985,f))*.45*(.3+1.1*N2));c=mel(c,BLEU,ss(.028,.0,np.abs(np.abs(y)-.030))*ss(.3,.6,h)*o*ss(.9,.6,f)*.35)
    c=mel(c,NUIT,o*(ss(.955,.99,f)+ss(.06,0,f))*(.35+.6*dos));te=ss(.33,.36,x);c=mouchete(c,P,150,NUIT,A(.74,.72,.38),3,dos)
    bo=np.exp(-(((x-.372)/.017)**2+(y/.020)**2))*(h<-.3);c=mel(c,A(.05,.018,.014),ss(.35,.8,bo))                                # bouche, tournée vers l'arrière
    c*=(.66+.68*N2)[:,None]*(.8+.4*N3)[:,None]
    return c,-.0022*o*(ss(.965,1.,f)+ss(.045,0,f))+.0017*(N2-.5)+.0010*(N3-.5)+.0011*ss(.62,.72,fbm(P*80,2,16))*dos-.010*ss(.3,.9,bo)
wc=chaine([-.56,-.22,-.02,.18,.40],['corps3','corps2','corps1','corps0']);a.piece(corps,us,28,lambda u,P:wc(P[:,0]),p_corps,dens=1.25)
for i in range(4):a.os('corps%d'%i,(.38-.2*i,0,.05),(.18-.2*i,0,.05),'corps%d'%(i-1) if i else '')
a.os('tete',(.33,0,.05),(.43,0,.05),'corps0')
# nageoires vers le bas et l'extérieur ; l'avant de chacune passe sous le bord arrière de la précédente ; lamelles des branchies sur la face du dessus
def p_nage(k,br=True):
    def peau(u,v,P,n):
        th=2*np.pi*(v+.5);c0=np.cos(th);haut=n[:,2]>0;N2,N3=fbm(P*30,3,20+k),fbm(P*100,2,9);c=np.broadcast_to(DOS,(len(u),3)).copy();c=mel(c,SOMBRE,np.maximum(ss(.35,0,u)*.6,ss(.46,.62,fbm(P*17,3,11))*.55*haut));c=mel(c,OR,ss(.45,.95,u)*.55);c=mel(c,VENTRE,(~haut)*.5)
        g=br*haut*ss(.10,.16,u)*ss(.84,.78,u)*ss(-.62,-.5,c0)*ss(.60,.5,c0);la=np.abs(np.sin(u*62+.9*c0));c=mel(c,BLEU*.35,g*(1-la)*.95);c=mel(c,BLEU*1.5,g*la*.60)
        c=mel(c,NUIT,np.maximum(ss(.84,.98,np.abs(c0)),ss(.90,.99,u))*.75);t=ss(.60,.67,fbm(P*44,2,31+k))*ss(.6,.8,u);c=mel(c,A(.80,.62,.25),t*.55*haut);c=mouchete(c,P,140,NUIT,A(.80,.70,.32),4,haut*(1-g)*.8);c*=(.66+.68*N2)[:,None];return c,g*la*.0022+.0009*(N2-.5)+.0005*(N3-.5)
    return peau
def lame(b,t1,large,c,ep,prof=((0,.60,1.7),(.12,.76,1.5),(.3,.93,1.2),(.5,1.,1.),(.7,.96,.85),(.86,.76,.7),(.95,.45,.5),(.99,.2,.4),(1.,0,0))):return Tube([(*t1(t),c*w,ep*e) for t,w,e in prof],large=large,ph=.5)
UN=np.r_[0,.05,.12,.2,.3,.4,.5,.6,.7,.8,.88,.94,.98,1]
for i,x in enumerate(X):
    z,w,b=zb(x);f=1-i/14;L=.168*math.sin(math.pi*(.27+.48*f))**1.2*(1 if i else .85);p=A(x,w*.80,z-b*.15);par='corps%d'%min(3,max(0,int((.38-x)/.2)))
    d=lambda t:p+A(-.30*L*t**1.3,L*t*math.cos(.75+.45*t),-L*t*math.sin(.75+.45*t));t=lame(p,d,(1,0,-.20),.040*(.6+.4*min(1,L/.15)),.0040);m,e=d(.45),d(1.);n='lobe%02d'%i;a.os(n,(x,w*.8+.01,z-b*.15),tuple(m),par,True);a.os(n+'b',tuple(m),tuple(e),n,True)
    a.piece(t,UN,14,lambda u,P,n=n,par=par:{par:1-ss(.02,.16,u),n+'_G':ss(.02,.16,u)*(1-ss(.30,.62,u)),n+'b_G':ss(.30,.62,u)},p_nage(i),sym=True)
# queue : double éventail en V, trois paires de lames qui se recouvrent
a.os('eventail',(-.44,.012,.045),(-.54,.07,.14),'corps3',True)
for k,(b,e,c,la) in enumerate((((-.415,.020,.044),(-.545,.120,.120),.032,(.55,.6,-.2)),((-.450,.015,.046),(-.605,.094,.150),.032,(.6,.55,-.15)),((-.485,.010,.048),(-.655,.062,.172),.030,(.7,.5,-.1)))):
    p,q=A(*b),A(*e);t=lame(p,lambda t,p=p,q=q:p+(q-p)*t+A(0,.012,-.010)*math.sin(math.pi*t),la,c,.0036);a.piece(t,UN,14,lambda u,P:{'corps3':1-ss(.05,.35,u),'eventail_G':ss(.05,.35,u)},p_nage(40+k,False),sym=True)
# cinq yeux pédonculés : deux petits devant, un au milieu, deux grands sur les côtés
def p_tige(u,v,P,n):N2=fbm(P*50,3,70);r=np.sin(u*40);return mel(np.broadcast_to(DOS,(len(u),3)),SOMBRE,ss(.2,1,r)*.6+.3*N2)*(.7+.6*N2)[:,None],.0011*r
def boule(c,d,r,al=1.):c,d=A(*c),A(*d)/np.linalg.norm(d);return Tube([(*(c+d*r*al*k),r*math.sqrt(max(0,1-k*k)),r*math.sqrt(max(0,1-k*k))) for k in np.sin(np.linspace(-1,1,17)*math.pi/2)],large=(1,0,0) if abs(d[0])<.8 else (0,1,0))
for b,c,r,rt,sym in(((.405,.018,.062),(.424,.034,.112),.0195,.0115,True),((.360,.034,.068),(.352,.088,.118),.0275,.0135,True),((.374,0,.080),(.376,0,.128),.0225,.0130,False)):
    b,c=A(*b),A(*c);d=(c-b)/np.linalg.norm(c-b);a.piece(Tube([(*(b+(c-b)*k),rt*w,rt*w) for k,w in((-.1,1.5),(.25,1.1),(.55,.95),(.85,1.25))],large=(1,0,0) if sym else (0,1,0)),9,14,'tete',p_tige,sym=sym);a.piece(boule(c,d,r,.90),16,24,'tete',facettes((.060,.050,.022),(.34,.30,.07),520,(.010,.012,.008)),sym=sym,dens=1.3,mat='oeil')
# trompe souple, annelée, puis la pince
NT=26;TR=[(.395,0,.012,.027,.027),(.425,0,-.012,.0255,.0255),(.462,0,-.046,.0235,.0235),(.505,0,-.080,.022,.022),(.555,0,-.100,.021,.021),(.605,0,-.097,.0205,.0205),(.650,0,-.075,.022,.0205),(.678,0,-.055,.024,.019),(.695,0,-.043,.019,.013),(.700,0,-.039,0,0)]
tr=Tube(TR,prof=lambda u,th,C:1+.055*np.cos(2*np.pi*(u*NT))*ss(.02,.1,u)*ss(.93,.86,u));a.os('trompe1',(.41,0,0),(.52,0,-.087),'tete');a.os('trompe2',(.52,0,-.087),(.645,0,-.078),'trompe1');a.os('pince',(.645,0,-.078),(.76,0,.005),'trompe2')
u1,u2=[float(tr.S[np.argmin(abs(tr.D[:,0]-x))]) for x in(.52,.645)];wt=chaine([0,u1,u2,1],['trompe1','trompe2','pince'])
def w_tr(u,P):d=wt(u);t=1-ss(.02,.14,u);return {**{k:z*(1-t) for k,z in d.items()},'tete':t}
def p_trompe(u,v,P,n):
    f=u*NT;s_=np.cos(2*np.pi*f);N2,N3=fbm(P*36,3,80),fbm(P*120,2,82);c=np.broadcast_to(DOS,(len(u),3)).copy();c=mel(c,SOMBRE,ss(.45,.62,fbm(P*20,3,83))*.7*ss(-.3,.3,n[:,2]));c=mel(c,VENTRE,ss(.1,-.6,n[:,2])*.6);c=mel(c,OR,ss(.55,1.,u)*.45);c=mel(c,NUIT,ss(-.55,-1.,s_)*.6);c=mouchete(c,P,150,NUIT,A(.74,.72,.38),5,.8);c*=(.66+.68*N2)[:,None];return c,.0007*s_+.0012*(N2-.5)+.0008*(N3-.5)
a.piece(tr,NT*4,16,w_tr,p_trompe,dens=1.7)
def p_mors(u,v,P,n):N2=fbm(P*46,3,90);c=mel(np.broadcast_to(DOS,(len(u),3)),OR,.35+.4*u);c=mel(c,SOMBRE,ss(.45,.62,fbm(P*30,3,91))*.6);c=mel(c,NUIT,ss(.8,1.,u)*.6);return c*(.72+.56*N2)[:,None],.0014*(N2-.5)+.0006*np.sin(u*50)
m=Tube([(.660,.004,-.066,.015,.015),(.684,.024,-.050,.0165,.0150),(.709,.045,-.032,.0165,.0130),(.738,.057,-.011,.0135,.0105),(.762,.057,.006,.009,.0068),(.774,.052,.014,0,0)],large=(.35,1,-.2));a.piece(m,14,14,'pince',p_mors,sym=True,dens=1.7)
def p_epine(u,v,P,n):return mel(np.broadcast_to(A(.055,.045,.022),(len(u),3)),A(.60,.46,.20),ss(.3,1.,u)*.85),0*u
ile=None
for k,(x,y,z,l) in enumerate(((.716,.037,-.030,.030),(.731,.044,-.019,.036),(.745,.048,-.009,.040),(.758,.050,.001,.040),(.769,.052,.010,.036))):
    p,d=A(x,y,z),A(.62,-.62,.42);d/=np.linalg.norm(d);t=Tube([(*(p+d*l*q+A(.10,.25,.25)*l*q*q),.0042*w,.0042*w) for q,w in((-.1,1.05),(.25,.92),(.6,.6),(.88,.26),(1.,0))],large=(0,.1,1));j=a.piece(t,6,7,'pince',p_epine,sym=True,dens=1.7,ile=ile);ile=j if ile is None else ile
fabrique(a,OUT,TX,rough=.50)
