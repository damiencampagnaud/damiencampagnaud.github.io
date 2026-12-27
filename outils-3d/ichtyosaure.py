# Ichthyosaurus communis, 2 m. Silhouette et crâne relevés sur le squelette dessiné par Red Natters (un jeune, Commons, CC BY-SA 4.0) ; tête plus petite et nageoires avant plus grandes, comme sur l'adulte de Lyme Regis
# du musée de Londres (photo de Gary Todd, Commons, CC0). Os de la queue plié vers le bas, dans le lobe inférieur. Aileron du dos et lobe supérieur : contour connu chez une espèce voisine (Stenopterygius). Couleurs, lèvres et peau lisse : supposées ; dos sombre et ventre clair, comme chez cette voisine.
import sys,os
OUTILS,OUT,H=sys.argv[-3],sys.argv[-2],float(sys.argv[-1]);sys.path[:0]=[os.path.dirname(os.path.abspath(__file__)),OUTILS]
from bipede import *
U=.35;s=Bete(-.03,2.03,.37,-.36,.34,H,U);deux=(1,-1);PX=.003355
px=lambda p:2*(1-(.215+(p-195)/468*.785));pz=lambda y:(125-y)*PX*.9          # point du dessin -> mètres
LG=[(195,78,170,.098),(230,72,176,.124),(260,68,180,.138),(300,66,181,.146),(340,65,181,.143),(380,68,178,.130),(420,78,169,.106),(450,87,157,.082),(480,94,143,.060),(510,98,131,.043),(540,98,122,.031),(570,97,115,.024),(595,96,111,.020),(615,99,112,.014)]
corps=[(1.690,.086,-.092,.056),(1.630,.112,-.112,.080)]+[(px(p),pz(a),pz(b),w) for p,a,b,w in LG];CX,CT,CB,CW=[np.array(q)[::-1] for q in zip(*corps)]
s.chain([tb(*q) for q in corps],k=.02,n=6);ci=lambda x,f:float(np.interp(x,CX,f))
for y in deux:                                                   # muscles : dos, flanc de la queue, épaule
    s.chain([(x,y*.26*ci(x,CW),ci(x,CT)-.50*ci(x,CW),.42*ci(x,CW)) for x in(1.50,1.35,1.20,1.05,.90,.75)],k=.05)
    s.chain([(x,y*.45*ci(x,CW),(ci(x,CT)+ci(x,CB))/2,.62*ci(x,CW)) for x in(.86,.72,.58,.45,.34)],k=.04)
    s.ell((1.44,y*.100,-.075),(.085,.050,.060),k=.05);s.ell((.80,y*.052,-.072),(.050,.030,.034),k=.03)
# ---------- nageoires : contour (longueur, largeur), dans un plan qui contient presque l'avant de l'animal
def poly(P,n=7):P=np.array(P,float);P=np.r_[P[-2:],P,P[:3]];Q=cat([(*p,0,0) for p in P],n)[:,:2];return Q[2*n:-3*n+1]
def signe(P,x,z):
    d=np.full(x.shape,9e9);sg=np.ones(x.shape)
    for a,b in zip(P,np.roll(P,-1,0)):
        v=b-a;L=v@v
        if L<1e-14:continue
        p_,q_=x-a[0],z-a[1];t=np.clip((p_*v[0]+q_*v[1])/L,0,1);d=np.minimum(d,(p_-t*v[0])**2+(q_-t*v[1])**2);c=np.stack([z>=a[1],z<b[1],v[0]*q_>v[1]*p_]);sg*=np.where(c.all(0)|(~c).all(0),-1,1)
    return sg*np.sqrt(d)
def lame(O,Uu,Vv,P,e,k,fin=.45,bord=.030):                       # e : demi-épaisseur à la base ; fin : ce qu'il en reste au bout
    O,Uu=A(*O),A(*Uu);Uu=Uu/np.linalg.norm(Uu);Vv=A(*Vv);Vv=Vv-(Vv@Uu)*Uu;Vv/=np.linalg.norm(Vv);Ww=np.cross(Uu,Vv);P=poly(P);C=O+P[:,:1]*Uu+P[:,1:]*Vv;m=3*k+4*s.h+e
    sl,(X,Y,Z)=s.box(C.min(0)-m,C.max(0)+m);q=[(X-O[0])*w[0]+(Y-O[1])*w[1]+(Z-O[2])*w[2] for w in(Uu,Vv,Ww)];d=signe(P,q[0],q[1]);t=np.clip(q[0]/P[:,0].max(),0,1)
    th=e*(1-(1-fin)*t)*(.30+.70*np.clip(-d/bord,0,1)**.55);s.mix(sl,np.maximum(d,(np.abs(q[2])-th)*.8).astype(np.float32),k,CHAIR)
AVN=[(-.05,.058),(.05,.066),(.12,.058),(.18,.034),(.225,.000),(.258,-.040),(.268,-.066),(.252,-.076),(.20,-.066),(.13,-.056),(.05,-.050),(-.05,-.052)];ARN=[(-.03,.034),(.04,.036),(.085,.018),(.118,-.012),(.132,-.036),(.122,-.043),(.08,-.036),(.03,-.030),(-.03,-.032)]
AVO,ARO=(1.425,.118,-.112),(.795,.052,-.090);AVU,ARU=(-.52,.66,-.54),(-.62,.50,-.60)
for y in deux:
    f=lambda q:(q[0],y*q[1],q[2]);lame(f(AVO),f(AVU),(1,0,.10),AVN,.020,.035);lame(f(ARO),f(ARU),(1,0,.10),ARN,.012,.024)
DO=[(300,80),(322,66),(342,58),(358,41),(369,24),(377,15),(383,18),(385,32),(387,50),(393,66),(405,82)];lame((px(377),0,.10),(0,0,1),(1,0,0),[(pz(b)-.10,px(a)-px(377)) for a,b in DO],.022,.030)
zq=lambda y:pz(103)+(103-y)*PX;QU=[(578,106),(592,95),(608,80),(626,61),(645,46),(661,38),(655,53),(645,73),(640,97),(643,118),(652,137),(665,151),(648,147),(626,132),(606,116),(592,110)]
lame((px(612),0,0),(0,0,1),(1,0,0),[(zq(b),px(a)-px(612)) for a,b in QU],.017,.022,.8,.030)
s.chain([(px(595),0,pz(103.5),.018,.9),(px(615),0,zq(110),.0150,.9),(px(633),0,zq(124),.0105,.9),(px(650),0,zq(139),.006,.9)],k=.014)      # la colonne descend dans le lobe du bas
# ---------- tête
L=.434;t=Tete(s,(1.572,0,-.054),L,0.,.22,(.06,-.050));tx=lambda p:(900-p)/890+.024;tz=lambda y:(385-y)/890
X_=[.0,.10,.20,.30,.40,.50,.60,.70,.80,.90,.955,.985];TO=[.385,.366,.344,.312,.262,.202,.146,.102,.066,.032,.012,-.002];WI=[.200,.192,.180,.160,.126,.092,.071,.058,.049,.042,.037,.032];LI=[-.020,-.012,-.006,-.002,.002,.006,.008,.006,.000,-.013,-.022,-.027]
t.machoires(X_,TO,WI,LI,[(-.02,-.040,-.115,.185),(.10,-.032,-.108,.172),(.22,-.026,-.096,.150),(.36,-.020,-.082,.112),(.50,-.014,-.068,.078),(.65,-.012,-.057,.056),(.80,-.018,-.056,.044),(.90,-.031,-.062,.036),(.950,-.041,-.064,.028)])
for y in deux:
    t.ch([(.02,y*.160,.10,.060),(.10,y*.165,.03,.050),(.24,y*.150,.012,.036)],k=.06);t.ch([(.14,y*.120,.290,.030),(.28,y*.128,.290,.028),(.40,y*.108,.248,.022),(.52,y*.070,.170,.012)],k=.07)      # joue, rebord de l'orbite
    t.ch([(.60,y*.050,.118,.012),(.75,y*.034,.066,.010),(.90,y*.022,.018,.008),(.97,y*.012,-.006,.005)],k=.04);t.ch([(.545,y*.092,.104,.010),(.572,y*.087,.103,.013),(.600,y*.080,.097,.009)],k=.014,cut=True)                      # arête du bec, narine en fente devant l'oeil
t.oeil(.318,.163,.140,.114)
for y in deux:t.ch([(.150,y*.130,.215,.046),(.158,y*.140,.140,.048),(.180,y*.138,.062,.040)],k=.05);t.ch([(.200,y*.128,.262,.030),(.150,y*.130,.215,.040)],k=.05)      # joue pleine derrière l'oeil
t.dents(list(np.linspace(.955,.42,24)),list(np.linspace(.930,.42,23)),.040,.0095,5)
s.chain([(*t.w(.30,0,-.075),.052*L,1.9),(*t.w(.05,0,-.060),.075*L,1.9),(*t.w(-.20,0,-.10),.09*L,1.6)],k=.10*L)                      # gorge
# ---------- os
for q in(('tronc',(1.18,0,0),(1.56,0,0),'',.150),('corps1',(1.10,0,0),(.82,0,0),'tronc',.140),('corps2',(.82,0,.01),(.56,0,.03),'corps1',.090),('corps3',(.56,0,.04),(.30,0,.06),'corps2',.050),('caudale',(.27,0,.065),(.06,0,.065),'corps3',.050)):s.os(*q)
s.os('tete',tuple(t.w(.02,0,.16)),tuple(t.w(.95,0,.02)),'tronc',.062);s.os('machoire',tuple(t.w(.06,0,-.050)),tuple(t.w(.92,0,-.055,True)),'tete',.034);s.os('mandibule',tuple(t.w(.14,.11,-.065,True)),tuple(t.w(.85,.036,-.050,True)),'machoire',.038,True);s.os('joue',tuple(t.w(.12,.13,.10)),tuple(t.w(.92,.036,.020)),'tete',.036,True)
for n,o,u_,l,r,pa in(('avant',AVO,AVU,.26,.052,'tronc'),('arriere',ARO,ARU,.13,.030,'corps1')):d=A(*u_)/np.linalg.norm(A(*u_));s.os(n,tuple(A(*o)-d*.02),tuple(A(*o)+d*l),pa,r,True)
SOM,MOY,CLA,TAC=A(.010,.017,.025),A(.046,.062,.072),A(.560,.530,.455),A(.010,.014,.019)
def peau_i(V,N,mat):
    n_=len(V);x,y,z=V.T;gu=mat[:,0];pe=1-gu;n=lambda q,oc=3,gr=1:fbm(V*q,oc,gr);lx,ly,lz=t.loc(V);te=ss(.0,.10,lx);ht=np.interp(x,CX,CT);hb=np.interp(x,CX,CB);ht=ht*(1-te)+te*(-.054+L*np.interp(lx,X_,TO));hb=hb*(1-te)+te*(-.054-.085*L);h=np.clip((z-hb)/(ht-hb),0,1.6)
    ail=ss(1.10,1.35,h)+ss(.20,.10,x);bw=np.interp(x,CX,CW);nag=np.clip(ss(1.12,1.45,np.abs(y)/bw)*(x<1.55)+ss(.03,-.10,h)*(np.abs(y)>.05)*(x<1.5),0,1);f1,f2,f3,f4=n(3.2,4,1),n(11,4,5),n(38,3,3),n(1.6,3,8)
    hh=.62*h+.38*(.5+.5*N[:,2])+.30*(f1-.5)+.10*(f2-.5);nm=ss(.0,.9,nag+.5*(f2-.5));hh=hh*(1-nm)+nm*(.60+.42*N[:,2]+.12*(f2-.5));hh=np.maximum(hh,np.clip(ail,0,1)*(.80+.3*(f2-.5)))
    col=mel(np.broadcast_to(CLA,(n_,3)),MOY,ss(.30,.56,hh));col=mel(col,SOM,ss(.52,.92,hh));col=mel(col,TAC,ss(.56,.68,n(7,4,21))*ss(.55,.80,hh)*.75);col=mel(col,MOY*1.35,ss(.60,.72,n(16,3,33))*ss(.45,.75,hh)*.45)      # dos sombre marbré
    col=mel(col,MOY*.9,ss(.60,.70,n(9,3,41))*ss(.40,.20,hh)*.35);cs=ss(.66,.70,fbm(V*A(9,40,40),3,60))*ss(.35,.6,hh);col=mel(col,CLA*.7,cs*.16)                                    # taches légères du ventre, griffures
    ex,ey,ez,er=t.ye;col=mel(col,TAC,te*np.exp(-(np.hypot((lx-ex)/1.35,lz-ez)/(er*1.02))**4)*.45*pe);col=mel(col,TAC,te*np.exp(-(np.sqrt((lx-.572)**2+(np.abs(ly)-.088)**2+(lz-.102)**2)/.018)**4)*pe)
    col=col*(.72+.38*f2+.20*f3)[:,None];lv=mel(np.broadcast_to(A(.40,.17,.15),(n_,3)),(.12,.03,.03),ss(.40,.18,lx));col=mel(col,lv*(.8+.4*f2)[:,None],ss(.3,.7,gu))
    ray=np.sin((x*.80+z*.5)*2*np.pi/.017+3*f2)*nag*.6;pls=pli((x+.03*f1)/.032,.16)*ss(.30,.05,h)*(1-te)*(x>.9)*(1-nag);dep=.0016*(f2-.5)+.0007*(f3-.5)+.0004*ray-.0010*pls;return col,(dep*pe).astype(np.float32),(.22+.25*nag)*pe,np.ones(n_)
finit(s,'ichtyosaure',peau_i,1.0,OUT,H>.0041,lambda c:c[:,0]>1.55,tris=22000,rough=.50,relief=.0014,grain=(70.,150.),ombre=.18,iris=(.27,.17,.055),pupille=(1.,1.),dents=(.62,.55,.42),teteuv=1.7,cb=A(-.10,0,0))
