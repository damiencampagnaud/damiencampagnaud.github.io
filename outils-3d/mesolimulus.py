# Mesolimulus walchi, 18 cm avec l'aiguillon. Contours, épines et aiguillon relevés sur les fossiles de Solnhofen du Museum für Naturkunde de Berlin (photos de Daderot, Commons, CC0) : six épines mobiles de chaque côté, comme les limules actuelles.
# Dessous (pattes, pinces, branchies) d'après les limules actuelles : pinces simples, dernière paire en « pousseur ». Couleurs supposées. Unité : le centimètre.
import sys,os
OUTILS,OUT,TX=sys.argv[-3],sys.argv[-2],int(sys.argv[-1]);sys.path[:0]=[os.path.dirname(os.path.abspath(__file__)),OUTILS]
from plumes import *
a=Animal('mesolimulus');VERT,BRUN,CLAIR,NOIR,OCRE=A(.074,.047,.021),A(.046,.030,.016),A(.27,.18,.085),A(.012,.009,.007),A(.16,.078,.024)
V_=lambda *q:np.array(q,float)
# contour du bouclier de tête, demi : (x vers l'avant, y) de l'avant à la pointe arrière, puis bord arrière jusqu'à la charnière
def courbe(P,n=400,k=7):                                         # polyligne adoucie, paramétrée par la longueur
    P=np.array(P,float);d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))];s_=np.linspace(0,d[-1],n);Q=np.stack([np.interp(s_,d,P[:,i]) for i in(0,1)],1)
    g=np.exp(-(np.arange(-3*k,3*k+1)/k)**2);g/=g.sum();R=np.stack([np.convolve(np.pad(Q[:,i],3*k,mode='reflect',reflect_type='odd'),g,'valid') for i in(0,1)],1);R[0],R[-1]=Q[0],Q[-1];return R
R_=3.9;AV=courbe([(R_*math.cos(t)*1.0,R_*.985*math.sin(t)) for t in np.linspace(0,1.62,30)]+[(-.9,3.84),(-1.55,3.66),(-2.05,3.46)],500,8)
AR=courbe([(-2.05,3.46),(-1.62,3.16),(-1.30,2.86),(-1.16,2.62),(-1.02,2.36),(-.62,2.10),(-.42,1.80),(-.36,.9),(-.36,0)],300,6);AR[0]=AV[-1]
CX=.55                                                           # centre du dôme
def dome(x,y):                                                   # hauteur du dessus : dôme, crêtes de la glabelle et des yeux
    r=np.hypot((x-CX)/3.45,y/3.95);z=1.72*np.clip(1-r**2.3,0,1)**.62;ya=np.abs(y);X=np.clip((x+.4)/3.3,-.2,1.4)
    z+=.10*np.exp(-(y/.11)**2)*ss(2.7,2.0,x)*ss(-.6,-.2,x)                       # crête du milieu
    z+=.13*np.exp(-((ya-(2.02-.42*np.clip(X,0,1)**2))/.16)**2)*ss(2.5,1.5,x)*ss(-1.1,-.3,x)      # crêtes qui portent les yeux
    z-=.13*np.exp(-((ya-(.98-.38*np.clip(X,0,1)**1.5))/.17)**2)*ss(2.6,1.6,x)*ss(-.8,-.1,x)      # sillons de chaque côté du lobe central
    return z
PW,OX=1.6,2.1                                                     # réglages trouvés par essais : aucun pli
def rayons(B,s_):                                                # au départ du centre, un éventail régulier ; au bord, le vrai contour : sans cela le maillage se replie à l'arrière
    O=V_(OX,0);d=np.linalg.norm(B-O,axis=1);co=np.arctan2(AV[-1][1],AV[-1][0]-OX);t=np.where(s_<=.70,np.arctan2(B[:,1],B[:,0]-OX),co+(np.pi-co)*np.clip((s_-.70)/.30,0,1));return np.stack([np.cos(t),np.sin(t)],1)*d[:,None]
def f_tete(u,v):                                                 # u : du centre au bord ; v : tour complet (0 = devant)
    w=((v+.5)%1)-.5;s_=np.abs(w)*2;sg=np.where(w<0,-1.,1.);q=s_/.70;i=np.clip(q,0,1)*(len(AV)-1);j=np.clip((s_-.70)/.30,0,1)*(len(AR)-1)
    B=np.where((s_<=.70)[:,None],np.stack([np.interp(i,np.arange(len(AV)),AV[:,k]) for k in(0,1)],1),np.stack([np.interp(j,np.arange(len(AR)),AR[:,k]) for k in(0,1)],1))
    r=np.minimum(u/.80,1);O=V_(OX,0);F=rayons(B,s_);xy=O+F*r[:,None]+(B-O-F)*(r**PW)[:,None];xy[:,1]+=1.4*ss(.50,.70,s_)*B[:,1]*r*r*(1-r);z=dome(xy[:,0],xy[:,1]);d=np.linalg.norm(B-O,axis=1)*(1-r)
    ar=ss(.66,.74,s_);z=z+.13+.055*np.exp(-((d-.10)/.09)**2)*(1-ar)-.05*np.exp(-((d-.36)/.14)**2)*(1-ar)     # bourrelet du bord
    k=np.clip((u-.80)/.20,0,1);t=np.pi*k;e=.13;C0=V_(.4,0);xy=xy+(C0-B)/np.linalg.norm(C0-B,axis=1,keepdims=True)*((1-np.cos(t))*.5*(.55-.25*ar))[:,None];z=z-(z-.05)*ss(0,.55,k)*(.30+.70*(1-ar))-.10*ar*k
    return np.stack([xy[:,0],xy[:,1]*sg,z],1)
def taches(P,k):b=fbm(P*1.4,4,k);b2=fbm(P*7,3,k+1);d,t=centres(P*5.5,k+2,.85);return b,b2,d,t
def grain(P,k):                                                  # carapace chagrinée : petits grains serrés, plus clairs au sommet
    d,t=centres(P*13,k,.9);g=ss(.42,.08,d)*(.5+.5*t);return g,fbm(P*22,2,k+1)
def p_tete(u,v,P,n):
    x,y,z=P.T;b,b2,d,t=taches(P,3);ya=np.abs(y);w=np.abs(((v+.5)%1)-.5)*2;c=mel(np.broadcast_to(VERT,(len(u),3)),OCRE,ss(.40,.70,b)*.55);c=mel(c,BRUN,ss(.55,.95,z/2.0+.5*(b-.5))*.55);c=mel(c,BRUN*.7,ss(.60,.72,b2)*.40);c=mel(c,CLAIR,ss(.62,.80,u)*ss(.70,.62,w)*.42)
    c=mel(c,NOIR*2.5,.75*np.exp(-((ya-(.98-.38*np.clip((x+.4)/3.3,0,1)**1.5))/.10)**2)*ss(2.5,1.6,x)*ss(-.9,-.1,x));c=mel(c,CLAIR*.9,.35*np.exp(-(y/.07)**2)*ss(2.6,2.,x));c=mel(c,BRUN,ss(.86,1.,u)*.6)
    po=ss(.24,.10,d)*(t>.45);oc=np.exp(-(np.hypot(x-2.35,ya-.13)/.055)**4);c=mel(c,NOIR,oc);g,f=grain(P,7);g=g*ss(1.,.82,u);return c*(.50+.45*b+.40*b2+.30*g+.22*(f-.5))[:,None]*(1-.35*po)[:,None],-.014*po+.02*b2+.008*b+.02*oc+.011*g+.006*f
a.piece(Nappe(f_tete,5.2,21.,(.4,.1,(0,0,1))),np.r_[np.linspace(0,.70,18),.74,.77,.80,.84,.89,1.],96,'tronc',p_tete,dens=1.)
# yeux composés, en amande sur la crête
DY=un(V_(.10,.72,.80))
def f_oeil(u,v):t=2*np.pi*v;q=np.sin(np.pi*.72*u);C=V_(.62,1.99,float(dome(np.array([.62]),np.array([1.99]))[0])+.10);e1=un(V_(1,-.10,.04));e2=np.cross(DY,e1);return C+e1*(.40*q*np.cos(t))[:,None]+e2*(.20*q*np.sin(t))[:,None]+DY*(.15*np.cos(np.pi*.72*u)-.04)[:,None]
a.piece(Nappe(f_oeil,.6,1.7,(.4,.1,DY)),6,16,'tronc',facettes(A(.050,.036,.026),A(.13,.095,.06),26.,(.014,.011,.010)),sym=True,mat='oeil',dens=1.8,ombre=lambda u:.3+0*u)
# ---------- second bouclier : hexagone aux bords festonnés
BO=courbe([(-.50,0),(-.50,1.0),(-.58,1.66),(-.80,2.02),(-1.14,2.28),(-1.36,2.30),(-1.80,2.08),(-2.30,1.74),(-2.80,1.36),(-3.28,.98),(-3.72,.62),(-3.92,.40),(-3.74,.24),(-3.66,0)],400,5)
EP=[(-1.42,2.28,.66,.40),(-1.86,2.02,1.00,.36),(-2.32,1.70,1.06,.30),(-2.78,1.36,1.02,.25),(-3.20,1.03,.92,.20),(-3.56,.74,.72,.16)]      # épines mobiles : attache, longueur, écart
def dome2(x,y):
    r=np.hypot((x+1.75)/2.35,y/2.55);ya=np.abs(y);z=1.28*np.clip(1-r**2.2,0,1)**.7*np.interp(x,[-4,-3,-.4],[.55,.80,1.10]);lg=np.interp(x,[-3.7,-.4],[.26,.92]);z+=.16*ss(lg+.12,lg-.12,ya)*ss(-3.7,-3.2,x);z+=.09*np.exp(-(y/.10)**2)*ss(-3.8,-3.4,x)
    for k in range(6):z-=.085*np.exp(-(np.hypot((x+.95+.42*k),ya-np.interp(-.95-.42*k,[-3.7,-.4],[.26,.92]))/.10)**2)              # creux des attaches musculaires
    return z
def f_abd(u,v):
    w=((v+.5)%1)-.5;s_=np.abs(w)*2;sg=np.where(w<0,-1.,1.);i=s_*(len(BO)-1);B=np.stack([np.interp(i,np.arange(len(BO)),BO[:,k]) for k in(0,1)],1);O=V_(-1.75,0);r=np.minimum(u/.82,1)
    fe=np.zeros(len(u))
    for x,y,l,q in EP:fe+=.12*np.exp(-(np.hypot(B[:,0]-x,B[:,1]-y)/.13)**2)
    d=np.linalg.norm(B-O,axis=1,keepdims=True);B=B-(B-O)/d*fe[:,None];xy=O+(B-O)*r[:,None];z=dome2(xy[:,0],xy[:,1])+.24;k=np.clip((u-.82)/.18,0,1);xy=xy-(B-O)/d*(.45*k*k)[:,None];z=z-(z-.14)*ss(0,.55,k);return np.stack([xy[:,0],xy[:,1]*sg,z],1)
def p_abd(u,v,P,n):
    x,y,z=P.T;b,b2,d,t=taches(P,13);ya=np.abs(y);c=mel(np.broadcast_to(VERT*.95,(len(u),3)),OCRE,ss(.40,.70,b)*.5);c=mel(c,BRUN,ss(.5,.9,z/1.6+.5*(b-.5))*.5);c=mel(c,BRUN*.7,ss(.60,.72,b2)*.40);c=mel(c,CLAIR,ss(.66,.82,u)*.38);cr=np.zeros(len(u))
    for k in range(6):cr=np.maximum(cr,np.exp(-(np.hypot((x+.95+.42*k),ya-np.interp(-.95-.42*k,[-3.7,-.4],[.26,.92]))/.10)**2))
    c=mel(c,NOIR*1.5,cr*.8);c=mel(c,CLAIR*.9,.35*np.exp(-(y/.06)**2));c=mel(c,BRUN,ss(.88,1.,u)*.6);po=ss(.24,.10,d)*(t>.5);g,f=grain(P,17);g=g*ss(1.,.84,u);return c*(.50+.45*b+.40*b2+.30*g+.22*(f-.5))[:,None]*(1-.35*po)[:,None],-.012*po+.02*b2-.02*cr+.011*g+.006*f
def sans_pli(f,m,n=np.linspace(.02,.98,97),k=60):                 # vérifie qu'aucune maille du dessus ne se retourne
    U,N=np.meshgrid(np.linspace(.01,m-.01,k),n*.5);X=f(U.ravel(),N.ravel()).reshape(97,k,3);A_,B_=np.diff(X,axis=1)[:-1],np.diff(X,axis=0)[:,:-1];c=A_[...,0]*B_[...,1]-A_[...,1]*B_[...,0];assert (c>0).all() or (c<0).all(),(f.__name__,(c>0).mean())
sans_pli(f_tete,.80);sans_pli(f_abd,.82)
a.piece(Nappe(f_abd,3.6,13.,(.4,.25,(0,0,1))),np.r_[np.linspace(0,.72,14),.77,.82,.87,.92,1.],84,'abdomen',p_abd,dens=1.05)
def p_ep(u,v,P,n):b=fbm(P*5,3,23);return mel(mel(np.broadcast_to(CLAIR*.75,(len(u),3)),OCRE*.8,ss(.1,.5,u)),BRUN*.7,ss(.55,1.,u))*(.7+.55*b)[:,None],.012*b
for x,y,l,q in EP:
    d=un(V_(-1.,q*1.15,-.04));w=np.cross(d,V_(0,0,1.));B=V_(x+.10,y-.10,.27);a.piece(Tube([(*(B+d*l*t+V_(-.10,-.05,0)*l*t*t),.105*h,.050*h+.004) for t,h in((0,.75),(.12,1.),(.35,.88),(.62,.60),(.86,.27),(1.,.04))],large=w),9,8,'abdomen',p_ep,sym=True,dens=1.3)
# ---------- aiguillon : trois arêtes, rainure dessous
AI=Tube([(-3.58,0,.60,.20,.22),(-3.85,0,.60,.29,.27),(-4.15,0,.58,.25,.24),(-6.,0,.52,.20,.19),(-9.,0,.42,.135,.13),(-12.2,0,.31,.07,.07),(-13.9,0,.25,.02,.02),(-14.1,0,.24,0,0)],prof=lambda u,th,C:1+.17*np.cos(3*(th-np.pi/2)))
def p_ai(u,v,P,n):b=fbm(P*np.array([1.2,5,5]),4,31);d,t=centres(P*np.array([3.2,7,7]),33,.8);e=ss(.30,.12,d)*(t>.4)*(np.abs(n[:,1])<.8);c=mel(np.broadcast_to(VERT*.9,(len(u),3)),BRUN*.9,ss(.35,.65,b));c=mel(c,CLAIR*.9,ss(.80,.98,n[:,2])*.35);c=mel(c,OCRE,ss(.2,.0,u)*.4);return c*(.6+.7*b)[:,None],.03*e*ss(.98,.8,u)+.01*b
wq=chaine([-14.2+14.2,(14.2-8.6)/10.7,1.02],['dard2','dard1']);a.piece(AI,np.unique(np.r_[np.linspace(0,.12,5),np.linspace(.12,1,26)]),12,lambda u,P:(lambda k:{'dard1':1-k,'dard2':k})(ss(-7.6,-9.6,P[:,0])),p_ai,dens=.9)
# ---------- dessous : plancher, pattes à pinces, pousseurs, plaques des branchies
def p_des(u,v,P,n):b=fbm(P*2.4,4,41);return mel(np.broadcast_to(BRUN*1.5,(len(u),3)),OCRE*.55,ss(.4,.7,b)*.6)*(.55+.6*b)[:,None],.04*b
a.piece(Tube([(2.9,0,.52,.02,.01),(2.2,0,.52,1.5,.16),(.8,0,.50,2.5,.20),(-.3,0,.50,2.0,.20),(-.7,0,.50,1.2,.12),(-.9,0,.5,.02,.01)]),10,10,'tronc',p_des,dens=.35)
for i in range(5):x=-.95-.44*i;w_=1.72-.27*i;a.piece(Tube([(x+.16,0,.36,w_*.90,.03),(x,0,.30,w_,.045),(x-.34,0,.24,w_*.92,.035),(x-.44,0,.23,w_*.6,.01)]),4,10,'abdomen',p_des,dens=.35)
def p_pat(u,v,P,n):b=fbm(P*4,3,43);an=.5+.5*np.cos(2*np.pi*u*5);return mel(mel(np.broadcast_to(OCRE*.60,(len(u),3)),BRUN,ss(.35,.7,b)),CLAIR*.7,ss(.9,1,an)*.5)*(.7+.5*b)[:,None],.02*b
PT=[(1.75,.50,.55,1.45),(1.20,.62,.22,1.90),(.65,.70,-.06,2.10),(.10,.70,-.30,2.10),(-.30,.62,-.45,1.95)]
for i,(x0,y0,dx,l) in enumerate(PT):
    d=un(V_(dx,1,0));p=lambda t,z:V_(x0,y0,0)+d*l*t+V_(0,0,z);n=f'patte{i}_G';a.os(f'patte{i}',p(0,.45),p(1,.1),'tronc',True)
    a.piece(Tube([(*p(0,.42),.15,.13),(*p(.22,.40),.17,.14),(*p(.34,.45),.12,.11),(*p(.40,.46),.15,.13),(*p(.60,.38),.12,.10),(*p(.66,.36),.13,.11),(*p(.84,.18),.095,.085),(*p(.90,.14),.105,.09),(*p(1.,.06),.07,.06),(*p(1.02,.05),0,0)],large=(1,0,0)),18,8,n,p_pat,sym=True,dens=.55)
    if i<4:
        for g in(1,-1):e=un(d+V_(-d[1],d[0],0)*.22*g);B=p(.97,.08);a.piece(Tube([(*(B+e*.42*t+V_(0,0,-.05*t)),.055*(1-t**2)*1.+.004,.045*(1-t**2)+.004) for t in(0,.3,.6,.85,1.)],large=(1,0,0)),5,6,n,p_pat,sym=True,dens=.6)
    else:
        for g in(-1.1,-.4,.4,1.1):e=un(V_(d[0]*math.cos(g)-d[1]*math.sin(g),d[1]*math.cos(g)+d[0]*math.sin(g),0));B=p(.97,.06);a.piece(Tube([(*(B+e*.40*t),.02+.06*math.sin(math.pi*min(1,t*.95)),.012) for t in(0,.25,.5,.75,1.)],large=(-e[1],e[0],0)),5,6,n,p_pat,sym=True,dens=.6)
for q in(('tronc',(-.5,0,.6),(2.5,0,.8),''),('abdomen',(-.45,0,.75),(-3.4,0,.6),'tronc'),('dard1',(-3.75,0,.60),(-8.6,0,.44),'abdomen'),('dard2',(-8.6,0,.44),(-14,0,.24),'dard1')):a.os(*q)
a.bones.sort(key=lambda b:b[0].startswith('patte'))
print('plumes 0 faces',sum((len(p['u'])-1)*p['nv']*(2 if p['sym'] else 1) for p in a.p))
fabrique(a,OUT,TX,rough=.46,tn=1024,pas=1.6)
