# Oxydactylus longipes, 1,4 m au garrot. Taille calculée avec les longueurs d'os de Peterson 1904 (humérus 31,5 cm, radius et ulna 44 cm, métacarpe 34,5 cm, fémur 38,2 cm, tibia 43,1 cm, métatarse 35,5 cm) reportées sur le squelette dessiné par Scott (« Large scott oxydactylus », Commons, domaine public) ; crâne mesuré de profil et de dessus sur la planche XI de Peterson (Commons, sans restriction).
# Long cou en S, pattes très fines, deux doigts par patte à petits sabots pointus, sans le coussin des chameaux actuels, pas de bosse. Pelage de guanaco, oreilles, queue et couleurs : supposés.
import sys,os
OUTILS,OUT,H=sys.argv[-3],sys.argv[-2],float(sys.argv[-1]);sys.path[:0]=[os.path.dirname(os.path.abspath(__file__)),OUTILS]
from mammifere import *
import detail_commun as dc
cone0=dc.cone;dc.cone=lambda b,d,l,r,cb,*z:cone0(b,d,l,r,cb,.60,12,7)
E=.98;U=.52;s=Bete(-.10,2.34,.25,-.03,2.18,H,U);deux=(1,-1);SABOT=(0,0,1)
corps=[(.04,1.27,1.10,.06),(.11,1.345,1.060,.105),(.25,1.385,1.030,.140),(.42,1.395,1.025,.150),(.60,1.395,.985,.165),(.78,1.410,.930,.176),(.95,1.430,.888,.178),(1.10,1.430,.870,.162),(1.24,1.385,.895,.138),(1.36,1.31,.96,.110)]
s.chain([tb(*q) for q in corps],k=.045,n=6);cou=[(1.26,0,1.13,.190,.62),(1.40,0,1.150,.138,.66),(1.53,0,1.205,.106,.74),(1.65,0,1.315,.087,.80),(1.75,0,1.465,.077,.84),(1.825,0,1.63,.071,.88),(1.885,0,1.79,.068,.92)];s.chain(cou,k=.045,n=6);Q=axe([(x,0,(t+b)/2,(t-b)/2) for x,t,b,w in corps[:8]]+[c[:4] for c in cou[1:]],8)
ARG,ARD=((.22,.088,1.17),(.405,.112,.870),(.150,.100,.505)),((.21,-.088,1.17),(.360,-.112,.860),(.045,-.100,.520))
AVG,AVD=((1.31,.090,1.03),(1.158,.110,.830),(1.110,.100,.435)),((1.33,-.090,1.03),(1.212,-.110,.825),(1.225,-.100,.440))
BRG,BRD,BVG,BVD=(.185,.100,.105),(.070,-.100,.105),(1.118,.100,.098),(1.250,-.100,.098)
for P in(ARG,ARD):s.membre(P,(.118,.098,.056,.044,.029,.031))
for P in(AVG,AVD):s.membre(P,(.100,.072,.050,.038,.026,.030))
def pied(c,b):                                                   # canon fin, deux doigts à sabot pointu
    x,y,z=b;m=lambda q:tuple(c[i]+(b[i]-c[i])*q for i in range(3));s.chain([(*c,.030),(*m(.22),.0235),(*m(.65),.0215),(*b,.0275)],k=.012,n=5)
    for e in(-1,1):s.chain([(x+.002,y+e*.012,z-.004,.022),(x+.028,y+e*.017,z-.034,.018),(x+.050,y+e*.020,z-.058,.0185)],k=.008,n=4);s.chain([(x+.053,y+e*.020,.034,.0195),(x+.074,y+e*.021,.018,.0195),(x+.104,y+e*.018,.006,.0100)],SABOT,.004,4)
for P,B in((ARG,BRG),(ARD,BRD),(AVG,BVG),(AVD,BVD)):pied(P[2],B)
for P in(ARG,ARD):c=P[2];s.chain([(c[0]+.004,c[1],c[2]+.01,.029),(c[0]-.014,c[1],c[2]+.026,.023),(c[0]-.012,c[1],c[2]+.058,.018)],k=.035)                             # jarret
for y in deux:
    s.ell((.16,y*.070,1.13),(.10,.068,.14),k=.06);s.chain([(.33,y*.100,1.19,.066),(.35,y*.106,1.04,.066)],k=.06)                                                                 # croupe, cuisse
    s.chain([(1.10,y*.080,1.30,.050),(1.21,y*.108,1.16,.072),(1.30,y*.100,1.02,.070)],k=.055);s.chain([(1.150,y*.108,.860,.036),(1.140,y*.106,.900,.036)],k=.05)             # omoplate, coude
    s.chain([(1.34,y*.045,1.15,.085),(1.52,y*.035,1.20,.068),(1.66,y*.028,1.33,.055)],k=.045)
s.chain([(.07,0,1.26,.036),(.010,0,1.215,.029),(-.024,0,1.12,.029),(-.032,0,1.02,.027),(-.030,0,.93,.008)],k=.022,n=6)
# ---------- tête : 0 = articulation de la mâchoire, 1 = bout du nez
t=Tete(s,(1.930,0,1.830),.310,.20,.10,(.0,-.05));L=t.L
X=(.0,.10,.20,.30,.42,.55,.68,.78,.86,.92,.965);TO=(.222,.238,.248,.250,.240,.228,.216,.200,.168,.120,.072);WI=(.150,.175,.200,.206,.165,.122,.100,.092,.092,.086,.064);LI=(-.062,-.066,-.070,-.070,-.066,-.058,-.050,-.046,-.044,-.042,-.040)
t.machoires(X,TO,WI,LI,[(-.02,-.095,-.330,.130),(.10,-.100,-.372,.140),(.25,-.100,-.350,.125),(.42,-.096,-.305,.106),(.58,-.088,-.262,.092),(.72,-.078,-.222,.082),(.83,-.072,-.180,.076),(.90,-.066,-.138,.060)])
for y in deux:t.el((.960,y*.034,.022),(.052,.044,.064),k=.022)                   # lèvre du haut fendue
for y in deux:
    t.ch([(.52,y*.128,.030,.036),(.40,y*.176,.024,.042),(.22,y*.202,.045,.045),(.04,y*.172,.080,.046)],k=.042,n=6);t.ch([(.05,y*.130,-.10,.115),(.09,y*.126,-.22,.105),(.24,y*.112,-.21,.090)],k=.06)      # pommette, muscle de la joue
    t.ch([(.10,y*.105,.150,.105),(-.06,y*.095,.130,.110)],k=.06);t.ch([(.47,y*.136,.180,.026),(.34,y*.172,.190,.028),(.21,y*.176,.165,.030)],k=.045)                       # tempe, arcade
    t.ch([(.985,y*.030,.070,.012),(.950,y*.052,.092,.017),(.900,y*.072,.100,.011)],GUEULE,.012,5,True);t.ch([(.930,y*.038,.124,.018),(.880,y*.064,.126,.020),(.830,y*.076,.104,.018)],k=.024)            # narine en fente
    t.ch([(x,y*float(np.interp(x,X,WI))*.90,float(np.interp(x,X,LI))-.012,r) for x,r in((.20,.055),(.34,.050),(.48,.044),(.60,.036),(.69,.026))],k=.030);t.ch([(.14,y*.176,-.005,.055),(.32,y*.172,-.015,.050),(.50,y*.120,-.012,.042),(.66,y*.092,-.030,.028)],k=.045)      # joue : la bouche ne remonte pas jusqu'à l'oeil
    oreille(s,t.w(-.040,y*.115,.205),A(-.22,y*.46,.90),A(.80,y*.60,0),.128,.029,.0120,.014)
t.el((.20,0,-.06),(.28,.140,.10),k=.03);t.ch([(.06,0,-.14,.080,1.5),(.26,0,-.135,.075,1.4),(.46,0,-.120,.055,1.6),(.62,0,-.100,.042,1.5)],k=.03,bas=True);t.dents([],[.835,.812],.022,.020,5)
t.nar=(.945,.054,.092,.024);t.oeil(.335,.190,.108,.062)
s.chain([(*t.w(.36,0,-.24),.080*L,1.2),(*t.w(.10,0,-.22),.14*L,1.1),(1.895,0,1.735,.062,.9),(1.845,0,1.64,.066,.9)],k=.035)                                                  # gorge
s.d=np.maximum(s.d,-s.ax[2][None,None,:])                                        # sabots posés à plat
# ---------- os (mêmes noms que l'ancien modèle pour la vitrine)
for n in(('bassin',(.25,0,1.17),(.66,0,1.17),'',.19),('torse',(.66,0,1.17),(1.16,0,1.15),'bassin',.22),('cou1',(1.32,0,1.14),(1.60,0,1.265),'torse',.13),('cou2',(1.60,0,1.265),(1.765,0,1.50),'cou1',.09),('cou3',(1.765,0,1.50),(1.895,0,1.81),'cou2',.078),('tete',tuple(t.w(-.06,0,.08)),tuple(t.w(.95,0,.04)),'cou3',.076),('queue1',(.06,0,1.25),(-.02,0,1.13),'bassin',.038),('queue2',(-.02,0,1.13),(-.03,0,.95),'queue1',.035)):s.os(*n)
s.os('machoire',tuple(t.w(.04,0,-.19)),tuple(t.w(.86,0,-.120,True)),'tete',.034);s.os('mandibule',tuple(t.w(.12,.08,-.24,True)),tuple(t.w(.80,.05,-.15,True)),'machoire',.034,True);s.os('joue',tuple(t.w(.0,.16,.03)),tuple(t.w(.38,.15,.0)),'tete',.036,True);s.os('museau',tuple(t.w(.38,.09,.06)),tuple(t.w(.92,.05,.035)),'tete',.034,True);s.os('levre',tuple(t.w(.42,.105,-.092,True)),tuple(t.w(.90,.050,-.070,True)),'machoire',.028,True)
for y,g in((1,'_G'),(-1,'_D')):s.os('oreille'+g,tuple(t.w(-.05,y*.135,.24)),tuple(t.w(-.13,y*.29,.58)),'tete',.028)
for g,P,b,noms,pa,r in(('_G',AVG,BVG,('epaule','avantbras','main'),'torse',(.10,.056,.040)),('_D',AVD,BVD,('epaule','avantbras','main'),'torse',(.10,.056,.040)),('_G',ARG,BRG,('cuisse','jambe','pied'),'bassin',(.125,.064,.042)),('_D',ARD,BRD,('cuisse','jambe','pied'),'bassin',(.125,.064,.042))):
    a,k,c=P;s.os(noms[0]+g,a,k,pa,r[0]);s.os(noms[1]+g,k,c,noms[0]+g,r[1]);s.os(noms[2]+g,c,(b[0]+.03,b[1],.06),noms[1]+g,r[2])
FO,SO,CL,NO,CH_=A(.400,.180,.072),A(.120,.066,.042),A(.720,.610,.480),A(.018,.014,.012),A(.460,.215,.085)
def peau_(V,N,mat):
    s.u=U;p=reperes_(s,t,Q,V,N,mat,te=(-.34,-.14),tz=(-.60,-.48),zj=.84,zp=.11,xc=1.32);st=meches(p,t,(-.15,0,-1),0.,1.24);h,te,mb,f1,f2,f3,lx,lz=p.h,p.te,p.mb,p.f1,p.f2,p.f3,p.lx,p.lz;w=(1-te)*(1-mb);z=p.z;al=np.abs(p.ly);jo=te*ss(.70,.80,al/np.interp(lx,t.X,t.WI))*ss(.78,.70,lx);p.gu=p.gu*(1-jo);p.pe=(1-p.gu)*(1-p.co)
    c=np.broadcast_to(FO,(len(V),3)).copy();c=mel(c,SO,ss(.70,1.05,h+.28*(f1-.5))*.52*w);c=mel(c,CH_,np.exp(-((h-.50+.25*(f3-.5))/.16)**2)*.55*w)
    c=mel(c,CL,ss(.40,.24,h+.16*(f1-.5))*w*(1-p.cou)*ss(.34,.56,p.x)*(1-ss(2.6,1.2,p.JO))*.94);c=mel(c,CL,p.cou*ss(.34,.16,h+.14*(f1-.5))*.92)                                                     # ventre et devant du cou blancs, limite nette comme chez le guanaco
    dd=np.where(p.x>.8,ss(.02,-.03,p.x-1.13-.10*(z-.45)),ss(.02,-.03,p.x-.20-.75*np.maximum(z-.5,0)));dv=ss(.0,-.55,N[:,1]*np.sign(p.y));c=mel(c,CL,mb*np.maximum(dv,.35*dd)*.82);c=mel(c,CL,mb*ss(.70,.40,z+.08*(f1-.5))*.42);c=mel(c,SO,ss(.16,.07,z+.03*(f1-.5))*mb*.60)
    c=mel(c,SO,p.cu*.55*ss(1.16,1.02,z))
    # tête : face gris sombre, lèvres, tour des yeux et gorge clairs
    ex,ey,ez,er=t.ye;lh=np.interp(lx,t.X,t.TO);c=mel(c,SO*1.1,te*ss(.30,.72,lz/lh+.22*(f1-.5))*ss(.02,.30,lx)*.84);c=mel(c,CL,te*ss(-.02,-.18,lz+.06*(f1-.5))*.90);c=mel(c,CL,te*np.exp(-(np.hypot((lx-ex)/2.0,(lz-ez)/1.8)/er)**4)*.72)
    c=mel(c,NO*1.5,te*np.exp(-(np.hypot((lx-ex)/1.30,(lz-ez)/1.10)/er)**6)*.92);c=mel(c,CL,te*ss(.80,.88,lx)*ss(.06,-.02,lz)*.85);nz=te*ss(.900,.955,lx+.06*(f1-.5))*ss(.020,.055,lz);c=mel(c,A(.060,.044,.038)*(.7+.6*f2)[:,None],nz*.92);c=mel(c,NO,tache(p,.945,.054,.092,.022)*te*.95)
    li=te*ss(.022,.008,np.abs(lz-np.interp(lx,t.X,LI)))*ss(.72,.78,lx);c=mel(c,NO*1.8,li*.6);poil=p.pe*(1-nz);la=1+1.1*p.cou+.7*ss(.55,.9,h)*w;dep=poil*(.0046*(st-.5)*(1-.40*te)*la*(1+.8*p.cu)*(1-.45*mb)+.005*(f1-.5)*(1-te))+plis(p,U*.7,.070,.35)
    c=c*(1-poil+poil*(.66+.68*st))[:,None]*(.86+.28*f2)[:,None];lv=mel(np.broadcast_to(A(.40,.15,.12),(len(V),3)),(.12,.03,.028),ss(.45,.18,lx));c=mel(c,lv*(.8+.4*f2)[:,None],p.gu*(lz<.02)*te);c=mel(c,A(.260,.160,.115),p.gu*(lz>.15)*(lx<.2)*.95);c=mel(c,NO*.6,p.gu*(lx>.86)*(lz>.03)*.95)
    ks=mel(np.broadcast_to(A(.060,.045,.036),(len(V),3)),A(.026,.020,.016),f1);c=c*(1-p.co[:,None])+ks*(.7+.6*f2)[:,None]*p.co[:,None]
    s.u=U*E;return c,dep,(.10+.4*nz)*p.pe,.9*p.pe
s.u=U*E
finit(s,'oxydactylus',peau_,1.0*E,OUT,H>.0062,lambda c:t.loc(c/E)[0]>-.24,tris=34000,rough=.80,ombre=.24,relief=.0018,grain=(110.,220.),iris=(.060,.028,.014),pupille=(1.5,.6),teteuv=2.1,uvang=.80,dents=(.70,.60,.42),cb=A(-.30,0,0),post=lambda V:V*E)
