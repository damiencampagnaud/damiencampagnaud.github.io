# Mammuthus columbi, 4 m au garrot. Silhouette, membres et défenses relevés sur le squelette DMNH 1359 dessiné par Asier Larramendi (2016, « M. columbi skeletals », Commons, CC BY 3.0), agrandi de 3,72 à 4 m ; crâne : AMNH, Texas (Commons, CC BY-SA 4.0) ; courbe des défenses vue de face : « Columbian mammoth front » (Commons, CC BY-SA 3.0).
# Supposés : oreilles, longueur et rareté des poils, plis, couleurs.
import sys,os
OUTILS,OUT,H=sys.argv[-3],sys.argv[-2],float(sys.argv[-1]);sys.path[:0]=[os.path.dirname(os.path.abspath(__file__)),OUTILS]
from elephants import *
deux=(1,-1);s=Bete(-.25,7.20,1.25,-.06,4.30,H,2.)
corps=[(.32,3.00,2.45,.22),(.47,3.25,2.10,.45),(.69,3.43,1.80,.68),(.96,3.55,1.56,.80),(1.24,3.62,1.42,.88),(1.51,3.65,1.36,.93),(1.92,3.71,1.45,.95),(2.20,3.81,1.50,.92),(2.47,3.88,1.55,.82),(2.75,3.95,1.63,.68),(3.02,3.99,1.80,.56),(3.28,3.98,2.08,.46),(3.57,3.97,2.42,.40),(3.88,4.00,2.72,.37)]
s.chain([tb(*q) for q in corps],k=.10,n=6);Q=axe([(x,0,(t+b)/2,(t-b)/2) for x,t,b,w in corps],8)
s.chain([(.75,0,3.40,.060),(1.24,0,3.56,.060),(1.85,0,3.635,.060),(2.45,0,3.82,.060),(3.02,0,3.935,.065),(3.60,0,3.905,.06)],k=.09,n=5)      # ligne du dos
for y in deux:
    s.chain([(2.96,y*.28,3.80,.13),(3.02,y*.44,3.42,.22),(3.12,y*.54,2.95,.29),(3.08,y*.54,2.45,.32)],k=.15);s.chain([(2.90,y*.32,3.80,.05),(3.05,y*.62,3.20,.06),(3.14,y*.76,2.95,.06)],k=.08)      # omoplate et son arête
    s.ell((1.16,y*.50,3.24),(.25,.18,.16),k=.13);s.chain([(.88,y*.42,3.05,.33),(.76,y*.49,2.50,.39),(.88,y*.49,1.95,.33)],k=.15);s.ell((.46,y*.24,2.60),(.17,.20,.36),k=.11);s.chain([(1.30,y*.80,3.10,.05),(1.38,y*.80,2.50,.06),(1.36,y*.72,1.95,.07),(1.22,y*.58,1.62,.06)],k=.10);s.ell((1.60,y*.93,2.75),(.16,.10,.50),k=.14,cut=True)      # hanche, pli du flanc, cuisse, fesse
    s.chain([(3.12,y*.26,3.45,.27),(3.55,y*.22,3.42,.27),(3.95,y*.22,3.46,.27)],k=.12);s.chain([(3.20,y*.22,2.60,.24),(3.55,y*.16,2.72,.20),(3.90,y*.16,2.88,.16)],k=.10)      # cou
# ---------- pattes en colonne, au pas
RA,RP=(.44,.37,.275,.245,.200,.182),(.47,.41,.288,.244,.204,.190)
AVG,AVD=((3.12,.44,2.78),(3.04,.55,1.60),(3.20,.53,.66)),((3.08,-.44,2.78),(2.86,-.55,1.62),(2.66,-.53,.66));ARG,ARD=((.86,.40,2.85),(1.12,.50,1.52),(1.12,.50,.62)),((.82,-.40,2.85),(.80,-.50,1.50),(.42,-.50,.62))
for P,R in((AVG,RA),(AVD,RA),(ARG,RP),(ARD,RP)):membre(s,P,R,.12,.6)
for P in(ARG,ARD):s.ell((P[1][0]+.13,P[1][1],P[1][2]+.02),(.17,.18,.20),k=.09)      # rotule
for P,r,av in((AVG,.285,1),(AVD,.285,1),(ARG,.262,0),(ARD,.262,0)):pied(s,P[2][0],P[2][1],r,av,.66,1.08)
s.chain([(-.6,0,-40,40),(7.6,0,-40,40)],k=.01,n=2,cut=True)                      # sol plat
s.chain([(.40,0,3.14,.14),(.21,.01,2.98,.110),(.08,.025,2.72,.078),(.02,.045,2.40,.058),(.0,.06,2.08,.048),(-.01,.07,1.84,.052),(.0,.075,1.58,.062),(.01,.08,1.36,.018)],k=.035,n=6)
# ---------- tête (0 = articulation de la mâchoire) : crâne haut en pointe, front creux, fourreaux des défenses vers le bas
OX,OZ=4.13,3.28;t=Tete(s,(OX,0,OZ),1.,0,0,(0,0));ch=lambda P,**k:s.chain([tuple(p) for p in P],**k)
tete_m(s)
ch([(4.36,0,2.82,.125),(4.46,0,2.66,.085),(4.485,0,2.52,.050),(4.48,0,2.45,.030)],k=.06)      # lèvre du bas, en pointe
D=Defenses(s,[(4.82,.315,2.74,.112),(4.93,.375,2.48,.116),(5.06,.475,2.22,.116),(5.23,.61,1.96,.114),(5.45,.77,1.73,.110),(5.73,.92,1.58,.104),(6.03,1.02,1.51,.097),(6.35,1.03,1.54,.088),(6.63,.94,1.68,.076),(6.84,.77,1.90,.062),(6.93,.57,2.15,.047),(6.89,.38,2.38,.030),(6.81,.24,2.53,.010)])
for y in deux:ch([(4.30,y*.40,2.985,.018),(4.40,y*.36,2.945,.026),(4.52,y*.28,2.89,.030),(4.62,y*.17,2.82,.030),(4.68,y*.04,2.76,.024)],col=GUEULE,k=.018,n=6,cut=True)      # fente de la bouche
TR=[(4.67,3.17,.295,1.12),(4.83,2.89,.268,1.10),(4.97,2.58,.236,1.05),(5.07,2.22,.202,1.),(5.10,1.88,.166,1.),(5.10,1.50,.138,1.),(5.07,1.12,.116,1.),(5.02,.80,.100,1.),(4.95,.56,.090,1.),(4.84,.42,.080,1.),(4.72,.41,.070,1.)]
trompe(s,TR)
ye=dehors(s,4.60,3.42);t.oeil(4.60-OX,ye-.014,3.42-OZ,.050)
ORE={c:oreille_e(s,t,(-.02,dehors(s,4.08,3.62)-.03,.34),y,.92) for y,c in((1,'_G'),(-1,'_D'))}
# ---------- os (mêmes noms que l'ancien modèle pour le jeu)
for q in(('bassin',(.60,0,2.75),(1.75,0,2.70),'',.90),('torse',(1.75,0,2.70),(3.15,0,3.05),'bassin',.95),('cou',(3.40,0,3.25),(3.92,0,3.38),'torse',.60),('tete',(4.13,0,3.40),(4.62,0,3.25),'cou',.48),('trompe1',(4.80,0,2.95),(5.06,0,2.25),'tete',.23),('trompe2',(5.06,0,2.25),(5.10,0,1.60),'trompe1',.18),('trompe3',(5.10,0,1.60),(5.05,0,.95),'trompe2',.14),('trompe4',(5.05,0,.95),(4.78,0,.41),'trompe3',.12),('queue1',(.30,0,3.05),(.02,.05,2.35),'bassin',.12),('queue2',(.02,.05,2.35),(.0,.08,1.40),'queue1',.11)):s.os(*q)
s.os('machoire',(4.12,0,3.05),(4.46,0,2.60),'tete',.17);D.os(s)
for y,c in((1,'_G'),(-1,'_D')):
    s.os('oreille'+c,tuple(ORE[c][0]),tuple(ORE[c][1]),'tete',.12)
    for n,P,pa,r in((('epaule','avantbras','main'),AVG if y>0 else AVD,'torse',(.40,.27,.24)),(('cuisse','jambe','pied'),ARG if y>0 else ARD,'bassin',(.44,.27,.24))):a,b,z=P;s.os(n[0]+c,a,b,pa,r[0]);s.os(n[1]+c,b,(z[0],z[1],.48),n[0]+c,r[1]);s.os(n[2]+c,(z[0]+.03,z[1],.34),(z[0]+.13,z[1],.07),n[1]+c,r[2])
GR,FO,PO_,OC,RO,PL=A(.205,.162,.125),A(.082,.062,.049),A(.400,.305,.205),A(.350,.225,.125),A(.330,.200,.160),A(.060,.030,.016)
def peau(V,N,mat):
    p=reperes_p(s,t,V,N,mat);d=p.d;x,y,z=p.x,p.y,p.z;iv,sa,gu=ss(.35,.65,p.co),ss(.35,.65,p.on),ss(.35,.65,p.gu);nu=(1-iv)*(1-sa)*(1-gu)
    dt=np.stack([d['trompe%d'%i] for i in(1,2,3,4)]);i=dt.argmin(0);at=(i+np.take_along_axis(np.stack([p.a['trompe%d'%k] for k in(1,2,3,4)]),i[None],0)[0])*.68;tr=ss(1.60,1.30,dt.min(0))*np.where(z<2.2,1.,ss(4.66,4.80,x))*ss(.34,.27,p.ay)*(x>4.3);te=ss(3.92,4.14,x)*(1-tr)*ss(1.8,2.1,z)
    lg=np.minimum.reduce([d['avantbras'],d['main'],d['jambe'],d['pied']]);mb=np.maximum(ss(1.55,1.10,lg)*ss(2.0,1.6,z),ss(1.35,1.05,z))*(1-tr)*(1-te)*(x<4.2);qu=ss(1.7,1.2,np.minimum(d['queue1'],d['queue2']))*(x<.26);ore=ss(1.9,1.2,d['oreille'])*(p.lx<.04)*(p.ay>.36)*ss(3.35,3.5,x);co=(1-mb)*(1-tr)*(1-te)*(1-qu)*(1-ore)
    dep,cre,(f0,f1,f2,f3),ro=plis_e(s,t,p,co,mb,tr,te,ore,at,(3.36,3.98),2.75,3.15,(1.58,.62));dep=dep*nu
    c=mel(np.broadcast_to(GR,(len(V),3)),FO,ss(.42,.72,f1)*.55);c=mel(c,FO,ss(2.4,1.6,z)*ss(.1,-.7,N[:,2])*co*.45);ha=ss(.05,.75,N[:,2]+.55*(f1-.5)+.35*(f0-.5));c=mel(c,PO_,ha*ss(2.5,3.4,z)*(1-tr)*.60);c=mel(c,OC,ha*ss(3.0,3.8,z)*ss(.45,.65,f0)*.45)      # gris brun, dos poudré d'ocre
    c=mel(c,OC*.75,mb*ss(.95,.15,z+.5*(f1-.5))*.50);c=mel(c,FO*.8,te*np.exp(-(ro/2.3)**2)*(p.ay>.2)*.70);c=mel(c,RO,ore*ss(.52,.70,f2)*ss(.30,.52,-(p.lx+.10))*.45);c=mel(c,RO,(tr*ss(.60,.72,f2)*ss(.9,.2,at)+te*ss(.61,.72,f2)*ss(.05,-.25,p.lz))*.38);c=mel(c,FO,tr*ss(.0,-.8,N[:,0])*.35)
    # ---- poils rares : sommet du crâne, menton, dos, bout de la queue
    top=te*ss(3.72,3.95,z)+ss(3.55,3.9,x)*ss(4.35,4.1,x)*ss(3.75,3.95,z);men=ss(2.95,2.65,z)*(x>4.25)*(x<4.62)*(p.ay<.22)*(1-tr)*(1-iv);bq=qu*ss(1.98,1.75,z);h=np.clip(.85*top+.75*men+bq+.22*co*ss(.35,.65,f1)+.16*te,0,1)*nu;c=mel(c,PL,np.clip(.85*top+.55*men+.95*bq,0,.95)*(.55+.45*f2))
    c=c*(.70+.40*f2+.24*f3)[:,None]*(1-.56*cre)[:,None];dep=dep+bq*.012*(pli((p.y*1.+x+.05*f1)/.022,.3)-.5)
    m=iv>.02
    if m.any():ci,di=D.ivoire(V,m);c[m]=mel(c[m],ci,iv[m]);dep[m]=np.where(iv[m]>.5,di,dep[m])
    c=mel(c,mel(np.broadcast_to(A(.300,.235,.165),(len(V),3)),A(.170,.125,.085),f2),sa);dep=dep*(1-sa);c=mel(c,A(.075,.034,.030),gu)
    a=te+(z>3.6)*(x>3.6);a=np.clip(a,0,1);return c,dep.astype(np.float32),nu*(.75-.25*te-.35*tr)*(1-.6*bq),np.clip(.9*te+.9*tr+.5*ore,0,1),([(-.30,0,-1),(-.95,0,.25),(0,0,-1)],np.stack([h*(1-a)*(1-bq),h*a*(1-men),h*np.maximum(bq,men*a)],1).astype(np.float32))
finit(s,'columbi',peau,2.75,OUT,H>.0190,lambda c:(c[:,0]>3.85)&(c[:,2]>2.2),tris=34000,rough=.86,ombre=.34,relief=.0024,grain=(64.,140.),iris=(.150,.070,.025),pupille=(1.,1.),teteuv=1.45,cb=A(-.2,0,0),uvang=.80,poil=(75.,.45,.004))
