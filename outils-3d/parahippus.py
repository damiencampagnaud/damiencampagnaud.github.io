# Parahippus, 1 m au garrot. Silhouette et pattes d'après le squelette du musée de Floride (« Parahippus leonensis FLMNH », Commons, CC BY 4.0) ; crâne mesuré de profil sur « Parahippus Cognatus » (Commons, CC BY-SA 2.0) ; pied sur les planches de l'Encyclopædia Britannica de 1911 (domaine public).
# Petit cheval à grosse tête et joue profonde, encolure droite, un grand sabot par patte et deux petits doigts de côté. Pelage sable, raie du dos, barres aux pattes, crinière dressée, oreilles et couleurs : supposés (modèle : chevaux sauvages actuels).
import sys,os
OUTILS,OUT,H=sys.argv[-3],sys.argv[-2],float(sys.argv[-1]);sys.path[:0]=[os.path.dirname(os.path.abspath(__file__)),OUTILS]
from mammifere import *
import detail_commun as dc
cone0=dc.cone;dc.cone=lambda b,d,l,r,cb,*z:cone0(b,d,l,r,cb,.60,12,7)
E=.77;U=.58;s=Bete(-.12,2.30,.34,-.03,1.92,H,U);deux=(1,-1);CRIN=(0,1,0);SABOT=(0,0,1)
corps=[(.03,1.08,.93,.070),(.10,1.18,.90,.115),(.22,1.235,.875,.150),(.38,1.250,.840,.168),(.56,1.238,.800,.180),(.74,1.234,.765,.186),(.92,1.240,.738,.182),(1.08,1.285,.725,.166),(1.20,1.30,.745,.150),(1.30,1.28,.81,.125),(1.37,1.25,.90,.100)]
s.chain([tb(*q) for q in corps],k=.045,n=6);cou=[(1.29,0,1.09,.175,.62),(1.43,0,1.185,.160,.60),(1.57,0,1.29,.155,.55),(1.68,0,1.42,.130,.58),(1.77,0,1.54,.112,.66)];s.chain(cou,k=.05,n=6);Q=axe([(x,0,(t+b)/2,(t-b)/2) for x,t,b,w in corps[:9]]+[c[:4] for c in cou[1:]],8)
ARG,ARD=((.20,.105,1.00),(.365,.130,.790),(.140,.115,.515)),((.19,-.105,1.00),(.325,-.130,.780),(.035,-.115,.530))
AVG,AVD=((1.27,.100,.97),(1.135,.130,.775),(1.145,.118,.420)),((1.29,-.100,.97),(1.195,-.130,.765),(1.235,-.118,.425))
BRG,BRD,BVG,BVD=(.185,.120,.145),(.070,-.120,.145),(1.150,.125,.140),(1.255,-.125,.140)
for P in(ARG,ARD):s.membre(P,(.125,.108,.072,.056,.036,.037))
for P in(AVG,AVD):s.membre(P,(.095,.078,.060,.050,.034,.036))
def pied(c,b):                                                   # canon, boulet, paturon et grand sabot ; deux petits doigts qui ne portent presque plus
    x,y,z=b;m=lambda q:tuple(c[i]+(b[i]-c[i])*q for i in range(3));s.chain([(*c,.037),(*m(.25),.030),(*m(.65),.028),(*b,.035)],k=.015,n=5);s.chain([(*b,.034),(x+.022,y,z-.040,.029),(x+.042,y,z-.072,.031)],k=.012,n=4)
    s.chain([(x+.046,y,.066,.033),(x+.060,y,.036,.041),(x+.068,y,.004,.047)],SABOT,.006,4)
    for e in(-1,1):s.chain([(x-.016,y+e*.026,z+.045,.013),(x-.010,y+e*.042,z-.012,.0165),(x-.002,y+e*.050,z-.052,.0145)],k=.005,n=4);s.chain([(x+.002,y+e*.052,z-.064,.0165),(x+.013,y+e*.054,z-.098,.0175)],SABOT,.002,3)
for P,B in((ARG,BRG),(ARD,BRD),(AVG,BVG),(AVD,BVD)):pied(P[2],B)
for P in(ARG,ARD):c=P[2];s.chain([(c[0]+.005,c[1],c[2]+.01,.034),(c[0]-.020,c[1],c[2]+.030,.026),(c[0]-.018,c[1],c[2]+.064,.022)],k=.035)                             # jarret
for y in deux:
    s.ell((.14,y*.080,1.01),(.095,.072,.16),k=.06);s.chain([(.32,y*.112,1.06,.070),(.34,y*.122,.92,.066)],k=.06)                                                                   # croupe, cuisse
    s.chain([(1.10,y*.085,1.18,.055),(1.19,y*.112,1.05,.070),(1.25,y*.108,.93,.062)],k=.07);s.chain([(1.125,y*.128,.790,.044),(1.105,y*.124,.820,.034)],k=.05)                # omoplate, coude
    s.chain([(1.33,y*.050,1.14,.080),(1.52,y*.050,1.27,.075),(1.68,y*.045,1.45,.060)],k=.05)
s.chain([(.06,0,1.07,.042),(.0,0,1.02,.036),(-.035,0,.90,.036),(-.046,0,.74,.044),(-.046,0,.58,.040),(-.038,0,.45,.010)],CRIN,.022,6)
# ---------- tête : 0 = articulation de la mâchoire, 1 = bout du nez
t=Tete(s,(1.850,0,1.585),.415,.74,.10,(.0,-.05));L=t.L
X=(.0,.10,.20,.30,.42,.55,.68,.78,.86,.92,.965);TO=(.225,.240,.248,.250,.248,.236,.222,.214,.206,.182,.128);WI=(.140,.156,.170,.162,.134,.114,.106,.108,.114,.108,.084);LI=(-.052,-.055,-.058,-.060,-.058,-.054,-.050,-.046,-.042,-.038,-.035)
t.machoires(X,TO,WI,LI,[(-.02,-.085,-.350,.122),(.10,-.088,-.392,.134),(.25,-.088,-.368,.120),(.42,-.084,-.318,.100),(.58,-.080,-.262,.090),(.72,-.074,-.214,.086),(.83,-.068,-.172,.084),(.90,-.062,-.132,.068)])
t.el((.955,0,.035),(.050,.075,.074),k=.04)                                       # lèvre du haut
for y in deux:
    t.ch([(.46,y*.124,.030,.034),(.32,y*.160,.030,.038),(.16,y*.170,.060,.040),(.03,y*.155,.090,.042)],k=.040,n=6);t.ch([(.05,y*.125,-.10,.115),(.09,y*.122,-.24,.110),(.24,y*.108,-.23,.095)],k=.06)      # pommette, grande joue plate
    t.ch([(.10,y*.095,.150,.105),(-.06,y*.090,.130,.110)],k=.06);t.ch([(.35,y*.122,.192,.028),(.255,y*.150,.198,.030),(.15,y*.156,.170,.030)],k=.028)                       # tempe, arcade
    t.ch([(1.000,y*.038,.064,.018),(.975,y*.066,.086,.024),(.930,y*.088,.104,.016)],GUEULE,.014,5,True);t.ch([(.955,y*.052,.134,.022),(.905,y*.082,.138,.026),(.850,y*.094,.112,.022)],k=.028)            # naseau
    t.ch([(x,y*float(np.interp(x,X,WI))*.90,float(np.interp(x,X,LI))-.012,r) for x,r in((.20,.050),(.34,.046),(.48,.044),(.60,.038),(.71,.030))],k=.030);t.ch([(.14,y*.156,.0,.050),(.32,y*.146,-.010,.046),(.50,y*.112,-.010,.040),(.68,y*.092,-.030,.030)],k=.045)      # joue : la bouche ne remonte pas jusqu'à l'oeil
    oreille(s,t.w(-.050,y*.095,.215),A(-.10,y*.36,.94),A(.85,y*.52,0),.155,.038,.015)
t.el((.20,0,-.06),(.28,.125,.10),k=.03);t.ch([(.06,0,-.14,.080,1.5),(.26,0,-.135,.075,1.4),(.46,0,-.120,.055,1.6),(.64,0,-.100,.045,1.5)],k=.03,bas=True);t.dents([.905,.880],[.850,.828],.022,.020,5)
t.nar=(.955,.078,.090,.030);t.oeil(.250,.170,.110,.054)
s.chain([(*t.w(.34,0,-.26),.075*L,1.2),(*t.w(.10,0,-.25),.13*L,1.1),(1.74,0,1.44,.095,.8),(1.64,0,1.33,.115,.65)],k=.04)                                                      # gorge
crin=[tuple(t.w(.17,0,.262))+(.014,.7),tuple(t.w(.02,0,.290))+(.030,.36),tuple(t.w(-.14,0,.250))+(.052,.28),(1.690,0,1.650,.054,.26),(1.590,0,1.560,.044,.26),(1.470,0,1.440,.044,.26),(1.340,0,1.340,.036,.30),(1.220,0,1.302,.020,.5)];s.chain(crin,CRIN,.010,7)
s.d=np.maximum(s.d,-s.ax[2][None,None,:])                                        # sabots posés à plat
# ---------- os (mêmes noms que l'ancien modèle pour la vitrine)
for n in(('bassin',(.22,0,.95),(.62,0,.96),'',.22),('torse',(.62,0,.96),(1.18,0,1.01),'bassin',.25),('cou1',(1.30,0,1.08),(1.53,0,1.25),'torse',.17),('cou2',(1.53,0,1.25),(1.77,0,1.55),'cou1',.13),('tete',tuple(t.w(-.06,0,.08)),tuple(t.w(.95,0,.04)),'cou2',.100),('queue1',(.05,0,1.05),(-.035,0,.84),'bassin',.045),('queue2',(-.035,0,.84),(-.042,0,.47),'queue1',.05)):s.os(*n)
s.os('machoire',tuple(t.w(.04,0,-.19)),tuple(t.w(.86,0,-.120,True)),'tete',.046);s.os('mandibule',tuple(t.w(.12,.08,-.25,True)),tuple(t.w(.80,.05,-.15,True)),'machoire',.044,True);s.os('joue',tuple(t.w(.0,.14,.03)),tuple(t.w(.36,.13,.0)),'tete',.045,True);s.os('museau',tuple(t.w(.36,.08,.06)),tuple(t.w(.92,.06,.035)),'tete',.044,True);s.os('levre',tuple(t.w(.42,.095,-.082,True)),tuple(t.w(.90,.055,-.066,True)),'machoire',.036,True)
for y,g in((1,'_G'),(-1,'_D')):s.os('oreille'+g,tuple(t.w(-.055,y*.11,.25)),tuple(t.w(-.09,y*.22,.57)),'tete',.034)
for g,P,b,noms,pa,r in(('_G',AVG,BVG,('epaule','avantbras','main','doigts'),'torse',(.12,.070,.045,.050)),('_D',AVD,BVD,('epaule','avantbras','main','doigts'),'torse',(.12,.070,.045,.050)),('_G',ARG,BRG,('cuisse','jambe','pied','sabot'),'bassin',(.15,.080,.045,.050)),('_D',ARD,BRD,('cuisse','jambe','pied','sabot'),'bassin',(.15,.080,.045,.050))):
    a,k,c=P;s.os(noms[0]+g,a,k,pa,r[0]);s.os(noms[1]+g,k,c,noms[0]+g,r[1]);s.os(noms[2]+g,c,b,noms[1]+g,r[2]);s.os(noms[3]+g,b,(b[0]+.065,b[1],.02),noms[2]+g,r[3])
FO,SO,CL,NO,CH_=A(.400,.235,.110),A(.060,.034,.022),A(.660,.520,.370),A(.018,.014,.012),A(.440,.230,.095)
def peau_(V,N,mat):
    s.u=U;p=reperes_(s,t,Q,V,N,mat,te=(-.30,-.10),tz=(-.55,-.44),zj=.60,zp=.17,xc=1.36);st=meches(p,t,(-.05,0,-1),0.,1.06);h,te,mb,f1,f2,f3,lx,lz=p.h,p.te,p.mb,p.f1,p.f2,p.f3,p.lx,p.lz;w=(1-te)*(1-mb);cr=p.cr;z=p.z;al=np.abs(p.ly);jo=te*ss(.70,.80,al/np.interp(lx,t.X,t.WI))*ss(.80,.72,lx);p.gu=p.gu*(1-jo);p.pe=(1-p.gu)*(1-p.co)
    c=np.broadcast_to(FO,(len(V),3)).copy();c=mel(c,CH_*.62,ss(.62,1.0,h+.30*(f1-.5))*.70*w);c=mel(c,CL,ss(.34,.08,h+.26*(f1-.5))*ss(.30,.46,p.x)*(1-ss(2.6,1.2,p.JO))*.86*w*(1-.6*p.cou));c=mel(c,SO,ss(.030,.012,p.ay+.012*(f1-.5))*ss(.80,.95,h)*w*(1-p.cou)*.88)                                   # raie du dos
    b=.5+.5*np.cos(2*np.pi*(z+.030*(f1-.5)-.25*np.maximum(p.ay-.11,0))/.074);ba=ss(.66,.90,b+.45*(p.n(9,3,41)-.5))*ss(.80,.70,z)*ss(.30,.38,z);c=mel(c,SO,ba*mb*.62)                       # barres aux pattes
    e=.5+.5*np.cos(2*np.pi*(p.arc-.06*(h-.5)+.05*(f1-.5))/.105);c=mel(c,SO,ss(.72,.92,e+.4*(p.n(6,3,43)-.5))*ss(.45,.62,h)*ss(1.02,1.10,p.arc)*ss(1.52,1.42,p.arc)*(1-te)*.34)              # quelques barres à l'épaule
    c=mel(c,SO,ss(.48,.24,z+.06*(f1-.5))*mb*.88);c=mel(c,NO*1.7,cr*.90);c=mel(c,NO*1.7,ss(1.04,.90,z)*p.cu*.95)
    # tête : museau et tour de l'oeil clairs, bout du nez sombre
    ex,ey,ez,er=t.ye;lh=np.interp(lx,t.X,t.TO);c=mel(c,CH_*.55,te*ss(.66,.98,lz/lh+.22*(f1-.5))*.62);c=mel(c,CL,te*ss(-.06,-.26,lz+.06*(f1-.5))*.74);c=mel(c,CL,te*ss(.58,.74,lx+.10*(f1-.5))*.80);c=mel(c,CL,te*np.exp(-(np.hypot((lx-ex)/2.1,(lz-ez)/1.9)/er)**4)*.60)
    c=mel(c,NO*1.5,te*np.exp(-(np.hypot((lx-ex)/1.30,(lz-ez)/1.10)/er)**6)*.92);nz=te*ss(.875,.945,lx+.08*(f1-.5));c=mel(c,A(.085,.062,.054)*(.7+.6*f2)[:,None],nz*.90);c=mel(c,NO,tache(p,.948,.076,.092,.032)*te*.95)
    li=te*ss(.022,.008,np.abs(lz-np.interp(lx,t.X,LI)))*ss(.74,.80,lx);c=mel(c,NO*1.8,li*.6);poil=p.pe*(1-nz);dep=poil*(.0048*(st-.5)*(1-.40*te)*(1+2.2*cr+2.2*p.cu)+.005*(f1-.5)*(1-te))+plis(p,U*.7,.070,.45)
    c=c*(1-poil+poil*(.64+.72*st))[:,None]*(.84+.32*f2)[:,None];lv=mel(np.broadcast_to(A(.40,.15,.12),(len(V),3)),(.12,.03,.028),ss(.45,.18,lx));c=mel(c,lv*(.8+.4*f2)[:,None],p.gu*(lz<.02)*te);c=mel(c,A(.200,.120,.085),p.gu*(lz>.15)*(lx<.2)*.95);c=mel(c,NO*.6,p.gu*(lx>.88)*(lz>.03)*.95)
    ks=mel(np.broadcast_to(A(.070,.052,.040),(len(V),3)),A(.028,.021,.017),f1);c=c*(1-p.co[:,None])+ks*(.7+.6*f2)[:,None]*p.co[:,None]
    s.u=U*E;return c,dep,(.10+.5*nz)*p.pe,.9*p.pe
s.u=U*E
finit(s,'parahippus',peau_,.97*E,OUT,H>.0062,lambda c:t.loc(c/E)[0]>-.24,tris=34000,rough=.80,ombre=.24,relief=.0018,grain=(110.,220.),iris=(.075,.034,.016),pupille=(1.5,.65),teteuv=1.9,uvang=.80,dents=(.70,.60,.42),cb=A(-.30,0,0),post=lambda V:V*E)
