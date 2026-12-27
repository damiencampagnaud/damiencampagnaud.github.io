# Alamosaurus sanjuanensis, environ 26 m le long du corps, 11 m de haut. Corps, cou et queue mesurés sur le squelette composite de titanosaure nord-américain dessiné par G. S. Paul (Commons, CC BY 3.0 us) : cou très haut et musclé, dos qui monte vers les épaules, queue fine au bout. Cou baissé d'une dizaine de degrés par rapport au dessin (port supposé).
# Tête inconnue : dessinée d'après deux parents, Nemegtosaurus et Tapuiasaurus (crânes d'E. Martín Hechenleitner, Commons, CC BY 4.0). Mains en colonne sans griffe, comme chez les titanosaures. Supposés : couleurs, tête, port du cou, nombre, taille et place des plaques osseuses de la peau (leur existence est établie : Carrano et D'Emic, 2015).
import sys,os
OUTILS,OUT,H=sys.argv[-3],sys.argv[-2],float(sys.argv[-1]);sys.path[:0]=[os.path.dirname(os.path.abspath(__file__)),OUTILS]
from sauropode import *
U=3.0;LO=Loupe((22.50,0,10.50),(23.40,0,10.95),3.,20.9,22.5);s=Bete(-.10,25.85,1.85,-.05,12.45,H,U);deux=(1,-1)
corps=[(.0,2.27,2.20,.034),(.45,2.96,2.85,.056),(1.0,3.30,3.15,.072),(1.8,3.49,3.29,.095),(3.16,3.49,3.23,.125),(4.06,3.46,3.13,.155),(5.2,3.41,3.02,.195),(6.1,3.41,2.94,.24),(7.13,3.47,2.89,.31),(7.95,3.63,2.87,.39),(9.17,3.96,2.88,.55),(10.3,4.42,2.80,.76),(11.0,4.78,2.62,.98),(11.67,5.10,2.42,1.22),(12.36,5.38,2.22,1.42),(12.95,5.55,2.12,1.52),(13.6,5.65,2.10,1.57),(14.25,5.76,2.20,1.55),(15.0,5.93,2.46,1.45),(15.6,6.12,2.84,1.30),(16.05,6.20,3.20,1.12),(16.40,6.08,3.55,.94)]
cou=[(16.20,5.25,1.08,.80),(16.96,6.00,.82,.84),(18.10,6.68,.70,.80),(19.07,7.40,.62,.78),(19.84,8.17,.545,.78),(20.50,8.96,.475,.78),(21.00,9.68,.42,.79),(21.44,10.16,.365,.80),(21.94,10.37,.295,.83),(22.40,10.46,.235,.86),(22.60,10.49,.205,.88)]
s.chain([tb(x,t,b,w) for x,t,b,w in corps],k=.20,n=6);s.chain([(x,0,z,r,l) for x,z,r,l in cou if x<21.2],k=.28,n=5);tube(s,LO,cou,20.4,24.3,23.0)
q=[]
for x,z,r,l in cou[1:]:p,e=LO.inv((x,0,z));q.append((p[0],0,p[2],r*e))
Q=axe([(x,0,(t+b)/2,(t-b)/2) for x,t,b,w in corps[:-1]]+q,6)
for y in deux:
    s.chain([(16.1,y*.44,5.72,.32),(15.0,y*.54,5.34,.38),(13.6,y*.54,5.08,.38),(12.2,y*.44,4.78,.34),(10.6,y*.28,4.06,.24)],k=.30)                                # muscles du dos et de la queue
    s.chain([(13.1,y*1.00,4.05,.42),(12.2,y*.98,3.85,.50),(11.3,y*.74,3.60,.42)],k=.30);s.chain([(11.4,y*.54,2.92,.48),(10.2,y*.40,3.10,.38),(8.6,y*.22,3.14,.22),(7.0,y*.09,3.16,.10),(5.6,y*.03,3.20,.05)],k=.30)      # hanches
    s.chain([(15.0,y*1.18,4.85,.28),(15.55,y*1.16,4.30,.42),(15.95,y*.98,3.70,.46)],k=.30);s.ell((16.15,y*.44,3.75),(.56,.54,.64),k=.34)                                      # omoplate, poitrine
    s.chain([(16.9,y*.34,5.55,.26),(18.2,y*.30,6.40,.20),(19.6,y*.24,7.68,.16),(20.6,y*.20,8.95,.12)],k=.22)                                                               # tendons sous le cou
ARG,ARD=((12.05,.80,3.55),(12.30,1.02,1.80),(11.92,1.00,.50)),((12.05,-.80,3.55),(11.75,-1.02,1.78),(11.15,-1.00,.50))
AVG,AVD=((15.90,.96,3.50),(15.68,1.12,1.82),(16.02,1.08,.62)),((15.90,-.96,3.50),(15.52,-1.12,1.84),(15.18,-1.08,.62))
RP,RA=(.84,.74,.460,.400,.330,.320),(.68,.60,.400,.345,.272,.258)
for P,R in((ARG,RP),(ARD,RP),(AVG,RA),(AVD,RA)):s.membre(P,R)
pied_arriere(s,ARG[2],.10,.345,.20,'_G');pied_arriere(s,ARD[2],-.10,.345,.20,'_D')
for P,c,g in((AVG[2],.08,'_G'),(AVD[2],-.08,'_D')):pied_avant(s,P,c,.288,.09,g);s.griffes.pop()                                                       # titanosaure : pas de griffe au pouce
# plaques osseuses : grosses bosses ovales de chaque côté du dos, de l'épaule à la queue
R_=np.random.default_rng(4);PL=[]
for i,x in enumerate(np.linspace(15.7,8.2,10)):
    t,b,w=[float(np.interp(x,[c[0] for c in corps],[c[k] for c in corps])) for k in(1,2,3)];g=float(np.interp(x,[7.4,10.5,14,16],[.07,.12,.165,.13]))
    for y in deux:
        a=math.radians(58 if i%2 else 36)+R_.uniform(-.12,.12);px=x+R_.uniform(-.28,.28);g_=g;g=g*R_.uniform(.75,1.2);cz_,hh=(t+b)/2,(t-b)/2;C0=A(px,y*w*math.cos(a),cz_+hh*math.sin(a));PL.append((C0,g));s.ell(tuple(C0-A(0,y*math.cos(a),math.sin(a))*g*.30),(g*1.45,g*.95,g*.90),k=.11);g=g_
# ---------- tête : museau long et creusé au-dessus, front haut
t=Tete(s,(23.40,0,10.95),.72*3.,.40,.22,(.05,-.10))
X=(.0,.10,.20,.30,.45,.58,.72,.85,.92,.965,.988);TO=(.350,.415,.450,.452,.396,.330,.274,.236,.206,.164,.114);WI=(.158,.190,.200,.190,.168,.158,.160,.166,.158,.136,.098);LI=(-.060,-.034,-.010,.0,.0,.0,-.002,-.006,-.010,-.014,-.016)
t.machoires(X,TO,WI,LI,[(-.02,-.060,-.200,.150),(.10,-.038,-.212,.168),(.22,-.020,-.202,.166),(.36,-.014,-.182,.152),(.52,-.016,-.166,.142),(.68,-.018,-.160,.140),(.82,-.024,-.162,.142),(.92,-.032,-.154,.128),(.955,-.040,-.132,.102)])
t.ch([(.74,0,.236,.030,1.4),(.60,0,.300,.036,1.3),(.46,0,.360,.042,1.3),(.32,0,.408,.048,1.3),(.18,0,.408,.050,1.4),(.05,0,.345,.058,1.5),(-.06,0,.275,.090,1.5)],k=.07);t.ch([(.03,0,.290,.075,1.5),(-.12,0,.185,.110,1.3),(-.30,0,.070,.130,1.2)],k=.10)                                 # arête douce du front
for y in deux:
    t.ch([(.03,y*.133,.15,.080),(.14,y*.152,.05,.088),(.27,y*.150,-.012,.068),(.38,y*.142,-.015,.052),(.46,y*.134,-.010,.036)],k=.07);t.ch([(.08,y*.120,.368,.034),(.19,y*.144,.402,.036),(.31,y*.130,.396,.034),(.41,y*.102,.362,.025)],k=.05)      # joue charnue, arcade
    t.el((.490,y*.166,.200),(.082,.014,.060),k=.055,cut=True);t.el((.030,y*.180,.215),(.016,.016,.032),k=.022,cut=True)
naseaux(t,.790,.168,.021);t.ore=(.030,.170,.215,.024);t.oeil(.250,.178,.312,.046);t.dents([.982,.972,.955,.930,.900,.865,.828],[.952,.940,.918,.890,.858,.825],.044,.0098)
s.chain([(*t.w(.30,0,-.140),.105*t.L,1.3),(*t.w(.10,0,-.08),.145*t.L,1.05),(*t.w(-.06,0,.04),.215*t.L,.85)],k=.09*t.L)
for n in(('bassin',(11.5,0,3.7),(13.1,0,3.8),'',1.36),('torse',(13.1,0,3.8),(16.2,0,4.7),'bassin',1.50),('queue1',(11.0,0,3.65),(9.0,0,3.40),'bassin',.86),('queue2',(9.0,0,3.40),(6.6,0,3.20),'queue1',.52),('queue3',(6.6,0,3.20),(3.9,0,3.30),'queue2',.36),('queue4',(3.9,0,3.30),(.03,0,2.24),'queue3',.26)):s.os(*n)
iv=lambda x,z:tuple(LO.inv((x,0,z))[0])
for i,(a,b,r) in enumerate((((16.65,5.70),(18.10,6.68),1.05),((18.10,6.68),(19.60,7.92),.78),((19.60,7.92),(20.95,9.60),.62),((20.95,9.60),(22.30,10.44),.46))):s.os(f'cou{i+1}',iv(*a),iv(*b),f'cou{i}' if i else 'torse',r)
s.os('tete',tuple(t.w(.06,0,.17)),tuple(t.w(.95,0,.09)),'cou4',.215);s.os('machoire',tuple(t.w(.06,0,-.12)),tuple(t.w(.92,0,-.08,True)),'tete',.150);s.os('mandibule',tuple(t.w(.14,.13,-.10,True)),tuple(t.w(.85,.11,-.08,True)),'machoire',.165,True);s.os('joue',tuple(t.w(.12,.13,.06)),tuple(t.w(.92,.11,.06)),'tete',.140,True)
os_pattes(s,(('_G',AVG,AV,'torse',(.64,.36,.32)),('_D',AVD,AV,'torse',(.64,.36,.32)),('_G',ARG,AR,'bassin',(.82,.44,.40)),('_D',ARD,AR,'bassin',(.82,.44,.40))))
C=((.098,.088,.062),(.022,.024,.026),(.011,.012,.013),(.340,.140,.045),(.600,.490,.320))
def plaques(base):                                               # os affleurant : plus clair, strié
    PC=np.stack([c for c,_ in PL]);PR=A(*[g for _,g in PL])
    def f(V,N,mat):
        c,dep,e,g=base(V,N,mat);d=np.full(len(V),9.);
        for p,r in zip(PC,PR):m=np.abs(V[:,0]-p[0])<r*2;d[m]=np.minimum(d[m],np.linalg.norm((V[m]-p)/A(1.35,.95,.85),axis=1)/r)
        k=ss(1.12,.86,d)*(1-mat[:,0]);b=fbm(V*14.,3,91);return mel(c,A(.200,.160,.105)*(.5+.9*b)[:,None],k*.40)*(1-.40*np.clip(ss(1.45,1.15,d)*(1-ss(1.15,.95,d)),0,1))[:,None],dep,e,g
    return f
finit(s,'alamosaurus',plaques(robe(peau(s,t,Q,C,dict(c0=.63,c1=.40,ecaille=.009,cou=.050,museau=.12,bande=.45)),LO,t,cou,16.6,1.25,(.016,.017,.020),.95)),11.9,OUT,H>.0345,lambda c:(c[:,0]>21.2)&(c[:,2]>8.5),tris=36000,rough=.76,relief=.0009,grain=(170.,300.),iris=(.42,.22,.05),pupille=(.95,.95),teteuv=3.,cb=A(-.04,0,0),post=LO)
