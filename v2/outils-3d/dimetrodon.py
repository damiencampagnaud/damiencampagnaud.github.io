# Dimetrodon. Unités : mètres, x vers l'avant, y à gauche, z vers le haut.
# Usage : Blender -b -P dimetrodon.py -- <dossier outils-3d> <dossier de sortie> <finesse de la grille>
# Crâne : photo Commons « Dimetrodon skeleton.jpg ». Voile : Rega et al. 2012 (peau arrêtée bien avant le bout des épines ; la hauteur exacte est un choix).
# Écailles : empreintes de Bromacker (2025), rectangulaires sous le ventre, hexagonales sur les pattes.
import sys
OUTILS,OUT,H=sys.argv[-3],sys.argv[-2],float(sys.argv[-1]);BROUILLON=H>.0085;TRIS,TN,QUAL=25000,1536,72
sys.path.insert(0,OUTILS)
from sculpte import *
T0=time.time()
GUEULE,VOILE=(1,0,0),(0,1,0);CHAIR=(0,0,0)                      # numéros de matière
s=S(-.08,4.68,.66,-.03,2.28,H);s.o[1]=-.66;s.n[1]=int(1.32/H);s.ax[1]=s.o[1]+H*np.arange(s.n[1],dtype=np.float32);s.d=np.full(s.n,9.,np.float32);s.c=np.zeros(s.n+[3],np.float32)
def chain(P,col=CHAIR,k=.05,n=6,cut=False):                     # comme S.chain, mais chaque tronçon ne calcule que son voisinage
    P=[tuple(p)+((1.,) if len(p)==4 else ()) for p in P];Q=cat(P,n);R=Q[:,3]*np.maximum(1,Q[:,4]);m=k+R.max()+3*H
    sl,(X,Y,Z)=s.box(Q[:,:3].min(0)-m,Q[:,:3].max(0)+m);d=np.full((X.shape[0],Y.shape[1],Z.shape[2]),9.,np.float32)
    if not d.size:return
    ax=[X.ravel(),Y.ravel(),Z.ravel()]
    for a,b,ra,rb in zip(Q[:-1],Q[1:],R[:-1],R[1:]):
        g=k+max(ra,rb)+3*H;lo=np.minimum(a[:3],b[:3])-g;hi=np.maximum(a[:3],b[:3])+g;q=tuple(slice(*np.searchsorted(ax[i],(lo[i],hi[i]))) for i in range(3))
        x,y,z=X[q[0]],Y[:,q[1]],Z[:,:,q[2]];v=b[:3]-a[:3];L=float(v@v)+1e-12;t=np.clip(((x-a[0])*v[0]+(y-a[1])*v[1]+(z-a[2])*v[2])/L,0,1)
        r=np.maximum(a[3]+t*(b[3]-a[3]),1e-4);w=a[4]+t*(b[4]-a[4]);e=np.sqrt((x-a[0]-t*v[0])**2+((y-a[1]-t*v[1])/w)**2+(z-a[2]-t*v[2])**2)-r
        d[q]=np.minimum(d[q],e*np.minimum(1,w))
    s.mix(sl,d,k,col,cut)
ell=lambda c,r,col=CHAIR,k=.05,rot=None,cut=False:s.ell(c,r,col,k,rot,cut)
tb=lambda x,t,b,hw,y=0.:(x,y,(t+b)/2,(t-b)/2,hw/((t-b)/2))       # station : haut, bas, demi-largeur
deux=(1,-1)
# ---------- tronc et queue (la queue ondule un peu)
QY=lambda x:.13*float(1-ss(0,1.7,x))*math.sin((1.7-min(x,1.7))*1.75)
Yq=lambda x:QY(float(x))
corps=[(.0,.655,.635,.010),(.25,.672,.618,.026),(.55,.70,.602,.045),(.9,.738,.582,.066),(1.25,.785,.556,.088),(1.55,.832,.532,.112),(1.8,.885,.512,.142),(2.0,.925,.49,.172),(2.2,.968,.466,.205),(2.45,1.004,.428,.25),(2.75,1.03,.398,.28),(3.02,1.04,.398,.276),(3.25,1.046,.43,.246),(3.42,1.05,.468,.212),(3.58,1.07,.53,.172),(3.72,1.11,.615,.148),(3.86,1.145,.7,.128),(3.98,1.15,.78,.112)]
chain([tb(x,t,b,w,Yq(x)) for x,t,b,w in corps],k=.05,n=6)
for y in deux:
    chain([(3.72,y*.045,1.075,.045),(3.4,y*.07,1.035,.06),(3.0,y*.08,1.0,.068),(2.5,y*.08,.985,.068),(2.1,y*.07,.93,.06),(1.75,y*.05,.845,.045)],k=.06)          # longs muscles du dos, au pied de la voile
    chain([(1.95,y*.10+Yq(1.95),.62,.075),(1.6,y*.07+Yq(1.6),.645,.058),(1.2,y*.045+Yq(1.2),.645,.04)],k=.07)                                              # muscle de la queue vers la cuisse
    ell((3.46,y*.155,.86),(.12,.065,.17),k=.07,rot=[[.97,0,.25],[0,1,0],[-.25,0,.97]])                                                                # omoplate
    ell((3.42,y*.1,.56),(.16,.1,.1),k=.08)                                                                                                            # pectoraux
    ell((2.17,y*.12,.8),(.17,.085,.15),k=.08)                                                                                                         # bassin
    chain([(3.95,y*.06,1.09,.05),(3.75,y*.085,1.0,.052),(3.55,y*.13,.88,.05)],k=.05)                                                                       # muscle du cou
# ---------- pattes : semi-écartées, en marche (diagonales opposées)
OS=[]
def membre(nom,P,R,k=.06):                                       # P : attache, coude ou genou, poignet ou cheville
    a,b,c=[A(*p) for p in P];r=R;out=A(0,np.sign(a[1]),0)
    m=lambda p,q,t:p+(q-p)*t
    chain([(*a,r[0]),(*m(a,b,.45),r[1]),(*b,r[2])],k=k,n=5)
    chain([(*b,r[2]),(*m(b,c,.3),r[3]),(*m(b,c,.7),r[4]),(*c,r[5])],k=.03,n=5)
    ell(tuple(b+out*.012),(r[2]*.95,r[2]*.8,r[2]*.9),k=.03)
    mu=m(a,b,.42);chain([(*(m(a,b,.1)+A(-.055,0,.02)),r[1]*.6),(*(mu+A(-.066,0,-.012)),r[1]*.74),(*(m(a,b,.9)+A(-.02,0,0)),r[2]*.6)],k=.05,n=4)       # triceps ou ischio-jambiers
    mu=m(b,c,.3);chain([(*m(b,c,.02),r[2]*.6),(*(mu+out*.03+A(-.022,0,.01)),r[3]*.74),(*m(b,c,.75),r[4]*.6)],k=.022,n=4)
    mu=m(a,b,.45);chain([(*(m(a,b,.12)+A(.05,0,.03)),r[1]*.62),(*(mu+A(.052,0,.02)+out*.01),r[1]*.66),(*(m(a,b,.92)+A(.012,0,.005)),r[2]*.55)],k=.03,n=4)       # biceps ou quadriceps
GRIFFES=[]
def pied(nom,c,l,cap,larg,L=(.62,.8,.95,1.,.72)):                 # cinq doigts, le 4e le plus long ; cap : direction du pied
    sg=np.sign(c[1]);x0,y0=c[0],c[1];u=lambda a:(math.cos(cap+sg*a),math.sin(cap+sg*a));f=u(0)
    chain([(x0,y0,.105,larg*.78),(x0+f[0]*.05,y0+f[1]*.05,.06,larg*.9,1.),(x0+f[0]*.1,y0+f[1]*.1,.043,larg*.72,1.25)],k=.03,n=5)
    ell((x0-f[0]*.012,y0-f[1]*.012,.036),(larg*.72,larg*.72,.036),k=.035)
    for i in range(5):
        a=math.radians((-34,-15,3,21,46)[i]);d=u(a);t=((-1.15,-.55,0,.55,1.05)[i])*larg*.8;bx,by=x0+f[0]*.085-f[1]*t*sg,y0+f[1]*.085+f[0]*t*sg;q=l*L[i];p=lambda v,z,r:(bx+d[0]*v*q,by+d[1]*v*q,z,r)
        chain([p(-.1,.045,.027),p(.18,.043,.024),p(.36,.05,.0255),p(.56,.037,.0215),p(.72,.038,.023),p(.95,.022,.017)],k=.014,n=4)
        GRIFFES.append((nom,A(*p(.9,.028,0)[:3]),A(d[0],d[1],0),.052*(.85+.25*L[i]),.0135))
AVG=((3.50,.165,.70),(3.47,.415,.455),(3.71,.465,.12));AVD=((3.45,-.165,.70),(3.29,-.41,.50),(3.33,-.475,.125))
ARG=((2.19,.13,.70),(2.27,.42,.45),(1.93,.47,.13));ARD=((2.17,-.13,.70),(2.47,-.40,.475),(2.30,-.465,.13))
RA=(.125,.098,.07,.07,.05,.046);RP=(.15,.122,.078,.076,.051,.048)
for P,R,n,cap,l,la in((AVG,RA,'main_G',.10,.17,.062),(AVD,RA,'main_D',-.22,.17,.062),(ARG,RP,'pied_G',.22,.185,.064),(ARD,RP,'pied_D',-.12,.185,.064)):
    membre(n,P,R);pied(n,P[2],l,cap,la)
# ---------- crâne : haut, étroit, bosse du maxillaire, encoche devant les canines
chain([tb(3.90,1.135,.80,.112),tb(3.98,1.165,.885,.118),tb(4.05,1.19,.945,.108),tb(4.13,1.212,.972,.092),tb(4.21,1.208,.962,.082),tb(4.29,1.2,.94,.075),tb(4.37,1.172,.918,.067),tb(4.44,1.136,.928,.058),tb(4.505,1.088,.945,.050),tb(4.545,1.036,.952,.036)],k=.035,n=7)
LX=(4.06,4.13,4.2,4.28,4.345,4.39,4.425,4.46,4.5,4.54,4.562);LZ=(.972,.972,.962,.943,.926,.924,.948,.957,.948,.95,.957);LY=(.092,.085,.078,.072,.069,.067,.060,.056,.052,.036,.0)          # lèvre du haut
MX=(4.04,4.12,4.2,4.3,4.4,4.47,4.515,4.542);MZ=(.925,.905,.882,.848,.805,.782,.768,.762);MY=(.092,.084,.075,.066,.06,.056,.044,.0)                                                        # lèvre du bas
chain([tb(3.90,1.0,.735,.108),tb(4.0,.955,.742,.104),tb(4.1,.92,.752,.09),tb(4.2,.888,.756,.077),tb(4.3,.85,.738,.068),tb(4.4,.806,.706,.062),tb(4.47,.782,.686,.058),tb(4.525,.762,.692,.042)],k=.03,n=6)
chain([(4.0,0,.955,.045),(4.12,0,.945,.052),(4.28,0,.91,.042),(4.42,0,.872,.03),(4.52,0,.86,.02)],GUEULE,.018,cut=True)                                                                  # la gueule est creuse
for y in deux:
    chain([(x,y*w*.97,z+.012,.0165) for x,w,z in zip(LX,LY,LZ)],k=.024,n=4);chain([(x,y*w,z-.013,.016) for x,w,z in zip(MX,MY,MZ)],k=.014,n=4)
    chain([(x,y*w*.8,z+.010,.0135) for x,w,z in zip(LX[1:],LY[1:],LZ[1:])],GUEULE,.008,n=4);chain([(x,y*w*.8,z-.008,.0135) for x,w,z in zip(MX[1:],MY[1:],MZ[1:])],GUEULE,.008,n=4)     # gencives
    ell((4.0,y*.088,1.02),(.075,.045,.11),k=.05);ell((3.985,y*.085,.86),(.08,.04,.09),k=.04)                                                                                          # muscles qui ferment la mâchoire
    chain([(4.0,y*.09,1.112,.024),(4.07,y*.084,1.155,.022),(4.12,y*.079,1.174,.020),(4.18,y*.07,1.173,.017),(4.24,y*.058,1.162,.013)],k=.034)                                              # arcade au-dessus de l'oeil
    ell((4.122,y*.066,1.163),(.05,.03,.02),k=.03)
    chain([(4.2,y*.076,1.10,.016),(4.13,y*.09,1.083,.018),(4.06,y*.1,1.09,.02)],k=.025)                                                                                               # pommette
    chain([(4.2,y*.05,1.18,.012),(4.32,y*.043,1.165,.013),(4.44,y*.036,1.125,.011)],k=.02)                                                                                               # crête du museau
    ell((4.38,y*.055,.975),(.05,.022,.045),k=.03)                                                                                                                                   # racine des canines
    ell((4.132,y*.108,1.136),(.030,.030,.024),k=.010,cut=True)                                                                                                                       # orbite
    chain([(4.092,y*.092,1.134,.008),(4.110,y*.103,1.150,.0095),(4.134,y*.1055,1.155,.0098),(4.158,y*.098,1.146,.0088),(4.174,y*.086,1.132,.007)],k=.007,n=5);chain([(4.092,y*.092,1.131,.008),(4.112,y*.104,1.118,.0085),(4.136,y*.1055,1.114,.0085),(4.160,y*.097,1.121,.0078),(4.174,y*.086,1.130,.007)],k=.007,n=5)          # paupières
    ell((4.484,y*.043,1.058),(.03,.02,.024),k=.018);ell((4.497,y*.062,1.06),(.016,.022,.0105),k=.006,cut=True)                                                                                                         # narine
ell((4.5,0,.768),(.03,.04,.012),GUEULE,.008)
chain([(4.06,0,.90,.05,1.05),(4.2,0,.862,.036,1.4),(4.34,0,.822,.022,1.7),(4.43,0,.80,.012,2.)],GUEULE,.012)                                                                              # langue
YEUX=[(A(4.133,y*.079,1.134),.0265) for y in deux]
# dents : (x, longueur, rayon)
DENTS=[]
for y in deux:
    for x,l,r in((4.548,.046,.0095),(4.526,.055,.0105),(4.5,.047,.0095),(4.474,.03,.0075),(4.395,.082,.0135),(4.362,.066,.0118),(4.332,.036,.008),(4.308,.034,.008),(4.284,.037,.0082),(4.26,.032,.0078),(4.236,.034,.0078),(4.212,.028,.007),(4.19,.027,.0068),(4.168,.022,.006),(4.147,.02,.0055)):
        l*=1+.12*(rng.random()-.5);DENTS.append(('tete',A(x,y*np.interp(x,LX,LY)*.8,np.interp(x,LX,LZ)+.006),A(-.12,0,-1),l,r))
    for x,l,r in((4.53,.044,.0092),(4.505,.056,.0108),(4.478,.047,.0098),(4.45,.028,.0072),(4.424,.026,.007),(4.399,.027,.007),(4.374,.023,.0066),(4.35,.025,.0066),(4.325,.021,.0062),(4.3,.023,.0062),(4.276,.02,.0058),(4.252,.02,.0056),(4.228,.017,.0052),(4.205,.016,.005)):
        l*=1+.12*(rng.random()-.5);DENTS.append(('machoire',A(x,y*np.interp(x,MX,MY)*.8,np.interp(x,MX,MZ)-.004),A(-.3,0,1),l,r))
# ---------- voile : 26 épines en éventail, la peau s'arrête avant leur pointe
NE=26;i_=np.linspace(0,1,NE);rv=np.random.default_rng(11)
bx=3.80-1.76*i_**.97;bz=np.interp(bx,[q[0] for q in corps],[q[1] for q in corps])-.03
LON=np.interp(i_,(0,.06,.14,.24,.36,.48,.58,.7,.82,.92,1),(.10,.17,.34,.66,.98,1.17,1.2,1.08,.8,.5,.22))*(1+.05*(rv.random(NE)-.5))
ANG=np.radians(np.interp(i_,(0,.15,.4,.7,1),(1,4,13,30,52)))+rv.normal(0,.0035,NE)
def epine(i,t):                                                  # t de 0 (dos) à 1 (pointe) ; légère courbure vers l'arrière, pointe tordue
    a=ANG[i]+.10*t**2+TORD[i]*np.clip((t-.82)/.18,0,1)**1.3*.32;return bx[i]-LON[i]*t*np.sin(a),bz[i]+LON[i]*t*np.cos(a)
TORD=rv.normal(0,.13,NE);TY=rv.normal(0,.014,NE);PEAU_T=np.interp(i_,(0,.2,.5,.8,1),(.66,.80,.85,.82,.72))+rv.normal(0,.008,NE);RAY=np.interp(LON,(.1,.5,1.2),(.0095,.0125,.0155))
for _ in range(40):                                              # deux pointes voisines ne se touchent jamais
    B=np.array([epine(i,1.) for i in range(NE)]);k=np.nonzero(np.linalg.norm(np.diff(B,axis=0),axis=1)<.050)[0]
    if not len(k):break
    TORD[k]*=.6;TORD[k+1]*=.6;ANG[k]-=.004;ANG[k+1]+=.004
print('sculpt écart mini des pointes',np.linalg.norm(np.diff(B,axis=0),axis=1).min().round(3))
def sommet(j,u):                                                 # hauteur de la peau entre deux épines : elle pend en feston
    return PEAU_T[j]*(1-u)+PEAU_T[j+1]*u-.085*4*u*(1-u)*(.55+.45*np.minimum(1,LON[j]/.6))
C=[]
for j in range(NE-1):
    for u in np.linspace(0,1,9)[:-1]:t=sommet(j,u);p,q=epine(j,t),epine(j+1,t);C.append((p[0]*(1-u)+q[0]*u,p[1]*(1-u)+q[1]*u))
C+=[epine(NE-1,PEAU_T[-1]),(bx[-1],bz[-1]-.05),(2.6,.93),(3.2,.95),(bx[0],bz[0]-.05)]
sl,(X,Y,Z)=s.box(A(1.55,-.06,.85),A(3.95,.06,2.28));x,z=np.broadcast_arrays(X[:,0,:]*1.,Z[0,0,:][None]*1.);d2=np.full(x.shape,9.,np.float32);dd=np.zeros(x.shape,bool)
for a,b in zip(C,C[1:]+C[:1]):
    vx,vz=b[0]-a[0],b[1]-a[1];t=np.clip(((x-a[0])*vx+(z-a[1])*vz)/(vx*vx+vz*vz+1e-12),0,1);d2=np.minimum(d2,np.hypot(x-a[0]-t*vx,z-a[1]-t*vz))
    if vz:dd^=((a[1]>z)!=(b[1]>z))&(x<vx*(z-a[1])/vz+a[0])
d2=np.where(dd,-d2,d2)[:,None,:];e=.0075+.03*np.clip((1.16-Z)/.14,0,1)**2
s.mix(sl,np.maximum(d2,np.abs(Y)-e).astype(np.float32),.025,VOILE)
for i in range(NE):
    P=[]
    for t in np.linspace(0,1,9):px,pz=epine(i,t);P.append((px,TY[i]*max(0,t-.6)*LON[i]*2,pz,RAY[i]*(1.35-.6*t if t<.85 else .84-.42*(t-.85)/.15)))
    chain(P,VOILE,.009,n=3)
# repère de la voile (hauteur t, numéro d'épine) pour la peindre
VR=.005;VO=(1.5,.85);VI=np.full((500,300,2),-1,np.float32)
for u in np.linspace(0,NE-1,2600):
    j=min(int(u),NE-2);w=u-j;t=np.linspace(-.05,1.05,500);p,q=epine(j,np.maximum(t,0)),epine(j+1,np.maximum(t,0));X_=p[0]*(1-w)+q[0]*w;Z_=p[1]*(1-w)+q[1]*w;a=((X_-VO[0])/VR).astype(int);b=((Z_-VO[1])/VR).astype(int);o=(a>=0)&(a<500)&(b>=0)&(b<300);VI[a[o],b[o],0]=t[o];VI[a[o],b[o],1]=u
print('sculpté',s.n,round(time.time()-T0),'s',flush=True)
# ---------- squelette : mêmes noms que l'ancien modèle, pour que ses mouvements marchent
q=lambda x,z:(x,Yq(x),z)
for n in(('bassin',(2.05,0,.7),(2.8,0,.72),'',.36),('torse',(2.8,0,.72),(3.6,0,.76),'bassin',.36),('voile',(2.3,0,1.35),(3.15,0,1.35),'bassin',.55),('cou',(3.62,0,.82),(3.88,0,.98),'torse',.24),('tete',(3.95,0,1.08),(4.55,0,1.06),'cou',.2),('machoire',(3.98,0,.88),(4.52,0,.73),'tete',.13),('queue1',q(1.9,.69),q(1.4,.67),'bassin',.24),('queue2',q(1.4,.67),q(.9,.66),'queue1',.17),('queue3',q(.9,.66),q(.45,.65),'queue2',.12),('queue4',q(.45,.65),q(.03,.645),'queue3',.08)):s.os(*n)
for g,P,noms,pa in(('_G',AVG,('bras','avantbras','main'),'torse'),('_D',AVD,('bras','avantbras','main'),'torse'),('_G',ARG,('cuisse','jambe','pied'),'bassin'),('_D',ARD,('cuisse','jambe','pied'),'bassin')):
    a,b,c=P;s.os(noms[0]+g,a,b,pa,.15);s.os(noms[1]+g,b,(c[0],c[1],.1),noms[0]+g,.12);s.os(noms[2]+g,(c[0]+.02,c[1],.06),(c[0]+.2,c[1],.03),noms[1]+g,.12)
# ========== maillage, plis, écailles, couleurs, cuisson des textures, squelette, export
g=openvdb.FloatGrid(9.);g.copyFromArray(s.d);r=g.convertToPolygons(isovalue=0.,adaptivity=0.);P=np.asarray(r[0]);Q=np.asarray(r[-1] if len(r)==3 else r[1])[:,::-1];del g
def lit(G,q):
    q=np.clip(q,0,np.array(G.shape[:3])-1.001);i=q.astype(int);w=(q-i).astype(np.float32);o=0
    for e in range(8):b=np.array([e&1,e>>1&1,e>>2&1]);k=np.prod(np.where(b,w,1-w),1);v=G[tuple((i+b).T)];o=o+v*(k[:,None] if v.ndim>1 else k)
    return o
V=(P*H+s.o).astype(np.float32);mat=np.clip(lit(s.c,P),0,1);N=np.stack([lit(s.d,P+A(*(1.5*(j==i) for j in range(3))))-lit(s.d,P-A(*(1.5*(j==i) for j in range(3)))) for i in range(3)],1);N/=np.linalg.norm(N,axis=1,keepdims=True)+1e-9
tm=max(s.n)*H;oc=np.zeros(len(V),np.float32)
for j,t in enumerate((.006,.014,.03,.06)):oc+=(t*tm-np.minimum(t*tm,lit(s.d,P+N*t*tm/H)))/(t*tm)*(.32,.28,.22,.18)[j]
ao=1-.78*np.clip(oc,0,1);del s.c,s.d
x,y,z=V.T;gu,vo=mat[:,0],mat[:,1]
# ---- repères
haut=np.interp(x,[q[0] for q in corps],[q[1] for q in corps]);bas=np.interp(x,[q[0] for q in corps],[q[2] for q in corps]);h=np.clip((z-bas)/(haut-bas),0,1.2)
fv=fbm(V*2.2,3,3);f1=fbm(V*6,4,1);f2=fbm(V*17,3,5);pat=ss(.42,.6,fbm(V*7,2,21));pat2=ss(.4,.62,fbm(V*10,2,33))
D=np.full(len(V),9.,np.float32);K=np.zeros(len(V),np.float32);JO=np.full(len(V),9.,np.float32);JU=np.zeros(len(V),np.float32);AT=np.full(len(V),9.,np.float32)
for Pm,Rm in((AVG,RA),(AVD,RA),(ARG,RP),(ARD,RP)):
    p=[A(*q) for q in Pm]+[A(Pm[2][0]+.14,Pm[2][1],.03)]
    for a,b,r0,o in((p[0],p[1],(Rm[1]+Rm[2])/2,0),(p[1],p[2],Rm[4],1),(p[2],p[3],.06,2)):
        v=b-a;L=np.linalg.norm(v);t=np.clip((V-a)@v/L**2,0,1);d=np.linalg.norm(V-a-t[:,None]*v,axis=1)/r0;m=d<D;D=np.where(m,d,D);K=np.where(m,o+t,K)
    for q,l in((p[1],.075),(p[2],.05)):
        d=np.linalg.norm(V-q,axis=1)/l;dv=(p[2]-p[0])/np.linalg.norm(p[2]-p[0]);m=d<JO;JO=np.where(m,d,JO);JU=np.where(m,(V-q)@dv,JU)
    AT=np.minimum(AT,np.linalg.norm(V-p[0],axis=1))
K=np.where((z<.11)&(x>1.7),np.maximum(K,2.3),K);membre_=np.where((z<.11)&(x>1.7),1,ss(1.75,1.15,D)*ss(.12,.4,np.where(K<1,K,1)));tete=ss(3.93,4.03,x)*(1-vo);corps_=(1-vo)*(1-membre_)*(1-tete)*(1-gu);queue=ss(2.0,1.7,x)*corps_
pli=lambda u,l=.17:np.exp(-((u-np.round(u))/l)**2)                      # sillon étroit entre deux bourrelets
dep=np.zeros(len(V),np.float32)
dep-=.0095*pli((x+.32*(z-.95)+.05*f1)/.046)*ss(3.52,3.66,x)*ss(4.03,3.92,x)*(.35+.65*ss(.9,.35,h))*(.3+.7*pat)*(1-vo)                      # cou et gorge
dep-=.0085*pli((AT+.05*f1)/.036)*ss(.12,.17,AT)*ss(.33,.22,AT)*(.25+.75*pat)*(1-vo)*ss(.95,.7,h)                                          # aisselle et aine
dep-=.0075*pli((JU+.012*f2)/.023)*ss(1.35,.6,JO)*membre_*(.35+.65*pat2)                                                                  # coudes, genoux, poignets
dep-=.0055*pli((x*.95+z*.4+.11*f1)/.058,.2)*ss(2.0,2.4,x)*ss(3.6,3.4,x)*ss(.95,.75,h)*ss(.05,.25,h)*pat*corps_                               # flancs
dep+=.0036*np.sin(2*np.pi*(x+.28*z)/.082)*ss(2.45,2.65,x)*ss(3.35,3.2,x)*ss(.88,.7,h)*ss(.15,.35,h)*corps_                                   # côtes à peine visibles
dep-=.0025*pli((x+.03*f1)/.034)*ss(1.95,1.6,x)*ss(.3,.55,x)*corps_*.7                                                                        # anneaux de la queue
dep+=.010*(f1-.47)*(1-vo)*(1-gu)*(1-.6*tete)*(1-.5*membre_)
ventre=ss(-.55,-.85,N[:,2])*(1-membre_)*(1-tete)*(1-vo)*ss(.7,.45,z-bas+.4)
rang=np.floor(x/.040);bv=np.minimum(np.abs(x/.040-np.round(x/.040))*.040,np.abs((y/.032+.5*(rang%2))-np.round(y/.032+.5*(rang%2)))*.032);sil=np.exp(-(bv/.0042)**2);dep-=.0028*sil*ventre                                # ventre : plaques rectangulaires
dep-=.0034*pli((x*.6+z+.05*f2)/.026)*tete*ss(4.12,4.02,x)*ss(1.12,1.0,z)*pat2
dep-=.0026*pli((z*1.3-x*.25+.03*f2)/.02)*tete*ss(4.2,4.3,x)*ss(4.5,4.44,x)*pat2*(1-gu)
# ---- voile : t le long de l'épine, u numéro de l'épine
ia=np.clip(((x-VO[0])/VR).astype(int),0,499);ib=np.clip(((z-VO[1])/VR).astype(int),0,299);vt,vu=VI[ia,ib].T;vt=np.where(vt<0,0,vt);ent=np.abs(vu-np.round(vu))*2          # ent : 0 sur l'épine, 1 au milieu de la peau
tj=np.clip(vu,0,NE-1.001);ji=tj.astype(int);ts=PEAU_T[ji]*(1-(tj-ji))+PEAU_T[ji+1]*(tj-ji)-.05*ent;tr=np.clip(vt/ts,0,1.3)
dep+=vo*(.0016*np.sin(vu*2*np.pi*3+f1*9)*ss(.2,.6,ent)-.0022*pli(vt*17+f1*2.5+ent*.5,.12)*ss(.25,.7,ent)*pat2-.0012*(f2-.5))
# ---- couleurs (teintes supposées, dans l'esprit de l'ancien modèle)
OCRE,OMBRE,TACHE,CLAIR=(.27,.158,.060),(.098,.062,.030),(.026,.018,.012),(.54,.41,.235)
col=np.broadcast_to(A(*OCRE),(len(V),3)).copy()
col=mel(col,OMBRE,ss(.45,1.0,h+.35*(fv-.5))*.8);col=mel(col,CLAIR,ss(.42,.06,h+.3*(f1-.5))*.9*(1-membre_*.75))
tw=fbm(V*A(5.2,3.2,2.6)+A(.9*0,0,0),3,41);tw2=fbm(V*A(11,8,7),3,43);rg=.5+.5*np.sin(2*np.pi*(x+.22*(fv-.5)+.05*z)/.31);tac=np.maximum(ss(.50,.575,tw*.72+rg*.28),ss(.60,.66,tw2)*.8)*ss(.25,.62,h+.25*(f2-.5))*(1-tete);bord=np.maximum(0,1-np.abs(tac-.45)/.45)*ss(.25,.62,h);col=mel(col,CLAIR,bord*.35*(1-tete)*(1-membre_));col=mel(col,TACHE,tac*.80*(1-membre_*.35))
col=mel(col,TACHE,membre_*ss(1.55,2.5,K)*.62);col=mel(col,OMBRE,membre_*ss(.46,.6,f1)*.7);col=mel(col,TACHE,membre_*ss(.56,.62,fbm(V*9,3,51))*.6)
col=mel(col,CLAIR,tete*ss(1.03,.94,z)*ss(4.0,4.2,x)*.55);col=mel(col,TACHE,tete*ss(1.10,1.19,z+.06*(f1-.5))*.6)
dx=np.hypot((x-4.133)/1.9,z-1.136);col=mel(col,TACHE,tete*ss(.05,.02,dx)*.85);col=mel(col,CLAIR,tete*np.exp(-((z-(1.02+.32*(4.133-x)))/.016)**2)*ss(4.38,4.25,x)*ss(3.98,4.06,x)*.55)          # masque sombre et trait clair sous l'oeil
col=mel(col,TACHE,tete*ss(.58,.64,fbm(V*15,3,61))*ss(1.02,1.1,z)*.45);col=mel(col,(.33,.135,.05),corps_*ss(.40,.55,h)*ss(.80,.62,h)*ss(.45,.62,fv)*.45);col*=(.66+.68*f2)[:,None];col=mel(col,CLAIR,ss(.66,.72,fbm(V*38,2,9))*.22*(1-ventre))
col*=(1-.35*np.clip(-dep/.005,0,1))[:,None]*(1-.3*sil*ventre)[:,None]
RO,OR,NO,OS_=(.30,.062,.018),(.56,.235,.055),(.035,.016,.011),(.34,.20,.095)
sv=mel(np.broadcast_to(A(*OR),(len(V),3)),RO,ss(.12,.62,tr+.3*(fv-.5)))
tl=vt/np.interp(vu,np.arange(NE),np.interp(i_,(0,.2,.5,.8,1),(.66,.80,.85,.82,.72)));arc=np.sin(2*np.pi*(tl*2.6+.34*(fv-.5)+.22*(f1-.5)));sv=mel(sv,NO,ss(.25,.75,arc+.9*(f2-.5))*ss(.12,.35,tr)*.80*ss(.05,.4,ent+.12));sv=mel(sv,NO,ss(.84,1.0,tr)*.75);sv=mel(sv,OCRE,ss(.17,.03,tr))
vein=ss(.80,.95,1-np.abs(np.sin(vt*30+vu*5+f1*14)))*ss(.15,.5,ent);sv=mel(sv,(.17,.028,.014),vein*.4)
ner=ss(.34,.12,ent);sv=mel(sv,mel(np.broadcast_to(A(*OS_),(len(V),3)),NO,ss(.55,.95,tr)*.45),ner*.72*ss(.08,.3,tr));sv=mel(sv,(.15,.085,.045),ss(1.0,1.08,tr)*.8);sv=mel(sv,(.36,.25,.14),ss(1.10,1.24,tr)*.6);sv*=(.74+.52*f2)[:,None]
col=mel(col,sv,vo);lv=mel(np.broadcast_to(A(.33,.085,.07),(len(V),3)),(.10,.022,.02),ss(4.3,4.0,x));col=mel(col,lv*(.8+.4*f2)[:,None],gu)
nar=ss(.02,.012,np.hypot(np.hypot(x-4.497,z-1.06),np.maximum(0,.028-np.abs(y))));col=mel(col,(.015,.01,.008),nar*.9);col=np.clip(col,0,1)*ao[:,None]**1.05
ec=np.clip(membre_*1.+corps_*.62+tete*.5-ventre*.8,0,1)*(1-vo)*(1-gu)
# ---- maillages
def mesh(n,v,q):
    m=bpy.data.meshes.new(n);m.vertices.add(len(v));m.vertices.foreach_set('co',v.astype(np.float32).ravel());m.loops.add(q.size);m.loops.foreach_set('vertex_index',q.ravel().astype(np.int32));m.polygons.add(len(q));m.polygons.foreach_set('loop_start',np.arange(0,q.size,q.shape[1],dtype=np.int32));m.update();m.validate();o=bpy.data.objects.new(n,m);bpy.context.collection.objects.link(o);m.polygons.foreach_set('use_smooth',np.ones(len(m.polygons),bool));return o
DX=A(2.3,0,0);V=V-DX;hi=mesh('hi',V,Q);nr=np.zeros(len(V)*3,np.float32);hi.data.vertices.foreach_get('normal',nr)
if (nr.reshape(-1,3)*N).sum()<0:hi.data.flip_normals()
nom='dimetrodon';lo=hi.copy();lo.data=hi.data.copy();lo.name=nom;bpy.context.collection.objects.link(lo)
hi.data.vertices.foreach_set('co',(V+N*dep[:,None]).astype(np.float32).ravel());hi.data.update()
for n,v in(('col',col),('m',np.stack([ec,np.clip(tete+membre_*.3,0,1),vo],1))):hi.data.color_attributes.new(n,'FLOAT_COLOR','POINT').data.foreach_set('color',np.concatenate([v,np.ones((len(V),1))],1).astype(np.float32).ravel())
mh=bpy.data.materials.new('hi');mh.use_nodes=True;nt=mh.node_tree;NN=nt.nodes;Lk=nt.links.new;bs=NN['Principled BSDF']
def nd(t,**k):
    n=NN.new(t)
    for a,v in k.items():setattr(n,a,v)
    return n
def mt(op,a,b=None,c=None):
    n=nd('ShaderNodeMath',operation=op)
    for i,v in enumerate((a,b,c)):
        if v is None:continue
        if hasattr(v,'node'):Lk(v,n.inputs[i])
        else:n.inputs[i].default_value=v
    return n.outputs[0]
co=nd('ShaderNodeTexCoord').outputs['Object'];cm=nd('ShaderNodeVertexColor',layer_name='col');mm=nd('ShaderNodeVertexColor',layer_name='m');sp=nd('ShaderNodeSeparateColor');Lk(mm.outputs[0],sp.inputs[0]);E_,F_,O_=sp.outputs[0],sp.outputs[1],sp.outputs[2]
def vor(sc_):n=nd('ShaderNodeTexVoronoi',feature='DISTANCE_TO_EDGE');n.inputs['Scale'].default_value=sc_;n.inputs['Randomness'].default_value=.8;Lk(co,n.inputs['Vector']);return mt('SMOOTH_MIN',mt('MULTIPLY',n.outputs['Distance'],5.),1.,.3)
g1,g2=vor(60.),vor(112.);gr=mt('ADD',mt('MULTIPLY',g1,mt('SUBTRACT',1.,F_)),mt('MULTIPLY',g2,F_))                       # écailles : fines sur la tête, plus grandes ailleurs
no=nd('ShaderNodeTexNoise');no.inputs['Scale'].default_value=170.;no.inputs['Detail'].default_value=3;Lk(co,no.inputs['Vector'])
hh=mt('ADD',mt('MULTIPLY',mt('MULTIPLY',gr,E_),.0026),mt('MULTIPLY',no.outputs[0],.0008));bu=nd('ShaderNodeBump');bu.inputs['Distance'].default_value=1.;bu.inputs['Strength'].default_value=1.;Lk(hh,bu.inputs['Height']);Lk(bu.outputs[0],bs.inputs['Normal'])
omb=mt('SUBTRACT',1.,mt('MULTIPLY',mt('MULTIPLY',mt('SUBTRACT',1.,gr),E_),.44));mu=nd('ShaderNodeVectorMath',operation='SCALE');Lk(cm.outputs[0],mu.inputs[0]);Lk(omb,mu.inputs['Scale'])
hi.data.materials.append(mh)
# ---- dents, griffes et yeux : de vrais volumes, plus nets que la grille
def cone(b,d,l,r,cb,aplat=1.,n=7,k=5):                          # base, direction, longueur, rayon, courbure
    d=d/np.linalg.norm(d);u=np.cross(d,cb);u/=np.linalg.norm(u);w=np.cross(d,u);v=[];q=[]
    for i in range(k):
        t=i/k;c=b+d*l*t+cb*l*t*t;rr=r*(1-t**1.7)*(1+.18*math.sin(math.pi*min(1,t*1.6)))
        v+=[c+u*rr*aplat*math.cos(a)+w*rr*math.sin(a) for a in np.linspace(0,2*math.pi,n,endpoint=False)]
    v.append(b+d*l+cb*l)
    for i in range(k-1):q+=[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for j in range(n)]
    q+=[((k-1)*n+j,(k-1)*n+(j+1)%n,k*n) for j in range(n)];return v,q
def mater(n,c,r):m=bpy.data.materials.new(n);m.use_nodes=True;b=m.node_tree.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(*c,1);b.inputs['Roughness'].default_value=r;return m
parts=[]
def groupe(n,L,m):
    v,q,vg=[],[],{}
    for os_,(a,b) in L:vg.setdefault(os_,[]).extend(range(len(v),len(v)+len(a)));q+=[tuple(i+len(v) for i in f) for f in b];v+=a
    me=bpy.data.meshes.new(n);me.from_pydata([tuple(p-DX) for p in v],[],q);me.update();o=bpy.data.objects.new(n,me);bpy.context.collection.objects.link(o);o.data.materials.append(m);me.polygons.foreach_set('use_smooth',np.ones(len(me.polygons),bool))
    bm=__import__('bmesh').new();bm.from_mesh(me);__import__('bmesh').ops.recalc_face_normals(bm,faces=bm.faces);bm.to_mesh(me);bm.free()
    for k,i in vg.items():o.vertex_groups.new(name=k).add(i,1.,'REPLACE')
    parts.append(o)
groupe('dents',[(o,cone(b,d,l,r,A(-.20,0,0),.72)) for o,b,d,l,r in DENTS],mater('dents',(.70,.60,.42),.32))
groupe('griffes',[(o,cone(b,d,l,r,A(0,0,-.40),.8)) for o,b,d,l,r in GRIFFES],mater('griffes',(.035,.026,.02),.4))
for c,rr in YEUX:
    sg=np.sign(c[1]);d=A(.10,sg,.02);d/=np.linalg.norm(d)
    for i,(k,r_,cc,ro) in enumerate(((0,1.,(.03,.014,.006),.12),(.10,.955,(.40,.17,.028),.08),(.70,.46,(.004,.003,.003),.04))):
        bpy.ops.mesh.primitive_uv_sphere_add(segments=20,ring_count=12,radius=rr*r_,location=tuple(c-DX+d*rr*k));o=bpy.context.object;bpy.ops.object.shade_smooth();bpy.ops.object.transform_apply();o.data.materials.append(bpy.data.materials.get(f'oeil{i}') or mater(f'oeil{i}',cc,ro));o.vertex_groups.new(name='tete').add(range(len(o.data.vertices)),1.,'REPLACE');parts.append(o)
print('peint',len(V),'points',round(time.time()-T0),'s',flush=True)
if BROUILLON:                                                   # brouillon : on garde la version fine, sans cuisson
    Lk(mu.outputs[0],bs.inputs['Base Color']);bs.inputs['Roughness'].default_value=.7;bpy.data.objects.remove(lo);[bpy.data.objects.remove(o) for o in list(bpy.data.objects) if o.name in('Cube','Light','Camera')];bpy.ops.wm.save_as_mainfile(filepath=f'{OUT}/brouillon.blend');sys.exit()
Lk(mu.outputs[0],bs.inputs['Emission Color']);bs.inputs['Emission Strength'].default_value=1;bs.inputs['Base Color'].default_value=(0,0,0,1)
# ---- version légère
bpy.context.view_layer.objects.active=lo;bpy.ops.object.select_all(action='DESELECT');lo.select_set(True);mo=lo.modifiers.new('d','DECIMATE');mo.ratio=TRIS/(2*len(Q));bpy.ops.object.modifier_apply(modifier='d')
me=lo.data;nf=len(me.polygons);ce=np.zeros(nf*3,np.float32);me.polygons.foreach_get('center',ce);ce=ce.reshape(-1,3)+DX;tf=(ce[:,0]>3.93)&(ce[:,2]<1.26)
bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.select_mode(type='FACE')
for k in(tf,~tf):
    bpy.ops.mesh.select_all(action='DESELECT');bpy.ops.object.mode_set(mode='OBJECT');me.polygons.foreach_set('select',k);bpy.ops.object.mode_set(mode='EDIT');bpy.ops.uv.smart_project(angle_limit=.95,island_margin=.002)
bpy.ops.mesh.select_all(action='SELECT');bpy.ops.uv.select_all(action='SELECT');bpy.ops.uv.average_islands_scale();bpy.ops.object.mode_set(mode='OBJECT')
ul=me.uv_layers[0].data;uv=np.zeros(len(ul)*2,np.float32);ul.foreach_get('uv',uv);uv=uv.reshape(-1,2);lt=np.zeros(nf,np.int32);me.polygons.foreach_get('loop_total',lt);uv[np.repeat(tf,lt)]*=1.7;ul.foreach_set('uv',uv.ravel())      # la tête reçoit plus de détail
bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.select_all(action='SELECT');bpy.ops.uv.select_all(action='SELECT');bpy.ops.uv.pack_islands(rotate=True,scale=True,margin=.0018);bpy.ops.object.mode_set(mode='OBJECT')
# ---- cuisson
sc=bpy.context.scene;sc.render.engine='CYCLES';sc.cycles.samples=6;sc.cycles.device='CPU';ml=mater(nom,(1,1,1),.68);lo.data.materials.clear();lo.data.materials.append(ml);nt=ml.node_tree;b2=nt.nodes['Principled BSDF']
r=sc.render.bake;r.use_selected_to_active=True;r.cage_extrusion=.016;r.max_ray_distance=.036;r.margin=8;bpy.ops.object.select_all(action='DESELECT');hi.select_set(True);lo.select_set(True);bpy.context.view_layer.objects.active=lo;im={}
for k,ty,tx in(('c','EMIT',2048),('n','NORMAL',TN)):
    I=bpy.data.images.new(nom+'_'+k,tx,tx,alpha=False);I.colorspace_settings.name='sRGB' if k=='c' else 'Non-Color';n=nt.nodes.new('ShaderNodeTexImage');n.image=I;nt.nodes.active=n;im[k]=n;bpy.ops.object.bake(type=ty)
nt.links.new(im['c'].outputs[0],b2.inputs['Base Color']);nm=nt.nodes.new('ShaderNodeNormalMap');nt.links.new(im['n'].outputs[0],nm.inputs[1]);nt.links.new(nm.outputs[0],b2.inputs['Normal']);bpy.data.objects.remove(hi)
print('cuit',round(time.time()-T0),'s',flush=True)
# ---- os et poids
ar=bpy.data.armatures.new('os');ob=bpy.data.objects.new('squelette',ar);bpy.context.collection.objects.link(ob);bpy.ops.object.select_all(action='DESELECT');bpy.context.view_layer.objects.active=ob;ob.select_set(True);bpy.ops.object.mode_set(mode='EDIT')
for n,a,b,pa,_ in s.bones:
    e=ar.edit_bones.new(n);e.head=a-DX;e.tail=b-DX
    if pa:e.parent=ar.edit_bones[pa]
bpy.ops.object.mode_set(mode='OBJECT');v=np.zeros(len(lo.data.vertices)*3,np.float32);lo.data.vertices.foreach_get('co',v);v=v.reshape(-1,3)+DX;W=[]
for n,a,b,pa,r_ in s.bones:q=b-a;t=np.clip(((v-a)@q)/(q@q),0,1);W.append(np.maximum(np.linalg.norm(v-a-t[:,None]*q,axis=1)/r_,.35)**-7.)
W=np.array(W).T;th=np.sort(W,1)[:,-4:-3];W=np.where(W>=th,W,0);W/=W.sum(1,keepdims=True)
for j,bn in enumerate(s.bones):
    vg=lo.vertex_groups.new(name=bn[0])
    for k in np.nonzero(W[:,j]>.004)[0]:vg.add([int(k)],float(W[k,j]),'REPLACE')
bpy.ops.object.select_all(action='DESELECT');[o.select_set(True) for o in parts+[lo]];bpy.context.view_layer.objects.active=lo;bpy.ops.object.join();lo.parent=ob;lo.modifiers.new('a','ARMATURE').object=ob
bpy.ops.object.select_all(action='DESELECT');lo.select_set(True);ob.select_set(True)
bpy.ops.export_scene.gltf(filepath=f'{OUT}/{nom}.glb',use_selection=True,export_format='GLB',export_image_format='WEBP',export_image_quality=QUAL,export_animations=False,export_yup=True,export_skins=True)
print('FAIT',len(lo.data.polygons),'faces',len(Q),'hautes',os.path.getsize(f'{OUT}/{nom}.glb')//1024,'Ko',round(time.time()-T0),'s')
