# Notocaris tapscotti, petit crustacé pygocéphalomorphe de Whitehill, sculpté en centimètres : corps de 1,6 cm. Taille estimée d'après Pygaspis, un proche parent du Brésil (carapace de 7,4 mm).
# Aucune image de l'espèce trouvée : formes du groupe, d'après Pygocephalus et Mamayocaris (Commons, domaine public) : bouclier court et large avec un sillon, abdomen en anneaux, queue en éventail, deux paires d'antennes avec de larges écailles, sept paires de pattes fines.
# Supposés : couleurs, longueur des antennes, relief du bouclier.
import sys,os
OUTILS,OUT,TX=sys.argv[-3],sys.argv[-2],int(sys.argv[-1]);sys.path[:0]=[os.path.dirname(os.path.abspath(__file__)),OUTILS]
from pieces import *
a=Animal('notocaris');AMBRE,ROUX,BRUN,NUIT,PALE=A(.42,.17,.060),A(.55,.090,.030),A(.110,.036,.016),A(.020,.010,.008),A(.74,.56,.34)
def chair(P,k):N1,N2=fbm(P*9,4,k),fbm(P*48,3,k+1);c=mel(np.broadcast_to(AMBRE,(len(P),3)),BRUN,ss(.44,.68,N1)*.65);c=mel(c,PALE,ss(.60,.74,fbm(P*22,3,k+3))*.45);return c,N1,N2
a.os('corps',(-.15,0,0),(.60,0,0))
# ---- bouclier : dôme court et large, arête au milieu, sillon en travers, bord épaissi
S=[(.745,0,.075,0,0),(.70,0,.072,.014,.010),(.63,0,.060,.040,.030),(.585,0,.046,.110,.078),(.50,0,.038,.168,.122),(.36,0,.030,.218,.158),(.18,0,.026,.248,.176),(0,0,.024,.256,.178),(-.12,0,.024,.246,.170),(-.158,0,.024,.236,.160),(-.165,0,.024,.215,.142),(-.150,0,.024,0,0)]
def p_bouc(u,v,P,n):
    x,y,z=P.T;c,N1,N2=chair(P,2);d,t=centres(P*17,4,.9);tb=ss(.42,.14,d);w=np.interp(-x,[-q[0] for q in S],[q[3] for q in S]);e=np.abs(y)/np.maximum(w,.02)
    si=np.exp(-((x-.30-.55*y*y/.06*.25)/.012)**2)*(z>-.02);s2=np.exp(-((x-.10-.10*np.abs(y)/.2)/.010)**2)*ss(.25,.45,e)*(z>-.02);ar=np.exp(-(y/.010)**2)*(z>0);bo=ss(.86,.97,e)*(z>-.06)+ss(-.135,-.150,x)
    c=mel(c,ROUX,ss(.05,.16,z)*.55);c=mel(c,NUIT,(si+s2)*.55);c=mel(c,PALE,np.clip(ar*.45+bo*.55,0,1));c=mel(c,PALE,tb*(t>.55)*.40*(z>.0));c=mel(c,PALE*.8,ss(-.02,-.07,z)*.7);return c*(.74+.5*N2)[:,None],.0060*ar-.0085*(si+s2)+.0040*np.clip(bo,0,1)+.0030*tb*(z>0)
a.piece(Tube(S,prof=lambda u,th,C:np.where(np.sin(th)<0,1-.42*np.sin(th)**2,1.)),np.r_[0,.02,.05,.09,np.linspace(.13,.84,17),.88,.91,.95,1],28,'corps',p_bouc,dens=1.3)
# ---- abdomen : six anneaux qui se recouvrent, puis la queue en éventail
AN=[2,5,9,14,20,26];LO=[.105,.105,.100,.100,.095,.110];pts=[A(-.125,0,.018)]
for d,l in zip(AN,LO):t=math.radians(d);pts.append(pts[-1]+l*A(-math.cos(t),0,-math.sin(t)))
RW=np.linspace(.212,.118,7);RH=np.linspace(.136,.070,7);wa=chaine([-1.05,pts[6][0],pts[3][0],-.13,.7],['queue','abd2','abd1','corps'])
a.os('abd1',tuple(pts[0]),tuple(pts[3]),'corps');a.os('abd2',tuple(pts[3]),tuple(pts[6]),'abd1');d7=(pts[6]-pts[5])/np.linalg.norm(pts[6]-pts[5]);a.os('queue',tuple(pts[6]),tuple(pts[6]+d7*.24),'abd2')
def anneau_(i):
    p,q=pts[i],pts[i+1];d=(q-p)/np.linalg.norm(q-p);L=LO[i];w0,w1,h0,h1=RW[i],RW[i+1],RH[i],RH[i+1];T_=[(-.030,0,0),(-.029,.6,.6),(-.022,.86,.86),(.004,.94,.94),(L*.40,1.,1.),(L*.80,1.05,1.05),(L*1.02,1.09,1.09),(L*1.08,1.04,1.04),(L*1.05,.88,.88),(L*1.0,0,0)];f=lambda s:np.clip(s/L,0,1)
    def peau(u,v,P,n):
        s=((P-p)@d)/L;c,N1,N2=chair(P,20+i);c=mel(c,ROUX,ss(.0,.8,n[:,2])*.50);c=mel(c,NUIT,ss(.22,.0,s)*.60);c=mel(c,PALE,ss(.80,.96,s)*.70);ar=np.exp(-(P[:,1]/.010)**2)*(n[:,2]>0);c=mel(c,PALE,ar*.35);c=mel(c,PALE*.8,ss(-.2,-.8,n[:,2])*.6);return c*(.74+.5*N2)[:,None],.0045*ss(.74,.84,s)-.0040*ss(.16,.06,s)+.004*ar
    R=Tube([(*(p+d*s),(w0+(w1-w0)*f(s))*x,(h0+(h1-h0)*f(s))*y) for s,x,y in T_],prof=lambda u,th,C:np.where(np.sin(th)<0,1-.35*np.sin(th)**2,1.));a.piece(R,R.S[::24],20,lambda u,P:wa(P[:,0]),peau,dens=1.)
    if i<5:                                                                  # petites pattes nageuses sous l'abdomen
        m=(p+q)/2;a.piece(Tube([(m[0],w0*.55,m[2]-h0*.45,.016,.010),(m[0]-.02,w0*.66,m[2]-h0*.80,.020,.008),(m[0]-.055,w0*.72,m[2]-h0*1.15,.014,.006),(m[0]-.075,w0*.74,m[2]-h0*1.30,0,0)],large=(1,0,0)),6,8,'abd1' if i<3 else 'abd2',p_patte,sym=True,dens=.7)
def p_patte(u,v,P,n):c,N1,N2=chair(P,50);c=mel(c,PALE,.40+.25*u);j=ss(.80,.97,np.abs((u*4)%1-.5)*2);return mel(c,BRUN,j*.65)*(.75+.5*N2)[:,None],-.0012*j
for i in range(6):anneau_(i)
E=pts[6]
def p_lame(u,v,P,n):c,N1,N2=chair(P,40);w=np.cos(2*np.pi*(v-.25));c=mel(c,ROUX,ss(.2,.8,u)*.5);c=mel(c,NUIT,ss(.72,.84,u)*ss(.97,.88,u)*.45);c=mel(c,PALE,np.exp(-(w/.10)**2)*.5+ss(.90,.98,u)*.7);st=np.sin(w*34)*ss(.35,.8,u);return c*(.76+.45*N2+.08*st)[:,None],.0040*np.exp(-(w/.12)**2)+.0010*st
def rame(an,l,w0,y0,os_='queue',sym=True,bas=0.):
    t=math.radians(an);u_=A(d7[0]*math.cos(t),math.sin(t),d7[2]*math.cos(t)-bas);u_/=np.linalg.norm(u_);o=E+A(.012,y0,-.004);lg=np.cross(u_,A(0,0,1));a.piece(Tube([(*(o+u_*l*s),w0*k,.0105*h) for s,k,h in((0,.30,1.6),(.12,.55,1.5),(.35,.88,1.2),(.62,1.05,.9),(.85,.90,.7),(.96,.55,.5),(1.,0,0))],large=tuple(lg)),12,12,os_,p_lame,sym=sym,dens=1.2)
rame(0,.215,.050,0,sym=False);rame(24,.225,.052,.050);rame(50,.215,.056,.078,bas=.05)
# ---- yeux sur de courts pédoncules, antennes et leurs écailles
a.piece(Tube([(.585,.045,.080,.020,.020),(.625,.070,.092,.019,.019),(.650,.088,.098,0,0)],large=(0,0,1)),4,10,'corps',p_patte,sym=True,dens=.7);a.piece(boule((.655,.092,.100),(.6,.8,.2),.034,.95),9,14,'corps',facettes(A(.050,.024,.014),A(.22,.13,.06),46),sym=True,dens=1.8,mat='oeil')
a.os('antenne',(.60,.085,.02),(.95,.20,.06),'corps',sym=True);a.os('antenne2',(.95,.20,.06),(1.55,.55,.10),'antenne',sym=True);a.os('antennule',(.63,.035,.045),(1.02,.10,.16),'corps',sym=True)
fl=lambda P,r,os_,n=22:a.piece(Tube([(*p,max(r*(1-i/(len(P)-1))**.8,.0012 if i<len(P)-1 else 0),max(r*(1-i/(len(P)-1))**.8,.0012 if i<len(P)-1 else 0)) for i,p in enumerate(P)],large=(0,0,1)),n,6,os_,lambda u,v,X,m:(mel(np.broadcast_to(AMBRE,(len(u),3)),PALE,ss(.2,.8,np.sin(u*150))*.8),0*u),sym=True,dens=.35)
a.piece(Tube([(.560,.095,.010,.030,.028),(.640,.112,.012,.036,.032),(.690,.125,.016,.030,.028),(.700,.128,.017,0,0)]),6,12,'antenne_G',p_patte,sym=True,dens=.9)
a.piece(Tube([(.625,.135,.004,.020,.012),(.700,.165,.004,.048,.011),(.800,.198,.006,.060,.009),(.880,.222,.008,.046,.007),(.930,.235,.010,.018,.005),(.945,.238,.010,0,0)],large=(-.3,1,0)),10,12,'antenne_G',p_lame,sym=True,dens=1.3)
wt=lambda u,P:{'antenne_G':1-ss(.90,1.02,P[:,0]),'antenne2_G':ss(.90,1.02,P[:,0])}
fl([(.690,.126,.018),(.82,.165,.045),(1.0,.235,.085),(1.2,.340,.110),(1.4,.470,.105),(1.58,.610,.070)],.0125,wt,34)
fl([(.600,.036,.050),(.70,.052,.080),(.84,.075,.125),(.98,.105,.165),(1.10,.140,.185)],.0110,'antennule_G');fl([(.660,.044,.062),(.78,.040,.085),(.92,.050,.105),(1.04,.072,.110)],.0085,'antennule_G',16)
# ---- sept paires de pattes : hanche sous le bouclier, genou, pointe au sol
for i in range(7):
    x=.47-.083*i;k=(i-3)/3;g=f'pattes{1+i//3 if i<6 else 2}';L=.30-.03*abs(k);X=x+.0;q=[(X,.120,-.060),(X-.045*k,.120+L*.42,-.040),(X-.085*k,.120+L*.80,-.095),(X-.115*k,.120+L*.98,-.178)]
    if i in(0,3):a.os(f'pattes{1+i//3}',(x-.08,.12,-.05),(x-.08,.36,-.10),'corps',sym=True)
    r=.0165-.001*abs(k);a.piece(Tube([(*q[0],r*1.2,r),(*(A(*q[0])*.5+A(*q[1])*.5+A(0,0,.012)),r,r*.9),(*q[1],r*.85,r*.8),(*(A(*q[1])*.5+A(*q[2])*.5+A(0,0,.010)),r*.75,r*.7),(*q[2],r*.60,r*.6),(*(A(*q[2])*.5+A(*q[3])*.5),r*.42,r*.42),(*q[3],0,0)],large=(1,0,0)),14,7,g+'_G',p_patte,sym=True,dens=.6)
fabrique(a,OUT,TX,rough=.36,tn=1024 if TX>1024 else None)
