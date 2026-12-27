# Moropus, 2,4 m au garrot. Silhouette et pattes mesurées sur les squelettes de Londres (« Natural History Museum, London Moropus », Commons, CC BY-SA 4.0) et de New York (« Annual report… 1917 », Commons, sans restriction) ; crâne mesuré de profil sur « Moropus elatus 43 » (Commons, CC BY-SA 3.0).
# Long cou relevé, tête de cheval au museau pointu, dos qui descend vers la croupe, trois doigts par patte à grandes griffes, la plus grande à l'intérieur de la main. Pelage, rayures claires, crinière, oreilles, lèvres et couleurs : supposés.
import sys,os
OUTILS,OUT,H=sys.argv[-3],sys.argv[-2],float(sys.argv[-1]);sys.path[:0]=[os.path.dirname(os.path.abspath(__file__)),OUTILS]
from mammifere import *
import detail_commun as dc
cone0,mater0=dc.cone,dc.mater;dc.cone=lambda b,d,l,r,cb,*z:cone0(b,d,l,r,cb,.60,14,9);dc.mater=lambda n,c,r:mater0(n,(.26,.185,.115) if n=='griffes' else c,r)
E=1.558;U=.70;s=Bete(-.14,2.62,.42,-.03,2.06,H,U);deux=(1,-1);CRIN=(0,1,0)
corps=[(.03,1.10,.88,.08),(.11,1.23,.82,.15),(.24,1.335,.78,.205),(.42,1.405,.765,.230),(.62,1.455,.745,.250),(.82,1.490,.725,.268),(1.00,1.515,.715,.272),(1.16,1.535,.715,.262),(1.30,1.540,.73,.242),(1.43,1.525,.80,.212),(1.54,1.50,.90,.180)]
s.chain([tb(*q) for q in corps],k=.05,n=6);cou=[(1.46,0,1.22,.270,.66),(1.60,0,1.335,.225,.66),(1.73,0,1.475,.182,.72),(1.85,0,1.61,.155,.80),(1.95,0,1.72,.145,.85)];s.chain(cou,k=.06,n=6);Q=axe([(x,0,(t+b)/2,(t-b)/2) for x,t,b,w in corps[:9]]+[c[:4] for c in cou[1:]],8)
ARG,ARD=((.25,.135,.97),(.47,.185,.61),(.215,.160,.265)),((.24,-.135,.97),(.41,-.185,.59),(.060,-.160,.290))
AVG,AVD=((1.49,.150,1.03),(1.28,.190,.72),(1.300,.165,.280)),((1.51,-.150,1.03),(1.36,-.190,.71),(1.470,-.165,.285))
BRG,BRD,BVG,BVD=(.285,.160,.090),(.120,-.160,.090),(1.335,.165,.092),(1.510,-.165,.092)
for P in(ARG,ARD):s.membre(P,(.200,.165,.105,.090,.066,.066))
for P in(AVG,AVD):s.membre(P,(.155,.130,.096,.085,.066,.068))
def pied(c,b,cap,os_,Ls,r):                                      # trois doigts courts, griffes portées en avant et relevées à la base ; Ls : de l'intérieur vers l'extérieur
    x,y,z=b;sg=np.sign(y);m=lambda q:tuple(c[i]+(b[i]-c[i])*q for i in range(3));s.chain([(*c,.066),(*m(.35),.058),(*m(.7),.062),(*b,.070)],k=.02,n=5);s.ell((x+.018,y,.048),(.082,.082,.046),k=.035)
    for i,l in enumerate(Ls):
        e=(i-1)*sg;a=cap+e*.17;d=A(math.cos(a),math.sin(a),0);o=A(-math.sin(cap),math.cos(cap),0)*e*.050;p=lambda v,h,q:(x+o[0]+d[0]*v,y+o[1]+d[1]*v,h,q)
        s.chain([p(.0,.088,.042),p(.050,.098,.040),p(.095,.084,.036)],k=.012,n=4);s.griffes.append((os_,A(*p(.082,.080,0)[:3]),d+A(0,0,.16),l,r*(l/Ls[0])**.5,A(0,0,-.62)))
pied(ARG[2],BRG,.04,'orteils_G',(.105,.112,.098),.031);pied(ARD[2],BRD,-.04,'orteils_D',(.105,.112,.098),.031);pied(AVG[2],BVG,.05,'griffes_G',(.165,.140,.122),.038);pied(AVD[2],BVD,-.05,'griffes_D',(.165,.140,.122),.038)
for y in deux:
    s.ell((.18,y*.115,1.02),(.16,.105,.20),k=.08);s.chain([(.44,y*.160,1.12,.09),(.45,y*.175,.92,.10)],k=.08)                                                                  # croupe, cuisse
    s.chain([(1.24,y*.120,1.40,.070),(1.36,y*.165,1.20,.105),(1.47,y*.165,1.02,.110)],k=.07);s.chain([(1.25,y*.185,.735,.062),(1.205,y*.180,.765,.032)],k=.04)                 # omoplate, coude
    s.chain([(1.52,y*.075,1.32,.115),(1.70,y*.065,1.47,.095),(1.88,y*.055,1.66,.075)],k=.06)                                                                                  # muscles du cou
for P,B in((ARG,BRG),(ARD,BRD)):c=P[2];s.chain([(c[0]+.01,c[1],c[2]+.01,.050),(c[0]-.030,c[1],c[2]+.040,.036),(c[0]-.040,c[1],c[2]+.085,.020)],k=.04)                     # talon
s.chain([(.08,0,1.17,.058),(.01,0,1.11,.042),(-.045,0,1.00,.030),(-.060,0,.88,.025),(-.058,0,.77,.031),(-.052,0,.68,.032),(-.046,0,.58,.010)],k=.03,n=6)
# ---------- tête : 0 = articulation de la mâchoire, 1 = bout du nez
t=Tete(s,(2.03,0,1.745),.435,.40,.10,(.0,-.05));L=t.L
X=(.0,.10,.20,.30,.42,.55,.68,.78,.86,.92,.965);TO=(.225,.240,.250,.245,.225,.212,.205,.198,.180,.140,.085);WI=(.140,.155,.165,.158,.134,.116,.106,.106,.108,.098,.072);LI=(-.050,-.052,-.054,-.054,-.052,-.050,-.046,-.042,-.040,-.038,-.036)
t.machoires(X,TO,WI,LI,[(-.02,-.080,-.315,.128),(.10,-.085,-.345,.135),(.25,-.082,-.338,.118),(.42,-.078,-.318,.100),(.58,-.074,-.285,.090),(.72,-.070,-.235,.084),(.83,-.066,-.185,.080),(.90,-.062,-.142,.066)])
t.el((.955,0,.040),(.050,.072,.072),k=.04)                                       # lèvre du haut, souple
for y in deux:
    t.ch([(.44,y*.128,.030,.036),(.32,y*.160,.045,.040),(.18,y*.172,.060,.042),(.03,y*.158,.080,.044)],k=.040,n=6);t.ch([(.06,y*.130,-.09,.105),(.10,y*.128,-.20,.095),(.24,y*.112,-.20,.080)],k=.06)      # pommette, muscle de la joue
    t.ch([(.10,y*.095,.150,.105),(-.06,y*.090,.130,.110)],k=.06);t.ch([(.36,y*.118,.205,.030),(.27,y*.146,.212,.030),(.18,y*.152,.180,.030)],k=.028)                       # tempe, arcade
    t.ch([(1.000,y*.036,.062,.017),(.975,y*.062,.082,.022),(.935,y*.084,.100,.015)],GUEULE,.012,5,True);t.ch([(.955,y*.050,.128,.022),(.905,y*.080,.130,.024),(.850,y*.092,.105,.020)],k=.028)            # narine
    oreille(s,t.w(-.060,y*.105,.205),A(-.35,y*.42,.92),A(.80,y*.62,0),.165,.043,.016)
for y in deux:t.ch([(x,y*float(np.interp(x,X,WI))*.90,float(np.interp(x,X,LI))-.012,r) for x,r in((.20,.050),(.32,.046),(.44,.040),(.54,.028))],k=.030);t.ch([(.14,y*.152,.010,.046),(.30,y*.143,-.002,.044),(.46,y*.112,-.004,.034)],k=.045)      # joue : la bouche ne remonte pas jusqu'à l'oeil
t.el((.20,0,-.06),(.28,.125,.10),k=.03);t.ch([(.06,0,-.13,.075,1.6),(.26,0,-.125,.070,1.5),(.44,0,-.115,.050,1.6)],k=.03,bas=True);t.dents([.72-.055*i for i in range(4)],[.888,.868],.030,.020,5)
t.nar=(.955,.075,.085,.030);t.oeil(.262,.160,.140,.040)
s.chain([(*t.w(.36,0,-.24),.075*L,1.3),(*t.w(.12,0,-.22),.13*L,1.2),(*t.w(-.12,0,-.14),.19*L,1.),(1.84,0,1.56,.115)],k=.05)                                                 # gorge
crin=[tuple(t.w(.16,0,.255))+(.016,.7),tuple(t.w(-.02,0,.275))+(.034,.45),tuple(t.w(-.20,0,.220))+(.042,.36),(1.835,0,1.765,.050,.32),(1.71,0,1.655,.054,.30),(1.58,0,1.575,.052,.30),(1.44,0,1.545,.044,.34),(1.28,0,1.548,.030,.45),(1.12,0,1.528,.016,.7)];s.chain(crin,CRIN,.014,7)
# ---------- os (mêmes noms que l'ancien modèle pour la vitrine)
for n in(('bassin',(.26,0,1.04),(.72,0,1.10),'',.27),('torse',(.72,0,1.10),(1.38,0,1.18),'bassin',.30),('cou1',(1.50,0,1.25),(1.73,0,1.475),'torse',.20),('cou2',(1.73,0,1.475),(1.97,0,1.72),'cou1',.15),('tete',tuple(t.w(-.06,0,.08)),tuple(t.w(.95,0,.04)),'cou2',.105),('queue1',(.07,0,1.15),(-.05,0,.62),'bassin',.05)):s.os(*n)
s.os('machoire',tuple(t.w(.04,0,-.17)),tuple(t.w(.86,0,-.120,True)),'tete',.046);s.os('mandibule',tuple(t.w(.12,.08,-.22,True)),tuple(t.w(.80,.05,-.15,True)),'machoire',.044,True);s.os('joue',tuple(t.w(.0,.14,.03)),tuple(t.w(.34,.13,.0)),'tete',.045,True);s.os('museau',tuple(t.w(.36,.08,.06)),tuple(t.w(.92,.06,.035)),'tete',.044,True);s.os('levre',tuple(t.w(.36,.095,-.078,True)),tuple(t.w(.90,.055,-.066,True)),'machoire',.036,True)
for y,g in((1,'_G'),(-1,'_D')):s.os('oreille'+g,tuple(t.w(-.075,y*.12,.24)),tuple(t.w(-.19,y*.24,.55)),'tete',.036)
for g,P,b,noms,pa,r in(('_G',AVG,BVG,('epaule','avantbras','main','griffes'),'torse',(.16,.10,.075,.075)),('_D',AVD,BVD,('epaule','avantbras','main','griffes'),'torse',(.16,.10,.075,.075)),('_G',ARG,BRG,('cuisse','jambe','pied','orteils'),'bassin',(.19,.115,.075,.075)),('_D',ARD,BRD,('cuisse','jambe','pied','orteils'),'bassin',(.19,.115,.075,.075))):
    a,k,c=P;s.os(noms[0]+g,a,k,pa,r[0]);s.os(noms[1]+g,k,c,noms[0]+g,r[1]);s.os(noms[2]+g,c,b,noms[1]+g,r[2]);s.os(noms[3]+g,(b[0]+.03,b[1],b[2]-.01),(b[0]+.20,b[1],.05),noms[2]+g,r[3])
FO,SO,CL,NO,CH_=A(.225,.088,.034),A(.045,.024,.016),A(.480,.330,.200),A(.018,.013,.011),A(.330,.145,.055)
def peau_(V,N,mat):
    s.u=U;p=reperes_(s,t,Q,V,N,mat,te=(-.34,-.12),tz=(-.52,-.42),zj=.52,zp=.18,xc=1.50);st=meches(p,t,(.03,0,-1),0.,1.08);h,te,mb,f1,f2,f3,lx,lz=p.h,p.te,p.mb,p.f1,p.f2,p.f3,p.lx,p.lz;w=(1-te)*(1-mb);cr=p.cr;al=np.abs(p.ly);jo=te*ss(.70,.80,al/np.interp(lx,t.X,t.WI))*ss(0.6,0.52,lx);p.gu=p.gu*(1-jo);p.pe=(1-p.gu)*(1-p.co)
    c=np.broadcast_to(FO,(len(V),3)).copy();c=mel(c,SO,ss(.70,1.04,h+.30*(f1-.5))*.72*w);c=mel(c,CH_,np.exp(-((h-.48+.25*(f3-.5))/.18)**2)*.62*w);c=mel(c,CL,ss(.24,.05,h+.24*(f1-.5))*ss(.19,.12,p.ay)*ss(.20,.40,p.x)*.70*w*(1-.8*p.cou));c=mel(c,CL,p.cou*ss(.20,.02,h+.20*(f1-.5))*.62)
    b=.5+.5*np.cos(2*np.pi*(p.arc+.05*(f1-.5)+.10*(h-.5)**2)/.128);c=mel(c,CL,ss(.80,.95,b+.35*(p.n(6,3,41)-.5))*ss(.26,.40,h)*ss(.98,.80,h)*ss(1.42,1.25,p.arc)*ss(.12,.24,p.x)*(.45+.55*ss(.38,.56,p.n(9,3,47)))*w*(.30+.30*ss(.60,.35,p.arc)))      # fines rayures claires, plus nettes sur la croupe
    c=mel(c,SO,p.bas*.92);c=mel(c,NO*1.5,cr*.94);c=mel(c,NO*1.6,ss(.86,.72,p.z)*p.cu*.95)
    # tête : dessus sombre, joues rousses, gorge et tour de l'oeil clairs, nez nu
    ex,ey,ez,er=t.ye;lh=np.interp(lx,t.X,t.TO);c=mel(c,SO,te*ss(.60,.98,lz/lh+.22*(f1-.5))*.74);c=mel(c,CL,te*ss(-.04,-.20,lz+.06*(f1-.5))*.66);c=mel(c,CL,te*np.exp(-(np.hypot((lx-ex)/2.3,(lz-ez)/2.0)/er)**4)*.50);c=mel(c,SO,te*ss(.56,.80,lx+.12*(f1-.5))*.70)
    c=mel(c,NO*1.6,te*np.exp(-(np.hypot((lx-ex)/1.45,(lz-ez)/1.15)/er)**6)*.92);nz=te*ss(.880,.950,lx+.10*(f1-.5))*ss(-.030,.010,lz);c=mel(c,A(.080,.052,.044)*(.7+.6*f2)[:,None],nz*.92);c=mel(c,NO,tache(p,.948,.072,.088,.032)*te*.95)
    li=te*ss(.022,.008,np.abs(lz-np.interp(lx,t.X,LI)))*ss(.48,.56,lx);c=mel(c,NO*1.8,li*.6);poil=p.pe*(1-nz);dep=poil*(.0066*(st-.5)*(1-.45*te)*(1+1.6*cr+.8*p.cu)+.006*(f1-.5)*(1-te))+plis(p,U*.8,.080,.7)
    c=c*(1-poil+poil*(.55+.90*st))[:,None]*(.80+.40*f2)[:,None];lv=mel(np.broadcast_to(A(.40,.15,.12),(len(V),3)),(.12,.03,.028),ss(.45,.18,lx));c=mel(c,lv*(.8+.4*f2)[:,None],p.gu*(lz<.02)*te);c=mel(c,A(.150,.075,.052),p.gu*(lz>.15)*(lx<.2)*.95);c=mel(c,NO*.6,p.gu*(lx>.88)*(lz>.03)*.95)
    s.u=U*E;return c,dep,(.12+.5*nz)*p.pe,.9*p.pe
s.u=U*E
finit(s,'moropus',peau_,1.21*E,OUT,H>.0070,lambda c:t.loc(c/E)[0]>-.24,tris=34000,rough=.82,ombre=.28,relief=.0020,grain=(110.,220.),iris=(.12,.055,.022),pupille=(1.35,.7),teteuv=1.9,uvang=.80,dents=(.70,.60,.42),cb=A(-.30,0,0),post=lambda V:V*E)
