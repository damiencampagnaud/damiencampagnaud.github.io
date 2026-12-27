# Coryphodon, 2,5 m de long. Silhouette et pattes mesurées sur le squelette du musée de New York (« Hutchinson coryphodon » et « Coryphodon skeleton, from Stromer », Commons, domaine public) ; crâne mesuré de profil sur celui du Field Museum (« Coryphodon Skull », Commons, CC BY-SA 4.0).
# Dessus du crâne large et plat, museau haut et carré, courtes défenses en haut, mâchoire profonde ; bras longs et avant-bras courts, pieds plats à cinq doigts, queue fine. Cou un peu abaissé par rapport au montage. Pelage ras, oreilles, plis, nez et couleurs : supposés.
import sys,os
OUTILS,OUT,H=sys.argv[-3],sys.argv[-2],float(sys.argv[-1]);sys.path[:0]=[os.path.dirname(os.path.abspath(__file__)),OUTILS]
from mammifere import *
import detail_commun as dc
cone0=dc.cone;dc.cone=lambda b,d,l,r,cb,*z:cone0(b,d,l,r,cb,.58,14,10)
E=.72;U=.75;s=Bete(-.16,3.46,.50,-.03,1.92,H,U);deux=(1,-1);SABOT=(0,0,1)
corps=[(.04,1.27,1.03,.12),(.12,1.38,.93,.21),(.28,1.48,.84,.285),(.50,1.55,.76,.33),(.78,1.605,.675,.385),(1.05,1.625,.625,.410),(1.32,1.60,.610,.408),(1.58,1.555,.630,.378),(1.80,1.51,.68,.335),(2.00,1.485,.72,.30),(2.18,1.475,.79,.26),(2.34,1.485,.90,.220),(2.50,1.515,1.0,.195),(2.66,1.55,1.07,.185)]
s.chain([tb(x,t,b,w) for x,t,b,w in corps],k=.06,n=6);Q=axe([(x,0,(t+b)/2,(t-b)/2) for x,t,b,w in corps],8)
for y in deux:
    s.chain([(1.86,y*.19,1.36,.09),(1.98,y*.235,1.16,.125),(2.10,y*.225,.98,.140)],k=.08);s.chain([(.66,y*.25,1.40,.075),(.54,y*.24,1.28,.13),(.40,y*.23,1.10,.18)],k=.08);s.ell((.17,y*.13,1.10),(.13,.12,.18),k=.07)      # épaule, hanche, fesse
    s.chain([(2.08,y*.13,1.32,.145),(2.38,y*.11,1.30,.13),(2.66,y*.10,1.33,.11)],k=.08);s.ell((2.18,y*.10,.90),(.13,.11,.12),k=.07)
ARG,ARD=((.32,.19,1.04),(.59,.275,.62),(.43,.255,.205)),((.30,-.19,1.04),(.50,-.275,.61),(.19,-.255,.225))
AVG,AVD=((2.14,.205,.92),(1.84,.300,.57),(1.90,.265,.205)),((2.16,-.205,.92),(1.98,-.300,.57),(2.18,-.265,.215))
RP,RA=(.215,.185,.120,.102,.088,.088),(.175,.158,.120,.106,.092,.090)
for P,R in((ARG,RP),(ARD,RP),(AVG,RA),(AVD,RA)):s.membre(P,R)
def pied_(c,cap,r):                                              # pied plat : coussin, cinq doigts courts et écartés, petits sabots
    x,y,_=c;sg=np.sign(y);f=r/.118;s.chain([(x,y,.21*f,r*.92),(x+.02,y,.13*f,r*.96),(x+.05*math.cos(cap),y,.075*f,r*1.04)],k=.03,n=4);s.ell((x+.030,y,.048*f),(r*1.25,r*1.10,.055*f),k=.03)
    for a,e in((-62,.78),(-31,.95),(0,1.04),(31,1.),(62,.84)):
        a=cap+sg*math.radians(a);d=A(math.cos(a),math.sin(a),0);p=lambda v,z,q:(x+.032+d[0]*r*v*1.06,y+d[1]*r*v,z*f,q*r);s.chain([p(.60,.080,.35*e),p(1.00,.070,.31*e),p(1.30,.050,.27*e)],k=.012,n=4);s.ell(p(1.52*e,.030,0)[:3],(r*.27*e,r*.25*e,.036*f),SABOT,.005)
for c,a in((ARG[2],.06),(ARD[2],-.06),(AVG[2],.14),(AVD[2],-.14)):pied_(c,a,.100)
s.chain([(.07,0,1.27,.066),(-.01,0,1.20,.044),(-.055,0,1.06,.030),(-.070,0,.90,.023),(-.066,0,.74,.021),(-.058,0,.64,.026),(-.052,0,.55,.012)],k=.03,n=6)
# ---------- tête : 0 = articulation de la mâchoire, 1 = bout du nez
t=Tete(s,(2.795,0,1.455),.5425,.16,.16,(.02,-.07));L=t.L
X=(.0,.10,.20,.31,.42,.55,.66,.76,.84,.89,.92);TO=(.435,.430,.420,.392,.352,.325,.312,.300,.272,.225,.165);WI=(.225,.232,.228,.212,.192,.178,.170,.168,.165,.148,.112);LI=(-.070,-.075,-.080,-.086,-.092,-.098,-.104,-.112,-.122,-.126,-.122)
t.machoires(X,TO,WI,LI,[(-.02,-.10,-.330,.190),(.12,-.108,-.365,.195),(.25,-.114,-.372,.178),(.40,-.120,-.370,.155),(.55,-.128,-.355,.136),(.70,-.138,-.325,.126),(.80,-.148,-.292,.120),(.865,-.152,-.250,.102),(.900,-.152,-.205,.088)])
t.el((1.020,0,.030),(.040,.100,.080),k=.04)                                       # bout du nez
for y in deux:
    t.ch([(.30,y*.095,.350,.075),(.10,y*.130,.385,.078),(-.08,y*.140,.390,.080),(-.21,y*.125,.345,.080)],k=.06);t.ch([(.02,y*.160,.22,.130),(-.14,y*.150,.20,.140)],k=.07)      # bords du dessus du crâne, tempe
    t.ch([(.44,y*.170,.020,.045),(.32,y*.212,-.010,.052),(.18,y*.238,.030,.055),(.03,y*.232,.090,.060),(-.10,y*.200,.130,.060)],k=.045);t.ch([(.03,y*.185,-.13,.110),(.15,y*.182,-.21,.095),(.29,y*.158,-.21,.075)],k=.05)      # pommette, muscle de la joue
    t.ch([(.46,y*.150,.205,.034),(.36,y*.182,.215,.034),(.26,y*.196,.185,.032)],k=.030)                                                                                    # arcade
    t.ch([(.80,y*.140,-.060,.050),(.72,y*.150,-.050,.045)],k=.040)                                                                                                       # renflement de la racine des défenses
    t.ch([(1.072,y*.042,.040,.020),(1.050,y*.072,.052,.024),(1.012,y*.104,.074,.016)],GUEULE,.012,5,True);t.ch([(1.045,y*.052,.092,.020),(1.010,y*.092,.112,.022),(.950,y*.115,.115,.018)],k=.028)      # narine en virgule
    s.dents.append(('tete',t.w(.800,y*.146,-.075),t.R@A(-.10,y*.16,-1.),.215*L,.035*L));s.dents.append(('machoire',t.w(.850,y*.092,-.135,True),t.R@A(.12,y*.12,1.),.085*L,.024*L))
    oreille(s,t.w(-.085,y*.205,.250),A(-.42,y*.62,.70),A(.80,y*.60,0),.155,.055,.020)
hx=[.90,.86]+[.70-.062*i for i in range(7)];t.dents(hx,[.865]+[.72-.062*i for i in range(7)],.052,.022,5)
t.nar=(.955,.086,.070,.030);t.oeil(.375,.194,.150,.041)
s.chain([(*t.w(.40,0,-.29),.075*L,1.5),(*t.w(.15,0,-.27),.12*L,1.5),(*t.w(-.10,0,-.18),.19*L,1.2),(2.52,0,1.20,.15)],k=.06);s.chain([(2.38,0,1.38,.110),(2.56,0,1.46,.105),(*t.w(-.20,0,.26),.15*L)],k=.07)      # gorge, nuque
# ---------- os (mêmes noms que l'ancien modèle pour la vitrine)
for n in(('bassin',(.30,0,1.18),(.90,0,1.18),'',.36),('torse',(.90,0,1.16),(1.95,0,1.14),'bassin',.38),('cou',(2.10,0,1.20),(2.60,0,1.34),'torse',.23),('tete',tuple(t.w(-.12,0,.16)),tuple(t.w(.95,0,.06)),'cou',.15),('queue1',(.05,0,1.24),(-.055,0,1.0),'bassin',.06),('queue2',(-.055,0,1.0),(-.055,0,.56),'queue1',.06)):s.os(*n)
s.os('machoire',tuple(t.w(.04,0,-.20)),tuple(t.w(.90,0,-.225,True)),'tete',.070);s.os('mandibule',tuple(t.w(.14,.13,-.24,True)),tuple(t.w(.84,.07,-.24,True)),'machoire',.075,True);s.os('joue',tuple(t.w(.08,.19,.02)),tuple(t.w(.90,.10,-.03)),'tete',.085,True);s.os('levre',tuple(t.w(.36,.150,-.130,True)),tuple(t.w(.900,.095,-.155,True)),'machoire',.060,True)
for y,g in((1,'_G'),(-1,'_D')):s.os('oreille'+g,tuple(t.w(-.095,y*.22,.27)),tuple(t.w(-.21,y*.38,.46)),'tete',.045)
for g,P,noms,pa,r in(('_G',AVG,('epaule','avantbras','main'),'torse',(.18,.12,.11)),('_D',AVD,('epaule','avantbras','main'),'torse',(.18,.12,.11)),('_G',ARG,('cuisse','jambe','pied'),'bassin',(.21,.12,.11)),('_D',ARD,('cuisse','jambe','pied'),'bassin',(.21,.12,.11))):
    a,b,c=P;s.os(noms[0]+g,a,b,pa,r[0]);s.os(noms[1]+g,b,(c[0],c[1],.17),noms[0]+g,r[1]);s.os(noms[2]+g,(c[0],c[1],.10),(c[0]+.13,c[1],.035),noms[1]+g,r[2])
FO,SO,CL,NO,CH_=A(.200,.092,.040),A(.058,.030,.018),A(.400,.260,.150),A(.024,.017,.014),A(.270,.115,.042)
def peau_(V,N,mat):
    s.u=U;p=reperes_(s,t,Q,V,N,mat,te=(-.36,-.12),tz=(-.60,-.48),zj=.42,zp=.13,xc=2.20);st=meches(p,t,(.05,0,-1),-.02,1.15);h,te,mb,f1,f2,f3,lx,lz=p.h,p.te,p.mb,p.f1,p.f2,p.f3,p.lx,p.lz;al=np.abs(p.ly);w=(1-te)*(1-mb)
    c=np.broadcast_to(FO,(len(V),3)).copy();c=mel(c,SO,ss(.60,1.0,h+.32*(f1-.5))*.82*w);c=mel(c,CH_,np.exp(-((h-.48+.25*(f3-.5))/.17)**2)*.60*w);c=mel(c,CL,ss(.26,.05,h+.24*(f1-.5))*.80*w)
    c=mel(c,SO,p.bas*.85);c=mel(c,SO,ss(.55,.62,p.n(5,3,43))*ss(.4,.7,h)*w*.35)
    # tête : dessus sombre, joues rousses, museau et gorge plus clairs, nez nu
    ex,ey,ez,er=t.ye;lh=np.interp(lx,t.X,t.TO);c=mel(c,SO,te*ss(.62,.98,lz/lh+.22*(f1-.5))*.80);c=mel(c,CL,te*ss(.02,-.16,lz+.07*(f1-.5))*.72);c=mel(c,CL,te*ss(.62,.80,lx+.10*(f1-.5))*ss(.26,.14,lz)*.62);c=mel(c,CL,te*np.exp(-(np.hypot((lx-ex)/2.3,(lz-ez)/1.9)/er)**4)*.55)
    c=mel(c,NO*1.6,te*np.exp(-(np.hypot((lx-ex)/1.45,(lz-ez)/1.15)/er)**6)*.92);nz=te*ss(.940,1.030,lx+.10*(f1-.5))*ss(-.10,-.03,lz)*ss(.24,.15,lz);c=mel(c,A(.105,.062,.050)*(.7+.6*f2)[:,None],nz*.92);c=mel(c,NO,tache(p,1.045,.075,.055,.030)*te*.95)
    li=te*ss(.022,.008,np.abs(lz-np.interp(lx,t.X,LI)))*(lx>.15);c=mel(c,NO*1.8,li*.6);c=mel(c,NO*1.7,ss(.80,.62,p.z)*p.cu*.9)
    poil=p.pe*(1-nz);dep=poil*(.0070*(st-.5)*(1-.35*te)*(1+.8*p.cu)+.007*(f1-.5)*(1-te))+plis(p,U*.8,.085,1.1);mu=nz+te*ss(.60,.75,lx)*.5
    vp=te*ss(.55,.75,lx)*ss(.16,.05,lz)*(centres(V/.030,9,.5)[0]<.13);c=mel(c,NO,vp*.6)                                                                                    # base des moustaches
    c=c*(1-poil+poil*(.55+.90*st))[:,None]*(.80+.40*f2)[:,None];lv=mel(np.broadcast_to(A(.40,.15,.12),(len(V),3)),(.12,.03,.028),ss(.45,.18,lx));c=mel(c,lv*(.8+.4*f2)[:,None],p.gu*(lz<.02)*te);c=mel(c,A(.150,.075,.052),p.gu*(lz>.15)*(lx<.2)*.95);c=mel(c,NO*.6,p.gu*(lx>.93)*(lz>.00)*.95)
    ks=mel(np.broadcast_to(A(.115,.085,.060),(len(V),3)),A(.045,.034,.027),f1);c=c*(1-p.co[:,None])+ks*(.7+.6*f2)[:,None]*p.co[:,None];dep=dep-.0025*nz*pli((lz+.02*f1)/.030,.2)
    s.u=U*E;return c,dep,(.12+.5*nz)*p.pe,.9*p.pe
s.u=U*E
finit(s,'coryphodon',peau_,1.62*E,OUT,H>.0070,lambda c:t.loc(c/E)[0]>-.24,tris=32000,rough=.84,ombre=.28,relief=.0020,grain=(110.,220.),iris=(.13,.060,.024),pupille=(1.,.9),teteuv=1.8,dents=(.70,.60,.42),cb=A(-.25,0,0),post=lambda V:V*E)
