# Plesiosaurus dolichodeirus, 3,2 m. Longueurs du cou, du tronc, de la queue et des quatre nageoires mesurées sur le squelette de Lyme Regis du Muséum de Londres (photo « the paleobear », Commons, CC BY 2.0) ; tête d'après la planche de J. Dinkel (domaine public) et le moulage du MUSE de Trente (Commons, CC BY-SA 3.0).
# Environ 40 vertèbres dans le cou : il se courbe peu. Pas de nageoire au bout de la queue : non confirmée. Supposés : couleurs, lèvres qui couvrent les dents gueule fermée, peau lisse, épaisseur des chairs.
import sys,os
OUTILS,OUT,H=sys.argv[-3],sys.argv[-2],float(sys.argv[-1]);sys.path[:0]=[os.path.dirname(os.path.abspath(__file__)),OUTILS]
from sauropode import *
U=.5;LO=Loupe((2.935,0,.165),(3.15,0,.165),2.2,2.45,2.95);s=Bete(-.04,3.80,.69,-.43,.43,H,U);deux=(1,-1)
corps=[(.0,.014,-.010,.010),(.15,.034,-.028,.022),(.35,.062,-.056,.043),(.55,.094,-.086,.074),(.75,.134,-.122,.122),(.92,.166,-.152,.182),(1.10,.190,-.182,.240),(1.30,.200,-.202,.272),(1.48,.196,-.202,.270),(1.63,.180,-.182,.232),(1.75,.158,-.142,.176),(1.87,.134,-.100,.122),(1.96,.108,-.066,.088),(2.06,.080,-.030,.050)]
cou=[(1.90,.020,.096,.92),(2.0,.024,.088,.90),(2.25,.041,.076,.86),(2.5,.073,.065,.86),(2.7,.110,.057,.88),(2.84,.140,.053,.96),(2.93,.153,.052,1.08),(2.97,.156,.049,1.16),(3.02,.158,.042,1.2)]
s.chain([tb(*q) for q in corps],k=.03,n=6);s.chain([(x,0,z,r,l) for x,z,r,l in cou if x<2.1],k=.04,n=5);tube(s,LO,cou,1.93,3.50,3.20,k=.012)
BX,BT,BB,BW=[np.array(q) for q in zip(*corps)]
for y in deux:                                                   # dos, hanches, épaules, muscles de la base du cou
    s.chain([(x,y*.24*np.interp(x,BX,BW),np.interp(x,BX,BT)-f_*np.interp(x,BX,BW),g_*np.interp(x,BX,BW)) for x,f_,g_ in((1.92,1.1,.16),(1.74,.60,.30),(1.55,.42,.36),(1.30,.38,.36),(1.05,.42,.36),(.80,.62,.28),(.52,1.2,.14))],k=.08)
    s.ell((1.64,y*.155,-.075),(.150,.070,.085),k=.07);s.ell((1.00,y*.130,-.065),(.135,.060,.070),k=.06);s.chain([(1.68,y*.125,.02,.060),(1.84,y*.075,.035,.052),(2.02,y*.040,.050,.040)],k=.06)
# ---------- nageoires : contour (longueur, largeur), dans un plan qui contient presque l'avant de l'animal
def poly(P,n=7):P=np.array(P,float);P=np.r_[P[-2:],P,P[:3]];Q=cat([(*p,0,0) for p in P],n)[:,:2];return Q[2*n:-3*n+1]
def signe(P,x,z):
    d=np.full(x.shape,9e9);sg=np.ones(x.shape)
    for a,b in zip(P,np.roll(P,-1,0)):
        v=b-a;L=v@v
        if L<1e-14:continue
        p_,q_=x-a[0],z-a[1];t=np.clip((p_*v[0]+q_*v[1])/L,0,1);d=np.minimum(d,(p_-t*v[0])**2+(q_-t*v[1])**2);c=np.stack([z>=a[1],z<b[1],v[0]*q_>v[1]*p_]);sg*=np.where(c.all(0)|(~c).all(0),-1,1)
    return sg*np.sqrt(d)
def lame(O,Uu,Vv,P,e,k,fin=.45,bord=.030):                       # e : demi-épaisseur à la base ; fin : ce qu'il en reste au bout
    O,Uu=A(*O),A(*Uu);Uu=Uu/np.linalg.norm(Uu);Vv=A(*Vv);Vv=Vv-(Vv@Uu)*Uu;Vv/=np.linalg.norm(Vv);Ww=np.cross(Uu,Vv);P=poly(P);C=O+P[:,:1]*Uu+P[:,1:]*Vv;m=3*k+4*s.h+e
    sl,(X,Y,Z)=s.box(C.min(0)-m,C.max(0)+m);q=[(X-O[0])*w[0]+(Y-O[1])*w[1]+(Z-O[2])*w[2] for w in(Uu,Vv,Ww)];d=signe(P,q[0],q[1]);t=np.clip(q[0]/P[:,0].max(),0,1)
    th=e*(1-(1-fin)*t)*(.30+.70*np.clip(-d/bord,0,1)**.55);s.mix(sl,np.maximum(d,(np.abs(q[2])-th)*.8).astype(np.float32),k,CHAIR)
AVN=[(-.08,.070),(.05,.080),(.16,.088),(.28,.080),(.39,.053),(.49,.012),(.555,-.032),(.580,-.064),(.562,-.080),(.50,-.085),(.40,-.090),(.28,-.092),(.16,-.084),(.05,-.072),(-.08,-.066)];ARN=[(u*.97,v*.93) for u,v in AVN]
AVO,ARO=(1.655,.170,-.100),(1.000,.135,-.085);AVU,ARU=(-.40,.76,-.40),(-.62,.64,-.36)
for y in deux:
    f=lambda q:(q[0],y*q[1],q[2]);lame(f(AVO),f(AVU),(1,0,.12),AVN,.031,.055,.40,.050);lame(f(ARO),f(ARU),(1,0,.12),ARN,.028,.050,.40,.050)
# ---------- tête : petite, triangulaire vue de dessus, museau court
L=.262*2.2;t=Tete(s,(3.15,0,.140),L,.07,.24,(.05,-.060))
X_=[.0,.10,.20,.30,.40,.50,.60,.70,.80,.90,.955,.985];TO=[.215,.262,.280,.276,.254,.220,.182,.150,.122,.090,.062,.034];WI=[.196,.212,.212,.202,.184,.160,.136,.116,.100,.080,.061,.043];LI=[-.030,-.020,-.012,-.006,.0,.003,.004,.003,.0,-.004,-.008,-.011]
t.machoires(X_,TO,WI,LI,[(-.02,-.045,-.130,.185),(.10,-.036,-.130,.192),(.22,-.028,-.120,.182),(.36,-.018,-.105,.158),(.50,-.012,-.092,.130),(.65,-.010,-.080,.105),(.80,-.014,-.074,.086),(.90,-.022,-.070,.068),(.955,-.030,-.062,.048)])
for y in deux:
    t.ch([(-.02,y*.130,.03,.075),(.10,y*.150,.05,.070),(.24,y*.148,.045,.055),(.36,y*.140,.040,.040)],k=.07);t.ch([(-.04,y*.075,.165,.050),(.10,y*.082,.205,.050),(.24,y*.092,.215,.046),(.38,y*.104,.206,.032),(.52,y*.090,.180,.022),(.64,y*.066,.146,.018)],k=.08)      # joue, muscles des tempes, arcade
naseaux(t,.632,.126,.011)                                      # narine, juste devant l'oeil
t.oeil(.462,.146,.142,.066)
t.dents(list(np.linspace(.965,.44,17)),list(np.linspace(.940,.44,16)),.052,.0100,5)
s.chain([(*t.w(.34,0,-.085),.075*L,1.7),(*t.w(.12,0,-.075),.105*L,1.6),(*t.w(-.10,0,-.045),.120*L,1.2)],k=.10*L)
# ---------- os
iv=lambda x,z:tuple(LO.inv((x,0,z))[0])
for q in(('bassin',(1.35,0,0),(.92,0,0),'',.24),('torse',(1.35,0,0),(1.72,0,0),'bassin',.24),('queue1',(.80,0,0),(.42,0,0),'bassin',.10),('queue2',(.42,0,0),(.03,0,0),'queue1',.05),('cou1',(1.82,0,.02),(2.15,0,.033),'torse',.10),('cou2',(2.15,0,.033),iv(2.5,.073),'cou1',.08),('cou3',iv(2.5,.073),iv(2.88,.15),'cou2',.075)):s.os(*q)
s.os('tete',tuple(t.w(.0,0,.09)),tuple(t.w(.95,0,.03)),'cou3',.090);s.os('machoire',tuple(t.w(.05,0,-.060)),tuple(t.w(.92,0,-.045,True)),'tete',.045);s.os('mandibule',tuple(t.w(.14,.14,-.065,True)),tuple(t.w(.85,.065,-.040,True)),'machoire',.050,True);s.os('joue',tuple(t.w(.12,.14,.08)),tuple(t.w(.92,.055,.030)),'tete',.050,True)
for n,o,u_,l,pa in(('avant',AVO,AVU,.58,'torse'),('arriere',ARO,ARU,.56,'bassin')):d=A(*u_)/np.linalg.norm(A(*u_));o=A(*o);s.os(n,tuple(o-d*.02),tuple(o+d*l*.45),pa,.080,True);s.os(n+'2',tuple(o+d*l*.45),tuple(o+d*l),n,.070,True)
SOM,MOY,CLA,TAC=A(.018,.021,.014),A(.078,.076,.042),A(.580,.500,.340),A(.012,.012,.009)
def peau_p(V,N,mat):
    n_=len(V);W=LO(V);x,y,z=W.T;gu=mat[:,0];pe=1-gu;n=lambda q,oc=3,gr=1:fbm(W*q,oc,gr);lx,ly,lz=t.loc(V);te=ss(-.02,.10,lx);cx=[q[0] for q in cou];cz=[q[1] for q in cou];cr=[q[2] for q in cou];k=ss(1.85,2.0,x)
    ht=np.interp(x,BX,BT)*(1-k)+k*(np.interp(x,cx,cz)+np.interp(x,cx,cr));hb=np.interp(x,BX,BB)*(1-k)+k*(np.interp(x,cx,cz)-np.interp(x,cx,cr));h=(z-hb)/(ht-hb);h=h*(1-te)+te*(lz+.10)/(np.interp(lx,X_,TO)+.10);h=np.clip(h,0,1.4)
    bw=np.interp(x,BX,BW);nag=np.clip(ss(1.06,1.40,np.abs(y)/bw)*(x<1.86)*(x>.3),0,1)*(1-te);f1,f2,f3=n(2.6,4,1),n(9,4,5),n(30,3,3)
    hh=.62*h+.38*(.5+.5*N[:,2])+.26*(f1-.5)+.12*(f2-.5);nm=ss(.0,.9,nag+.5*(f2-.5));hh=hh*(1-nm)+nm*(.62+.34*N[:,2]+.14*(f2-.5))
    col=mel(np.broadcast_to(CLA,(n_,3)),MOY,ss(.32,.58,hh));col=mel(col,SOM,ss(.55,.95,hh));ta=ss(.57,.63,n(6.5,4,21)+.06*(h-.5));col=mel(col,TAC,ta*ss(.30,.60,hh)*.80);col=mel(col,MOY*2.0,ss(.60,.68,n(11,3,33))*ss(.45,.75,hh)*.50)      # dos sombre, tacheté
    col=mel(col,MOY*.8,ss(.62,.69,n(12,3,41))*ss(.42,.22,hh)*.65);cs=ss(.67,.71,fbm(W*A(6,28,28),3,60))*ss(.35,.6,hh);col=mel(col,CLA*.6,cs*.14)
    ex,ey,ez,er=t.ye;col=mel(col,TAC,te*np.exp(-(np.hypot((lx-ex)/1.35,lz-ez)/(er*1.15))**4)*.50*pe);col=mel(col,TAC,te*np.exp(-(np.sqrt((lx-t.nar[0])**2+(np.abs(ly)-t.nar[1])**2+(lz-t.nar[2])**2)/t.nar[3])**4)*pe)
    col=col*(.70+.40*f2+.22*f3)[:,None];lv=mel(np.broadcast_to(A(.40,.17,.15),(n_,3)),(.12,.03,.03),ss(.40,.18,lx));col=mel(col,lv*(.8+.4*f2)[:,None],ss(.3,.7,gu))
    pc=pli((x+.02*f1)/.034,.16)*ss(.45,.10,h)*k*(1-te);pb=pli((x+.03*f1)/.060,.16)*ss(.22,.02,h)*(1-k)*(1-nag)*ss(.6,.9,x);co=pli((x+.05*(h-.5)+.02*f1)/.085,.22)*ss(1.0,1.1,x)*ss(1.6,1.5,x)*ss(.12,.3,h)*ss(.85,.6,h)*(1-nag)      # plis du cou et du ventre, côtes à peine devinées
    dep=.0022*(f2-.5)+.0009*(f3-.5)-.0013*pc-.0016*pb-.0016*co;return col*(1-.10*(pc+pb))[:,None],(dep*pe).astype(np.float32),(.26+.25*nag)*pe,np.ones(n_)
finit(s,'plesiosaurus',peau_p,1.6,OUT,H>.0062,lambda c:c[:,0]>3.05,tris=24000,rough=.52,relief=.0018,grain=(60.,130.),ombre=.20,iris=(.20,.13,.045),pupille=(1.12,1.12),dents=(.62,.55,.42),teteuv=2.6,cb=A(-.10,0,0),post=LO)
