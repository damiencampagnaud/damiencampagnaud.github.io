# Glyptotherium arizonae, 2 m de long. Silhouette : dessin de 1910 (« Glyptotherium texanum 1910 », Commons, domaine public) ; carapace vue de côté : musée du Texas (« Glyptotherium floridanum », Reynosa Blogs, Commons, CC BY 2.0) ; bord de la carapace, tête et mains : squelette du Smithsonian USNM 10536 (Jonathan Chen, Commons, CC BY-SA 4.0) et vue de face (« Glyptotherium cropped », Commons, CC BY-SA 4.0).
# Attestés : dôme d'au moins 1 800 petites plaques en rosette, bord de plaques coniques, casque osseux, anneaux de la queue finis par un tube court, tête haute et courte avec un os qui descend sous l'oeil, griffes épaisses. Supposés : nez, oreilles, peau, couleurs.
import sys,os
OUTILS,OUT,H=sys.argv[-3],sys.argv[-2],float(sys.argv[-1]);sys.path[:0]=[os.path.dirname(os.path.abspath(__file__)),OUTILS]
from mammifere import *
U=.60;s=Bete(-.05,2.14,.60,-.02,1.14,H,U);deux=(1,-1);PLAQ,SABOT=(0,1,0),(0,0,1)
# ---------- carapace : dôme creux sous son bord, échancré devant pour la tête et derrière pour la queue
XC,ZC,RX,RY,RZ,RB=1.15,.50,.66,.530,.595,.31;pw=2.2;rz=lambda d:np.where(d<0,RB,RZ)      # RB : le dôme rentre sous sa plus grande largeur
def zc(x,y):return .345+.10*np.abs((x-XC)/.65)**2.5+.29*ss(1.50,1.76,x)*ss(.33,.15,np.abs(y))+.23*ss(.80,.56,x)*ss(.29,.13,np.abs(y))
def dome(x,y,z,e=0.):return (((np.abs((x-XC)/(RX-e)))**pw+(np.abs(y/(RY-e)))**pw+(np.abs((z-ZC)/(rz(z-ZC)-e)))**pw)**(1/pw)-1)*(.55-e)
s.ell((1.14,0,.52),(.60,.40,.24),k=.02);s.chain([(1.50,0,.55,.20),(1.66,0,.57,.165),(1.78,0,.565,.140)],k=.04)      # ventre, cou
X,Y,Z=s.ax[0][:,None,None],s.ax[1][None,:,None],s.ax[2][None,None,:];b=zc(X,Y);d=np.maximum(np.maximum(dome(X,Y,Z),(b-Z)*.80),-np.maximum(dome(X,Y,Z,.040),Z-b-.055)).astype(np.float32);s.mix((slice(None),)*3,d,.006,PLAQ);del d,b
def surf(x,y):return ZC+RZ*np.maximum(1-np.abs((x-XC)/RX)**pw-np.abs(y/RY)**pw,0)**(1/pw)
def normale(P):
    e=1e-3;g=np.stack([dome(*(P+e*A(*(i==j for j in range(3)))).T)-dome(*(P-e*A(*(i==j for j in range(3)))).T) for i in range(3)],1);return g/(np.linalg.norm(g,axis=1,keepdims=True)+1e-12)
th=np.linspace(0,2*np.pi,2400,endpoint=False);r=np.ones(len(th));cx,cy=np.cos(th),np.sin(th)                    # bord : courbe où le dôme rencontre l'échancrure
for _ in range(80):x,y=XC+RX*r*cx,RY*r*cy;z=zc(x,y);r=.5*r+.5*np.maximum(1-np.abs((z-ZC)/rz(z-ZC))**pw,.01)**(1/pw)/(np.abs(cx)**pw+np.abs(cy)**pw)**(1/pw)
BO=np.stack([XC+RX*r*cx,RY*r*cy,z],1);D_=np.r_[0,np.cumsum(np.linalg.norm(np.diff(BO,axis=0,append=BO[:1]),axis=1))]
def range_(pas,dec):n=int(D_[-1]/pas);q=(np.arange(n)+dec)/n*D_[-1];return np.stack([np.interp(q,D_,np.r_[BO[:,j],BO[:1,j]]) for j in range(3)],1)
def pose(P,h):                                                    # remonte de h le long de la surface, à partir du bord
    n=normale(P);u=A(0,0,1)-n*n[:,2:];u/=np.linalg.norm(u,axis=1,keepdims=True)+1e-9;Q=P+u*h
    for _ in range(4):n=normale(Q);Q=Q-n*dome(*Q.T)[:,None]
    return Q,n
for h,pas,dec,R in((.012,.056,.0,(.030,.027,.022)),(.058,.056,.5,(.030,.026,.012))):
    for c,n in zip(*pose(range_(pas,dec),h)):
        if h>.05 and c[2]>.46:continue      # un seul rang autour de la tête et de la queue
        u=A(0,0,1)-n*n[2];u/=np.linalg.norm(u)+1e-9;s.ell(tuple(c-u*.004+n*.002),R,PLAQ,.006,np.stack([u,np.cross(n,u),n],1))      # plaques coniques du bord, deux rangs
# ---------- semis de plaques : 1 800 points répartis régulièrement sur le dôme
g_=np.random.default_rng(3);M=[]
while sum(map(len,M))<60000:
    v=g_.normal(size=(60000,3));v/=np.linalg.norm(v,axis=1,keepdims=True);q=(np.abs(v[:,0]/RX)**pw+np.abs(v[:,1]/RY)**pw+np.abs(v[:,2]/rz(v[:,2]))**pw)**(-1/pw);P=v*q[:,None]+A(XC,0,ZC);n=normale(P);w=q*q/np.abs((n*v).sum(1));M.append(P[(P[:,2]>zc(P[:,0],P[:,1])+.045)*(g_.random(len(P))<w/w.max())])
M=np.concatenate(M);G=M[g_.choice(len(M),1800,replace=False)]
for _ in range(14):
    i=np.concatenate([((m[:,None]-G[None])**2).sum(2).argmin(1) for m in np.array_split(M,40)]);c=np.stack([np.bincount(i,M[:,j],len(G)) for j in range(3)],1)/np.maximum(np.bincount(i,minlength=len(G)),1)[:,None];G=np.where(np.bincount(i,minlength=len(G))[:,None]>0,c,G)
NG=normale(G);UG=np.cross(NG,A(0,1,0));UG/=np.linalg.norm(UG,axis=1,keepdims=True)+1e-9;VG=np.cross(NG,UG);print('FAIT plaques',len(G),'pas',round(float(np.sort(np.linalg.norm(G[:,None]-G[None],axis=2),1)[:,1].mean())*100,2),'cm')
def rosette(V):                                                   # -> distance au joint, distance au centre, angle, tirage de la plaque
    bd,dc,an=np.full(len(V),1.),np.full(len(V),1.),np.zeros(len(V));nu=np.zeros(len(V),int);k=np.floor(V/.08).astype(int);ke=k[:,0]*10000+k[:,1]*100+k[:,2]+5050;o=np.argsort(ke);co=np.nonzero(np.r_[True,np.diff(ke[o])>0])[0]
    for a,b in zip(co,np.r_[co[1:],len(o)]):
        i=o[a:b];c=(k[i[0]]+.5)*.08;j=np.nonzero(((G-c)**2).sum(1)<.16**2)[0]
        if len(j)<4:continue
        for ii in np.array_split(i,max(1,len(i)//4000)):
            q=((V[ii][:,None]-G[j][None])**2).sum(2);m=np.argsort(q,1)[:,:4];d1=np.take_along_axis(q,m,1);g=G[j[m]];e=(d1[:,1:]-d1[:,:1])/(2*np.linalg.norm(g[:,1:]-g[:,:1],axis=2)+1e-9);l=j[m[:,0]];w=V[ii]-G[l];bd[ii],dc[ii],nu[ii]=e.min(1),np.sqrt(d1[:,0]),l;an[ii]=np.arctan2((w*VG[l]).sum(1),(w*UG[l]).sum(1))
    return bd,dc,an,nu
# ---------- queue : anneaux à tubercules, puis un tube court
TQ=axe([(.66,0,.60,.130),(.54,0,.545,.126),(.42,0,.485,.110),(.30,0,.425,.091),(.19,0,.372,.073),(.10,0,.335,.058),(.03,0,.312,.049)],12);LQ=np.r_[0,np.cumsum(np.linalg.norm(np.diff(TQ[:,:3],axis=0),axis=1))]
q=lambda l:A(*(np.interp(l,LQ,TQ[:,j]) for j in range(4)));s.chain([(*q(l)[:3],q(l)[3]*.84) for l in np.linspace(0,LQ[-1]-.02,7)],k=.02);AN=[]
for i in range(9):
    l=.075+.0615*i-.0011*i*i;a,b=q(l),q(l+.046);u=(b-a)[:3];u/=np.linalg.norm(u);s.chain([(*a[:3],a[3]*.84),(*((a+b)[:3]/2),a[3]*.92),(*b[:3],b[3]*1.0)],PLAQ,.004,4);AN.append(l)
    n=max(9,int(2*np.pi*b[3]/.062));v=A(0,1,0);w=np.cross(u,v)
    for rg,(dl,h,L) in enumerate(((.036,1.0,.027),)):
        for j in range(n):
            f=(j+.5*(i%2))/n*2*np.pi;o=v*math.cos(f)+w*math.sin(f);c=q(l+dl);s.ell(tuple(c[:3]+o*c[3]*h),(L,c[3]*2.55/n,.024),PLAQ,.005,np.stack([u+o*.32,np.cross(o,u),o-u*.32],1)/np.array([math.hypot(1,.32),1,math.hypot(1,.32)]))
a,b=q(LQ[-1]-.085),q(LQ[-1]);s.chain([(*a[:3],a[3]*.92),(*b[:3],b[3]*.98),(*(b[:3]+(b-a)[:3]*.35),b[3]*.62)],PLAQ,.010,5)
# ---------- pattes courtes et massives
Q=axe([(.30,0,.42,.09),(.55,0,.55,.14),(.90,0,.58,.30),(1.40,0,.58,.30),(1.66,0,.57,.18),(1.80,0,.56,.16)],8)
ARG,ARD=((.80,.25,.56),(.92,.315,.34),(.80,.285,.130)),((.80,-.25,.56),(.84,-.315,.33),(.68,-.285,.140))
AVG,AVD=((1.50,.23,.54),(1.42,.310,.33),(1.50,.265,.130)),((1.50,-.23,.54),(1.50,-.310,.33),(1.62,-.265,.130))
RP,RA=(.165,.155,.118,.105,.094,.092),(.145,.135,.100,.088,.078,.076)
for P,R in((ARG,RP),(ARD,RP),(AVG,RA),(AVD,RA)):s.membre(P,R)
def pied_(c,cap,r,D):                                            # coussin large, gros doigts, griffes épaisses en forme de sabot
    x,y,_=c;sg=np.sign(y);s.chain([(x,y,.150,r*.94),(x+.012,y,.095,r*1.02),(x+.03*math.cos(cap),y,.058,r*1.05)],k=.02,n=4);s.ell((x+.018,y,.034),(r*1.22,r*1.12,.038),k=.02)
    for a,e,gr in D:
        a=cap+sg*math.radians(a);d=A(math.cos(a),math.sin(a),0);p=lambda v,z,q:(x+.018+d[0]*r*v,y+d[1]*r*v*1.02,z,q*r);s.chain([p(.55,.062,.42*e),p(.95,.056,.38*e),p(1.18,.048,.34*e)],k=.010,n=4)
        s.chain([p(1.06,.054,.36*e),p(1.32+.14*gr,.046,.36*e),p(1.52+.36*gr,.030,.27*e),p(1.62+.48*gr,.016,.14*e)],SABOT,.004,5)
DA=((-34,.92,.75),(-7,1.04,1.),(20,1.0,.85),(47,.80,.45));DP=((-50,.78,.10),(-24,.95,.20),(4,1.02,.24),(31,.95,.18),(56,.78,.10))
for c,a,r,D in((ARG[2],.06,.088,DP),(ARD[2],-.06,.088,DP),(AVG[2],.12,.076,DA),(AVD[2],-.12,.076,DA)):pied_(c,a,r,D)
# ---------- tête haute et courte : 0 = articulation de la mâchoire, 1 = bout du nez
t=Tete(s,(1.755,0,.535),.335,.13,.035,(.02,-.07));L=t.L
X=(.0,.12,.25,.38,.50,.62,.74,.84,.91,.955);TO=(.425,.445,.455,.450,.430,.402,.374,.350,.318,.250);WI=(.300,.310,.310,.295,.270,.242,.218,.206,.192,.155);LI=(-.095,-.100,-.106,-.112,-.118,-.124,-.130,-.136,-.140,-.138)
t.machoires(X,TO,WI,LI,[(-.02,-.11,-.350,.235),(.12,-.12,-.415,.245),(.28,-.13,-.425,.222),(.44,-.138,-.405,.192),(.58,-.145,-.365,.168),(.70,-.152,-.318,.150),(.80,-.158,-.280,.136),(.87,-.164,-.250,.118),(.915,-.164,-.216,.092)])
for y in deux:
    t.ch([(.53,y*.262,.120,.050),(.44,y*.292,.020,.060),(.41,y*.290,-.110,.056),(.39,y*.262,-.230,.042)],k=.055)                                                                  # os qui descend de la pommette, sous la peau
    t.ch([(.36,y*.300,.060,.060),(.18,y*.318,.080,.066),(.0,y*.300,.110,.075)],k=.05);t.ch([(.05,y*.225,-.14,.110),(.18,y*.215,-.24,.095),(.32,y*.190,-.25,.075)],k=.05)      # arcade de la joue, muscle
    t.ch([(.60,y*.205,.300,.036),(.50,y*.252,.305,.040),(.39,y*.275,.275,.036)],k=.030)                                                                                    # arcade de l'oeil
    t.ch([(1.012,y*.060,.165,.026),(.985,y*.100,.185,.036),(.940,y*.146,.205,.020)],GUEULE,.012,5,True);t.ch([(.985,y*.050,.238,.028),(.955,y*.105,.255,.028),(.905,y*.155,.245,.024)],k=.028)      # narine tournée vers l'avant
    oreille(s,t.w(-.02,y*.285,.235),A(-.62,y*.50,.55),A(.75,y*.62,0),.070,.028,.010,.010)
t.el((.955,0,.090),(.042,.150,.125),k=.05)
i_=[slice(*np.searchsorted(s.ax[j],(a,b))) for j,(a,b) in enumerate(((1.66,2.05),(-.16,.16),(.55,.74)))];x_,y_,z_=[q.ravel().astype(np.float32) for q in np.meshgrid(*(s.ax[j][i_[j]] for j in range(3)),indexing='ij')];lx,ly,lz=t.loc(np.stack([x_,y_,z_],1))
re=np.maximum((np.hypot((lx-.24)/.45,ly/.285)-1)*.27,np.maximum(.20-lz,lz-.52))*L;s.mix(tuple(i_),np.maximum(s.d[tuple(i_)]-.0095,re.reshape(s.d[tuple(i_)].shape)).astype(np.float32),.003,PLAQ)      # casque osseux : la peau du crâne épaissie d'un centimètre
t.nar=(.965,.100,.190,.030);t.oeil(.490,.264,.210,.049);t.dents([],[],.02,.008)
s.chain([(*t.w(.36,0,-.31),.095*L,1.5),(*t.w(.12,0,-.26),.17*L,1.4),(*t.w(-.12,0,-.12),.27*L,1.1),(1.62,0,.55,.15)],k=.04)
# ---------- os (mêmes noms que l'ancien modèle pour la vitrine)
for n in(('bassin',(.84,0,.52),(.98,0,.52),'',.12),('torse',(.78,0,.66),(1.56,0,.66),'bassin',.62),('tete',(1.68,0,.55),(2.00,0,.52),'torse',.145),('queue1',(.52,0,.535),(.30,0,.425),'bassin',.100),('queue2',(.30,0,.425),(.03,0,.312),'queue1',.075)):s.os(*n)
for g,P,noms,pa,r in(('_G',AVG,('epaule','main'),'torse',(.13,.105)),('_D',AVD,('epaule','main'),'torse',(.13,.105)),('_G',ARG,('cuisse','pied'),'bassin',(.15,.115)),('_D',ARD,('cuisse','pied'),'bassin',(.15,.115))):
    a,b,c=P;s.os(noms[0]+g,b,(c[0],c[1],.14),pa,r[0]);s.os(noms[1]+g,(c[0],c[1],.09),(c[0]+.12,c[1],.03),noms[0]+g,r[1])
FO,SO,CL,NO=A(.250,.155,.092),A(.095,.058,.038),A(.430,.300,.195),A(.022,.016,.014);OS,CR_,JO=A(.430,.275,.135),A(.640,.460,.255),A(.060,.036,.022)
def peau_(V,N,mat):
    pl=np.clip(mat[:,1],0,1);p=reperes_(s,t,Q,V,N,np.stack([mat[:,0],0*pl,mat[:,2]],1),te=(-.34,-.10),tz=(-.60,-.48),zj=.26,zp=.105,xc=1.72);te,f1,f2,f3,lx,lz=p.te,p.f1,p.f2,p.f3,p.lx,p.lz;x,y,z=V.T;pl=ss(.35,.65,pl)*(1-p.gu);n=p.n
    # peau : épaisse, grise et brune, semée de petits os
    c=np.broadcast_to(FO,(len(V),3)).copy();c=mel(c,SO,ss(.42,.62,f1+.3*(f3-.5))*.55);c=mel(c,CL,ss(.55,.70,n(9,3,43))*.35);d1,t1=centres(V/.020,23,.8);pe_=ss(.55,.22,d1)*(1-te*ss(.45,.65,lx))*ss(.30,.55,t1);c=c*(1-.38*(1-pe_)*p.pe)[:,None];c=mel(c,CL,pe_*(t1>.6)*.16*p.pe)
    ex,ey,ez,er=t.ye;c=mel(c,CL,te*ss(.60,.85,lx+.10*(f1-.5))*.60);c=mel(c,SO,te*np.exp(-(np.hypot((lx-ex)/2.0,(lz-ez)/1.5)/er)**4)*.80);c=mel(c,CL*1.1,te*np.exp(-((np.hypot((lx-ex)/1.15,lz-ez)/er-1.25)/.28)**2)*.75);nz=te*ss(.880,1.010,lx+.10*(f1-.5))*ss(-.13,-.06,lz)*ss(.33,.26,lz);c=mel(c,A(.105,.068,.050)*(.7+.6*f2)[:,None],nz*.75);c=mel(c,NO,tache(p,.990,.098,.183,.042)*te*.95)
    li=te*ss(.024,.008,np.abs(lz-np.interp(lx,t.X,LI)))*(lx>.15);c=mel(c,NO*1.8,li*.6)
    dep=p.pe*(1-pl)*(.0030*pe_*(1-nz)+.007*(f1-.5)*(1-te))+plis(p,U,.055,1.1)*(1-pl)-.0016*te*pli((lz+.5*(lx-.7)+.04*f1)/.040,.25)*ss(.62,.72,lx)*ss(.95,.85,lx)*p.pe;c=c*(.62+.76*f2)[:,None]
    # carapace : rosettes
    ca=pl*(np.abs(dome(x,y,z))<.030)*(z>zc(x,y)+.050)*(x>.47);i=np.nonzero(ca>.01)[0];bd,dc,an,nu=[np.full(len(V),v) for v in(1.,1.,0.,0)];b_=rosette(V[i]);bd[i],dc[i],an[i],nu[i]=b_;v=np.random.default_rng(6).random((len(G),3))[nu.astype(int)]
    jo=ss(.0030,.0006,bd);ro=dc+.0012*(n(60,2,81)-.5);an_=ss(.0028,.0008,np.abs(ro-.0118))*(1-jo);k=8;ray=ss(.80,1.,np.cos(k*(an+v[:,0]*6.3)))*ss(.0118,.0135,ro);cen=ss(.0118,.0095,ro)
    dep=dep+ca*(-.0034*jo-.0026*an_-.0016*ray*(1-jo)+.0006*cen+.0012*(v[:,1]-.5)+.0008*(f2-.5))
    k_=mel(np.broadcast_to(OS*.70,(len(V),3)),CR_,cen*.80);k_=k_*(.80+.42*v[:,2])[:,None];k_=mel(k_,JO,np.clip(jo*.88+an_*.55+ray*.38,0,1));k_=mel(k_,A(.300,.125,.055),ss(.50,.68,n(3.2,3,51))*.42)
    # bord, casque, queue : os plus clair, creux sombres
    au=pl*(1-ca);d2,t2=centres(V/.030,31,.7);b2=ss(.86,.62,d2);cq=te*au;ra=np.hypot(y,z-np.interp(x,TQ[::-1,0],TQ[::-1,2]))/np.interp(x,TQ[::-1,0],TQ[::-1,3]);sa=np.where(x<.50,ss(.92,1.14,ra),ss(-.002,.016,dome(x,y,z)))
    o_=mel(np.broadcast_to(OS*.62,(len(V),3)),CR_,sa*.70)*(.75+.5*f2)[:,None];o_=mel(o_,mel(np.broadcast_to(JO*2.2,(len(V),3)),CR_*.72,b2)*(.78+.40*t2)[:,None],cq);o_=mel(o_,JO*1.6,(x<.50)*(x>.13)*(1-cq)*ss(1.00,.88,ra)*.75);dep=dep+cq*.0036*b2+au*(1-cq)*.0014*(n(75,3,82)-.5)
    k_=k_*ca[:,None]+o_*(1-ca)[:,None];sal=ss(.62,.36,z+.16*(f1-.5));k_=mel(k_,A(.150,.092,.052),sal*.42*(1-cq));k_=mel(k_,A(.100,.105,.045),ss(.56,.68,n(7,4,61))*ss(.55,.95,z)*.28*(1-cq));k_=k_*(.84+.32*f2)[:,None];c=c*(1-pl)[:,None]+k_*pl[:,None]
    ks=mel(np.broadcast_to(A(.150,.105,.068),(len(V),3)),A(.050,.036,.027),f1);c=c*(1-p.co[:,None])+ks*(.65+.7*f2)[:,None]*p.co[:,None];lv=mel(np.broadcast_to(A(.38,.15,.12),(len(V),3)),(.12,.03,.028),ss(.45,.18,lx));c=mel(c,lv*(.8+.4*f2)[:,None],p.gu*(lz<.02)*te);c=mel(c,A(.140,.080,.060),p.gu*(lz>.15)*(lx<.2)*.95);c=mel(c,NO*.6,p.gu*(lx>.88)*(lz>.02)*.95)
    return c,dep,(.75*p.pe*(1-.5*nz)*(1-p.co))*(1-pl),.35*p.pe
def poids_(v,W,noms):                                             # le corps est si large qu'il retenait la peau du visage : devant la carapace, tout suit la tête, comme les yeux
    k=noms.index('tete');x=v[:,0]-.22*np.maximum(v[:,2]-.55,0);n=np.maximum(W[:,k],ss(1.70,1.80,x));r=W.copy();r[:,k]=0;r*=((1-n)/np.maximum(r.sum(1),1e-6))[:,None];r[:,k]=n;return r/r.sum(1,keepdims=True)
finit(s,'glyptotherium',peau_,1.02,OUT,H>.0060,lambda c:t.loc(c)[0]>-.10,tris=36000,tn=2048,rough=.80,ombre=.40,relief=.0030,grain=(150.,260.),iris=(.150,.070,.028),pupille=(1.,.9),teteuv=1.55,dents=(.70,.60,.42),cb=A(-.25,0,0),poids=poids_)
