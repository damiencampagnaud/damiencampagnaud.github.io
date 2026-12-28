# Smilodon fatalis, 1 m au garrot. Silhouette, dos descendant, pattes et queue courte mesurés sur le squelette de Rancho La Brea de l'AMNH (« Smilodon fatalis skeletal mount », Commons, sans restriction) ; crâne et canines mesurés de profil et de face sur les photos de James St. John (Commons, CC BY 2.0).
# Avant-train très épais, cou long et musclé, canines aplaties qui dépassent d'environ 15 cm, menton haut et étroit qui passe entre elles. Taches, couleurs, oreilles et lèvres : supposées (aucune peau conservée).
import sys,os
OUTILS,OUT,H=sys.argv[-3],sys.argv[-2],float(sys.argv[-1]);sys.path[:0]=[os.path.dirname(os.path.abspath(__file__)),OUTILS]
from mammifere import *
import detail_commun as dc
cone0=dc.cone;dc.cone=lambda b,d,l,r,cb,*z:cone0(b,d,l,r,cb,.56,18,14) if r>.01 else cone0(b,d,l,r,cb,.85,*((3,4) if r<.0015 else (10,6)))
E=1.;U=.44;s=Bete(-.16,1.74,.34,-.02,1.17,H,U);deux=(1,-1);CRIN=(0,1,0)
corps=[(.05,.800,.62,.075),(.14,.875,.600,.125),(.26,.915,.595,.150),(.40,.930,.585,.150),(.55,.945,.560,.160),(.70,.965,.530,.180),(.85,.985,.490,.210),(.98,.985,.480,.220),(1.08,.970,.505,.208),(1.17,.960,.570,.180)]
s.chain([tb(x,t,b,w) for x,t,b,w in corps],k=.04,n=6);cou=[(1.10,0,.775,.205,.88),(1.20,0,.830,.186,.90),(1.30,0,.895,.166,.93),(1.38,0,.955,.145,.98)];s.chain(cou,k=.045,n=6);Q=axe([(x,0,(t+b)/2,(t-b)/2) for x,t,b,w in corps[:9]]+[c[:4] for c in cou[1:]],8)
ARG,ARD=((.17,.095,.755),(.350,.140,.475),(.205,.130,.215)),((.17,-.095,.755),(.275,-.140,.445),(.045,-.130,.255))
AVG,AVD=((1.075,.135,.680),(.925,.170,.430),(.955,.160,.145)),((1.080,-.135,.680),(.985,-.170,.415),(1.130,-.155,.165))
for P in(ARG,ARD):s.membre(P,(.140,.110,.066,.054,.041,.043))
for P in(AVG,AVD):s.membre(P,(.132,.116,.084,.078,.060,.055))
for y in deux:
    s.ell((.17,y*.085,.735),(.115,.075,.130),k=.06);s.chain([(.36,y*.115,.80,.065),(.35,y*.125,.66,.070)],k=.06)                                            # croupe, cuisse
    s.chain([(.905,y*.080,.945,.042),(.985,y*.140,.825,.075),(1.085,y*.165,.680,.088)],k=.030);s.chain([(.80,y*.130,.70,.070),(.875,y*.180,.560,.062),(.900,y*.190,.470,.040)],k=.030);s.chain([(1.095,y*.160,.660,.080),(1.030,y*.190,.540,.060),(.985,y*.190,.460,.040)],k=.030)       # omoplate, triceps
    s.chain([(1.10,y*.075,.72,.085),(1.13,y*.060,.62,.070)],k=.05);s.chain([(1.10,y*.075,.90,.075),(1.24,y*.070,.94,.070),(1.36,y*.060,1.00,.062)],k=.05)      # poitrail, muscles du cou
s.chain([(1.12,0,.66,.100),(1.06,0,.565,.080),(.90,0,.545,.070)],k=.06)
for P,b,co,l,w,h in((ARG,(.262,.130),'pied_G',.088,.054,.062),(ARD,(.080,-.130),'pied_D',.088,.054,.062),(AVG,(.968,.160),'main_G',.106,.072,.076),(AVD,(1.172,-.155),'main_D',.106,.072,.076)):
    c=P[2];ar=co[0]=='p';B=(*b,.058);m=lambda q:tuple(c[i]+(B[i]-c[i])*q for i in range(3));r=.044 if ar else .052;s.chain([(*c,r),(*m(.5),r*.92),(*m(.95),r*1.05)],k=.025,n=5);patte_(s,b,.05*np.sign(b[1]),l,w,h,co,(.020,.0062))
    if ar:s.chain([(c[0],c[1],c[2],.036),(c[0]-.024,c[1],c[2]+.022,.024),(c[0]-.024,c[1],c[2]+.060,.015)],k=.03)                                               # talon
    else:s.ell((c[0]+.030,c[1]*.80,.105),(.022,.018,.026),k=.02)                                                                                                # pouce
s.chain([(.09,0,.800,.056),(.03,0,.775,.042),(-.03,0,.715,.033),(-.065,0,.635,.030),(-.075,0,.560,.028),(-.070,0,.500,.016)],k=.035,n=6)
# ---------- tête : 0 = articulation de la mâchoire, 1 = bout du nez
t=Tete(s,(1.450,0,.960),.216,.10,.22,(.0,-.05));L=t.L;Ep=1.75
X=(.0,.15,.30,.42,.54,.66,.76,.84,.90,.935);TO=(.690,.690,.665,.610,.490,.360,.275,.225,.160,.085);WI=(.430,.440,.405,.345,.290,.262,.258,.245,.200,.150);LI=(-.140,-.140,-.140,-.145,-.155,-.170,-.182,-.178,-.150,-.120)
t.machoires(X,TO,WI,LI,[(.05,-.16,-.44,.300),(.20,-.16,-.46,.285),(.36,-.165,-.45,.235),(.50,-.175,-.44,.190),(.64,-.185,-.43,.160),(.75,-.20,-.435,.142),(.82,-.20,-.405,.120),(.87,-.19,-.33,.090)],Ep,.40,lambda x:float(np.interp(x,(.42,.64,.80),(1.,.66,.56))))
t.ch([(.36,0,.560,.120,1.7),(.48,0,.500,.100,1.45),(.62,0,.400,.090,1.25),(.76,0,.295,.082,1.2),(.88,0,.205,.074,1.2)],k=.045,n=6);t.el((.976,0,.170),(.056,.112,.070),k=.022)      # arête et bout du nez
for y in deux:
    t.ch([(.34,y*.330,.060,.095),(.16,y*.400,.010,.125),(-.05,y*.390,.020,.130),(-.22,y*.300,.060,.130)],k=.09,n=6);t.ch([(-.16,y*.400,.340,.085),(-.06,y*.485,.110,.115),(.02,y*.455,-.140,.120),(.10,y*.350,-.330,.100)],k=.07,n=6);t.ch([(.10,y*.300,-.20,.165),(.26,y*.255,-.27,.135)],k=.09)       # pommette, muscle de la joue
    t.ch([(.12,y*.190,.500,.200),(-.18,y*.170,.500,.210),(-.46,y*.090,.480,.190)],k=.10)                                                                                          # muscles de la tempe
    t.ch([(.600,y*.170,.415,.056),(.520,y*.255,.460,.074),(.400,y*.335,.455,.072),(.290,y*.365,.370,.060)],k=.045)                                                                  # arcade de l'oeil
    t.ch([(.890,y*.105,-.010,.112),(.81,y*.165,-.025,.122),(.70,y*.185,-.010,.100)],k=.035)                                                                                              # babines
    t.ch([(.812,y*.212,-.115,.062),(.795,y*.216,-.150,.052)],k=.045)                                                                                                               # gaine de la canine
    t.ch([(1.022,y*.036,.145,.019),(1.000,y*.068,.165,.023),(.955,y*.098,.172,.015)],GUEULE,.012,5,True)                                                                          # narine
    s.dents.append(('tete',t.w(.800,y*.205,-.070),t.R@A(-.10,y*.035,-1.),.80*L,.088*L))
    for i,(x,yy) in enumerate(((.925,.030),(.912,.078),(.885,.122))):s.dents.append(('tete',t.w(x,y*yy,-.110),t.R@A(-.10,0,-1.),(.066+.014*i)*L,(.030+.006*i)*L));s.dents.append(('machoire',t.w(x-.075,y*yy*.72,-.200,True),t.R@A(.06,0,1.),(.050+.012*i)*L,.026*L))
    for x,l_,r_ in((.66,.085,.050),(.55,.095,.062)):s.dents.append(('tete',t.w(x,y*.200,-.130),t.R@A(-.05,0,-1.),l_*L,r_*L));s.dents.append(('machoire',t.w(x-.03,y*.140,-.205,True),t.R@A(0,0,1.),l_*L,r_*L))
    oreille(s,t.w(-.10,y*.345,.520),A(-.42,y*.70,.62),A(.78,y*.60,-.05),.074,.032,.009)
t.ch([(.10,0,.655,.080),(-.20,0,.655,.085),(-.48,0,.600,.095),(-.64,0,.480,.090)],k=.08,n=6)                                      # crête du crâne
t.nar=(1.00,.070,.162,.030);t.oeil(.480,.268,.335,.086,.80)
for y in deux:                                                   # moustaches
    for i,(x,z,a) in enumerate(((.84,.030,-.30),(.80,.000,-.16),(.75,.035,-.06),(.76,-.050,-.02),(.70,-.020,.10))):s.dents.append(('museau',t.w(x,y*.262,z),t.R@A(-.42-.05*i,y*.95,-a*.5),(.62-.05*i)*L,.0050*L))
s.chain([(*t.w(.30,0,-.32),.13*L,1.3),(*t.w(.0,0,-.34),.30*L,1.1),(1.36,0,.84,.090),(1.24,0,.74,.110)],k=.05)                    # gorge
def fz(x0,x1,y0=9.):return lambda P:ss(x0-.05,x0+.05,P[:,0])*ss(x1+.05,x1-.05,P[:,0])*(np.abs(P[:,1])<y0)
tz=lambda P:t.loc(P);ampl=lambda P:(.006*ss(.62,.50,P[:,2])*ss(.40,.48,P[:,2])*ss(.40,.50,P[:,0])*ss(1.02,.94,P[:,0])+.0032*ss(1.06,1.16,P[:,0])*ss(.98,.80,P[:,2])+.004*ss(-.02,-.05,P[:,0])*ss(.68,.56,P[:,2]))*(ss(-.10,-.45,tz(P)[0]))      # poil un peu plus long : ventre, cou, bout de la queue
fourrure(s,[((-.55,0,-.85),lambda P:ss(.9,1.1,P[:,0])),((-.8,0,-.6),lambda P:ss(1.1,.9,P[:,0]))],ampl,.075,.024)
s.d=np.maximum(s.d,-s.ax[2][None,None,:])                                        # pattes posées à plat
# ---------- os (mêmes noms que l'ancien modèle pour la vitrine)
for n in(('bassin',(.16,0,.75),(.50,0,.76),'',.17),('torse',(.50,0,.76),(1.02,0,.76),'bassin',.21),('cou',(1.12,0,.79),(1.38,0,.965),'torse',.145),('tete',tuple(t.w(-.30,0,.25)),tuple(t.w(.90,0,.10)),'cou',.085),('queue',(.04,0,.78),(-.07,0,.55),'bassin',.045)):s.os(*n)
s.os('machoire',tuple(t.w(.05,0,-.22)),tuple(t.w(.84,0,-.30,True)),'tete',.032);s.os('mandibule',tuple(t.w(.14,.20,-.30,True)),tuple(t.w(.76,.10,-.30,True)),'machoire',.032,True);s.os('joue',tuple(t.w(.0,.36,.05)),tuple(t.w(.36,.33,.05)),'tete',.036,True);s.os('museau',tuple(t.w(.46,.17,.10)),tuple(t.w(.93,.13,.06)),'tete',.036,True);s.os('levre',tuple(t.w(.52,.17,-.215,True)),tuple(t.w(.91,.07,-.185,True)),'machoire',.022,True);s.os('palais',tuple(t.w(.52,.0,-.09)),tuple(t.w(.90,.0,-.08)),'tete',.030);s.os('babine',tuple(t.w(.60,.20,-.10)),tuple(t.w(.90,.13,-.10)),'tete',.024,True)
for y,g in((1,'_G'),(-1,'_D')):s.os('oreille'+g,tuple(t.w(-.13,y*.36,.68)),tuple(t.w(-.22,y*.50,.93)),'tete',.024)
for g,P,b,noms,pa,r in(('_G',AVG,(.968,.160),('epaule','avantbras','main'),'torse',(.11,.068,.062)),('_D',AVD,(1.172,-.155),('epaule','avantbras','main'),'torse',(.11,.068,.062)),('_G',ARG,(.262,.130),('cuisse','jambe','tarse','pied'),'bassin',(.13,.070,.045,.055)),('_D',ARD,(.080,-.130),('cuisse','jambe','tarse','pied'),'bassin',(.13,.070,.045,.055))):
    a,k,c=P;s.os(noms[0]+g,a,k,pa,r[0]);s.os(noms[1]+g,k,c,noms[0]+g,r[1])
    if len(noms)==3:s.os(noms[2]+g,c,(b[0]+.07,b[1],.03),noms[1]+g,r[2])
    else:s.os(noms[2]+g,c,(*b,.055),noms[1]+g,r[2]);s.os(noms[3]+g,(*b,.055),(b[0]+.08,b[1],.02),noms[2]+g,r[3])
FO,SO,CL,NO,CH_=A(.440,.215,.072),A(.040,.022,.013),A(.730,.590,.410),A(.016,.012,.010),A(.300,.130,.042)
def peau_(V,N,mat):
    s.u=U;p=reperes_(s,t,Q,V,N,mat,te=(-.80,-.50),tz=(-.80,-.62),zj=.34,zp=.10,xc=1.17);st=meches(p,t,(-.3,0,-1),.02,.79,130);h,te,mb,f1,f2,f3,lx,lz=p.h,p.te,p.mb,p.f1,p.f2,p.f3,p.lx,p.lz;w=(1-te)*(1-mb);z=p.z;al=np.abs(p.ly);lh=np.interp(lx,t.X,t.TO)
    c=np.broadcast_to(FO,(len(V),3)).copy();c=mel(c,CH_,ss(.60,1.0,h+.34*(f1-.5))*.72*w);cl=ss(.36,.10,h+.26*(f1-.5)+.16*p.cou+.5*np.maximum(ss(.76,.82,p.x)*ss(.12,.16,p.ay),ss(.52,.42,p.x)*ss(.07,.10,p.ay))*(1-p.cou))*(1-te)*(1-mb);c=mel(c,CL,cl*.92);c=mel(c,CL,mb*ss(.10,-.45,N[:,0]*.2+np.sign(p.y)*N[:,1])*.55)      # dedans des pattes clair
    # taches : rosettes ouvertes sur les flancs, pleines sur les pattes, petites sur la tête
    b_=.082;q=V*A(.80,1,1.05)+.030*(np.stack([p.n(20,3,61),p.n(20,3,62),p.n(20,3,63)],1)-.5);d,k=centres(q/b_,31,.75);an=p.n(34,2,64);d=d*(.86+.34*k);ro=ss(.14,.26,d)*ss(.485,.425,d+.16*(an-.5))*ss(.40,.48,an+.16*k);co=(1-te)*(1-mb)*ss(.10,.30,h);c=mel(c,CH_*.9,ss(.44,.30,d)*co*.70);c=mel(c,SO,ro*co*.90)
    d,k=centres(q/.050,33,.60);c=mel(c,SO,ss(.40,.31,d+.10*(an-.5))*np.maximum(mb*ss(.045,.11,z),p.cu*(z>.42)*.9)*(1-te)*.88);c=mel(c,SO,p.cu*ss(.60,.54,z)*(z>.42)*.9);c=mel(c,SO,ss(.030,.012,p.ay+.014*(f1-.5))*ss(.86,.97,h)*w*.75)
    d,k=centres(V/.021,35,.60);c=mel(c,SO,ss(.38,.27,d)*te*ss(.42,.60,lz/lh)*ss(.62,.42,lx)*.85)
    ex,ey,ez,er=t.ye;c=mel(c,CL,te*ss(.05,-.16,lz+.10*(f1-.5)-.20*ss(.1,-.5,lx))*ss(-.62,-.20,lx+.2*(f1-.5))*.90);c=mel(c,CL,te*np.exp(-(np.hypot((lx-ex-.05)/2.0,(lz-ez+.05)/1.7)/er)**4)*.55)
    ra=pli((lz+.45*lx+.03*(f1-.5))/.135,.20)*ss(.16,.24,al)*ss(.40,.26,lx)*ss(-.30,-.15,lx)*ss(.26,.16,lz)*ss(-.24,-.12,lz);c=mel(c,SO,te*ra*.80)                                    # raies de la joue
    c=mel(c,NO*1.4,te*np.exp(-(np.hypot((lx-ex)/1.12,(lz-ez)/.86)/er)**8)*.96);la=te*np.exp(-((al-np.interp(lx,(.5,.62,.80),(.225,.19,.20)))/.030)**2)*ss(.50,.56,lx)*ss(.80,.68,lx)*ss(-.02,.06,lz)*ss(.34,.26,lz);c=mel(c,SO,la*.65)                 # larmier
    nz=te*np.exp(-(((lx-1.0)/.075)**2+(al/.116)**2+((lz-.172)/.072)**2)**4);c=mel(c,A(.135,.048,.038)*(.8+.4*f2)[:,None],nz*.94);c=mel(c,NO,tache(p,1.005,.068,.160,.030)*te*.95);c=mel(c,NO*1.6,te*ss(.012,.004,al)*ss(.90,.93,lx)*ss(.13,.09,lz)*.8)
    mo=te*ss(.68,.74,lx)*ss(.94,.90,lx)*ss(.06,.0,lz)*ss(-.12,-.07,lz)*(pli((lz+.18*lx)/.042,.20));c=mel(c,NO,mo*.62)                                                                                      # rangées de moustaches
    li=te*ss(.026,.010,np.abs(lz-np.interp(lx,t.X,LI)))*ss(.42,.48,lx);c=mel(c,NO*2,li*.80)
    poil=p.pe*(1-nz);long_=ss(1.06,1.18,p.x)*ss(.98,.80,z)*(1-te);dep=poil*(.0028*(st-.5)*(1-.45*te)*(1+1.1*long_+.8*p.cu)+.0035*(f1-.5)*(1-te))+plis(p,U*.55,.060,.40)
    c=c*(1-poil+poil*(.68+.64*st))[:,None]*(.86+.28*f2)[:,None];lv=mel(np.broadcast_to(A(.42,.15,.12),(len(V),3)),(.12,.03,.028),ss(.62,.42,lx));c=mel(c,lv*(.8+.4*f2)[:,None],p.gu*(lz<.02)*te);c=mel(c,A(.300,.170,.110),p.gu*(lz>.40)*(lx<.2)*.95);c=mel(c,NO*.6,p.gu*(lx>.9)*(lz>.05)*.95)
    s.u=U*E;return c,dep,(.08+.6*nz)*p.pe,.9*p.pe,sens(p,t,poil*(1-.35*te),(-.3,0,-1),.02,.79)
s.u=U*E
finit(s,'smilodon',peau_,.80*E,OUT,H>.0045,lambda c:t.loc(c/E)[0]>-.85,tris=34000,rough=.80,ombre=.20,relief=.0016,grain=(110.,220.),iris=(.52,.26,.035),pupille=(1.,1.),teteuv=2.0,uvang=.80,dents=(.78,.66,.46),cb=A(-.28,0,0),post=lambda V:V*E,qual=52)
