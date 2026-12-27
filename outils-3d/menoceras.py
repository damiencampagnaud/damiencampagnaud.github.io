# Menoceras mâle, 1,5 m de long. Silhouette et pattes mesurées sur le squelette de Washington (« Menoceras cooki - National Museum of Natural History », Commons, domaine public), comparées au dessin de R. Bruce Horsfall (« Diceratherium cooki », domaine public) ; crâne mesuré de profil sur « Menoceras arikarense male skull » (Commons, CC BY-SA 4.0), largeur sur « The American diceratheres (1920) » (sans restriction).
# Corps en tonneau, pattes fines, trois sabots par patte, nuque haute, dessus du crâne creusé, deux bosses côte à côte au bout du nez. Les cornes elles-mêmes, les oreilles, les plis, le poil ras et les couleurs sont supposés.
import sys,os
OUTILS,OUT,H=sys.argv[-3],sys.argv[-2],float(sys.argv[-1]);sys.path[:0]=[os.path.dirname(os.path.abspath(__file__)),OUTILS]
from mammifere import *
import detail_commun as dc
cone0=dc.cone;dc.cone=lambda b,d,l,r,cb,*z:cone0(b,d,l,r,cb,.70,12,8)
E=.532;U=.75;s=Bete(-.14,2.84,.44,-.03,1.64,H,U);deux=(1,-1);SABOT=(0,0,1)
corps=[(.04,1.12,.80,.10),(.12,1.245,.70,.18),(.28,1.335,.62,.25),(.50,1.365,.55,.29),(.76,1.355,.49,.325),(1.02,1.36,.455,.340),(1.28,1.385,.455,.330),(1.50,1.42,.49,.300),(1.68,1.415,.56,.265),(1.82,1.360,.67,.215),(1.98,1.285,.77,.170),(2.14,1.265,.83,.150)]
s.chain([tb(*q) for q in corps],k=.06,n=6);Q=axe([(x,0,(t+b)/2,(t-b)/2) for x,t,b,w in corps],8)
ARG,ARD=((.28,.155,.97),(.54,.225,.63),(.310,.195,.340)),((.27,-.155,.97),(.47,-.225,.61),(.130,-.195,.360))
AVG,AVD=((1.66,.150,.88),(1.44,.230,.60),(1.440,.205,.260)),((1.68,-.150,.88),(1.53,-.235,.59),(1.630,-.205,.270))
BRG,BRD,BVG,BVD=(.360,.195,.080),(.185,-.195,.080),(1.475,.205,.080),(1.670,-.205,.080)
for P in(ARG,ARD):s.membre(P,(.210,.168,.098,.082,.062,.062))
for P in(AVG,AVD):s.membre(P,(.140,.128,.092,.078,.062,.064))
def pied(c,b,cap):                                               # coussin et trois sabots, celui du milieu plus large
    x,y,z=b;sg=np.sign(y);m=lambda q:tuple(c[i]+(b[i]-c[i])*q for i in range(3));s.chain([(*c,.062),(*m(.35),.054),(*m(.7),.058),(*b,.070)],k=.02,n=5);s.ell((x+.012,y,.050),(.084,.086,.050),k=.03)
    for a,e in((-44,.86),(0,1.08),(44,.86)):
        a=cap+math.radians(a);d=A(math.cos(a),math.sin(a),0);p=lambda v,h,r,l=1.:(x+.008+d[0]*v,y+d[1]*v,h,r*e,l);s.chain([p(.025,.088,.044),p(.054,.066,.042)],k=.012,n=4);s.chain([p(.058,.050,.043,.9),p(.080,.036,.042,1.05),p(.096,.020,.030,1.2)],SABOT,.005,4)
for P,B,a in((ARG,BRG,.05),(ARD,BRD,-.05),(AVG,BVG,.08),(AVD,BVD,-.08)):pied(P[2],B,a)
for P in(ARG,ARD):c=P[2];s.chain([(c[0]+.01,c[1],c[2]+.01,.050),(c[0]-.026,c[1],c[2]+.045,.033),(c[0]-.034,c[1],c[2]+.090,.018)],k=.04)                                  # talon
for y in deux:
    s.ell((.18,y*.135,1.0),(.14,.12,.20),k=.08);s.chain([(.50,y*.200,1.16,.10),(.49,y*.205,.92,.115)],k=.10)                                                                      # croupe, cuisse
    s.chain([(1.42,y*.170,1.26,.080),(1.54,y*.200,1.06,.105),(1.62,y*.190,.88,.095)],k=.11);s.chain([(1.405,y*.222,.615,.056),(1.360,y*.216,.645,.032)],k=.04)                 # omoplate, coude
    s.chain([(1.76,y*.115,1.18,.11),(1.94,y*.090,1.12,.10),(2.12,y*.085,1.12,.09)],k=.07);s.ell((.075,y*.06,.97),(.085,.10,.17),k=.06)
s.chain([(.06,0,1.17,.056),(.0,0,1.11,.038),(-.045,0,.98,.026),(-.056,0,.84,.021),(-.052,0,.70,.021),(-.046,0,.61,.026),(-.040,0,.52,.012)],k=.03,n=6)
# ---------- tête : 0 = articulation de la mâchoire, 1 = bout du nez (repère abaissé jusqu'à la bouche)
t=Tete(s,(2.150,0,1.030),.505,.33,.10,(.02,.0));L=t.L
X=(.0,.10,.20,.31,.42,.55,.66,.76,.84,.90,.94);TO=(.520,.480,.430,.390,.362,.345,.338,.340,.342,.320,.255);WI=(.220,.235,.240,.230,.208,.190,.178,.170,.166,.152,.115);LI=(-.055,-.056,-.057,-.058,-.058,-.058,-.056,-.054,-.052,-.050,-.046)
t.machoires(X,TO,WI,LI,[(-.02,-.080,-.340,.175),(.12,-.085,-.385,.185),(.28,-.086,-.360,.160),(.45,-.086,-.312,.136),(.60,-.086,-.268,.122),(.74,-.084,-.236,.114),(.84,-.080,-.200,.100),(.890,-.076,-.150,.076)])
t.el((.960,0,.030),(.055,.085,.082),k=.04)                                       # lèvre du haut un peu pointue
t.ch([(.12,0,.470,.090),(-.04,0,.535,.095),(-.15,0,.520,.110),(-.26,0,.430,.130)],k=.07)                                                       # nuque haute
for y in deux:
    t.ch([(.52,y*.180,.085,.045),(.38,y*.222,.090,.052),(.20,y*.242,.125,.056),(.03,y*.225,.175,.060)],k=.045,n=6);t.ch([(.05,y*.165,-.03,.120),(.13,y*.170,-.20,.110),(.28,y*.148,-.20,.085)],k=.06)      # pommette, muscle de la joue
    t.ch([(.06,y*.150,.32,.120),(-.10,y*.150,.30,.140)],k=.07);t.ch([(.60,y*.150,.262,.034),(.50,y*.185,.275,.036),(.38,y*.196,.250,.036)],k=.030)                            # tempe, arcade
    t.ch([(.86,y*.075,.300,.075),(.955,y*.074,.325,.068)],k=.035);t.ch([(.952,y*.076,.360,.056),(.972,y*.084,.425,.050),(.985,y*.094,.500,.037),(.985,y*.104,.575,.022),(.976,y*.110,.625,.010)],SABOT,.010,5)      # bosse de l'os, corne
    t.ch([(1.034,y*.054,.150,.017),(1.012,y*.082,.163,.022),(.965,y*.114,.178,.014)],GUEULE,.018,5,True);t.ch([(1.000,y*.070,.218,.026),(.950,y*.108,.222,.026),(.890,y*.130,.190,.024)],k=.030)            # narine
    s.dents.append(('machoire',t.w(.850,y*.050,-.075,True),t.R@A(.35,y*.10,.9),.075*L,.022*L));oreille(s,t.w(-.080,y*.165,.470),A(-.30,y*.55,.86),A(.85,y*.55,0),.175,.050,.018)
for y in deux:t.ch([(x,y*float(np.interp(x,X,WI))*.90,float(np.interp(x,X,LI))-.012,r) for x,r in((.20,.055),(.34,.050),(.48,.042),(.60,.028))],k=.030);t.ch([(.14,y*.222,.030,.062),(.34,y*.205,.022,.058),(.54,y*.168,.016,.046)],k=.050)      # joue : la bouche ne remonte pas jusqu'à l'oeil
t.el((.22,0,-.07),(.28,.170,.095),k=.03);t.dents([.80-.060*i for i in range(4)],[],.030,.024,5)
t.nar=(.985,.090,.170,.034);t.oeil(.490,.192,.196,.038)
s.chain([(*t.w(.40,0,-.27),.085*L,1.4),(*t.w(.14,0,-.24),.15*L,1.3),(*t.w(-.12,0,-.10),.24*L,1.),(2.00,0,.99,.15)],k=.06)                                                 # gorge
# ---------- os (mêmes noms que l'ancien modèle pour la vitrine)
for n in(('bassin',(.28,0,1.02),(.80,0,.96),'',.33),('torse',(.80,0,.96),(1.62,0,.98),'bassin',.36),('cou',(1.78,0,1.05),(2.10,0,1.09),'torse',.21),('tete',tuple(t.w(-.08,0,.20)),tuple(t.w(.95,0,.12)),'cou',.15),('queue1',(.05,0,1.15),(-.045,0,.92),'bassin',.05),('queue2',(-.045,0,.92),(-.045,0,.54),'queue1',.05)):s.os(*n)
s.os('machoire',tuple(t.w(.04,0,-.19)),tuple(t.w(.86,0,-.150,True)),'tete',.060);s.os('mandibule',tuple(t.w(.14,.12,-.24,True)),tuple(t.w(.80,.07,-.18,True)),'machoire',.062,True);s.os('joue',tuple(t.w(.02,.20,.08)),tuple(t.w(.45,.18,.02)),'tete',.070,True);s.os('museau',tuple(t.w(.45,.12,.08)),tuple(t.w(.92,.09,.04)),'tete',.062,True);s.os('levre',tuple(t.w(.36,.150,-.085,True)),tuple(t.w(.890,.085,-.078,True)),'machoire',.044,True)
for y,g in((1,'_G'),(-1,'_D')):s.os('oreille'+g,tuple(t.w(-.095,y*.19,.52)),tuple(t.w(-.19,y*.36,.79)),'tete',.042)
for g,P,b,noms,pa,r in(('_G',AVG,BVG,('epaule','avantbras','main'),'torse',(.17,.105,.085)),('_D',AVD,BVD,('epaule','avantbras','main'),'torse',(.17,.105,.085)),('_G',ARG,BRG,('cuisse','jambe','pied'),'bassin',(.20,.115,.085)),('_D',ARD,BRD,('cuisse','jambe','pied'),'bassin',(.20,.115,.085))):
    a,k,c=P;s.os(noms[0]+g,a,k,pa,r[0]);s.os(noms[1]+g,k,c,noms[0]+g,r[1]);s.os(noms[2]+g,c,(b[0]+.06,b[1],.05),noms[1]+g,r[2])
FO,SO,CL,NO,CH_=A(.215,.142,.094),A(.048,.032,.024),A(.430,.320,.225),A(.022,.017,.015),A(.240,.150,.100)
def peau_(V,N,mat):
    s.u=U;p=reperes_(s,t,Q,V,N,mat,te=(-.36,-.12),tz=(-.60,-.48),zj=.40,zp=.13,xc=1.86);st=meches(p,t,(.05,0,-1),-.02,1.05);h,te,mb,f1,f2,f3,lx,lz=p.h,p.te,p.mb,p.f1,p.f2,p.f3,p.lx,p.lz;w=(1-te)*(1-mb);al=np.abs(p.ly);jo=te*ss(.70,.80,al/np.interp(lx,t.X,t.WI))*ss(0.66,0.58,lx);p.gu=p.gu*(1-jo);p.pe=(1-p.gu)*(1-p.co)
    c=np.broadcast_to(FO,(len(V),3)).copy();c=mel(c,SO,ss(.52,.92,h+.34*(f1-.5))*.76*w);c=mel(c,SO,np.maximum(mb*.42,ss(2.6,1.2,p.JO)*.55)*(1-te));c=mel(c,CH_,np.exp(-((h-.45+.25*(f3-.5))/.18)**2)*.65*w);c=mel(c,CL,ss(.26,.05,h+.24*(f1-.5))*ss(.24,.15,p.ay)*ss(.20,.40,p.x)*.72*w);c=mel(c,SO,p.bas*.88);c=mel(c,SO,ss(.55,.64,p.n(5,3,43))*(1-te)*.22)
    # tête : dessus sombre, joues et mâchoire claires, lèvres et tour de l'oeil nus
    ex,ey,ez,er=t.ye;lh=np.interp(lx,t.X,t.TO);c=mel(c,SO,te*ss(.66,1.0,lz/lh+.22*(f1-.5))*.68);c=mel(c,CL,te*ss(.04,-.16,lz+.07*(f1-.5))*.58);c=mel(c,CL,te*ss(.70,.88,lx+.10*(f1-.5))*ss(.20,.08,lz)*.52);c=mel(c,CL,te*np.exp(-(np.hypot((lx-ex)/2.3,(lz-ez)/2.0)/er)**4)*.40)
    c=mel(c,NO*1.7,te*np.exp(-(np.hypot((lx-ex)/1.45,(lz-ez)/1.15)/er)**6)*.92);nz=te*ss(.930,1.000,lx+.10*(f1-.5))*ss(.26,.20,lz);c=mel(c,A(.120,.080,.066)*(.7+.6*f2)[:,None],nz*.80);c=mel(c,NO,tache(p,.985,.090,.168,.032)*te*.95)
    li=te*ss(.022,.008,np.abs(lz-np.interp(lx,t.X,LI)))*ss(.54,.62,lx);c=mel(c,NO*1.9,li*.55);c=mel(c,NO*1.7,ss(.74,.58,p.z)*p.cu*.9)
    # peau épaisse : poil ras, plis fins croisés, plus marqués à l'épaule, au cou et au genou
    poil=p.pe*(1-nz);v1=pli((p.x*.55+p.z*.9+.09*f1+.02*f2)/.034,.2);v2=pli((p.x*.95-p.z*.35+.09*f3+.02*f2)/.040,.2);ri=np.maximum(v1,v2)*(.35+.65*ss(.40,.62,p.n(4,2,61)));dep=poil*(.0036*(st-.5)*(1+1.6*p.cu)+.007*(f1-.5)*(1-te))+plis(p,U*.9,.085,.22)-.0022*ri*p.pe*(1-.45*te)
    c=c*(1-poil+poil*(.74+.52*st))[:,None]*(.78+.44*f2)[:,None]*(1-.22*ri*p.pe)[:,None];lv=mel(np.broadcast_to(A(.40,.15,.12),(len(V),3)),(.12,.03,.028),ss(.45,.18,lx));c=mel(c,lv*(.8+.4*f2)[:,None],p.gu*(lz<.02)*te);c=mel(c,A(.170,.095,.070),p.gu*(lz>.30)*(lx<.2)*.95);c=mel(c,NO*.6,p.gu*(lx>.92)*(lz>.08)*.95)
    ks=mel(np.broadcast_to(A(.075,.056,.042),(len(V),3)),A(.030,.023,.019),f1);cn=te*ss(.36,.60,lz);ks=mel(ks,A(.060,.045,.036),cn*.6);ks=mel(ks,A(.210,.165,.120),cn*ss(.47,.56,lz)*.55);c=c*(1-p.co[:,None])+ks*(.7+.6*f2)[:,None]*p.co[:,None];dep=dep+.0022*p.co*te*(p.n(60,2,71)-.5)
    s.u=U*E;return c,dep,(.35+.4*nz)*p.pe,.75*p.pe
s.u=U*E
finit(s,'menoceras',peau_,1.35*E,OUT,H>.0070,lambda c:t.loc(c/E)[0]>-.24,tris=32000,rough=.86,ombre=.32,relief=.0026,grain=(95.,190.),iris=(.13,.062,.026),pupille=(1.2,.85),teteuv=1.8,uvang=.80,dents=(.70,.60,.42),cb=A(-.25,0,0),post=lambda V:V*E)
