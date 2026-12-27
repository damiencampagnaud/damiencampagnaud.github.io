# Quetzalcoatlus northropi, 10,7 m d'envergure, 5 m de haut debout. Proportions des ailes, du cou, du corps et des pattes mesurées sur le squelette dessiné par LancianIdolatry (Commons, CC BY-SA 4.0) ; crâne d'après M. Witton et D. Naish, 2008 (CC BY 3.0) et le petit Quetzalcoatlus lawsoni.
# De Q. northropi on n'a que des os de l'aile : cou, tête, corps et pattes viennent de Q. lawsoni, agrandi. Pas de dents. Supposés : couleurs, duvet (connu chez d'autres ptérosaures), forme exacte de la crête, contour des ailes, attache de la peau à la patte.
# Unité : 10 cm. Sculpté ailes ouvertes, debout. « repos » : deuxième forme de la peau, rangée entre le bras et le grand doigt ; le jeu passe de l'une à l'autre (m.forme), la table REPOS replie les os.
import sys,os
OUTILS,OUT,TX=sys.argv[-3],sys.argv[-2],int(sys.argv[-1]);sys.path[:0]=[os.path.dirname(os.path.abspath(__file__)),OUTILS]
from plumes import *
a=Animal('quetzalcoatlus');H=np.random.default_rng(8);NOIR,BRUN,ROUX,CREME,PEAU,SABLE,OR,ROUGE,ARD=A(.030,.024,.024),A(.070,.043,.030),A(.26,.105,.038),A(.66,.52,.35),A(.150,.108,.080),A(.185,.100,.052),A(.66,.33,.040),A(.46,.050,.018),A(.050,.055,.068)
V_=lambda *q:np.array(q,float);pt=lambda p,r,k=1.:(*p,r,r*k);n_=lambda p,q,t:p*(1-t)+q*t
# ---------- os de l'aile : ouverte (S) et repliée (R)
S_,E_,P_,K_,J1,J2,J3,JT=V_(4.5,3.3,23.4),V_(1.6,8.0,24.1),V_(6.25,14.75,24.5),V_(10.0,25.4,24.8),V_(8.75,43.2,24.9),V_(7.57,48.8,24.8),V_(6.44,52.25,24.6),V_(6.1,53.3,24.5)
HA,GE,CH=V_(-6.0,1.5,21.0),V_(-3.9,2.6,13.8),V_(-5.75,2.5,1.15);S=[S_,E_,P_,K_,J1,J2,J3,JT];NOMS=['aile','avant','paume','doigt1','doigt2','doigt3']
vise=[V_(1.2,5.6,19.9),V_(4.9,5.7,12.4),V_(5.7,5.7,1.05),V_(1.5,7.9,18.2),V_(.95,8.35,23.9),V_(.85,8.6,27.5),V_(.85,8.7,28.6)];R=[S_]
for i,q in enumerate(vise):R.append(R[-1]+un(q-R[-1])*np.linalg.norm(S[i+1]-S[i]))
R[3]=R[3]+0;pl=lambda Q:-np.cross(Q[1]-Q[0],Q[2]-Q[1]);G={}
for i,n in enumerate(NOMS):
    d0,d1=S[i+1]-S[i],R[i+1]-R[i];n0,n1=(pl(S),pl(R)) if i<2 else (V_(0,0,1),V_(.15,1,0) if i==2 else V_(.12,1,-.1));M=rot(d0,n0,d1,n1);G[n+'_G']=(M,R[i]-M@S[i])
for n in('torse','bassin','cuisse_G','jambe_G','pied_G'):G[n]=(np.eye(3),V_(0,0,0))
a.G=G;par=np.eye(3);TAB={}
for n in NOMS:M=G[n+'_G'][0];TAB[n]=axe_angle(par.T@M);par=M
print('plumes : REPOS =','{'+','.join(f'{k}:{json.dumps(v,separators=(",",":"))}' for k,v in TAB.items())+'}','| genou du poignet',np.round(R[3],2),'bout du doigt',np.round(R[-1],2))
def pose(P,w):                                                   # place un point de l'aile ouverte dans l'aile repliée
    o=np.zeros_like(P)
    for n,q in w.items():M,t=G[n];o+=np.asarray(q)[:,None]*(P@M.T+t)
    return o
def bras_w(y,sec=.02):                                           # poids le long du bras ; coupure nette à la jointure du grand doigt, qui tourne d'un demi-tour
    B=[3.7,8.0,14.75,25.4,43.2,48.8];L=[1.3,1.3,1.3,sec,1.0,.8];s=[1-ss(b-l,b+l,y) for b,l in zip(B,L)];N=['torse']+[n+'_G' for n in NOMS];w=[s[0]]+[(1-s[i])*s[i+1] for i in range(5)]+[1-s[5]];w[-1]=(1-s[5]);t=sum(w)+1e-9;return {n:q/t for n,q in zip(N,w)}
poids=lambda u,P:bras_w(np.abs(P[:,1]))
# ---------- corps et cou
CO=Tube([(-9.9,0,19.9,.05,.05),(-9.7,0,20.0,.22,.20),(-8.7,0,21.1,.65,.55),(-7.6,0,21.7,1.35,1.10),(-6.2,0,21.8,1.95,1.75),(-4.0,0,22.1,2.35,2.20),(-1.5,0,22.9,2.55,2.45),(1.0,0,23.8,2.85,2.70),(3.0,0,24.5,3.0,2.80),(5.0,0,25.5,2.55,2.45),(6.6,0,26.4,1.95,2.0),(8.6,0,27.8,1.60,1.75),(10.6,0,29.5,1.45,1.60),(12.7,0,31.8,1.36,1.50),(15.5,0,34.9,1.30,1.42),(18.2,0,39.0,1.26,1.36),(20.2,0,42.8,1.26,1.36),(21.4,0,45.4,1.28,1.42),(22.2,0,47.2,1.15,1.35),(22.9,0,48.2,.7,.8),(23.2,0,48.6,0,0)]);ux=lambda x:float(np.interp(x,CO.D[:,0],CO.S))
wc=chaine([0,ux(-7.6),ux(-2.5),ux(5.6),ux(9.8),ux(14.2),ux(18.6),1.05],['queue','bassin','torse','cou1','cou2','cou3','cou4'])
for q in(('bassin',(-5.5,0,21.8),(-8,0,21.6),''),('queue',(-7.8,0,21.6),(-9.9,0,19.9),'bassin'),('torse',(-5.0,0,21.6),(4.5,0,25.0),'bassin'),('cou1',(5.6,0,25.8),(9.8,0,28.8),'torse'),('cou2',(9.8,0,28.8),(14.2,0,33.4),'cou1'),('cou3',(14.2,0,33.4),(18.6,0,39.7),'cou2'),('cou4',(18.6,0,39.7),(22.0,0,46.6),'cou3')):a.os(*q)
RAMPE=np.stack([CREME*1.05,CREME*.80,A(.44,.27,.150),ROUX*1.10,A(.150,.066,.032),BRUN*1.05,NOIR*1.35]);NR=len(RAMPE)
def ton(P,n):                                                    # robe, de 0 (crème : gorge, ventre) à 1 (manteau sombre) ; nuque rousse
    x=P[:,0];t=n[:,2]*.8-n[:,0]*.45*ss(6,12,x)+.26*(fbm(P*np.array([.35,.8,.35]),3,44)-.5);return ss(-.50,.40,t)*(1-.36*ss(8,17,x))
def teinte(P,n,b):q=np.clip(ton(P,n)+.10*(b-.5),0,1)*(NR-1);return np.stack([np.interp(q,np.arange(NR),RAMPE[:,k]) for k in range(3)],1)
def p_corps(u,v,P,n):b=fbm(P*np.array([.7,3,3]),4,3);return teinte(P,n,b)*(.50+.7*b)[:,None],.05*b
a.piece(CO,np.unique(np.r_[np.linspace(0,ux(5),22),np.linspace(ux(5),1,40)]),18,lambda u,X:wc(u),p_corps,dens=.30)
for q in zip(NOMS,S[:6],S[1:6]+[JT],['torse']+NOMS):a.os(*q,True)
for q in(('cuisse',HA,GE,'bassin'),('jambe',GE,CH,'cuisse'),('pied',CH,CH+V_(3.6,.3,-.9),'jambe')):a.os(*q,True)
# ---------- peau de l'aile
av=cat([(*q,0) for q in(S_,E_,P_)],14)[:,:3];av=np.vstack([av,cat([(*q,0) for q in(P_,K_*.5+P_*.5+V_(.25,0,0),K_,K_*.5+J1*.5+V_(.35,0,0),J1,J1*.5+J2*.5+V_(.2,0,0),J2,J2*.5+J3*.5+V_(.15,0,0),J3,JT)],10)[1:,:3]]);av[:,1]=np.maximum.accumulate(av[:,1]+1e-4*np.arange(len(av)));bord=lambda y:np.stack([np.interp(y,av[:,1],av[:,k]) for k in(0,2)],1)
fy,fx=zip(*[(3.0,-4.4),(5.5,-5.4),(8,-5.6),(11,-5.0),(14,-3.6),(17.5,-1.6),(21.5,.5),(26,2.6),(32,4.5),(40,5.7),(48,6.2),(51.5,6.0),(53.2,5.9)]);fuite=lisse(fy,fx)
FL=np.array([(4.4,3.0,23.6),(1.4,2.85,22.6),(-1.6,2.55,21.9),(-4.6,2.5,20.3),(-5.4,2.9,17.6),(-4.3,3.2,14.2),(-4.4,3.0,11.6)]);VF=[0,.2,.38,.55,.7,.86,1.]
YL=lambda u:3.3+(53.28-3.3)*(1-(1-u)**1.18)
flanc=lambda v:np.stack([np.interp(v,VF,FL[:,k]) for k in range(3)],1)
def f_aile(u,v):
    yl=YL(u);q=bord(yl);yt=np.where(yl<30,3.0+(yl-3.3)/26.7*27.,yl);w=v**.9;x0=q[:,0]-.10;x1=np.minimum(fuite(yt),x0-.02);fe=.16*np.sin(yt*1.9+1.2*np.sin(yt*.41))*ss(6,11,yt)*ss(53,46,yt)*w;x=x0+(x1+fe-x0)*w;y=yl+(yt-yl)*w;c=x0-x1;zt=np.interp(yt,[3.0,5.5,8,11,14,18,26,53.3],[11.6,14.6,17.4,20.0,21.8,23.0,24.0,24.3]);z=q[:,1]+(zt-q[:,1])*w**1.25+.085*c*np.sin(np.pi*v**.75)*ss(8,16,yt)+.05*np.sin(yt*1.3+v*5)*v
    X=np.stack([x,y,z],1);g=np.clip(1-u/.10,0,1)**1.6;B0=np.stack([x0[:]*0+4.4+(-4.4-4.4)*w,yl*0+3.3-.3*w,23.4-11.8*w**1.25],1);return X+(flanc(v)-B0)*g[:,None]
def w_aile(u,v,sec=.02):                                         # devant : suit le bras ; près du corps et derrière : suit le flanc, la cuisse, la jambe
    y=YL(u);w=bras_w(y,sec);k=np.maximum(np.clip(1-u/.10,0,1)**1.2,ss(17,5,y)*ss(.05,.95,v)*.9);ja=ss(.93,1.02,v)*.6;cu=ss(.50,.72,v)*(1-ja);co=1-ja-cu;o={n:q*(1-k) for n,q in w.items()};o['torse']=o['torse']+k*co*ss(.5,.2,v);o['bassin']=k*co*(1-ss(.5,.2,v));o['cuisse_G']=k*cu;o['jambe_G']=k*ja;return o
DO1=np.array(R[3:]);LD=np.r_[0,np.cumsum(np.linalg.norm(np.diff(DO1,axis=0),axis=1))];doigt_R=lambda s:np.stack([np.interp(s,LD,DO1[:,k]) for k in range(3)],1)
BAS=np.array([(-4.4,3.0,11.6),(-3.0,3.0,14.4),(-1.3,3.4,16.4),(.4,4.6,16.7),(1.6,6.3,15.9)]);YB=[3.3,5.6,8.0,10.2,12.4]
def f_repos(u,v):                                                # la même peau, aile repliée
    y=YL(u);L0=np.stack([bord(y)[:,0]-.10,y,bord(y)[:,1]],1);L=pose(L0,bras_w(y));w=v**.9
    tr=np.stack([np.interp(y,YB,BAS[:,k]) for k in range(3)],1);s=np.interp(y,[12.4,14.75,25.4],[15.0,11.4,0.]);k=ss(11.2,13.4,y)[:,None];tr=tr*(1-k)+(doigt_R(s)-V_(0,.25,0))*k
    ext=y>25.4;s2=np.interp(y,[25.4,43.2,48.8,52.25,53.3],LD);DR=doigt_R(s2);la=.95*ss(25.4,33,y)*ss(53.3,40,y)+.12*ss(25.4,28,y)*ss(53.3,51,y);tr=np.where(ext[:,None],DR+np.stack([la,-.22+0*y,.0*y],1),tr)
    X=L+(tr-L)*w[:,None];cr=ss(9,13,y)*ss(25.4,20,y);X[:,1]+=.18*np.sin(v*22+y*.4)*cr*np.sin(np.pi*v);X[:,1]+=.55*np.sin(np.pi*v)*ss(8,4,y)*ss(3.3,4.4,y)
    g=np.clip(1-u/.10,0,1)**1.6;y0=np.full(len(u),3.3);L1=pose(np.stack([bord(y0)[:,0]-.10,y0,bord(y0)[:,1]],1),bras_w(y0));D0=L1+(BAS[0]-L1)*w[:,None];return X+(flanc(v)-D0)*g[:,None]
def p_aile(u,v,P,n):
    y=YL(u);x=P[:,0];Q=np.stack([u*70,v*9,0*u],1);b=fbm(P*np.array([.30,.18,0])+3,4,31);b2=fbm(P*np.array([1.1,.8,0]),4,32);fi=(v*1.0-u*2.4)*34+1.2*b;s_=.5+.5*np.cos(2*np.pi*fi);fin=.5+.5*np.cos(2*np.pi*(v*1.0-u*2.4)*92)
    ve=np.abs(fbm(np.stack([x*.36+y*.05,y*.22,0*x+4],1),4,33)-.5);ve=ss(.030,.006,ve)*ss(.0,.10,v)*ss(46,34,y);c=mel(np.broadcast_to(SABLE,(len(u),3)),ROUX*1.15,ss(.35,.7,b)*.6);c=mel(c,NOIR*1.6,np.maximum(ss(.20,.02,v)*.75,ss(31,50,y+6*(b-.5))*.92));c=mel(c,NOIR*1.8,ss(.80,.97,v+.12*(b-.5))*.75);c=mel(c,BRUN*1.3,ss(.50,.62,b2)*.34);c=mel(c,ROUGE*.7,ve*.30);c=mel(c,BRUN*1.3,ss(7,3.5,y)*.55)
    c=mel(c,PEAU*.8,ss(10,6,y)*ss(.9,.3,v)*.45);return c*1.45*(.62+.30*s_+.16*fin+.45*(b2-.4))[:,None],.055*s_+.010*fin+.03*ve+.02*b2
uy=lambda y:1-(1-(y-3.3)/49.98)**(1/1.18)
UA=np.unique(np.r_[np.linspace(0,uy(14.75),20),np.linspace(uy(14.75),uy(25.3),11),uy(25.42),np.linspace(uy(25.42),1,24)])
i=a.piece(Nappe(f_aile,72,20,(.5,.4,(0,0,1))),UA,10,None,p_aile,sym=True,dens=1.05,ombre=lambda u:.35+0*u,mat='membrane');a.p[i]['os2']=w_aile;a.p[i]['repos']=f_repos
def f_pro(u,v):                                                  # petite peau devant le bras, de l'épaule au poignet
    y=2.2+12.4*u;q=bord(np.maximum(y,3.3));L=np.stack([q[:,0]+.1,y,q[:,1]],1);return L+(AVT[0]*(1-u)[:,None]+AVT[1]*u[:,None]-V_(1,0,.6)*(.9*np.sin(np.pi*u))[:,None]-L)*v[:,None]
AVT=(V_(7.0,1.5,25.6),V_(6.95,14.6,24.4))
w_pro=lambda u,v:bras_w(2.2+12.4*u+1.2*(1-u))
def f_pro_R(u,v):
    L=f_pro(u,0*v);w=w_pro(u,v);A0=pose(L,w);fin=R[2]+un(R[3]-R[2])*.1+V_(.75,0,0);D=AVT[0]*(1-u)[:,None]+fin*u[:,None]-(AVT[0]*0+V_(1.0,-.2,-.2))*(1.0*np.sin(np.pi*u))[:,None];return A0+(D-A0)*v[:,None]
i=a.piece(Nappe(f_pro,13,5,(.5,.5,(0,0,1))),18,6,None,lambda u,v,P,n:(lambda b,s_:(mel(np.broadcast_to(SABLE*1.05,(len(u),3)),BRUN*1.3,ss(.4,.7,b)*.6+.3*ss(.5,.0,v))*(.7+.3*s_)[:,None],.015*s_))(fbm(P*np.array([.5,.3,0]),4,34),.5+.5*np.cos(v*50+u*9)),sym=True,dens=1.,mat='membrane');a.p[i]['os2']=w_pro;a.p[i]['repos']=f_pro_R
# ---------- bras et grand doigt
def p_bras(u,v,P,n):
    y=np.abs(P[:,1]);b=fbm(P*np.array([1.2,.5,1.2]),4,35);b2=fbm(P*4,3,36);d,t=centres(P*2.6,3,.8);e=ss(.62,.28,d);l=ss(7.5,11,y);c=mel(np.broadcast_to(PEAU*1.15,(len(u),3)),BRUN*1.4,ss(.4,.65,b)*.6);c=mel(c,NOIR*1.7,ss(16,25,y+3*(b-.5))*.85);c=mel(c,ROUX*.8,ss(.5,.7,b2)*.25);r_=.5+.5*np.cos((y+1.6*b)*5.2);return c*(.85+.85*b2)[:,None]*(1-.40*(1-e)*l)[:,None]*(1-.16*r_*l)[:,None],.060*e*l+.05*b2-.03*r_*l
BR=Tube([(*(S_+(.1,-3.0,.2)),0,0),pt(S_+(.1,-2.9,.2),1.2),pt(S_+(.15,-1.7,.1),1.75),pt(S_+(.1,-.2,.1),1.72),pt(n_(S_,E_,.45)+(.25,0,0),1.30),pt(E_-(-.1,.7,0),.95),pt(E_+(-.12,.3,0),.88),pt(n_(E_,P_,.22),1.10),pt(n_(E_,P_,.6),.84),pt(n_(E_,P_,.9),.68),pt(P_,.86,.95),pt(n_(P_,K_,.10),.72),pt(n_(P_,K_,.5),.60),pt(n_(P_,K_,.90),.60),pt(K_+(0,-.25,0),.72,.95),pt(K_+(0,.25,0),.66,.95),pt(K_+(-.03,.62,0),.42,.95),(*(K_+(-.05,.78,0)),0,0)],large=(1,0,0));a.piece(BR,46,12,poids,p_bras,sym=True,dens=.85)
dq=[]
for A_,B_,r0,r1 in((K_,J1,.56,.40),(J1,J2,.38,.28),(J2,J3,.25,.17),(J3,JT,.16,.06)):
    for t in(.0,.08,.5,.92):k=n_(A_,B_,t);dq.append(pt(k+V_(np.interp(t,[0,.5,1],[0,.22,.03]),0,0),(r0*(1-t)+r1*t)*(1.30 if t==0 else 1.05 if t==.92 else .92),.85))
a.piece(Tube(dq+[(*JT,.05,.04),(*(JT+V_(-.1,.1,0)),0,0)],large=(1,0,0)),44,9,lambda u,P:{**bras_w(np.maximum(np.abs(P[:,1]),25.45)),},p_bras,sym=True,dens=.8)
a.piece(Tube([pt(P_+V_(.2,-.2,.1),.34),pt(P_+V_(.8,-1.6,-.1),.24),pt(P_+V_(.35,-4.0,-.4),.14),(*(P_+V_(-.1,-5.2,-.5)),0,0)],large=(1,0,0)),9,7,poids,p_bras,sym=True,dens=.7)      # os ptéroïde
def p_griffe(u,v,P,n):b=fbm(P*5,3,15);return mel(np.broadcast_to(A(.10,.075,.055),(len(u),3)),A(.014,.011,.010),ss(.1,.7,u))*(.7+.5*b)[:,None],.008*b
def griffe(B,d,cb,L,r,os_):
    d,cb=un(d),un(cb);a.piece(Tube([(*(B+d*L*math.sin(t*1.75)/1.75*1.35+cb*L*(1-math.cos(t*1.75))/1.75*1.35),r*(1-t**1.6)*.62+1e-3,r*(1-t**1.6)+1e-3) for t in np.linspace(0,1,8)],large=np.cross(d,cb)),8,8,os_,p_griffe,sym=True,dens=1.3)
def doigt(B,d,L,r,gr,os_,arc=.35,T=None,bas=V_(0,0,-1)):         # doigt posé au sol : il se cambre puis redescend ; T : place un point du sol dans la pose sculptée
    T=T or (lambda p:p);D=(lambda q:T(q)-T(q*0));B,d=np.asarray(B,float),un(d);q=[B+d*L*t-bas*arc*math.sin(math.pi*t)+bas*(B[2]-r*.9)*t for t in np.linspace(0,1,7)];a.piece(Tube([pt(T(p),r*k) for p,k in zip(q,(1.25,.95,1.15,.88,1.08,.88,1.0))]+[(*T(q[-1]+d*.12),0,0)],large=D(V_(-d[1],d[0],0))),12,8,os_,p_pied,sym=True,dens=1.2);e=un(q[-1]-q[-2]*1.);griffe(T(q[-1]-e*.1+V_(0,0,.12)),D(un(d+V_(0,0,.25))),D(bas),gr,r*.9,os_)
def p_pied(u,v,P,n):b=fbm(P*1.4,4,37);d,t=centres(P*3.4,3,.8);e=ss(.60,.28,d);c=mel(np.broadcast_to(PEAU*.62,(len(u),3)),NOIR*1.8,ss(.35,.65,b)*.75);return c*(.90+.8*b)[:,None]*(1-.42*(1-e))[:,None],.055*e
Mi,ti=G['paume_G'];iT=lambda p:Mi.T@(p-ti);Z0=R[3]
for an,l,g_ in((38,2.0,1.4),(84,2.5,1.55),(128,2.9,1.55)):an=math.radians(an);d=V_(math.cos(an),math.sin(an),0);doigt(Z0+d*.30+V_(0,0,-.40),d,l,.38,g_,'paume_G',.25,iT)
a.piece(Tube([pt(iT(Z0+V_(-.35,.05,.75)),.35),pt(iT(Z0+V_(-.20,.1,.10)),.74,.80),pt(iT(Z0+V_(.05,.12,-.42)),.86,.74),pt(iT(Z0+V_(.55,.25,-.60)),.52,.55),(*iT(Z0+V_(1.05,.4,-.66)),0,0)],large=iT(V_(0,1,0))-iT(V_(0,0,0))),10,10,'paume_G',p_pied,sym=True,dens=1.)         # coussin de la main, sous la jointure
# ---------- pattes arrière : pied posé à plat, quatre longs doigts
def p_patte(u,v,P,n):z=P[:,2];b=fbm(P*np.array([1.2,1.2,.5]),4,35);d,t=centres(P*2.6,3,.8);e=ss(.62,.28,d)*ss(15,10,z);c=mel(np.broadcast_to(PEAU*1.15,(len(u),3)),BRUN*1.4,ss(.4,.65,b)*.6);c=mel(c,teinte(P,n,b),ss(14,18,z)*.8);c=mel(c,NOIR*1.7,ss(9,3,z+2*(b-.5))*.85);return c*(.75+1.0*b)[:,None]*(1-.40*(1-e)*ss(15,10,z))[:,None],.060*e
PA=Tube([(*(HA+(.0,-.6,1.3)),0,0),pt(HA+(.0,-.6,1.1),.9),pt(HA+(.0,-.4,.4),1.55),pt(HA+(.1,.1,-.6),1.85,.80),pt(n_(HA,GE,.40)+(-.1,.1,0),1.62,.72),pt(n_(HA,GE,.78),1.05,.80),pt(GE+(.12,0,.1),.82),pt(n_(GE,CH,.14)+(-.12,0,0),.86),pt(n_(GE,CH,.32)+(-.12,0,0),.76),pt(n_(GE,CH,.65),.50),pt(n_(GE,CH,.93),.46),pt(CH,.60,.55),pt(CH+(-.05,0,-.65),.50,.52),(*(CH+V_(0,0,-1.0)),0,0)],large=(1,0,0))
def w_patte(u,P):z=P[:,2];k=ss(23,19.8,z);j=1-ss(12.9,14.7,z);p=1-ss(.75,1.6,z);return {'bassin':1-k,'cuisse_G':k*(1-j),'jambe_G':k*j*(1-p),'pied_G':k*j*p}
a.piece(PA,40,13,w_patte,p_patte,sym=True,dens=.85)
a.piece(Tube([pt(CH+(-.75,.0,-.72),.20),pt(CH+(-.45,0,-.62),.42,.40),pt(CH+(.3,.02,-.42),.62,.60),pt(CH+(1.5,.08,-.58),.70,.46),pt(CH+(2.4,.14,-.72),.72,.34),(*(CH+V_(2.9,.16,-.80)),0,0)],large=(0,1,0)),14,12,'pied_G',p_pied,sym=True,dens=1.)
for an,l,y in((-9,2.0,-.45),(1,2.5,-.12),(11,2.5,.22),(22,2.0,.56)):an=math.radians(an);doigt(CH+V_(2.1,.12+y,-.72),V_(math.cos(an),math.sin(an),0),l,.27,.85,'pied_G',.12)
# ---------- tête, 2,35 m : long bec sans dents, grande ouverture du crâne recouverte de peau, crête
LT=23.5;X_=[0,.03,.07,.12,.17,.22,.30,.42,.55,.68,.80,.90,.965,1];T_=[.030,.070,.094,.108,.117,.119,.110,.090,.069,.050,.033,.0185,.008,0];LB=[.020,.040,.049,.050,.048,.045,.040,.033,.0262,.0198,.0142,.0092,.005,0]
XM=[.0,.03,.08,.15,.25,.40,.55,.70,.85,.955,.992];HM=[.014,.036,.054,.056,.049,.041,.036,.026,.0145,.006,.0015]
C_=Crane((21.6,0,47.3),-21,LT,X_,T_,LB,XM,HM);a.os('tete',C_.w(.07,0,.04),C_.w(.97,0,.01),'cou4');a.os('machoire',C_.w(.085,0,-.004),C_.w(.95,0,-.01),'tete')
fen=lambda x,z:ss(1.12,.72,np.hypot((x-.315-.9*(z-.05))/.150,(z-.012-.40*np.interp(x,X_,T_))/(.36*np.interp(x,X_,T_)+1e-6)))      # contour de la grande ouverture
def f_haut(u,v):
    x=1-(1-u)**1.25;t=2*np.pi*(v-.25);c,q=np.cos(t),np.sin(t);w,h=np.maximum(C_.lar(x),0),np.maximum(C_.top(x),0);k=np.maximum(q,0);z=np.where(q>0,h*np.abs(q)**.92,.004*np.abs(q)*ss(1.,.9,x));y=w*np.sign(c)*np.abs(c)**.80*(1-(.18+.42*ss(.25,.6,x))*k);return C_.w(x,y*(1-.20*fen(x,z)),z)
def f_mach(u,v):
    x=XM[0]+(XM[-1]-XM[0])*(1-(1-u)**1.25);t=2*np.pi*(v-.25);c,q=np.cos(t),np.sin(t);w,h=np.maximum(C_.lar(np.minimum(x,.995)),0)*np.interp(x,[0,.2,.5,1],[.90,.965,.965,.93]),np.maximum(C_.bas(x),0);k=np.maximum(-q,0);return C_.w(x,w*np.sign(c)*np.abs(c)**.82*(1-(.15+.40*ss(.3,.6,x))*k),np.where(q<0,-h*np.abs(q)**.92+.0016,.0016))
OE=(.108,.047,.066);RO=.0165
def corne(P,x,z,b,k):                                            # bec : fibres dans le sens de la longueur, petits éclats, pointe sombre
    f=fbm(np.stack([x*9,P[:,1]*3.2,z*190],1),4,k);f2=fbm(np.stack([x*26,P[:,1]*7,z*420],1),3,k+1);c=mel(np.broadcast_to(A(.46,.31,.165),(len(x),3)),A(.20,.115,.060),ss(.40,.66,f)*.8);c=mel(c,ARD*.9,ss(.52,.86,x+.10*(f-.5)));return c*(.72+.36*f2+.25*(f-.5))[:,None],.030*f+.014*f2
def p_tete(u,v,P,n):
    x,y,z=C_.loc(P);b=fbm(P*1.0,4,22);b2=fbm(P*4,3,23);d,t=centres(P*3.6,5,.8);e=ss(.60,.28,d);T=np.interp(x,X_,T_);k=z/np.maximum(T,.004);F=fen(x,z);c=mel(np.broadcast_to(PEAU*1.2,(len(u),3)),BRUN*1.1,ss(.35,.8,k+.35*(b-.5))*.85);c=mel(c,CREME*.7,ss(.30,.02,k+.25*(b-.5))*.6);c=c*(1-.28*(1-e))[:,None];r=.032*e
    cb,rb=corne(P,x,z,b,60);bo=ss(.235,.30,x+.05*(b-.5)-.35*(k-.5)*.12);c=mel(c,cb,bo);r=r*(1-bo)+rb*bo;ri=fbm(np.stack([x*70,z*30,0*x],1),3,71);co=mel(np.broadcast_to(OR,(len(u),3)),ROUGE*1.1,ss(.62,.92,x*2.1+.25*(b-.5)+.10*k));co=co*(.70+.45*ri+.2*b2)[:,None];c=mel(c,co,F*.96);r=r*(1-F)+.028*ri*F;bd=np.clip(F*(1-F)*4,0,1);c=mel(c,NOIR*1.5,bd*.55);c=mel(c,ROUX*(.6+.8*b)[:,None],ss(.060,.035,x+.02*(b2-.5)))
    na=np.hypot((x-.455-.9*(z-.030))/.020,(z-.034)/.0042);c=mel(c,A(.006,.004,.004),ss(1.15,.7,na)*.95);c=mel(c,A(.012,.008,.006),ss(.0022,.0004,z)*(n@C_.h<.6)*ss(.05,.09,x)*.7);ro=np.hypot(x-OE[0],z-OE[2])/RO;c=mel(c,NOIR*1.4,ss(2.3,1.3,ro)*.85);c=mel(c,NOIR*1.6,ss(.014,.004,np.abs(z-OE[2]+.30*(x-OE[0])))*ss(.085,.10,x)*ss(.20,.15,x)*.6)
    return c*(.66+.42*b+.32*b2)[:,None],r-.10*F-.12*ss(1.35,.5,na)+.02*b2
def p_mach(u,v,P,n):
    x,y,z=C_.loc(P);b=fbm(P*1.0,4,24);b2=fbm(P*4,3,25);d,t=centres(P*3.6,6,.8);e=ss(.60,.28,d);g=(n@C_.h>.6)*1.;c=mel(np.broadcast_to(PEAU*1.15,(len(u),3)),CREME*.8,ss(-.004,-.035,z+.02*(b-.5))*.75);c=mel(c,OR*.8,ss(.30,.12,x)*ss(-.012,-.034,z+.02*(b-.5))*.75);c=c*(1-.28*(1-e))[:,None];cb,rb=corne(P,x,z,b,64);bo=ss(.27,.36,x+.06*(b-.5));c=mel(c,cb,bo);c=mel(c,A(.17,.05,.045),g);return c*(.66+.42*b+.32*b2)[:,None],(.032*e*(1-bo)+rb*bo)*(1-g)+.02*b2
a.piece(Nappe(f_haut,LT*1.1,LT*.24,(.5,.5,C_.h)),54,24,'tete',p_tete,dens=1.9,ombre=lambda u:.45+0*u,mat='bec');a.piece(Nappe(f_mach,LT*1.02,LT*.20,(.5,.0,-C_.h)),44,16,'machoire',p_mach,dens=1.6,ombre=lambda u:.45+0*u,mat='bec')
XC=[.050,.075,.11,.15,.19,.225,.250,.262,.268];ZC=[.094,.134,.172,.206,.234,.252,.254,.232,.120];cz=lisse(XC,ZC)
def f_crete(u,v):                                                # crête : lame mince, bord arrondi
    x=.050+.218*u;s=np.clip(np.sin(np.pi*v),0,1);b0=C_.top(x)-.010;top=np.maximum(cz(x),b0+.001);e=np.where(v<.5,1,-1)*(.0125*(1-s)**.55*np.sin(np.pi*np.clip(u*.94+.03,0,1))**.5+.0010*(s<.999));xl=x+.012*s*ss(.75,1.,u)*0;return C_.w(xl,e,b0+(top-b0)*s**.85)
def p_crete(u,v,P,n):x,y,z=C_.loc(P);h=np.clip((z-C_.top(x))/np.maximum(cz(x)-C_.top(x),.004),0,1);b=fbm(P*1.2,4,72);s_=fbm(np.stack([x*170-z*60,z*22,0*x],1),4,73);c=mel(np.broadcast_to(ROUGE*1.15,(len(u),3)),OR*.95,ss(.45,.0,h+.4*(b-.5))*.75);c=mel(c,NOIR*1.6,ss(.78,.98,h+.25*(b-.5))*.9);return c*(.55+.75*s_+.25*(b-.5))[:,None],.05*s_
a.piece(Nappe(f_crete,LT*.26,LT*.30,(.5,.25,(0,1,0))),22,14,'tete',p_crete,dens=1.7,ombre=lambda u:.5+0*u)
def f_lang(u,v):x=.18+.30*u;t=2*np.pi*v;q=np.sqrt(np.clip(1-(2*u-1)**4,0,1));return C_.w(x,.014*q*np.cos(t),-.004+.004*np.sin(t)*q)
a.piece(Nappe(f_lang,7,2,(.5,.25,C_.h)),8,8,'machoire',lambda u,v,P,n:(np.broadcast_to(A(.27,.08,.075),(len(u),3))*(.7+.5*fbm(P*3,3,26))[:,None],0*u),dens=.8)
DO=un([.20,1.,.22]);oeil(a,C_.w(*OE)-DO*.10,DO,RO*LT,A(.62,.24,.020),PEAU*.55,tour=2.0,h=C_.h)
# ---------- duvet
def meche(L,w,c0,c1,k):return a.piece(Plume((0,0,-400-k),(1,0,0),(0,0,1),L,w),1,1,'bassin',poils((lambda u,b:mel(np.broadcast_to(c0,(len(u),3)),c1,ss(.2,.9,u+.3*(b-.5)))),k),dens=4.,mat='poil',ombre=lambda u:0*u)          # pas d'ombre cuite : une mèche cachée noircirait toutes celles qui partagent sa texture
FA=[[meche(2.,.42,c*.50,c*1.10,50+10*j+i) for i in range(2)] for j,c in enumerate(RAMPE)]
def vd(P,n,u):
    return FA[int(np.clip(round(float(ton(P[None],n[None])[0])*(NR-1)+.7*(H.random()-.5)),0,NR-1))][H.integers(2)]
xu=lambda u:CO.axe(np.array([u]))[0][0,0];ld=lambda u:float(np.interp(xu(u),[-9,-5,0,5,9,15,20,22],[.9,1.5,1.7,1.9,2.0,1.8,1.7,1.4]));PO=dict(nu=(0,.5,1),bout=.02,doux=.8,mat='poil',base=1.);RA=[];u=ux(-9.2)
while u<ux(23.12):RA.append(u);u+=ld(u)*.33/CO.L
couvre(a,CO,RA,lambda u:ld(u)*.33,lambda u:ld(u)*1.12,lambda u:ld(u)*.27,wc,vd,H,lever=.17,**PO)
class Haut:
    L=LT;__call__=lambda s,u,v:f_haut(np.asarray(u,float),np.asarray(v,float));normale=lambda s,u,v:NH.normale(np.asarray(u,float),np.asarray(v,float))
NH=Nappe(f_haut,LT,LT,(.5,.5,C_.h))
def gt(P,n,u):x,y,z=[float(q[0]) for q in C_.loc(P[None])];return x<.075+.025*H.random() and z>.002 and math.hypot(x-OE[0],z-OE[2])>RO*1.9 and y>=-1e-6
couvre(a,Haut(),np.arange(.002,.075,.010),.34,1.25,.42,lambda u:{'tete':V_(1.)},vd,H,lever=.24,garde=gt,rentre=.04,**PO,dire=lambda P,n,u:-C_.a*float(ss(-.75,-.2,n@C_.a))-C_.h*.45)
def vb(P,n,u):return FA[int(np.clip(round(3.6+1.3*n[2]+1.1*(H.random()-.5)),0,NR-1))][H.integers(2)]
bu=lambda T:(lambda u:{q:v for q,v in poids(None,T.axe(np.array([u]))[0][:,:3]).items() if float(np.ravel(v)[0])>.01})
couvre(a,BR,np.arange(.055,.235,.55/BR.L),.60,1.5,.55,bu(BR),vb,H,lever=.20,sym=False,garde=lambda P,n,u:P[1]>.5,sens=1,**PO,dire=lambda P,n,u:V_(-.75,.60,0))
couvre(a,PA,np.arange(.045,.42,.55/PA.L),.60,1.5,.55,lambda u:{k:q for k,q in w_patte(None,PA.axe(np.array([u]))[0][:,:3]).items() if q[0]>.01},vb,H,lever=.20,sym=False,garde=lambda P,n,u:P[1]>.5,sens=1,**PO)
for p in a.p:
    if p['f'].__class__ is Plume and p['f'].B[1]>.5 and not p['sym'] and p['f'].B[2]>-300:p['sym']=True
    if p['f'].__class__ is Plume and p['f'].B[2]<-300:p['cache']=True
print('plumes',sum(p['f'].__class__ is Plume for p in a.p),'faces',sum((len(p['u'])-1)*(p['nv'] if np.isscalar(p['nv']) else len(p['nv'])-1)*(2 if p['sym'] else 1) for p in a.p))
fabrique(a,OUT,TX,rough=.66,tn=1024,pas=12.,ech=.1)
