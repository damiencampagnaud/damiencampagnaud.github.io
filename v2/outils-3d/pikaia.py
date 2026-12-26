# Pikaia gracilens, dans le sens proposé par Mussini et coll. 2024 : tube digestif en bas, cordon nerveux en haut, appendices sur le dessus (silhouette d'après leurs schémas, Commons).
# Corps deux fois plus haut que large, environ 80 blocs de muscles, 9 paires d'appendices ramifiés, 2 tentacules, pas d'yeux connus (Conway Morris et Caron 2012, lu sur Wikipédia). Couleurs supposées.
import sys,os
OUTILS,OUT,TX=sys.argv[-3],sys.argv[-2],int(sys.argv[-1]);sys.path[:0]=[os.path.dirname(os.path.abspath(__file__)),OUTILS]
from pieces import *
a=Animal('pikaia');E=1.11/1016;fx=lambda p:.55-(p-30)*E;fz=lambda p:(515-p)*E
DOS,FLANC,PERLE,NUIT,CHAUD,BLEU,ROUGE=A(.014,.034,.052),A(.120,.150,.140),A(.40,.35,.255),A(.012,.018,.024),A(.40,.17,.085),A(.05,.17,.21),A(.46,.050,.035)
SI=[(1045.5,496,500),(1043,489,506),(1035,481,512),(1000,470,535),(950,462,556),(900,455,571),(800,445,584),(700,442,588),(600,449,588),(450,461,586),(300,472,579),(200,479,567),(140,483,553),(100,489,541),(75,506,537.5),(60,517,536),(50,522.5,535),(44,525,534)]
CO=[(fx(1046.5),0,fz(498),0,0)]+[(fx(p),0,fz((h+b)/2),(b-h)/2*E*min(.52,.52 if p<950 else .52-.22*((p-950)/95)),(b-h)/2*E) for p,h,b in SI]+[(fx(41),0,fz(529.5),0,0)]
corps=Tube(CO,ex=1.62);tx=corps.D[:,0];haut=lambda x:np.interp(x,tx,corps.D[:,2]+corps.D[:,4]);bas=lambda x:np.interp(x,tx,corps.D[:,2]-corps.D[:,4])
def p_corps(u,v,P,n):
    x,y,z=P.T;H,B=haut(x),bas(x);q=(z-B)/(H-B+1e-6);N1,N2,N3=fbm(P*A(9,14,14),4,3),fbm(P*38,3,7),fbm(P*140,2,9)
    cour=.030*(1-((q-.66)/.62)**2)+.006*np.sin(q*7);nb=80;f=((x-cour*ss(.52,.35,x))*nb/1.05)%1;cl=ss(.13,.03,np.minimum(f,1-f))*ss(.505,.47,x)*ss(.02,.07,q)*ss(1.,.95,q);bomb=1-(2*f-1)**2
    c=mel(np.broadcast_to(PERLE,(len(u),3)),FLANC,ss(.12,.45,q+.10*(N1-.5)));c=mel(c,DOS,ss(.48,.88,q+.22*(N1-.5))*.92);c=mel(c,BLEU,np.exp(-((q-.50)/.13)**2)*.35)
    ge=np.exp(-((q-.20)/.050)**2)*ss(-.55,-.45,x)*ss(.52,.44,x);c=mel(c,CHAUD,ge*.60);c=mel(c,NUIT,np.exp(-((q-.70)/.013)**2)*ss(.50,.42,x)*.45)          # tube digestif et cordon nerveux devinés sous la peau
    c=mel(c,NUIT,cl*(.55+.25*q));c=c*(.88+.20*bomb*ss(.5,.45,x))[:,None];c=mouchete(c,P,130,NUIT,A(.75,.78,.70),4,ss(.45,.8,q));c*=(.76+.48*N2)[:,None]*(.90+.20*N3)[:,None]
    return c,-.0019*cl+.0006*bomb*ss(.5,.45,x)+.0007*(N2-.5)+.0005*(N3-.5)+.0006*ss(.60,.72,fbm(P*90,2,11))
XO=[.52-.155*i for i in range(7)];wo=chaine([-.565]+XO[:0:-1]+[.56],['corps%d'%i for i in range(6,-1,-1)])
for i in range(7):a.os('corps%d'%i,(XO[i],0,0),(XO[i]-.155,0,0),'corps%d'%(i-1) if i else '')
W=lambda u,P:wo(P[:,0]);us=np.unique(np.r_[0,np.interp(np.r_[-.5585,-.557,-.553,np.linspace(-.545,.50,62),.51,.518,.525,.530,.534],tx,corps.S),1]);a.piece(corps,us,30,W,p_corps,dens=1.4)
# replis minces : bas large vers l'arrière, haut étroit
def p_voile(u,v,P,n):
    N2=fbm(P*40,3,60);ra=ss(.55,1.,np.sin(P[:,0]*900+260*P[:,2]));d=np.where(P[:,2]>.0,haut(P[:,0]),bas(P[:,0]));b=ss(.0,.016,np.abs(P[:,2]-d));c=mel(np.broadcast_to(A(.17,.21,.20),(len(u),3)),PERLE,b*.5);c=mel(c,DOS,(P[:,2]>.02)*.5);c=mel(c,NUIT,ra*.22);return c*(.8+.4*N2)[:,None],.0004*ra
def voile(L,s_):                                                             # (px, profondeur en px)
    q=[];ref=bas if s_<0 else haut
    for p,d in L:x=fx(p);z=ref(x);q.append((x,0,float(z)+s_*(d-5)*E*.5,max(0,(d+5)*E*.5) if d>0 else 0,.0011 if d>0 else 0))
    t=Tube(q,large=(0,0,1));a.piece(t,44,10,W,p_voile)
voile([(1044,0),(1036,5),(1000,12),(960,19),(915,21),(870,17),(800,11),(700,8),(550,7),(400,6),(290,4),(230,2),(200,0)],-1);voile([(1040,0),(1030,4),(980,5.5),(850,6),(650,6),(450,5),(300,4),(210,2),(180,0)],1)
# tête à deux lobes, un tentacule chacun ; petite bouche dessous
def p_tete(u,v,P,n):N2=fbm(P*90,3,80);h=n[:,2];c=mel(np.broadcast_to(FLANC,(len(u),3)),DOS,ss(-.1,.8,h)*.75);b=np.exp(-(((P[:,0]-fx(39))/.0042)**2+(P[:,1]/.0032)**2))*(h<0);return mel(c,NUIT,ss(.3,.8,b))*(.75+.5*N2)[:,None],.0006*(N2-.5)
a.piece(boule((fx(42),.0052,fz(530)),(1,.35,0),.0083,1.25),12,18,'corps0',p_tete,sym=True,dens=2.2)
def p_tent(u,v,P,n):r=np.sin(u*90);return mel(mel(np.broadcast_to(FLANC,(len(u),3)),DOS,.35+.3*ss(.3,1,r)),PERLE,ss(.55,1.,u)*.5),.0003*r
b=A(fx(34),.0085,fz(529));a.piece(Tube([(*(b+A(*d)),r,r) for d,r in(((-.004,-.001,0),.0030),((.012,.008,.004),.0025),((.028,.018,.006),.0019),((.042,.026,.002),.0013),((.054,.031,-.007),.0006),((.056,.032,-.009),0))],large=(0,0,1)),20,9,'corps0',p_tent,sym=True,dens=2.)
# neuf paires d'appendices ramifiés sur le haut des flancs
def p_app(u,v,P,n):return mel(np.broadcast_to(ROUGE,(len(u),3)),A(.72,.22,.13),ss(.2,1.,u)*.6)*(.7+.6*fbm(P*120,2,90))[:,None],0*u
ile=None
def brin(p,q,c,r):
    global ile
    t=Tube([(*(p+(q-p)*k+c*(k-k*k)),r*w,r*w) for k,w in((-.08,1.),(.25,.95),(.55,.75),(.82,.42),(1.,0))],large=(1,0,0));j=a.piece(t,8,7,'corps0',p_app,sym=True,dens=2.,ile=ile);ile=j if ile is None else ile
for i in range(9):
    x=fx(56+5.4*i);H,B=float(haut(x)),float(bas(x));ep=float(np.interp(x,tx,corps.D[:,3]));k=.55+.45*(i/8)**.7;p=A(x,ep*.90,B+(H-B)*.60);l=.027*k;q=p+A(-.010*k,.010*k,l);c=A(.010,.016,0)*k;brin(p,q,c,.0021*k)
    for f,dx,dl in((.35,-.011,.62),(.58,-.009,.52),(.72,.004,.42)):m=p+(q-p)*f+c*(f-f*f);brin(m,m+A(dx*k,.0045*k,l*dl),A(-.004,.002,0)*k,.0014*k)
fabrique(a,OUT,TX,rough=.46)
