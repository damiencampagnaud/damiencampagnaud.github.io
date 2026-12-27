# Iguanodon bernissartensis, 11 m (limite haute de la fiche), sur quatre pattes. Silhouette, os et crâne mesurés sur « Iguanodon Skeletal » de Slate Weasel (Commons), comparés aux moulages de Londres et de Paris (Commons).
# Bec sans dents devant, dents cachées par les joues ; pouce en éperon côté intérieur, trois doigts réunis à sabots, cinquième doigt mobile ; trois orteils à sabots. Couleurs, joues et corne du bec : des choix.
import sys,os
OUTILS,OUT,H=sys.argv[-3],sys.argv[-2],float(sys.argv[-1]);sys.path[:0]=[os.path.dirname(os.path.abspath(__file__)),OUTILS]
from bipede import *
U=2.2;LO=Loupe((9.85,0,3.13),(10.12,0,3.29),1.6,9.15,9.65);s=Bete(-.05,12.25,.96,-.04,4.12,H,U);deux=(1,-1);CORNE=(0,0,1)
corps=[(.03,2.465,2.405,.022),(.30,2.49,2.39,.040),(.63,2.51,2.375,.060),(.99,2.535,2.365,.082),(1.46,2.57,2.345,.110),(2.22,2.64,2.295,.155),(3.0,2.78,2.215,.215),(3.61,2.915,2.13,.270),(4.23,3.02,2.05,.325),(4.54,3.055,1.93,.355),(4.84,3.085,1.76,.385),(5.15,3.13,1.56,.410),(5.46,3.19,1.38,.440),(5.95,3.27,1.25,.490),(6.38,3.325,1.21,.560),(7.0,3.31,1.25,.625),(7.6,3.245,1.34,.615),(8.05,3.10,1.46,.555),(8.35,2.97,1.58,.480),(8.55,2.92,1.76,.40)]
cou=[(8.35,2.30,.60),(8.55,2.40,.50),(8.69,2.48,.43),(8.845,2.55,.380),(9.0,2.60,.363),(9.15,2.685,.37),(9.31,2.785,.385),(9.46,2.90,.405),(9.61,3.03,.40),(9.77,3.107,.378),(9.92,3.14,.34)]
s.chain([tb(x,t,b,w) for x,t,b,w in corps],k=.10,n=6);cou_vrai(s,LO,cou,8.0,10.75,10.24,.10,.66)
q=[]
for x,z,r in cou[2:-1]:p,e=LO.inv((x,0,z));q.append((p[0],0,p[2],r*e))
Q=axe([(x,0,(t+b)/2,(t-b)/2) for x,t,b,w in corps[:-1]]+q,8)
for y in deux:
    s.chain([(8.2,y*.17,2.74,.15),(7.3,y*.22,3.00,.17),(6.3,y*.22,3.05,.17),(5.2,y*.17,2.86,.15),(4.0,y*.12,2.72,.11),(2.8,y*.08,2.58,.07)],k=.15)                      # muscles du dos et de la queue
    s.chain([(6.30,y*.43,2.62,.22),(5.92,y*.44,2.60,.26),(5.48,y*.34,2.50,.22)],k=.20);s.chain([(5.70,y*.30,2.10,.30),(4.95,y*.22,2.28,.25),(4.0,y*.14,2.38,.15)],k=.22)      # hanches, muscle de la queue
    s.chain([(7.45,y*.50,2.75,.12),(7.85,y*.50,2.35,.18),(8.12,y*.42,2.00,.22)],k=.17);s.ell((8.22,y*.19,1.80),(.24,.22,.26),k=.18)                                        # omoplate, poitrine
ARG,ARD=((5.98,.40,2.42),(6.44,.60,1.46),(6.52,.53,.52)),((5.98,-.40,2.42),(5.84,-.60,1.42),(5.36,-.53,.58))
AVG,AVD=((8.12,.42,1.95),(7.76,.55,1.12),(7.80,.49,.44)),((8.12,-.42,1.95),(7.92,-.55,1.12),(8.16,-.48,.44))
RP,RA=(.47,.45,.265,.230,.150,.155),(.27,.235,.160,.150,.112,.106)
for P,R in((ARG,RP),(ARD,RP),(AVG,RA),(AVD,RA)):s.membre(P,R)
def pied_(c,b,cap):                                              # cheville -> avant du pied : coussin sous le talon, trois gros orteils, sabots arrondis
    x,y,z=c;bx,by=b;sg=np.sign(y);s.chain([(x,y,z,.155),((x+bx)/2-.05,(y+by)/2,.33,.165),(bx-.06,by,.20,.185)],k=.05,n=4);s.ell((bx-.16,by,.10),(.23,.19,.11),k=.08)
    for a,L,r,e in((-27,.42,.100,-.10),(0,.50,.112,0),(27,.40,.098,.10)):
        a=cap+sg*math.radians(a);d=A(math.cos(a),math.sin(a));o=A(bx-.05-math.sin(cap)*e*sg,by+math.cos(cap)*e*sg);p=lambda v,h,q:(o[0]+d[0]*L*v,o[1]+d[1]*L*v,h,r*q)
        s.chain([p(.0,.165,1.18),p(.30,.135,1.10),p(.48,.125,1.0),p(.66,.112,1.06),p(.82,.095,.92)],k=.030,n=4);s.chain([p(.80,.082,.84),p(1.0,.060,.70),p(1.15,.042,.44)],CORNE,.012,4)
def main_(c,cap):                                                # main à demi tournée (dos vers l'avant et l'extérieur) : trois doigts séparés à sabots, éperon du pouce, cinquième doigt fin et articulé
    x,y,z=c;sg=np.sign(y);cap*=sg;f,w=A(math.cos(cap),math.sin(cap),0),A(-math.sin(cap),math.cos(cap),0)*sg;o=A(x,y,0);P=lambda a,b,h:tuple(o+f*a+w*b+A(0,0,h))
    s.chain([(x,y,z,.106),(*P(.01,0,.36),.098)],k=.04,n=3)
    for i,(b,L,r) in enumerate(((-1,1.0,1.04),(0,1.06,1.06),(1,.94,.92))):
        s.chain([(*P(.005,b*.050,.40),.066*r),(*P(.030,b*.076,.29),.058*r),(*P(.052,b*.094,.215),.062*r)],k=.028,n=4)                                               # os de la paume, serrés
        s.chain([(*P(.052,b*.094,.215),.060*r),(*P(.082*L,b*.110,.165),.046*r),(*P(.102*L,b*.121,.125),.051*r),(*P(.122*L,b*.130,.090),.045*r)],k=.010,n=4)           # doigt libre, une articulation
        s.chain([(*P(.114*L,b*.126,.100),.050*r),(*P(.148*L,b*.140,.062),.055*r),(*P(.182*L,b*.149,.044),.043*r),(*P(.200*L,b*.153,.036),.034*r)],CORNE,.006,4)          # sabot
    for b in(-.5,.5):s.chain([(*P(.040,b*.095,.250),.046),(*P(.072,b*.112,.180),.040),(*P(.100,b*.124,.130),.033)],k=.016,n=4)                                      # peau entre les doigts, jusqu'aux sabots
    s.ell(P(-.012,0,.270),(.060,.080,.110),k=.05)                                                                                                             # coussin de la paume
    s.chain([(*P(-.010,.070,.390),.050),(*P(-.018,.125,.335),.040),(*P(-.022,.160,.285),.034),(*P(-.024,.182,.250),.037),(*P(-.022,.208,.205),.027),(*P(-.018,.224,.175),.030),(*P(-.008,.240,.135),.020),(*P(.002,.248,.110),.013)],k=.012,n=4)
    s.chain([(*P(.0,-.060,.415),.078),(*P(.012,-.110,.418),.076)],k=.035,n=3);s.chain([(*P(.010,-.105,.418),.070),(*P(.020,-.200,.428),.058),(*P(.034,-.300,.450),.039),(*P(.048,-.380,.478),.019),(*P(.054,-.415,.492),.006)],CORNE,.008,5)      # éperon : gros cône, à peine courbé
pied_(ARG[2],(6.78,.51),.04);pied_(ARD[2],(5.60,-.51),-.04);main_(AVG[2],.72);main_(AVD[2],.72)
# ---------- tête longue et étroite, bec carré à l'avant
t=Tete(s,(10.12,0,3.29),1.165*1.6,.17,.30,(.03,-.12))
X=(.0,.10,.20,.30,.45,.58,.72,.85,.92,.965,.990);TO=(.318,.325,.304,.283,.262,.237,.206,.178,.156,.132,.092);WI=(.165,.178,.176,.160,.128,.110,.102,.106,.104,.094,.074);LI=(-.055,-.030,-.008,.0,.0,.0,-.006,-.022,-.042,-.056,-.064)
t.machoires(X,TO,WI,LI,[(-.02,-.075,-.235,.150),(.10,-.050,-.240,.158),(.22,-.030,-.222,.154),(.36,-.016,-.204,.138),(.52,-.016,-.188,.112),(.68,-.020,-.180,.096),(.82,-.036,-.180,.092),(.92,-.060,-.168,.082),(.950,-.070,-.150,.062)])
for y in deux:
    t.ch([(.05,y*.128,.13,.075),(.15,y*.146,.05,.080),(.27,y*.132,.0,.060)],k=.07);t.ch([(.24,y*.124,.035,.040),(.40,y*.112,.028,.038),(.56,y*.094,.022,.028)],k=.05)              # muscle de la mâchoire, joue
    t.ch([(.16,y*.112,.250,.030),(.27,y*.120,.246,.030),(.38,y*.117,.232,.029),(.47,y*.100,.216,.022)],k=.05)                                                             # arcade au-dessus de l'oeil
    t.el((.62,y*.128,.125),(.090,.011,.026),k=.05,cut=True);t.el((.050,y*.182,.15),(.016,.014,.030),k=.022,cut=True)
for y in deux:                                                   # étui de corne : bord net, plus large que le museau, qui coiffe le bec du bas
    t.ch([(.855,y*.098,-.006,.020,.8),(.915,y*.097,-.030,.022,.8),(.965,y*.082,-.046,.022),(.992,y*.045,-.054,.021),(.998,0,-.056,.021)],CORNE,.020)
    t.ch([(.850,y*.086,-.062,.017),(.910,y*.080,-.082,.018),(.945,y*.050,-.094,.017),(.955,0,-.098,.017)],CORNE,.018,bas=True)
t.ore=(.050,.170,.15,.024);t.oeil(.355,.150,.165,.044);t.dents(list(np.linspace(.70,.30,15)),list(np.linspace(.687,.29,15)),.040,.0125)
for y in deux:t.ch([(x,y*t.lw(x)*.86,t.lz(x)-.0125,.0185) for x in(.28,.36,.45,.54,.63,.72,.80)],k=.014,bas=True);t.ch([(x,y*t.lw(x)*.60,t.jt(x)+.004,.024) for x in(.26,.40,.55,.70)],GUEULE,.014,bas=True)      # joues fermées sur les côtés
from sauropode import naseaux
naseaux(t,.820,.105,.019)
s.chain([(*t.w(.34,0,-.135),.085*t.L,1.3),(*t.w(.12,0,-.13),.115*t.L,1.15),(*t.w(-.02,0,-.12),.13*t.L,1.0)],k=.09*t.L)
# ---------- os
for n in(('bassin',(5.98,0,2.45),(6.60,0,2.40),'',.75),('torse',(6.60,0,2.40),(8.15,0,2.25),'bassin',.72),('queue1',(5.40,0,2.55),(4.25,0,2.55),'bassin',.46),('queue2',(4.25,0,2.55),(3.0,0,2.50),'queue1',.32),('queue3',(3.0,0,2.50),(1.6,0,2.455),'queue2',.22),('queue4',(1.6,0,2.455),(.05,0,2.435),'queue3',.13)):s.os(*n)
iv=lambda x,z:tuple(LO.inv((x,0,z))[0]);s.os('cou1',iv(8.50,2.38),iv(9.10,2.66),'torse',.42);s.os('cou2',iv(9.10,2.66),iv(9.70,3.08),'cou1',.38);s.os('tete',tuple(t.w(.04,0,.10)),tuple(t.w(.95,0,.06)),'cou2',.215)
s.os('machoire',tuple(t.w(.03,0,-.12)),tuple(t.w(.92,0,-.11,True)),'tete',.140);s.os('mandibule',tuple(t.w(.14,.12,-.085,True)),tuple(t.w(.85,.07,-.08,True)),'machoire',.155,True);s.os('joue',tuple(t.w(.12,.12,.05)),tuple(t.w(.92,.07,.03)),'tete',.140,True)
for g,P,b in(('_G',ARG,(6.78,.51)),('_D',ARD,(5.60,-.51))):s.os('cuisse'+g,*P[:2],'bassin',.44);s.os('jambe'+g,*P[1:],'cuisse'+g,.25);s.os('pied'+g,P[2],(*b,.14),'jambe'+g,.17);s.os('orteils'+g,(b[0]+.04,b[1],.10),(b[0]+.52,b[1],.06),'pied'+g,.17)
for g,P in(('_G',AVG),('_D',AVD)):s.os('epaule'+g,*P[:2],'torse',.28);s.os('avantbras'+g,*P[1:],'epaule'+g,.17);s.os('main'+g,P[2],(P[2][0]+.10,P[2][1],.06),'avantbras'+g,.17);s.os('eperon'+g,(P[2][0]+.07,P[2][1]*.84,.42),(P[2][0]+.31,P[2][1]*.37,.49),'main'+g,.15);s.os('doigt'+g,(P[2][0]-.09,P[2][1]*1.17,.34),(P[2][0]-.17,P[2][1]*1.38,.12),'main'+g,.13)      # l'éperon et le cinquième doigt ont leur os : sinon leur pointe suit le torse ou le pied
C=((.165,.140,.066),(.026,.034,.024),(.014,.016,.012),(.215,.125,.048),(.520,.440,.270));base=peau(s,t,Q,C,dict(c0=.80,c1=.56,ecaille=.013,cou=.060,museau=.35,bande=.60))
def peau_(V,N,mat):
    co=np.clip(mat[:,2],0,1);gu=mat[:,0];c,dep,e,f=base(V,N,np.stack([gu,0*gu,0*gu],1));lx,ly,lz=t.loc(V);f2=fbm(V*26,3,62);te=ss(.0,.1,lx)*ss(-.6,-.4,lz)
    f3=fbm(V*A(60,60,9),3,64);sabot=ss(.30,.24,V[:,2])[:,None];q=mel(np.broadcast_to(A(.250,.200,.135),(len(V),3)),A(.040,.034,.028),np.clip(.9*f3-.1+1.1*ss(.33,.18,np.abs(V[:,1])),0,1))      # éperon : clair à la base, sombre au bout
    q=q*(1-sabot)+A(.062,.050,.038)*(.55+.9*f3)[:,None]*sabot;dep=dep*(1-.8*co)+co*.004*(f2-.5);c=c*(1-co[:,None])+q*co[:,None]
    bec=ss(.835,.865,lx+.03*(f2-.5)+.25*np.maximum(-lz-.02,0))*(1-gu);str_=.5+.5*np.sin(ly*260+3*f2);c=mel(c,A(.070,.056,.040)*(.65+.5*f2+.15*str_)[:,None],bec*.94);dep=dep*(1-.85*bec)+bec*.0035*(str_-.5)*U
    return c,dep,e*(1-.85*co)*(1-.9*bec),f
finit(s,'iguanodon',peau_,5.6,OUT,H>.0190,lambda c:(c[:,0]>9.70)|((c[:,0]>7.3)&(c[:,2]<.62)),tris=33000,rough=.70,relief=.0026,grain=(85.,150.),iris=(.36,.20,.06),pupille=(.95,.95),teteuv=2.0,cb=A(-.06,0,0),post=LO)
