# Arthropleura, 2,6 m, 57 cm de large (Davies et al. 2021 : 55 cm, 1,9 à 2,63 m). 28 plaques dorsales à trois lobes, bords en croissant tournés vers l'arrière, une carène en travers, quatre gros tubercules par côté derrière elle, petits au bord arrière ;
# deux paires de pattes par plaque ; tête ovale aplatie, yeux sur tiges, antennes de 7 articles, collier (Lhéritier et al. 2024, sur des jeunes) ; telson en trapèze.
# Relevé sur les figures de Commons : reconstitution de Lhéritier et al. 2024 (MNHN.F.SOT002123), A. armata (Junnn11), motifs des tubercules, pattes et plaques du dessous. Couleurs supposées.
import sys,os
OUTILS,OUT,TX=sys.argv[-3],sys.argv[-2],int(sys.argv[-1]);sys.path[:0]=[os.path.dirname(os.path.abspath(__file__)),OUTILS]
from trilos import *
a=Animal('arthropleura');N,P,M=28,.088,9;XS=[1.10-P*i for i in range(N)]
ROUILLE,SOMBRE,OCRE,OS,NUIT=A(.110,.046,.024),A(.026,.014,.011),A(.215,.112,.052),A(.44,.31,.17),A(.012,.008,.007);PATTE,VENTRE=A(.105,.050,.030),A(.13,.080,.052)
wi=lambda i:.285*min(1,.62+.13*i)*(1 if i<17 else 1-.62*((i-17)/(N-18))**1.7)
for i in range(M):a.os('corps%d'%i,(-1.33+.274*i,0,.12),(-1.33+.274*(i+1),0,.12),'corps%d'%(i-1) if i else '')
a.os('tete',(1.15,0,.12),(1.28,0,.12),'corps8');a.os('antenne',(1.262,.055,.105),(1.395,.112,.058),'tete',True)
nc=chaine([-1.33+.274*i for i in range(M)]+[1.2],['corps%d'%i for i in range(M)]);raide=lambda x:(lambda u,X:{k:np.full(len(u),float(z)) for k,(z,) in nc(np.array([x])).items() if z>.004})
def cuir(Q,k,f=1.):N1,N2,N3=fbm(Q*A(5,9,9)*f,4,k),fbm(Q*32*f,3,k+4),fbm(Q*110*f,2,k+7);return N1,N2,N3
def fini(c,N2,N3):return c*(.60+.80*N2)[:,None]*(.80+.40*N3)[:,None]
# ---- plaques dorsales
class Dos:
    def __init__(s,i):
        s.x=XS[i];s.W=wi(i);s.A=s.W*.44;s.h=.62+.38*s.W/.285;s.zT,s.zA,s.zE=.172*s.h,.128*s.h,.066*s.h+.006;xf,xr=s.x+P*.70,s.x-P*.57;q=lambda y:np.clip((y-s.A)/(s.W-s.A),0,1)
        rec=1+.9*max(0,(i-20)/7);s.av=lambda y:xf-P*(1.42*rec**.7)*q(y)**2.2;s.ar=lambda y:xr-P*(.30*rec)*q(y)**1.3*rec**0+.10*P*np.exp(-((y-s.A)/(.10*s.W))**2);s.q=q;s.f=Plaque(s.W,s.av,s.ar,s.haut,.004,None,s.zE-.01)
    def rel(s,y,t):                                                          # t : 0 devant, 1 derrière. L'avant passe sous la plaque précédente
        q=s.q(y);la=ss(s.A*.96,s.A*1.10,y);z=.0055*ss(.14,.55,t)-.010*ss(.16,.0,t)-.0055*ss(.86,1.,t);z=z+.0075*la*np.exp(-((t-.42)/.09)**2)*ss(1.,.75,q)+.0025*(1-la)*np.exp(-((t-.42)/.10)**2);return z-.007*np.exp(-((y-s.A)/(.05*s.W))**2)
    def base(s,y):q=s.q(y);return np.where(y<s.A,s.zA+(s.zT-s.zA)*np.clip(1-(y/s.A)**2,0,1)**.85,s.zA-(s.zA-s.zE)*q**1.15)
    def haut(s,x,y,t):return s.base(y)+s.rel(y,t)*s.h
    def en(s,y,t):x=float(s.av(np.float64(y))+(s.ar(np.float64(y))-s.av(np.float64(y)))*t);return A(x,y,float(s.haut(x,np.float64(y),np.float64(t))))
def p_dos(s,k):
    def f(u,v,X,n):
        x,y,t=s.f.plan(u,v);r=y/s.W;q=s.q(y);N1,N2,N3=cuir(X,k);la=ss(s.A*.96,s.A*1.10,y);des=v>SEUIL
        c=mel(np.broadcast_to(ROUILLE,(len(u),3)),OCRE,ss(.40,.66,N1)*.75);c=mel(c,SOMBRE,ss(.50,.26,t+.10*(N1-.5))*.80);c=mel(c,OCRE,ss(.50,.62,t)*ss(.93,.8,t)*.28)
        ba=np.maximum(ss(.165,.100,np.abs(r-.47+.10*(N1-.5))),.75*ss(.06,.02,np.abs(r-.80+.06*(N1-.5))));c=mel(c,NUIT*1.6,ba*.90);c=mel(c,OS,ss(.90,1.0,t)*.50*(.3+N2));c=mel(c,OS,ss(.90,1.,q)*.35)      # deux bandes sombres le long du corps, bord arrière clair
        # petits tubercules au bord arrière, granulation
        yy=y/.0135;d=np.hypot((yy%1-.5)*.0135,(t-.86-.03*np.sin(np.floor(yy)*2.7))*P*1.15);b=ss(.0040,.0012,d)*ss(.05,.12,r);d2,tt=centres(np.stack([x*46,y*46,0*x],1),k+3,.9);g=ss(.40,.20,d2)*(tt>.45)*ss(.45,.6,t)
        c=mel(c,OS,b*.75);c=mel(c,OCRE*1.3,g*.40);c=mel(c,NUIT,ss(.20,.05,t)*.6);c=fini(c,N2,N3);return np.where(des[:,None],VENTRE*.55*(.6+.8*N2)[:,None],c),np.where(des,0,.0040*b+.0022*g+.0030*(N2-.5)+.0012*(N3-.5)+.0016*np.sin(y*330+6*N1)*ss(.45,.2,t)*la)
    return f
def p_pic(u,v,X,n):N2=fbm(X*60,3,80);return mel(mel(np.broadcast_to(ROUILLE,(len(u),3)),OCRE,ss(.1,.5,u)),OS*1.1,ss(.45,.95,u))*(.65+.7*N2)[:,None],.0006*(N2-.5)
iles={};pic=None
VP=np.r_[0,.10,.20,.29,.36,.44,.54,.66,.75,SEUIL,SEUIL+.03,1];UP=np.r_[0,.14,.27,.36,.45,.55,.66,.78,.89,.96,1]
for i in range(N):
    s=Dos(i);k=i%5 if 2<i<20 else i;o=raide(s.x-.01);j=a.piece(s.f,UP,VP,o,p_dos(s,3+k),sym=True,dens=1.,ile=iles.get(k),ombre=lambda u:.75+0*u);iles.setdefault(k,j)
    H=np.random.default_rng(i)
    for y,g in((s.A*.30,.8),(s.A*.72,.85),*((s.A+(s.W-s.A)*q,m) for q,m in((.16,1.),(.40,1.15),(.63,1.05),(.83,.75)))):
        b=s.en(y,.64+H.uniform(-.03,.03));l=.018*g*s.h*H.uniform(.85,1.15);n=A(-.42,.38*y/s.W,.84);n/=np.linalg.norm(n);r=.0088*g*s.h
        j=a.piece(Tube([(*(b-n*.004),r,r),(*(b+n*l*.30),r*.74,r*.74),(*(b+n*l*.72),r*.30,r*.30),(*(b+n*l),0,0)],large=(0,1,0)),3,6,o,p_pic,sym=True,dens=1.2,ile=pic,ombre=lambda u:.4+0*u);pic=j if pic is None else pic
# ---- dessous : ventre et plaques, puis pattes
def p_ventre(u,v,X,n):
    x,y=X[:,0],np.abs(X[:,1]);t=((1.10-x)/(P/2)+.5)%1;N2=fbm(X*40,3,60);bo=.030-.018*np.abs(2*t-1)**1.5;st=ss(.004,.0,np.abs(y-bo));kp=ss(.10,.0,np.abs(t-.5+6*(y-.06)));c=mel(np.broadcast_to(VENTRE,(len(u),3)),SOMBRE,ss(.12,.0,np.minimum(t,1-t))*.7+st*.6+kp*.35*(y>.03));return c*(.6+.8*N2)[:,None],-.002*st-.003*ss(.12,0,np.minimum(t,1-t))
a.piece(Tube([(-1.31,0,.075,0,0),(-1.30,0,.075,.030,.012),(-1.1,0,.085,.060,.028),(-.7,0,.092,.100,.034),(0,0,.095,.118,.036),(.8,0,.095,.112,.036),(1.08,0,.095,.090,.034),(1.17,0,.098,.070,.028),(1.18,0,.098,0,0)]),44,10,lambda u,X:nc(X[:,0]),p_ventre,dens=.55)
def p_patte(u,v,X,n):
    f=(u*9)%1;N2=fbm(X*70,3,70);c=mel(np.broadcast_to(PATTE,(len(u),3)),OCRE,ss(.35,.75,f)*.55);c=mel(c,NUIT,np.maximum(ss(.90,.98,f),ss(.09,0,f))*.80);c=mel(c,SOMBRE,ss(.80,1.,u)*.6);pl=np.exp(-(((v*2)%1-.5)/.05)**2);return mel(c,SOMBRE,pl*.35)*(.65+.7*N2)[:,None],-.0022*np.maximum(ss(.92,1.,f),ss(.07,0,f))-.0010*pl+.0008*(N2-.5)
SEGP=np.array([0,.05,.14,.25,.36,.47,.58,.69,.80,.91,1.]);ile=ilx=None
def patte(x,W,h,os_,par,g=1.,dx=0.):
    global ile,ilx;Q=[(x,W*.36,.088*h,.6*g),(x,W*.44,.092*h,1.*g),(x+.004+dx*.2,W*.60,.086*h,.98*g),(x+.002+dx*.5,W*.76,.069*h,.80*g),(x-.004+dx*.8,W*.90,.044*h,.60*g),(x-.007+dx,W*.985,.022*h,.42*g),(x-.008+dx,W*1.015,.007,.24*g),(x-.0085+dx,W*1.022,.0005,.05),(x-.0085+dx,W*1.0222,0,0)]
    t=Tube([(X,y,z,.0190*r*h,.0165*r*h) for X,y,z,r in Q],large=(1,0,0),prof=lambda u,th,C:1+.20*((u*9)%1)**1.4-.09);j=a.piece(t,SEGP,6,(lambda u,X:{par:1-ss(.03,.16,u),os_+'_G':ss(.03,.16,u)}) if os_!=par else par,p_patte,sym=True,dens=1.1,ile=ile);ile=j if ile is None else ile
    for e in(.44,.58,.71,.83):                                               # une épine sous chaque article
        c=t.axe(np.array([e]))[0][0];b=A(*c[:3]);d=A(-.15,.35,-1);d/=np.linalg.norm(d);l=.022*h*g*(1.1-.6*e);b=b+d*c[4]*.7;j=a.piece(Tube([(*b,.0042*h,.0042*h),(*(b+d*l),0,0)],large=(1,0,0)),1,3,os_+'_G' if os_!=par else par,p_pic,sym=True,dens=1.,ile=pic)
for i,x in enumerate(XS):
    W=wi(i);h=.62+.38*W/.285;par='corps%d'%int(np.clip((x+1.33)/.274,0,M-1));nm='patte%02d'%i;a.os(nm,(x-.012,W*.55,.085*h),(x-.012,W*1.02,.01),par,True)
    for q in(.022,-.022):patte(x+q-.010,W,h,nm,par,1.,.006*math.sin(i*1.3+q*60))
# ---- collier, tête, yeux sur tiges, antennes, pièces de la bouche, premières pattes
XC=1.158;WC=.118;co=Plaque(WC,lambda y:XC+.030-.020*(y/WC)**2,lambda y:XC-.040-.012*(y/WC)**2,lambda x,y,t:.098+.052*np.clip(1-(y/WC)**2.2,0,1)**.7+.007*ss(0.,.5,t),.004,None,.09)
def p_co(u,v,X,n):x,y,t=co.plan(u,v);N1,N2,N3=cuir(X,31);yy=y/.022;d=np.hypot((yy%1-.5)*.022,(t-.62)*.07);b=ss(.0062,.002,d);c=mel(np.broadcast_to(ROUILLE*.8,(len(u),3)),SOMBRE,ss(.55,.25,t)*.7);c=mel(c,OS,b*.7);return fini(c,N2,N3),.0055*b+.003*(N2-.5)
a.piece(co,10,VP,'tete',p_co,sym=True,dens=1.1)
TE=[(1.120,0,.108,0,0),(1.130,0,.108,.080,.030),(1.165,0,.110,.108,.041),(1.205,0,.110,.114,.043),(1.245,0,.107,.103,.037),(1.278,0,.102,.078,.028),(1.300,0,.098,.044,.017),(1.308,0,.097,.018,.008),(1.309,0,.097,0,0)]
def p_tete(u,v,X,n):
    x,y=X[:,0],np.abs(X[:,1]);N1,N2,N3=cuir(X,35);h=n[:,2];d2,tt=centres(np.stack([x*58,y*58,0*x],1),9,.9);bo=ss(.02,.12,1-u);g=ss(.40,.20,d2)*(tt>.35)*ss(.2,.6,h)*bo;bd=ss(.30,.05,np.abs(h-.05));c=mel(np.broadcast_to(ROUILLE*.75,(len(u),3)),SOMBRE,ss(.62,.40,N1)*.7);c=mel(c,OCRE,ss(1.262,1.292,x)*.5);c=mel(c,OS,g*.45);c=mel(c,NUIT,bd*.5*bo);c=mel(c,VENTRE*.6,ss(-.1,-.5,h));sil=np.exp(-((x-1.262+1.1*y**2)/.004)**2)*ss(.2,.5,h);return fini(mel(c,NUIT,sil*.6),.5+(N2-.5)*bo,.5+(N3-.5)*bo),(.0035*g-.003*sil+.0035*(N2-.5))*bo
a.piece(Tube(TE,ex=2.25),22,26,'tete',p_tete,dens=1.6,ombre=lambda u:ss(.0,.14,np.minimum(u,1-u)))
TI,EY=A(1.196,.098,.118),A(1.200,.150,.131);DY=A(.16,.95,.25);DY/=np.linalg.norm(DY)
def p_tige(u,v,X,n):N2=fbm(X*70,3,44);an=ss(.4,1.,np.sin(u*30));return mel(np.broadcast_to(ROUILLE*.7,(len(u),3)),SOMBRE,an*.6)*(.7+.6*N2)[:,None],.0008*an
a.piece(Tube([(*TI,.018,.016),(*(TI*.5+EY*.5),.0125,.0115),(*(EY-DY*.010),.0165,.0155),(*(EY-DY*.002),.0180,.0170),(*(EY+DY*.002),.012,.012),(*(EY+DY*.0021),0,0)],large=(1,0,0)),10,12,'tete',p_tige,sym=True,dens=1.4)
a.piece(boule(EY+DY*.008,DY,.0185,1.22),14,18,'tete',facettes((.115,.050,.016),(.42,.24,.08),330,NUIT),sym=True,dens=2.4,mat='oeil',ombre=lambda u:ss(.0,.14,np.minimum(u,1-u)))
AN=[(1.250,.052,.103,.0100),(1.285,.066,.108,.0108),(1.325,.084,.106,.0106),(1.362,.101,.092,.0100),(1.390,.113,.068,.0092),(1.402,.118,.044,.0070),(1.404,.119,.034,.0030),(1.4042,.119,.033,0)]
def p_ant(u,v,X,n):f=(u*7)%1;N2=fbm(X*70,3,47);return mel(mel(np.broadcast_to(A(.17,.058,.036),(len(u),3)),OCRE,ss(.2,.6,f)*.4),NUIT,np.maximum(ss(.86,.98,f),ss(.12,0,f))*.7)*(.7+.6*N2)[:,None],.0010*np.sin(f*np.pi)
a.piece(Tube([(x,y,z,r,r) for x,y,z,r in AN],large=(0,0,1),prof=lambda u,th,C:.66+.44*np.abs(np.sin(u*7*np.pi))**.55),29,9,'antenne_G',p_ant,sym=True,dens=1.6)
for Q in(((1.235,.040,.078,.016),(1.262,.036,.062,.013),(1.270,.020,.050,.007),(1.268,.008,.046,0)),((1.195,.066,.076,.013),(1.222,.082,.056,.0095),(1.236,.076,.032,.0060),(1.238,.064,.016,.0022),(1.238,.063,.015,0))):a.piece(Tube([(x,y,z,r,r) for x,y,z,r in Q],large=(1,0,0)),10,7,'tete',p_patte,sym=True,dens=1.,ile=ile)
patte(1.150,.150,.72,'corps8','corps8',.72)
# ---- telson
def p_tel(u,v,X,n):N1,N2,N3=cuir(X,51);d2,tt=centres(np.stack([X[:,0]*60,X[:,1]*60,0*u],1),6,.9);g=ss(.40,.18,d2)*(n[:,2]>.2);return fini(mel(mel(np.broadcast_to(ROUILLE*.8,(len(u),3)),OS,g*.6),SOMBRE,ss(-1.33,-1.29,X[:,0])*.7),N2,N3),.003*g
a.piece(Tube([(-1.225,0,.100,0,0),(-1.23,0,.100,.050,.018),(-1.31,0,.092,.052,.017),(-1.385,0,.074,.040,.012),(-1.402,0,.069,.030,.007),(-1.404,0,.069,0,0)],ex=2.8),12,14,'corps0',p_tel,dens=1.2)
fabrique(a,OUT,TX,rough=.66,tn=1024,ech=.96)      # corps de 2,6 m, 56 cm de large
