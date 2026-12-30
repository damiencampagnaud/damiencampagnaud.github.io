# Smilodon fatalis, 1 m au garrot. Silhouette, dos descendant, pattes et queue courte mesurés sur le squelette de Rancho La Brea de l'AMNH (« Smilodon fatalis skeletal mount », Commons, sans restriction) ; crâne et canines mesurés de profil et de face sur les photos de James St. John (Commons, CC BY 2.0).
# Avant-train très épais, cou long et musclé, canines aplaties qui dépassent d'environ 14 cm, menton haut et étroit qui passe entre elles. Coude au ras du poitrail, avant-bras épais, poignet court, larges pattes aux griffes rentrées : comme les grands félins actuels. Taches, couleurs, oreilles, truffe et lèvres : supposées (aucune peau conservée).
import sys,os
OUTILS,OUT,H=sys.argv[-3],sys.argv[-2],float(sys.argv[-1]);sys.path[:0]=[os.path.dirname(os.path.abspath(__file__)),OUTILS]
from mammifere import *
import detail_commun as dc
cone0=dc.cone;dc.cone=lambda b,d,l,r,cb,*z:cone0(b,d,l,r,cb,.56,18,14) if r>.01 else cone0(b,d,l,r,cb,.85,*((3,4) if r<.0015 else (10,6)))
E=1.;U=.44;s=Bete(-.16,1.74,.34,-.02,1.25,H,U);deux=(1,-1);CRIN=(0,1,0)
corps=[(.05,.800,.62,.075),(.14,.875,.600,.125),(.26,.915,.595,.150),(.40,.930,.585,.150),(.55,.945,.560,.160),(.70,.965,.530,.180),(.85,.985,.490,.210),(.98,.985,.480,.220),(1.08,.970,.505,.208),(1.17,.960,.570,.180)]
s.chain([tb(x,t,b,w) for x,t,b,w in corps],k=.04,n=6);cou=[(1.10,0,.780,.200,.88),(1.20,0,.858,.184,.92),(1.30,0,.925,.152,.96),(1.38,0,.975,.135,1.0)];s.chain(cou,k=.045,n=6);Q=axe([(x,0,(t+b)/2,(t-b)/2) for x,t,b,w in corps[:9]]+[c[:4] for c in cou[1:]]+[(1.54,0,1.02,.15)],8)
ARG,ARD=((.17,.095,.755),(.350,.140,.475),(.205,.130,.215)),((.17,-.095,.755),(.275,-.140,.445),(.045,-.130,.255))
AVG,AVD=((1.085,.130,.665),(.985,.158,.440),(1.085,.128,.180)),((1.080,-.130,.665),(.912,-.160,.445),(.955,-.128,.170))      # coude au ras du poitrail, avant-bras presque droit
BG,BD=(1.128,.128),(.992,-.128)                                                                                              # appuis des pattes avant
for P in(ARG,ARD):s.membre(P,(.140,.112,.070,.060,.046,.045))
for P in(AVG,AVD):s.membre(P,(.128,.112,.082,.086,.058,.044))
for y in deux:
    s.ell((.17,y*.085,.735),(.115,.075,.130),k=.06);s.chain([(.34,y*.105,.80,.075),(.35,y*.118,.66,.078)],k=.11)                                            # croupe, cuisse
    P=AVG if y>0 else AVD;S_,E_,W_=[A(*q) for q in P];m=lambda a,b,q,*d:tuple(a+(b-a)*q+A(*(d or (0,0,0))))
    s.chain([(.930,y*.070,.950,.040),(1.000,y*.125,.830,.070),(1.085,y*.150,.690,.085)],k=.028)                                                              # omoplate
    s.chain([(.850,y*.120,.760,.055),(*m(S_,E_,.45,-.085,y*.020,.045),.066),(*m(S_,E_,.92,-.045,y*.016,.030),.046)],k=.030);s.chain([(*m(S_,E_,.10,.030,y*.025,0),.080),(*m(S_,E_,.55,.030,y*.024,0),.062),(*m(S_,E_,.95,.020,y*.010,-.010),.044)],k=.028)      # triceps, biceps
    s.ell(tuple(E_+A(-.074,y*.004,.030)),(.036,.030,.044),k=.020)                                                                                              # pointe du coude
    s.chain([(*m(E_,W_,.06,.022,y*.014,0),.056),(*m(E_,W_,.34,.026,y*.014,0),.062),(*m(E_,W_,.74,.006,0,0),.038)],k=.025)                                       # muscles de l'avant-bras
    s.chain([(1.10,y*.075,.72,.085),(1.13,y*.060,.62,.070)],k=.05);s.chain([(1.10,y*.075,.90,.075),(1.24,y*.070,.94,.070),(1.36,y*.060,1.00,.062)],k=.05)      # poitrail, muscles du cou
s.chain([(1.12,0,.66,.100),(1.06,0,.565,.080),(.90,0,.545,.070)],k=.06)
def patte_f(c,b,co,r,w,h,l):                                      # large patte de félin, posée à plat : quatre doigts serrés et bombés, griffes presque rentrées ; r : poignet ou cheville
    c=A(*c);y=np.sign(b[1]);cap=.06*y;d=A(math.cos(cap),math.sin(cap),0);o=A(-d[1],d[0],0);B=A(*b,0);m=lambda q:c+(A(b[0],b[1],h*.72)-c)*q
    s.chain([(*c,r,1.06),(*m(.5),r*.98,1.10),(*m(1.),r*1.10,1.25)],k=.025,n=5);s.ell(tuple(B+d*l*.10+A(0,0,h*.42)),(l*.72,w*.86,h*.42),k=.02,rot=np.stack([d,o,A(0,0,1)],1))      # paume et gros coussinet
    for i in(-1.5,-.5,.5,1.5):
        a=i*.07;e=d*math.cos(a)+o*math.sin(a);q=1. if abs(i)<1 else .86;p=lambda t,z,r_:(*(B+o*i*w*.53+e*l*t*q+A(0,0,max(z*h,r_*w))),r_*w)
        s.chain([p(-.30,.66,.32),p(.20,.72,.34),p(.62,.60,.35),p(.95,.40,.33),p(1.10,.30,.25)],k=.004,n=5);s.griffes.append((co,A(*p(1.10,.36,.2)[:3]),e+A(0,0,-.35),w*.30,w*.075,A(0,0,-.45)))
for P,b,co in((AVG,BG,'main_G'),(AVD,BD,'main_D')):
    c=A(*P[2]);y=np.sign(b[1]);patte_f(c,b,co,.046,.068,.090,.070);s.ell(tuple(c+A(-.040,y*.006,-.012)),(.016,.018,.022),k=.02)                                # coussinet du poignet
    q=c+A(.022,-y*.046,-.034);s.chain([(*(q+A(-.01,y*.012,.020)),.020),(*q,.019),(*(q+A(.014,0,-.018)),.014)],k=.012,n=4);s.griffes.append((co,q+A(.016,0,-.020),A(.7,0,-.7),.020,.005,A(-.1,0,-.35)))      # pouce et sa griffe
for P,b,co in((ARG,(.262,.130),'pied_G'),(ARD,(.080,-.130),'pied_D')):
    c=P[2];patte_f(c,b,co,.041,.056,.074,.064);s.chain([(c[0],c[1],c[2],.036),(c[0]-.024,c[1],c[2]+.022,.024),(c[0]-.024,c[1],c[2]+.060,.015)],k=.03)            # talon
s.chain([(.09,0,.800,.056),(.03,0,.775,.042),(-.03,0,.715,.033),(-.065,0,.635,.030),(-.075,0,.560,.028),(-.070,0,.500,.016)],k=.035,n=6)
# ---------- tête : 0 = articulation de la mâchoire, 1 = bout du nez
t=Tete(s,(1.420,0,.945),.250,.12,.20,(.0,-.05));L=t.L;Ep=1.5;NX,NZ=.985,.245      # NX, NZ : truffe
X=(.0,.15,.30,.42,.54,.64,.73,.81,.875);TO=(.700,.715,.700,.630,.535,.475,.425,.380,.330);WI=(.400,.415,.385,.335,.298,.270,.246,.215,.165);LI=(-.130,-.130,-.130,-.135,-.145,-.155,-.150,-.120,-.075)
t.machoires(X,TO,WI,LI,[(.05,-.14,-.40,.300),(.20,-.15,-.42,.270),(.36,-.155,-.42,.225),(.50,-.165,-.43,.192),(.62,-.165,-.445,.178),(.71,-.150,-.44,.168),(.770,-.130,-.385,.150)],Ep,.40,lambda x:float(np.interp(x,(.42,.64,.80),(1.,.68,.60))))
for y in deux:t.ch([(x_,y*q_,-.265,.090) for x_,q_ in((.42,.170),(.54,.130),(.66,.100),(.76,.075))],k=.05,bas=True)
t.el((1.93,0,.10),(.97,1.5,1.5),k=.06,cut=True)                  # devant du museau presque droit, pas en boule
t.ch([(.44,0,.505,.085,1.9),(.58,0,.430,.082,1.75),(.72,0,.368,.080,1.62),(.85,0,.318,.076,1.55),(.92,0,.292,.070,1.50)],k=.030,n=6)      # chanfrein large et plat, jusqu'à la truffe
t.ch([(.928,-.088,.262,.044),(.945,-.045,.272,.056),(.950,0,.274,.058),(.945,.045,.272,.056),(.928,.088,.262,.044)],k=.016,n=5);t.ch([(.948,0,.250,.056,1.25),(.944,0,.185,.050,.95),(.940,0,.130,.040,.8)],k=.018,n=5)      # truffe en triangle
for y in deux:
    t.ch([(.36,y*.330,.150,.085),(.18,y*.395,.110,.120),(-.03,y*.395,.090,.135),(-.22,y*.300,.110,.130)],k=.09,n=6);t.ch([(.20,y*.310,-.10,.120),(.07,y*.350,-.19,.150),(-.04,y*.320,-.28,.120)],k=.07,n=6)      # pommette, masséter
    t.ch([(.14,y*.180,.520,.195),(-.16,y*.170,.510,.200),(-.42,y*.090,.440,.185)],k=.10)                                                                     # muscles de la tempe
    t.ch([(.575,y*.145,.455,.052),(.500,y*.225,.515,.066),(.390,y*.300,.505,.068),(.285,y*.345,.420,.058)],k=.045)                                             # arcade de l'oeil
    t.ch([(.888,y*.084,.030,.094),(.845,y*.150,.018,.130),(.745,y*.196,.030,.130),(.620,y*.215,.060,.095)],k=.014)                                             # coussins des moustaches
    t.ch([(.770,y*.215,-.090,.062),(.755,y*.218,-.125,.050)],k=.045)                                                                                         # gaine de la canine
    t.ch([(1.008,y*.040,.216,.024),(.988,y*.070,.220,.027),(.957,y*.106,.238,.021),(.925,y*.128,.262,.010)],GUEULE,.008,6,True)                             # narine en virgule
    s.dents.append(('tete',t.w(.765,y*.205,-.020),t.R@A(-.06,y*.035,-1.),.70*L,.084*L))
    for i,(x,yy) in enumerate(((.925,.030),(.912,.078),(.885,.122))):s.dents.append(('tete',t.w(x,y*yy,-.040),t.R@A(-.10,0,-1.),(.044+.012*i)*L,(.030+.006*i)*L));s.dents.append(('machoire',t.w(x-.095,y*yy*.72,-.112,True),t.R@A(.06,0,1.),(.036+.010*i)*L,.026*L))
    for x,l_,r_ in((.64,.085,.050),(.53,.095,.062)):s.dents.append(('tete',t.w(x,y*.190,-.115),t.R@A(-.05,0,-1.),l_*L,r_*L));s.dents.append(('machoire',t.w(x-.03,y*.140,-.190,True),t.R@A(0,0,1.),l_*L,r_*L))
    oreille(s,t.w(-.14,y*.350,.560),A(-.32,y*.70,.68),A(.80,y*.55,.05),.082,.038,.018)
t.ch([(.10,0,.660,.080),(-.20,0,.650,.085),(-.42,0,.540,.095),(-.60,0,.370,.090)],k=.08,n=6)                                      # crête du crâne
t.ch([(1.000,0,.115,.010),(.990,0,.040,.013),(.975,0,-.060,.014)],k=.012,cut=True);t.nar=(.992,.060,.226,.026);t.oeil(.470,.283,.385,.070,.80);ex,ey,ez,er=t.ye      # sillon sous la truffe, yeux
for y in deux:t.ch([(ex+(a*math.cos(.8)+b*math.sin(.8))*er,y*(ey+(b*math.cos(.8)-a*math.sin(.8))*er),ez+(c-.20*a)*er,q*er) for a,b,c,q in((-1.30,-.52,.18,.26),(-.70,-.24,.62,.32),(.10,-.24,.74,.34),(.95,-.55,.42,.30),(1.45,-.95,.0,.24))],k=.30*er)
for y in deux:                                                   # moustaches
    for i,(x,z,a) in enumerate(((.88,.070,-.30),(.84,.030,-.16),(.78,.070,-.06),(.80,-.030,-.02),(.73,.010,.10))):s.dents.append(('tete',t.w(x,y*.262,z),t.R@A(-.42-.05*i,y*.95,-a*.5),(.58-.05*i)*L,.0042*L))
s.chain([(*t.w(.25,0,-.30),.10*L,1.5),(*t.w(.0,0,-.26),.22*L,1.3),(1.33,0,.880,.085),(1.21,0,.770,.105)],k=.04)                    # gorge
def fz(x0,x1,y0=9.):return lambda P:ss(x0-.05,x0+.05,P[:,0])*ss(x1+.05,x1-.05,P[:,0])*(np.abs(P[:,1])<y0)
tz=lambda P:t.loc(P);ampl=lambda P:(.006*ss(.62,.50,P[:,2])*ss(.40,.48,P[:,2])*ss(.40,.50,P[:,0])*ss(1.02,.94,P[:,0])+.0032*ss(1.06,1.16,P[:,0])*ss(.98,.80,P[:,2])+.004*ss(-.02,-.05,P[:,0])*ss(.68,.56,P[:,2]))*(ss(-.10,-.45,tz(P)[0]))      # poil un peu plus long : ventre, cou, bout de la queue
fourrure(s,[((-.55,0,-.85),lambda P:ss(.9,1.1,P[:,0])),((-.8,0,-.6),lambda P:ss(1.1,.9,P[:,0]))],ampl,.075,.024)
s.d=np.maximum(s.d,-s.ax[2][None,None,:])                                        # pattes posées à plat
# ---------- os (mêmes noms que l'ancien modèle pour la vitrine)
for n in(('bassin',(.16,0,.75),(.50,0,.76),'',.17),('torse',(.50,0,.76),(1.02,0,.76),'bassin',.21),('cou',(1.12,0,.79),(1.38,0,.965),'torse',.145),('tete',tuple(t.w(-.30,0,.25)),tuple(t.w(.90,0,.10)),'cou',.085),('queue',(.04,0,.78),(-.07,0,.55),'bassin',.045)):s.os(*n)
s.os('machoire',tuple(t.w(.05,0,-.22)),tuple(t.w(.84,0,-.30,True)),'tete',.032);s.os('mandibule',tuple(t.w(.14,.20,-.30,True)),tuple(t.w(.76,.10,-.30,True)),'machoire',.032,True);s.os('joue',tuple(t.w(.0,.36,.05)),tuple(t.w(.36,.33,.05)),'tete',.036,True);s.os('museau',tuple(t.w(.46,.17,.10)),tuple(t.w(.93,.13,.06)),'tete',.036,True);s.os('levre',tuple(t.w(.52,.17,-.215,True)),tuple(t.w(.91,.07,-.185,True)),'machoire',.022,True);s.os('palais',tuple(t.w(.52,.0,-.09)),tuple(t.w(.90,.0,-.08)),'tete',.030);s.os('babine',tuple(t.w(.60,.20,-.10)),tuple(t.w(.90,.13,-.10)),'tete',.024,True)
for y,g in((1,'_G'),(-1,'_D')):s.os('oreille'+g,tuple(t.w(-.12,y*.36,.70)),tuple(t.w(-.20,y*.52,.96)),'tete',.024)
for g,P,b,noms,pa,r in(('_G',AVG,BG,('epaule','avantbras','main'),'torse',(.11,.068,.062)),('_D',AVD,BD,('epaule','avantbras','main'),'torse',(.11,.068,.062)),('_G',ARG,(.262,.130),('cuisse','jambe','tarse','pied'),'bassin',(.13,.070,.045,.055)),('_D',ARD,(.080,-.130),('cuisse','jambe','tarse','pied'),'bassin',(.13,.070,.045,.055))):
    a,k,c=P;s.os(noms[0]+g,a,k,pa,r[0]);s.os(noms[1]+g,k,c,noms[0]+g,r[1])
    if len(noms)==3:s.os(noms[2]+g,c,(b[0]+.07,b[1],.03),noms[1]+g,r[2])
    else:s.os(noms[2]+g,c,(*b,.055),noms[1]+g,r[2]);s.os(noms[3]+g,(*b,.055),(b[0]+.08,b[1],.02),noms[2]+g,r[3])
FO,SO,CL,NO,CH_=A(.440,.215,.072),A(.040,.022,.013),A(.730,.590,.410),A(.016,.012,.010),A(.300,.130,.042)
def peau_(V,N,mat):
    s.u=U;p=reperes_(s,t,Q,V,N,mat,te=(-.80,-.50),tz=(-.80,-.62),zj=.34,zp=.10,xc=1.17);p.gu=np.where((p.lz>.38)&(p.lz<.66)&(p.lx<.2),0,p.gu);p.pe=(1-p.gu)*(1-p.co);st=meches(p,t,(-.3,0,-1),.02,.79,130);h,te,mb,f1,f2,f3,lx,lz=p.h,p.te,p.mb,p.f1,p.f2,p.f3,p.lx,p.lz;w=(1-te)*(1-mb);z=p.z;al=np.abs(p.ly);lh=np.interp(lx,t.X,t.TO)
    c=np.broadcast_to(FO,(len(V),3)).copy();c=mel(c,CH_,ss(.60,1.0,h+.34*(f1-.5))*.72*w);cl=ss(.30,.05,h+.26*(f1-.5)+.16*p.cou+.5*np.maximum(ss(.76,.82,p.x)*ss(.12,.16,p.ay),ss(.52,.42,p.x)*ss(.07,.10,p.ay))*(1-p.cou))*(1-te)*(1-mb);c=mel(c,CL,cl*.82);c=mel(c,CL,mb*ss(.10,-.45,N[:,0]*.2+np.sign(p.y)*N[:,1])*.34)      # dedans des pattes clair
    # taches : rosettes ouvertes sur les flancs, pleines sur les pattes, petites sur la tête
    b_=.074;an_=np.arctan2(z-np.interp(p.x,Q[:,0],Q[:,2]),p.ay+1e-4);q=np.stack([.80*p.arc,.19*an_,.5*b_+0*z],1)+.016*(np.stack([p.n(16,3,61),p.n(16,3,62),.5+0*z],1)-.5);d,k=centres(q/b_+A(0,37,0)*(p.sg>0)[:,None],31,.50);an=p.n(38,2,64);d=d*(.90+.30*k)+.20*(an-.5);ro=ss(.13,.21,d)*ss(.40,.33,d)*ss(.36,.46,p.n(30,2,65)+.10*k);co=(1-te)*(1-mb)*ss(.12,.34,h);c=mel(c,CH_*.8,ss(.36,.24,d)*co*.60);c=mel(c,SO,ro*co*.86)
    d,k=centres(V*A(.8,.8,1.15)/.040,33,.50);c=mel(c,SO,ss(.36,.26,d+.34*(p.n(48,2,66)-.5)+.08*k)*np.maximum(mb*ss(.05,.13,z),p.cu*(z>.42)*.9)*(1-te)*.80);c=mel(c,SO,p.cu*ss(.60,.54,z)*(z>.42)*.9);c=mel(c,SO,ss(.022,.008,p.ay+.014*(f1-.5))*ss(.86,.97,h)*w*.60)
    d,k=centres(V/.021,35,.60);c=mel(c,SO,ss(.38,.27,d)*te*ss(.42,.60,lz/lh)*ss(.62,.42,lx)*ss(.76,.70,lz)*.85)
    ex,ey,ez,er=t.ye;c=mel(c,CL,te*ss(.05,-.16,lz+.10*(f1-.5)-.20*ss(.1,-.5,lx))*ss(-.30,.16,lx+.3*(f1-.5))*.85);c=mel(c,CL,te*np.exp(-(np.hypot((lx-ex-.05)/2.0,(lz-ez+.05)/1.7)/er)**4)*.38)
    ra=pli((lz+.45*lx+.03*(f1-.5))/.135,.20)*ss(.16,.24,al)*ss(.40,.26,lx)*ss(-.30,-.15,lx)*ss(.26,.16,lz)*ss(-.24,-.12,lz);c=mel(c,SO,te*ra*.80)                                    # raies de la joue
    c=mel(c,NO*1.4,te*np.exp(-(np.hypot((lx-ex)/1.12,(lz-ez)/.86)/er)**8)*.96);la=te*np.exp(-((al-np.interp(lx,(.5,.62,.80),(.225,.19,.20)))/.030)**2)*ss(.50,.56,lx)*ss(.80,.68,lx)*ss(-.02,.06,lz)*ss(.34,.26,lz);c=mel(c,SO,la*.65)                 # larmier
    ba=te*ss(.50,.64,lx)*ss(.170,.095,lz+.05*(f2-.5))*ss(-.9,.2,N@(t.R@A(1,0,0))+.9);c=mel(c,CL*1.10,ba*.88)                                                     # babines blanches
    se=lambda a,b:(lambda P,a,v:np.linalg.norm(P-a-np.clip((P-a)@v/(v@v),0,1)[:,None]*v,axis=1))(np.stack([lx,al,lz],1),A(*a),A(*b)-A(*a));c=mel(c,SO,te*ss(.034,.012,np.minimum(se((ex+.085,ey-.070,ez-.045),(.640,.185,.270)),se((.640,.185,.270),(.700,.215,.170))))*.80)      # larmier
    c=mel(c,CL,te*ss(.075,.030,se((ex-.02,ey-.03,ez+.135),(ex+.09,ey-.09,ez+.115)))*.55)                                                                       # tache claire au-dessus de l'oeil
    lt=np.interp(lz,(.105,.150,.220,.275,.325,.345),(.006,.030,.092,.118,.108,.080));nz=te*ss(.012,-.012,al-lt)*ss(.905,.925,lx+.10*(.33-lz))*ss(.105,.120,lz)*ss(.350,.328,lz);c=mel(c,A(.255,.115,.088)*(.8+.4*f2)[:,None],nz*.96);c=mel(c,NO*1.5,te*ss(.022,.004,np.abs(al-lt))*(nz>.02)*.75);c=mel(c,NO,np.maximum(tache(p,.992,.060,.226,.026),tache(p,.955,.104,.242,.020))*te*.95);c=mel(c,NO*1.6,te*ss(.020,.007,al)*ss(.90,.93,lx)*ss(.13,.11,lz)*.85)
    li=te*ss(.026,.010,np.abs(lz-np.interp(lx,t.X,LI)))*ss(.42,.48,lx);c=mel(c,NO*2,li*.80);rg=(lz+.10*lx)/.056;c=mel(c,NO*1.4,te*pli(rg,.27)*pli((lx+.028*np.round(rg))/.070,.24)*ss(.64,.69,lx)*ss(.92,.88,lx)*ss(.125,.10,lz)*ss(-.095,-.06,lz)*.85)
    jx,jz=t.h;X_=jx+(lx-jx)*math.cos(t.an)-(lz-jz)*math.sin(t.an);Z_=jz+(lx-jx)*math.sin(t.an)+(lz-jz)*math.cos(t.an);c=mel(c,NO*2.2,te*ss(.034,.014,np.abs(Z_-np.interp(X_,t.X,LI)+.026*Ep))*ss(.40,.46,X_)*ss(-.02,-.10,lz)*.85)      # lèvre du bas sombre
    poil=p.pe*(1-nz);long_=ss(1.06,1.18,p.x)*ss(.98,.80,z)*(1-te);dep=poil*(.0028*(st-.5)*(1-.45*te)*(1+1.1*long_+.8*p.cu)+.0035*(f1-.5)*(1-te))+plis(p,U*.55,.060,.40)
    c=c*(1-poil+poil*(.68+.64*st))[:,None]*(.86+.28*f2)[:,None];lv=mel(np.broadcast_to(A(.42,.15,.12),(len(V),3)),(.12,.03,.028),ss(.62,.42,lx));c=mel(c,lv*(.8+.4*f2)[:,None],p.gu*(lz<.02)*te);or_=p.gu*(lz>.40)*(lx<.2);c=mel(c,mel(np.broadcast_to(A(.62,.47,.34),(len(V),3)),(.085,.045,.032),ss(.84,.68,lz)),or_*.95);c=mel(c,NO*.6,p.gu*(lx>.9)*(lz>NZ-.12)*.95)
    s.u=U*E;return c,dep,(.08+.6*nz)*p.pe,.9*p.pe,sens(p,t,poil*(1-.35*te),(-.3,0,-1),.02,.79)
def poids_(v,W,noms):                                            # le crâne suit la tête d'un bloc, la mâchoire du bas pivote sur son articulation : sinon l'oeil ressort et les molaires percent la joue
    lx,ly,lz=t.loc(v);ay=np.abs(ly);k={n:i for i,n in enumerate(noms)};f=np.arctan2(-(lz+.05),lx)
    lo,hi=np.interp(lx,(.20,.46),(.10,.30)),np.interp(lx,(.20,.46),(.75,.36));mi=np.interp(lx,t.X,LI)-.015-.10*lx
    ba=np.clip((f-lo)/(hi-lo),0,1);ba=np.where(lx>.46,(lz<mi)*1.,ba*ba*(3-2*ba))*ss(-.02,.16,lx)*ss(1.75,1.15,f)
    te=np.maximum(ss(-.72,-.18,lx+.6*np.minimum(lz+.12,0)),ba);or_=ss(.66,.76,lz)*ss(.30,.36,ay)*ss(.08,.0,lx)*ss(-.45,-.36,lx)
    O=np.zeros_like(W);O[:,k['oreille_G']],O[:,k['oreille_D']]=or_*(ly>0),or_*(ly<0);T=np.zeros_like(W);T[:,k['machoire']]=ba;T[:,k['tete']]=1-ba
    tete_=[k[n] for n in k if n.split('_')[0] in('tete','machoire','mandibule','joue','museau','levre','palais','babine','oreille')];C=W.copy();C[:,tete_]=0;q=C.sum(1);C[:,k['cou']]+=np.where(q<.05,1,0);C/=C.sum(1,keepdims=True);loin=lx<-.75;W2=C*(1-te)[:,None]+T*te[:,None]
    W2=W2*(1-or_)[:,None]+O;return np.where((loin|(lx<-.95))[:,None],C,W2)
s.u=U*E
finit(s,'smilodon',peau_,.80*E,OUT,H>.0045,lambda c:t.loc(c/E)[0]>-.85,tris=34000,rough=.80,ombre=.20,relief=.0016,grain=(110.,220.),iris=(.52,.26,.035),pupille=(1.,1.),teteuv=2.0,uvang=.80,dents=(.78,.66,.46),cb=A(-.28,0,0),poids=poids_,post=lambda V:V*E,qual=52)
