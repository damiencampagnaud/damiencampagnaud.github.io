# Dimorphodon macronyx, 1,45 m d'envergure, environ 1 m de long, crâne de 23 cm. Proportions des ailes, des pattes et du corps mesurées sur le squelette dessiné par J. A. Headden (Commons, CC BY 3.0), agrandies pour l'envergure de la fiche ; crâne d'après le dessin de H. G. Seeley et la planche de R. Owen (domaine public).
# Deux sortes de dents : 5 longs crocs en haut et 4 en bas de chaque côté, puis de petites dents. Grandes griffes aux mains, long cinquième orteil. Pas de voile au bout de la queue : jamais trouvée.
# Supposés : couleurs, duvet (connu chez d'autres ptérosaures), contour exact des ailes, peau entre les pattes, longueur exacte de la queue.
import sys,os
OUTILS,OUT,TX=sys.argv[-3],sys.argv[-2],int(sys.argv[-1]);sys.path[:0]=[os.path.dirname(os.path.abspath(__file__)),OUTILS]
from plumes import *
a=Animal('dimorphodon');H=np.random.default_rng(8);BRUN,SABLE,CREME,PEAU,OCRE,ROUGE=A(.052,.036,.026),A(.165,.105,.062),A(.60,.50,.37),A(.135,.100,.074),A(.50,.24,.050),A(.36,.065,.022)
V_=lambda *q:np.array(q,float);pt=lambda p,r,k=1.:(*p,r,r*k)
CO=Tube([(-51,0,.6,.05,.05),(-50,0,.6,.13,.13),(-38,0,.5,.24,.23),(-22,0,.35,.40,.38),(-10,0,.2,.66,.66),(-5,0,.1,1.25,1.25),(-1.5,0,0,2.0,2.0),(3.5,0,-.35,2.7,2.75),(9,0,-.7,3.3,3.5),(14,0,-.6,3.6,3.85),(18,0,.2,3.0,3.3),(21,0,1.2,2.25,2.6),(24,0,2.1,1.95,2.35),(27,0,2.9,2.05,2.6),(29.6,0,3.5,2.3,3.0),(31.6,0,3.7,2.0,2.6),(33.4,0,3.7,0,0)]);ux=lambda x:float(np.interp(x,CO.D[:,0],CO.S))
wc=chaine([0,ux(-38),ux(-22),ux(-6),ux(4),ux(20),ux(25.5),1.05],['queue3','queue2','queue1','bassin','torse','cou','cou2'])
for q in(('bassin',(2,0,0),(-5,0,.1),''),('queue1',(-6,0,.1),(-22,0,.25),'bassin'),('queue2',(-22,0,.25),(-38,0,.3),'queue1'),('queue3',(-38,0,.5),(-51,0,.6),'queue2'),('torse',(4,0,-.2),(18,0,.2),'bassin'),('cou',(20,0,1),(25.5,0,2.6),'torse'),('cou2',(25.5,0,2.6),(30.5,0,3.7),'cou')):a.os(*q)
def p_corps(u,v,P,n):b=fbm(P*np.array([.7,3,3]),4,3);x=P[:,0];c=mel(np.broadcast_to(BRUN*1.3,(len(u),3)),CREME*.55,ss(-.05,-.65,n[:,2]));c=mel(c,PEAU*.9,ss(-6,-10,x));s_=.5+.5*np.cos(P[:,0]*4.2);return c*(.55+.8*b)[:,None],.05*b*ss(-10,-6,x)+.03*s_*ss(-7,-11,x)
a.piece(CO,np.unique(np.r_[np.linspace(0,ux(-6),12),np.linspace(ux(-6),1,30)]),14,lambda u,X:wc(u),p_corps,dens=.34)
# ---------- ailes : os, puis peau tendue entre le bras, le quatrième doigt et la cheville
S_,E_,P_,K_=V_(15.6,2.9,1.5),V_(12.4,12.4,2.4),V_(17.0,24.9,2.9),V_(18.3,30.4,2.9);J1,J2,J3,JT=V_(18.0,40.8,3.2),V_(15.6,53.9,3.3),V_(11.0,66.0,3.0),V_(8.0,72.4,2.6);HA,GE,CH=V_(-1.2,1.8,-.1),V_(-4.2,9.0,-.1),V_(-16.4,11.6,-.4)
def poids(u,P):                                                  # la même règle pour les os et la peau : rien ne se décolle
    x,y=P[:,0],np.abs(P[:,1]);N=['torse','aile_G','avant_G','doigt1_G','doigt2_G','doigt3_G'];B=[3.4,12.4,30.4,40.8,53.9];L=[1.3,2.8,3.6,3.6,4.];s=[1-ss(b-l,b+l,y) for b,l in zip(B,L)];w=[s[0]]+[(1-s[i])*s[i+1] for i in range(4)]+[1-s[4]];w=[q+0. for q in w];pa=ss(1,-9,x)*ss(26,12,y);co=ss(13,2,x)*ss(19,6,y)*(1-pa);o={n:q*(1-pa)*(1-co) for n,q in zip(N,w)};o['torse']=o['torse']+co;o['patte_G']=pa;t=sum(o.values())+1e-9;return {n:q/t for n,q in o.items()}
for q in(('aile',S_,E_,'torse'),('avant',E_,K_,'aile'),('doigt1',K_,J1,'avant'),('doigt2',J1,J2,'doigt1'),('doigt3',J2,JT,'doigt2'),('patte',HA,CH,'bassin')):a.os(*q,True)
av=cat([(*S_,0),(*E_,0),(*P_,0),(*K_,0)],14)[:,:3];av=np.vstack([av,cat([(*q,0) for q in(K_,K_*.5+J1*.5+V_(.35,0,0),J1,J1*.5+J2*.5+V_(.3,0,0),J2,J2*.5+J3*.5+V_(.3,0,0),J3,J3*.5+JT*.5+V_(.4,0,0),JT)],10)[1:,:3]]);YY=np.maximum.accumulate(av[:,1]+1e-4*np.arange(len(av)));bord=lambda y:np.stack([np.interp(y,YY,av[:,k]) for k in(0,2)],1)
fy,fx=zip(*[(11.6,-16.4),(14,-13.6),(18,-9.2),(23,-5.0),(29,-1.6),(37,1.0),(45,2.2),(53,2.7),(60,2.9),(66,3.6),(70,5.2),(72.4,7.8)]);fuite=lisse(fy,fx)
FL=np.array([(15.5,2.7,1.3),(9,2.9,.4),(2,2.3,.1),(-1.5,2.2,0),(-4.3,8.8,-.05),(-16.4,11.5,-.4)]);VF=[0,.18,.38,.47,.68,1.]          # bord soudé au flanc, puis à la patte
def f_aile(u,v):
    yl=2.6+(72.35-2.6)*(1-(1-u)**1.12);yt=np.where(yl<30,11.6+(yl-2.6)/(30-2.6)*(30-11.6),yl);q=bord(yl);w=v**.9;x0,x1=q[:,0]-.10,np.minimum(fuite(yt),q[:,0]-.02);fe=.18*np.sin(yt*1.55+1.2*np.sin(yt*.31))*ss(13,19,yt)*ss(72,63,yt)*w;x=x0+(x1+fe-x0)*w;y=yl+(yt-yl)*w;c=x0-x1;zt=np.interp(yt,[11.6,18,30,50,72],[-.4,.9,2.0,2.5,2.5]);z=q[:,1]+(zt-q[:,1])*w+.085*c*np.sin(np.pi*v**.75)*ss(12,18,yt)+.10*np.sin(yt*.9+v*5)*v
    X=np.stack([x,y,z],1);g=np.clip(1-u/.13,0,1)**2;F=np.stack([np.interp(v,VF,FL[:,k]) for k in range(3)],1);x0=np.stack([15.5+(-16.4-15.5)*w,2.6+9.0*w,q[:,1]*0+1.5-1.9*w],1);return X+(F-x0)*g[:,None]
def p_aile(u,v,P,n):
    x,y=P[:,0],P[:,1];b=fbm(P*np.array([.22,.13,0])+3,4,31);b2=fbm(P*np.array([.9,.6,0]),4,32);fi=(v*1.0-u*2.6)*36+1.2*b;s_=.5+.5*np.cos(2*np.pi*fi);fin=.5+.5*np.cos(2*np.pi*(v*1.0-u*2.6)*88)
    ve=np.abs(fbm(np.stack([x*.30+y*.05,y*.16,0*x+4],1),4,33)-.5);ve=ss(.030,.006,ve)*ss(.0,.10,v)*ss(64,46,y);c=mel(np.broadcast_to(SABLE,(len(u),3)),OCRE,ss(.35,.7,b)*.55);c=mel(c,BRUN*1.3,np.maximum(ss(.24,.02,v)*.75,ss(40,68,y)*.85));c=mel(c,BRUN*1.5,ss(.50,.62,b2)*.34);c=mel(c,ROUGE*.7,ve*.22);c=mel(c,OCRE*.9,ss(.93,.985,v)*.25);c=mel(c,BRUN*1.4,ss(9,3,y)*.7)
    return c*(.66+.30*s_+.14*fin+.35*(b2-.4))[:,None],.040*s_+.010*fin+.03*ve+.02*b2
a.piece(Nappe(f_aile,92,17,(.5,.4,(0,0,1))),44,9,poids,p_aile,sym=True,dens=1.05,ombre=lambda u:.35+0*u,mat='membrane')
def f_pro(u,v):                                                  # petite peau devant le bras, du poignet au cou
    y=2.4+(24.4-2.4)*u;q=bord(y);xb=np.interp(y,[2.4,12,24.4],[18.0,17.8,17.4])+.5*np.sin(np.pi*u);x=q[:,0]+.1+np.maximum(xb-q[:,0]-.1,.02)*v;return np.stack([x,y,q[:,1]-.5*v*np.sin(np.pi*u)+.35*np.sin(np.pi*v)*np.sin(np.pi*u)],1)
a.piece(Nappe(f_pro,18,5,(.5,.5,(0,0,1))),14,4,poids,lambda u,v,P,n:(lambda b,s_:(mel(np.broadcast_to(SABLE,(len(u),3)),BRUN*1.3,ss(.4,.7,b)*.6+.3*ss(.5,.0,v))*(.7+.3*s_)[:,None],.015*s_))(fbm(P*np.array([.5,.3,0]),4,34),.5+.5*np.cos(v*60+u*9)),sym=True,dens=1.,mat='membrane')
def p_bras(u,v,P,n):b=fbm(P*np.array([1.2,.5,1.2]),4,35);b2=fbm(P*4,3,36);y=P[:,1];d,t=centres(P*2.6,3,.8);e=ss(.62,.28,d)*ss(22,27,y);c=mel(np.broadcast_to(BRUN*1.5,(len(u),3)),PEAU,ss(.4,.65,b)*.7);c=mel(c,OCRE*.7,ss(.5,.7,b2)*.25);return c*(.55+.6*b2)[:,None]*(1-.25*(1-e)*ss(22,27,y))[:,None],.03*e+.05*b2
n_=lambda p,q,t:p*(1-t)+q*t
BR=Tube([pt(S_+(.8,-1.6,-.3),1.7),pt(S_,1.60,.85),pt(n_(S_,E_,.45)+(.35,0,0),1.45,.8),pt(E_-(-.1,.7,0),.80),pt(E_+(-.1,.3,0),.72),pt(n_(E_,P_,.25),.92),pt(n_(E_,P_,.6),.66),pt(n_(E_,P_,.92),.50),pt(P_,.62,.85),pt(n_(P_,K_,.5),.50),pt(K_-(.3,.2,0),.62),(*(K_+(.1,.6,0)),0,0)],large=(1,0,0));a.piece(BR,34,10,poids,p_bras,sym=True,dens=.75)
dq=[]
for A_,B_,r0,r1 in((K_-V_(.25,.5,0),J1,.62,.40),(J1,J2,.42,.31),(J2,J3,.32,.22),(J3,JT,.23,.07)):
    for t in(.0,.10,.5,.90):k=n_(A_,B_,t);dq.append(pt(k+V_(np.interp(t,[0,.5,1],[0,.3,.05]),0,0),(r0*(1-t)+r1*t)*(1.18 if t==0 else .94 if t==.5 else 1.),.8))
a.piece(Tube(dq+[(*JT,.05,.04),(*(JT+V_(-.1,.1,0)),0,0)],large=(1,0,0)),46,8,poids,p_bras,sym=True,dens=.8)
a.piece(Tube([pt(P_+V_(.1,-.2,.1),.24),pt(P_+V_(.9,-1.8,.0),.20),pt(P_+V_(.8,-4.2,-.2),.11),(*(P_+V_(.6,-5.4,-.3)),0,0)],large=(1,0,0)),8,6,poids,p_bras,sym=True,dens=.7)      # os ptéroïde
def p_griffe(u,v,P,n):b=fbm(P*5,3,15);return mel(np.broadcast_to(A(.070,.050,.035),(len(u),3)),A(.014,.011,.010),ss(.1,.7,u))*(.7+.5*b)[:,None],.008*b
def griffe(B,d,cb,L,r,os_):
    d,cb=un(d),un(cb);a.piece(Tube([(*(B+d*L*math.sin(t*1.75)/1.75*1.35+cb*L*(1-math.cos(t*1.75))/1.75*1.35),r*(1-t**1.6)*.62+1e-3,r*(1-t**1.6)+1e-3) for t in np.linspace(0,1,7)],large=np.cross(d,cb)),7,7,os_,p_griffe,sym=True,dens=1.3)
def doigt(B,d,L,r,gr,os_,pli=.3):
    B,d=np.asarray(B,float),un(d);q=[B+d*L*t+V_(0,0,-pli*L*t*t) for t in np.linspace(0,1,7)];a.piece(Tube([pt(p,r*k) for p,k in zip(q,(1.1,.9,1.1,.85,1.0,.8,.9))]+[(*(q[-1]+d*.08),0,0)],large=(-d[1],d[0],0)),12,7,os_,p_bras,sym=True,dens=1.2);e=un(q[-1]-q[-2]);griffe(q[-1]-e*.1,e,V_(0,0,-1)-e*.2,gr,r*.8,os_)
for k,(dx,l) in enumerate(((V_(.72,-.55,-.25),3.0),(V_(.92,-.08,-.22),4.0),(V_(.86,.40,-.20),4.7))):doigt(K_+V_(.35,-1.3+.55*k,-.25),dx,l,.36,2.1,'avant_G')
# ---------- pattes tendues vers l'arrière, peau entre elles
PA=Tube([pt(HA+(.6,-.6,0),1.35),pt(HA,1.25),pt(n_(HA,GE,.5),.98),pt(GE,.62),pt(n_(GE,CH,.25),.66),pt(n_(GE,CH,.7),.40),pt(CH,.36),(*(CH+V_(-.4,0,0)),0,0)],large=(0,1,0));a.piece(PA,24,9,'patte_G',p_bras,sym=True,dens=.75)
for k,(y,l) in enumerate(((0,7.6),(0,8.4),(0,8.3),(0,7.4))):doigt(CH+V_(.1,-.36+.24*k,-.05),V_(-1,.18+.13*(k-1.5),-.02),l,.24,1.15,'patte_G',.03)
doigt(CH+V_(.1,.55,-.05),V_(-.62,.78,-.02),5.2,.19,.7,'patte_G',-.05)      # long cinquième orteil, écarté
def f_uro(u,v):
    p=HA+V_(-1.0,.2,-.1);L_=np.stack([np.interp(u,[0,.38,1],[p[k],GE[k],CH[k]]) for k in range(3)],1);xm=-3.4-3.6*u;M_=np.stack([xm,0*u,.05+0*u],1);X=M_+(L_-M_)*v[:,None];X[:,2]+=.25*np.sin(np.pi*v)*u;return X
a.piece(Nappe(f_uro,10,6,(.5,.5,(0,0,1))),8,5,lambda u,P:(lambda k:{'patte_G':k,'bassin':1-k})(ss(.3,4.5,np.abs(P[:,1]))),lambda u,v,P,n:(lambda b,s_:(mel(np.broadcast_to(SABLE*.8,(len(u),3)),BRUN*1.4,ss(.4,.65,b)*.6)*(.7+.3*s_)[:,None],.015*s_))(fbm(P*.6,4,37),.5+.5*np.cos(v*50-u*20)),sym=True,dens=.9,mat='membrane')
# ---------- tête, 23 cm : profil relevé sur le dessin du crâne
LT=23.;T_=[1.05,1.01,.97,.93,.85,.74,.57,.41,.28,.195,.10,.037,.012,0];HT=[.16,.268,.308,.328,.346,.350,.354,.338,.288,.236,.150,.070,.030,.004];LB=[.0,.095,.120,.130,.136,.133,.118,.100,.083,.070,.049,.028,.014,.0]
TM=[.95,.88,.80,.65,.5,.35,.2,.12,.07,.035,.015];HM=[.018,.044,.064,.076,.077,.073,.066,.058,.048,.032,.014]
C_=Crane((30.0,0,.35),-5,LT,[1-t for t in T_],HT,LB,[1-t for t in TM],HM)
a.os('tete',C_.w(.10,0,.10),C_.w(.95,0,.04),'cou2');a.os('machoire',C_.w(.25,0,-.005),C_.w(.95,0,-.02),'tete')
OE=(.205,.104,.232);RO=.047
fen=lambda x,z:np.maximum(ss(1.15,.55,np.hypot((x-.650-.45*(z-.15))/.125,(z-.150)/.075)),ss(1.15,.55,np.hypot((x-.385+.25*(z-.16))/.090,(z-.165)/.095)))      # la peau se creuse un peu sur les deux grandes ouvertures du crâne
def p_tete(u,v,P,n):
    x,y,z=C_.loc(P);b=fbm(P*1.3,4,22);b2=fbm(P*5,3,23);d,t=centres(P*4.2,5,.8);e=ss(.60,.28,d);k=z/np.maximum(C_.top(np.clip(x,0,1)),.02);c=mel(np.broadcast_to(PEAU*1.15,(len(u),3)),BRUN*1.2,ss(.45,.85,k+.35*(b-.5))*.85);c=mel(c,CREME*.75,ss(.30,.05,k+.2*(b-.5))*.55);c=mel(c,OCRE*1.1,np.exp(-((x-.70)/.17)**2)*ss(.18,.45,k)*.85);c=mel(c,ROUGE,np.exp(-((x-.90)/.075)**2)*.80);c=mel(c,BRUN*.9,ss(.86,.97,k)*ss(.35,.55,x)*.55);c=c*(1-.20*fen(x,z))[:,None]
    c=mel(c,BRUN*.8,ss(.022,.008,np.abs(z-OE[2]+.10*(x-OE[0])))*ss(.62,.40,x)*.8);c=mel(c*(1-.28*(1-e))[:,None],A(.030,.022,.018),ss(.955,.985,x+.02*(b-.5)));na=np.hypot((x-.800-.55*(z-.118))/.026,(z-.118)/.0085);c=mel(c,A(.004,.003,.003),ss(1.2,.7,na)*.95);c=mel(c,A(.012,.008,.006),ss(.0045,.001,z)*(n@C_.h<.6)*ss(.30,.36,x)*.8);c=mel(c,BRUN*.7,ss(1.75,1.2,np.hypot(x-OE[0],z-OE[2])/RO)*.8);c=mel(c,BRUN*1.15,ss(.215,.13,x+.03*(b-.5)+.25*np.minimum(z-.09,0))*.92)
    return c*(.62+.45*b+.35*b2)[:,None],.030*e*ss(.97,.92,x)-.12*ss(1.35,.5,na)-.16*fen(x,z)+.03*b2
def p_mach(u,v,P,n):
    x,y,z=C_.loc(P);b=fbm(P*1.3,4,24);b2=fbm(P*5,3,25);d,t=centres(P*4.2,6,.8);e=ss(.60,.28,d);g=(n@C_.h>.6);c=mel(np.broadcast_to(PEAU*1.1,(len(u),3)),CREME*.8,ss(-.012,-.045,z)*.7);c=mel(c,ROUGE*.9,ss(.55,.20,x)*ss(-.02,-.05,z)*.5);c=mel(c*(1-.28*(1-e))[:,None],A(.030,.022,.018),ss(.945,.975,x+.02*(b-.5)));c=mel(c,A(.17,.05,.045),g*1.);return c*(.62+.45*b+.35*b2)[:,None],.030*e*(1-g)*ss(.93,.89,x)+.02*b2
a.piece(Nappe(C_.haut,LT*1.1,LT*.62,(.5,.5,C_.h)),40,20,'tete',p_tete,dens=1.35,ombre=lambda u:.45+0*u);a.piece(Nappe(C_.mach,LT*.95,LT*.42,(.5,.0,-C_.h)),32,14,'machoire',p_mach,dens=1.2,ombre=lambda u:.45+0*u)
def p_dent(u,v,P,n):return mel(np.broadcast_to(A(.40,.29,.16),(len(u),3)),A(.74,.66,.50),ss(.05,.55,u))*(.85+.25*fbm(P*4,3,40))[:,None],.004*fbm(P*np.array([3,9,3]),3,41)
EC=dict(yh=1.05,yb=1.00,oh=.36,ob=.20,mh=.16,mb=.18)                # écart des dents vers l'extérieur, haut et bas : elles se croisent de profil sans se toucher (contrôle : distance entre axes)
il=None;AXD=[]
for os_,g,T_D,LD in(('tete',-1,(.026,.072,.122,.176,.236,.30,.355,.41,.465,.52),(.060,.092,.100,.086,.062,.026,.026,.025,.023,.020)),('machoire',1,(.048,.097,.149,.206,*(q+.027 for q in(.236,)),*(q+e for q in(.30,.355,.41,.465,.52) for e in(.0185,.0365))),(.062,.084,.080,.056,*[.013]*11))):      # longs crocs devant, petites dents derrière
    for t,l in zip(T_D,LD):
        x=1-t;y=float(C_.lar(x))*(EC['yh'] if g<0 else EC['yb']);b=C_.w(x,y,-g*.004);k=min(1,l/.05);d=un(C_.a*(.16*k+.04)+V_(0,1,0)*((EC['oh']*k+EC['mh']) if g<0 else (EC['ob']*k+EC['mb']))+C_.h*g*.80);c2=un(C_.h*g*.8-C_.a*.10-V_(0,.45,0));L=l*LT;Q=[(*(b+d*L*s+c2*L*.16*s*s),r_*.19*(l/.08)**.55*1.0,r_*.19*(l/.08)**.55*.82) for s,r_ in((-.10,1.),(.12,1.),(.40,.80),(.70,.50),(.93,.17),(1.,0))]
        AXD.append((os_,t,np.array(Q)))
        j=a.piece(Tube(Q,large=C_.a),7,8,os_,p_dent,sym=True,ile=il,dens=1.6);il=j if il is None else il
def ecart(p,q):P=cat([tuple(k) for k in p],6);R=cat([tuple(k) for k in q],6);d=np.linalg.norm(P[:,None,:3]-R[None,:,:3],axis=2)-P[:,None,3]-R[None,:,3];return float(d.min())
MI_=min((ecart(p,q),i,k,round(t1,3),round(t2,3)) for n1,(i,t1,p) in enumerate(AXD) for n2,(k,t2,q) in enumerate(AXD) if n1<n2);print('plumes : plus petit écart entre deux dents (cm)',MI_)
def f_lang(u,v):x=.36+.42*u;t=2*np.pi*v;q=np.sqrt(np.clip(1-(2*u-1)**4,0,1));return C_.w(x,.028*q*np.cos(t),-.006+.007*np.sin(t)*q)
a.piece(Nappe(f_lang,8,2,(.5,.25,C_.h)),8,8,'machoire',lambda u,v,P,n:(np.broadcast_to(A(.27,.08,.075),(len(u),3))*(.7+.5*fbm(P*3,3,26))[:,None],0*u),dens=.8)
DO=un([.17,1.,.30]);oeil(a,C_.w(*OE)-DO*.45,DO,RO*LT,A(.34,.17,.030),BRUN*1.0,tour=2.0,h=C_.h)
# ---------- duvet : petites mèches pointues, sombres dessus, claires dessous
def meche(L,w,c0,c1,k):return a.piece(Plume((0,0,-400-k),(1,0,0),(0,0,1),L,w),1,1,'bassin',poils((lambda u,b:mel(np.broadcast_to(c0,(len(u),3)),c1,ss(.2,.9,u+.3*(b-.5)))),k),dens=4.,mat='poil',ombre=lambda u:0*u+1)
SO=[meche(2.,.5,BRUN*.9,BRUN*2.0,50+i) for i in range(2)];MI=[meche(2.,.5,BRUN*1.3,SABLE*1.0,60+i) for i in range(2)];CL=[meche(2.,.5,CREME*.55,CREME*1.45,70+i) for i in range(2)];pi=lambda L:L[H.integers(len(L))]
vd=lambda P,n,u:(lambda h:pi(SO if h>.15 else MI if h>-.42 else CL))(n[2]+.55*(H.random()-.5));ld=lambda u:float(np.interp(CO.axe(np.array([u]))[0][0,0],[-6,0,12,22,31],[1.2,2.0,2.4,2.0,1.4]));PO=dict(nu=(0,.5,1),bout=.02,doux=.8,mat='poil',base=1.);R=[];u=ux(-5.6)
while u<ux(31.6):R.append(u);u+=ld(u)*.34/CO.L
couvre(a,CO,R,lambda u:ld(u)*.42,ld,lambda u:ld(u)*.36,wc,vd,H,lever=.20,**PO)
class Haut:
    L=LT;__call__=lambda s,u,v:C_.haut(np.asarray(u,float),np.asarray(v,float));normale=lambda s,u,v:NH.normale(np.asarray(u,float),np.asarray(v,float))
NH=Nappe(C_.haut,LT,LT,(.5,.5,C_.h))
def gt(P,n,u):x,y,z=[float(q[0]) for q in C_.loc(P[None])];return x<.110+.05*H.random()+.25*max(0,.09-z) and z>.004 and math.hypot(x-OE[0],z-OE[2])>RO*1.45 and y>=-1e-6
couvre(a,Haut(),np.arange(.03,.20,.019),.38,lambda u:float(np.interp(u,[0,.10,.18],[1.25,1.0,.65])),lambda u:.30,lambda u:{'tete':V_(1.)},vd,H,lever=.20,garde=gt,rentre=.04,**PO,dire=lambda P,n,u:-C_.a-C_.h*.15)
def pb(os_):return lambda u:os_
bu=lambda T:(lambda u:{q:v for q,v in poids(None,T.axe(np.array([u]))[0][:,:3]).items() if float(np.ravel(v)[0])>.01})
couvre(a,BR,np.arange(.015,.42,.74/BR.L),.62,1.5,.52,bu(BR),vd,H,lever=.18,sym=False,garde=lambda P,n,u:P[1]>.5,sens=1,**PO,dire=lambda P,n,u:V_(-.75,.60,0))
couvre(a,PA,np.arange(.08,.60,.6/PA.L),.60,1.3,.48,lambda u:{'patte_G':V_(1.)},vd,H,lever=.18,sym=False,garde=lambda P,n,u:P[1]>.5,sens=1,**PO)
for p in a.p:
    if p['f'].__class__ is Plume and p['f'].B[1]>.5 and not p['sym'] and p['f'].B[2]>-300:p['sym']=True
    if p['f'].__class__ is Plume and p['f'].B[2]<-300:p['cache']=True
print('plumes',sum(p['f'].__class__ is Plume for p in a.p),'faces',sum((len(p['u'])-1)*p['nv']*(2 if p['sym'] else 1) for p in a.p))
fabrique(a,OUT,TX,rough=.66,tn=1024,pas=12.)
