# Proganochelys quenstedtii, 1 m : carapace de 62 cm. Plan des écailles relevé sur le dessin de Fraas repris par Abel (1919, Commons) : 4 grandes écailles larges au milieu, 4 de chaque côté, un rang de petites et 17 au bord, en dents de scie.
# Squelette monté de l'AMNH (Commons) : piquants par paires sur le cou, plaques sur l'avant-bras, queue hérissée finie par une massue ; crâne « Proganochelys quenstedti skull ». Bec sans dents. Peau et couleurs : des choix.
import sys,os
OUTILS,OUT,H=sys.argv[-3],sys.argv[-2],float(sys.argv[-1]);sys.path[:0]=[os.path.dirname(os.path.abspath(__file__)),OUTILS]
from bipede import *
U=.30;LO=Loupe((.900,0,.203),(.940,0,.240),1.8,.830,.888);s=Bete(-.012,1.205,.345,-.006,.405,H,U);deux=(1,-1);CARA,CORNE=(0,1,0),(0,0,1)
# ---------- écailles : centre et demi-taille, en points du dessin (x : largeur, y : de l'avant vers l'arrière)
EC=[(555,405,205,108,'V'),(555,575,185,84,'V'),(555,718,170,72,'V'),(555,862,150,80,'V'),
 (298,345,80,58,'P'),(268,505,116,102,'P'),(290,682,112,96,'P'),(346,850,86,78,'P'),
 (420,288,52,24,'S'),(335,285,50,24,'S'),(245,318,44,34,'S'),(182,385,44,50,'S'),(134,482,36,60,'S'),(148,610,46,62,'S'),(158,730,46,52,'S'),(238,842,42,50,'S'),(296,934,44,40,'S'),(384,936,46,34,'S'),(480,952,52,28,'S'),
 (512,262,28,22,'M'),(462,240,34,32,'M'),(404,232,40,36,'M'),(325,238,52,38,'M'),(212,280,60,44,'M'),(122,372,48,58,'M'),(80,500,44,64,'M'),(80,630,44,60,'M'),(98,748,46,60,'M'),(152,845,52,52,'M'),(205,920,50,46,'M'),(264,984,42,48,'M'),(325,1008,38,46,'M'),(383,998,36,42,'M'),(440,980,34,34,'M'),(515,980,46,30,'M')]
E_=np.array([e[:4] for e in EC],float);TY=np.array(['VPSM'.index(e[4]) for e in EC]);CX_,LX,LY=.505,.310,.297
def ecailles(x,y):                                               # -> numéro, distance au centre, écart à la limite (0 : sillon), angle
    a=555-np.abs(y)/LY*470;b=625-(x-CX_)/LX*420;d1=np.full(a.shape,9.);d2=d1.copy();n=np.zeros(a.shape,int);an=np.zeros(a.shape)
    a=a+9*np.sin(b*.045+a*.02);b=b+8*np.sin(a*.05+1)
    for i,(cx,cy,rx,ry) in enumerate(E_):
        d=np.sqrt(((a-cx)/rx)**2+((b-cy)/ry)**2);m=d<d1;d2=np.where(m,d1,np.minimum(d2,d));n=np.where(m,i,n);an=np.where(m,np.arctan2((b-cy)/ry,(a-cx)/rx),an);d1=np.where(m,d,d1)
    return n,d1,(d2-d1)/(d2+d1),an
def dome(x,y):
    X,Y=(x-CX_)/LX,np.abs(y)/LY;q=(np.abs(X)**2.45+Y**2.45)**(1/2.45);n,d,g,an=ecailles(x,y);th=np.arctan2(Y,X)
    pts=[(math.atan2((555-e[0])/470,(625-e[1])/420),.50+.50*float(ss(.2,-.8,np.array([(625-e[1])/420]))[0])) for e in EC if e[4]=='M'];de=sum(k*np.exp(-((th-t)/.052)**2) for t,k in pts)
    u=np.clip(q/(.930+.085*de*ss(.6,.95,q)),0,1.6);bord=.128+.086*ss(.45,1.,X)*ss(1.05,.45,Y)+.030*ss(-.5,-1.,X);haut=.308-.016*X*X-.008*X
    amp=np.array([.0035,.0045,.0040,.0030])[TY[n]];pic=np.array([.0085,.0085,.0060,.0050])[TY[n]];bo=amp*ss(0,.16,g)+pic*np.exp(-(d/.42)**2)
    return bord+(haut-bord)*np.clip(1-np.minimum(u,1)**2.45,0,1)**.62+.012*ss(.80,1.,u)+bo,u,bord,q
x,y=np.meshgrid(s.ax[0],s.ax[1],indexing='ij');zu,u,bord,q=dome(x,y);gx,gy=np.gradient(zu,H);pe_=1/np.sqrt(1+np.clip(gx*gx+gy*gy,0,9));z=s.ax[2][None,None,:]
d=np.maximum(np.maximum((z-zu[...,None])*pe_[...,None],((bord-.010+.060*(1-np.minimum(u,1)))[...,None]-z)*.8),((u-1)*.26)[...,None]);s.mix((slice(None),)*3,d.astype(np.float32),.010,CARA);del d
s.ell((.515,0,.150),(.225,.205,.052),CARA,.016);s.ell((.515,.185,.150),(.120,.070,.034),CARA,.03);s.ell((.515,-.185,.150),(.120,.070,.034),CARA,.03)      # plastron et ponts sur les côtés
s.ell((.51,0,.170),(.225,.200,.048),k=.02)
# ---------- cou, queue
cou=[(.70,.158,.050),(.775,.160,.049),(.822,.172,.045),(.860,.190,.041),(.905,.204,.041)]
def G_(p):q,e=LO.inv(p[:3]);return (*q,p[3]*e,*p[4:])                 # point voulu -> point à sculpter
i0,i1=np.searchsorted(s.ax[0],(.70,1.02));XX=[q.ravel() for q in np.meshgrid(s.ax[0][i0:i1],s.ax[1],s.ax[2],indexing='ij')];xs,zs,rs=zip(*cou)
q=LO(np.stack(XX,1).astype(np.float32));gr=1+.8*ss(LO.xa,LO.xb,XX[0]);d=(np.hypot(q[:,1]/1.08,q[:,2]-np.interp(q[:,0],xs,zs))-np.interp(q[:,0],xs,rs))*gr;d=(d+.75*np.maximum(XX[0]-.915,0)).astype(np.float32)      # le cou est mesuré à sa vraie taille : pas de bourrelet là où la tête grossit
s.mix((slice(i0,i1),slice(None),slice(None)),d.reshape(i1-i0,len(s.ax[1]),len(s.ax[2])),.012,CHAIR);del XX,q,d,gr
que=[(.27,.172,.050),(.215,.166,.036),(.165,.156,.028),(.115,.143,.023),(.070,.130,.021),(.040,.122,.020)];Yq=lambda x:float(-.05*(1-ss(0,.24,np.array([x]))[0])**1.5);s.chain([(x,Yq(x),z,r,1.1) for x,z,r in que],k=.012,n=6)
for i,x in enumerate((.830,.850,.870,.890)):                     # piquants du cou, par paires
    z=np.interp(x,[c[0] for c in cou],[c[1]+c[2] for c in cou])
    for y in deux:
        for yy,k in((.017,1.),(.037,.8)):zz=z-.0025-yy*yy*8;l=.024*k*(1.05-.08*i);s.chain([G_(p) for p in((x,y*yy,zz-.004,.0088*k),(x-.003,y*yy*1.12,zz+l*.45,.0062*k),(x-.007,y*yy*1.22,zz+l,.0016))],CORNE,.006,4)
for i,x in enumerate(np.linspace(.212,.066,7)):                  # queue : trois rangs
    r=np.interp(x,[c[0] for c in que[::-1]],[c[2] for c in que[::-1]]);z=np.interp(x,[c[0] for c in que[::-1]],[c[1] for c in que[::-1]]);k=1-.03*i
    for a in(0,1.05,-1.05,1.95,-1.95):c,n=math.cos(a),math.sin(a);l=(.021 if a==0 else .018 if abs(a)<1.5 else .013)*k;s.chain([(x+.004,Yq(x)+n*(r-.004),z+c*(r-.004),.0080*k),(x-.004,Yq(x)+n*(r+l*.5),z+c*(r+l*.5),.0052*k),(x-.012,Yq(x)+n*(r+l),z+c*(r+l),.0014)],CORNE,.005,4)
s.ell((.030,Yq(.03),.121),(.035,.032,.027),CORNE,.012)            # massue
for a in range(9):t=a*.698;s.chain([(.030+.012*math.cos(t),Yq(.03)+.024*math.sin(t),.127,.0105),(.024+.036*math.cos(t),Yq(.03)+.045*math.sin(t),.131,.0014)],CORNE,.005,3)
for x_,z_ in((.040,.139),(.020,.138)):s.chain([(x_,Yq(.03),z_+.003,.0105),(x_-.008,Yq(.03),z_+.024,.0014)],CORNE,.005,3)
# ---------- pattes en colonne, écartées
AVG,AVD=((.700,.150,.140),(.724,.232,.112),(.744,.234,.036)),((.710,-.150,.140),(.722,-.236,.114),(.700,-.240,.036))
ARG,ARD=((.330,.140,.160),(.352,.222,.118),(.292,.232,.036)),((.330,-.140,.160),(.376,-.216,.120),(.352,-.234,.036))
RA,RP=(.050,.045,.036,.036,.031,.030),(.054,.048,.038,.037,.031,.030)
for P,R in((AVG,RA),(AVD,RA),(ARG,RP),(ARD,RP)):s.membre(P,R)
FA=(.74,.92,1.,.92,.72);AA=(-46,-23,0,23,46)
for c,cap,L,o in((AVG[2],.16,FA,'main_G'),(AVD[2],-.34,FA,'main_D'),(ARG[2],.34,FA,'pied_G'),(ARD[2],-.26,FA,'pied_D')):s.pied(c,.040,cap,.032,L,AA,.0112,U,o)
s.griffes=[(o,b+d*.002+A(0,0,.0025),d,l*1.45,r*1.35) for o,b,d,l,r in s.griffes]
R1=np.random.default_rng(3)
for (a,b,c),n in((AVG,1),(AVD,-1)):                              # plaques osseuses sur le devant et le côté de l'avant-bras
    b,c=A(*b),A(*c)
    for i in range(4):
        for j,t in enumerate((-1.10,-.42,.26,.94) if i%2 else (-.76,-.08,.60)):
            q=b+(c-b)*(.0+.235*i);e=A(math.cos(t+.35),n*math.sin(t+.35),.0);r=np.interp(i,(0,3),(.0385,.0325));p=q+e*r*.93;k=.95+.15*R1.random();s.chain([(*(p-e*.004+A(0,0,.010*k)),.0070*k),(*(p+e*.0015),.0090*k),(*(p+e*.0100-A(0,0,.012*k)),.0022)],CORNE,.0018,3)
# ---------- tête : crâne haut derrière, bec tranchant sans dents, grand oeil
t=Tete(s,(.940,0,.240),.132*1.8,.06,.30,(.10,-.05))
X=(.0,.10,.22,.36,.50,.64,.78,.88,.95,.985);TO=(.400,.440,.475,.490,.475,.425,.345,.285,.225,.165);WI=(.290,.310,.312,.296,.262,.216,.166,.134,.104,.074);LI=(-.03,-.01,.0,.006,.008,.006,.0,-.010,-.030,-.052)
t.machoires(X,TO,WI,LI,[(-.02,-.030,-.170,.235),(.10,-.022,-.185,.260),(.22,-.016,-.185,.262),(.36,-.008,-.170,.236),(.52,-.006,-.150,.196),(.68,-.010,-.130,.150),(.82,-.022,-.112,.110),(.91,-.034,-.100,.076),(.950,-.046,-.090,.052)])
for y in deux:
    t.ch([(.10,y*.235,.17,.075),(.20,y*.245,.09,.075),(.32,y*.215,.055,.055)],k=.07);t.ch([(.08,y*.200,.365,.034),(.24,y*.222,.432,.044),(.40,y*.205,.445,.044),(.53,y*.165,.405,.036),(.64,y*.12,.36,.026)],k=.05)
    t.ch([(.940,y*.036,.205,.011),(.966,y*.036,.190,.012)],k=.014,cut=True);t.el((.055,y*.285,.20),(.030,.014,.045),k=.03,cut=True)
for y in deux:t.el((.0,y*.13,.05),(.20,.150,.20),k=.16);t.el((.06,y*.15,-.06),(.18,.110,.10),k=.12)      # muscles de la mâchoire, jusque sur le cou
t.nar=(.962,.036,.192,.018);t.ore=(.055,.27,.20,.03);t.oeil(.47,.245,.262,.104)
s.chain([(*t.w(.36,0,-.13),.085*t.L,2.2),(*t.w(.12,0,-.10),.150*t.L,1.5),(*t.w(.0,0,-.07),.175*t.L,1.3)],k=.08*t.L)
# ---------- os
for n in(('tronc',(.36,0,.21),(.66,0,.21),'',.24),('cou',(.765,0,.162),tuple(LO.inv((.872,0,.194))[0]),'tronc',.038),('tete',tuple(t.w(.06,0,.18)),tuple(t.w(.95,0,.10)),'cou',.060),('machoire',tuple(t.w(.10,0,-.05)),tuple(t.w(.92,0,-.07,True)),'tete',.028),('queue1',(.225,0,.166),(.165,Yq(.165),.156),'tronc',.034),('queue2',(.165,Yq(.165),.156),(.10,Yq(.10),.139),'queue1',.030),('queue3',(.10,Yq(.10),.139),(.01,Yq(.01),.12),'queue2',.032)):s.os(*n)
s.os('mandibule',tuple(t.w(.16,.18,-.09,True)),tuple(t.w(.85,.06,-.07,True)),'machoire',.0315,True);s.os('joue',tuple(t.w(.12,.18,.09)),tuple(t.w(.92,.05,.06)),'tete',.0225,True)
for g,P,noms in(('_G',AVG,('bras','avantbras','main')),('_D',AVD,('bras','avantbras','main')),('_G',ARG,('cuisse','jambe','pied')),('_D',ARD,('cuisse','jambe','pied'))):
    a,b,c=P;s.os(noms[0]+g,a,b,'tronc',.046);s.os(noms[1]+g,b,c,noms[0]+g,.036);s.os(noms[2]+g,(c[0]+.008,c[1],.022),(c[0]+.055,c[1],.012),noms[1]+g,.036)
def peau_(V,N,mat):
    x,y,z=V.T;gu,ca,cor=mat.T;D,K,JO,JU,AT=reperes(s,V);n=lambda f,o=3,g=1:fbm(V*f/U,o,g);f1,f2,f3=n(6,4,1),n(17,3,5),n(2.2,3,3);nn=len(V)
    lx,ly,lz=t.loc(V);te=ss(.0,.10,lx)*ss(-.6,-.4,lz);pe=(1-gu)*(1-ca)*(1-cor);mb=ss(1.8,1.2,D)*ss(.25,.6,np.where(K<1,K,1));dep=np.zeros(nn,np.float32)
    # peau : plis et petites écailles rondes
    dep-=.0022*pli((x+.25*np.abs(y)+.010*f1)/.0125)*ss(.76,.80,x)*(1-te)*pe;dep-=.0016*pli((JU/U+.014*f2)/.05)*ss(1.6,.7,JO)*mb*pe;d2,t2=centres(V/.0085,5,.8);d3,t3=centres(V/.0052,8,.8);b2=ss(.50,.14,d2);b3=ss(.50,.14,d3);dep+=(.0011*b2*(.5+.5*t2)*(1-te)+.00035*b3*te)*pe+.0014*(f1-.5)*pe*(1-te)
    # carapace : sillons, rayons partant du centre de chaque écaille, lignes de croissance
    i,d,g,an=ecailles(x,y);haut_=ca*ss(-.15,.15,N[:,2]);T_=TY[i];ray=np.abs(np.sin(an*np.array([9,8,5,4])[T_]+i*1.7+2.2*(f2-.5)))**1.6;cr=.5+.5*np.sin(d*np.array([46,40,26,22])[T_]+3*(f1-.5));si=ss(.030,.006,g)
    dep+=haut_*(-.0024*si+.0013*(ray-.5)*ss(.10,.35,d)*ss(0,.06,g)+.0005*(cr-.5)+.0012*(f2-.5)+.0016*(f1-.5));dep+=ca*(1-haut_)*(.0010*(f2-.5)-.0012*pli(y/.12,.05)-.0012*pli((x-.03)/.11,.05));dep+=cor*(.0010*(f2-.5)+.0006*(n(40,2,7)-.5))
    x0,z0=t.h;co,si_=math.cos(t.an),math.sin(t.an);xf,zf=x0+(lx-x0)*co-(lz-z0)*si_,z0+(lx-x0)*si_+(lz-z0)*co;ba=(lz-z0)<-(lx-x0)*math.tan(t.an/2);xb_,zb_=np.where(ba,xf,lx),np.where(ba,zf,lz)      # la gueule est sculptée ouverte : on repère le bec gueule fermée
    bec=te*ss(.36,.42,xb_)*ss(.074,.062,np.abs(zb_-np.interp(xb_,X,LI)+.012)-.055*ss(.60,.95,xb_)+.02*(f2-.5));dep-=.00035*b3*bec*pe;d4,t4=centres(V/.017,4,.9);dep+=.0021*ss(.50,.10,d4)*te*ss(.22,.36,lz)*pe      # bec lisse, crâne bosselé
    TERRE,SOMBRE,OCRE,OLIVE,NOIR=A(.088,.055,.030),A(.028,.020,.014),A(.300,.158,.052),A(.050,.050,.027),A(.020,.017,.013)
    CPE,CPS,CPC=A(.150,.130,.082),A(.050,.046,.034),A(.400,.345,.230)
    c=mel(np.broadcast_to(CPE,(nn,3)),CPS,ss(.40,.66,f3)*.55+.30*mb);c=mel(c,CPC,ss(.25,-.75,N[:,2])*.55*(1-mb*.5));c=mel(c,CPS,ss(.56,.64,n(8,3,43))*.55);c=mel(c,CPC,b2*(t2>.6)*.22*(1-te))
    c=mel(c,OCRE,te*ss(.40,.70,n(5,3,61))*.45);c=mel(c,CPS,te*ss(.22,.36,lz)*.6);c=mel(c,A(.040,.029,.018),bec*.94*(1-gu));c=mel(c,NOIR,te*np.exp(-(np.hypot((lx-.47)/1.4,lz-.262)/.125)**4)*.55*pe)
    ce=np.array([.75,.95,.85,.9])[T_];k=mel(np.broadcast_to(TERRE,(nn,3)),OLIVE,ss(.35,.65,f3)*.7);k=mel(k,OCRE,np.exp(-(d/.55)**2)*.42*ce);k=mel(k,OCRE,ray*ss(.95,.25,d)*.34*ss(.02,.10,g));k=mel(k,SOMBRE,(1-ray)*ss(.15,.5,d)*.45);k=mel(k,SOMBRE,ss(.14,.02,g)*.60);k=mel(k,NOIR,si*.75);k=mel(k,A(.30,.27,.20),ss(.60,.74,n(9,4,77))*.35);v=mel(np.broadcast_to(A(.330,.255,.150),(nn,3)),SOMBRE,ss(.45,.7,f1)*.6);k=v*(1-haut_[:,None])+k*haut_[:,None]
    c=c*(1-ca[:,None])+k*ca[:,None];q=mel(np.broadcast_to(A(.300,.225,.130),(nn,3)),SOMBRE,ss(.40,.70,f2)*.7);c=c*(1-cor[:,None])+q*cor[:,None]
    c=c*(.70+.60*f2)[:,None];c=mel(c,NOIR,np.exp(-(np.sqrt((lx-t.nar[0])**2+(np.abs(ly)-t.nar[1])**2+(lz-t.nar[2])**2)/t.nar[3])**4)*.95*pe)
    lv=mel(np.broadcast_to(A(.40,.17,.13),(nn,3)),(.13,.035,.03),ss(.40,.18,lx));c=mel(c,lv*(.8+.4*f2)[:,None],ss(.3,.7,gu))
    return c,dep,np.clip(.9*pe*(1-.4*te)+.25*cor,0,1)*(1-gu),np.clip(.7*te+.3*mb,0,1)
finit(s,'proganochelys',peau_,.5,OUT,H>.0027,lambda c:c[:,0]>.885,tris=27000,rough=.72,relief=.0022,grain=(60.,110.),ombre=.34,iris=(.36,.19,.05),pupille=(1.05,1.05),teteuv=1.7,post=LO)
