# Uintatherium anceps, 1,5 m au garrot. Silhouette : « Uintatherium size diagram » (Commons, CC BY 4.0) ; crâne mesuré de profil sur le squelette du Muséum de Paris (« Dinoceras mirabile Marsh MNHN », Commons, domaine public) et sur « Uintatherium anceps skull diagram » (Commons, CC BY 4.0) ; largeurs et pattes : crâne « Uintatherium anceps skull », squelettes du Muséum de Paris et du musée de Tokyo (photos Commons).
# Six bosses en trois paires (nez, joues, arrière du crâne), dessus du crâne creusé entre les dernières ; canines en sabre logées contre une lame de la mâchoire du bas ; pas d'incisives en haut ; pattes en colonne, 5 doigts courts devant et derrière. Bosses couvertes de peau, oreilles, plis, couleurs et bout de la queue : supposés.
import sys,os
OUTILS,OUT,H=sys.argv[-3],sys.argv[-2],float(sys.argv[-1]);sys.path[:0]=[os.path.dirname(os.path.abspath(__file__)),OUTILS]
from bipede import *
import detail_commun as dc
cone0=dc.cone;dc.cone=lambda b,d,l,r,cb,*z:cone0(b,d,l,r,cb,.62,16,12)       # canines bien rondes, aplaties sur les côtés
E=.95;U=.80;s=Bete(-.16,3.46,.60,-.03,1.76,H,U);deux=(1,-1);CORNE=(0,0,1);BOS=(0,1,0)
corps=[(.05,1.25,1.04,.13),(.14,1.35,.92,.24),(.28,1.43,.81,.335),(.50,1.485,.73,.405),(.75,1.525,.685,.450),(1.00,1.55,.65,.480),(1.30,1.565,.625,.490),(1.60,1.575,.62,.470),(1.85,1.565,.66,.425),(2.05,1.54,.74,.360),(2.20,1.52,.83,.300),(2.36,1.505,.93,.250),(2.52,1.500,1.01,.222),(2.66,1.49,1.05,.200)]
s.chain([tb(x,t,b,w) for x,t,b,w in corps],k=.06,n=6);Q=axe([(x,0,(t+b)/2,(t-b)/2) for x,t,b,w in corps],8)
for y in deux:
    s.chain([(1.70,y*.25,1.40,.11),(1.80,y*.32,1.20,.145),(1.90,y*.30,1.02,.165)],k=.09);s.chain([(.80,y*.33,1.36,.085),(.62,y*.30,1.27,.15),(.46,y*.29,1.10,.21),(.42,y*.30,.92,.18)],k=.09);s.ell((.20,y*.18,1.10),(.16,.15,.20),k=.08)      # épaule, hanche large, fesse
    s.chain([(1.95,y*.17,1.33,.17),(2.32,y*.14,1.31,.145),(2.62,y*.11,1.33,.115)],k=.08);s.ell((2.10,y*.13,.92),(.15,.14,.15),k=.08)
ARG,ARD=((.46,.23,1.04),(.67,.335,.70),(.50,.315,.25)),((.46,-.23,1.04),(.55,-.335,.69),(.27,-.315,.26))
AVG,AVD=((1.94,.25,1.04),(1.80,.355,.70),(1.84,.325,.25)),((1.94,-.25,1.04),(1.98,-.355,.70),(2.17,-.325,.26))
RP,RA=(.255,.220,.145,.126,.108,.106),(.205,.185,.138,.128,.112,.110)
for P,R in((ARG,RP),(ARD,RP),(AVG,RA),(AVD,RA)):s.membre(P,R)
def pied_(c,cap,r):                                              # pied en colonne : coussin large, cinq doigts courts, sabots arrondis
    x,y,_=c;sg=np.sign(y);f=r/.118;s.chain([(x,y,.21,r*.90),(x+.012,y,.13,r*.98),(x+.03*math.cos(cap),y,.075,r*1.08)],k=.03,n=4);s.ell((x+.018,y,.048*f),(r*1.18,r*1.13,.056*f),k=.03)
    for a,e in((-68,.80),(-34,.95),(0,1.),(34,.95),(68,.80)):
        a=cap+sg*math.radians(a);d=A(math.cos(a),math.sin(a),0);p=lambda v,z,q:(x+.018+d[0]*r*v,y+d[1]*r*v,z*f,q*r);s.chain([p(.60,.078,.36*e),p(1.02,.066,.33*e),p(1.22,.050,.29*e)],k=.018,n=4);s.ell(p(1.36*e+.02,.031,0)[:3],(r*.27*e,r*.27*e,.036*f),CORNE,.006)
for c,a in((ARG[2],.06),(ARD[2],-.06),(AVG[2],.16),(AVD[2],-.16)):pied_(c,a,.118)
s.chain([(.09,0,1.27,.075),(.01,0,1.18,.050),(-.045,0,1.03,.034),(-.065,0,.88,.027),(-.062,0,.74,.028),(-.055,0,.66,.034),(-.050,0,.57,.018)],k=.03,n=6)
# ---------- crâne (0 = articulation de la mâchoire, 1 = bout du nez)
t=Tete(s,(2.755,0,1.275),.585,.40,.13,(.02,-.08));L=t.L
X=(.0,.10,.20,.31,.42,.55,.66,.76,.86,.93,.965);TO=(.355,.335,.290,.250,.228,.218,.200,.160,.122,.090,.055);WI=(.190,.205,.212,.205,.185,.165,.155,.146,.136,.118,.088);LI=(-.095,-.100,-.106,-.114,-.122,-.132,-.142,-.152,-.164,-.172,-.170)
t.machoires(X,TO,WI,LI,[(-.02,-.125,-.235,.165),(.12,-.138,-.268,.175),(.25,-.145,-.282,.165),(.40,-.152,-.288,.145),(.55,-.162,-.296,.125),(.70,-.176,-.302,.112),(.82,-.190,-.292,.104),(.90,-.196,-.272,.090),(.935,-.196,-.250,.066)])
for y in deux:
    t.ch([(.86,y*.058,.050,.064),(.940,y*.056,.056,.050),(.982,y*.058,.062,.040)],BOS,.030,6)                                                      # bosses du nez, petites
    t.ch([(.585,y*.116,.120,.098),(.630,y*.138,.195,.072),(.652,y*.156,.255,.058),(.657,y*.164,.290,.048)],BOS,.050,7)                                                       # bosses des joues
    t.ch([(.150,y*.138,.255,.120),(.110,y*.168,.355,.104),(.070,y*.195,.455,.088),(.045,y*.212,.535,.074)],BOS,.060,7)                               # grandes bosses de l'arrière
    t.ch([(.02,y*.165,.330,.115),(-.14,y*.165,.370,.105),(-.25,y*.140,.410,.085)],k=.06);t.ch([(-.05,y*.150,.10,.150),(-.18,y*.130,.18,.150)],k=.07)                         # crête et arrière du crâne
    t.ch([(.52,y*.165,-.010,.045),(.38,y*.198,-.005,.048),(.22,y*.218,-.010,.050),(.06,y*.205,.010,.060)],k=.040);t.ch([(.04,y*.170,-.10,.105),(.17,y*.170,-.165,.095),(.30,y*.150,-.180,.075)],k=.05)      # pommette, muscle de la joue
    t.ch([(.52,y*.172,.182,.030),(.42,y*.200,.204,.032),(.32,y*.208,.178,.030)],k=.026)                                                                                    # arcade
    t.ch([(.984,y*.056,-.020,.022),(.950,y*.092,-.012,.032),(.900,y*.128,-.002,.022)],k=.014,cut=True);t.ch([(.890,y*.128,.045,.022),(.950,y*.104,.040,.022)],k=.020)          # narine sous l'os du nez
    t.ch([(.780,y*.134,-.128,.030),(.725,y*.150,-.122,.036),(.665,y*.142,-.120,.030)],k=.030)                                                                                                                         # gencive renflée autour de la canine
    t.ch([(.820,y*.082,-.250,.050,.8),(.775,y*.098,-.330,.052,.62),(.748,y*.104,-.400,.040,.62)],k=.030,bas=True);t.ch([(.650,y*.094,-.270,.055,.8),(.690,y*.100,-.345,.050,.62),(.715,y*.104,-.395,.040,.62)],k=.030,bas=True)      # lame osseuse de la mâchoire du bas
    s.dents.append(('tete',t.w(.722,y*.134,-.080),t.R@A(.05,y*.10,-1.),.365*L,.040*L))
t.ch([(-.24,0,.400,.085),(-.14,0,.350,.10)],k=.06);t.ch([(-.16,0,.560,.110),(.08,0,.500,.120),(.30,0,.400,.090)],k=.070,cut=True)                                           # creux entre les grandes bosses
t.nar=(.955,.092,-.014,.036);t.ore=(-.115,.245,.140,.030);t.oeil(.425,.202,.128,.036)
for y in deux:                                                   # oreilles : coupes ouvertes vers l'avant et le dehors
    l_=A(-.40,y*.72,.62);l_/=np.linalg.norm(l_);n_=A(.80,y*.55,0);n_-=l_*(n_@l_);n_/=np.linalg.norm(n_);w_=np.cross(l_,n_);R_=np.stack([n_,w_,l_],1);b=t.w(-.125,y*.200,.170)
    s.chain([(*b,.034),(*(b+l_*.045),.030)],k=.025);s.ell(tuple(b+l_*.105),(.024,.050,.088),k=.018,rot=R_);s.ell(tuple(b+l_*.112+n_*.024),(.026,.035,.068),GUEULE,.008,R_,True)
s.chain([(*t.w(.40,0,-.215),.070*L,1.5),(*t.w(.15,0,-.20),.115*L,1.5),(*t.w(-.10,0,-.12),.18*L,1.3),(2.52,0,1.18,.15)],k=.06);s.chain([(2.40,0,1.40,.105),(2.58,0,1.43,.095),(*t.w(-.20,0,.30),.13*L)],k=.07)      # gorge, nuque
# ---------- os
for n in(('bassin',(.35,0,1.14),(1.00,0,1.14),'',.42),('torse',(1.00,0,1.14),(1.95,0,1.18),'bassin',.44),('cou1',(2.08,0,1.24),(2.36,0,1.26),'torse',.28),('cou2',(2.36,0,1.26),(2.62,0,1.29),'cou1',.22),('tete',tuple(t.w(-.12,0,.12)),tuple(t.w(.95,0,.02)),'cou2',.16),('queue1',(.07,0,1.25),(-.05,0,.98),'bassin',.075),('queue2',(-.05,0,.98),(-.05,0,.58),'queue1',.07)):s.os(*n)
s.os('machoire',tuple(t.w(.04,0,-.17)),tuple(t.w(.90,0,-.232,True)),'tete',.070);s.os('mandibule',tuple(t.w(.14,.13,-.19,True)),tuple(t.w(.84,.07,-.23,True)),'machoire',.075,True);s.os('lame',tuple(t.w(.73,.09,-.25,True)),tuple(t.w(.73,.10,-.39,True)),'machoire',.075,True)
s.os('joue',tuple(t.w(.10,.17,-.01)),tuple(t.w(.88,.09,-.07)),'tete',.090,True);s.os('bosse',tuple(t.w(.10,.18,.33)),tuple(t.w(.045,.21,.55)),'tete',.10,True)
for y,g in((1,'_G'),(-1,'_D')):s.os('oreille'+g,tuple(t.w(-.125,y*.215,.185)),tuple(t.w(-.30,y*.47,.40)),'tete',.050)
for g,P,noms,pa,r in(('_G',AVG,('epaule','avantbras','main'),'torse',(.21,.14,.13)),('_D',AVD,('epaule','avantbras','main'),'torse',(.21,.14,.13)),('_G',ARG,('cuisse','jambe','pied'),'bassin',(.25,.15,.13)),('_D',ARD,('cuisse','jambe','pied'),'bassin',(.25,.15,.13))):
    a,b,c=P;s.os(noms[0]+g,a,b,pa,r[0]);s.os(noms[1]+g,b,(c[0],c[1],.20),noms[0]+g,r[1]);s.os(noms[2]+g,(c[0],c[1],.12),(c[0]+.14,c[1],.04),noms[1]+g,r[2])
C=((.175,.120,.082),(.050,.039,.033),(.085,.062,.048),(.300,.145,.065),(.440,.335,.230));base=peau(s,t,Q,C,dict(c0=.74,c1=.22,ecaille=1e-4,cou=.070,museau=.10,plis=1.5,tpatte=.4))
def peau_(V,N,mat):
    gu,bo,co=[np.clip(m,0,1) for m in mat.T];c,dep,e,f=base(V,N,np.stack([gu,0*gu,0*gu],1));lx,ly,lz=t.loc(V);x,y,z=V.T;ay=np.abs(ly);n=lambda q,o=3,g=1:fbm(V*q,o,g);f1,f2,f3=n(9,3,61),n(60,3,62),n(4,3,64);te=ss(-.30,-.10,lx)*ss(-.5,-.4,lz);pe=(1-gu)*(1-co)
    # peau épaisse : plis fins croisés, par endroits, comme chez les éléphants et les rhinocéros
    a1=pli((x*.75+z*.65+.035*f1)/.034,.17)*ss(.42,.62,n(6,3,71));a2=pli((z*.95-x*.35+.035*n(8,3,72))/.038,.17)*ss(.42,.62,n(6,3,73));a3=pli((np.abs(y)*.8+x*.6+.035*f1)/.030,.17)*ss(.45,.62,n(7,3,74));w=np.maximum(np.maximum(a1,a2),a3)*pe*(1-.45*te);dep=dep-.0026*w;c=c*(1-.22*w)[:,None]
    ep=pli((x-1.70+.35*(z-1.1)**2+.03*(f1-.5))/.105,.10)*ss(1.60,1.66,x)*ss(2.05,1.98,x)*ss(.80,.95,z)*ss(1.50,1.35,z)*ss(.18,.26,np.abs(y))*pe;dep=dep-.0065*ep;c=c*(1-.35*ep)[:,None]                                  # deux grands plis derrière l'épaule
    dep=dep+.004*(n(14,3,75)-.5)*pe
    # tête : masque sombre, lèvres et gorge claires, bosses usées plus claires au bout
    c=mel(c,A(.050,.040,.034)*(.7+.6*f2)[:,None],te*pe*ss(.24,.06,np.hypot((lx-.44)/1.7,lz-.11)+.10*(f1-.5))*.75);ph=np.maximum(ss(.19,.31,lz)*(lx>.50)*(lx<.76),np.maximum(ss(.36,.55,lz)*(lx<.30)*(lx>-.08),ss(.050,.095,lz)*(lx>.90)))
    c=mel(c,A(.430,.265,.150)*(.62+.76*f2)[:,None],bo*np.clip(ph+.25*(f1-.5),0,1)*.92);dep=dep+bo*.0035*(n(40,3,76)-.5)*(.4+ph);c=c*(1-.30*bo*ph*ss(.45,.35,n(22,3,77)))[:,None]
    c=mel(c,A(.300,.175,.125)*(.7+.6*f2)[:,None],te*pe*ss(.80,.92,lx)*ss(.05,-.06,lz)*.65)                                                                                                    # bout du museau, peau nue
    # sabots, queue
    ks=mel(np.broadcast_to(A(.095,.075,.055),(len(V),3)),A(.040,.032,.027),f1);c=c*(1-co[:,None])+(ks*(.65+.7*f2)[:,None])*co[:,None];dep=dep*(1-co);c=mel(c,A(.030,.025,.022)*(.6+.8*f2)[:,None],ss(.78,.68,z)*(x<.02)*.9)
    c=mel(c,(.018,.013,.011),np.exp(-(np.sqrt((lx-t.nar[0])**2+(ay-t.nar[1])**2+(lz-t.nar[2])**2)/t.nar[3])**4)*.92)
    return c,dep,(1-.8*co)*(.50-.22*te)*(1-gu),.9*te
finit(s,'uintatherium',peau_,1.50,OUT,H>.0070,lambda c:t.loc(c/E)[0]>-.20,tris=32000,rough=.80,ombre=.40,relief=.0034,grain=(80.,190.),iris=(.17,.085,.035),pupille=(1.,.8),teteuv=1.8,dents=(.72,.60,.40),cb=A(-.20,0,0),post=lambda V:V*E)
