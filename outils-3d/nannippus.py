# Nannippus peninsulatus, 0,9 m au garrot (59,6 kg estimés). Mâchoire du musée de Floride (« Nannippus Tyner FLMNH », Commons) : museau fin, joue très haute à l'arrière ; silhouette d'un petit cheval à trois doigts (squelette de Parahippus du même musée, CC BY 4.0), affinée : canons plus longs, doigts de côté minuscules qui ne touchent plus le sol (notes : recherche/sites-2.md).
# Supposés : pelage roux à ventre clair (modèle : kiang, âne sauvage du Tibet), crinière dressée, oreilles, queue.
import sys,os
OUTILS,OUT,H=sys.argv[-3],sys.argv[-2],float(sys.argv[-1]);sys.path[:0]=[os.path.dirname(os.path.abspath(__file__)),OUTILS]
from mammifere import *
import detail_commun as dc
cone0=dc.cone;dc.cone=lambda b,d,l,r,cb,*z:cone0(b,d,l,r,cb,.60,12,7)
E=.70;U=.55;s=Bete(-.12,2.30,.34,-.03,1.92,H,U);deux=(1,-1);CRIN=(0,1,0);SABOT=(0,0,1)
corps=[(.03,1.09,.965,.064),(.10,1.185,.935,.106),(.22,1.243,.912,.140),(.38,1.252,.888,.156),(.56,1.236,.856,.167),(.74,1.232,.822,.171),(.92,1.244,.790,.167),(1.08,1.288,.768,.153),(1.20,1.304,.782,.138),(1.30,1.285,.838,.116),(1.37,1.25,.918,.094)]
s.chain([tb(*q) for q in corps],k=.045,n=6);cou=[(1.29,0,1.10,.162,.60),(1.42,0,1.195,.152,.56),(1.535,0,1.302,.142,.52),(1.630,0,1.420,.124,.54),(1.710,0,1.535,.106,.64)];s.chain(cou,k=.05,n=6);Q=axe([(x,0,(t+b)/2,(t-b)/2) for x,t,b,w in corps[:9]]+[c[:4] for c in cou[1:]],8)
ARG,ARD=((.20,.098,1.00),(.365,.122,.830),(.128,.106,.568)),((.19,-.098,1.00),(.325,-.122,.820),(.028,-.106,.582))
AVG,AVD=((1.27,.092,.98),(1.135,.120,.805),(1.147,.108,.470)),((1.29,-.092,.98),(1.195,-.120,.795),(1.237,-.108,.474))
BRG,BRD,BVG,BVD=(.178,.110,.150),(.064,-.110,.150),(1.152,.113,.146),(1.257,-.113,.146)
for P in(ARG,ARD):s.membre(P,(.122,.102,.064,.048,.031,.033))
for P in(AVG,AVD):s.membre(P,(.090,.071,.053,.043,.029,.032))
def pied(c,b):                                                   # canon, boulet, paturon et grand sabot ; deux petits doigts qui ne portent presque plus
    x,y,z=b;m=lambda q:tuple(c[i]+(b[i]-c[i])*q for i in range(3));s.chain([(*c,.033),(*m(.20),.026),(*m(.65),.0235),(*b,.031)],k=.015,n=5);s.chain([(*b,.030),(x+.022,y,z-.042,.025),(x+.042,y,z-.076,.027)],k=.012,n=4)
    s.chain([(x+.045,y,.070,.029),(x+.058,y,.038,.037),(x+.066,y,.004,.043)],SABOT,.006,4)
    for e in(-1,1):s.chain([(x-.016,y+e*.020,z+.050,.011),(x-.014,y+e*.034,z+.004,.0135),(x-.012,y+e*.040,z-.026,.0115)],k=.005,n=4);s.chain([(x-.010,y+e*.041,z-.034,.0125),(x-.003,y+e*.042,z-.060,.0125)],SABOT,.002,3)
for P,B in((ARG,BRG),(ARD,BRD),(AVG,BVG),(AVD,BVD)):pied(P[2],B)
for P in(ARG,ARD):c=P[2];s.chain([(c[0]+.005,c[1],c[2]+.01,.030),(c[0]-.020,c[1],c[2]+.032,.023),(c[0]-.018,c[1],c[2]+.070,.018)],k=.035)                             # jarret
for y in deux:
    s.ell((.14,y*.080,1.01),(.095,.072,.16),k=.06);s.chain([(.32,y*.106,1.06,.068),(.34,y*.116,.94,.062)],k=.06)                                                                   # croupe, cuisse
    s.chain([(1.10,y*.078,1.19,.052),(1.19,y*.102,1.06,.067),(1.25,y*.098,.95,.058)],k=.07);s.chain([(1.125,y*.118,.820,.040),(1.105,y*.114,.850,.031)],k=.05)                # omoplate, coude
    s.chain([(1.33,y*.046,1.15,.074),(1.49,y*.046,1.262,.069),(1.630,y*.042,1.445,.058)],k=.05)
s.chain([(.06,0,1.07,.042),(.0,0,1.02,.036),(-.035,0,.90,.036),(-.046,0,.74,.044),(-.046,0,.58,.040),(-.038,0,.45,.010)],CRIN,.022,6)
# ---------- tête : 0 = articulation de la mâchoire, 1 = bout du nez
t=Tete(s,(1.782,0,1.578),.446,.78,.012,(.0,-.05));L=t.L
X=(.0,.10,.20,.30,.42,.55,.68,.78,.86,.92,.965);TO=(.225,.242,.250,.250,.244,.226,.206,.194,.186,.166,.118);WI=(.138,.154,.168,.158,.128,.106,.095,.096,.102,.098,.076);LI=(-.052,-.055,-.058,-.060,-.058,-.054,-.050,-.046,-.042,-.038,-.035)
t.machoires(X,TO,WI,LI,[(-.02,-.085,-.350,.122),(.10,-.088,-.392,.134),(.25,-.088,-.368,.120),(.42,-.084,-.312,.096),(.58,-.080,-.246,.084),(.72,-.074,-.192,.078),(.83,-.068,-.156,.077),(.90,-.062,-.132,.068)])
t.el((.955,0,.035),(.050,.075,.074),k=.04)                                       # lèvre du haut
for y in deux:
    t.ch([(.46,y*.124,.030,.034),(.32,y*.160,.030,.038),(.16,y*.170,.060,.040),(.03,y*.155,.090,.042)],k=.040,n=6);t.ch([(.05,y*.125,-.10,.115),(.09,y*.122,-.24,.110),(.24,y*.108,-.23,.095)],k=.06)      # pommette, grande joue plate
    t.ch([(.10,y*.095,.150,.105),(-.06,y*.090,.130,.110)],k=.06);t.ch([(.35,y*.122,.192,.028),(.255,y*.150,.198,.030),(.15,y*.156,.170,.030)],k=.028)                       # tempe, arcade
    t.ch([(1.000,y*.038,.064,.018),(.975,y*.066,.086,.024),(.930,y*.088,.104,.016)],GUEULE,.014,5,True);t.ch([(.955,y*.052,.134,.022),(.905,y*.082,.138,.026),(.850,y*.094,.112,.022)],k=.028)            # naseau
    t.ch([(x,y*float(np.interp(x,X,WI))*.90,float(np.interp(x,X,LI))-.012,r) for x,r in((.20,.050),(.34,.046),(.48,.044),(.60,.038),(.71,.030))],k=.030);t.ch([(.14,y*.156,.0,.050),(.32,y*.146,-.010,.046),(.50,y*.112,-.010,.040),(.68,y*.092,-.030,.030)],k=.045)      # joue : la bouche ne remonte pas jusqu'à l'oeil
    oreille(s,t.w(-.050,y*.095,.215),A(-.10,y*.36,.94),A(.85,y*.52,0),.185,.036,.015)
t.el((.20,0,-.06),(.28,.125,.10),k=.03);t.ch([(.06,0,-.14,.080,1.5),(.26,0,-.135,.075,1.4),(.46,0,-.120,.055,1.6),(.64,0,-.100,.045,1.5)],k=.03,bas=True);t.dents([.905,.880],[.850,.828],.005,.005,5)
t.nar=(.955,.078,.090,.030);t.oeil(.250,.170,.110,.054)
s.chain([(*t.w(.34,0,-.26),.075*L,1.2),(*t.w(.10,0,-.25),.13*L,1.1),(1.690,0,1.430,.092,.8),(1.60,0,1.330,.108,.65)],k=.04)                                                      # gorge
crin=[tuple(t.w(.17,0,.262))+(.014,.7),tuple(t.w(.02,0,.290))+(.030,.36),tuple(t.w(-.14,0,.250))+(.052,.28),(1.640,0,1.652,.052,.26),(1.545,0,1.556,.044,.26),(1.445,0,1.448,.042,.26),(1.330,0,1.348,.036,.30),(1.220,0,1.306,.020,.5)];s.chain(crin,CRIN,.010,7)
s.d=np.maximum(s.d,-s.ax[2][None,None,:])                                        # sabots posés à plat
# ---------- os (mêmes noms que l'ancien modèle pour la vitrine)
for n in(('bassin',(.22,0,.95),(.62,0,.96),'',.22),('torse',(.62,0,.96),(1.18,0,1.01),'bassin',.25),('cou1',(1.30,0,1.09),(1.505,0,1.255),'torse',.17),('cou2',(1.505,0,1.255),(1.71,0,1.54),'cou1',.13),('tete',tuple(t.w(-.06,0,.08)),tuple(t.w(.95,0,.04)),'cou2',.100),('queue1',(.05,0,1.05),(-.035,0,.84),'bassin',.045),('queue2',(-.035,0,.84),(-.042,0,.47),'queue1',.05)):s.os(*n)
s.os('machoire',tuple(t.w(.04,0,-.19)),tuple(t.w(.86,0,-.120,True)),'tete',.046);s.os('mandibule',tuple(t.w(.12,.08,-.25,True)),tuple(t.w(.80,.05,-.15,True)),'machoire',.044,True);s.os('joue',tuple(t.w(.0,.14,.03)),tuple(t.w(.36,.13,.0)),'tete',.045,True);s.os('museau',tuple(t.w(.36,.08,.06)),tuple(t.w(.92,.06,.035)),'tete',.044,True);s.os('levre',tuple(t.w(.42,.095,-.082,True)),tuple(t.w(.90,.055,-.066,True)),'machoire',.036,True)
for y,g in((1,'_G'),(-1,'_D')):s.os('oreille'+g,tuple(t.w(-.055,y*.11,.25)),tuple(t.w(-.09,y*.22,.57)),'tete',.034)
for g,P,b,noms,pa,r in(('_G',AVG,BVG,('epaule','avantbras','main','doigts'),'torse',(.12,.070,.045,.050)),('_D',AVD,BVD,('epaule','avantbras','main','doigts'),'torse',(.12,.070,.045,.050)),('_G',ARG,BRG,('cuisse','jambe','pied','sabot'),'bassin',(.15,.080,.045,.050)),('_D',ARD,BRD,('cuisse','jambe','pied','sabot'),'bassin',(.15,.080,.045,.050))):
    a,k,c=P;s.os(noms[0]+g,a,k,pa,r[0]);s.os(noms[1]+g,k,c,noms[0]+g,r[1]);s.os(noms[2]+g,c,b,noms[1]+g,r[2]);s.os(noms[3]+g,b,(b[0]+.065,b[1],.02),noms[2]+g,r[3])
FO,SO,CL,NO,CH_=A(.330,.128,.046),A(.055,.028,.018),A(.740,.640,.500),A(.018,.014,.012),A(.250,.085,.030)
def peau_(V,N,mat):
    s.u=U;p=reperes_(s,t,Q,V,N,mat,te=(-.30,-.10),tz=(-.55,-.44),zj=.64,zp=.17,xc=1.36);st=meches(p,t,(-.05,0,-1),0.,1.06);p.cu=p.cu*ss(.080,.066,p.ay);h,te,mb,f1,f2,f3,lx,lz=p.h,p.te,p.mb,p.f1,p.f2,p.f3,p.lx,p.lz;w=(1-te)*(1-mb);cr=p.cr;z=p.z;al=np.abs(p.ly);jo=te*ss(.70,.80,al/np.interp(lx,t.X,t.WI))*ss(.80,.72,lx);p.gu=p.gu*(1-jo);p.pe=(1-p.gu)*(1-p.co)
    c=np.broadcast_to(FO,(len(V),3)).copy();c=mel(c,CH_*.62,ss(.62,1.0,h+.30*(f1-.5))*.70*w);ve=ss(.45,.37,h+.12*(f1-.5)+.05*(f3-.5))*ss(.40,.58,p.x+.10*(f1-.5)+.35*(.5-h))*(1-ss(2.6,1.2,p.JO))*w*(1-.75*p.cou);c=mel(c,CL,ve*.94);c=mel(c,CL,ss(.115,.055,p.x+.05*(f1-.5)+.12*(p.z-.95))*ss(1.12,1.04,p.z)*ss(.72,.84,p.z)*(1-ss(.062,.040,p.ay))*.85);c=mel(c,CL,ss(1.08,1.20,p.x)*ss(.33,.22,h+.10*(f1-.5))*p.cou*(1-te)*.85);c=mel(c,SO,ss(.026,.010,p.ay+.010*(f1-.5))*ss(.80,.95,h)*w*(1-p.cou)*.92)      # ventre et gorge clairs au bord net, raie du dos
    av=np.exp(-((p.x-(1.10-.32*(z-.95)))/.050)**2)*ss(1.10,.98,z)*ss(.80,.88,z);c=mel(c,CL,mb*.80*ss(.95,.55,z+.10*(f1-.5)));c=mel(c,CL,av*.30*(1-te))
    c=mel(c,FO*.75,ss(.40,.15,z+.06*(f1-.5))*mb*.40);c=mel(c,NO*1.7,cr*.90);c=mel(c,NO*1.7,ss(1.04,.90,z)*p.cu*.95)
    # tête : museau et tour de l'oeil clairs, bout du nez sombre
    ex,ey,ez,er=t.ye;lh=np.interp(lx,t.X,t.TO);c=mel(c,CH_*.55,te*ss(.66,.98,lz/lh+.22*(f1-.5))*.62);c=mel(c,CL,te*ss(-.06,-.26,lz+.06*(f1-.5))*.74);c=mel(c,CL,te*ss(.58,.74,lx+.10*(f1-.5))*.80);c=mel(c,CL,te*np.exp(-(np.hypot((lx-ex)/2.1,(lz-ez)/1.9)/er)**4)*.34)
    c=mel(c,NO*1.5,te*np.exp(-(np.hypot((lx-ex)/1.30,(lz-ez)/1.10)/er)**6)*.92);nz=te*ss(.875,.945,lx+.08*(f1-.5));c=mel(c,A(.085,.062,.054)*(.7+.6*f2)[:,None],nz*.90);c=mel(c,NO,tache(p,.948,.076,.092,.032)*te*.95)
    li=te*ss(.022,.008,np.abs(lz-np.interp(lx,t.X,LI)))*ss(.74,.80,lx);c=mel(c,NO*1.8,li*.6);poil=p.pe*(1-nz);dep=poil*(.0048*(st-.5)*(1-.40*te)*(1+2.2*cr+2.2*p.cu)+.005*(f1-.5)*(1-te))+plis(p,U*.7,.070,.45)
    c=c*(1-poil+poil*(.64+.72*st))[:,None]*(.84+.32*f2)[:,None];lv=mel(np.broadcast_to(A(.40,.15,.12),(len(V),3)),(.12,.03,.028),ss(.45,.18,lx));c=mel(c,lv*(.8+.4*f2)[:,None],p.gu*(lz<.02)*te);c=mel(c,A(.200,.120,.085),p.gu*(lz>.15)*(lx<.2)*.95);c=mel(c,NO*.6,p.gu*(lx>.88)*(lz>.03)*.95)
    ks=mel(np.broadcast_to(A(.070,.052,.040),(len(V),3)),A(.028,.021,.017),f1);c=c*(1-p.co[:,None])+ks*(.7+.6*f2)[:,None]*p.co[:,None]
    s.u=U*E;return c,dep,(.10+.5*nz)*p.pe,.9*p.pe
s.u=U*E
finit(s,'nannippus',peau_,.97*E,OUT,H>.0062,lambda c:t.loc(c/E)[0]>-.24,tris=34000,rough=.80,ombre=.24,relief=.0018,grain=(110.,220.),iris=(.075,.034,.016),pupille=(1.5,.65),teteuv=1.9,uvang=.80,dents=(.70,.60,.42),cb=A(-.30,0,0),post=lambda V:V*E)
