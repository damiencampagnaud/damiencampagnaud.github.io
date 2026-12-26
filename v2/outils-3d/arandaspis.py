# Arandaspis prionotolepis, 13 cm. Bouclier du dos assez plat, bouclier du ventre bombé, rangée de petites plaques en losange sur les ouvertures des branchies (plus de 15), yeux tout à l'avant cerclés d'os, bouche ronde ouverte sans mâchoires (forme supposée ; narines non dessinées, leur place est inconnue),
# tubercules serrés, lignes sensibles, écailles en baguettes disposées en chevrons, queue en palette, pas de nageoires sur les côtés (Wikipédia, Arandaspis et Arandaspida ; relief lu sur la photo du fossile de la fiche).
# Tronc et queue inconnus chez Arandaspis : d'après Sacabambaspis, son proche parent. Couleurs supposées.
import sys,os
OUTILS,OUT,TX=sys.argv[-3],sys.argv[-2],int(sys.argv[-1]);sys.path[:0]=[os.path.dirname(os.path.abspath(__file__)),OUTILS]
from pieces import *
K=1/13;a=Animal('arandaspis');OX,OZ=6.5,1.35
SABLE,OLIVE,BRUN,NUIT,NACRE,OS=A(.42,.31,.165),A(.215,.175,.082),A(.105,.060,.030),A(.022,.016,.013),A(.70,.67,.56),A(.62,.50,.31)
PX=np.array([.6,1.5,2,3,4,5,6,7,8,9,10,11,11.6,12,12.45,12.7,12.85,12.93,12.95]);HT=np.array([1.42,1.48,1.62,1.79,1.94,2.09,2.23,2.39,2.53,2.64,2.65,2.47,2.25,2.06,1.84,1.71,1.61,1.52,1.38]);BA=np.array([1.32,1.24,1.04,.78,.56,.34,.18,.09,.06,.03,.01,.10,.27,.47,.75,.91,1.03,1.15,1.38]);LA=np.array([.008,.018,.075,.25,.40,.56,.73,.89,1.03,1.16,1.24,1.18,1.05,.93,.71,.50,.31,.18,0])
fin=np.linspace(PX[0],PX[-1],400);lis=lambda V:np.convolve(np.pad(np.interp(fin,PX,V),8,mode='edge'),np.ones(17)/17,'valid');HTf,BAf,LAf=lis(HT),lis(BA),lis(LA);bo=ss(12.4,12.75,fin)
HTf,BAf,LAf=[f*(1-bo)+np.interp(fin,PX,V)*bo for f,V in((HTf,HT),(BAf,BA),(LAf,LA))]
def coupe(x,th,plus=0.):                                                     # point de la peau à l'abscisse x et à l'angle th (0 sur le côté gauche, pi/2 sur le dos)
    t,b,l=[np.interp(x,fin,V) for V in(HTf,BAf,LAf)];zc=b+.45*(t-b);c,s=np.cos(th),np.sin(th);h=np.where(s>0,t-zc,zc-b);ex=np.where(s>0,.86,1.)
    return np.stack([x-OX,np.maximum(l+plus,.1*l)*np.sign(c)*np.abs(c)**ex,zc+np.maximum(h+plus,.1*h)*np.sign(s)*np.abs(s)**np.where(s>0,.94,1.)-OZ],1)
UM,XM=.20,12.68;_a=np.linspace(0,1,241);_l=lambda V:np.convolve(np.pad(np.interp(_a,(0,.25,.48,.62,.72,.86,1),V),10,mode='reflect',reflect_type='odd'),np.ones(21)/21,'valid');BR,BX=_l((0,.21,.28,.31,.38,.74,1)),_l((11.9,11.96,12.36,12.76,12.885,12.845,12.68))
class Peau:                                                                  # surface : x(u,th), puis repli vers l'intérieur au bord arrière
    def __init__(s,xa,xb,plus,g,L,repli=.05,bouche=False):s.b=bouche;s.xa,s.xb,s.plus,s.g,s.repli=xa,xb,plus,g,repli;s.L=L*K;s.per=2*math.pi*1.25*K;s.sg=1;q=s(A(.6),A(.5));s.sg=1 if (s.normale(A(.6),A(.5))[0]@A(0,0,1))>0 else -1
    def brut(s,u,v):                                                         # bouche ronde : la peau passe la lèvre et rentre dans une cavité
        u=np.asarray(u,float);a=u/UM if s.b else u+9;u=np.clip((u-UM)/(1-UM),0,1) if s.b else u;th=2*np.pi*(v-.25);t=np.clip(u/(1-s.repli),0,1);r=np.clip((u-1+s.repli)/s.repli,0,1);b=s.xb(th);x=s.xa+(b-s.xa)*s.g(t);p=coupe(x+.10*r,th,s.plus(x)-.20*r)
        if not s.b:return p
        zc=float(np.interp(XM,fin,HTf)+np.interp(XM,fin,BAf))/2-OZ;d=a<1;R=np.where(d,np.interp(a,_a,BR),1.);p[:,1]*=R*(.80+.20*R);p[:,2]=zc+(p[:,2]-zc)*R;p[:,0]=np.where(d,np.interp(a,_a,BX)-OX,p[:,0]);p[:,0]+=.34*(p[:,2]-zc)*ss(12.35,XM,p[:,0]+OX)*np.where(d,R,1);return p
    def __call__(s,u,v):return s.brut(u,v)*K
    def normale(s,u,v,e=2e-3):
        u=np.clip(u,.004,(1-s.repli*1.05)*((1-UM) if s.b else 1)+(UM if s.b else 0));n=np.cross(s(u+e,v)-s(u-e,v),s(u,v+e)-s(u,v-e));n/=np.linalg.norm(n,axis=1,keepdims=True)+1e-15;return n*s.sg
def grains(P,et,f,k):                                                        # tubercules allongés dans le sens du corps
    d,t=centres(P*A(f/et,f,f),k,.85);return ss(.46,.16,d),t
def fond(P,n,k):
    N1,N2,N3=fbm(P*A(.55,.9,.9),4,k),fbm(P*4,3,k+1),fbm(P*16,2,k+2);h=n[:,2];dos=ss(-.35,.35,h+.35*(N1-.5));c=mel(np.broadcast_to(NACRE,(len(P),3)),SABLE,ss(-.75,-.15,h+.4*(N1-.5)));c=mel(c,OLIVE*A(.92,1.,.86),dos*.95);c=mel(c,BRUN,ss(.55,1.,h+.35*(N1-.5))*.45);c=mel(c,NUIT,ss(.60,.72,N2)*ss(-.3,.4,h)*.45)
    b=np.sin(P[:,0]*2*np.pi/1.55+1.9*(fbm(P*A(.5,.8,.8),3,k+4)-.5)*2);c=mel(c,BRUN,ss(.15,.75,b+.7*(N2-.5))*ss(.0,.65,h)*.85);return c,N1,N2,N3,h
# ---- bouclier : dos, ventre et plaques des branchies d'une seule coque
ZB=lambda x:np.interp(x,(8.0,8.8,9.6,10.6,11.6,12.2,12.6),(1.50,1.33,1.17,1.07,1.10,1.22,1.38))-OZ;LB=lambda x:np.interp(x,(8.0,9,10.6,11.8,12.35),(.07,.115,.120,.085,.045));XA,XZ=12.0,8.55;NB=19
def bord(th):s_=np.sin(th);return 8.28+np.where(s_>0,.42*s_**2,.95*np.abs(s_)**1.5)
def p_tete(u,v,P,n):
    P=P/K;x,y,z=P[:,0]+OX,P[:,1],P[:,2];c,N1,N2,N3,h=fond(P,n,3);d=(z-ZB(x))/LB(x);w=v*72;i=np.floor(w);q2=(x+.045*np.sin(w*1.3+4*N1))/.19+((np.sin(i*12.9898)*43758.5)%1);k2=np.floor(q2);t1=(np.sin(k2*78.233+i*37.719)*43758.5)%1;q=(XA-x)/(XA-XZ)*NB;f=q%1;dans=ss(0,1.6,q)*(q<NB+1.5);lo=np.abs(d)+.55*np.abs(f-.5)*2*0;lz=np.abs(d)+.80*np.abs(2*f-1)**1.3;br=dans*ss(1.02,.90,lz);ba=dans*ss(1.12,1.0,np.abs(d))
    g1=ss(1.,.35,np.hypot((q2-k2-.5)/(.30+.16*t1),(w-i-.5)/.40))*(1-ba);g2,t2=grains(P,2.,12,8);av=ss(12.15,12.5,x);g1=g1*(1-av)+g2*.6*av;r=.017*g1*(.6+.8*t1)+.004*g2;c=mel(c,OS,g1*(.16+.34*t1));c=mel(c,NUIT,ss(.35,.0,g1)*(1-ba)*.30);c=mel(c,NUIT,ss(.62,.72,fbm(P*3.1,3,14))*ss(.0,.5,h)*.35)
    # sillons : autour des plaques, lignes sensibles du dos, du tour de l'oeil et du ventre
    si=dans*ss(.16,.04,np.abs(np.abs(d)-1.06));jo=ba*(1-br);bom=br*ss(1.,.35,lz)
    ay=np.abs(y);lg=lambda e,l=.026:ss(l,l*.3,np.abs(e));po=ss(.2,.6,np.sin(x*2*np.pi/.42)+.6);l1=lg(ay-(.50+.10*np.sin((x-9)*1.1)))*(h>.45)*(x<12.1);l2=lg(ay-(.30+.06*(12.4-x)))*(h<-.45)*(x<12.0)*(x>9.6);l3=lg(np.hypot(x-12.35,(z-.32)*1.2)-.36)*(h>-.1)*(ay>.35);li=np.maximum(np.maximum(l1,l2)*po,l3*.8)
    cr=np.exp(-(ay/.10)**2)*(h>.5)*ss(12.2,11,x);r=r+br*(.020*bom+.004*g2)-.010*si-.008*jo-.022*li+.03*cr
    c=mel(c,OLIVE*1.25,br*.75);c=mel(c,OS,br*bom*(.12+.16*N2));c=mel(c,BRUN,np.maximum(si*.32,jo*.35));tr=ba*ss(.042,.022,np.hypot(np.minimum(f,1-f)*.235,(d+.42)*LB(x)));c=mel(c,NUIT,tr*.85);r=r-.014*tr;c=mel(c,BRUN,li*.7)
    # sous la lèvre, longues rangées de petites plaques sous la lèvre
    zz=z+OZ;m=ss(12.30,12.52,x)*(zz<1.16);ra=np.abs(((y*(1+.25*(12.95-x)))/.062)%1-.5)*2;ta=np.abs(((x+.02*np.sin(y*40))/.085)%1-.5)*2;pl=m*ss(.66,.60,np.abs(y))*ss(1.10,1.02,zz);c=mel(c,NACRE,pl*.6);c=mel(c,NUIT,pl*np.maximum(ss(.72,.95,ra)*.8,ss(.82,.97,ta)*.55));r=r-pl*.018*ss(.7,1,ra)
    pi_=ss(.045,.028,np.hypot(ay-.075,x-12.18))*(h>.3);c=mel(c,NUIT,pi_*.6);r=r-.02*pi_;q=u/UM;de=ss(.74,.62,q);c=mel(c,BRUN,ss(.86,.72,q)*.55);c=mel(c,A(.27,.115,.085),de*.9);c=mel(c,NUIT*.6,ss(.60,.28,q));r=r*(1-de)
    e=bord(np.arctan2(z-.0,y));ar=ss(.16,.03,x-e);c=mel(c,OS,ar*.35);c=mel(c,NUIT,ss(.95,.975,u)*.8);return c*(.66+.68*N2)[:,None]*(.86+.28*N3)[:,None],(r+.006*(N3-.5)-.03*ss(.05,.0,x-e))*K
a.os('tronc',tuple((A(7.6,0,1.35)-A(OX,0,OZ))*K),tuple((A(8.7,0,1.35)-A(OX,0,OZ))*K));a.os('tete',tuple((A(8.7,0,1.35)-A(OX,0,OZ))*K),tuple((A(12.9,0,1.4)-A(OX,0,OZ))*K),'tronc')
QX=[(7.6,1.35),(5.7,1.28),(3.9,1.27),(2.1,1.33),(.2,1.38)]
for i in range(4):a.os(f'queue{i+1}',((QX[i][0]-OX)*K,0,(QX[i][1]-OZ)*K),((QX[i+1][0]-OX)*K,0,(QX[i+1][1]-OZ)*K),f'queue{i}' if i else 'tronc')
a.piece(Peau(XM,bord,lambda x:.055*ss(12.7,11.6,x),lambda t:.35*t**2+.65*t**1.25,6.1,bouche=True),np.r_[0,.045,.08,.10,.112,.122,.13,.142,.155,.17,.185,.20,UM+(1-UM)*np.r_[.015,.04,np.linspace(.08,.95,25),.965,.985,1]],40,'tete',p_tete,dens=1.35)
# ---- tronc : écailles en baguettes, en chevrons, carènes du dos et du ventre
def ecailles(P,x,z,la,haut):                                                 # haut : -1 ventre, 1 dos ; renvoie relief et joints
    v=haut;q=x/.175+3.3*np.abs(v+.05)+.12*np.sin(v*9);i=np.floor(q);f=q-i;ri=(np.sin(i*91.7)*4375.8)%1;w=(v+1)*1.9+ri;g=w%1;jt=np.maximum(ss(.24,.03,f)*.9,ss(.035,.008,np.minimum(g,1-g))*.7);t=(np.sin(i*12.9898+np.floor(w)*78.233)*43758.5)%1;p=np.abs((v*13+ri)%1-.5)*2;pe=ss(.95,.3,np.hypot((f-.55)/.42,p));return .030*(1-f)*ss(0,.2,f)+.012*pe,jt,t,f+2*(pe>.5)
wq=chaine([(c-OX)*K for c in(-1,2.1,3.9,5.7,7.6,9.5)],['queue4','queue3','queue2','queue1','tronc'])
def p_tronc(u,v,P,n):
    P=P/K;x,y,z=P[:,0]+OX,P[:,1],P[:,2];c,N1,N2,N3,h=fond(P,n,3);t_,b_=np.interp(x,fin,HTf)-OZ,np.interp(x,fin,BAf)-OZ;hh=np.clip((z-b_)/(t_-b_)*2-1,-1,1);r,jt,t,f=ecailles(P,x,z,y,hh);g2,_=grains(P,1.6,12,8);c=mel(c,OS,(f>1.5)*(.16+.30*t));c=mel(c,BRUN,(t<.35)*.30);c=mel(c,NUIT,jt*.62)
    k=ss(.93,.985,np.abs(hh));s=np.abs((x/.30)%1-.5)*2;c=mel(c,OS,k*.4);c=mel(c,NUIT,k*ss(.8,.97,s)*.7);li=ss(.035,.012,np.abs(hh-.02))*ss(5,6,x)*ss(.0,.5,np.sin(x*2*np.pi/.255));c=mel(c,NUIT,li*.6)
    return c*(.66+.68*N2)[:,None]*(.86+.28*N3)[:,None],(r-.022*jt+.004*g2+.02*k-.012*li+.005*(N3-.5))*K
a.piece(Peau(9.4,lambda th:0*th+1.0,lambda x:-.10*ss(8.4,8.9,x),lambda t:t,8.3,.02),np.r_[np.linspace(0,.98,34),1],28,lambda u,P:wq(P[:,0]),p_tronc,dens=1.05)
# ---- queue : palette plate, plus haute que le bout du corps
S=[(2.9,1.35,.05,.05),(2.5,1.355,.22,.10),(2.0,1.36,.41,.095),(1.5,1.37,.56,.072),(1.0,1.385,.60,.055),(.55,1.40,.52,.045),(.22,1.41,.34,.036),(.05,1.415,.16,.028),(.0,1.415,0,0)]
def p_queue(u,v,P,n):
    P=P/K;x,z=P[:,0]+OX,P[:,2]+OZ-1.38;n=n*A(1,1,0)+A(0,0,1)*np.clip(z,-.6,.6)[:,None]*1.1;c,N1,N2,N3,h=fond(P,n,3);an=np.arctan2(z,2.9-x);q=an*26;f=q%1;ro=np.hypot(z,2.9-x);g=(ro/.21+.5*(np.floor(q)%2))%1;jt=np.maximum(ss(.16,.03,np.minimum(f,1-f)),ss(.14,.02,g)*.7);e=np.abs(z)/(np.interp(x,[s[0] for s in S][::-1],[s[2] for s in S][::-1])+1e-3)
    c=mel(c,OS,.25*(1-jt));c=mel(c,NUIT,jt*.55);c=mel(c,BRUN,ss(.72,1.,e)*.55);return c*(.66+.68*N2)[:,None]*(.86+.28*N3)[:,None],(.012*np.sqrt(np.clip(1-(2*f-1)**2,0,1))-.014*jt+.004*(N3-.5))*K
a.piece(Tube([((x-OX)*K,0,(z-OZ)*K,w*K,e*K) for x,z,w,e in S],large=(0,0,1)),20,14,lambda u,P:wq(P[:,0]),p_queue,dens=1.1)
# ---- yeux : globe sombre dans un anneau d'os
E_=(A(12.60,.47,1.62)-A(OX,0,OZ));D=A(.62,.74,.28);D/=np.linalg.norm(D)
def p_oeil(u,v,P,n):q=((P/K-E_)@D)/.125;c=mel(np.broadcast_to(A(.115,.070,.024),(len(u),3)),NUIT*.5,ss(.70,.80,q));return mel(c,NUIT,ss(.62,.45,q)),0*u
def p_ann(u,v,P,n):q=((P/K-E_+D*.03)@D)/.165;w=P/K-E_;s=np.arctan2(w@np.cross(D,A(0,0,1)),w[:,2]);j=ss(.75,.97,np.abs((s/(2*np.pi)*8)%1-.5)*2);c=mel(np.broadcast_to(SABLE*.55+OLIVE*.35,(len(u),3)),NUIT,np.maximum(j*.30,ss(.80,.90,q)));return c*(.8+.4*fbm(P/K*9,3,4))[:,None],-.012*j*K
a.piece(boule((E_-D*.075)*K,D,.165*K,.80),10,18,'tete',p_ann,sym=True,dens=1.8);a.piece(boule((E_-D*.030)*K,D,.125*K),12,18,'tete',p_oeil,sym=True,dens=2.6,mat='oeil')
fabrique(a,OUT,TX,rough=.44,tn=1024 if TX>1024 else None,ech=1/K)
