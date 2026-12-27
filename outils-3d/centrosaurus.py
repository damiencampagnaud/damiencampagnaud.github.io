# Centrosaurus apertus, 6 m. Corps et pattes : ceux de notre Triceratops (squelette dessiné pour O. C. Marsh), ramenés à la silhouette de S. Weasel (Commons, domaine public) ; crâne : photos du Royal Ontario Museum (K. Schengili-Roberts, CC BY-SA 3.0 ; Daderot, CC0), de l'AMNH (R. Somma, CC BY-SA 2.0) et planche comparée de Frederickson et Tumarkin-Deratzian 2014 (PeerJ, CC BY 4.0).
# Une grande corne sur le nez, deux très petites au-dessus des yeux, museau court et haut, collerette courte à deux ouvertures (cachées sous la peau) bordée de petits os ; en haut, deux crochets retombent vers l'avant et deux cornes se recourbent l'une vers l'autre. Écailles : empreinte de peau AMNH 5427 (B. Brown 1917, domaine public). Étui des cornes, couleurs et chairs : des choix.
import sys,os
OUTILS,OUT,H=sys.argv[-3],sys.argv[-2],float(sys.argv[-1]);sys.path[:0]=[os.path.dirname(os.path.abspath(__file__)),OUTILS]
from bipede import *
F=.70;U=1.54;s=Bete(-.14,6.02,.72,-.03,2.62,H,U);deux=(1,-1);PLAQ,CORNE=(0,1,0),(0,0,1);e_=lambda *P:[(*(F*v for v in p[:4]),*p[4:]) for p in P]      # e_ : mesures du Triceratops -> Centrosaurus
corps=[(-.08,1.60,1.55,.024),(.25,1.66,1.50,.060),(.7,1.72,1.47,.112),(1.2,1.84,1.47,.185),(1.7,2.10,1.50,.275),(2.1,2.42,1.50,.380),(2.5,2.74,1.40,.520),(2.95,2.98,1.26,.650),(3.5,3.12,1.17,.740),(4.1,3.19,1.12,.790),(4.7,3.17,1.13,.775),(5.2,3.06,1.20,.695),(5.6,2.94,1.30,.600),(6.0,2.80,1.40,.510),(6.4,2.68,1.50,.430),(6.75,2.58,1.60,.350),(7.05,2.48,1.72,.270)]
s.chain([tb(*(F*v for v in p)) for p in corps],k=.085,n=6);Q=axe([(F*x,0,F*(t+b)/2,F*(t-b)/2) for x,t,b,w in corps[:-1]],8)
for y in deux:
    s.chain(e_((6.1,y*.20,2.50,.18),(5.2,y*.27,2.74,.20),(4.3,y*.28,2.86,.20),(3.3,y*.26,2.79,.19),(2.4,y*.18,2.44,.15),(1.4,y*.10,1.80,.09)),k=.11)                   # muscles du dos et de la queue
    s.chain(e_((3.62,y*.51,2.46,.28),(3.05,y*.53,2.44,.31),(2.55,y*.40,2.22,.24)),k=.14);s.chain(e_((2.9,y*.38,1.95,.34),(2.2,y*.26,1.86,.25),(1.4,y*.14,1.66,.13)),k=.14)       # hanches, muscle de la queue
    s.chain(e_((5.05,y*.60,2.48,.16),(5.55,y*.58,2.12,.23),(5.92,y*.47,1.74,.26)),k=.13);s.ell(tuple(F*v for v in(6.05,y*.22,1.54)),(.20,.18,.18),k=.13)              # omoplate, poitrine
m_=lambda P:tuple(tuple(F*v for v in p) for p in P)
ARG,ARD=m_(((3.05,.46,2.18),(3.44,.62,1.32),(3.12,.60,.46))),m_(((3.05,-.46,2.18),(3.16,-.62,1.28),(2.70,-.60,.48)))
AVG,AVD=m_(((5.86,.46,1.72),(5.56,.65,1.08),(5.66,.56,.38))),m_(((5.86,-.46,1.72),(5.76,-.66,1.06),(6.02,-.56,.38)))
RP,RA=[F*v for v in(.58,.50,.300,.262,.215,.208)],[F*v for v in(.37,.31,.212,.202,.168,.160)]
for P,R in((ARG,RP),(ARD,RP),(AVG,RA),(AVD,RA)):s.membre(P,R)
def pied_(c,cap,r,D,h):                                          # pied en colonne : coussin, doigts courts, sabots arrondis (h : quels doigts en ont un)
    x,y,_=c;sg=np.sign(y);s.chain([(x,y,.27,r*.88),(x+.014,y,.147,r*.96),(x+.035*math.cos(cap),y,.091,r*1.04)],k=.035,n=4);s.ell((x+.02,y,.063),(r*1.12,r*1.07,.077),k=.035)
    for i,a in enumerate(D):
        a=cap+sg*math.radians(a);d=A(math.cos(a),math.sin(a),0);p=lambda v,z,q:(x+.02+d[0]*r*v,y+d[1]*r*v,z,q);e=1. if i in h else .78;s.chain([p(.60,.095,r*.40*e),p(1.02,.083,r*.37*e),p(1.26*e+.02,.064,r*.34*e)],k=.025,n=4)
        if i in h:s.ell(p(1.47,.034,0)[:3],(r*.37,r*.39,.054),CORNE,.007)
        else:s.ell(p(1.10,.052,0)[:3],(r*.24,r*.24,.050),k=.02)
pied_(ARG[2],.06,.170,(-48,-16,15,46),(0,1,2,3));pied_(ARD[2],-.06,.170,(-48,-16,15,46),(0,1,2,3));pied_(AVG[2],.22,.134,(-62,-28,4,38,70),(0,1,2));pied_(AVD[2],-.22,.134,(-62,-28,4,38,70),(0,1,2))
# ---------- crâne (1 = du bout du bec à l'articulation de la mâchoire), mesuré sur les photos de Toronto : court et haut
t=Tete(s,(5.05,0,1.24),.84,.28,.16,(.02,-.10));L=t.L
X=(.0,.10,.20,.30,.42,.55,.68,.80,.88,.93);TO=(.540,.565,.570,.545,.485,.455,.450,.425,.350,.245);WI=(.235,.250,.240,.212,.180,.152,.128,.098,.072,.048);LI=(-.062,-.034,-.006,.008,.010,.010,.012,.012,.008,.004)
t.machoires(X,TO,WI,LI,[(-.02,-.070,-.215,.150),(.10,-.042,-.232,.168),(.22,-.014,-.222,.160),(.36,-.006,-.204,.138),(.52,-.002,-.188,.116),(.66,.004,-.170,.092),(.78,.010,-.138,.066),(.86,.010,-.100,.045),(.895,.006,-.064,.030)])
a_,n_,o_,SA=A(-.80,.60),A(.60,.80),A(-.04,.46),1.00              # collerette : axe, dessus, attache, creux en selle
PH,RH=np.radians((0,14,30,60,90,115,135,150,180)),(.460,.510,.545,.595,.610,.590,.540,.490,.435);NO=[math.radians(a) for a in(36,51,66,81,96,111,125)]      # bord en fonction de l'angle ; sept petits os de chaque côté
def selle(p,y):w=ss(.10,.55,p);return w*SA*y*y+(1-w)*.95*(np.sqrt(y*y+.012)-.1095),w
def coll(x,y,z):                                                 # -> distance au bord, hauteur au-dessus de la selle, place du centre (0) au bord (1), petit os du bord
    dx,dz=x-o_[0],z-o_[1];p,h=a_[0]*dx+a_[1]*dz,n_[0]*dx+n_[1]*dz;y=np.abs(y);f,w=selle(p,y);g=w*2*SA*y+(1-w)*.95*y/np.sqrt(y*y+.012);ph=np.arctan2(y,p-.30);r=np.hypot(y,p-.30);b=np.max([np.maximum(0,1-(np.abs(ph-a)/.118)**1.4) for a in NO],0);R=np.interp(ph,PH,RH)*(1+.115*b)
    q=r/R;tr=np.exp(-(np.hypot((p-.40)/.20,(y-.245)/.150))**4);h=h+f-.045*ss(.75,1.,q)*ss(2.3,1.6,ph)+.030*tr;return r-R,h/np.sqrt(1+g*g),q,b*ss(.88,.97,q),tr
def pc(p,y,h):v=o_+a_*p+n_*(h-float(selle(np.array([p]),np.array([y]))[0][0]));return v[0],y,v[1]      # point de la collerette -> repère du crâne
I=[slice(None)]*3;co_=np.array([t.w(a,b,c) for a in(-.95,.15) for b in(-.80,.80) for c in(-.25,1.10)]);I=[slice(*np.searchsorted(s.ax[i],(co_[:,i].min(),co_[:,i].max()))) for i in range(3)];G=np.meshgrid(*[s.ax[i][I[i]] for i in range(3)],indexing='ij')
d,h,q,b,tr=coll(*t.loc(np.stack([e.ravel() for e in G],1).astype(np.float32)));ep=(.038-.006*ss(.2,.8,q)+.014*ss(.78,.95,q)+.008*b)*np.sqrt(np.clip(1-np.clip(q,0,1.2)**10,.06,1));s.mix(tuple(I),(np.maximum(np.abs(h)-ep,d*.75)*L).reshape(G[0].shape).astype(np.float32),.050,PLAQ)
for y in deux:
    c_=lambda *P:[(*(lambda v:(v[0],y*v[1],v[2]))(pc(*p[:3])),*p[3:]) for p in P]
    t.ch(c_((.66,.120,.00,.075),(.735,.130,.045,.071),(.725,.138,.120,.064),(.645,.146,.150,.053),(.565,.150,.135,.037),(.505,.152,.105,.014)),CORNE,.025,7)              # crochet qui retombe vers l'avant
    t.ch(c_((.70,.230,.00,.066),(.800,.255,.015,.059),(.895,.248,.030,.047),(.962,.200,.045,.031),(.985,.140,.055,.011)),CORNE,.022,7)                                   # corne recourbée vers le milieu
    t.ch([(.02,y*.200,.16,.100),(.14,y*.205,.09,.090),(.30,y*.180,.050,.070),(.46,y*.148,.045,.048)],k=.07);t.ch([(.13,y*.205,.22,.075),(.085,y*.262,.09,.056),(.050,y*.300,-.010,.040)],k=.055);t.ch([(.052,y*.292,.005,.036),(.036,y*.318,-.055,.020),(.028,y*.328,-.085,.006)],CORNE,.012,6)      # joue, pointe de la joue
    t.ch([(.150,y*.140,.500,.075),(.260,y*.145,.520,.075),(.380,y*.130,.475,.060)],k=.06);t.ch([(.170,y*.190,.520,.050),(.260,y*.205,.550,.046),(.350,y*.196,.530,.038),(.410,y*.172,.470,.026)],k=.045)                                                       # arcade
    t.ch([(.300,y*.194,.555,.058),(.322,y*.204,.612,.046),(.338,y*.209,.660,.028),(.347,y*.211,.694,.010)],CORNE,.020,6)                                                 # petite corne au-dessus de l'oeil
    t.el((.640,y*.140,.235),(.120,.030,.095),k=.06,cut=True);t.ch([(.750,y*.118,.268,.022),(.790,y*.100,.238,.040),(.822,y*.090,.188,.024)],k=.016,cut=True)               # creux du museau, narine
for y in deux:t.ch([(x,y*t.lw(x)*.76,t.lz(x)-.036,.034) for x in(.16,.26,.38,.50,.62,.72,.80)]+[(.855,y*.022,-.022,.030)],k=.025,bas=True)      # lèvre du bas, épaisse : elle ferme la gueule
t.ch([(.690,0,.400,.090,.85),(.730,0,.460,.092,.80)],k=.05);t.ch([(.715,0,.450,.094,.78),(.738,0,.560,.082,.78),(.765,0,.680,.066,.80),(.805,0,.800,.047,.85),(.855,0,.905,.027),(.900,0,.975,.008)],CORNE,.016,8)      # grande corne du nez
t.ch([(.835,0,.215,.100,.55),(.905,0,.150,.076,.46),(.945,0,.060,.050,.46),(.955,0,-.020,.027,.52),(.945,0,-.072,.008)],CORNE,.030,6)                                   # bec crochu
t.nar=(.792,.085,.234,.042);t.ore=(-.035,.262,.21,.020);t.oeil(.285,.212,.425,.050);t.dents([],[],.02,.008)
s.chain([(*t.w(.34,0,-.115),.095*L,1.4),(*t.w(.10,0,-.08),.150*L,1.35),(*t.w(-.10,0,.04),.215*L,1.1),(*t.w(-.26,0,.16),.265*L,1.0)],k=.09*L)                             # gorge et nuque
# ---------- os
for n in(('bassin',(2.75,0,2.15),(3.75,0,2.10),'',.80),('torse',(3.75,0,2.10),(5.85,0,2.05),'bassin',.80),('queue1',(2.45,0,2.05),(1.65,0,1.80),'bassin',.50),('queue2',(1.65,0,1.80),(.85,0,1.60),'queue1',.32),('queue3',(.85,0,1.60),(-.05,0,1.58),'queue2',.20),('cou1',(6.00,0,2.08),(6.45,0,2.06),'torse',.52),('cou2',(6.45,0,2.06),(6.92,0,2.04),'cou1',.42)):s.os(n[0],tuple(F*v for v in n[1]),tuple(F*v for v in n[2]),n[3],F*n[4])
s.os('tete',tuple(t.w(.02,0,.24)),tuple(t.w(.90,0,.20)),'cou2',.40*L)
s.os('machoire',tuple(t.w(.06,0,-.11)),tuple(t.w(.86,0,-.06,True)),'tete',.105*L);s.os('mandibule',tuple(t.w(.14,.15,-.060,True)),tuple(t.w(.86,.05,-.035,True)),'machoire',.116*L,True);s.os('joue',tuple(t.w(.12,.16,.125)),tuple(t.w(.90,.06,.090)),'tete',.120*L,True)
s.os('collerette',tuple(t.w(*pc(.10,0,0))),tuple(t.w(*pc(.80,0,.03))),'tete',.24*L);s.os('bouclier',tuple(t.w(*pc(.05,.30,0))),tuple(t.w(*pc(.62,.42,0))),'tete',.24*L,True);s.os('corne',tuple(t.w(.72,0,.45)),tuple(t.w(.89,0,.97)),'tete',.13*L)
for g,P,noms,pa,r in(('_G',AVG,('bras','avantbras','main'),'torse',(.36,.23,.20)),('_D',AVD,('bras','avantbras','main'),'torse',(.36,.23,.20)),('_G',ARG,('cuisse','jambe','pied'),'bassin',(.54,.30,.26)),('_D',ARD,('cuisse','jambe','pied'),'bassin',(.54,.30,.26))):
    a,b,c=P;s.os(noms[0]+g,a,b,pa,F*r[0]);s.os(noms[1]+g,b,(c[0],c[1],.224),noms[0]+g,F*r[1]);s.os(noms[2]+g,(c[0],c[1],.119),(c[0]+.175,c[1],.05),noms[1]+g,F*r[2])
C=((.440,.215,.095),(.120,.060,.040),(.050,.030,.026),(.520,.190,.060),(.740,.560,.350));base=peau(s,t,Q,C,dict(c0=.90,c1=.56,ecaille=.013,cou=.055,museau=.10,plis=.9,tpatte=0.))
def peau_(V,N,mat):
    gu,ca,co=mat.T;co=np.clip(co,0,1);c,dep,e,f=base(V,N,np.stack([gu,0*gu,0*gu],1));dep=dep/F;lx,ly,lz=t.loc(V);V=V/F;n=lambda q,o=3,g=1:fbm(V*q,o,g);f1,f2=n(7,3,61),n(24,3,62);ay=np.abs(ly);cp=(1-np.clip(ca*1.4,0,1))*(1-co)*(1-gu);x,y,z=V.T
    te=ss(-.12,.0,lx)*ss(-.5,-.3,lz);fl=cp*(1-te)*ss(.55,.80,z)*ss(1.0,1.35,z+.2*(f1-.5));d1,t1=centres(V/.085,23,.75);b1=ss(.56,.22,d1);dep=dep+.011*b1*cp*(1-te)*(.35+.65*fl);c=c*(1-.32*(1-b1)*fl)[:,None]                      # écailles à plusieurs côtés, en mosaïque
    d2,t2=centres(V/.34,31,.6);g2=(t2>.15)*fl*ss(-.1,.9,x-.4);dep=dep+.018*ss(.26,.18,d2)*g2;c=mel(c,A(.480,.330,.180)*(.7+.6*f2)[:,None],g2*ss(.27,.20,d2)*.60)          # grandes écailles rondes, plates
    # collerette : deux taches sur les ouvertures, petits os clairs au bord
    d,h,q,b,tr=coll(lx,ly,lz);ca=ca*ss(.115,.085,np.abs(h))*ss(1.18,1.10,q);av=ss(-.2,.4,h/.04);ph=np.arctan2(ay,a_[0]*(lx-o_[0])+a_[1]*(lz-o_[1])-.30);k=mel(np.broadcast_to(A(*C[0]),(len(V),3)),A(.640,.430,.170),av*ss(.05,.32,q)*.85)
    r_=np.hypot((a_[0]*(lx-o_[0])+a_[1]*(lz-o_[1])-.40)/.215,(ay-.250)/.165)+.35*(f1-.5);k=mel(k,A(.040,.034,.040),av*ss(1.30,1.10,r_)*.92);k=mel(k,mel(np.broadcast_to(A(.560,.085,.030),(len(V),3)),A(.230,.028,.022),.75*ss(.25,1.,r_)),av*ss(1.02,.86,r_)*.95)
    k=mel(k,A(.110,.075,.055),(1-av)*.55);vn=np.abs(n(5.5,4,71)-.5);dep=dep*(1-.8*ca)-ca*.009*ss(.030,.0,vn)*av+ca*.004*(f2-.5);k=k*(.70+.60*f2)[:,None];k=mel(k,A(.560,.460,.310)*(.7+.5*f2)[:,None],b*.85);c=c*(1-ca[:,None])+k*ca[:,None]
    # cornes, bec, sabots
    po=np.where((lx>.6)&(lz>.40),(lz-.45)/.52,np.where(lx>.15,(lz-.55)/.17,.45));kc=mel(np.broadcast_to(A(.420,.330,.210),(len(V),3)),A(.060,.046,.038),ss(.25,.95,po+.25*(f1-.5)));kc=mel(kc,A(.075,.058,.044),(z<.3)*.95);st=pli((ay*.3+f1*.25+lx*.5+lz*.2)/.030,.2);dep=dep*(1-co)+co*(.006*(f2-.5)-.0035*st);c=c*(1-co[:,None])+(kc*(.72+.55*f2)[:,None])*co[:,None]
    bec=np.maximum(ss(.800,.845,lx+.10*(.12-lz)+.03*(f2-.5))*(lz<.36)*(lz>-.03),ss(.655,.70,lx-.15*(lz+.09))*(lz<=-.0))*(1-gu)*(lx>.6);c=mel(c,A(.105,.080,.056)*(.65+.7*f2)[:,None],bec*.92);dep=dep*(1-.85*bec);c=mel(c,(.018,.013,.010),np.exp(-(np.sqrt((lx-t.nar[0])**2+(ay-t.nar[1])**2+(lz-t.nar[2])**2)/t.nar[3])**4)*.95)
    dj,tj=centres(V/.050,29,.75);bj=ss(.55,.22,dj)*te*cp*(1-bec);dep=dep+.0055*bj;c=c*(1-.25*(1-ss(.55,.22,dj))*te*cp*(1-bec))[:,None]
    return c,dep*F,e*(1-.5*ca)*(1-.85*co)*(1-.85*bec),f*(1-ca)
def tete_(c):                                                    # la face et l'avant de la collerette ont leur texture à part : le cou, juste derrière, ne doit pas la partager
    x,y,z=t.loc(c);d,h,q,_,_=coll(x,y,z);return ((x>.02)&(z>-.30)&~((x>.10)&(z<-.012-.13*(x-.05))))|((h>-.004)&(h<.22)&(q<1.8)&(x>-1.1)&(z>.35))
finit(s,'centrosaurus',peau_,2.93,OUT,H>.0136,tete_,tris=36000,rough=.74,relief=.0026,grain=(115.,200.),iris=(.42,.22,.05),pupille=(1.15,.85),teteuv=1.7,cb=A(-.05,0,0))
