# Hoploscaphites constrictus, 5,1 cm de long. Description de la sous-espèce de Maastricht (Machalski, Jagt et al. 2012 ; Machalski 2005) : coquille aplatie, tours très recouvrants à nombril minuscule, côtes sinueuses qui se divisent sur le flanc,
# rang de tubercules au bord du dos jusqu'à l'ouverture, renflements près du nombril, loge qui se déroule puis se recourbe en crochet. Forme de la loge d'après H. nebrascensis et H. nicolletii (Commons, CC0 et CC BY-SA 3.0). Corps et couleurs supposés.
import sys,os
OUTILS,OUT,TX=sys.argv[-3],sys.argv[-2],int(sys.argv[-1]);sys.path[:0]=[os.path.dirname(os.path.abspath(__file__)),OUTILS]
from cephalopode import *
K=1/10;a=Animal('hoploscaphites');CX,CZ,WER,NP,NL=.30,.75,2.2,14,9
MIEL,CREME,ROUX,BRUN,NUIT=A(.500,.270,.085),A(.700,.580,.400),A(.250,.062,.018),A(.070,.024,.016),A(.018,.014,.013)
# bord du dos, bord du nombril, demi-largeur ; q : tours pour la spire (négatif), 0 à 1 pour la loge
def spire(q):al=math.radians(168+360*q);r=1.95*WER**q;c,n=math.cos(al),math.sin(al);return (CX+r*c,CZ+r*n,CX+.055*r*c,CZ+.055*r*n,.345*r,q)
LG=[(-1.74,.55,.13,.52,.700),(-1.81,-.10,.03,.20,.715),(-1.73,-.75,.0,-.12,.720),(-1.47,-1.37,.05,-.41,.710),(-1.03,-1.90,.19,-.65,.690),(-.43,-2.27,.41,-.82,.660),(.25,-2.41,.67,-.88,.620),(.93,-2.27,.93,-.82,.580),(1.52,-1.86,1.16,-.67,.550)]
Pq=[spire(q) for q in np.arange(-4.5,.001,1/24)]+[(*p,(i+1)/9) for i,p in enumerate(LG)];Pq.append(tuple(2*A(*Pq[-1])-A(*Pq[-2])))
def table(P,n=30):P=np.array(P);t=np.linspace(0,1,n,endpoint=False)[:,None];p0,p1,p2,p3=P[:-3],P[1:-2],P[2:-1],P[3:];return np.concatenate([.5*(2*b+(c-a_)*t+(2*a_-5*b+4*c-d)*t*t+(3*b-a_-3*c+d)*t**3) for a_,b,c,d in zip(p0,p1,p2,p3)]+[P[-2:-1]])
TB=table(Pq);lit_=lambda q:[np.interp(q,TB[:,5],TB[:,j]) for j in range(5)]
def coupe(v):                                                                # v=0 au milieu du bord du nombril, .5 au milieu du dos ; -> (hauteur, côté) ; flancs plats, dos assez large
    th=2*np.pi*(v-.25);c,s=np.cos(th),np.sin(th);n=2.55;k=(np.abs(c)**n+np.abs(s)**n)**(-1/n);h,l=s*k,c*k;return h,l*(1.-.16*h-.05*h*h)
phase=lambda q:np.where(q<0,NP*q,NL*q)
flexion=lambda h:.30*h+.17*np.sin(2.6*h+.5)                                  # côte sinueuse, inclinée vers l'avant
def cotes(q,h):                                                              # -> côte principale, côtes du bord (trois pour une), tubercule
    p=phase(q)-flexion(h)*np.where(q<0,1.,.62);x=p-np.round(p);y=3*p-np.round(3*p);return np.exp(-(x/.17)**2),np.exp(-(y/.25)**2),x
def relief(q,h,l):
    A_,B_,x=cotes(q,h);cl=ss(-1.1,.3,q);b=A_*ss(.42,-.05,h)*ss(-1.02,-.80,h)*.90+(B_-.35)*ss(-.12,.40,h);co=np.exp(-((h+.74)/.17)**2)*A_*ss(.25,.6,np.abs(l))
    tu=np.exp(-(x/.155)**2-((h-.80)/.135)**2)*(np.abs(l)>.2)*ss(-.62,.12,q);return .042*b+.055*co+.100*tu**1.1*cl,tu
def place(q,h,l,k=1.):ox,oz,ix,iz,w=lit_(q);return np.stack([(ox+ix)/2+h*k*(ox-ix)/2,l*w*k,(oz+iz)/2+h*k*(oz-iz)/2],1)*K
def bosse(q,h,l):b,_=relief(q,h,l);return h+b*.95*ss(.0,.9,h),l+b*1.25*np.sign(l)*ss(.05,.5,np.abs(l))
def surface(q0,q1):
    def f(u,v):h,l=coupe(v);q=q0+(q1-q0)*u;return place(q,*bosse(q,h,l))
    return f
def p_coq(q0,q1):
    def f(u,v,P,n):
        P=P/K;h,l=coupe(v);q=q0+(q1-q0)*u;A_,B_,x=cotes(q,h);_,tu=relief(q,h,l);N1,N2,N3=fbm(P*1.6,4,3),fbm(P*7,3,8),fbm(P*26,2,9);p=phase(q)-flexion(h)*np.where(q<0,1.,.62)
        c=mel(np.broadcast_to(MIEL,(len(u),3)),CREME,ss(.42,.68,N1)*.55+.04);fl=p/2.+.50*(fbm(P*A(1.1,1.1,1.1)+3,4,23)-.5)+.16*(N2-.5);w=.5+.5*np.cos(2*np.pi*fl);m=ss(.50,.70,w+.14*h)*ss(.24,.44,fbm(P*1.9+9,4,16)+.10)      # flammes brunes qui suivent les côtes
        c=mel(c,ROUX,m*.85);c=mel(c,BRUN,m*ss(.45,.70,N2+.18*h)*.72);b=A_*ss(.42,-.05,h)+B_*ss(-.12,.40,h);c=mel(c,CREME,ss(.55,1.,b)*.26);c=mel(c,BRUN,ss(.40,.0,b)*.30*ss(-1.,-.6,h));c=mel(c,CREME*1.08,ss(.25,.75,tu)*.85)
        st=np.sin(p*2*np.pi*21+1.2*(fbm(P*2.4,2,4)-.5));c=mel(c,CREME,ss(.3,1.,st)*.05);c=mel(c,BRUN,ss(.3,1.,-st)*.07);c=mel(c,NUIT,ss(-.86,-1.,h)*.35);c=mel(c,CREME*1.05,ss(.985,.997,q)*.6)
        return c*(.68+.64*N2)[:,None]*(.88+.24*N3)[:,None],(.0024*st*ss(-4,-1,q)+.007*(N2-.5)+.004*(N3-.5))*K
    return f
for q0,q1,nu,nv,d in((.66,1.,54,56,1.25),(.33,.66,54,56,1.2),(0,.33,54,56,1.2),(-.25,0,50,50,1.15),(-.5,-.25,48,46,1.1),(-.75,-.5,36,40,1.),(-1.,-.75,30,30,.8),(-2.,-1.,60,16,.6),(-4.,-2.,60,10,.5)):
    qm=(q0+q1)/2;ox,oz,ix,iz,w=[float(e) for e in lit_(qm)];m=np.hypot(ox-ix,oz-iz);L=np.linalg.norm(np.diff(place(np.linspace(q0,q1,40),np.full(40,.6),np.zeros(40)),axis=0),axis=1).sum()
    a.piece(Nappe(surface(q0,q1),L,2.7*(m/2+w)*1.25*K,(.5,.5,(ox-ix,0,oz-iz))),nu,nv,'coquille',p_coq(q0,q1),dens=d)
a.piece(boule((CX*K,0,CZ*K),(0,1,0),.03*K),6,8,'coquille',lambda u,v,P,n:(np.broadcast_to(BRUN,(len(u),3))*1.,0*u),dens=.4)
# lèvre, puis intérieur nacré de la loge
UU=(0,.03,.06,.09,1)
def dedans(u,v):h,l=coupe(v);q=np.interp(u,UU,(1.,1.004,1.004,1.,.30));k=np.interp(u,UU,(1.,.985,.955,.90,.86));w=ss(.30,.09,u);b=bosse(np.minimum(q,1.),h,l);return place(np.minimum(q,1.),h+(b[0]-h)*w,l+(b[1]-l)*w,k)+np.outer(np.maximum(q-1,0),F_)*6*K
def p_ded(u,v,P,n):P=P/K;N=fbm(P*5,3,14);c=mel(np.broadcast_to(CREME*1.15,(len(u),3)),A(.55,.36,.42),ss(.3,.7,N)*.6);return mel(c,NUIT,ss(.10,.36,u)*.96)*(.8+.4*N)[:,None],0*u
centre=lambda t:place(np.array([1+3*t]),np.array([0.]),np.array([0.]))[0]/K
F_=centre(0)-centre(-.01);F_/=np.linalg.norm(F_);ox,oz,ix,iz,w=[float(e) for e in lit_(1.)];H_=A(ix-ox,0,iz-oz);H_-=F_*(H_@F_);H_/=np.linalg.norm(H_);MO=np.stack([F_,np.cross(H_,F_),H_])
ox,oz,ix,iz,w=[float(e) for e in lit_(.65)];a.piece(Nappe(dedans,.30,.42,(.5,.5,(ix-ox,0,iz-oz))),np.r_[0,.03,.06,.09,np.linspace(.14,1,13)],44,'coquille',p_ded,dens=.8)
corps(a,centre(-.010),MO,.425,K,centre,(A(.300,.120,.060),A(.660,.500,.360),A(.070,.030,.040),A(.470,.260,.090),NUIT),graine=14,bras=1.02)
fabrique(a,OUT,TX,rough=.36,tn=1024,ech=1/K)
