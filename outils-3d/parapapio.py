# Parapapio broomi, mâle, tête et corps ≈ 73 cm et queue ≈ 50 cm (supposés, d'après le babouin jaune, de poids voisin). Crâne : photos de Brasil et al. (Commons, CC BY 4.0) et des Annals of the South African Museum, 1971 : museau court et large, profil presque droit du front au nez.
# Supposés : membres (proportions de babouin), pelage, couleurs, oreilles, queue.
import sys,os
OUTILS,OUT,H=sys.argv[-3],sys.argv[-2],float(sys.argv[-1]);sys.path[:0]=[os.path.dirname(os.path.abspath(__file__)),OUTILS]
from primates import *
deux=(1,-1);s=Bete(.19,1.275,.17,-.012,.765,H,.36)
s.chain([tb(*q) for q in((.475,.500,.425,.040),(.52,.530,.385,.066),(.60,.548,.342,.080),(.70,.553,.314,.086),(.80,.559,.290,.092),(.90,.566,.280,.092),(.98,.573,.300,.083),(1.035,.580,.362,.066))],k=.02,n=6)
s.chain([(.985,0,.500,.080,1.0),(1.035,0,.542,.076,1.0),(1.072,0,.578,.070,1.0),(1.097,0,.606,.062,1.)],k=.03)
QU=[(.505,0,.488,.030),(.440,0,.530,.0235),(.375,0,.552,.0200),(.312,0,.533,.0185),(.270,0,.474,.0178),(.250,0,.400,.0172),(.243,0,.325,.0165),(.246,0,.255,.0150),(.254,0,.205,.0090)];s.chain(QU,k=.018,n=6)
AV={1:(1.062,.068,.050),-1:(.925,-.068,.050)};AR={1:(.480,.068,.062),-1:(.592,-.068,.062)};PO={}
for y in deux:
    s.ell((.535,y*.045,.462),(.064,.046,.068),k=.03);s.ell((.985,y*.060,.492),(.058,.036,.078),k=.03);s.ell((.478,y*.021,.428),(.012,.016,.022),NU,k=.008)      # croupe, épaule, coussin de la fesse
    a=(.995,y*.066,.474);w=AV[y];c=ik(a,w,.212,.226,(-1,y*.25,0));membre(s,(a,c,w),(.044,.040,.029,.030,.024,.0170),.022);main_(s,(w[0]+.006,w[1],.032),(1,y*.06,-.10),(0,-y,0),(0,0,-1),.150,curl=.13,ep=1.04,larg=1.05,pouce=(.62,.55,.10),doigts=(.42,.50,.49,.40));PO[y]=(a,c,w)
    a=(.555,y*.058,.455);w=AR[y];c=ik(a,w,.225,.215,(1,y*.18,0));membre(s,(a,c,w),(.064,.055,.036,.033,.025,.0180),.026);s.chain([(w[0]-.020,w[1],.032,.0180),(w[0]+.012,w[1],.036,.0190,1.05),(w[0]+.050,w[1],.030,.0170,1.3)],k=.012);main_(s,(w[0]+.045,w[1],.030),(1,y*.05,-.07),(0,-y,0),(0,0,-1),.152,curl=.13,ep=1.04,larg=1.05,pouce=(.80,.60,.10),doigts=(.42,.49,.49,.43));PO[y]+=(a,c,w)
# ---------- tête : 0 = trou de l'oreille ; museau court et large, dessus presque droit
t=Tete(s,(1.122,0,.632),1.,.12,0,(0,0));X=lambda x:x if x<.06 else .06+(x-.06)*1.27;M=lambda P:[(X(p[0]),*p[1:]) for p in P]      # X : longueur du museau mesurée sur le crâne
t.el((.000,0,.021),(.064,.052,.046),k=.016);t.el((-.024,0,.004),(.042,.047,.040),k=.016);t.ch([(-.015,0,-.018,.040,1.05),(.022,0,-.030,.036,1.1),(.055,0,-.036,.026,1.2)],k=.02)
t.ch(M([(.034,0,.000,.038,1.10),(.060,0,-.0095,.0285,1.14),(.082,0,-.0195,.0240,1.22),(.099,0,-.0270,.0195,1.32),(.107,0,-.0310,.0150,1.40)]),k=.016)
t.ch([(.032,-.051,.014,.0070),(.050,-.040,.0245,.0094),(.0600,-.022,.0295,.0100),(.0622,0,.0285,.0088),(.0600,.022,.0295,.0100),(.050,.040,.0245,.0094),(.032,.051,.014,.0070)],k=.009,n=5)
for y in deux:
    t.ch([(.057,y*.029,-.012,.0105),(.040,y*.045,-.008,.0105),(.012,y*.053,-.004,.0075)],k=.012);t.ch(M([(.002,y*.042,-.022,.017),(.016,y*.040,-.054,.0165),(.048,y*.029,-.0645,.0140),(.084,y*.014,-.0640,.0115)]),k=.016);t.ch([(.038,y*.040,-.024,.016),(.024,y*.045,-.038,.018)],k=.014);t.el((.028,y*.034,-.044),(.030,.022,.022),k=.014)
    t.ch(M([(.070,y*.0205,-.0040,.0070),(.086,y*.0200,-.0130,.0070),(.098,y*.0165,-.0215,.0060)]),k=.010)      # arêtes du museau
oeil(s,t,.0515,.0240,.0092,.0098,cote=.22)
t.ch(M([(.0625,0,.014,.0068),(.0780,0,.0035,.0064),(.0940,0,-.0080,.0068),(.1040,0,-.0165,.0072)]),NU,k=.010);t.el((X(.1085),0,-.0215),(.0070,.0082,.0056),NU,k=.005)
for y in deux:t.el((X(.1070),y*.0068,-.0225),(.0062,.0050,.0050),NU,k=.004)
for y in deux:t.el((X(.1085)+.0047,y*.0050,-.0238),(.0048,.0028,.0032),NU,k=.0014,cut=True)
levre=lambda x:-.0440+.0050*np.clip((.111-x)/.050,0,1)                                          # hauteur de la fente de la bouche
LV=M([(.062,.0300),(.082,.0262),(.0985,.0195),(.1085,.0105),(.1110,0)]);lv=[(x,-w) for x,w in LV]+[(x,w) for x,w in LV[-2::-1]]
for dx,q,dz,r,k in((.0080,.93,.0090,.0100,.009),(.0100,.91,-.0095,.0098,.009),(.0034,.97,.0031,.0038,.003),(.0050,.96,-.0030,.0038,.003)):t.ch([(x-dx,w*q,levre(x)+dz,r) for x,w in lv],NU,k=k,n=5)
t.ch([(x+.0018,w*1.06,levre(x),.0027) for x,w in lv],NU,k=.0024,n=8,cut=True)
pavillon(s,t,-.008,.0520,.006,.0190,.0135)
# ---------- os (mêmes noms que l'ancien modèle pour la vitrine)
for q in(('bassin',(.54,0,.46),(.70,0,.435),'',.090),('torse',(.72,0,.43),(.97,0,.45),'bassin',.100),('cou',(1.00,0,.525),(1.080,0,.590),'torse',.066),('tete',(1.106,0,.612),(1.178,0,.620),'cou',.064)):s.os(*q)
for i,(a,b) in enumerate(((0,2),(2,4),(4,6),(6,8))):s.os(f'queue{i+1}',QU[a][:3],QU[b][:3],f'queue{i}' if i else 'bassin',.026)
for y,c in((1,'_G'),(-1,'_D')):
    a,b,w,h,g,z=PO[y];s.os('cuisse'+c,h,tuple(g),'bassin',.052);s.os('jambe'+c,tuple(g),(z[0],z[1],.05),'cuisse'+c,.030);s.os('pied'+c,(z[0],z[1],.034),(z[0]+.17,z[1]+y*.008,.014),'jambe'+c,.026);s.os('bras'+c,a,tuple(b),'torse',.036);s.os('avantbras'+c,tuple(b),w,'bras'+c,.026);s.os('main'+c,(w[0]+.006,w[1],.036),(w[0]+.13,w[1]+y*.006,.014),'avantbras'+c,.026)
GR,FA,SO,CL,PE,NO=A(.190,.126,.074),A(.400,.272,.158),A(.046,.031,.022),A(.540,.425,.310),A(.055,.044,.042),A(.009,.007,.007)
def zones(p):
    x,z,d=p.x,p.z,p.d;te=ss(1.065,1.095,x+.55*(z-.568));qu=np.maximum(ss(.505,.475,x)*ss(.42,.40,x)*(p.ay<.05),(x<.47)*(p.ay<.040)*(z>.03));dm=np.minimum.reduce([d['bras'],d['avantbras'],d['cuisse'],d['jambe']]);return te,qu,np.maximum(ss(.36,.29,z),ss(1.25,.95,dm)*.8)*(1-te)*(1-qu)
def sens(p):te,qu,mb=zones(p);x=p.x;return [((-1,0,-.45),0),((-.7,0,-.8),ss(.98,1.04,x)*(1-te)),((-.10,0,-1),mb),((-.7,0,.45),qu),((.05,0,-1),qu*ss(.35,.28,x)),((-.8,0,.25),te*ss(-.012,.010,p.lz)),((-.6,0,-.8),te*ss(.0,-.02,p.lz))]
def nue(p):te,qu,mb=zones(p);return np.clip(np.maximum.reduce([visage_nu(p,.036,.0400,.056,-.012)*te,ss(.35,.75,p.co+.35*(p.f2-.5)),ss(.018,.010,p.z)*(1-qu)]),0,1)
touffes(s,t,sens,lambda p:(1-nue(p))*(1-ss(.2,.5,p.on))*(.35+.65*ss(.08,.28,p.z))*(1-.55*zones(p)[0]),.0056,150,14)
def peau(V,N,mat):
    n_=len(V);p=reperes_p(s,t,V,N,mat);d=p.d;f1,f2,f3=p.f1,p.f2,p.f3;x,z=p.x,p.z;te,qu,mb=zones(p);ex=np.maximum(ss(1.5,1.0,d['main']),ss(1.5,1.0,d['pied']))*(z<.075)
    st=.50*meches_p(p,sens(p),150,14)+.50*meches_p(p,sens(p),280,16)
    fa=visage_nu(p,.036,.0400,.056,-.012)*te;nu=nue(p);on=ss(.45,.6,p.on)
    h=np.interp(x,(.47,.6,.8,.98,1.03),(.42,.345,.296,.300,.360));H_=np.interp(x,(.47,.6,.8,.98,1.03),(.500,.540,.548,.572,.580));hh=np.clip((z-h)/(H_-h),0,1)
    c=mel(np.broadcast_to(GR,(n_,3)),FA,ss(.62,.28,hh+.22*(f1-.5))*.62);c=mel(c,CL,ss(.30,.06,hh+.20*(f1-.5))*(1-mb)*(1-qu)*.88);c=mel(c,SO,ss(.70,1.0,hh+.25*(f1-.5))*ss(.075,.03,p.ay)*.62*(1-te)*(1-qu));c=mel(c,GR,mb*.7);c=mel(c,SO,mb*ss(.22,.07,z+.05*(f1-.5))*.60)
    c=mel(c,mel(np.broadcast_to(GR*.9,(n_,3)),SO,ss(.36,.20,z+.05*(f1-.5))*.6),qu);c=mel(c,SO*1.5,te*ss(.020,.046,p.lz+.012*(f1-.5))*.34);c=mel(c,CL,te*ss(.004,-.012,p.lz+.012*(f1-.5))*ss(-.045,-.015,p.lx)*.45)
    c=mel(c,c*1.5,ss(.52,.86,st)*.60);c=c*(.60+.80*st)[:,None]*(.86+.28*f2)[:,None]
    k=mel(np.broadcast_to(PE,(n_,3)),PE*1.9,ss(.4,.8,f1)*.35);ex_,ey,ez,er=t.ye;e=np.sqrt(((np.abs(p.ly)-ey)/1.45)**2+((p.lz-ez)/1.15)**2)/er;k=mel(k,A(.150,.118,.108),fa*np.exp(-(e/1.15)**4)*.40);k=mel(k,A(.170,.125,.115),fa*np.exp(-((p.lz+.044)/.013)**2)*ss(.060,.085,p.lx)*.45)
    li=np.exp(-((p.lz-levre(p.lx))/.0014)**2)*ss(.0335,.0315,np.abs(p.ly))*ss(.058,.062,p.lx)*te;k=mel(k,NO,li*.85);na=np.exp(-(((np.abs(p.ly)-.0050)/.0030)**2+((p.lz+.0238)/.0032)**2)**2)*(p.lx>.114)*te;k=mel(k,NO,na*.95)
    ro=np.hypot(np.abs(p.ly)-ey,p.lz-ez);ri=pli((ro+.0015*f2)/.0045,.20)*fa*ss(.0110,.0135,ro)*ss(.024,.017,ro)*(p.lz<ez+.003)*.8+pli((p.lz+.62*p.lx+.002*f1)/.0060,.18)*fa*ss(.070,.078,p.lx)*ss(.012,.018,np.abs(p.ly))*ss(-.034,-.028,p.lz)*.45+pli((x+.004*f1)/.0070,.16)*ex*nu*.35
    k=k*(.80+.26*f2+.22*f3)[:,None]*(1-.30*np.clip(ri,0,1))[:,None];k=mel(k,A(.200,.120,.105),ss(.53,.50,x)*(z>.36)*(z<.47)*.8);c=mel(c,k,nu);c=mel(c,A(.030,.024,.022),on);po=(1-nu)*(1-on)
    dep=po*(.0052*(st-.5)*(1-.45*te)+.0024*(f1-.5)+.0012)-.0008*ri*nu+.0003*(f3-.5)*nu;return c,dep.astype(np.float32),(.10*po+.14*nu)*(1-on),np.ones(n_)
finit(s,'parapapio',peau,.80,OUT,H>.0026,lambda c:(c[:,0]>1.085)&(c[:,2]>.55),tris=28000,rough=.76,ombre=.18,relief=.0008,grain=(190.,360.),iris=(.095,.042,.015),pupille=(1.,1.),teteuv=2.0,uvang=1.20)
