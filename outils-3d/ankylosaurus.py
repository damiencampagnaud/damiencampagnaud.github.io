# Ankylosaurus magniventris, 8 m. Silhouette du grand spécimen CMN 8880 (« Ankylosaurus Scale V2 », Slate Weasel, Commons) ; place, taille et forme des plaques : vue de dessus d'Arbour et Mallon 2017 (Commons, CC BY 4.0) ; crâne AMNH 5214 de profil et de dessus (Brown 1908, Matthew, Commons, domaine public) ; massue comparée au moulage du Museum of the Rockies et à Euoplocephalus.
# Deux demi-anneaux sur le cou ; narines basses, tournées sur les côtés ; quatre cornes à l'arrière du crâne ; bec large ; queue raide au bout, comme un manche. 5 doigts devant, 3 derrière (comme ses cousins : ses pieds sont mal connus). Couleurs, petites écailles et étuis des plaques : des choix.
import sys,os
OUTILS,OUT,H=sys.argv[-3],sys.argv[-2],float(sys.argv[-1]);sys.path[:0]=[os.path.dirname(os.path.abspath(__file__)),OUTILS]
from bipede import *
U=1.8;LO=Loupe((7.51,0,1.25),(7.90,0,1.32),2.2,6.95,7.40);s=Bete(-.10,9.14,1.16,-.04,2.36,H,U);deux=(1,-1);PLAQ,CORNE=(0,1,0),(0,0,1)
corps=[(.30,1.365,1.255,.075),(.75,1.375,1.225,.080),(1.24,1.41,1.20,.100),(1.66,1.44,1.165,.135),(2.07,1.51,1.12,.180),(2.48,1.61,1.05,.260),(2.89,1.74,.97,.390),(3.30,1.85,.86,.560),(3.72,1.95,.76,.760),(4.13,2.03,.70,.900),(4.79,2.10,.665,.985),(5.36,2.07,.67,.960),(5.78,2.02,.70,.900),(6.19,1.90,.78,.760),(6.52,1.76,.87,.580),(6.76,1.66,.95,.450)]
cou=[(6.50,1.34,.46),(6.75,1.31,.385),(6.95,1.30,.325),(7.15,1.30,.285),(7.35,1.31,.255),(7.52,1.33,.215)]
s.chain([tb(x,t,b,w) for x,t,b,w in corps],k=.10,n=6);cou_vrai(s,LO,cou,6.3,8.5,7.95,.10,1.16)
q=[]
for x,z,r in cou[1:]:p,e=LO.inv((x,0,z));q.append((p[0],0,p[2],r*e))
Q=axe([(x,0,(t+b)/2,(t-b)/2) for x,t,b,w in corps[:-1]]+q,8)
for y in deux:
    s.chain([(3.95,y*.62,1.62,.26),(3.45,y*.52,1.50,.25),(2.9,y*.28,1.36,.18),(2.2,y*.13,1.28,.10)],k=.16);s.ell((6.62,y*.20,1.08),(.24,.26,.22),k=.16)                      # hanches très larges, muscle de la queue, poitrine
    s.chain([(5.55,y*.80,1.55,.13),(5.95,y*.76,1.38,.20),(6.22,y*.62,1.18,.23)],k=.16)                                                                              # omoplate
# ---------- plaques osseuses : place lue sur la vue de dessus (1184 points = 8 m), posées sur la peau, tournées comme elle
F=8/1184;BX,BT,BB,BW=[np.array(c) for c in zip(*corps)];PL=[]
def pose(x,th):                                                  # angle depuis le dos -> point de la peau, normale, grossissement
    if x<6.72:hw,zc,hh=np.interp(x,BX,BW),np.interp(x,BX,(BT+BB)/2),np.interp(x,BX,(BT-BB)/2)
    else:zc,hh=[float(np.interp(x,[c[0] for c in cou],[c[i] for c in cou])) for i in(1,2)];hw=hh*1.16
    p,g=LO.inv((x,0,zc));d=A(0,hw*math.sin(th),hh*math.cos(th));d/=np.linalg.norm(d);T=np.arange(0,2.4*max(hw,hh)*g,H*.4);v=lit(s.d,(p+d*T[:,None]-s.o)/H);i=np.nonzero((v[:-1]<0)&(v[1:]>=0))[0][-1];c=p+d*T[i]
    e=np.eye(3)*2*H;n=A(*[lit(s.d,((c+e[j]-s.o)/H)[None])[0]-lit(s.d,((c-e[j]-s.o)/H)[None])[0] for j in range(3)]);return c,n/np.linalg.norm(n),g
def plaque(x,th,L,W,h,lacet=0.,pointe=0.):                       # longueur, largeur, hauteur de la carène ; pointe : plaque triangulaire dirigée vers le dehors et l'arrière
    for y in deux:
        c,n,g=pose(x,th);l,w,h_=L*g/2,W*g/2,h*g;c,n=c*A(1,y,1),n*A(1,y,1);u=A(math.cos(lacet),-y*math.sin(lacet),0);u-=n*(u@n);u/=np.linalg.norm(u);v=np.cross(n,u);PL.append((c,u,v,n,l,w,h_))
        s.ell(tuple(c-n*.036*g),(l*1.03,w*1.03,.036*g+h_*.36),PLAQ,.018*g,np.stack([u,v,n],1))
        if pointe:o=n+A(-.55,0,.10);s.chain([(*(c+u*l*.30),h_*.40+.3*w),(*(c+o*pointe*g*.45-u*l*.1),.22*w+.3*h_),(*(c+o*pointe*g-u*l*.35),.010*g)],PLAQ,.020,5)
        s.ell(tuple(c-u*l*.14-n*.03*g),(l*.84,max(w*.20,2*H),.03*g+h_*.78),PLAQ,.040*g,np.stack([u,v,n],1));s.chain([(*(c+u*l*(.84*a-.14)+n*((.03*g+h_*.78)*math.sqrt(1-a*a)-.03*g-.9*H)),1.15*H) for a in(-.9,-.6,-.25,.1,.45,.75)],PLAQ,.020,3)      # arête assez épaisse pour ne pas se trouer                         # carène, plus haute vers l'arrière
def rang(L,h):
    for px,py,lo,la,*o in L:
        x=(1197-px)*F;y=(196-py)*F;hw=np.interp(x,BX,BW) if x<6.72 else np.interp(x,[c[0] for c in cou],[c[2]*1.16 for c in cou]);th=math.asin(min(.97,y/hw));plaque(x,th,lo*F,la*F,h*min(1,la/40)+.012,*o)
def anneau(xc,l,ep,zb):                                          # demi-anneau du cou : bande osseuse épaisse, calculée à sa vraie taille
    i0,i1=np.searchsorted(s.ax[0],(6.3,7.95));X=[a.ravel() for a in np.meshgrid(s.ax[0][i0:i1],s.ax[1],s.ax[2],indexing='ij')];q=LO(np.stack(X,1).astype(np.float32));xs,zs,rs=zip(*cou);zc,r=np.interp(q[:,0],xs,zs),np.interp(q[:,0],xs,rs)
    g=1+(LO.k-1)*ss(LO.xa,LO.xb,X[0]);d0=(np.hypot(q[:,1]/1.16,q[:,2]-zc)-r)*1.08;xx=q[:,0]-xc+.30*(q[:,2]-zc-.25);d=np.maximum(np.maximum(d0-ep,-d0-.05),np.maximum(np.abs(xx)-l/2,zb-(q[:,2]-zc)))*g
    s.mix((slice(i0,i1),slice(None),slice(None)),d.astype(np.float32).reshape(i1-i0,len(s.ax[1]),len(s.ax[2])),.022,PLAQ)
anneau(7.06,.20,.020,-.08);anneau(6.70,.26,.030,-.10)
for x,L,W,h,T_ in((7.06,.26,.19,.085,(.40,1.05,1.62)),(6.70,.31,.25,.110,(.38,1.00,1.60))):
    for i,th in enumerate(T_):plaque(x-.03*i,th,L,W,h,.12*i,.10 if i==2 else 0.)
rang([(285,160,72,52,.25),(361,148,64,54,.2),(440,150,56,42,.1),(517,156,54,40),(584,161,32,28),(639,164,33,30),(689,170,31,28),(742,179,30,27),(799,185,22,15),(847,187,19,13),(884,189,17,11),(920,189,17,11),(955,190,16,10),(990,190,13,9)],.085)
rang([(300,122,34,30,.2),(400,112,36,30,.1),(445,103,42,34),(519,101,46,33),(578,106,32,32),(640,116,29,29)],.075)
rang([(283,90,62,52,.45,.07),(360,66,72,46,.25,.08),(441,56,56,40,.1,.08),(514,57,56,38,0,.09),(575,60,46,42,-.1,.14),(641,80,45,42,-.15,.15),(703,108,46,42,-.2,.16),(753,133,38,38,-.2,.14),(796,151,30,31,-.2,.115),(841,162,27,28,-.2,.10),(883,168,25,25,-.2,.085),(920,176,18,15,0,.045),(955,180,17,14,0,.035)],.085)
for px,th in((300,1.62),(373,1.66),(450,1.68),(524,1.66)):plaque((1197-px)*F,th,.36,.21,.07,.1,.05)                                                                      # bas des flancs
ARG,ARD=((3.86,.60,1.36),(4.22,.72,.80),(4.02,.62,.30)),((3.86,-.60,1.36),(3.88,-.73,.78),(3.52,-.62,.32))
AVG,AVD=((6.12,.60,1.16),(5.86,.80,.74),(5.88,.66,.28)),((6.12,-.60,1.16),(6.04,-.80,.74),(6.26,-.66,.28))
RP,RA=(.42,.36,.225,.200,.165,.160),(.27,.245,.180,.170,.142,.138)
for P,R in((ARG,RP),(ARD,RP),(AVG,RA),(AVD,RA)):s.membre(P,R)
def pied_(c,cap,r,D):                                            # pied court et large : coussin, doigts, sabots épais et arrondis
    x,y,_=c;sg=np.sign(y);s.chain([(x,y,.27,r*.88),(x+.02,y,.17,r*.95),(x+.05*math.cos(cap),y,.11,r*1.0)],k=.04,n=4);s.ell((x+.02,y,.075),(r*1.08,r*1.05,.090),k=.04)
    for a,e in D:
        a=cap+sg*math.radians(a);d=A(math.cos(a),math.sin(a),0);p=lambda v,z,q:(x+.02+d[0]*r*v,y+d[1]*r*v,z,q);s.chain([p(.55,.120,r*.40),p(1.00,.105,r*.36),p(1.00+.22*e,.085,r*.31)],k=.028,n=4);s.chain([p(1.00+.16*e,.078,r*.36),p(1.00+.55*e,.058,r*.33),p(1.00+.90*e,.036,r*.20)],CORNE,.010,4)
A5=((-60,.55),(-31,.78),(0,.85),(31,.78),(60,.55));A3=((-34,.80),(0,.92),(34,.80));pied_(ARG[2],.05,.185,A3);pied_(ARD[2],-.05,.185,A3);pied_(AVG[2],.25,.160,A5);pied_(AVD[2],-.25,.160,A5)
# ---------- massue : deux gros os sur les côtés, deux petits au bout, un sillon entre eux
for y in deux:
    s.ell((.40,y*.150,1.320),(.330,.175,.145),PLAQ,.040);s.ell((.46,y*.270,1.305),(.215,.105,.095),PLAQ,.050);s.ell((.30,y*.235,1.310),(.200,.100,.105),PLAQ,.050);s.ell((.085,y*.062,1.315),(.110,.085,.100),PLAQ,.020)
    s.chain([(.62,y*.335,1.32,.030),(.44,y*.372,1.31,.036),(.22,y*.318,1.31,.030)],PLAQ,.045,5)
s.chain([(-.04,0,1.455,.022),(.10,0,1.440,.026),(.35,0,1.485,.040),(.60,0,1.462,.020)],PLAQ,.030,5,cut=True);s.chain([(.165,y*.0,1.44,.02),(.17,.08,1.43,.018),(.19,.16,1.42,.012)],PLAQ,.025,4,cut=True);s.chain([(.165,0,1.44,.02),(.17,-.08,1.43,.018),(.19,-.16,1.42,.012)],PLAQ,.025,4,cut=True);s.chain([(.60,0,1.31,.085),(.75,0,1.30,.080)],k=.03)
# ---------- crâne (1 = du bout du bec à l'articulation de la mâchoire), large et plat dessus
t=Tete(s,(7.90,0,1.32),1.10,.20,.16,(.04,-.08));L=t.L
X=(.0,.12,.25,.44,.60,.73,.82,.89,.945,.985);TO=(.475,.470,.478,.490,.455,.395,.325,.250,.180,.105);WI=(.47,.465,.445,.405,.360,.320,.288,.255,.215,.165);LI=(-.010,.010,.024,.024,.010,-.012,-.030,-.044,-.052,-.056)
t.machoires(X,TO,WI,LI,[(-.02,-.060,-.235,.380),(.12,-.030,-.255,.395),(.30,-.012,-.245,.365),(.48,-.012,-.222,.315),(.64,-.030,-.196,.262),(.78,-.052,-.176,.208),(.87,-.066,-.156,.165),(.915,-.074,-.142,.130),(.948,-.080,-.128,.098)])
for y in deux:
    t.ch([(.98,y*.12,.10,.060),(.86,y*.205,.22,.080),(.70,y*.270,.33,.085),(.50,y*.330,.40,.085),(.30,y*.395,.40,.085),(.12,y*.430,.385,.090),(-.04,y*.440,.370,.100)],k=.06)                                    # bord du toit du crâne
    t.ch([(.27,y*.430,.345,.034),(.17,y*.462,.355,.036),(.06,y*.470,.335,.038)],k=.035)                                                                                   # arcade
    t.ch([(.02,y*.40,.36,.150),(-.14,y*.500,.385,.115),(-.27,y*.600,.415,.075),(-.37,y*.680,.440,.034),(-.41,y*.712,.450,.010)],PLAQ,.030,6)                                 # corne du haut
    [t.ch([(a+.10,y*.420,.12,.085),(a+.02,y*.505,.0,.075),(b+.03,y*.590,-.13,.050),(-.075,y*.660,-.225,.022),(-.085,y*.680,-.252,.008)],PLAQ,.045,6) for a,b in((.075,.03),(-.02,-.05),(-.11,-.12))]                               # corne du bas
    t.ch([(.10,y*.42,.02,.09),(.28,y*.39,.0,.075),(.46,y*.35,-.01,.055)],k=.05)                                                                                          # joue
    t.ch([(.715,y*.330,.120,.028),(.760,y*.305,.095,.046),(.800,y*.280,.070,.034)],k=.018,cut=True)                                                                         # narine basse, sur le côté
    t.ch([(.880,y*.262,-.050,.024,.8),(.945,y*.205,-.060,.026,.8),(.985,y*.115,-.066,.026,.8),(.997,0,-.068,.026)],CORNE,.018);t.ch([(.840,y*.185,-.094,.030),(.900,y*.140,-.100,.030),(.935,y*.076,-.104,.030),(.944,0,-.106,.030)],CORNE,.018,bas=True)      # bec large
t.ch([(-.02,-.36,.42,.085),(-.07,-.18,.445,.080),(-.08,0,.450,.078),(-.07,.18,.445,.080),(-.02,.36,.42,.085)],k=.045)                                                            # bord arrière du crâne
for y in deux:t.ch([(x,y*t.lw(x)*.84,t.lz(x)-.022,.031) for x in(.26,.36,.47,.58,.69,.79,.87)],k=.016,bas=True)                                                                    # lèvres du bas, épaisses : la bouche ferme
t.nar=(.762,.270,.092,.050);t.ore=(-.10,.42,.18,.012);t.oeil(.155,.468,.232,.052);t.dents([],[],.02,.008)
s.chain([(*t.w(.40,0,-.14),.085*L,1.9),(*t.w(.14,0,-.10),.145*L,1.8),(*t.w(-.06,0,.00),.19*L,1.5),(*t.w(-.22,0,.08),.22*L,1.35)],k=.09*L)                                     # gorge
def pave(p,g):                                                  # pavés à côtés droits : distance au joint, tirage
    i=np.floor(p).astype(np.int64);d1=np.full(len(p),9.);d2=d1.copy();t1=np.zeros(len(p))
    for x in(-1,0,1):
        for y in(-1,0,1):
            q=i+np.array([x,y]);h=(q[:,0]*73856093^q[:,1]*19349663^g)&0xffffffff;c=np.stack([((h*m&0xffffffff)>>16)/65535 for m in(2654435761,1597334677)],1)*.75+.125;d=np.hypot(*(q+c-p).T);m=d<d1;d2=np.where(m,d1,np.minimum(d2,d));t1=np.where(m,((h*2246822519&0xffffffff)>>16)/65535,t1);d1=np.where(m,d,d1)
    return d2-d1,t1
# ---------- os
for n in(('bassin',(3.70,0,1.40),(4.50,0,1.40),'',.75),('torse',(4.50,0,1.40),(6.25,0,1.36),'bassin',.82),('queue1',(3.30,0,1.36),(2.45,0,1.32),'bassin',.42),('queue2',(2.45,0,1.32),(1.70,0,1.30),'queue1',.24),('manche',(1.70,0,1.30),(.72,0,1.30),'queue2',.15),('massue',(.72,0,1.30),(.0,0,1.31),'manche',.28)):s.os(*n)
iv=lambda x,z:tuple(LO.inv((x,0,z))[0]);s.os('cou1',iv(6.45,1.34),iv(6.88,1.31),'torse',.46);s.os('cou2',iv(6.88,1.31),iv(7.26,1.31),'cou1',.36);s.os('tete',tuple(t.w(-.05,0,.20)),tuple(t.w(.95,0,.10)),'cou2',.40)
s.os('machoire',tuple(t.w(.05,0,-.13)),tuple(t.w(.90,0,-.11,True)),'tete',.150);s.os('mandibule',tuple(t.w(.14,.31,-.065,True)),tuple(t.w(.84,.17,-.075,True)),'machoire',.165,True);s.os('joue',tuple(t.w(.12,.36,.15)),tuple(t.w(.92,.18,.09)),'tete',.165,True);s.os('corne',tuple(t.w(-.02,.46,.10)),tuple(t.w(-.35,.62,.35)),'tete',.22,True)
for g,P,noms,pa,r in(('_G',AVG,('bras','avantbras','main'),'torse',(.29,.20,.17)),('_D',AVD,('bras','avantbras','main'),'torse',(.29,.20,.17)),('_G',ARG,('cuisse','jambe','pied'),'bassin',(.40,.24,.20)),('_D',ARD,('cuisse','jambe','pied'),'bassin',(.40,.24,.20))):
    a,b,c=P;s.os(noms[0]+g,a,b,pa,r[0]);s.os(noms[1]+g,b,(c[0],c[1],.24),noms[0]+g,r[1]);s.os(noms[2]+g,(c[0],c[1],.13),(c[0]+.20,c[1],.05),noms[1]+g,r[2])
C=((.290,.165,.078),(.095,.064,.046),(.050,.036,.028),(.400,.130,.040),(.560,.410,.235));base=peau(s,t,Q,C,dict(c0=.90,c1=.56,ecaille=.013,cou=.060,museau=.05,plis=1.3))
def peau_(V,N,mat):
    gu,pl,co=[np.clip(m,0,1) for m in mat.T];c,dep,e,f=base(V,N,np.stack([gu,0*gu,0*gu],1));lx,ly,lz=t.loc(V);x,y,z=V.T;ay=np.abs(ly);n=lambda q,o=3,g=1:fbm(V*q,o,g);f1,f2=n(7,3,61),n(26,3,62);te=ss(-.20,-.08,lx)*ss(-.5,-.3,lz)*(1-gu)
    cp=(1-pl)*(1-co)*(1-gu);dos=cp*(1-te)*ss(.85,1.25,z+.15*(f1-.5))*ss(7.55,7.15,x);d1,t1=centres(V/.088,23,.75);b1=ss(.55,.20,d1);dep=dep+.020*b1*dos*(.55+.6*t1)*ss(.8,2.4,x);c=c*(1-.55*(1-b1)*dos)[:,None];c=mel(c,A(.480,.330,.180)*(.7+.6*f2)[:,None],b1*dos*(t1>.45)*.55)      # petits os ronds entre les plaques
    dep=dep*(1-.45*LO.w(V)*(1-ss(-.05,.05,lx)))
    # plaques : os clair, bord sombre, carène usée
    r=np.full(len(V),9.);v_=np.zeros(len(V));h_=np.zeros(len(V));i=np.nonzero(pl>.05)[0];W=V[i]
    for a,u,v,m,l,w,h in PL:
        q=W-a;aa,bb,hh=q@u/l,q@v/w,q@m/h;k=np.hypot(np.hypot(aa,bb),np.maximum(np.abs(hh)-.9,0));j=k<r[i];o=i[j];r[o],v_[o],h_[o]=k[j],bb[j],hh[j]
    st=pli((np.arctan2(v_,h_*0+.35)*.5+.5*f1)/.11,.20);kp=mel(np.broadcast_to(A(.560,.360,.165),(len(V),3)),A(.095,.060,.040),ss(.74,1.06,r+.45*(f1-.5)));kp=mel(kp,A(.800,.660,.430),ss(.22,.70,h_)*ss(.34,.08,np.abs(v_)));cr=(lx>-.60)*(r>1.3)*(x>7.3);kp=mel(kp,A(.420,.260,.130),cr*1.);an_=(r>1.25)*(x>5)*(x<7.5)*(cr<.5);kp=mel(kp,A(.270,.165,.090),an_*1.)
    ma=ss(.86,.80,x);kp=mel(kp,mel(np.broadcast_to(A(.420,.275,.145),(len(V),3)),A(.110,.070,.045),ss(.40,.62,f1+.4*(f2-.5))),ma)
    ma=ss(.86,.80,x);dep=dep*(1-pl)+pl*(.008*(f2-.5)-.0060*st*(r<1.3)-.008*ss(.42,.30,n(19,2,74))-.012*ss(.40,.30,n(13,3,71))-ma*(.022*ss(.46,.34,n(9,3,72))-.018*(n(5,3,73)-.5)));c=c*(1-pl[:,None])+(kp*(.66+.65*f2)[:,None])*pl[:,None]
    # crâne pavé de plaques
    an_=np.arctan2(ly,.30*np.ones(len(V)))*.42;dj,tj=pave(np.stack([lx-.55*np.maximum(.45-lz,0)*(lx>.6),an_+.5*np.sign(ly)*np.maximum(.36-lz,0)*(ay>.25)],1)/.150,29);bj=ss(.02,.17,dj);k=te*ss(-.03,.05,lz)*(1-co)*(1-ss(.10,.05,np.hypot(lx-.150,(lz-.236)*1.1)))*(1-.85*pl);dep=dep+.038*bj*k;ct=mel(np.broadcast_to(A(.500,.280,.120),(len(V),3)),A(.290,.140,.062),tj)*(.62+.75*f2)[:,None];c=mel(c,ct,k*.88);c=c*(1-.66*(1-bj)*k)[:,None]
    ks=mel(np.broadcast_to(A(.070,.052,.038),(len(V),3)),A(.028,.022,.018),f1);dep=dep*(1-co)+co*.004*(f2-.5);c=c*(1-co[:,None])+(ks*(.65+.7*f2)[:,None])*co[:,None];c=mel(c,(.016,.012,.010),np.exp(-(np.sqrt((lx-t.nar[0])**2+(ay-t.nar[1]+.02)**2+(lz-t.nar[2])**2)/t.nar[3])**4)*.95)
    return c,dep,e*(1-.75*pl)*(1-.85*co)*(1-.6*k),f*(1-pl)
finit(s,'ankylosaurus',peau_,3.95,OUT,H>.0190,lambda c:t.loc(c)[0]>-.10,tris=36000,rough=.78,ombre=.62,relief=.0060,grain=(85.,150.),iris=(.42,.22,.06),pupille=(1.1,.85),teteuv=1.9,cb=A(-.06,0,0),post=LO)
