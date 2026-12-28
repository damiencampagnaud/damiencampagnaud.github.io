# Mammuthus primigenius, 3,2 m au garrot. Silhouette, membres et tête relevés sur le squelette du Taïmyr (Sibérie) dessiné par Asier Larramendi (2016, « M. primigenius », Commons, CC BY 3.0), agrandi de 2,67 à 3,2 m ; défenses plus recourbées, comme sur le mammouth congelé de la Berezovka (Commons).
# Petites oreilles, queue courte, deux doigts au bout de la trompe, longs poils du ventre : connus par les corps congelés. Supposés : couleurs exactes, longueur des mèches, touffe du crâne.
import sys,os
OUTILS,OUT,H=sys.argv[-3],sys.argv[-2],float(sys.argv[-1]);sys.path[:0]=[os.path.dirname(os.path.abspath(__file__)),OUTILS]
from elephants import *
from mammifere import fourrure
deux=(1,-1);s=Bete(-.25,5.95,1.12,-.06,3.55,H,1.7);R0=np.random.default_rng(5);al=lambda a,b:float(R0.uniform(a,b))
corps=[(.42,2.28,1.85,.20),(.55,2.48,1.62,.38),(.72,2.62,1.42,.55),(.90,2.72,1.26,.66),(1.12,2.82,1.12,.74),(1.35,2.89,1.04,.80),(1.60,2.93,1.02,.82),(1.85,2.97,1.12,.81),(2.10,3.02,1.22,.76),(2.35,3.07,1.32,.67),(2.65,3.12,1.42,.57),(2.92,3.16,1.55,.49),(3.15,3.14,1.78,.42),(3.40,3.13,2.02,.38),(3.65,3.15,2.20,.34)]
s.chain([tb(*q) for q in corps],k=.09,n=6);TOP=lambda x:np.interp(x,[q[0] for q in corps]+[4.02],[q[1] for q in corps]+[3.26])
for y in deux:
    s.chain([(2.84,y*.24,2.98,.11),(2.90,y*.38,2.68,.18),(2.98,y*.46,2.32,.235),(2.95,y*.46,1.94,.26)],k=.13);s.ell((1.02,y*.42,2.56),(.20,.15,.13),k=.11);s.chain([(.80,y*.35,2.40,.27),(.72,y*.41,1.96,.32),(.82,y*.41,1.54,.28)],k=.13);s.ell((.55,y*.20,2.06),(.14,.17,.28),k=.09)      # épaule, hanche, cuisse
    s.chain([(2.95,y*.22,2.72,.22),(3.30,y*.19,2.66,.23),(3.60,y*.19,2.66,.23)],k=.10);s.chain([(3.0,y*.18,2.02,.20),(3.30,y*.14,2.14,.17),(3.55,y*.14,2.26,.14)],k=.09)      # cou
RA,RP=(.36,.30,.225,.205,.172,.160),(.38,.33,.235,.205,.178,.168)
AVG,AVD=((2.98,.37,2.18),(2.93,.46,1.26),(3.08,.46,.52)),((2.95,-.37,2.18),(2.78,-.46,1.28),(2.60,-.46,.52));ARG,ARD=((.80,.33,2.25),(1.04,.42,1.18),(1.02,.42,.48)),((.78,-.33,2.25),(.78,-.42,1.18),(.46,-.42,.48))
for P,R in((AVG,RA),(AVD,RA),(ARG,RP),(ARD,RP)):membre(s,P,R,.10,.6)
for P,r,av in((AVG,.236,1),(AVD,.236,1),(ARG,.218,0),(ARD,.218,0)):pied(s,P[2][0],P[2][1],r,av,.52,.90)
s.chain([(.46,0,2.36,.11),(.31,.01,2.24,.090),(.20,.02,2.04,.068),(.14,.03,1.80,.058),(.12,.035,1.58,.060),(.11,.04,1.40,.050)],k=.035,n=5)
# ---------- tête : celle du Colomb, face plus verticale
OX,OZ=3.78,2.60;t=Tete(s,(OX,0,OZ),1.,0,0,(0,0))
def M(x,z):a,b=x-4.60,z-3.42;return 4.19+a*.84+(.30*b if b<0 else 0.),2.62+b*(.93 if b>0 else 1.06)
tete_m(s,M,.93);[s.chain([(3.70,y*.30,2.36,.13),(3.90,y*.31,2.32,.115),(4.08,y*.27,2.24,.10)],k=.07) for y in deux];s.chain([(3.88,0,2.08,.120),(3.99,0,1.96,.080),(4.03,0,1.84,.046),(4.02,0,1.78,.026)],k=.055)      # lèvre du bas
D=Defenses(s,[(4.10,.285,1.90,.090),(4.20,.335,1.66,.092),(4.35,.43,1.46,.091),(4.56,.56,1.33,.088),(4.81,.69,1.28,.084),(5.08,.78,1.34,.079),(5.32,.79,1.50,.071),(5.51,.71,1.72,.061),(5.62,.55,1.95,.049),(5.61,.38,2.15,.034),(5.53,.25,2.28,.011)])
for y in deux:s.chain([(3.80,y*.35,2.16,.016),(3.90,y*.31,2.12,.022),(4.00,y*.24,2.07,.025),(4.09,y*.12,2.02,.022)],col=GUEULE,k=.016,n=5,cut=True)      # fente de la bouche
TR=[(4.19,2.42,.262,1.10),(4.27,2.15,.236,1.08),(4.35,1.86,.202,1.04),(4.39,1.55,.170,1.),(4.40,1.25,.145,1.),(4.38,.96,.123,1.),(4.33,.70,.106,1.),(4.24,.49,.094,1.),(4.11,.375,.084,1.),(3.98,.385,.074,1.)]
trompe(s,TR,.06)
ye=dehors(s,4.19,2.62);t.oeil(4.19-OX,ye+.014,2.62-OZ,.051)
yo=dehors(s,3.72,2.80);ORE={c:oreille_e(s,t,(3.74-OX,yo+.01,2.84-OZ),y,.56) for y,c in((1,'_G'),(-1,'_D'))}
# ---------- os (mêmes noms que l'ancien modèle pour le jeu)
for q in(('bassin',(.60,0,2.10),(1.55,0,2.10),'',.75),('torse',(1.55,0,2.10),(2.85,0,2.40),'bassin',.80),('cou',(3.05,0,2.60),(3.55,0,2.70),'torse',.50),('tete',(3.78,0,2.72),(4.20,0,2.50),'cou',.44),('trompe1',(4.26,0,2.20),(4.39,0,1.58),'tete',.20),('trompe2',(4.39,0,1.58),(4.40,0,1.12),'trompe1',.155),('trompe3',(4.40,0,1.12),(4.31,0,.64),'trompe2',.125),('trompe4',(4.31,0,.64),(4.02,0,.38),'trompe3',.105),('queue1',(.42,0,2.32),(.18,.02,1.95),'bassin',.11),('queue2',(.18,.02,1.95),(.11,.04,1.30),'queue1',.11)):s.os(*q)
s.os('machoire',(3.76,0,2.35),(4.00,0,1.95),'tete',.16);D.os(s)
for y,c in((1,'_G'),(-1,'_D')):
    s.os('oreille'+c,tuple(ORE[c][0]),tuple(ORE[c][1]),'tete',.09)
    for n,P,pa,r in((('epaule','avantbras','main'),AVG if y>0 else AVD,'torse',(.34,.23,.21)),(('cuisse','jambe','pied'),ARG if y>0 else ARD,'bassin',(.37,.23,.21))):a,b,z=P;s.os(n[0]+c,a,b,pa,r[0]);s.os(n[1]+c,b,(z[0],z[1],.38),n[0]+c,r[1]);s.os(n[2]+c,(z[0]+.03,z[1],.28),(z[0]+.11,z[1],.06),n[1]+c,r[2])
# ---------- longues mèches : flancs, ventre, gorge, haut des pattes, crâne, queue
F=[]
for y in deux:
    for z0,n,a,b,l0,l1,r in((2.05,24,.62,2.85,.40,.55,.048),(1.72,30,.55,3.02,.44,.58,.047),(1.42,36,.62,3.00,.56,.72,.045)):      # trois rangs de tuiles sur le flanc
        for i in range(n):x=a+(b-a)*(i+al(.1,.9))/n;z=z0+al(-.09,.09);F.append(((x,y*(dehors(s,x,z)-.045),z),(al(-.22,-.04),y*al(.02,.12),-1),al(l0,l1),r*al(.75,1.2)))
    for i in range(44):x=al(.95,2.80);F.append(((x,y*al(.05,.55),float(np.interp(x,[q[0] for q in corps],[q[2] for q in corps]))+.10),(al(-.15,.05),y*.04,-1),al(.46,.64),al(.036,.050)))      # ventre
    for i in range(26):x=3.02+.78*(i+al(.1,.9))/26;z=float(np.interp(x,(3.0,3.4,3.8),(2.05,2.22,2.30)));F.append(((x,y*(dehors(s,x,z)-.04)*al(.55,1.),z),(al(-.22,.0),y*.05,-1),al(.34,.50),al(.030,.042)))      # gorge et joue
    for i in range(14):a=al(-1.9,1.2);F.append(((3.98+.10*math.cos(a),y*al(.02,.13),3.17+al(-.02,.03)),(al(-.55,.55),y*al(.30,.7),-1),al(.26,.42),al(.030,.042)))      # touffe du crâne
for (P,ra) in((AVG,.205),(AVD,.205),(ARG,.215),(ARD,.215)):
    for z,l,n in((1.12,.40,15),(.82,.36,15),(.54,.30,16)):
        q=(z-P[2][2])/(P[1][2]-P[2][2]);cx,cy=[P[2][k]+(P[1][k]-P[2][k])*max(q,0) for k in(0,1)]
        for i in range(n):a=2*math.pi*(i+al(.1,.9))/n;r=ra*(.92+.12*max(q,0));F.append(((cx+r*.86*math.cos(a),cy+r*.86*math.sin(a),z+al(-.05,.05)),(.16*math.cos(a)-.04,.16*math.sin(a),-1),l*al(.85,1.1),al(.030,.042)))
for i in range(9):a=2*math.pi*i/9;F.append(((.115+.035*math.cos(a),.04+.035*math.sin(a),al(1.45,1.75)),(.08*math.cos(a),.08*math.sin(a),-1),al(.35,.55),.026))
franges(s,F,.95);s.chain([(-.6,0,-40,40),(6.4,0,-40,40)],k=.01,n=2,cut=True)                      # sol plat
BAS,ARR,AV=(-.16,0,-1),(-1,0,-.12),(.25,0,-1);nuq=lambda x,z:np.clip(np.maximum(ss(TOP(x)-.30,TOP(x)-.08,z)*(x<4.05)*ss(.55,.95,x),0),0,1)
visage=lambda V:ss(4.02,4.16,V[:,0])*ss(1.2,1.5,V[:,2])
nu_=lambda V:np.maximum(ss(.23,.13,V[:,2])*(V[:,0]<3.7),ss(3.95,4.10,V[:,0])*ss(.90,.55,V[:,2])*.55)      # pieds, bout de la trompe : poil ras
tusk=lambda V:D.ou(V)[1]
def amp(P):
    e=np.linalg.norm(tusk(P),axis=1);return (.024*(1-.62*visage(P))*(1-nu_(P))*np.where((P[:,0]>3.95)&(P[:,2]<2.0),.45,1.)*ss(.10,.17,e)*ss(.09,.16,np.hypot(P[:,0]-4.19,P[:,2]-2.62))).astype(np.float32)
fourrure(s,[(BAS,lambda P:1-.9*nuq(P[:,0],P[:,2])),(ARR,lambda P:.05+.95*nuq(P[:,0],P[:,2]))],amp,.40,.046,.06)
SO,RX,CL,NO,PE=A(.060,.026,.013),A(.165,.070,.028),A(.330,.175,.078),A(.016,.009,.006),A(.110,.078,.058)
def peau(V,N,mat):
    p=reperes_p(s,t,V,N,mat);d=p.d;x,y,z=p.x,p.y,p.z;iv,sa,gu=ss(.35,.65,p.co),ss(.35,.65,p.on),ss(.35,.65,p.gu);nu=(1-iv)*(1-sa)*(1-gu);n=p.n;f0,f1,f2=n(1.2,3,3),n(3.5,4,1),n(11,3,5)
    dt=np.stack([d['trompe%d'%i] for i in(1,2,3,4)]);i=dt.argmin(0);at=(i+np.take_along_axis(np.stack([p.a['trompe%d'%k] for k in(1,2,3,4)]),i[None],0)[0])*.50;tr=ss(1.60,1.30,dt.min(0))*np.where(z<1.5,1.,ss(4.16,4.28,x))*ss(.32,.25,p.ay)*(x>3.9);te=visage(V)*(1-tr)
    ex,ey,ez,er=t.ye;ro=np.hypot(p.lx-ex,(p.lz-ez)*1.1)/er;oe=np.exp(-(ro/2.0)**2)*(p.ay>.2)*(x>3.9);nq=nuq(x,z);court=np.clip(np.maximum(visage(V)*.8,tr),0,1)
    b=brin(V,BAS,21.,11,14.)*(1-nq)+brin(V,ARR,21.,12,14.)*nq;b2=brin(V,BAS,55.,13,18.)*(1-nq)+brin(V,ARR,55.,14,18.)*nq
    # ---- couleurs : brun roux, pointes blondes, dos éclairci, dessous et creux presque noirs
    c=mel(np.broadcast_to(RX,(len(V),3)),SO,ss(.58,.28,b+.4*(b2-.5))*.75);c=mel(c,CL,ss(.48,.86,b+.45*(b2-.5)+.25*(f1-.5))*.60*(1-.6*court));c=mel(c,CL*.9,nq*ss(.35,.7,f1)*.30);c=mel(c,SO,ss(1.15,.55,z)*(x<3.9)*.30);c=mel(c,SO,ss(.0,-.7,N[:,2])*(x<3.9)*.35)
    c=mel(c,SO*1.2,te*ss(.4,.7,f1)*.15);c=mel(c,PE,np.clip(.55*tr*ss(.45,.65,f2+.25*ss(.2,-.8,N[:,0]))+.75*oe+.5*nu_(V)*(z<.3),0,.85));an=pli((at+.010*(f2-.5)+.040*(f1-.5))/.050,.24)*tr*ss(.03,.40,at)*(.55+.45*ss(-.9,.2,N[:,0]));c=mel(c,NO,oe*ss(1.9,1.1,ro)*.45)
    c=c*(.70+.40*b2+.20*f2)[:,None]*(1-.42*an)[:,None];dep=nu*((.012*(b2-.5)+.008*(b-.5))*(1-.70*court)-.0075*an*(.5+f1)+.004*(f2-.5)*court)
    c=c*(1-.38*ss(2.5,1.9,z)*(x<3.7)*ss(.25,.40,z))[:,None];bq=ss(1.75,1.45,z)*(x<.35);c=mel(c,NO,bq*.55)
    m=iv>.02
    if m.any():ci,di=D.ivoire(V,m);c[m]=mel(c[m],ci,iv[m]);dep[m]=np.where(iv[m]>.5,di,dep[m])
    c=mel(c,mel(np.broadcast_to(A(.300,.235,.165),(len(V),3)),A(.170,.125,.085),f2),sa);dep=dep*(1-sa);c=mel(c,A(.075,.034,.030),gu);h=nu*(1-.45*tr)*(1-.6*oe)*(1-.7*nu_(V))
    return c,dep.astype(np.float32),nu*(.10+.25*tr),np.clip(.9*te+.9*tr,0,1),([BAS,ARR],np.stack([h*(1-nq),h*nq],1).astype(np.float32))
finit(s,'mammouth',peau,2.30,OUT,H>.0170,lambda c:(c[:,0]>3.62)&(c[:,2]>1.6),tris=21000,tn=1024,rough=.92,ombre=.30,relief=.0022,grain=(80.,170.),iris=(.300,.140,.045),pupille=(1.,1.),teteuv=1.35,cb=A(-.2,0,0),uvang=1.05,poil=(62.,.55,.006))
if H<=.0170:                                                       # les longs poils, seulement sur la version finale
    from crin import crin
    Z=lambda V:V[:,2];X_=lambda V:V[:,0];iv_=lambda V:np.linalg.norm(tusk(V),axis=1)>.13;tete_=lambda V:ss(3.92,4.02,X_(V))*ss(1.3,1.6,Z(V));corps_=lambda V:(1-tete_(V))*(X_(V)<4.0)*iv_(V)
    pat=lambda V:ss(1.20,1.02,Z(V));ext=lambda V,N:ss(.0,.45,N[:,1]*np.sign(V[:,1])+np.maximum(N[:,2],0))*ss(.22,.34,np.abs(V[:,1])+.3*ss(1.9,2.3,Z(V)))      # face extérieure du corps
    def sens(V,N):
        nq=np.clip(ss(.55,.85,N[:,2]),0,1)[:,None];d=A(-.18,0,-1)*(1-nq)+np.stack([-np.ones(len(V)),np.sign(V[:,1])*.55,-.25*np.ones(len(V))],1)*nq;f=tete_(V)[:,None]*ss(.45,.7,N[:,0])[:,None];return d*(1-f)+A(.35,0,-1)*f+1e-4+.22*(fbm(V*1.6,2,31)-.5)[:,None]*A(1,.4,0)
    def teinte(V,N,r):
        z=V[:,2];k=.16*r[:,0]+.84*brin(V,BAS,3.2,33,5.);c=mel(np.broadcast_to(RX*1.25,(len(V),3)),SO*1.5,ss(.55,.30,k)*.75);c=mel(c,CL,ss(.52,.80,k)*.42+.12*ss(2.5,3.1,z));c=mel(c,SO,ss(1.3,.5,z)*.40);return c*.82,mel(c*1.22,CL,.12+.10*r[:,1])
    crin('mammouth',OUT,2.30,[
        (lambda V,N:corps_(V)*ss(1.15,1.45,Z(V))*(X_(V)>.12)*np.maximum(ext(V,N),(X_(V)<.8)*ss(-.2,-.6,N[:,0])),2900,.46,.115,.066,.16,.012),      # dos, flancs, cou
        (lambda V,N:corps_(V)*ss(.85,1.0,Z(V))*ss(1.62,1.35,Z(V))*(X_(V)>.35)*(X_(V)<3.15)*ext(V,N),1250,.60,.110,.064,.50,.014),      # jupe
        (lambda V,N:corps_(V)*pat(V)*ss(.24,.34,Z(V))*ss(1.25,1.1,Z(V))*(X_(V)<3.5)*(X_(V)>.18),800,.32,.090,.062,.28,.010),      # pattes
        (lambda V,N:(X_(V)>3.05)*(X_(V)<4.02)*ss(2.45,2.25,Z(V))*(Z(V)>1.75)*iv_(V)*(V[:,2]>1.75),320,.44,.090,.054,.45,.012),      # gorge
        (lambda V,N:ss(2.98,3.10,Z(V))*(X_(V)>3.70)*(X_(V)<4.35),210,.32,.085,.044,.35,.030),      # touffe du crâne
        (lambda V,N:(X_(V)<.45)*ss(2.3,2.1,Z(V))*(np.abs(V[:,1])<.16)*(X_(V)<.32),60,.42,.080,.050,.6,.010),
        (lambda V,N:(X_(V)>3.88)*ss(1.05,1.35,Z(V))*ss(3.10,3.0,Z(V))*iv_(V)*(np.hypot(X_(V)-4.19,Z(V)-2.62)>.135),950,.13,.045,.031,.10,.004)],sens,teinte,qual=50)      # face et haut de la trompe, poil court
