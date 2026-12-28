# Aenocyon dirus (loup terrible), 97 cm au garrot. Silhouette et pattes mesurées sur le squelette de Rancho La Brea publié par J. C. Merriam (« Canis dirus skeleton », Commons, domaine public), pattes redressées ; crâne mesuré de profil sur la photo de James St. John (« Canis dirus skull and neck », Commons, CC BY 2.0), de dessus et par-dessous sur les planches de Merriam (« Canis dirus skull », domaine public).
# Tête large et lourde, haute crête derrière le crâne, dents épaisses, corps plus trapu qu'un loup gris. Pelage, couleurs, oreilles et queue touffue : supposés.
import sys,os
OUTILS,OUT,H=sys.argv[-3],sys.argv[-2],float(sys.argv[-1]);sys.path[:0]=[os.path.dirname(os.path.abspath(__file__)),OUTILS]
from mammifere import *
import detail_commun as dc
cone0=dc.cone;dc.cone=lambda b,d,l,r,cb,*z:cone0(b,d,l,r,cb,.80,12,8) if r>.006 else cone0(b,d,l,r,cb,.80,*((3,4) if r<.0015 else (8,5)))
E=1.;U=.44;s=Bete(-.18,1.74,.31,-.02,1.22,H,U);deux=(1,-1);CRIN=(0,1,0)
corps=[(.02,.835,.66,.070),(.12,.900,.640,.112),(.24,.922,.635,.130),(.40,.935,.622,.136),(.56,.945,.575,.156),(.72,.950,.530,.176),(.88,.960,.500,.190),(1.00,.960,.510,.186),(1.10,.950,.575,.162)]
s.chain([tb(x,t,b,w) for x,t,b,w in corps],k=.04,n=6);cou=[(1.07,0,.775,.184,.88),(1.18,0,.825,.176,.92),(1.28,0,.880,.162,.95),(1.36,0,.935,.138,1.0)];s.chain(cou,k=.045,n=6);Q=axe([(x,0,(t+b)/2,(t-b)/2) for x,t,b,w in corps[:8]]+[c[:4] for c in cou[1:]],8)
ARG,ARD=((.110,.075,.775),(.285,.110,.515),(.115,.100,.235)),((.110,-.075,.775),(.225,-.110,.500),(.020,-.100,.250))
AVG,AVD=((1.045,.100,.690),(.945,.122,.475),(.975,.108,.165)),((1.050,-.100,.690),(.985,-.122,.470),(1.105,-.105,.185))
for P in(ARG,ARD):s.membre(P,(.120,.096,.058,.047,.033,.036))
for P in(AVG,AVD):s.membre(P,(.104,.090,.061,.054,.042,.042))
for y in deux:
    s.ell((.11,y*.070,.765),(.105,.060,.115),k=.05);s.chain([(.27,y*.095,.80,.055),(.28,y*.100,.68,.060)],k=.05)                                            # croupe, cuisse
    s.chain([(.900,y*.065,.925,.038),(.965,y*.105,.820,.062),(1.045,y*.120,.695,.070)],k=.030);s.chain([(.84,y*.105,.68,.055),(.900,y*.130,.570,.046),(.925,y*.130,.500,.034)],k=.030)      # omoplate, triceps
    s.chain([(1.08,y*.055,.68,.065),(1.09,y*.045,.61,.050)],k=.04)                                                                                              # poitrail
for P,b,co,l,w,h in((ARG,(.165,.100),'pied_G',.082,.045,.052),(ARD,(.075,-.100),'pied_D',.082,.045,.052),(AVG,(.995,.108),'main_G',.092,.052,.057),(AVD,(1.140,-.105),'main_D',.092,.052,.057)):
    c=P[2];ar=co[0]=='p';B=(*b,.050);m=lambda q:tuple(c[i]+(B[i]-c[i])*q for i in range(3));r=.036 if ar else .042;s.chain([(*c,r),(*m(.5),r*.90),(*m(.95),r*1.08)],k=.02,n=5);patte_(s,b,.04*np.sign(b[1]),l,w,h,co,(.020,.0072))
    if ar:s.chain([(c[0],c[1],c[2],.025),(c[0]-.012,c[1],c[2]+.018,.018),(c[0]-.018,c[1],c[2]+.058,.011)],k=.025)                                              # talon
s.chain([(.085,0,.845,.050),(.01,0,.805,.050),(-.055,0,.715,.060),(-.085,0,.590,.068),(-.088,0,.460,.062),(-.078,0,.350,.042),(-.068,0,.275,.012)],k=.035,n=6)      # queue touffue
# ---------- tête : 0 = articulation de la mâchoire, 1 = bout du nez
t=Tete(s,(1.415,0,.965),.274,.16,.15,(.0,-.05));L=t.L;Ep=1.35
X=(.0,.15,.28,.38,.47,.58,.70,.80,.875,.920);TO=(.435,.430,.402,.355,.300,.230,.182,.150,.112,.055);WI=(.310,.312,.282,.238,.200,.172,.155,.147,.126,.090);LI=(-.115,-.115,-.118,-.124,-.130,-.128,-.128,-.136,-.122,-.100)
t.machoires(X,TO,WI,LI,[(.0,-.11,-.32,.210),(.15,-.115,-.335,.200),(.30,-.135,-.320,.160),(.45,-.150,-.305,.128),(.60,-.155,-.292,.110),(.72,-.160,-.280,.100),(.81,-.160,-.255,.088),(.855,-.155,-.215,.064)],Ep,.33,lambda x:float(np.interp(x,(.40,.62,.80),(1.,.80,.70))))
t.ch([(.30,0,.330,.080,1.6),(.42,0,.265,.066,1.35),(.55,0,.205,.062,1.25),(.70,0,.150,.056,1.2),(.84,0,.105,.050,1.2)],k=.035,n=6);t.el((.945,0,.070),(.054,.080,.062),k=.020)      # chanfrein, truffe
for y in deux:
    t.ch([(.26,y*.225,.040,.070),(.12,y*.275,.010,.090),(-.04,y*.265,.020,.095),(-.16,y*.200,.050,.095)],k=.06,n=6);t.ch([(.06,y*.215,-.140,.115),(.18,y*.180,-.185,.095)],k=.07)          # pommette, muscle de la joue
    t.ch([(-.16,y*.235,.270,.080),(-.17,y*.310,.080,.105),(-.08,y*.300,-.100,.105),(.04,y*.220,-.230,.080)],k=.06,n=6)                                                                    # collerette des joues
    t.ch([(.10,y*.120,.330,.125),(-.10,y*.105,.340,.130),(-.26,y*.055,.340,.110)],k=.07)                                                                                                  # muscles de la tempe
    t.ch([(.450,y*.115,.255,.032),(.390,y*.170,.290,.043),(.310,y*.215,.285,.046),(.240,y*.235,.240,.040)],k=.030)                                                                         # arcade de l'oeil
    t.ch([(.850,y*.066,-.030,.066),(.78,y*.092,-.035,.072),(.66,y*.104,-.030,.066)],k=.030)                                                                                              # babines
    t.ch([(1.002,y*.026,.060,.014),(.986,y*.050,.076,.017),(.950,y*.071,.080,.012)],GUEULE,.009,5,True)                                                                                  # narine
    s.dents.append(('tete',t.w(.782,y*.110,-.092),t.R@A(.02,y*.04,-1.),.112*L,.032*L));s.dents.append(('machoire',t.w(.815,y*.070,-.150,True),t.R@A(.14,y*.10,1.),.118*L,.030*L))
    for i,(x,yy) in enumerate(((.898,.018),(.890,.047),(.868,.074))):s.dents.append(('tete',t.w(x,y*yy,-.090),t.R@A(.02,0,-1.),(.036+.008*i)*L,(.017+.003*i)*L));s.dents.append(('machoire',t.w(x-.050,y*yy*.66,-.150,True),t.R@A(.10,0,1.),(.036+.006*i)*L,.015*L))
    for x,l_,r_ in((.700,.040,.026),(.625,.048,.032),(.545,.068,.048),(.455,.042,.040)):yy=t.lw(x)*.74;s.dents.append(('tete',t.w(x,y*yy,-.105),t.R@A(-.05,0,-1.),l_*L,r_*L));s.dents.append(('machoire',t.w(x-.045,y*yy*.80,-.155,True),t.R@A(0,0,1.),l_*L,r_*L))
    b=t.w(-.090,y*.170,.355);e=t.R@A(-.22,y*.34,.95);n=t.R@A(.90,y*.42,.10);P=lambda q,r,w,v=0.:(*(b+e*q*.086+n*v),r,w);s.chain([P(-.10,.022,2.3),P(.18,.0175,2.7),P(.48,.0135,2.6),P(.78,.0098,2.0),P(1.0,.0060,1.2)],k=.014,n=6);s.chain([P(.10,.013,2.4,.0155),P(.45,.0110,2.3,.0125),P(.78,.007,1.6,.0088)],GUEULE,.006,6,True)      # oreille pointue
    for i,(x,z) in enumerate(((.80,.010),(.76,-.020),(.72,.020),(.69,-.030))):s.dents.append(('museau',t.w(x,y*.150,z),t.R@A(-.55-.05*i,y*.90,.05*i),(.36-.03*i)*L,.0036*L))                 # moustaches
t.ch([(.12,0,.400,.052),(-.06,0,.425,.058),(-.22,0,.400,.064),(-.30,0,.330,.065)],k=.05,n=6)                                       # crête du crâne
t.nar=(.985,.048,.074,.020);t.oeil(.372,.188,.224,.058,.72)
s.chain([(*t.w(.26,0,-.22),.10*L,1.2),(*t.w(.0,0,-.24),.25*L,1.1),(1.32,0,.845,.085),(1.20,0,.745,.105),(1.10,0,.660,.095)],k=.05)      # gorge
tq=lambda P:t.loc(P);lim=lambda v,a,b:ss(a,b,v)
def ampl(P):                                                      # longueur du poil : crinière du cou, dos, ventre, culottes, queue, joues ; ras sur le museau et le bas des pattes
    x,y,z=P.T;lx,ly,lz=tq(P);te=lim(lx,-.55,-.25)*lim(lz,-.75,-.55);haut=lim(z,.36,.56);q=(x<.02)*lim(x,.03,-.03)*(z>.24)
    a=.0040*haut*lim(z,.50,.74)+.0036*lim(x,.90,1.10)*lim(x,1.5,1.36)*lim(z,.60,.72)+.0022*lim(z,.66,.58)*lim(z,.50,.55)+.0025*lim(x,.16,.05)*haut;a=a*(1-te)+te*(.0034*lim(lx,.14,-.02)*lim(np.abs(ly),.12,.22)*lim(lz,.36,.22)+.0025*lim(lx,.05,-.15))
    return np.where(q>0,np.maximum(a,.0075*q),a).astype(np.float32)
zq=lambda P:(P[:,0]<.0)*1.;zt=lambda P:lim(tq(P)[0],-.55,-.25)*lim(tq(P)[2],-.75,-.55);zc=lambda P:lim(P[:,0],.94,1.12);zp=lambda P:lim(P[:,2],.66,.54)
fourrure(s,[((-1,0,-.28),lambda P:(1-zq(P))*(1-zt(P))*(1-zc(P))*(1-zp(P))),((-.70,0,-.72),lambda P:(1-zt(P))*zc(P)*(1-zq(P))),((-.10,0,-1),lambda P:(1-zq(P))*(1-zt(P))*(1-zc(P))*zp(P)),(t.R@A(-.80,0,-.55),zt),((-.10,0,-1),zq)],ampl,.100,.021)
s.d=np.maximum(s.d,-s.ax[2][None,None,:])                                        # pattes posées à plat
# ---------- os (mêmes noms que l'ancien modèle pour la vitrine)
for n in(('bassin',(.12,0,.77),(.46,0,.785),'',.15),('torse',(.46,0,.785),(1.00,0,.765),'bassin',.18),('cou',(1.09,0,.79),(1.35,0,.945),'torse',.135),('tete',tuple(t.w(-.14,0,.13)),tuple(t.w(.90,0,.03)),'cou',.080),('queue1',(.05,0,.83),(-.07,0,.62),'bassin',.05),('queue2',(-.07,0,.62),(-.07,0,.30),'queue1',.06)):s.os(*n)
s.os('machoire',tuple(t.w(.04,0,-.17)),tuple(t.w(.80,0,-.200,True)),'tete',.030);s.os('mandibule',tuple(t.w(.12,.14,-.21,True)),tuple(t.w(.74,.06,-.205,True)),'machoire',.030,True);s.os('joue',tuple(t.w(.0,.24,.03)),tuple(t.w(.28,.20,.02)),'tete',.034,True);s.os('museau',tuple(t.w(.42,.10,.05)),tuple(t.w(.90,.06,.035)),'tete',.032,True);s.os('levre',tuple(t.w(.44,.125,-.160,True)),tuple(t.w(.90,.040,-.145,True)),'machoire',.027,True)
for y,g in((1,'_G'),(-1,'_D')):s.os('oreille'+g,tuple(t.w(-.10,y*.19,.42)),tuple(t.w(-.17,y*.29,.71)),'tete',.026)
for g,P,b,noms,pa,r in(('_G',AVG,(.995,.108),('epaule','avantbras','main'),'torse',(.090,.050,.046)),('_D',AVD,(1.140,-.105),('epaule','avantbras','main'),'torse',(.090,.050,.046)),('_G',ARG,(.165,.100),('cuisse','jambe','tarse','pied'),'bassin',(.105,.055,.034,.042)),('_D',ARD,(.075,-.100),('cuisse','jambe','tarse','pied'),'bassin',(.105,.055,.034,.042))):
    a,k,c=P;s.os(noms[0]+g,a,k,pa,r[0]);s.os(noms[1]+g,k,c,noms[0]+g,r[1])
    if len(noms)==3:s.os(noms[2]+g,c,(b[0]+.06,b[1],.03),noms[1]+g,r[2])
    else:s.os(noms[2]+g,c,(*b,.048),noms[1]+g,r[2]);s.os(noms[3]+g,(*b,.048),(b[0]+.07,b[1],.02),noms[2]+g,r[3])
FO,SO,CL,NO,CH_=A(.260,.190,.120),A(.036,.029,.025),A(.640,.550,.415),A(.015,.013,.012),A(.330,.175,.075)
def peau_(V,N,mat):
    s.u=U;p=reperes_(s,t,Q,V,N,mat,te=(-.46,-.24),tz=(-.70,-.52),zj=.36,zp=.10,xc=1.16);st=meches(p,t,(-.10,0,-1),.0,.84,95);h,te,mb,f1,f2,f3,lx,lz=p.h,p.te,p.mb,p.f1,p.f2,p.f3,p.lx,p.lz;w=(1-te)*(1-mb);z=p.z;al=np.abs(p.ly);lh=np.interp(lx,t.X,t.TO);qu=p.cu*(z>.24)*ss(.095,.080,p.ay)
    c=np.broadcast_to(FO,(len(V),3)).copy();se=ss(.46,.86,h+.30*(f1-.5)+.16*(f2-.5));c=mel(c,SO,se*w*(.55+.45*ss(.30,.70,st))*.92);c=mel(c,CH_,np.exp(-((h-.50+.22*(f1-.5))/.15)**2)*.45*w);c=mel(c,CL,ss(.36,.10,h+.26*(f1-.5)+.10*p.cou+.5*ss(.38,.28,p.x)*ss(.07,.11,p.ay))*(1-te)*(1-mb)*.90)      # selle sombre, flancs chauds, ventre clair
    ep=(1-te)*np.exp(-(((p.x-.985)/.045)**2+((z-.80)/.13)**2))*ss(.05,.09,p.ay);c=mel(c,CL,ep*.40)                                                             # trait clair derrière l'épaule
    c=mel(c,CH_*1.15,mb*.55);c=mel(c,CL,mb*ss(.10,-.45,N[:,0]*.2+np.sign(p.y)*N[:,1])*.60);c=mel(c,CL,mb*ss(.40,.16,z+.10*(f1-.5))*.45);c=mel(c,SO,mb*ss(.10,-.3,-N[:,0])*ss(.18,.28,z)*ss(.52,.42,z)*(p.x>.8)*.40)
    c=mel(c,FO,qu*.8);c=mel(c,SO,qu*ss(.42,.32,z+.05*(f1-.5))*.92);c=mel(c,SO,qu*ss(.55,-.1,-N[:,0]*-1)*.35*(.4+.6*st))                                          # queue au bout noir
    # tête : masque clair, front et dessus du museau sombres
    ex,ey,ez,er=t.ye;c=mel(c,SO,te*ss(.66,1.0,lz/lh+.26*(f1-.5))*ss(.50,.30,lx)*(.45+.55*ss(.3,.7,st))*.70);c=mel(c,CH_*.95,te*ss(.40,.60,lx)*ss(.02,.10,lz)*.62);c=mel(c,SO,te*ss(.44,.60,lx)*ss(.070,.030,al)*ss(.05,.10,lz)*.40)
    c=mel(c,CL,te*ss(.02,-.10,lz+.05*(f1-.5)-.10*ss(.30,.0,lx)+.18*ss(-.05,-.35,lx))*ss(-.46,-.14,lx+.2*(f1-.5))*.92);c=mel(c,CL,te*np.exp(-(((lx-.395)/.055)**2+((al-.155)/.050)**2+((lz-.330)/.045)**2))*.70);c=mel(c,CL,te*np.exp(-(np.hypot((lx-ex+.10)/2.0,(lz-ez+.12)/1.6)/er)**2)*.45)
    c=mel(c,NO*1.4,te*np.exp(-(np.hypot((lx-ex)/1.28,(lz-ez)/.92)/er)**8)*.96);nz=te*np.exp(-(((lx-.965)/.066)**2+(al/.086)**2+((lz-.066)/.066)**2)**4);c=mel(c,A(.030,.026,.025)*(.8+.4*f2)[:,None],nz*.95);c=mel(c,NO*.7,tache(p,.988,.049,.072,.019)*te*.95)
    li=te*ss(.034,.018,np.abs(lz-np.interp(lx,t.X,LI)+.004))*ss(.30,.36,lx);co_,si_=math.cos(t.an),math.sin(t.an);x0,z0=t.h;bx=x0+(lx-x0)*co_-(lz-z0)*si_;bz=z0+(lx-x0)*si_+(lz-z0)*co_;li=np.maximum(li,te*ss(.034,.018,np.abs(bz-np.interp(bx,t.X,LI)+.022))*ss(.30,.36,bx));c=mel(c,NO*1.6,li*.92);or_=te*ss(.40,.48,lz)*(lx<.12);c=mel(c,SO,or_*ss(.60,.72,lz)*.60);c=mel(c,CH_,or_*.35)
    poil=p.pe*(1-nz);dep=poil*(.0040*(st-.5)*(1-.60*te)*(1-.55*p.bas)*(1+.8*qu)+.0030*(f1-.5)*(1-te))
    c=c*(1-poil+poil*(.62+.76*st))[:,None]*(.86+.28*f2)[:,None];lv=mel(np.broadcast_to(A(.42,.15,.12),(len(V),3)),(.12,.03,.028),ss(.55,.36,lx));c=mel(c,lv*(.8+.4*f2)[:,None],p.gu*(lz<.02)*te);c=mel(c,A(.300,.200,.135),p.gu*(lz>.30)*(lx<.12)*.95);c=mel(c,NO*.6,p.gu*(lx>.88)*(lz>.0)*.95)
    s.u=U*E;return c,dep,(.08+.6*nz)*p.pe,.9*p.pe,sens(p,t,poil*(1-.35*te),(-.10,0,-1),.0,.84)
s.u=U*E
finit(s,'aenocyon',peau_,.80*E,OUT,H>.0045,lambda c:t.loc(c/E)[0]>-.45,tris=34000,rough=.85,ombre=.20,relief=.0016,grain=(110.,220.),iris=(.50,.27,.05),pupille=(1.,1.),teteuv=2.0,uvang=.80,dents=(.78,.68,.50),cb=A(-.22,0,0),post=lambda V:V*E,qual=52,poil=(235.,.56,.0024))
