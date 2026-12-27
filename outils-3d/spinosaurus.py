# Spinosaurus aegyptiacus, 14 m, sur deux pattes courtes. Silhouette, voile, queue et os mesurés sur le squelette numérique de Sereno et al. 2022 (eLife, CC BY 4.0) ; crâne : Hendrickx et al. 2016 (PLOS ONE ; Commons, CC BY-SA 3.0). Tissus mous : comparés à la reconstitution de PaleoGeek (Commons).
# Museau étroit à bout évasé, dents coniques, narines petites et reculées, petite crête ; queue haute et plate ; quatre orteils au sol. Port du cou, peau sur la voile, lèvres et couleurs : des choix.
import sys,os
OUTILS,OUT,H=sys.argv[-3],sys.argv[-2],float(sys.argv[-1]);sys.path[:0]=[os.path.dirname(os.path.abspath(__file__)),OUTILS]
from bipede import *
from sauropode import naseaux
U=2.1;LO=Loupe((12.15,0,3.12),(12.38,0,3.12),1.6,11.55,12.0);s=Bete(-.06,15.04,.92,-.04,4.88,H,U);deux=(1,-1);VOILE=(0,1,0)
corps=[(.9,2.10,1.90,.045),(1.8,2.17,1.80,.080),(2.8,2.24,1.73,.120),(4.0,2.30,1.68,.175),(5.2,2.37,1.61,.245),(6.1,2.44,1.52,.310),(6.7,2.51,1.41,.365),(7.2,2.57,1.31,.415),(7.7,2.62,1.24,.465),(8.4,2.69,1.25,.520),(9.1,2.77,1.31,.545),(9.7,2.85,1.41,.530),(10.1,2.88,1.54,.495),(10.4,2.88,1.72,.445),(10.65,2.87,1.95,.38)]
rame=[(.03,1.97,1.86,.030),(.20,2.20,1.81,.034),(.55,2.41,1.77,.038),(1.13,2.54,1.71,.041),(2.2,2.58,1.63,.043),(3.4,2.58,1.56,.044),(4.5,2.62,1.54,.050),(5.6,2.64,1.52,.055),(6.4,2.70,1.55,.055)]      # queue haute et plate, portée par de longues épines
cou=[(10.2,2.30,.63),(10.45,2.42,.55),(10.75,2.56,.475),(11.05,2.72,.420),(11.35,2.89,.390),(11.65,3.03,.350),(11.95,3.11,.310),(12.2,3.12,.255)]
s.chain([tb(x,t,b,w) for x,t,b,w in corps],k=.10,n=6);s.chain([tb(x,t,b,w) for x,t,b,w in rame],VOILE,.10,5);cou_vrai(s,LO,cou,9.8,13.1,12.50,.10,.64)
q=[]
for x,z,r in cou[2:-1]:p,e=LO.inv((x,0,z));q.append((p[0],0,p[2],r*e))
Q=axe([(x,0,(t+b)/2,(t-b)/2) for x,t,b,w in rame[:-1]+corps[6:-1]]+q,8)
for y in deux:
    s.chain([(10.2,y*.14,2.72,.13),(9.2,y*.18,2.62,.15),(8.2,y*.18,2.54,.15),(7.0,y*.15,2.42,.14),(5.4,y*.11,2.26,.11),(3.8,y*.07,2.16,.075)],k=.14)                     # muscles du dos et de la queue
    s.chain([(7.85,y*.30,2.30,.19),(7.42,y*.32,2.30,.22),(6.95,y*.26,2.20,.18)],k=.16);s.chain([(7.2,y*.24,1.85,.25),(6.3,y*.18,1.90,.20),(5.1,y*.12,1.95,.13)],k=.18)       # hanches, muscle de la queue
    s.chain([(9.75,y*.40,2.55,.10),(10.2,y*.42,2.35,.16),(10.50,y*.35,2.06,.19)],k=.15);s.ell((10.62,y*.17,1.90),(.24,.18,.18),k=.15)                                 # omoplate, poitrine
# ---------- voile : bord mesuré sur les épines du dos
VX=(6.30,6.60,6.79,6.96,7.13,7.41,7.63,8.09,8.60,9.00,9.33,9.61,9.84,10.03,10.20,10.30,10.42,10.6);VZ=(2.50,2.68,2.90,3.48,4.14,4.60,4.70,4.75,4.76,4.72,4.64,4.50,4.29,3.98,3.66,3.36,3.02,2.80)
BX,BZ=(6.3,7.4,8.4,9.4,10.6),(2.40,2.50,2.58,2.70,2.75);epine=lambda x,z:x+.16*(z-2.7)*ss(9.6,7.2,x)
def voile(P):                                                    # -> hauteur relative, bord, demi-épaisseur, relief des épines
    x,z=P[:,0],P[:,2];b=np.interp(x,BX,BZ);p=epine(x,z);co=np.cos(2*np.pi*p/.31);hz=np.interp(x,VX,VZ)-.030*(.5-.5*co)*ss(6.8,7.2,x)*ss(10.4,10.1,x);v=np.clip((z-b)/np.maximum(hz-b,.05),0,1.2);ep=.030+.105*np.exp(-np.maximum(z-b,0)/.34)+.016*np.clip(co,-.3,1)*(1-.5*v);return v,z-hz,ep,co
I=[slice(*np.searchsorted(s.ax[i],q)) for i,q in enumerate(((6.25,10.7),(-.34,.34),(2.2,4.87)))];G=np.meshgrid(*[s.ax[i][I[i]] for i in range(3)],indexing='ij');P=np.stack([e.ravel() for e in G],1).astype(np.float32)
v,bo,ep,_=voile(P);e_=np.minimum(ep,np.sqrt(np.clip(-bo,0,None)*.10)+.012);d=np.maximum(np.abs(P[:,1])-e_,bo*.62);s.mix(tuple(I),d.reshape(G[0].shape).astype(np.float32),.13,VOILE)
# ---------- pattes : courtes, quatre orteils longs à griffes plates
RJ=(.41,.40,.240,.215,.135,.122);DO=((-58,.30,.044,.105),(-22,.46,.056,.125),(2,.54,.060,.125),(26,.45,.054,.110))
JG=((7.45,.28,2.10),(7.90,.44,1.36),(8.02,.43,.55),(8.20,.42,.120));JD=((7.45,-.28,2.10),(7.44,-.44,1.33),(6.94,-.43,.57),(7.10,-.42,.120))
patte(s,*JG,RJ,.118,.05,DO,'_G');patte(s,*JD,RJ,.118,-.05,DO,'_D')
s.u=1.35;RB=(.215,.200,.135,.130,.096,.084)
BG=((10.52,.34,2.00),(10.20,.47,1.62),(10.46,.45,1.34));BD=((10.52,-.34,2.00),(10.26,-.47,1.60),(10.58,-.44,1.38))
DM=((.066,.42,.250,.054,.240),(.004,.04,.400,.046,.190),(-.058,-.26,.360,.040,.160))
s.membre(BG,RB);s.membre(BD,RB);main(s,BG[2],(.45,-.89),.20,.100,DM,'_G');main(s,BD[2],(.62,-.78),.20,.100,DM,'_D');s.u=U
# ---------- crâne : long museau de crocodile, encoche derrière le bout, crête devant les yeux
t=Tete(s,(12.38,0,3.12),1.62*1.6,.20,.30,(.02,-.095))
X=(.0,.10,.20,.30,.42,.55,.68,.76,.82,.875,.92,.96,.985);TO=(.195,.212,.205,.188,.158,.134,.118,.112,.108,.108,.108,.098,.066);WI=(.142,.150,.138,.112,.086,.070,.060,.057,.050,.047,.056,.060,.046);LI=(-.078,-.052,-.026,-.008,.0,.0,-.008,-.004,.018,.030,.018,.0,-.004)
t.machoires(X,TO,WI,LI,[(-.02,-.095,-.225,.130),(.08,-.072,-.232,.138),(.20,-.046,-.214,.126),(.34,-.024,-.176,.098),(.48,-.018,-.140,.072),(.62,-.024,-.118,.058),(.74,-.022,-.105,.050),(.84,.004,-.100,.046),(.91,.0,-.098,.052),(.948,-.018,-.090,.046)])
for y in deux:
    t.ch([(.05,y*.108,.08,.058),(.13,y*.118,.0,.062),(.24,y*.102,-.008,.044)],k=.06);t.ch([(.08,y*.095,.182,.026),(.17,y*.104,.190,.026),(.26,y*.092,.182,.024),(.33,y*.072,.168,.018)],k=.035)      # joue, arcade
    t.el((.335,y*.108,.095),(.070,.012,.030),k=.04,cut=True);t.el((.035,y*.150,.085),(.012,.012,.024),k=.018,cut=True)
t.ch([(.44,0,.150,.024,.8),(.385,0,.188,.024,.55),(.335,0,.208,.024,.5),(.285,0,.206,.024,.55),(.23,0,.194,.022,.8)],k=.022)                                               # crête
t.ore=(.035,.140,.085,.020);t.oeil(.180,.124,.150,.0275);naseaux(t,.530,.092,.0095)
R0=np.random.default_rng(5)
for g in deux:                                                   # dents coniques, celles du bas entre celles du haut
    for x,l in((.978,.040),(.955,.052),(.930,.048),(.902,.026),(.795,.034),(.768,.050),(.738,.058),(.706,.048),(.672,.040),(.636,.036),(.598,.034),(.558,.030),(.516,.027),(.472,.023),(.428,.019)):s.dents.append(('tete',t.w(x,g*t.lw(x)*(.70 if x>.97 else .84),t.lz(x)+.010),t.R@A(-.06,g*.10,-1),(l+.010)*t.L*(.94+.12*R0.random()),(.0052+.09*l)*t.L))
    for x,l in((.922,.034),(.888,.046),(.860,.044),(.832,.034),(.782,.022),(.753,.022),(.722,.024),(.689,.024),(.654,.023),(.617,.022),(.578,.020),(.537,.018),(.494,.016)):s.dents.append(('machoire',t.w(x,g*t.jw(x)*.84,t.jt(x)-.004,True),t.R@A(*(lambda a,b:(b[0]-a[0]-.03,g*.08,b[1]-a[1]))(t.j(x,0),t.j(x,1))),(l+.006)*t.L*(.94+.12*R0.random()),(.0050+.09*l)*t.L))
s.chain([(*t.w(.30,0,-.120),.070*t.L,1.3),(*t.w(.10,0,-.12),.100*t.L,1.15),(*t.w(-.04,0,-.10),.118*t.L,1.0)],k=.08*t.L)                                              # gorge
for n in(('bassin',(7.45,0,2.10),(8.10,0,2.02),'',.60),('torse',(8.10,0,2.02),(10.45,0,2.25),'bassin',.62),('queue1',(6.95,0,2.05),(5.5,0,2.06),'bassin',.42),('queue2',(5.5,0,2.06),(3.9,0,2.06),'queue1',.38),('queue3',(3.9,0,2.06),(2.1,0,2.08),'queue2',.36),('queue4',(2.1,0,2.08),(.03,0,1.95),'queue3',.34)):s.os(*n)
iv=lambda x,z:tuple(LO.inv((x,0,z))[0]);s.os('cou1',iv(10.62,2.52),iv(11.28,2.86),'torse',.48);s.os('cou2',iv(11.28,2.86),iv(11.98,3.15),'cou1',.42);s.os('tete',tuple(t.w(.05,0,.06)),tuple(t.w(.95,0,.05)),'cou2',.200)
s.os('machoire',tuple(t.w(.03,0,-.11)),tuple(t.w(.92,0,-.05,True)),'tete',.125);s.os('mandibule',tuple(t.w(.12,.10,-.080,True)),tuple(t.w(.85,.04,-.045,True)),'machoire',.140,True);s.os('joue',tuple(t.w(.10,.10,.035)),tuple(t.w(.92,.04,.05)),'tete',.125,True)
for g,(a,b,c,d) in(('_G',JG),('_D',JD)):s.os('cuisse'+g,a,b,'bassin',.36);s.os('jambe'+g,b,c,'cuisse'+g,.20);s.os('pied'+g,c,d,'jambe'+g,.13);s.os('orteils'+g,(d[0]+.04,d[1],.08),(d[0]+.50,d[1],.05),'pied'+g,.14)
for g,(a,b,c),f in(('_G',BG,(.45,-.89)),('_D',BD,(.62,-.78))):s.os('bras'+g,a,b,'torse',.19);s.os('avantbras'+g,b,c,'bras'+g,.12);s.os('main'+g,c,(c[0]+f[0]*.50,c[1],c[2]+f[1]*.50),'avantbras'+g,.14)
C=((.175,.112,.058),(.028,.030,.032),(.015,.015,.016),(.255,.110,.040),(.500,.410,.280));base=peau(s,t,Q,C,dict(c0=.80,c1=.52,ecaille=.0125,cou=.058,museau=.10,bande=.55))
def peau_(V,N,mat):
    gu,vo,_=mat.T;vo=np.clip(vo,0,1);c,dep,e,f=base(V,N,np.stack([gu,0*gu,0*gu],1));W_=LO(V);x,y,z=W_.T;f1,f2,f3=fbm(W_*3.4,3,61),fbm(W_*17,3,62),fbm(W_*1.3,3,63);v,bo,ep,co=voile(W_)
    a=vo*(x>6.35)*ss(-.02,.14,v);k=mel(np.broadcast_to(A(.060,.040,.030),(len(V),3)),A(.420,.135,.035),ss(.10,.42,v+.22*(f1-.5)));k=mel(k,A(.640,.360,.110),ss(.52,.80,v+.30*(f1-.5))*ss(1.02,.86,v)*.75)
    p=epine(x,z);ba=ss(.60,.80,.5+.5*np.cos(2*np.pi*(p+.13*(f1-.5))/.93)+.5*(f2-.5))*ss(.02,.22,v);k=mel(k,A(.024,.020,.019),ba*.88);k=mel(k,A(.020,.018,.018),ss(.90,1.0,v+.06*(f2-.5))*.80)      # barres sombres le long des épines, bord foncé
    k=k*(.66+.66*f2)[:,None]*(.90+.10*co)[:,None];dep=dep*(1-.7*a)+a*(.006*(f2-.5)-.004*pli((z+.03*f1)/.085,.10)*ss(.0,.3,v));c=c*(1-a[:,None])+k*a[:,None]
    q=vo*(x<6.35);ec=np.abs(z-2.07);c=mel(c,A(.300,.105,.035)*(.7+.6*f2)[:,None],q*ss(.26,.46,ec)*(z>2.07)*.60);c=mel(c,A(.018,.017,.018),q*ss(.40,.52,ec+.10*(f1-.5))*.65)                    # rame bordée de sombre
    lx,ly,lz=t.loc(V);cr=np.exp(-(np.hypot((lx-.32)/2.1,lz-.215)/.038)**4)*(np.abs(ly)<.05)*(1-gu)*(lx>.15);c=mel(c,A(.430,.120,.030)*(.7+.6*f2)[:,None],cr*.85)
    return c,dep,e*(1-.55*a),np.clip(f+.8*a,0,1)
finit(s,'spinosaurus',peau_,7.0,OUT,H>.0215,lambda c:c[:,0]>11.95,tris=32000,rough=.66,relief=.0024,grain=(85.,150.),iris=(.60,.36,.05),pupille=(.70,1.10),teteuv=2.0,cb=A(-.05,0,0),post=LO)
