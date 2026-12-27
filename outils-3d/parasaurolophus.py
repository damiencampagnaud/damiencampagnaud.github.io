# Parasaurolophus walkeri, 9,5 m (limite haute de la fiche). Silhouette et pattes : « Parasaurolophus Scale » (Slate Weasel, Commons) ; crâne et crête mesurés sur la planche IV de Parks 1922 et sur Ostrom (Commons, domaine public) ; port du cou, hanches et pattes comparés au moulage du squelette de Toronto (photo Ghedoghedo, Commons).
# Longue crête creuse, faite de tubes repliés : un sillon la parcourt de chaque côté. Bec sans dents devant, joues ; main sans pouce, trois doigts réunis et un petit doigt libre ; trois orteils à sabots. Couleurs (crête comprise), joues et corne du bec : des choix.
import sys,os
OUTILS,OUT,H=sys.argv[-3],sys.argv[-2],float(sys.argv[-1]);sys.path[:0]=[os.path.dirname(os.path.abspath(__file__)),OUTILS]
from bipede import *
U=2.0;LO=Loupe((8.62,0,2.86),(8.776,0,3.016),1.8,7.55,8.10,(.7071,0,.7071));s=Bete(-.05,10.10,.84,-.04,4.78,H,U);deux=(1,-1);CRETE,CORNE=(0,1,0),(0,0,1)
corps=[(.03,3.11,3.06,.022),(.35,3.08,2.97,.036),(.735,3.05,2.86,.055),(1.42,3.09,2.745,.085),(2.27,3.19,2.57,.125),(3.13,3.30,2.33,.180),(3.64,3.34,2.17,.230),(4.07,3.37,1.98,.300),(4.41,3.39,1.78,.370),(4.84,3.40,1.55,.455),(5.27,3.37,1.39,.525),(5.69,3.31,1.29,.565),(6.12,3.26,1.27,.575),(6.55,3.17,1.27,.555),(6.98,3.00,1.31,.500),(7.23,2.85,1.39,.440),(7.42,2.68,1.52,.370)]
cou=[(7.20,2.10,.70),(7.40,2.10,.58),(7.58,2.14,.49),(7.74,2.20,.435),(7.90,2.29,.40),(8.06,2.40,.375),(8.22,2.53,.36),(8.38,2.67,.355),(8.52,2.79,.345),(8.64,2.87,.31)]
s.chain([tb(x,t,b,w) for x,t,b,w in corps],k=.10,n=6);cou_vrai(s,LO,cou,7.0,9.2,8.86,.10,.62)
q=[]
for x,z,r in cou[2:-1]:p,e=LO.inv((x,0,z));q.append((p[0],0,p[2],r*e*.85))
Q=axe([(x,0,(t+b)/2,(t-b)/2) for x,t,b,w in corps[:-1]]+q,8)
for y in deux:
    s.chain([(7.0,y*.17,2.74,.14),(6.2,y*.22,2.98,.16),(5.4,y*.22,3.05,.16),(4.5,y*.17,3.02,.14),(3.5,y*.12,2.98,.11),(2.4,y*.08,2.94,.07)],k=.14)                       # muscles du dos et de la queue
    s.chain([(5.25,y*.38,2.55,.20),(4.90,y*.39,2.54,.24),(4.50,y*.30,2.48,.20)],k=.18);s.chain([(4.75,y*.27,2.12,.27),(4.0,y*.19,2.38,.22),(3.1,y*.12,2.62,.13)],k=.20)         # hanches, muscle de la queue
    s.chain([(6.35,y*.44,2.55,.11),(6.75,y*.45,2.18,.16),(7.05,y*.38,1.84,.20)],k=.16);s.ell((7.16,y*.17,1.68),(.20,.20,.24),k=.16)                                        # omoplate, poitrine
ARG,ARD=((4.95,.34,2.34),(5.70,.52,1.42),(5.52,.46,.50)),((4.95,-.34,2.34),(5.20,-.52,1.30),(4.60,-.46,.55))
AVG,AVD=((7.12,.36,1.78),(6.84,.47,1.18),(6.98,.42,.42)),((7.12,-.36,1.78),(6.98,-.47,1.16),(7.30,-.41,.42))
RP,RA=(.42,.40,.230,.200,.128,.132),(.22,.195,.130,.120,.088,.085)
for P,R in((ARG,RP),(ARD,RP),(AVG,RA),(AVD,RA)):s.membre(P,R)
def pied_(c,b,cap,f=.86):                                        # cheville -> avant du pied : coussin sous le talon, trois gros orteils, sabots arrondis
    x,y,z=c;bx,by=b;sg=np.sign(y);s.chain([(x,y,z,.155*f),((x+bx)/2-.05,(y+by)/2,.33*f,.165*f),(bx-.06,by,.20*f,.185*f)],k=.05,n=4);s.ell((bx-.16*f,by,.10*f),(.23*f,.19*f,.11*f),k=.08)
    for a,L,r,e in((-27,.42,.100,-.10),(0,.50,.112,0),(27,.40,.098,.10)):
        a=cap+sg*math.radians(a);d=A(math.cos(a),math.sin(a));o=A(bx-.05*f-math.sin(cap)*e*sg*f,by+math.cos(cap)*e*sg*f);p=lambda v,h,q:(o[0]+d[0]*L*f*v,o[1]+d[1]*L*f*v,h*f,r*q*f)
        s.chain([p(.0,.165,1.18),p(.30,.135,1.10),p(.48,.125,1.0),p(.66,.112,1.06),p(.82,.095,.92)],k=.028,n=4);s.chain([p(.80,.082,.84),p(1.0,.060,.70),p(1.15,.042,.44)],CORNE,.012,4)
def main_(c,cap):                                                # main en moufle : trois doigts réunis dans la même peau, sabots au bout, un petit doigt libre derrière ; pas de pouce
    x,y,z=c;sg=np.sign(y);cap*=sg;f,w=A(math.cos(cap),math.sin(cap),0),A(-math.sin(cap),math.cos(cap),0)*sg;o=A(x,y,0);P=lambda a,b,h:tuple(o+f*a+w*b+A(0,0,h))
    s.chain([(x,y,z,.086),(*P(.01,0,.35),.082),(*P(.02,0,.26),.090,1.05)],k=.04,n=3)
    for i,(b,L,r) in enumerate(((-1,1.0,1.0),(0,1.06,1.04),(1,.90,.86))):
        s.chain([(*P(.005,b*.034,.34),.058*r),(*P(.030,b*.052,.22),.054*r),(*P(.060*L,b*.064,.140),.052*r),(*P(.090*L,b*.072,.092),.046*r)],k=.030,n=4);s.chain([(*P(.085*L,b*.070,.090),.045*r),(*P(.118*L,b*.078,.056),.050*r),(*P(.148*L,b*.082,.040),.038*r)],CORNE,.008,4)
    s.chain([(*P(.030,0,.24),.075,1.1),(*P(.060,0,.150),.062,1.35)],k=.035,n=3)
    s.chain([(*P(-.020,.050,.330),.040),(*P(-.045,.088,.250),.030),(*P(-.055,.108,.180),.031),(*P(-.045,.118,.120),.022),(*P(-.030,.122,.085),.012)],k=.012,n=4)
pied_(ARG[2],(5.76,.45),.04);pied_(ARD[2],(4.84,-.45),-.04);main_(AVG[2],.45);main_(AVD[2],.45)
# ---------- crâne (1 = du bout du bec à l'articulation de la mâchoire)
t=Tete(s,(8.776,0,3.016),1.19,.13,.15,(.03,-.08));L=t.L
X=(.0,.10,.20,.30,.44,.56,.663,.765,.867,.945,.985);TO=(.440,.500,.530,.530,.500,.415,.315,.205,.090,-.005,-.055);WI=(.170,.182,.180,.160,.128,.108,.096,.096,.108,.102,.074);LI=(-.030,-.010,.022,.040,.050,.042,.014,-.030,-.078,-.108,-.120)
t.machoires(X,TO,WI,LI,[(-.02,-.050,-.190,.150),(.10,-.030,-.200,.160),(.24,.000,-.190,.148),(.38,.022,-.172,.124),(.52,.026,-.160,.102),(.66,.000,-.166,.088),(.78,-.046,-.186,.084),(.88,-.094,-.206,.080),(.925,-.112,-.202,.068),(.950,-.122,-.186,.054)])
CR=[(.70,.255,.062),(.56,.375,.092),(.40,.500,.112),(.20,.635,.118),(-.02,.765,.116),(-.25,.875,.108),(-.50,.965,.099),(-.75,1.040,.092),(-1.00,1.080,.089),(-1.18,1.078,.095),(-1.32,1.045,.106),(-1.385,1.018,.088)]      # ligne moyenne et demi-hauteur de la crête
t.ch([(x,0,z,r,.62+.10*float(ss(-.9,-1.3,np.array([x]))[0])) for x,z,r in CR],CRETE,.045,6)
for y in deux:
    t.ch([(x,y*(r*.60+.030),z-.02*r,.024) for x,z,r in CR[1:-1]],CRETE,.022,5,cut=True)                                                                                   # sillon entre les deux tubes
    t.ch([(.05,y*.120,.13,.075),(.15,y*.140,.06,.080),(.27,y*.125,.03,.060)],k=.07);t.ch([(.26,y*.118,.075,.040),(.42,y*.104,.075,.038),(.58,y*.084,.065,.028)],k=.05)      # muscle de la mâchoire, joue
    t.ch([(.06,y*.120,.395,.032),(.16,y*.140,.450,.034),(.26,y*.136,.440,.032),(.35,y*.112,.395,.024)],k=.045)                                                               # arcade
    t.ch([(.800,y*.108,.055,.012),(.845,y*.112,.020,.021),(.885,y*.104,-.025,.016)],k=.016,cut=True)                                                                        # narine
    t.ch([(.835,y*.092,-.066,.020,.8),(.900,y*.098,-.092,.022,.8),(.955,y*.078,-.112,.022),(.985,y*.042,-.122,.021),(.992,0,-.124,.021)],CORNE,.018);t.ch([(.830,y*.074,-.088,.017),(.890,y*.066,-.114,.018),(.930,y*.040,-.130,.017),(.940,0,-.134,.017)],CORNE,.018,bas=True)
    t.ch([(x,y*t.lw(x)*.82,t.lz(x)-.020,.029) for x in(.25,.33,.42,.51,.60,.69,.77,.85)],k=.014,bas=True);t.ch([(x,y*t.lw(x)*.60,t.jt(x)+.004,.024) for x in(.22,.38,.55,.68)],GUEULE,.014,bas=True)      # joues fermées sur les côtés
t.nar=(.848,.106,.015,.024);t.ore=(-.02,.165,.25,.020);t.oeil(.200,.148,.352,.052);t.dents([],[],.02,.008)
s.chain([(*t.w(.36,0,-.10),.085*L,1.2),(*t.w(.14,0,-.09),.115*L,1.1),(*t.w(.0,0,-.04),.14*L,1.0)],k=.09*L)
# ---------- os
for n in(('bassin',(4.95,0,2.45),(5.55,0,2.40),'',.75),('torse',(5.55,0,2.40),(7.05,0,2.20),'bassin',.72),('queue1',(4.40,0,2.58),(3.35,0,2.78),'bassin',.46),('queue2',(3.35,0,2.78),(2.30,0,2.88),'queue1',.32),('queue3',(2.30,0,2.88),(1.15,0,2.94),'queue2',.20),('queue4',(1.15,0,2.94),(.05,0,3.08),'queue3',.12)):s.os(*n)
iv=lambda x,z:tuple(LO.inv((x,0,z))[0]);s.os('cou1',iv(7.38,2.12),iv(7.95,2.34),'torse',.46);s.os('cou2',iv(7.95,2.34),iv(8.50,2.77),'cou1',.38);s.os('tete',tuple(t.w(.02,0,.10)),tuple(t.w(.95,0,-.04)),'cou2',.215);s.os('crete',tuple(t.w(.20,0,.62)),tuple(t.w(-1.35,0,1.05)),'tete',.24)
s.os('machoire',tuple(t.w(.05,0,-.12)),tuple(t.w(.90,0,-.15,True)),'tete',.130);s.os('mandibule',tuple(t.w(.14,.12,-.015,True)),tuple(t.w(.86,.07,-.080,True)),'machoire',.145,True);s.os('joue',tuple(t.w(.12,.12,.16)),tuple(t.w(.90,.07,.03)),'tete',.140,True)
for g,P,b in(('_G',ARG,(5.76,.45)),('_D',ARD,(4.84,-.45))):s.os('cuisse'+g,*P[:2],'bassin',.40);s.os('jambe'+g,*P[1:],'cuisse'+g,.23);s.os('pied'+g,P[2],(*b,.12),'jambe'+g,.16);s.os('orteils'+g,(b[0]+.04,b[1],.09),(b[0]+.45,b[1],.05),'pied'+g,.15)
for g,P in(('_G',AVG),('_D',AVD)):s.os('bras'+g,*P[:2],'torse',.24);s.os('avantbras'+g,*P[1:],'bras'+g,.145);s.os('main'+g,P[2],(P[2][0]+.09,P[2][1],.06),'avantbras'+g,.15)
C=((.115,.205,.165),(.020,.046,.050),(.010,.020,.024),(.330,.165,.050),(.660,.540,.330));base=peau(s,t,Q,C,dict(c0=.80,c1=.56,ecaille=.011,cou=.060,museau=.30,bande=.52,bfin=.80))
def peau_(V,N,mat):
    gu,cr,co=[np.clip(m,0,1) for m in mat.T];c,dep,e,f=base(V,N,np.stack([gu,0*gu,0*gu],1));lx,ly,lz=t.loc(V);n=lambda q,o=3,g=1:fbm(V*q,o,g);f1,f2,f3=n(6,3,61),n(26,3,62),fbm(V*A(60,60,9),3,64);z=V[:,2]
    # crête : orange vif, bandes sombres qui s'élargissent vers le bout, peau finement plissée
    a=np.interp(lx,[q[0] for q in CR][::-1],[q[1] for q in CR][::-1]);h=(lz-a)/.10;w=.5+.5*np.cos(2*np.pi*(lx+.10*h+.10*(f1-.5))/.30);ba=ss(.60,.80,w+.5*(f1-.5)+.12*ss(-.4,-1.3,lx))*ss(-1.0,-.1,h+.3*(f1-.5));k=mel(np.broadcast_to(A(.560,.150,.028),(len(V),3)),A(.720,.420,.110),ss(.0,-1.0,h));k=mel(k,A(.020,.022,.026),ba*.92);k=mel(k,A(.040,.050,.050),ss(.35,.60,lx)*.55)
    si=np.exp(-((lz-a+.002)/.020)**2);k=k*(1-.45*si)[:,None]*(.66+.65*f2)[:,None];dep=dep*(1-.75*cr)+cr*(.0035*(f2-.5)-.0030*pli((lx*1.2+.2*f1)/.032,.2));c=c*(1-cr[:,None])+k*cr[:,None]
    dep=dep*(1-.55*LO.w(V)*(1-ss(.0,.10,lx))*(1-cr));te=ss(.0,.16,lx)*(1-gu)*(1-cr)*(1-co);c=mel(c,A(.500,.150,.035),te*np.exp(-(((lx-.27)/.13)**2+((lz-.20)/.095)**2)**1.3*(.7+.9*f1))*.62)                                    # joue chaude
    q=mel(np.broadcast_to(A(.200,.155,.105),(len(V),3)),A(.034,.029,.025),np.clip(.9*f3+.1,0,1));dep=dep*(1-.8*co)+co*.004*(f2-.5);sab=ss(.35,.30,z)[:,None];q=q*(1-sab)+A(.055,.045,.036)*(.55+.9*f3)[:,None]*sab;c=c*(1-co[:,None])+q*co[:,None]
    bec=ss(.835,.870,lx+.03*(f2-.5)+.20*np.maximum(-lz-.10,0))*(1-gu);st=.5+.5*np.sin(ly*260+3*f2);c=mel(c,A(.075,.060,.044)*(.65+.5*f2+.15*st)[:,None],bec*.92*ss(.045,.0,lz));dep=dep*(1-.85*bec)+bec*.0035*(st-.5)*U
    c=mel(c,(.014,.012,.010),np.exp(-(np.sqrt((lx-t.nar[0])**2+(np.abs(ly)-t.nar[1])**2+(lz-t.nar[2])**2)/t.nar[3])**4)*.9)
    return c,dep,e*(1-.75*cr)*(1-.85*co)*(1-.9*bec),f*(1-.5*cr)
def tete_(c):lx,_,lz=t.loc(c);return (lx>.0)|(lz>.56)
finit(s,'parasaurolophus',peau_,4.75,OUT,H>.0195,tete_,tris=33000,rough=.68,ombre=.56,relief=.0046,grain=(85.,150.),iris=(.50,.24,.05),pupille=(.95,.95),teteuv=1.9,cb=A(-.06,0,0),post=LO)
