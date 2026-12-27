# Pinacosaurus grangeri, 5 m, sculpté dans les unités d'Ankylosaurus (8 unités = 5 m) puis réduit. Silhouette : « Pinacosaurus Scale » (Slate Weasel, Commons, CC0) ; crâne adulte MPC 100/1301 (photos « Pinacosaurusbcn1 » et « bcn2 », Commons, CC BY-SA 3.0) et AMNH 6523 vu de dessus (Maryańska, Commons, domaine public) ; plaques de la queue et petite massue : MPC 100/1305 (Arbour et al., « Ankylosaurine tails », Commons, CC BY 4.0).
# Dos bas et large ; deux demi-anneaux sur le cou ; museau bombé, grandes narines vers l'avant, dessus du museau d'un seul bloc ; quatre cornes en pyramide à l'arrière du crâne ; plaques espacées, triangles sur les côtés ; épines sur les avant-bras ; massue étroite ; 5 doigts devant, 3 derrière. Place exacte des plaques du dos, couleurs et petites écailles : des choix.
import sys,os
OUTILS,OUT,H=sys.argv[-3],sys.argv[-2],float(sys.argv[-1]);sys.path[:0]=[os.path.dirname(os.path.abspath(__file__)),OUTILS]
from bipede import *
E=.625;U=1.5;LO=Loupe((7.46,0,1.150),(7.87,0,1.22),2.2,6.95,7.40);s=Bete(-.10,9.20,.98,-.04,2.06,H,U);deux=(1,-1);PLAQ,CORNE=(0,1,0),(0,0,1)
corps=[(.30,1.38,1.265,.066),(.93,1.36,1.225,.074),(1.60,1.305,1.13,.100),(2.06,1.27,1.03,.135),(2.43,1.255,.965,.180),(2.81,1.265,.92,.240),(3.20,1.29,.875,.320),(3.52,1.34,.82,.425),(3.84,1.41,.75,.560),(4.16,1.49,.67,.690),(4.48,1.56,.61,.775),(4.80,1.61,.565,.820),(5.20,1.64,.535,.850),(5.60,1.63,.53,.835),(6.03,1.575,.56,.765),(6.40,1.49,.64,.640),(6.64,1.42,.72,.510),(6.85,1.375,.80,.410)]
cou=[(6.64,1.085,.375),(6.85,1.10,.322),(7.04,1.125,.280),(7.23,1.15,.250),(7.39,1.17,.228),(7.52,1.185,.200)]
s.chain([tb(x,t,b,w) for x,t,b,w in corps],k=.10,n=6);cou_vrai(s,LO,cou,6.3,8.5,7.95,.10,1.16)
q=[]
for x,z,r in cou[1:]:p,e=LO.inv((x,0,z));q.append((p[0],0,p[2],r*e))
Q=axe([(x,0,(t+b)/2,(t-b)/2) for x,t,b,w in corps[:-1]]+q,8)
for y in deux:
    s.chain([(4.45,y*.50,1.22,.22),(3.95,y*.42,1.12,.21),(3.40,y*.25,1.08,.155),(2.60,y*.11,1.09,.09)],k=.14);s.ell((6.70,y*.17,.88),(.21,.22,.19),k=.14)
    s.chain([(5.75,y*.66,1.22,.11),(6.15,y*.62,1.08,.17),(6.42,y*.50,.92,.195)],k=.14)
# ---------- plaques osseuses, posées sur la peau et tournées comme elle
BX,BT,BB,BW=[np.array(c) for c in zip(*corps)];PL=[]
def pose(x,th):                                                  # angle depuis le dos -> point de la peau, normale, grossissement
    if x<6.90:hw,zc,hh=np.interp(x,BX,BW),np.interp(x,BX,(BT+BB)/2),np.interp(x,BX,(BT-BB)/2)
    else:zc,hh=[float(np.interp(x,[c[0] for c in cou],[c[i] for c in cou])) for i in(1,2)];hw=hh*1.16
    p,g=LO.inv((x,0,zc));d=A(0,hw*math.sin(th),hh*math.cos(th));d/=np.linalg.norm(d);T=np.arange(0,2.4*max(hw,hh)*g,H*.4);v=lit(s.d,(p+d*T[:,None]-s.o)/H);i=np.nonzero((v[:-1]<0)&(v[1:]>=0))[0][-1];c=p+d*T[i]
    e=np.eye(3)*2*H;n=A(*[lit(s.d,((c+e[j]-s.o)/H)[None])[0]-lit(s.d,((c-e[j]-s.o)/H)[None])[0] for j in range(3)]);return c,n/np.linalg.norm(n),g
def plaque(x,th,L,W,h,lacet=0.,pointe=0.):                       # longueur, largeur, hauteur de la carène ; pointe : plaque triangulaire dirigée vers le dehors et l'arrière
    for y in deux:
        c,n,g=pose(x,th);l,w,h_=L*g/2,W*g/2,h*g;c,n=c*A(1,y,1),n*A(1,y,1);u=A(math.cos(lacet),-y*math.sin(lacet),0);u-=n*(u@n);u/=np.linalg.norm(u);v=np.cross(n,u);PL.append((c,u,v,n,l,w,h_))
        s.ell(tuple(c-n*.030*g),(l*1.03,w*1.03,.030*g+h_*.36),PLAQ,.018*g,np.stack([u,v,n],1))
        if pointe:o=n+A(-.55,0,.10);T=c+o*pointe*g-u*l*.40;[s.chain([(*(c+u*l*e_-n*.02*g),.24*w+.25*h_),(*(c+u*l*e_*.45+(T-c)*.55),.17*w+.12*h_),(*T,.011*g)],PLAQ,.018,5) for e_ in(.52,0.,-.52)]      # lame triangulaire
        s.ell(tuple(c-u*l*.14-n*.03*g),(l*.84,max(w*.20,2*H),.03*g+h_*.78),PLAQ,.040*g,np.stack([u,v,n],1));s.chain([(*(c+u*l*(.84*a-.14)+n*((.03*g+h_*.78)*math.sqrt(1-a*a)-.03*g-.9*H)),1.15*H) for a in(-.9,-.6,-.25,.1,.45,.75)],PLAQ,.020,3)      # arête assez épaisse pour ne pas se trouer                         # carène, plus haute vers l'arrière
def anneau(xc,l,ep,zb):                                          # demi-anneau du cou : bande osseuse épaisse, calculée à sa vraie taille
    i0,i1=np.searchsorted(s.ax[0],(6.3,7.95));X=[a.ravel() for a in np.meshgrid(s.ax[0][i0:i1],s.ax[1],s.ax[2],indexing='ij')];q=LO(np.stack(X,1).astype(np.float32));xs,zs,rs=zip(*cou);zc,r=np.interp(q[:,0],xs,zs),np.interp(q[:,0],xs,rs)
    g=1+(LO.k-1)*ss(LO.xa,LO.xb,X[0]);d0=(np.hypot(q[:,1]/1.16,q[:,2]-zc)-r)*1.08;xx=q[:,0]-xc+.30*(q[:,2]-zc-.25);d=np.maximum(np.maximum(d0-ep,-d0-.05),np.maximum(np.abs(xx)-l/2,zb-(q[:,2]-zc)))*g
    s.mix((slice(i0,i1),slice(None),slice(None)),d.astype(np.float32).reshape(i1-i0,len(s.ax[1]),len(s.ax[2])),.022,PLAQ)
anneau(7.10,.18,.020,-.06);anneau(6.78,.24,.028,-.08)
for x,L,W,h,T_ in((7.10,.23,.17,.080,(.40,1.02,1.62)),(6.78,.28,.22,.100,(.38,1.00,1.62))):
    for i,th in enumerate(T_):plaque(x-.03*i,th,L,W,h,.12*i,(.07,.06,.20)[i])
for x,th,L,W,h,o in([(6.36,.24,.30,.20,.085,.13),(5.92,.23,.32,.21,.090,.12),(5.46,.22,.30,.20,.080,.10),(5.02,.22,.30,.20,.080,.10),(4.60,.23,.31,.20,.085,.11),(4.20,.26,.31,.20,.085,.12),(3.82,.30,.29,.18,.080,.13),(3.44,.36,.27,.16,.075,.13),(3.06,.40,.24,.14,.065,.11),(2.68,.42,.20,.12,.055,.09),(2.30,.44,.17,.10,.045,.07)]
    +[(6.12,.66,.32,.25,.085,.03),(5.68,.62,.32,.25,.080,.02),(5.24,.60,.31,.25,.080,.02),(4.80,.61,.31,.24,.080,.03),(4.38,.66,.31,.23,.080,.05),(3.98,.74,.28,.20,.075,.07)]
    +[(6.34,1.02,.34,.26,.090,.05),(5.90,.99,.34,.27,.090,.04),(5.45,.98,.33,.27,.085,.03),(5.00,.98,.33,.26,.085,.04),(4.56,1.02,.34,.25,.085,.08),(4.14,1.10,.34,.23,.085,.13)]
    +[(6.02,1.36,.36,.20,.080,.15),(5.58,1.37,.36,.20,.075,.15),(5.14,1.37,.36,.20,.075,.16),(4.70,1.38,.37,.20,.075,.18),(4.28,1.42,.40,.20,.080,.22),(3.86,1.46,.40,.19,.080,.24),(3.44,1.50,.36,.17,.070,.23),(3.02,1.52,.32,.15,.060,.21),(2.58,1.55,.28,.13,.050,.17),(2.14,1.56,.24,.11,.042,.13),(1.70,1.57,.20,.10,.034,.09),(1.26,1.57,.16,.08,.026,.05)]
    +[(5.80,1.72,.20,.14,.045,.02),(5.30,1.74,.20,.14,.045,.02),(4.85,1.74,.20,.14,.045,.02)]):plaque(x,th,L,W,h,-.08*(o>.1),o)
ARG,ARD=((4.30,.50,1.06),(4.64,.62,.64),(4.42,.54,.235)),((4.30,-.50,1.06),(4.38,-.63,.62),(4.02,-.54,.25))
AVG,AVD=((6.42,.48,.95),(6.18,.66,.62),(6.22,.56,.22)),((6.42,-.48,.95),(6.34,-.66,.62),(6.58,-.56,.22))
RP,RA=(.33,.285,.175,.158,.128,.122),(.215,.195,.145,.135,.112,.108)
for P,R in((ARG,RP),(ARD,RP),(AVG,RA),(AVD,RA)):s.membre(P,R)
def epine(c,d,l,r):d=d/np.linalg.norm(d);u=np.cross(d,A(0,0,1));u/=np.linalg.norm(u);s.chain([(*(c-d*.3*r),r),(*(c+d*l*.45),r*.62),(*(c+d*l),.012)],PLAQ,.018,5);PL.append((c,u,np.cross(d,u),d,r*1.15,r*1.15,l))
for P in(AVG,AVD):                                               # épines des avant-bras, dehors et derrière
    a,b=A(*P[1]),A(*P[2]);sg=np.sign(a[1])
    for i,t_ in enumerate((.02,.34,.64)):
        for j,g in enumerate((-.15,.62,1.35)):d=A(-math.sin(g),sg*math.cos(g),.10);epine(a+(b-a)*(t_+.09*(j%2))+d*(.128-.020*t_),d,.125-.022*i,.052-.006*i)
def pied_(c,cap,r,D):                                            # pied court et large : coussin, doigts, sabots épais et arrondis
    x,y,_=c;sg=np.sign(y);f=r/.185;s.chain([(x,y,.27*f,r*.88),(x+.02,y,.17*f,r*.95),(x+.05*math.cos(cap),y,.11*f,r*1.0)],k=.04,n=4);s.ell((x+.02,y,.075*f),(r*1.08,r*1.05,.090*f),k=.04)
    for a,e in D:
        a=cap+sg*math.radians(a);d=A(math.cos(a),math.sin(a),0);p=lambda v,z,q:(x+.02+d[0]*r*v,y+d[1]*r*v,z*f,q);s.chain([p(.55,.120,r*.40),p(1.00,.105,r*.36),p(1.00+.22*e,.085,r*.31)],k=.028,n=4);s.chain([p(1.00+.16*e,.078,r*.36),p(1.00+.55*e,.058,r*.33),p(1.00+.90*e,.036,r*.20)],CORNE,.010,4)
A5=((-62,.55),(-32,.80),(0,.90),(32,.80),(62,.55));A3=((-36,.95),(0,1.10),(36,.95));pied_(ARG[2],.05,.142,A3);pied_(ARD[2],-.05,.142,A3);pied_(AVG[2],.25,.126,A5);pied_(AVD[2],-.25,.126,A5)
# ---------- massue : petite, étroite et longue
for y in deux:
    s.ell((.26,y*.066,1.330),(.250,.092,.095),PLAQ,.040);s.ell((.33,y*.118,1.322),(.150,.060,.065),PLAQ,.040);s.ell((.050,y*.036,1.325),(.085,.052,.064),PLAQ,.018);s.chain([(.46,y*.150,1.325,.018),(.33,y*.172,1.322,.024),(.17,y*.142,1.322,.018)],PLAQ,.032,5)
s.chain([(-.03,0,1.420,.014),(.10,0,1.412,.016),(.30,0,1.440,.022),(.48,0,1.424,.012)],PLAQ,.022,5,cut=True);s.chain([(.48,0,1.325,.062),(.60,0,1.325,.060)],k=.03)
# ---------- crâne (1 = du bout du bec à l'articulation de la mâchoire), haut et bombé devant
t=Tete(s,(7.87,0,1.22),1.18,.22,.16,(.04,-.08));L=t.L
X=(.0,.12,.25,.44,.60,.73,.82,.89,.945,.985);TO=(.455,.475,.490,.485,.440,.375,.318,.262,.200,.120);WI=(.400,.405,.395,.350,.300,.268,.248,.226,.190,.145);LI=(-.010,.010,.024,.024,.010,-.012,-.030,-.044,-.052,-.056)
t.machoires(X,TO,WI,LI,[(-.02,-.060,-.235,.330),(.12,-.030,-.255,.345),(.30,-.012,-.245,.322),(.48,-.012,-.222,.272),(.64,-.030,-.196,.230),(.78,-.052,-.176,.188),(.87,-.066,-.156,.152),(.915,-.074,-.142,.120),(.948,-.080,-.128,.088)])
for y in deux:
    t.ch([(.955,y*.100,.165,.040),(.86,y*.165,.235,.060),(.74,y*.205,.305,.075),(.56,y*.250,.375,.085),(.36,y*.305,.415,.080),(.15,y*.350,.395,.085),(-.04,y*.360,.380,.095)],k=.055)                                # bord du toit du crâne
    t.ch([(.48,y*.345,.360,.032),(.37,y*.385,.372,.036),(.26,y*.395,.355,.036)],k=.030);t.ch([(.36,y*.350,.400,.080),(.325,y*.420,.435,.046),(.285,y*.475,.462,.010)],PLAQ,.025,6)                                  # arcade, corne au-dessus de l'oeil
    t.ch([(.05,y*.330,.36,.135),(-.09,y*.420,.405,.100),(-.20,y*.500,.450,.060),(-.29,y*.560,.490,.010)],PLAQ,.030,6)                                                                                      # corne du haut, en pyramide
    [t.ch([(a+.10,y*.355,.11,.078),(a+.02,y*.430,.0,.068),(b+.02,y*.500,-.115,.044),(-.075,y*.555,-.200,.009)],PLAQ,.040,6) for a,b in((.080,.03),(-.02,-.06))]                                              # corne du bas
    t.ch([(.10,y*.365,.02,.085),(.28,y*.345,.0,.072),(.46,y*.305,-.01,.055)],k=.05)
    t.ch([(.850,y*.215,.175,.030),(.850,y*.200,.270,.036),(.880,y*.120,.285,.034),(.935,y*.050,.215,.030)],k=.026);t.ch([(.985,y*.110,.140,.036),(.925,y*.135,.170,.058),(.850,y*.150,.190,.044)],k=.014,cut=True)                       # grande narine tournée vers l'avant, et son bord
    t.ch([(.880,y*.224,-.050,.024,.8),(.945,y*.178,-.060,.026,.8),(.985,y*.102,-.066,.026,.8),(.997,0,-.068,.026)],CORNE,.018);t.ch([(.840,y*.165,-.094,.028),(.900,y*.128,-.100,.028),(.935,y*.070,-.104,.028),(.944,0,-.106,.028)],CORNE,.018,bas=True)      # bec large
t.ch([(-.02,-.30,.41,.080),(-.07,-.15,.435,.078),(-.08,0,.440,.076),(-.07,.15,.435,.078),(-.02,.30,.41,.080)],k=.045)
for y in deux:t.ch([(x,y*t.lw(x)*.84,t.lz(x)-.022,.031) for x in(.26,.36,.47,.58,.69,.79,.87)],k=.016,bas=True)
t.nar=(.915,.150,.172,.060);t.ore=(-.10,.36,.18,.012);t.oeil(.375,.388,.262,.064);t.dents([],[],.02,.008)
s.chain([(*t.w(.42,0,-.14),.080*L,1.8),(*t.w(.14,0,-.10),.140*L,1.7),(*t.w(-.06,0,.00),.19*L,1.45),(*t.w(-.22,0,.08),.22*L,1.3)],k=.09*L)
def pave(p,g):                                                  # pavés à côtés droits : distance au joint, tirage
    i=np.floor(p).astype(np.int64);d1=np.full(len(p),9.);d2=d1.copy();t1=np.zeros(len(p))
    for x in(-1,0,1):
        for y in(-1,0,1):
            q=i+np.array([x,y]);h=(q[:,0]*73856093^q[:,1]*19349663^g)&0xffffffff;c=np.stack([((h*m&0xffffffff)>>16)/65535 for m in(2654435761,1597334677)],1)*.75+.125;d=np.hypot(*(q+c-p).T);m=d<d1;d2=np.where(m,d1,np.minimum(d2,d));t1=np.where(m,((h*2246822519&0xffffffff)>>16)/65535,t1);d1=np.where(m,d,d1)
    return d2-d1,t1
# ---------- os
o_=lambda n,a,b,p,r,*z:s.os(n,a,b,p,r*E,*z)
for n in(('bassin',(4.00,0,1.10),(4.90,0,1.10),'',.62),('torse',(4.90,0,1.10),(6.55,0,1.05),'bassin',.66),('queue1',(3.60,0,1.06),(2.70,0,1.09),'bassin',.34),('queue2',(2.70,0,1.09),(1.75,0,1.17),'queue1',.20),('manche',(1.75,0,1.17),(.52,0,1.32),'queue2',.12),('massue',(.52,0,1.32),(.0,0,1.33),'manche',.20)):o_(*n)
iv=lambda x,z:tuple(LO.inv((x,0,z))[0]);o_('cou1',iv(6.62,1.07),iv(6.95,1.11),'torse',.42);o_('cou2',iv(6.95,1.11),iv(7.28,1.15),'cou1',.32);o_('tete',tuple(t.w(-.05,0,.20)),tuple(t.w(.95,0,.12)),'cou2',.38)
o_('machoire',tuple(t.w(.05,0,-.13)),tuple(t.w(.90,0,-.11,True)),'tete',.145);o_('mandibule',tuple(t.w(.14,.28,-.065,True)),tuple(t.w(.84,.15,-.075,True)),'machoire',.155,True);o_('joue',tuple(t.w(.12,.32,.15)),tuple(t.w(.92,.16,.09)),'tete',.160,True);o_('corne',tuple(t.w(-.02,.38,.10)),tuple(t.w(-.27,.50,.40)),'tete',.21,True)
for g,P,noms,pa,r in(('_G',AVG,('bras','avantbras','main'),'torse',(.24,.17,.14)),('_D',AVD,('bras','avantbras','main'),'torse',(.24,.17,.14)),('_G',ARG,('cuisse','jambe','pied'),'bassin',(.33,.20,.16)),('_D',ARD,('cuisse','jambe','pied'),'bassin',(.33,.20,.16))):
    a,b,c=P;o_(noms[0]+g,a,b,pa,r[0]);o_(noms[1]+g,b,(c[0],c[1],.19),noms[0]+g,r[1]);o_(noms[2]+g,(c[0],c[1],.11),(c[0]+.17,c[1],.04),noms[1]+g,r[2])
C=((.175,.135,.090),(.048,.043,.036),(.036,.033,.030),(.330,.125,.045),(.560,.450,.290));base=peau(s,t,Q,C,dict(c0=.90,c1=.56,ecaille=.013,cou=.060,museau=.05,plis=1.3,bande=.36))
def peau_(V,N,mat):
    gu,pl,co=[np.clip(m,0,1) for m in mat.T];c,dep,e,f=base(V,N,np.stack([gu,0*gu,0*gu],1));lx,ly,lz=t.loc(V);x,y,z=V.T;ay=np.abs(ly);n=lambda q,o=3,g=1:fbm(V*q,o,g);f1,f2=n(7,3,61),n(26,3,62);te=ss(-.20,-.08,lx)*ss(-.5,-.3,lz)*(1-gu)
    cp=(1-pl)*(1-co)*(1-gu);dos=cp*(1-te)*ss(.72,1.05,z+.15*(f1-.5))*ss(7.55,7.15,x);d1,t1=centres(V/.082,23,.75);b1=ss(.55,.20,d1);dep=dep+.018*b1*dos*(.55+.6*t1)*ss(.8,2.4,x);c=c*(1-.50*(1-b1)*dos)[:,None];c=mel(c,A(.430,.330,.205)*(.7+.6*f2)[:,None],b1*dos*(t1>.55)*.55)      # petits os ronds entre les plaques
    c=mel(c,A(.340,.095,.030)*(.6+.8*f2)[:,None],cp*(1-te)*ss(.62,.82,z+.12*(f1-.5))*ss(1.28,1.02,z+.2*(f1-.5))*.60);dep=dep*(1-.45*LO.w(V)*(1-ss(-.05,.05,lx)))
    r=np.full(len(V),9.);v_=np.zeros(len(V));h_=np.zeros(len(V));i=np.nonzero(pl>.05)[0];W=V[i]
    for a,u,v,m,l,w,h in PL:
        q=W-a;aa,bb,hh=q@u/l,q@v/w,q@m/h;k=np.hypot(np.hypot(aa,bb),np.maximum(np.abs(hh)-.9,0));j=k<r[i];o=i[j];r[o],v_[o],h_[o]=k[j],bb[j],hh[j]
    kp=mel(np.broadcast_to(A(.330,.215,.110),(len(V),3)),A(.060,.040,.028),ss(.62,1.02,r+.45*(f1-.5)));kp=mel(kp,A(.640,.500,.300),ss(.35,.90,h_)*ss(.42,.05,np.abs(v_)));cr=(lx>-.35)*(r>1.3)*(x>7.3);kp=mel(kp,A(.400,.280,.155),cr*1.);an_=(r>1.25)*(x>5)*(cr<.5);kp=mel(kp,A(.200,.150,.100),an_*1.)
    ma=ss(.58,.52,x);kp=mel(kp,mel(np.broadcast_to(A(.440,.335,.205),(len(V),3)),A(.125,.090,.062),ss(.40,.62,f1+.4*(f2-.5))),ma);st=pli((np.arctan2(v_,h_*0+.35)*.5+.5*f1)/.11,.20)
    dep=dep*(1-pl)+pl*(.007*(f2-.5)-.0050*st*(r<1.3)-.004*ss(.42,.30,n(19,2,74))-.005*ss(.40,.30,n(13,3,71))-ma*(.014*ss(.46,.34,n(11,3,72))-.010*(n(7,3,73)-.5)));c=c*(1-pl[:,None])+(kp*(.66+.65*f2)[:,None])*pl[:,None]
    # crâne : pavé de plaques à l'arrière, d'un seul bloc rugueux sur le museau
    an_=np.sign(ly)*(ay+.95*np.maximum(np.interp(lx,X,TO)-.05-lz,0));dj,tj=pave(np.stack([lx+.05*(f1-.5),an_],1)/.135,29);mu_=ss(.55,.72,lx);bj=ss(.02,.17,dj)*(1-.70*mu_)+.70*mu_;k=te*ss(-.03,.05,lz)*(1-co)*(1-ss(.10,.05,np.hypot(lx-t.ye[0],(lz-t.ye[2])*1.1)))*(1-.85*pl);dep=dep+.034*bj*k+.012*mu_*k*(n(16,3,81)-.5)
    ct=mel(np.broadcast_to(A(.270,.195,.120),(len(V),3)),A(.135,.098,.068),tj*(1-mu_)+.35*mu_);ct=ct*(.62+.75*f2)[:,None];c=mel(c,ct,k*.88);c=c*(1-.40*(1-bj)*k)[:,None];c=mel(c,A(.360,.130,.050)*(.6+.8*f2)[:,None],te*(1-pl)*(1-co)*ss(.20,.05,lz)*ss(.05,.25,lx)*ss(-.10,.0,lz)*.55)
    ks=mel(np.broadcast_to(A(.070,.052,.038),(len(V),3)),A(.028,.022,.018),f1);dep=dep*(1-co)+co*.004*(f2-.5);c=c*(1-co[:,None])+(ks*(.65+.7*f2)[:,None])*co[:,None];c=mel(c,(.016,.012,.010),np.exp(-(np.sqrt((lx-t.nar[0]+.03)**2+(ay-t.nar[1]+.02)**2+(lz-t.nar[2])**2)/t.nar[3])**4)*.95)
    return c,dep,e*(1-.75*pl)*(1-.85*co)*(1-.6*k),f*(1-pl)
s.u=U*.75
finit(s,'pinacosaurus',peau_,2.50,OUT,H>.0175,lambda c:c[:,0]>4.60,tris=31000,rough=.80,ombre=.62,relief=.0060,grain=(85.,150.),iris=(.42,.20,.05),pupille=(1.1,.85),teteuv=1.9,cb=A(-.06,0,0),post=lambda V:LO(V)*E)
