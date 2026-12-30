# Tyrannosaurus rex, 12,5 m. Silhouette de profil et de dessus, posture : squelette du spécimen « Sue » par S. A. Hartman (Commons, CC BY 4.0), queue tenue plus droite ; crâne : même dessin, photos de face de S. R. Anselmo (Commons, CC BY-SA 3.0) et G. Ries (CC BY-SA 2.0).
# Crâne haut, joues très larges, yeux tournés vers l'avant, museau large, bosses au-dessus de l'oeil, nez rugueux, grosses dents en cône ; nuque très musclée ; bras courts à deux doigts. Lèvres, peau sans plumes, couleurs et tissus mous : des choix.
import sys,os
OUTILS,OUT,H=sys.argv[-3],sys.argv[-2],float(sys.argv[-1]);sys.path[:0]=[os.path.dirname(os.path.abspath(__file__)),OUTILS]
from bipede import *
U=2.4;LO=Loupe((10.66,0,2.92),(10.90,0,3.04),1.6,10.05,10.60);s=Bete(-.06,13.52,1.04,-.04,4.62,H,U);deux=(1,-1)
corps=[(.0,2.50,2.45,.024),(.54,2.65,2.50,.060),(1.04,2.78,2.54,.090),(1.55,2.87,2.55,.118),(2.05,2.94,2.53,.148),(2.56,2.98,2.50,.185),(3.06,3.00,2.45,.228),(3.57,3.02,2.39,.272),(4.07,3.03,2.30,.318),(4.58,3.07,2.22,.358),(5.08,3.15,2.17,.392),(5.59,3.27,2.11,.425),(6.09,3.39,1.94,.470),(6.60,3.50,1.70,.550),(7.10,3.57,1.52,.630),(7.60,3.56,1.45,.710),(8.10,3.52,1.49,.790),(8.60,3.46,1.57,.800),(9.05,3.37,1.70,.700),(9.38,3.28,1.86,.560)]
cou=[(9.25,2.57,.74),(9.50,2.65,.655),(9.73,2.79,.575),(9.93,2.90,.505),(10.13,2.995,.477),(10.33,3.05,.474),(10.50,3.075,.478),(10.68,3.085,.462),(10.92,3.04,.38)]
s.chain([tb(x,t,b,w) for x,t,b,w in corps],k=.13,n=6);cou_vrai(s,LO,[(p[0],p[2],p[3]) for p in cat([(x,0,z,r) for x,z,r in cou],8)],9.2,11.7,11.02,.11,.88)
q=[]
for x,z,r in cou[1:-1]:p,e=LO.inv((x,0,z));q.append((p[0],0,p[2],r*e))
Q=axe([(x,0,(t+b)/2,(t-b)/2) for x,t,b,w in corps[:-1]]+q,8)
for y in deux:
    s.chain([(9.4,y*.18,2.98,.20),(8.5,y*.22,3.20,.21),(7.3,y*.23,3.32,.21),(6.0,y*.19,3.16,.18),(4.6,y*.14,2.88,.14),(3.1,y*.09,2.84,.09)],k=.15)                     # muscles du dos et de la queue
    s.chain([(7.70,y*.36,3.06,.33),(7.12,y*.39,3.06,.37),(6.52,y*.31,2.98,.28)],k=.22);s.chain([(6.8,y*.32,2.55,.36),(5.8,y*.27,2.58,.29),(4.5,y*.19,2.62,.17)],k=.24)      # bassin, muscle de la queue
    s.chain([(8.75,y*.56,2.90,.14),(9.25,y*.52,2.52,.21),(9.52,y*.40,2.20,.21)],k=.18);s.ell((9.46,y*.22,2.06),(.30,.24,.21),k=.18)                                       # omoplate, poitrine
RJ=(.66,.62,.355,.325,.205,.172);DO=((-24,.58,.098,.185),(-1,.70,.106,.195),(23,.58,.092,.170))
JG=((7.10,.38,2.84),(7.80,.60,1.80),(7.42,.58,.80),(7.72,.56,.190));JD=((7.10,-.38,2.84),(7.10,-.61,1.58),(6.24,-.58,.88),(6.40,-.56,.190))      # patte gauche devant : dans la vitrine, on voit bien les deux
patte(s,*JG,RJ,.160,.08,DO,'_G',(.20,.046,.105));patte(s,*JD,RJ,.160,-.06,DO,'_D',(.20,.046,.105))
s.u=1.1;RB=(.175,.140,.088,.084,.066,.056)
BG=((9.50,.44,2.18),(9.26,.57,1.93),(9.44,.555,1.72));BD=((9.50,-.44,2.18),(9.29,-.57,1.91),(9.50,-.555,1.73))
DM=((.030,.26,.205,.042,.115),(-.026,-.16,.245,.044,.120))                                             # deux doigts
s.membre(BG,RB);s.membre(BD,RB);main(s,BG[2],(.46,-.89),.130,.076,DM,'_G');main(s,BD[2],(.62,-.78),.130,.076,DM,'_D');s.u=U
# ---------- crâne : haut, large à l'arrière, museau arrondi
t=Tete(s,(10.90,0,3.04),1.50*1.6,.29,.30,(.03,-.115))
X=(.0,.10,.20,.30,.42,.55,.68,.80,.88,.94,.985);TO=(.420,.436,.430,.402,.352,.310,.284,.254,.222,.182,.120);WI=(.258,.284,.284,.262,.204,.160,.142,.134,.122,.103,.070);LI=(-.075,-.052,-.024,-.004,-.004,-.020,-.027,-.018,-.006,.002,.008)
t.machoires(X,TO,WI,LI,[(-.02,-.085,-.268,.214),(.10,-.056,-.268,.250),(.22,-.036,-.246,.232),(.36,-.022,-.234,.186),(.52,-.034,-.212,.146),(.68,-.042,-.200,.130),(.82,-.034,-.190,.116),(.91,-.022,-.170,.092),(.950,-.024,-.138,.066)])
for y in deux:
    t.ch([(.04,y*.214,.14,.090),(.12,y*.236,.03,.092),(.25,y*.206,.010,.060)],k=.07);t.ch([(.05,y*.175,.310,.050),(.15,y*.196,.345,.046),(.25,y*.184,.358,.040)],k=.05)       # joue saillante, arcade
    t.ch([(.385,y*.126,.332,.028,.9),(.340,y*.160,.348,.034,.9)],k=.026);t.ch([(.235,y*.204,.348,.038,.9),(.190,y*.222,.325,.038,.9),(.160,y*.232,.290,.028,.9)],k=.030)    # bosses devant et derrière l'oeil
    t.ch([(.42,y*.050,.332,.024),(.52,y*.044,.300,.022),(.62,y*.042,.272,.024),(.72,y*.040,.244,.022),(.82,y*.036,.212,.018)],k=.024)                                          # nez rugueux
    t.el((.490,y*.196,.165),(.130,.030,.080),k=.085,cut=True)                                                                                                                 # grande fenêtre devant l'oeil
    t.ch([(.868,y*.108,.150,.018),(.898,y*.098,.142,.028),(.926,y*.084,.122,.019)],k=.012,cut=True);t.el((.030,y*.278,.15),(.014,.016,.032),k=.020,cut=True)                   # narine, oreille
for y in deux:t.ch([(x,y*t.lw(x)*.87,t.lz(x)+.0005,.0190) for x in(.28,.34,.40,.46,.52,.58)],k=.012,bas=True)      # lèvre du bas, remontée au coin de la gueule
t.nar=(.898,.090,.142,.023);t.ore=(.030,.266,.15,.024);t.oeil(.278,.232,.282,.0315)
t.dents([.972,.955,.936,.914],[],.046,.0180);t.dents(list(np.linspace(.882,.42,12)),[],.084,.0245);t.dents([],list(np.linspace(.915,.44,13)),.074,.0230)
s.chain([(*t.w(.30,0,-.150),.092*t.L,1.6),(*t.w(.08,0,-.13),.150*t.L,1.35),(*t.w(-.06,0,-.10),.175*t.L,1.05)],k=.08*t.L)                                                 # gorge
for n in(('bassin',(6.75,0,2.80),(7.75,0,2.65),'',.72),('torse',(7.75,0,2.65),(9.45,0,2.60),'bassin',.74),('queue1',(6.25,0,2.74),(4.9,0,2.66),'bassin',.50),('queue2',(4.9,0,2.66),(3.4,0,2.71),'queue1',.36),('queue3',(3.4,0,2.71),(1.8,0,2.73),'queue2',.24),('queue4',(1.8,0,2.73),(.03,0,2.48),'queue3',.16)):s.os(*n)
iv=lambda x,z:tuple(LO.inv((x,0,z))[0]);s.os('cou1',iv(9.55,2.68),iv(10.05,3.00),'torse',.50);s.os('cou2',iv(10.05,3.00),iv(10.60,3.04),'cou1',.46);s.os('tete',tuple(t.w(.06,0,.13)),tuple(t.w(.95,0,.09)),'cou2',.250)
s.os('machoire',tuple(t.w(.05,0,-.15)),tuple(t.w(.92,0,-.08,True)),'tete',.150);s.os('mandibule',tuple(t.w(.13,.21,-.12,True)),tuple(t.w(.85,.085,-.07,True)),'machoire',.160,True);s.os('joue',tuple(t.w(.11,.225,.055)),tuple(t.w(.92,.085,.06)),'tete',.145,True)
for g,(a,b,c,d) in(('_G',JG),('_D',JD)):s.os('cuisse'+g,a,b,'bassin',.58);s.os('jambe'+g,b,c,'cuisse'+g,.32);s.os('pied'+g,c,d,'jambe'+g,.205);s.os('orteils'+g,(d[0]+.06,d[1],.11),(d[0]+.68,d[1],.075),'pied'+g,.205)
for g,(a,b,c),f in(('_G',BG,(.46,-.89)),('_D',BD,(.62,-.78))):s.os('bras'+g,a,b,'torse',.16);s.os('avantbras'+g,b,c,'bras'+g,.100);s.os('main'+g,c,(c[0]+f[0]*.34,c[1],c[2]+f[1]*.34),'avantbras'+g,.110)
C=((.270,.165,.082),(.085,.052,.032),(.026,.018,.013),(.400,.170,.060),(.620,.500,.330));base=peau(s,t,Q,C,dict(c0=.79,c1=.54,ecaille=.0125,cou=.060,museau=.18,bande=.40,bfin=.92,plis=1.6))
def peau_(V,N,mat):
    c,dep,e,f=base(V,N,mat);lx,ly,lz=t.loc(V);pe=1-mat[:,0];f1=fbm(V*9,3,72);f2=fbm(V*22,3,73);haut=np.interp(lx,t.X,t.TO)
    cr=pe*ss(.22,.30,lx)*ss(.93,.84,lx)*ss(.070,.030,haut-lz)*(lz>.08);dep=dep+.016*(f2-.45)*cr-.007*pli((lx+.05*f1)/.052,.18)*cr*ss(.085,.05,np.abs(ly))      # dessus du nez rugueux
    c=mel(c,A(.200,.060,.034)*(.6+.8*f2)[:,None],cr*.62);k=np.hypot(lx-.205,(lz-.335)*.9);c=mel(c,A(.300,.085,.042),pe*ss(.085,.030,k)*.70)                     # nez et bosses de l'oeil un peu rouges
    pl=pe*ss(.36,.46,lx)*ss(.93,.85,lx)*ss(.02,.05,lz)*ss(.18,.11,lz);dep=dep-.006*pli((lx+.35*lz+.05*f1)/.062,.12)*pl                                           # grandes plaques plates sur le museau
    return c,dep,e,f
finit(s,'trex',peau_,6.2,OUT,H>.0205,lambda c:c[:,0]>10.45,tris=33000,rough=.70,relief=.0036,grain=(85.,150.),iris=(.52,.30,.05),pupille=(.95,.95),teteuv=2.0,cb=A(-.10,0,0),post=LO)
