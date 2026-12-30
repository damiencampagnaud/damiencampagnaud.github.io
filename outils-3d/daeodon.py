# Daeodon, 1,8 m au garrot. Silhouette et pattes mesurées sur le squelette du musée Carnegie (« Daeodon skeleton », Commons, domaine public) ; crâne mesuré de profil et par-dessous sur les planches de 1906 (« Annals of the Carnegie Museum (1906) », pl. XVI et XVII, Commons, sans restriction) ; face vérifiée sur les photos de James St. John (Commons, CC BY 2.0).
# Bosse du garrot portée par de longues épines, pommettes tombantes très écartées, deux paires de bosses sous la mâchoire, canines épaisses ; pattes fines, deux doigts à sabot. Pelage, crinière, oreilles, nez et couleurs : supposés.
import sys,os
OUTILS,OUT,H=sys.argv[-3],sys.argv[-2],float(sys.argv[-1]);sys.path[:0]=[os.path.dirname(os.path.abspath(__file__)),OUTILS]
from mammifere import *
import detail_commun as dc
cone0=dc.cone;dc.cone=lambda b,d,l,r,cb,*z:cone0(b,d,l,r,cb,.85,14,8)
E=1.161;U=.70;s=Bete(-.14,2.58,.42,-.03,1.68,H,U);deux=(1,-1);SABOT=(0,0,1);CRIN=(0,1,0)
corps=croupe([(.04,1.06,.86,.08),(.12,1.17,.80,.15),(.26,1.235,.76,.200),(.44,1.285,.76,.225),(.62,1.335,.74,.245),(.80,1.40,.715,.265),(.97,1.475,.69,.272),(1.10,1.520,.665,.268),(1.24,1.535,.65,.250),(1.36,1.515,.675,.222),(1.47,1.465,.745,.190),(1.58,1.42,.83,.165)],0.04,0.15)
s.chain([tb(x,t,b,w) for x,t,b,w in corps],k=.05,n=6);cou=[(1.48,0,1.13,.285,.66),(1.62,0,1.15,.250,.68),(1.75,0,1.185,.215,.74),(1.88,0,1.225,.185,.82)];s.chain(cou,k=.06,n=6);Q=axe([(x,0,(t+b)/2,(t-b)/2) for x,t,b,w in corps[:10]]+[c[:4] for c in cou[1:]],8)
ARG,ARD=((.21,.135,.97),(.43,.190,.70),(.245,.165,.345)),((.20,-.135,.97),(.38,-.190,.69),(.060,-.165,.385))
AVG,AVD=((1.34,.150,.92),(1.07,.190,.69),(1.075,.165,.345)),((1.36,-.150,.92),(1.13,-.190,.69),(1.27,-.165,.350))
for P in(ARG,ARD):s.membre(P,(.200,.158,.088,.074,.050,.050));fesse(s,P,0.2)
for P in(AVG,AVD):s.membre(P,(.150,.122,.080,.066,.050,.051))
def pied(b,cap):                                                 # deux doigts à sabot, serrés
    x,y,z=b;s.ell((x+.012,y,.080),(.052,.058,.044),k=.03)
    for e in(-1,1):
        a=cap+e*.13;d=A(math.cos(a),math.sin(a),0);o=A(-math.sin(cap),math.cos(cap),0)*e*.031;p=lambda v,h,r,l=.95:(x+o[0]+d[0]*v,y+o[1]+d[1]*v,h,r,l);s.chain([p(-.01,.105,.036),p(.045,.080,.033),p(.080,.060,.031)],k=.008,n=4);s.chain([p(.090,.052,.036),p(.112,.036,.038),p(.146,.013,.018)],SABOT,.004,4)
for y in deux:
    s.chain([(.48,y*.165,1.08,.09),(.46,y*.175,.90,.10)],k=.08)                                                         # croupe, cuisse
    s.chain([(1.16,y*.125,1.36,.070),(1.25,y*.165,1.14,.105),(1.33,y*.165,.96,.105)],k=.07);s.chain([(1.04,y*.185,.715,.058),(1.000,y*.182,.742,.038)],k=.03)                 # omoplate, coude
    s.chain([(1.50,y*.075,1.27,.11),(1.68,y*.075,1.27,.10),(1.84,y*.08,1.30,.085)],k=.07)                                                                                 # muscles du cou
for P,b,r in((ARG,(.300,.165,.110),1),(ARD,(.055,-.165,.110),1),(AVG,(1.065,.165,.110),0),(AVD,(1.295,-.165,.110),0)):
    c=P[2];m=lambda q:tuple(c[i]+(b[i]-c[i])*q for i in range(3));s.chain([(*c,.050),(*m(.35),.041),(*m(.7),.040),(*b,.050)],k=.02,n=5);pied(b,.04*np.sign(b[1]))
    if r:s.chain([(c[0]+.01,c[1],c[2]+.01,.042),(c[0]-.030,c[1],c[2]+.045,.031),(c[0]-.040,c[1],c[2]+.080,.021)],k=.03)                                               # talon
s.chain([(0.13,0,1.10,.056),(0.06,0,1.05,.040),(0.01,0,.94,.028),(-0.005,0,.81,.024),(-0.005,0,.70,.030),(0,0,.62,.030),(0.006,0,.53,.010)],k=.03,n=6)
# ---------- tête : 0 = articulation de la mâchoire, 1 = bout du nez
t=Tete(s,(1.945,0,1.225),.54,.32,.22,(.0,-.06));L=t.L
X=(.0,.10,.20,.30,.42,.55,.68,.80,.88,.94,.975);TO=(.350,.345,.330,.303,.275,.252,.240,.228,.205,.160,.105);WI=(.165,.185,.195,.178,.148,.134,.134,.148,.156,.140,.105);LI=(-.062,-.062,-.060,-.058,-.055,-.052,-.047,-.042,-.036,-.028,-.024)
t.machoires(X,TO,WI,LI,[(-.02,-.085,-.255,.150),(.10,-.090,-.318,.155),(.25,-.086,-.288,.135),(.42,-.080,-.245,.114),(.55,-.076,-.235,.108),(.70,-.070,-.236,.110),(.80,-.066,-.236,.114),(.88,-.062,-.200,.108),(.935,-.056,-.150,.086)])
t.el((.965,0,.055),(.045,.100,.075),k=.04)                                       # bout du nez
for y in deux:
    t.ch([(.34,y*.165,.050,.050),(.27,y*.235,.010,.058),(.225,y*.300,-.045,.060),(.205,y*.340,-.105,.056),(.200,y*.355,-.155,.042)],k=.045,n=6);t.ch([(.24,y*.270,.020,.050),(.10,y*.310,.040,.046),(-.03,y*.285,.055,.050),(-.13,y*.210,.070,.055)],k=.05,n=6)      # pommette tombante, arcade
    t.ch([(.08,y*.170,-.09,.110),(.12,y*.165,-.19,.100),(.24,y*.135,-.18,.080)],k=.06);t.ch([(.08,y*.115,.215,.125),(-.08,y*.115,.190,.130),(-.18,y*.095,.160,.110)],k=.06)      # muscles de la joue et de la tempe
    t.ch([(.36,y*.120,.215,.034),(.27,y*.180,.218,.036),(.18,y*.198,.170,.036)],k=.030)                                                                                         # arcade de l'oeil
    t.ch([(.555,y*.080,-.215,.054),(.548,y*.092,-.258,.041)],k=.035,bas=True);t.ch([(.780,y*.080,-.205,.054),(.772,y*.088,-.232,.042)],k=.035,bas=True)      # bosses sous la mâchoire
    t.ch([(.85,y*.142,.020,.044),(.80,y*.140,.060,.040)],k=.04)                                                                                                             # racine de la canine
    t.ch([(1.012,y*.040,.074,.019),(.988,y*.070,.088,.024),(.945,y*.102,.108,.016)],GUEULE,.012,5,True);t.ch([(.955,y*.060,.158,.024),(.900,y*.098,.160,.026),(.845,y*.115,.130,.022)],k=.028)      # narine
    s.dents.append(('tete',t.w(.858,y*.138,-.010),t.R@A(-.12,y*.14,-1.),.190*L,.040*L));s.dents.append(('tete',t.w(.938,y*.098,-.012),t.R@A(-.05,y*.10,-1.),.085*L,.026*L));s.dents.append(('machoire',t.w(.905,y*.088,-.062,True),t.R@A(.02,y*.22,1.),.150*L,.034*L))
    oreille(s,t.w(-.150,y*.130,.255),A(-.55,y*.58,.75),A(.80,y*.62,0),.175,.050,.018)
t.ch([(.12,0,.335,.050),(-.06,0,.338,.050),(-.20,0,.310,.052),(-.28,0,.240,.050)],k=.05,n=6)                                       # crête du crâne
t.dents([.975]+[.775-.065*i for i in range(8)],[.955]+[.80-.065*i for i in range(8)],.060,.026,5)
t.nar=(.955,.080,.100,.032);t.oeil(.262,.192,.142,.033)
s.chain([(*t.w(.36,0,-.20),.075*L,1.4),(*t.w(.12,0,-.20),.12*L,1.3),(*t.w(-.10,0,-.12),.17*L,1.1),(1.72,0,1.09,.13)],k=.05)                                                    # gorge
crin=[tuple(t.w(.02,0,.375))+(.022,.7),tuple(t.w(-.16,0,.365))+(.044,.42),tuple(t.w(-.32,0,.290))+(.056,.36),(1.64,0,1.415,.060,.34),(1.50,0,1.480,.064,.32),(1.36,0,1.545,.062,.32),(1.22,0,1.565,.054,.34),(1.06,0,1.530,.040,.42),(.90,0,1.455,.024,.6)];s.chain(crin,CRIN,.014,7)
# ---------- os (mêmes noms que l'ancien modèle pour la vitrine)
for n in(('bassin',(.20,0,1.02),(.66,0,1.04),'',.25),('torse',(.66,0,1.04),(1.36,0,1.10),'bassin',.29),('cou',(1.50,0,1.13),(1.86,0,1.23),'torse',.20),('tete',tuple(t.w(-.10,0,.12)),tuple(t.w(.95,0,.06)),'cou',.13),('queue1',(0.11,0,1.08),(0.01,0,.88),'bassin',.05),('queue2',(0.01,0,.88),(0,0,.54),'queue1',.05)):s.os(*n)
s.os('machoire',tuple(t.w(.05,0,-.16)),tuple(t.w(.90,0,-.150,True)),'tete',.055);s.os('mandibule',tuple(t.w(.14,.10,-.20,True)),tuple(t.w(.84,.07,-.17,True)),'machoire',.055,True);s.os('joue',tuple(t.w(.0,.22,.05)),tuple(t.w(.24,.31,-.09)),'tete',.060,True);s.os('museau',tuple(t.w(.30,.09,.08)),tuple(t.w(.93,.08,.055)),'tete',.060,True);s.os('levre',tuple(t.w(.36,.115,-.085,True)),tuple(t.w(.955,.075,-.070,True)),'machoire',.050,True)
for y,g in((1,'_G'),(-1,'_D')):s.os('oreille'+g,tuple(t.w(-.17,y*.16,.30)),tuple(t.w(-.33,y*.31,.50)),'tete',.040)
for g,P,b,noms,pa,r in(('_G',AVG,(1.065,.165,.12),('epaule','avantbras','canonav','main'),'torse',(.15,.085,.055,.055)),('_D',AVD,(1.295,-.165,.12),('epaule','avantbras','canonav','main'),'torse',(.15,.085,.055,.055)),('_G',ARG,(.300,.165,.12),('cuisse','jambe','canon','pied'),'bassin',(.18,.10,.055,.055)),('_D',ARD,(.055,-.165,.12),('cuisse','jambe','canon','pied'),'bassin',(.18,.10,.055,.055))):
    a,k,c=P;s.os(noms[0]+g,a,k,pa,r[0]);s.os(noms[1]+g,k,c,noms[0]+g,r[1]);s.os(noms[2]+g,c,b,noms[1]+g,r[2]);s.os(noms[3]+g,b,(b[0]+.13,b[1],.03),noms[2]+g,r[3])
FO,SO,CL,NO,CH_=A(.185,.105,.058),A(.050,.031,.021),A(.430,.310,.190),A(.018,.013,.011),A(.270,.140,.062)
def peau_(V,N,mat):
    s.u=U;p=reperes_(s,t,Q,V,N,mat,te=(-.40,-.20),tz=(-.52,-.42),zj=.50,zp=.16,xc=1.56);st=meches(p,t,(.03,0,-1),0.,1.0);h,te,mb,f1,f2,f3,lx,lz=p.h,p.te,p.mb,p.f1,p.f2,p.f3,p.lx,p.lz;al=np.abs(p.ly);w=(1-te)*(1-mb);cr=p.cr
    c=np.broadcast_to(FO,(len(V),3)).copy();c=mel(c,SO,ss(.62,1.0,h+.34*(f1-.5))*.80*w);c=mel(c,CH_,np.exp(-((h-.46+.25*(f3-.5))/.16)**2)*.55*w);c=mel(c,CL,ss(.24,.04,h+.24*(f1-.5))*ss(.19,.12,p.ay)*ss(.40,.56,p.x)*.62*w)
    b=.5+.5*np.cos(2*np.pi*(p.arc+.16*(f1-.5)+.05*(h-.5))/.150);c=mel(c,SO,ss(.62,.92,b+.55*(p.n(5,3,41)-.5))*ss(.26,.50,h)*ss(1.50,1.20,p.arc)*w*.26)                             # bandes sombres diffuses sur les flancs
    c=mel(c,SO,p.bas*.90);c=mel(c,NO*1.5,cr*.92);c=mel(c,NO*1.6,ss(.80,.66,p.z)*p.cu*.95)
    # tête : masque sombre du front au nez, joues et mâchoire claires, bosses de la mâchoire nues
    ex,ey,ez,er=t.ye;lh=np.interp(lx,t.X,t.TO);c=mel(c,SO,te*ss(.50,.92,lz/lh+.22*(f1-.5))*.82);c=mel(c,CL,te*ss(.0,-.14,lz+.06*(f1-.5))*.62);fl=te*ss(.22,.32,al)*ss(.10,.0,lz)*ss(.05,.14,lx);c=mel(c,A(.300,.155,.095),fl*.62);c=mel(c,SO,te*np.exp(-(np.hypot((lx-ex)/2.4,(lz-ez)/2.0)/er)**4)*.75)
    c=mel(c,NO*1.6,te*np.exp(-(np.hypot((lx-ex)/1.45,(lz-ez)/1.15)/er)**6)*.92);nz=te*ss(.880,.960,lx+.10*(f1-.5))*ss(-.030,.010,lz);c=mel(c,A(.085,.052,.045)*(.7+.6*f2)[:,None],nz*.92);c=mel(c,NO,tache(p,.950,.085,.103,.036)*te*.95)
    li=te*ss(.020,.007,np.abs(lz-np.interp(lx,t.X,LI)))*(lx>.15);c=mel(c,NO*1.8,li*.6);poil=p.pe*(1-nz)*(1-.75*fl)
    dep=poil*(.0070*(st-.5)*(1-.45*te)*(1+1.8*cr+.8*p.cu)+.006*(f1-.5)*(1-te))+plis(p,U*.8,.080,.8)-.0028*fl*pli((lz+.35*al+.03*f1)/.040,.2)*p.pe
    vp=te*ss(.55,.75,lx)*ss(.14,.04,lz)*(centres(V/.028,9,.5)[0]<.13);c=mel(c,NO,vp*.6)
    c=c*(1-poil+poil*(.52+.96*st))[:,None]*(.80+.40*f2)[:,None];lv=mel(np.broadcast_to(A(.40,.15,.12),(len(V),3)),(.12,.03,.028),ss(.45,.18,lx));c=mel(c,lv*(.8+.4*f2)[:,None],p.gu*(lz<.04)*te);c=mel(c,A(.150,.075,.052),p.gu*(lz>.15)*(lx<.1)*.95);c=mel(c,NO*.6,p.gu*(lx>.85)*(lz>.05)*.95)
    ks=mel(np.broadcast_to(A(.060,.046,.036),(len(V),3)),A(.018,.015,.013),f1);c=c*(1-p.co[:,None])+ks*(.7+.6*f2)[:,None]*p.co[:,None]
    s.u=U*E;return c,dep,(.12+.5*nz+.4*fl)*p.pe,.9*p.pe
s.u=U*E
finit(s,'daeodon',peau_,1.10*E,OUT,H>.0070,lambda c:t.loc(c/E)[0]>-.26,tris=34000,rough=.84,ombre=.28,relief=.0022,grain=(110.,220.),iris=(.20,.085,.025),pupille=(1.35,.7),teteuv=1.8,uvang=.70,dents=(.72,.61,.42),cb=A(-.30,0,0),post=lambda V:V*E)
