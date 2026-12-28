# Cylindraspis triserrata, carapace de 66 cm. Silhouette : reconstitution de J. P. Hume (2023, Nature Communications, Commons, CC BY 4.0) : dossière lisse, relevée devant en arche, long cou, pattes en colonnes, écailles sur l'avant-bras.
# Crâne : planche de Günther (Commons, domaine public) : dessus plat, grande orbite, bec court. Dossière : arrière d'une carapace de l'île Maurice, musée Naturalis (Peter Maas, Commons) : os lisse, sillon net au-dessus des écailles du bord.
# Supposés : nombre et dessin exact des écailles (plan ordinaire des tortues terrestres), plis de la peau, queue, couleurs.
import sys,os
OUTILS,OUT,H=sys.argv[-3],sys.argv[-2],float(sys.argv[-1]);sys.path[:0]=[os.path.dirname(os.path.abspath(__file__)),OUTILS]
from bipede import *
U=.42;LO=Loupe((.945,0,.462),(1.000,0,.520),1.8,.885,.955);s=Bete(-.02,1.29,.31,-.012,.655,H,U);deux=(1,-1);CARA,CORNE=(0,1,0),(0,0,1)
# ---------- dossière : profil, puis écailles tracées sur la surface dépliée
CX_,LX,LY,PW=.425,.330,.250,2.25;uu=np.linspace(0,1,1500);pr=(1-uu**2.3)**.60;ar_=np.r_[0,np.cumsum(np.hypot(np.diff(uu)*.29,np.diff(pr)*.215))];ar_/=ar_[-1];QM=.80
PTS=np.array([(x,0) for x in(.300,.152,-.004,-.160,-.300)]+[(x,g*.205) for g in deux for x in(.232,.078,-.082,-.232)])
def ecailles(x,y):                                               # -> numéro, distance au sillon (m), écaille du bord ou non
    x=x+.0022*np.sin(y*70+x*31);y=y+.0022*np.sin(x*63+1.3);X,Y=(x-CX_)/LX,y/LY;q=(np.abs(X)**PW+np.abs(Y)**PW)**(1/PW)+1e-9;r=np.interp(q,uu,ar_);px,py=X/q*r*.40,Y/q*r*.335
    d=np.stack([(px-a)**2+(py-b)**2 for a,b in PTS]);o=np.argsort(d,0)[:2];n=o[0];d1,d2=np.take_along_axis(d,o,0);D=np.linalg.norm(PTS[o[1]]-PTS[n],axis=-1);g=(d2-d1)/(2*D+1e-9);bm=(QM-r)*.36
    a=np.arctan2(np.abs(Y),X)/np.pi*11;k=np.clip(np.floor(a),0,10);ga=np.minimum(a-k,np.where(k==10,9.,k+1-a))*np.pi/11*.30;m=r>QM
    return np.where(m,20+k+11*(y>0),n).astype(int),np.where(m,np.minimum(-bm,ga),np.minimum(g,bm)),m
def dome(x,y):
    X,Y=(x-CX_)/LX,np.abs(y)/LY;av=ss(.40,1.,X)*ss(1.02,.30,Y);u=(np.abs(X)**PW+Y**PW)**(1/PW)*(1+.045*np.exp(-(Y/.16)**2)*ss(.5,1.,X));n,g,m=ecailles(x,y);ar=ss(-.5,-1.,X)
    bord=.212+.172*av+.030*ar*ss(1.,.4,Y);haut=.452-.022*X*X-.006*X;h=np.clip(1-np.minimum(u,1)**2.3,0,1)**.60
    return bord+(haut-bord)*h+.0062*ss(0,.040,g)*np.where(m,.55,1.)+.008*ss(.90,1.,u),u,bord,X
x,y=np.meshgrid(s.ax[0],s.ax[1],indexing='ij');zu,u,bord,X=dome(x,y);gx,gy=np.gradient(zu,H);pe_=1/np.sqrt(1+np.clip(gx*gx+gy*gy,0,12));z=s.ax[2][None,None,:]
cr=np.maximum(ss(.10,.42,X),ss(-.45,-.75,X)*.85);plat=bord-.012+.05*(1-np.minimum(u,1))*(1-cr);creux=zu-.017/pe_-.5*(1-cr)      # creuse devant et derrière : le cou et les pattes sortent d'une vraie coque
s.ell((.43,0,.285),(.255,.195,.095),k=.02);s.ell((.61,0,.290),(.095,.165,.080),k=.05)
# ---------- queue
s.chain([(.170,0,.262,.050),(.115,0,.236,.036),(.070,0,.205,.024),(.045,0,.172,.013),(.038,0,.150,.005)],k=.02,n=6)
# ---------- pattes en colonnes
AVG,AVD=((.645,.135,.275),(.690,.188,.172),(.722,.196,.070)),((.645,-.135,.275),(.688,-.188,.174),(.660,-.198,.070))
ARG,ARD=((.230,.125,.270),(.268,.178,.172),(.205,.188,.070)),((.230,-.125,.270),(.290,-.176,.174),(.268,-.188,.070))
RA,RP=(.068,.064,.054,.052,.047,.048),(.070,.066,.054,.052,.047,.048)
for P,R in((AVG,RA),(AVD,RA),(ARG,RP),(ARD,RP)):s.membre(P,R)
for (x_,y_,_),cap,av in((AVG[2],.10,1),(AVD[2],-.14,1),(ARG[2],.16,0),(ARD[2],-.10,0)):
    s.chain([(x_,y_,.085,.047),(x_+.003,y_,.045,.0495),(x_+.006,y_,.020,.052)],k=.016,n=4)
    for a in((-62,-31,0,31,62) if av else (-46,-15,16,47)):      # ongles courts, posés au bord du pied
        t=cap+math.radians(a);e=A(math.cos(t),math.sin(t),0);c=A(x_+.006,y_,0)+e*.0490;b=np.stack([e*.80+A(0,0,-.60),np.cross(A(0,0,1),e),e*.60+A(0,0,.80)],1);s.ell(tuple(c+e*-.004+A(0,0,.020)),(.017,.0165,.019),k=.007);s.ell(tuple(c+e*.0045+A(0,0,.0130)),(.0165,.0140,.0110),CORNE,.0015,b)
s.d=np.maximum(s.d,-s.ax[2][None,None,:]).astype(np.float32)      # plantes à plat
# ---------- la chair s'arrête sous la coque, puis la coque est posée ; le cou passe par l'arche de devant
pf=np.maximum(creux,plat)+.007;s.d=np.maximum(s.d,((z-np.where(u<1,pf,np.minimum(pf,bord))[...,None])*np.where(u<1,pe_,.8)[...,None]).astype(np.float32))
d=np.maximum(np.maximum((z-zu[...,None])*pe_[...,None],np.maximum((plat[...,None]-z)*.8,(creux[...,None]-z)*pe_[...,None])),((u-1)*.24)[...,None]);s.mix((slice(None),)*3,d.astype(np.float32),.004,CARA);del d
s.ell((.44,0,.200),(.265,.165,.026),CARA,.012)                    # plastron
for g in deux:s.ell((.43,g*.165,.215),(.135,.075,.040),CARA,.03);s.chain([(.66,g*.045,.200,.022,1.6),(.725,g*.035,.203,.014,1.7),(.752,g*.030,.206,.006,1.6)],CARA,.010,4)      # ponts, et pointe double du plastron à l'avant
cou=[(.60,.262,.074),(.68,.274,.068),(.76,.310,.059),(.83,.364,.052),(.89,.420,.047),(.95,.466,.046)];cou_vrai(s,LO,cou,.55,1.12,1.030,.03,1.0)
# ---------- tête
t=Tete(s,(1.000,0,.520),.126*1.8,-.10,.012,(.10,-.05))
X_=(.0,.10,.22,.36,.50,.64,.78,.88,.95,.985);TO=(.365,.415,.438,.446,.440,.412,.355,.300,.238,.172);WI=(.270,.290,.300,.292,.268,.230,.182,.146,.112,.080);LI=(-.03,-.01,.0,.006,.010,.010,.004,-.010,-.034,-.060)
t.machoires(X_,TO,WI,LI,[(-.02,-.030,-.170,.225),(.10,-.022,-.185,.250),(.22,-.016,-.185,.252),(.36,-.008,-.170,.230),(.52,-.004,-.150,.196),(.68,-.006,-.130,.154),(.82,-.018,-.112,.114),(.91,-.034,-.100,.080),(.950,-.048,-.090,.054)])
for g in deux:
    t.ch([(.10,g*.215,.17,.075),(.20,g*.230,.09,.075),(.32,g*.210,.055,.055)],k=.08);t.ch([(.10,g*.170,.335,.050),(.28,g*.195,.378,.052),(.44,g*.192,.380,.044),(.58,g*.168,.362,.036),(.70,g*.130,.322,.028)],k=.07)      # joue, tempe, arcade
    t.ch([(.940,g*.034,.205,.011),(.966,g*.034,.190,.012)],k=.014,cut=True);0
t.nar=(.962,.034,.192,.018);t.oeil(.545,.232,.262,.108)
s.chain([(*t.w(.36,0,-.13),.085*t.L,2.2),(*t.w(.12,0,-.10),.150*t.L,1.5),(*t.w(-.02,0,-.07),.175*t.L,1.3)],k=.08*t.L)
# ---------- os
inv=lambda p:tuple(LO.inv(p)[0]);m1,m2=(.780,0,.334),(.868,0,.398)
for n in(('tronc',(.20,0,.29),(.58,0,.29),'',.26),('cou1',(.665,0,.290),inv(m1),'tronc',.080),('cou2',inv(m1),inv(m2),'cou1',.064),('tete',tuple(t.w(.02,0,.16)),tuple(t.w(.95,0,.10)),'cou2',.085),('machoire',tuple(t.w(.10,0,-.05)),tuple(t.w(.92,0,-.07,True)),'tete',.050),('queue',(.115,0,.236),(.040,0,.155),'tronc',.036)):s.os(*n)
s.os('mandibule',tuple(t.w(.16,.18,-.09,True)),tuple(t.w(.85,.06,-.07,True)),'machoire',.056,True);s.os('joue',tuple(t.w(.12,.18,.09)),tuple(t.w(.92,.05,.06)),'tete',.042,True)
for g,P,noms in(('_G',AVG,('bras','avantbras','main')),('_D',AVD,('bras','avantbras','main')),('_G',ARG,('cuisse','jambe','pied')),('_D',ARD,('cuisse','jambe','pied'))):
    a,b,c=P;s.os(noms[0]+g,a,b,'tronc',.062);s.os(noms[1]+g,b,c,noms[0]+g,.052);s.os(noms[2]+g,(c[0],c[1],.040),(c[0]+.05,c[1],.015),noms[1]+g,.050)
s.os('avant',(.70,.20,.36),(.42,.245,.24),'tronc',.06,True);s.os('voute',(.72,0,.40),(.12,0,.36),'tronc',.10)
def peau_(V,N,mat):
    x,y,z=V.T;gu,ca,cor=mat.T;D,K,JO,JU,AT=reperes(s,V);nn=len(V);n=lambda f,o=3,g=1:fbm(V*f/U,o,g);f1,f2,f3,f4=n(6,4,1),n(17,3,5),n(2.2,3,3),n(46,2,9)
    lx,ly,lz=t.loc(V);te=ss(-.04,.08,lx)*ss(-.6,-.4,lz);ca=ca*(1-te);pe=(1-gu)*(1-ca)*(1-cor);mb=ss(1.7,1.15,D)*ss(.35,.75,np.where(K<1,K,1))*(1-te);dep=np.zeros(nn,np.float32)
    q=LO(V);co=ss(.66,.72,q[:,0])*(1-te)*(1-mb);lg=(q[:,0]*.82+q[:,2]*.57)                                                      # le long du cou
    pc=pli((lg+.030*(f1-.5)+.010*(f2-.5)+.16*np.abs(q[:,1]))/.0170,.17)*co*(.25+.75*ss(.35,.62,n(7,3,21)));lo_=pli(np.arctan2(q[:,1],q[:,2]-np.interp(q[:,0],[c[0] for c in cou],[c[1] for c in cou]))/.42+.7*(f1-.5),.13)*co*.5
    ep=pli((JU/U+.03*(f1-.5))/.046,.20)*ss(1.7,.8,JO)*mb;ai=pli((AT/U+.06*(f1-.5))/.050,.2)*(1-mb)*(1-co)*(1-te)*ss(.02,.10,x)
    dep-=pe*(.0030*pc+.0016*lo_+.0024*ep+.0028*ai);dep+=pe*(1-te)*(.0022*(f1-.5)+.0012*(f2-.5))
    d2,t2=centres(V/.0088,5,.8);b2=ss(.52,.14,d2);d3,t3=centres(V/.0060,8,.8);b3=ss(.50,.14,d3);dep+=pe*(.0008*b2*(1-te)*(.4+.6*t2)+.00030*b3*te)
    fr=mb*ss(-.25,.35,N[:,0]+.45*np.abs(N[:,1])*np.sign(N[:,1]*y))*ss(.90,1.25,K)*ss(.255,.20,z);d5,t5=centres(V/A(.021,.021,.017),4,.75);b5=ss(.60,.30,d5);dep+=fr*pe*(.0034*b5*(.7+.5*t5)-.0008)      # grosses écailles sur le devant des pattes
    # carapace : sillons, lignes de croissance qui suivent le contour de chaque écaille
    i,g,m=ecailles(x,y);ha=ca*ss(-.10,.20,N[:,2]+.3*(z>.24)*ss(.25,.6,np.hypot(N[:,0],N[:,1])));gm=np.where(m,.030,.072);li=.5+.5*np.sin(g*2*np.pi/.0066+2.2*(f1-.5));vu=ss(.004,.012,g)*ss(gm,gm*.55,g);si=ss(.0036,.0008,g);tir=np.modf(np.abs(np.sin(i*12.9898)*43758.5453))[0]
    dep+=ha*(-.0034*si+.0011*(li-.5)*vu+.0010*(f2-.5)+.0014*(f1-.5));dep+=ca*(1-ha)*(.0010*(f2-.5)-.0012*pli(y/.16,.03)-.0012*pli((x-.03)/.115,.03));dep+=cor*.0008*(f4-.5)
    OLIV,PALE,PLI,OMB,NOIR=A(.265,.232,.150),A(.500,.440,.300),A(.070,.058,.038),A(.120,.105,.070),A(.012,.011,.010)
    c=mel(np.broadcast_to(OLIV,(nn,3)),OMB,ss(.45,.72,f3+.25*(f1-.5))*.45);c=mel(c,PALE,ss(.35,-.70,N[:,2]+.3*(f1-.5))*.55*(1-mb*.6));c=mel(c,PALE,co*ss(.10,-.6,N[:,2])*.45);c=mel(c,PALE,b2*(t2>.62)*.28*(1-te));c=mel(c,PLI,np.clip(pc*.75+ep*.6+ai*.55+lo_*.4,0,.85)*(1-te))
    c=mel(c,OMB,fr*ss(.36,.60,d5)*.85);c=mel(c,mel(np.broadcast_to(PALE,(nn,3)),OLIV,t5),fr*b5*.55);c=mel(c,OMB,mb*ss(.07,.0,z)*.45)
    c=mel(c,PALE,te*ss(.30,.05,lz)*.55);c=mel(c,OMB,te*ss(.34,.46,lz)*.50);c=mel(c,OMB,te*ss(.35,.60,d3)*.35)
    x0,z0=t.h;c_,s_=math.cos(t.an),math.sin(t.an);xf,zf=x0+(lx-x0)*c_-(lz-z0)*s_,z0+(lx-x0)*s_+(lz-z0)*c_;ba=(lz-z0)<-(lx-x0)*math.tan(t.an/2);xb,zb=np.where(ba,xf,lx),np.where(ba,zf,lz)
    bec=te*ss(.40,.47,xb)*ss(.074,.056,np.abs(zb-np.interp(xb,X_,LI)+.016)-.075*ss(.62,.93,xb)+.012*(f2-.5));bec=np.maximum(bec,te*ss(.80,.88,lx)*ss(.165,.135,lz-.05*ss(.9,1.,lx)+.012*(f2-.5)));dep-=.0003*b3*bec*pe;c=mel(c,mel(np.broadcast_to(A(.085,.058,.032),(nn,3)),A(.034,.024,.016),ss(.45,.85,xb)),bec*.92*(1-gu));dep-=pe*te*.0022*np.exp(-((lz-lx*.10-.05+.0)/.020)**2)*ss(.36,.28,lx)*0
    c=mel(c,NOIR,te*np.exp(-(np.hypot((lx-.545)/1.3,lz-.262)/.112)**4)*.55*pe)
    # corne sombre, coeur des écailles plus chaud, lignes claires près des sillons
    BRUN,CHAR,MIEL,GRIS=A(.052,.034,.019),A(.0165,.0150,.0135),A(.200,.120,.050),A(.120,.112,.095)
    k=mel(np.broadcast_to(CHAR,(nn,3)),BRUN,np.clip(.25+.8*(f3-.3)+.35*(tir-.5),0,1));k=mel(k,MIEL,ss(gm*.25,gm*1.15,g+gm*.7*(f1-.5)+gm*.35*(f2-.5))*(.34+.22*tir)*np.where(m,.55,1.));k=mel(k,GRIS,(li>.62)*vu*.16);k=mel(k,GRIS,ss(.012,.005,g)*ss(.0030,.0050,g)*.42);k=mel(k,NOIR,si*.85);k=mel(k,A(.20,.17,.115),ss(.60,.78,n(9,4,77))*ss(.1,.8,N[:,2])*.40)
    v=mel(np.broadcast_to(A(.150,.110,.062),(nn,3)),CHAR,ss(.40,.70,f1)*.75);k=v*(1-ha[:,None])+k*ha[:,None];c=c*(1-ca[:,None])+k*ca[:,None]
    q=mel(np.broadcast_to(A(.036,.027,.018),(nn,3)),CHAR,ss(.40,.70,f2)*.6);c=c*(1-cor[:,None])+q*cor[:,None];c=c*(.70+.60*f2)[:,None]
    c=mel(c,NOIR,np.exp(-(np.sqrt((lx-t.nar[0])**2+(np.abs(ly)-t.nar[1])**2+(lz-t.nar[2])**2)/t.nar[3])**4)*.95*pe);lv=mel(np.broadcast_to(A(.40,.17,.13),(nn,3)),(.13,.035,.03),ss(.40,.18,lx));c=mel(c,lv*(.8+.4*f2)[:,None],ss(.3,.7,gu))
    return c,dep.astype(np.float32),np.clip(.75*pe*(1-.5*te)+.10*cor,0,1)*(1-gu),np.clip(.7*te+.5*(1-ca),0,1)
finit(s,'cylindraspis',peau_,.53,OUT,H>.0036,lambda c:c[:,0]>.925,tris=27000,rough=.60,relief=.0020,grain=(60.,110.),ombre=.30,iris=(.10,.055,.022),pupille=(1.15,1.15),teteuv=1.7,post=LO)
