# Stegosaurus stenops, 9 m (limite haute de la fiche). Squelette « Sophie » de Londres (Maidment et al. 2015, PLOS ONE, Commons) ; contours : « Stegosaurus stenops Life Reconstruction » (Commons), mesurés puis comparés au squelette ; crâne : moulage du musée de l'Utah.
# 19 plaques en deux rangs décalés, les plus grandes sur les hanches ; quatre piquants vers l'arrière et le côté ; petits os sous la gorge ; bec sans dents à l'avant ; 5 doigts devant (2 sabots), 3 derrière. Kératine des plaques, couleurs et peau : des choix.
import sys,os
OUTILS,OUT,H=sys.argv[-3],sys.argv[-2],float(sys.argv[-1]);sys.path[:0]=[os.path.dirname(os.path.abspath(__file__)),OUTILS]
from bipede import *
U=2.0;LO=Loupe((8.33,0,2.10),(8.79,0,2.32),2.4,7.85,8.50);s=Bete(-.52,10.42,1.02,-.04,4.36,H,U);deux=(1,-1);PLAQ,CORNE=(0,1,0),(0,0,1)
corps=[(.0,1.36,1.24,.055),(.20,1.60,1.36,.085),(.42,1.84,1.54,.110),(.68,2.05,1.73,.140),(1.14,2.31,1.90,.185),(1.74,2.51,1.94,.245),(2.5,2.69,1.90,.320),(3.26,2.82,1.80,.400),(3.71,2.88,1.68,.470),(4.10,2.92,1.50,.560),(4.60,2.95,1.22,.670),(5.22,2.94,.96,.730),(5.83,2.87,.90,.710),(6.28,2.75,.96,.640),(6.70,2.55,1.15,.530),(7.00,2.36,1.36,.400)]
cou=[(6.80,1.90,.42),(7.04,1.88,.40),(7.25,1.87,.355),(7.55,1.86,.300),(7.85,1.92,.255),(8.12,2.02,.222),(8.32,2.09,.195),(8.55,2.08,.160)]
s.chain([tb(x,t,b,w) for x,t,b,w in corps],k=.10,n=6);cou_vrai(s,LO,cou,6.4,9.35,8.86,.08,.78)
q=[]
for x,z,r in cou[1:-1]:p,e=LO.inv((x,0,z));q.append((p[0],0,p[2],r*e))
Q=axe([(x,0,(t+b)/2,(t-b)/2) for x,t,b,w in corps[:-1]]+q,8)
for y in deux:
    s.chain([(6.7,y*.20,2.34,.15),(5.8,y*.26,2.62,.17),(4.9,y*.26,2.70,.18),(3.9,y*.20,2.64,.15),(2.7,y*.14,2.46,.12),(1.6,y*.09,2.28,.08)],k=.14)                      # muscles du dos et de la queue
    s.chain([(5.15,y*.52,2.48,.24),(4.72,y*.54,2.46,.27),(4.30,y*.42,2.38,.23)],k=.18);s.chain([(4.45,y*.36,1.95,.32),(3.70,y*.28,2.10,.25),(2.8,y*.20,2.18,.15)],k=.20)      # hanches larges, muscle de la queue
    s.chain([(6.10,y*.55,2.30,.14),(6.45,y*.52,2.00,.20),(6.68,y*.40,1.68,.22)],k=.16);s.ell((6.78,y*.20,1.50),(.24,.22,.22),k=.16)                              # omoplate, poitrine
ARG,ARD=((4.78,.46,2.10),(5.02,.60,1.28),(4.90,.58,.42)),((4.78,-.46,2.10),(4.78,-.60,1.24),(4.42,-.58,.44))
AVG,AVD=((6.68,.40,1.68),(6.52,.60,1.12),(6.50,.55,.36)),((6.68,-.40,1.68),(6.70,-.60,1.12),(6.96,-.54,.36))
RP,RA=(.50,.45,.270,.245,.205,.205),(.31,.27,.190,.185,.155,.155)
for P,R in((ARG,RP),(ARD,RP),(AVG,RA),(AVD,RA)):s.membre(P,R)
def pied_(c,cap,r,D,h):                                          # pied en colonne : coussin, doigts courts, sabots arrondis (h : quels doigts en ont un)
    x,y,_=c;sg=np.sign(y);s.chain([(x,y,.36,r*.86),(x+.02,y,.20,r*.95),(x+.04*math.cos(cap),y,.13,r*1.02)],k=.05,n=4);s.ell((x+.03,y,.085),(r*1.10,r*1.05,.105),k=.05)
    for i,a in enumerate(D):
        a=cap+sg*math.radians(a);d=A(math.cos(a),math.sin(a),0);p=lambda v,z,q:(x+.03+d[0]*r*v,y+d[1]*r*v,z,q);s.chain([p(.55,.12,r*.42),p(.95,.105,r*.38),p(1.18,.080,r*.32)],k=.035,n=4)
        if i in h:s.ell(p(1.36,.062,0)[:3],(r*.30,r*.33,.062),CORNE,.015)
        else:s.ell(p(1.20,.070,0)[:3],(r*.26,r*.26,.070),k=.03)
pied_(ARG[2],.06,.235,(-38,0,38),(0,1,2));pied_(ARD[2],-.06,.235,(-38,0,38),(0,1,2));pied_(AVG[2],.10,.180,(-58,-26,6,38,68),(0,1));pied_(AVD[2],-.10,.180,(-58,-26,6,38,68),(0,1))
# ---------- plaques : (pointe x, z ; pied x, z ; demi-largeur), rang de droite puis rang de gauche
PD=((.71,2.42,.76,2.10,.13),(1.18,2.90,1.40,2.38,.28),(2.10,3.44,2.70,2.67,.50),(3.72,4.27,4.30,2.86,.58),(5.28,4.05,5.66,2.84,.46),(6.60,3.52,6.52,2.58,.31),(7.08,2.90,6.98,2.30,.22),(7.48,2.44,7.45,2.09,.150),(7.91,2.45,7.90,2.10,.125))
PG=((.45,2.20,.53,1.92,.105),(.91,2.65,1.02,2.24,.20),(1.64,3.18,1.97,2.50,.38),(2.86,3.96,3.36,2.77,.54),(4.62,4.24,4.98,2.89,.54),(6.13,3.84,6.12,2.73,.36),(6.87,3.24,6.79,2.44,.25),(7.26,2.60,7.23,2.18,.175),(7.70,2.42,7.69,2.08,.135),(8.11,2.50,8.10,2.17,.110))
PL=[(q,-1) for q in PD]+[(q,1) for q in PG];HQ=(-.2,0,.16,.36,.58,.76,.90,.97,1.02);HW=(.62,.70,.92,1.,.90,.66,.36,.17,.0)
def plaque(q,P,g):                                               # -> avancée (-1..1), hauteur (0..1), distance au plan ; la plaque penche un peu vers l'extérieur
    ax_,az,bx,bz,w=q;h=az-bz;v=(P[:,2]-bz)/h;p=P[:,0]-bx-(ax_-bx)*np.sign(v)*np.abs(v)**1.35;y0=g*(.055+.16*w+.15*np.clip(v,-.1,1.1)*h);return p/w,v,P[:,1]-y0
for q,g in PL:
    ax_,az,bx,bz,w=q;m=.06;a=LO.inv((min(ax_,bx)-w-m,0,bz-.2))[0];b=LO.inv((max(ax_,bx)+w+m,0,az+m))[0];y1=(.055+.16*w+.15*(az-bz)+.12)*(2.4 if b[0]>8 else 1);lo=A(a[0],min(-.04*g,g*y1),min(a[2],bz-.2));hi=A(b[0],max(-.04*g,g*y1),max(b[2],az+m))
    I=[slice(*np.searchsorted(s.ax[i],(lo[i],hi[i]))) for i in range(3)];G=np.meshgrid(*[s.ax[i][I[i]] for i in range(3)],indexing='ij');P=LO(np.stack([e.ravel() for e in G],1).astype(np.float32));gr=1+(LO.k-1)*ss(LO.xa,LO.xb,G[0].ravel())
    p,v,n_=plaque(q,P,g);den=1+.035*np.sin(P[:,0]*31+q[0]*9)*ss(.45,.8,v)+.025*np.sin(P[:,2]*43+q[1]*5);lar=np.interp(v,HQ,HW)*den;bord=(np.abs(p)-lar)*w;ep=(.020+.030*w)*(1-.55*np.clip(v,0,1))+.035*w*ss(.20,-.05,v);ep=np.maximum(ep*np.sqrt(np.clip(1-(np.abs(p)/np.maximum(lar,.02))**3,.05,1)),.011)
    d=np.maximum(np.maximum((np.abs(n_)-ep)*.95,bord*.62),(v-1.01)*(az-bz)*.8)*gr;s.mix(tuple(I),d.reshape(G[0].shape).astype(np.float32),.018 if w>.2 else .010,PLAQ)
# ---------- quatre piquants
for y in deux:
    for a,b in(((.46,.07,1.70),(.06,.74,2.10)),((.20,.05,1.48),(-.44,.60,1.60))):
        a,b=A(*a)*[1,y,1],A(*b)*[1,y,1];s.chain([(*(a+(b-a)*t-A(0,0,.05*math.sin(math.pi*t))),r) for t,r in((0,.085),(.10,.078),(.35,.060),(.65,.040),(.88,.020),(1.,.008))],CORNE,.022,6);s.chain([(*a,.10),(*(a+(b-a)*.09),.085)],k=.05,n=3)
# ---------- tête : longue, basse, étroite, finie par un bec
t=Tete(s,(8.79,0,2.32),.66*2.4,.40,.30,(.05,-.085))
X=(.0,.10,.20,.30,.45,.58,.72,.85,.92,.965,.988);TO=(.205,.262,.290,.298,.285,.250,.206,.158,.122,.086,.052);WI=(.150,.168,.172,.160,.130,.112,.100,.088,.074,.056,.038);LI=(-.055,-.030,-.008,.0,.0,.0,-.002,-.008,-.016,-.024,-.030)
t.machoires(X,TO,WI,LI,[(-.02,-.055,-.180,.142),(.10,-.034,-.190,.152),(.22,-.018,-.186,.150),(.36,-.014,-.172,.136),(.52,-.016,-.154,.114),(.68,-.018,-.134,.094),(.82,-.024,-.112,.076),(.92,-.036,-.096,.058),(.952,-.046,-.086,.042)])
for y in deux:
    t.ch([(.06,y*.122,.10,.062),(.16,y*.134,.02,.070),(.30,y*.122,.005,.052),(.44,y*.104,.012,.034)],k=.06);t.ch([(.14,y*.108,.235,.032),(.26,y*.122,.264,.034),(.40,y*.116,.258,.034),(.50,y*.096,.238,.024)],k=.04)      # joues, arcade
    t.el((.60,y*.128,.105),(.085,.012,.040),k=.05,cut=True);t.ch([(.850,y*.092,.092,.013),(.880,y*.087,.090,.018),(.908,y*.079,.078,.011)],k=.016,cut=True);t.el((.050,y*.168,.105),(.016,.014,.028),k=.022,cut=True)
t.nar=(.880,.080,.088,.019);t.ore=(.050,.160,.105,.022);t.oeil(.372,.150,.182,.058);t.dents([],[],.02,.008)
s.chain([(*t.w(.30,0,-.120),.090*t.L,1.4),(*t.w(.08,0,-.10),.115*t.L,1.2),(*t.w(-.02,0,-.09),.12*t.L,1.0)],k=.08*t.L)
# ---------- os
for n in(('bassin',(4.35,0,2.20),(5.35,0,2.10),'',.75),('torse',(5.35,0,2.10),(6.75,0,1.92),'bassin',.72),('queue1',(3.95,0,2.25),(3.0,0,2.30),'bassin',.48),('queue2',(3.0,0,2.30),(2.0,0,2.24),'queue1',.34),('queue3',(2.0,0,2.24),(1.05,0,2.06),'queue2',.25),('pics',(1.05,0,2.06),(.05,0,1.35),'queue3',.20)):s.os(*n)
iv=lambda x,z:tuple(LO.inv((x,0,z))[0]);s.os('cou1',iv(7.05,1.88),iv(7.62,1.87),'torse',.36);s.os('cou2',iv(7.62,1.87),iv(8.28,2.08),'cou1',.29);s.os('tete',tuple(t.w(.06,0,.12)),tuple(t.w(.95,0,.06)),'cou2',.205)
s.os('machoire',tuple(t.w(.06,0,-.10)),tuple(t.w(.92,0,-.06,True)),'tete',.100);s.os('mandibule',tuple(t.w(.14,.11,-.09,True)),tuple(t.w(.85,.05,-.06,True)),'machoire',.110,True);s.os('joue',tuple(t.w(.12,.11,.05)),tuple(t.w(.92,.05,.03)),'tete',.100,True)
for g,P,noms,pa,r in(('_G',AVG,('bras','avantbras','main'),'torse',(.30,.19,.18)),('_D',AVD,('bras','avantbras','main'),'torse',(.30,.19,.18)),('_G',ARG,('cuisse','jambe','pied'),'bassin',(.48,.26,.24)),('_D',ARD,('cuisse','jambe','pied'),'bassin',(.48,.26,.24))):
    a,b,c=P;s.os(noms[0]+g,a,b,pa,r[0]);s.os(noms[1]+g,b,(c[0],c[1],.30),noms[0]+g,r[1]);s.os(noms[2]+g,(c[0],c[1],.16),(c[0]+.22,c[1],.07),noms[1]+g,r[2])
C=((.150,.122,.074),(.036,.034,.028),(.016,.015,.013),(.230,.115,.048),(.430,.360,.240));base=peau(s,t,Q,C,dict(c0=.83,c1=.56,ecaille=.013,cou=.052,museau=.12,bande=.62))
def peau_(V,N,mat):
    gu,ca,co=mat.T;co=np.clip(co,0,1);c,dep,e,f=base(V,N,np.stack([gu,0*gu,0*gu],1));W_=LO(V);x,y,z=W_.T;n=lambda q,o=3,g=1:fbm(W_*q,o,g);f1,f2=n(9,3,61),n(26,3,62);lx,ly,lz=t.loc(V)
    p,v=np.zeros(len(V)),np.zeros(len(V));b=np.full(len(V),9.)
    for q,g in PL:pp,vv,nn=plaque(q,W_,g);dd=np.maximum(np.abs(pp)-1.05,0)+np.maximum(np.abs(vv-.45)-.6,0)+np.abs(nn)*2;m=dd<b;b=np.where(m,dd,b);p=np.where(m,pp,p);v=np.where(m,vv,v)
    v=np.clip(v,0,1);la=np.interp(v,HQ,HW)+1e-3;r=np.clip(np.abs(p)/la,0,1);ray=np.sin((p/(.30+la))*13+5*(f1-.5)+2.5*np.sin(v*5));cent=ss(.95,.35,np.hypot(p/1.0,(v-.46)/.56)+.55*(f1-.5))      # sillons montants, comme l'empreinte de kératine d'un cousin (Hesperosaurus)
    k=mel(np.broadcast_to(A(.050,.040,.031),(len(V),3)),A(.330,.110,.035),cent*.88);k=mel(k,A(.500,.250,.085),cent*ss(.52,.72,f1+.2*ss(.3,.8,v))*.70);k=mel(k,A(.022,.019,.016),ss(.72,.98,np.maximum(r,v))*.75);k=k*(.84+.16*ray)[:,None]*(.66+.68*f2)[:,None];k=mel(k,C[0],ss(.12,.0,v)*.6)
    dep=dep*(1-ca)*(1-co)+ca*(.010*(ray*.5)*ss(.02,.2,v)+.012*(f1-.5));c=c*(1-ca[:,None])+k*ca[:,None]
    q=mel(np.broadcast_to(A(.400,.330,.215),(len(V),3)),A(.070,.054,.038),np.where(z>1,ss(.30,.05,np.abs(y))*.8+.25*f2,.72+.3*f1));dep+=co*.006*(f2-.5);c=c*(1-co[:,None])+(q*(.75+.5*f2)[:,None])*co[:,None]
    go=ss(6.95,7.15,x)*ss(.05,.0,lx)*ss(-.10,-.45,N[:,2])*(1-ca);d1,t1=centres(W_/.050,17,.8);bo=ss(.46,.18,d1)*(t1>.30)*go;dep+=.014*bo;c=mel(c,A(.36,.29,.19),bo*.55)                      # petits os de la gorge
    bec=ss(.775,.815,lx+.25*(f2-.5)*.2)*(1-gu);c=mel(c,A(.050,.040,.030)*(.7+.6*f2)[:,None],bec*.92);dep=dep*(1-.8*bec);c=mel(c,(.018,.013,.010),np.exp(-(np.sqrt((lx-t.nar[0])**2+(np.abs(ly)-t.nar[1])**2+(lz-t.nar[2])**2)/t.nar[3])**4)*.95)
    return c,dep,e*(1-.75*ca)*(1-.8*co)*(1-.8*bec),f*(1-ca)
finit(s,'stegosaurus',peau_,4.45,OUT,H>.0185,lambda c:c[:,0]>8.28,tris=30000,rough=.72,relief=.0024,grain=(85.,150.),iris=(.30,.16,.05),pupille=(1.2,.85),teteuv=2.0,cb=A(-.06,0,0),post=LO)
