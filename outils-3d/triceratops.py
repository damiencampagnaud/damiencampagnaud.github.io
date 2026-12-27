# Triceratops, 8,5 m. Corps et pattes : squelette de Triceratops prorsus dessiné pour O. C. Marsh (Commons, domaine public), queue tenue plus droite ; crâne de profil et de face : planches de Hatcher, Marsh et Lull 1907 (Commons, domaine public et CC BY 2.0) ; collerette aussi comparée au crâne TMP 1982.006.0001 (photo C. Woodrich, CC BY-SA 4.0).
# Collerette pleine, en selle, bordée de petits os ; deux longues cornes au-dessus des yeux, une courte sur le nez ; pointes des joues ; bec crochu sans dents ; 5 doigts devant (3 sabots), 4 derrière. Grandes écailles à plusieurs côtés, certaines à pointe : empreintes de peau (Bell et al., Commons, CC BY 4.0). Étui des cornes, couleurs et chairs : des choix.
import sys,os
OUTILS,OUT,H=sys.argv[-3],sys.argv[-2],float(sys.argv[-1]);sys.path[:0]=[os.path.dirname(os.path.abspath(__file__)),OUTILS]
from bipede import *
U=2.2;s=Bete(-.20,8.72,1.02,-.04,3.36,H,U);deux=(1,-1);PLAQ,CORNE=(0,1,0),(0,0,1)
corps=[(-.08,.98,.93,.024),(.25,1.17,1.01,.060),(.7,1.44,1.13,.112),(1.2,1.78,1.24,.185),(1.7,2.15,1.33,.275),(2.1,2.47,1.38,.380),(2.5,2.76,1.36,.520),(2.95,2.98,1.24,.660),(3.5,3.11,1.13,.760),(4.1,3.15,1.05,.820),(4.7,3.08,1.05,.805),(5.2,2.93,1.12,.720),(5.6,2.76,1.21,.620),(6.0,2.58,1.29,.520),(6.4,2.44,1.38,.430),(6.75,2.34,1.50,.350),(7.05,2.24,1.62,.270)]
s.chain([tb(x,t,b,w) for x,t,b,w in corps],k=.12,n=6);Q=axe([(x,0,(t+b)/2,(t-b)/2) for x,t,b,w in corps[:-1]],8)
for y in deux:
    s.chain([(6.1,y*.20,2.30,.18),(5.2,y*.27,2.62,.20),(4.3,y*.28,2.82,.20),(3.3,y*.26,2.78,.19),(2.4,y*.18,2.42,.15),(1.4,y*.10,1.72,.09)],k=.16)                   # muscles du dos et de la queue
    s.chain([(3.62,y*.52,2.46,.28),(3.05,y*.54,2.44,.32),(2.55,y*.40,2.22,.25)],k=.20);s.chain([(2.9,y*.38,1.95,.34),(2.2,y*.26,1.82,.25),(1.4,y*.14,1.52,.14)],k=.20)       # hanches larges, muscle de la queue
    s.chain([(5.05,y*.62,2.42,.16),(5.55,y*.60,2.06,.23),(5.92,y*.48,1.68,.26)],k=.18);s.ell((6.08,y*.22,1.46),(.30,.26,.26),k=.18)                                  # omoplate, poitrine
ARG,ARD=((3.05,.46,2.18),(3.44,.63,1.32),(3.12,.60,.46)),((3.05,-.46,2.18),(3.16,-.63,1.28),(2.70,-.60,.48))
AVG,AVD=((5.90,.46,1.66),(5.58,.66,1.06),(5.66,.56,.38)),((5.90,-.46,1.66),(5.78,-.67,1.04),(6.02,-.56,.38))
RP,RA=(.60,.52,.320,.280,.232,.225),(.38,.32,.225,.215,.180,.172)
for P,R in((ARG,RP),(ARD,RP),(AVG,RA),(AVD,RA)):s.membre(P,R)
def pied_(c,cap,r,D,h):                                          # pied en colonne : coussin, doigts courts, sabots arrondis (h : quels doigts en ont un)
    x,y,_=c;sg=np.sign(y);s.chain([(x,y,.38,r*.88),(x+.02,y,.21,r*.96),(x+.05*math.cos(cap),y,.13,r*1.04)],k=.05,n=4);s.ell((x+.03,y,.090),(r*1.12,r*1.07,.110),k=.05)
    for i,a in enumerate(D):
        a=cap+sg*math.radians(a);d=A(math.cos(a),math.sin(a),0);p=lambda v,z,q:(x+.03+d[0]*r*v,y+d[1]*r*v,z,q);e=1. if i in h else .78;s.chain([p(.60,.135,r*.40*e),p(1.02,.118,r*.37*e),p(1.26*e+.02,.092,r*.34*e)],k=.035,n=4)
        if i in h:s.ell(p(1.42,.052,0)[:3],(r*.36,r*.36,.086),CORNE,.010)
        else:s.ell(p(1.10,.075,0)[:3],(r*.24,r*.24,.072),k=.03)
pied_(ARG[2],.06,.255,(-48,-16,15,46),(0,1,2,3));pied_(ARD[2],-.06,.255,(-48,-16,15,46),(0,1,2,3));pied_(AVG[2],.22,.200,(-62,-28,4,38,70),(0,1,2));pied_(AVD[2],-.22,.200,(-62,-28,4,38,70),(0,1,2))
# ---------- crâne (1 = du bout du bec à l'articulation de la mâchoire)
t=Tete(s,(7.24,0,1.62),1.29,.30,.16,(.02,-.10));L=t.L
X=(.0,.10,.20,.30,.42,.55,.68,.80,.88,.93);TO=(.400,.430,.425,.405,.390,.385,.385,.375,.310,.215);WI=(.235,.250,.240,.212,.186,.164,.142,.108,.078,.050);LI=(-.062,-.034,-.006,.008,.012,.014,.022,.028,.022,.012)
t.machoires(X,TO,WI,LI,[(-.02,-.070,-.205,.150),(.10,-.042,-.222,.168),(.22,-.014,-.212,.164),(.36,-.006,-.194,.144),(.52,-.004,-.178,.118),(.66,.002,-.162,.090),(.78,.008,-.128,.064),(.86,.006,-.086,.042),(.895,.000,-.050,.026)])
PH,RH=np.radians((0,30,48,61,75,91,109,123,134,150,180)),(.500,.545,.615,.680,.675,.622,.583,.549,.495,.470,.440);NO=[math.radians(13.9*i) for i in range(10)]      # collerette : bord en fonction de l'angle ; un os au milieu, neuf de chaque côté
def coll(x,y,z):                                                 # -> distance au bord, hauteur au-dessus de la selle, place du centre (0) au bord (1), petit os du bord
    dx,dz=x+.05,z-.36;p,h=-.89*dx+.456*dz,.456*dx+.89*dz;y=np.abs(y);w=ss(.10,.60,p);g=w*2.14*y+(1-w)*1.02*y/np.sqrt(y*y+.012);ph=np.arctan2(y,p-.32);r=np.hypot(y,p-.32);b=np.max([np.maximum(0,1-(np.abs(ph-a)/.105)**1.6) for a in NO],0);R=np.interp(ph,PH,RH)*(1+.060*b)
    q=r/R;h=h+w*1.07*y*y+(1-w)*1.02*(np.sqrt(y*y+.012)-.1095)-.050*ss(.70,1.,q)*ss(2.3,1.6,ph)+.035*np.exp(-((q-.62)/.20)**2)*ss(2.3,1.6,ph);return r-R,h/np.sqrt(1+g*g),q,b*ss(.90,.97,q)
I=[slice(None)]*3;co_=np.array([t.w(a,b,c) for a in(-.95,.15) for b in(-.75,.75) for c in(-.25,.92)]);I=[slice(*np.searchsorted(s.ax[i],(co_[:,i].min(),co_[:,i].max()))) for i in range(3)];G=np.meshgrid(*[s.ax[i][I[i]] for i in range(3)],indexing='ij')
d,h,q,b=coll(*t.loc(np.stack([e.ravel() for e in G],1).astype(np.float32)));ep=(.036-.008*ss(.2,.8,q)+.010*ss(.80,.95,q)+.010*b)*np.sqrt(np.clip(1-np.clip(q,0,1.2)**10,.06,1));s.mix(tuple(I),(np.maximum(np.abs(h)-ep,d*.75)*L).reshape(G[0].shape).astype(np.float32),.075,PLAQ)
for y in deux:
    t.ch([(.02,y*.200,.14,.100),(.14,y*.205,.08,.090),(.30,y*.182,.050,.070),(.46,y*.156,.045,.048)],k=.07);t.ch([(.13,y*.205,.20,.075),(.085,y*.285,.07,.056),(.055,y*.345,-.030,.036)],k=.055);t.ch([(.062,y*.330,-.005,.034),(.044,y*.372,-.075,.018),(.036,y*.388,-.104,.006)],CORNE,.012,6)      # joue, pointe de la joue
    t.ch([(.055,y*.205,.405,.046),(.125,y*.228,.426,.036),(.205,y*.224,.412,.030),(.272,y*.202,.350,.024)],k=.045)                                                       # arcade
    t.ch([(.085,y*.165,.420,.112),(.135,y*.190,.510,.104)],k=.07);t.ch([(.128,y*.186,.500,.100),(.200,y*.226,.630,.086),(.300,y*.282,.770,.066),(.400,y*.334,.890,.046),(.490,y*.372,.970,.026),(.548,y*.392,1.005,.008)],CORNE,.016,8)      # cornes
    t.el((.660,y*.166,.215),(.120,.030,.085),k=.06,cut=True);t.ch([(.780,y*.128,.215,.017),(.812,y*.118,.190,.026),(.836,y*.104,.155,.016)],k=.016,cut=True)               # creux du museau, narine
    t.ch([(.42,y*.080,.372,.030),(.55,y*.072,.368,.030),(.68,y*.062,.370,.030)],k=.04)
t.ch([(.740,0,.350,.078),(.810,0,.405,.066)],k=.05);t.ch([(.800,0,.395,.064),(.865,0,.460,.048),(.920,0,.520,.028),(.955,0,.562,.008)],CORNE,.014,7)                        # corne du nez
t.ch([(.840,0,.185,.088,.62),(.915,0,.110,.066,.50),(.945,0,.030,.042,.50),(.950,0,-.030,.022,.55),(.944,0,-.062,.008)],CORNE,.030,6)                                   # bec crochu
t.nar=(.812,.108,.190,.024);t.ore=(-.035,.262,.21,.020);t.oeil(.168,.256,.312,.043);t.dents([],[],.02,.008)
s.chain([(*t.w(.34,0,-.110),.095*L,1.5),(*t.w(.10,0,-.08),.150*L,1.35),(*t.w(-.10,0,.02),.210*L,1.1),(*t.w(-.26,0,.12),.260*L,1.0)],k=.09*L)                             # gorge et nuque
# ---------- os
for n in(('bassin',(2.75,0,2.15),(3.75,0,2.10),'',.80),('torse',(3.75,0,2.10),(5.85,0,2.00),'bassin',.80),('queue1',(2.45,0,2.05),(1.65,0,1.75),'bassin',.50),('queue2',(1.65,0,1.75),(.85,0,1.38),'queue1',.32),('queue3',(.85,0,1.38),(-.05,0,.96),'queue2',.20),('cou1',(6.00,0,1.93),(6.45,0,1.90),'torse',.52),('cou2',(6.45,0,1.90),(6.92,0,1.88),'cou1',.42),('tete',tuple(t.w(.02,0,.20)),tuple(t.w(.90,0,.16)),'cou2',.33)):s.os(*n)
s.os('machoire',tuple(t.w(.06,0,-.11)),tuple(t.w(.86,0,-.06,True)),'tete',.135);s.os('mandibule',tuple(t.w(.14,.12,-.10,True)),tuple(t.w(.78,.05,-.07,True)),'machoire',.150,True);s.os('joue',tuple(t.w(.12,.14,.07)),tuple(t.w(.86,.06,.07)),'tete',.155,True)
s.os('collerette',tuple(t.w(-.12,0,.40)),tuple(t.w(-.72,0,.70)),'tete',.26);s.os('bouclier',tuple(t.w(-.22,.36,.10)),tuple(t.w(-.72,.46,.44)),'tete',.26,True);s.os('corne',tuple(t.w(.10,.17,.42)),tuple(t.w(.54,.39,1.0)),'tete',.18,True)
for g,P,noms,pa,r in(('_G',AVG,('bras','avantbras','main'),'torse',(.36,.23,.20)),('_D',AVD,('bras','avantbras','main'),'torse',(.36,.23,.20)),('_G',ARG,('cuisse','jambe','pied'),'bassin',(.54,.30,.26)),('_D',ARD,('cuisse','jambe','pied'),'bassin',(.54,.30,.26))):
    a,b,c=P;s.os(noms[0]+g,a,b,pa,r[0]);s.os(noms[1]+g,b,(c[0],c[1],.32),noms[0]+g,r[1]);s.os(noms[2]+g,(c[0],c[1],.17),(c[0]+.25,c[1],.07),noms[1]+g,r[2])
C=((.190,.185,.115),(.062,.068,.050),(.034,.040,.032),(.250,.170,.080),(.560,.500,.340));base=peau(s,t,Q,C,dict(c0=.90,c1=.56,ecaille=.013,cou=.055,museau=.10,plis=1.5))
def peau_(V,N,mat):
    gu,ca,co=mat.T;co=np.clip(co,0,1);c,dep,e,f=base(V,N,np.stack([gu,0*gu,0*gu],1));lx,ly,lz=t.loc(V);n=lambda q,o=3,g=1:fbm(V*q,o,g);f1,f2=n(7,3,61),n(24,3,62);ay=np.abs(ly);cp=(1-np.clip(ca*1.4,0,1))*(1-co)*(1-gu);x,y,z=V.T
    te=ss(-.12,.0,lx)*ss(-.5,-.3,lz);fl=cp*(1-te)*ss(.55,.80,z)*ss(1.0,1.35,z+.2*(f1-.5));d1,t1=centres(V/.085,23,.75);b1=ss(.56,.22,d1);dep=dep+.017*b1*cp*(1-te)*(.35+.65*fl);c=c*(1-.50*(1-b1)*fl)[:,None]                      # grandes écailles à plusieurs côtés
    d2,t2=centres(V/.40,31,.75);g2=(t2>.25)*fl*ss(-.1,.9,x-.4);dep=dep+(.012*ss(.22,.17,d2)+.022*ss(.17,.0,d2))*g2;c=mel(c,A(.330,.235,.130)*(.7+.6*f2)[:,None],g2*ss(.23,.18,d2)*.55);c=mel(c,A(.10,.07,.05),g2*ss(.06,.0,d2)*.5)          # les plus grandes portent une pointe
    # collerette : peau tendue, taches en couronne, petits os au bord
    d,h,q,b=coll(lx,ly,lz);ca=ca*ss(.115,.085,np.abs(h))*ss(1.16,1.08,q);av=ss(-.2,.4,h/.04);ph=np.arctan2(ay,-.89*(lx+.05)+.456*(lz-.36)-.32);k=mel(np.broadcast_to(A(*C[0]),(len(V),3)),A(.520,.170,.050),av*ss(.96,.70,q)*ss(.05,.32,q)*.85);k=mel(k,A(.022,.060,.056),av*ss(.62,.25,np.hypot((q-.66)/.24,((ph/.485)%1-.5)/.62)+.35*(f1-.5))*ss(2.3,1.9,ph)*.88)
    k=mel(k,A(.070,.052,.038),(1-av)*.55);vn=np.abs(n(5.5,4,71)-.5);dep=dep*(1-.8*ca)-ca*.010*ss(.030,.0,vn)*av+ca*.004*(f2-.5);k=k*(.70+.60*f2)[:,None];k=mel(k,A(.400,.320,.210)*(.7+.5*f2)[:,None],b*.85);c=c*(1-ca[:,None])+k*ca[:,None]
    # cornes, bec, sabots
    r_=np.hypot(lx-.16,lz-.52)/.62;po=np.where(lz>.42,np.where(lx<.62,r_,(lz-.42)/.14),.35);kc=mel(np.broadcast_to(A(.250,.190,.120),(len(V),3)),A(.040,.032,.027),ss(.30,.95,po+.25*(f1-.5)));kc=mel(kc,A(.052,.041,.032),(z<.3)*.95);st=n(1,1,1)*0+pli((ay*.3+f1*.25+lx*.5+lz*.2)/.030,.2);dep=dep*(1-co)+co*(.006*(f2-.5)-.0035*st);c=c*(1-co[:,None])+(kc*(.72+.55*f2)[:,None])*co[:,None]
    bec=np.maximum(ss(.800,.845,lx+.10*(.12-lz)+.03*(f2-.5))*(lz<.36)*(lz>-.03),ss(.655,.70,lx-.15*(lz+.09))*(lz<=-.0))*(1-gu)*(1-co*.0)*(lx>.6);c=mel(c,A(.075,.058,.042)*(.65+.7*f2)[:,None],bec*.92);dep=dep*(1-.85*bec);c=mel(c,(.018,.013,.010),np.exp(-(np.sqrt((lx-t.nar[0])**2+(ay-t.nar[1])**2+(lz-t.nar[2])**2)/t.nar[3])**4)*.95)
    dj,tj=centres(V/.050,29,.75);bj=ss(.55,.22,dj)*te*cp*(1-bec);dep=dep+.0055*bj;c=c*(1-.25*(1-ss(.55,.22,dj))*te*cp*(1-bec))[:,None]
    return c,dep,e*(1-.5*ca)*(1-.85*co)*(1-.85*bec),f*(1-ca)
def tete_(c):                                                    # la face et l'avant de la collerette ont leur texture à part : le cou, juste derrière, ne doit pas la partager
    x,y,z=t.loc(c);d,h,q,_=coll(x,y,z);return ((x>.02)&(z>-.30)&~((x>.10)&(z<-.012-.13*(x-.05))))|((h>-.004)&(h<.085)&(q<1.12)&(x>-1.))
finit(s,'triceratops',peau_,4.25,OUT,H>.0190,tete_,tris=36000,rough=.74,relief=.0036,grain=(80.,140.),iris=(.34,.19,.06),pupille=(1.15,.85),teteuv=1.7,cb=A(-.06,0,0))
