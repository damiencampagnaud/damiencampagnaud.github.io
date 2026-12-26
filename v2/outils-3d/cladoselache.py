# Cladoselache, 2 m (plus grand squelette sûr). Silhouette, épine, nageoires et queue d'après le schéma du squelette (Commons) et la description de C. fyleri : bouche tout au bout du museau, grands yeux avancés cerclés d'osselets,
# cinq fentes au moins, épine courte et large collée devant la première nageoire du dos, nageoires de poitrine à longs rayons, deux larges replis de chaque coté de la queue, queue en croissant, pas de nageoire anale. Couleurs supposées.
import sys,os
OUTILS,OUT,TX=sys.argv[-3],sys.argv[-2],int(sys.argv[-1]);sys.path[:0]=[os.path.dirname(os.path.abspath(__file__)),OUTILS]
from cuirasses import *
a=Animal('cladoselache');DOS,FLANC,VENTRE,NOIR=A(.017,.036,.050),A(.105,.160,.180),A(.66,.66,.60),A(.008,.020,.032)
OU=[.330,.316,.302,.288,.274];ouies=lambda x:sum(.0045*ss(q-.0010,q+.0010,x)*ss(q+.0135,q+.003,x) for q in OU)
relief=lambda x,z,dz,y:.020*np.exp(-((x+.305)/.036)**2-(dz/.0055)**2)
c=Cuir([(.488,-.020),(.497,-.013),(.500,-.002),(.490,.012),(.470,.022),(.445,.030),(.418,.037),(.36,.049),(.28,.060),(.20,.0645),(.12,.065),(.03,.062),(-.08,.050),(-.18,.034),(-.28,.019),(-.34,.012),(-.39,.007),(-.43,.002)],
       [(.478,-.020),(.486,-.025),(.486,-.032),(.474,-.041),(.456,-.049),(.437,-.056),(.418,-.062),(.36,-.076),(.28,-.087),(.20,-.090),(.12,-.088),(.02,-.081),(-.08,-.069),(-.18,-.051),(-.28,-.028),(-.34,-.017),(-.39,-.009),(-.43,.000)],7,
       [(.418,-.020),(.35,-.016),(.25,-.012),(.1,-.009),(-.1,-.008),(-.25,-.004),(-.34,-.002),(-.43,.001)],[(.418,.049),(.36,.059),(.28,.070),(.18,.0755),(.06,.071),(-.06,.062),(-.18,.047),(-.27,.029),(-.33,.016),(-.38,.0062),(-.41,.0028),(-.43,.0006)],
       cav=.022,ouies=ouies,arc=(.30,.008),relief=relief)
w,wc=rig(a,c,[-.37,-.27,-.16,-.05,.07],.345,((.222,.052,-.062),(.17,.20,-.115)))
def plus(q,r,u,v,P,n,h,N2):
    x,y,z=P.T;x0=c.x0(u);co=ss(.50,.80,np.abs(n[:,1]))*ss(.040,.026,z)*ss(-.066,-.052,z)
    for g in OU:k=ss(.0032,.0009,np.abs(x0-g+.0010))*co;q=mel(q,NOIR,k*.92);r=r-.0008*k
    q=mel(q,NOIR,ss(.0030,.0015,np.linalg.norm(np.stack([x-.492,np.abs(y)-.012,z-.008],1),axis=1))*.8);return q,r
def motif(P,h,N1,N2):q=fbm(P*A(26,18,18),4,33);return ss(.50,.62,q)*.65*ss(-.05,.5,h)
import epineux;epineux.VS=VS2=np.unique(np.r_[VS,[.115,.145,.175,.29,.32,.35,.44,.46,.54,.56,.65,.68,.71,.825,.855,.885]])
a.piece(c,c.us(np.concatenate([[g-.0025,g-.0010,g+.0010,g+.0032,g+.008] for g in OU]+[np.linspace(-.27,-.40,10)])),VS2,wc,p_cuir(c,DOS,FLANC,VENTRE,NOIR,limite=-.16,dents=.22,motif=motif,plus=plus,chevrons=.022),dens=1.,ombre=levres(c))
P1=p_aile(DOS*1.15,FLANC*.9,NOIR,rayons=26,grain=1.5);PV=p_aile(FLANC*.9,VENTRE*.8,NOIR*2,rayons=22,grain=1.5);f=lambda x:fixe(w,x)
EP=p_epine(A(.150,.160,.150),A(.022,.036,.046),n=26,noeuds=0.,rel=.0006)
a.piece(Tube([(.250,0,.046,.0060,.0265),(.247,0,.066,.0056,.0220),(.241,0,.083,.0048,.0165),(.232,0,.097,.0038,.0110),(.221,0,.1055,.0026,.0062),(.210,0,.1075,.0016,.0030),(.201,0,.1050,0,0)],large=(0,1,0)),22,18,f(.23),EP,dens=1.4)
a.piece(aile([(.214,0,.050),(.190,0,.088),(.166,0,.118),(.149,0,.134),(.136,0,.1405)],[(.120,0,.054),(.131,0,.076),(.137,0,.102),(.1385,0,.124),(.136,0,.1405)],.0062),US(22),18,f(.17),P1,dens=1.1)
a.piece(aile([(-.070,0,.040),(-.096,0,.062),(-.118,0,.075),(-.134,0,.078)],[(-.178,0,.026),(-.156,0,.044),(-.142,0,.062),(-.134,0,.078)],.0050),US(16),16,f(-.12),P1,dens=1.1)
a.piece(aile([(.250,.052,-.058),(.243,.100,-.080),(.222,.148,-.100),(.196,.186,-.114),(.172,.202,-.120)],[(.148,.054,-.054),(.156,.096,-.074),(.160,.140,-.093),(.161,.178,-.109),(.172,.202,-.120)],.0070,(0,-.45,1)),US(24),22,'nageoire_G',P1,sym=True,dens=1.1)
a.piece(aile([(-.075,.022,-.056),(-.098,.040,-.070),(-.122,.050,-.078),(-.142,.052,-.080)],[(-.150,.018,-.042),(-.148,.032,-.058),(-.146,.044,-.072),(-.142,.052,-.080)],.0046,(0,-.5,1)),US(14),16,f(-.11),PV,sym=True,dens=1.1)
q_=lambda u,P:w(P[:,0])
a.piece(aile([(-.335,0,.004),(-.378,0,.046),(-.418,0,.096),(-.460,0,.138),(-.4985,0,.160)],[(-.446,0,-.008),(-.450,0,.034),(-.462,0,.080),(-.480,0,.126),(-.4985,0,.160)],.0075,base=.4),US(30),20,q_,P1,dens=1.1,ombre=lambda u:ss(.02,.30,u))
a.piece(aile([(-.335,0,-.004),(-.374,0,-.040),(-.414,0,-.080),(-.452,0,-.110),(-.487,0,-.124)],[(-.446,0,.010),(-.452,0,-.028),(-.462,0,-.068),(-.474,0,-.102),(-.487,0,-.124)],.0072,base=.4),US(26),20,q_,P1,dens=1.1,ombre=lambda u:ss(.02,.30,u))
oeil(a,c,.440,.005,.0145,A(.15,.21,.20),DOS*1.6,anneau=1.24,enf=.58)
# ---- petites dents à une grande pointe, le long des deux mâchoires, cachées quand la bouche est fermée
DT=[]
def p_dent(u,v,P,n):return mel(np.broadcast_to(A(.70,.62,.46),(len(u),3)),A(.92,.89,.80),ss(.1,.7,u)),0*u
for g,o in((1,'tete'),(-1,'machoire')):
    for k in range(9):q=longe(c,g,.22+.155*k+(.07 if g<0 else 0),.90,g*.007);DT.append(a.piece(Tube([(*q,.0030,.0022),(q[0]-.0008,q[1]*.985,q[2]-g*.0055,.0015,.0012),(q[0]-.0030,q[1]*.96,q[2]-g*.0115,0,0)]),3,5,o,p_dent,sym=True,dens=2.5,ile=DT[0] if DT else None,ombre=lambda u:.25+0*u))
fabrique(a,OUT,TX,rough=.36,tn=1024 if TX>1024 else None,ech=2)
