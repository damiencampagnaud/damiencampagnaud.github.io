# Gogia spiralis debout, axe z, dimensions en centimètres : corps et tige 3,2 cm, bras de 4 à 5 cm (KUMIP 314064, université du Kansas).
# Proportions relevées sur Commons (Gogia_spiralis_Utah : tige, corps, bras ; Gogia_spiralis_Robison_1965_-_41_mm : grandes plaques du corps, grains de la tige, rubans torsadés).
# Cinq sillons partant de la bouche et divisés vers les bras (Wikipédia). Supposés : couleurs, nombre exact de bras (14), place des pores entre les plaques (trait général des éocrinoïdes).
import sys,os
OUTILS,OUT,TX=sys.argv[-3],sys.argv[-2],int(sys.argv[-1]);sys.path[:0]=[os.path.dirname(os.path.abspath(__file__)),OUTILS]
from pieces import *
K=1/8;a=Animal('gogia');H=np.random.default_rng(7)
creme,ocre,brun,nuit,rouille,chair=A(.62,.47,.27),A(.42,.24,.09),A(.17,.075,.035),A(.035,.014,.012),A(.36,.095,.040),A(.66,.42,.24)
axe=lambda z:np.stack([.10*np.sin(np.clip(z,0,3.2)*1.15)+.02,.05*np.sin(np.clip(z,0,3.2)*1.7),z],-1)
ST=cat([(-.22,.36),(-.08,.33),(.05,.27),(.25,.225),(.6,.215),(.95,.225),(1.25,.25),(1.45,.31),(1.75,.48),(2.1,.63),(2.45,.68),(2.75,.60),(2.95,.44),(3.04,.29),(3.08,.14),(3.085,0)],24);SS=np.r_[0,np.cumsum(np.linalg.norm(np.diff(ST,axis=0),axis=1))]
# ---- bras : cinq sillons, divisés en 14 bras ; azimuts proches de BRAS dans milieux3d.js
BR=[(9,.42,4.9),(58,.95,4.3),(72,.55,4.8),(87,.80,4.5),(131,.70,4.7),(146,.40,4.6),(162,.92,4.4)]
class Corps:
    L=SS[-1]*K;per=2*math.pi*.68*K
    def cm(s,u,v,e=0):
        z,r=[np.interp(u*SS[-1],SS,ST[:,i]) for i in(0,1)];t=2*np.pi*v;r=r*(1+.035*np.sin(2*t+z*1.3)+.02*np.sin(3*t-z*2));return axe(z)+np.stack([r*np.cos(t),r*np.sin(t),0*z],1)
    def normale(s,u,v,e=4e-3):
        u=np.clip(u,.004,.99);n=np.cross(s.cm(u+e,v)-s.cm(u-e,v),s.cm(u,v+e)-s.cm(u,v-e));n/=np.linalg.norm(n,axis=1,keepdims=True)+1e-15;return n*np.where((n*(s.cm(u,v)-axe(s.cm(u,v)[:,2])+A(0,0,1)*(u>.97)[:,None])).sum(1)<0,-1,1)[:,None]
    def __call__(s,u,v):P=s.cm(u,v);return (P+s.normale(u,v)*(.55*relief(P)[0])[:,None])*K
def bases(az):t=math.radians(az);return axe(np.array(2.99))+A(.33*math.cos(t),.33*math.sin(t),0)
def seg2(P,p,q):e=q-p;t=np.clip(((P-p)@e)/(e@e),0,1);return np.linalg.norm(P-p-t[:,None]*e,axis=1)
BOUCHE=axe(np.array(3.08))[:2];AMB=[]
for m_ in(0,72,144,-72,-144):
    t=math.radians(m_);q=BOUCHE+A(.17*math.cos(t),.17*math.sin(t));AMB.append((BOUCHE,q));AMB+=[(q,bases(s*b[0])[:2]) for b in BR for s in(1,-1) if abs(((s*b[0]-m_+180)%360)-180)<30]
pas=lambda z:.112+.25*ss(1.30,1.95,z)-.10*ss(2.72,3.02,z)                        # taille des plaques : petits grains sur la tige, grandes plaques sur le corps
def semis():                                                                 # plaques serrées et irrégulières, posées à la surface
    q=np.random.default_rng(3);u=q.uniform(0,1,9000);P=Corps().cm(u,q.uniform(0,1,9000));z=np.interp(u*SS[-1],SS,ST[:,0]);G=[]
    for p_,s in zip(P,pas(z)*q.uniform(.72,1.12,9000)):
        if all(np.linalg.norm(p_-g[:3])>.80*s for g in G):G.append((*p_,s,q.uniform()))
    return np.array(G)
def plaques(P):                                                              # distance au centre (en tailles), distance au bord, tirage, écart au centre
    r=[]
    for i in range(0,len(P),60000):Q=P[i:i+60000];D=(((Q[:,None]-GR[None,:,:3])**2).sum(2))**.5;o=np.argpartition(D,1,axis=1)[:,:2];d=np.take_along_axis(D,o,1);k=np.argmin(d,1);n=np.arange(len(Q));a=o[n,k];b=o[n,1-k];d1,d2=d[n,k],d[n,1-k];r.append(np.stack([d1/GR[a,3],(d2**2-d1**2)/(2*np.linalg.norm(GR[a,:3]-GR[b,:3],axis=1)),GR[a,4]],1))
    return np.concatenate(r).T
def relief(P):                                                               # en cm : grains sur la tige, grandes plaques irrégulières sur le corps, sillons au sommet
    z=P[:,2];tg=ss(1.52,1.28,z);d,c,t=plaques(P+.02*(np.stack([fbm(P*5,2,s) for s in(1,2,3)],1)-.5));tp=t;gr=ss(0,.030,c)*np.sqrt(np.clip(1-(d/.95)**2,0,1))
    pl=ss(.0,.034,c)*.55+.45*np.sqrt(np.clip(c/.17,0,1));so=ss(2.95,3.03,z);am=np.full(len(P),9.)
    m=z>2.7
    if m.any():am[m]=np.min([seg2(P[m][:,:2],p,q) for p,q in AMB],0)
    bo=ss(.085,.045,np.linalg.norm(P[:,:2]-BOUCHE,axis=1))*(z>2.9);si=ss(.050,.018,am)*ss(2.80,2.92,z)
    return tg*(.075*gr-.03)+(1-tg)*(.045*pl-.02)*(1-.6*so)-.030*si-.05*bo,gr,t,c,tp,tg,si,bo,am
def p_corps(u,v,P,n):
    P=Corps().cm(u,v);z=P[:,2];r,gr,t,c,tp,tg,si,bo,am=relief(P);N1,N2,N3=fbm(P*1.6,4,3),fbm(P*7,3,8),fbm(P*30,2,9)
    k=mel(np.broadcast_to(creme,(len(P),3)),ocre,ss(.35,.65,N1)*.55);k=mel(k,ocre,(ss(.45,1.,tp)*.75)*(1-tg));k=mel(k,rouille,ss(.12,.30,tp)*ss(.32,.20,tp)*(1-tg)*.35);k=mel(k,brun,tg*(.35+.35*ss(.4,1.,t)+.4*(1-gr)))
    st=np.abs(np.sin(c*95+2*N2));k=mel(k,ocre,(1-tg)*st*ss(.03,.06,c)*.30);k=mel(k,rouille,ss(2.35,2.95,z)*.45);bord=ss(.034,.006,c)*(1-tg);k=mel(k,brun,bord*.85)                                 # sutures sombres
    d,_=centres(P*11,21,.7);po=ss(.34,.20,d)*ss(.045,.02,c)*(1-tg)*ss(2.98,2.85,z)*ss(1.55,1.8,z);k=mel(k,nuit,po*.95)       # pores le long des sutures
    k=mel(k,nuit,tg*ss(.013,.002,c)*.75);k=mel(k,chair,ss(.075,.045,am)*ss(2.80,2.92,z)*.7);k=mel(k,nuit,np.maximum(si*.55,bo));k=mel(k,A(.12,.12,.07),ss(.35,-.05,z)*.5*(.5+N2))
    return k*(.62+.76*N2)[:,None]*(.80+.40*N3)[:,None],(r-.045*po-.0045*(1-tg)*st+.012*(N3-.5)+.010*(N2-.5))*K
GR=semis();print('plaques',len(GR));a.os('base',axe(np.array(-.2))*K,axe(np.array(1.4))*K);a.os('coupe',axe(np.array(1.4))*K,axe(np.array(3.05))*K,'base')
def w_corps(u,P):k=ss(1.0,1.8,P[:,2]/K);return {'base':1-k,'coupe':k}
a.piece(Corps(),60,34,w_corps,p_corps,dens=.62)
PAS=.43                                                                      # longueur d'un tour de ruban, relevée sur le fossile d'Utah
class Ruban:                                                                 # ruban aplati, torsadé sur lui-même et à peine décalé de son axe
    def __init__(s,az,ec,l,k):
        s.l=l;s.t0=H.uniform(0,6.28);t=math.radians(az);u,w=A(math.cos(t),math.sin(t),0),A(-math.sin(t),math.cos(t),0);n=240;S_=np.linspace(0,1,n+1);f1,f2,f3=H.uniform(0,6.28,3);g=H.uniform(-.25,.45)
        e=ec*(.50+.85*S_-.45*S_**2)+.10*np.sin(S_*7+f1)*S_+g*S_**3;b=.16*np.sin(S_*4.2+f2)*S_+.10*np.sin(S_*9+f3)*S_;D=np.outer(np.sin(e)*np.cos(b),u)+np.outer(np.sin(b),w)+np.outer(np.cos(e)*np.cos(b),A(0,0,1));s.S=S_
        s.C=bases(az)-A(0,0,.05)+np.vstack([[0,0,0],np.cumsum((D[1:]+D[:-1])/2,axis=0)])*l/n;s.D=D;X=np.cross(D,w);s.X=X/np.linalg.norm(X,axis=1,keepdims=True);s.Y=np.cross(s.D,s.X);s.L=l*K;s.per=.30*K
    def cadre(s,u):
        i=lambda M:np.stack([np.interp(u,s.S,M[:,j]) for j in range(3)],1);x,y=i(s.X),i(s.Y);an=s.t0+2*np.pi*s.l*u/PAS;c,q=np.cos(an)[:,None],np.sin(an)[:,None];return i(s.C),x*c+y*q,y*c-x*q
    def __call__(s,u,v):
        c,x,y=s.cadre(u);k=(1-.62*u**1.3)*ss(1.004,.965,u);t=2*np.pi*v;c=c+x*(.024*ss(0,.12,u)*(1-.3*u))[:,None];return (c+x*(.025*k*np.cos(t))[:,None]+y*(.060*k*np.sin(t))[:,None])*K
    def normale(s,u,v,e=6e-4):
        u=np.clip(u,.002,.985);n=np.cross(s(u+e,v)-s(u-e,v),s(u,v+.01)-s(u,v-.01));n/=np.linalg.norm(n,axis=1,keepdims=True)+1e-18;c=s(u,v)-(s(u,v)+s(u,v+.5))/2;return n*np.where((n*c).sum(1)<0,-1,1)[:,None]
def p_ruban(l):
    def f(u,v,P,n):                                                          # deux rangées de petites plaques alternées ; sillon clair sur une face
        P=P/K;N1,N2=fbm(P*2,3,30),fbm(P*16,3,31);s=u*l/.075;h=np.abs(((v+.0)%1)-.5)*2;d=(np.floor(v*2)%2)*.5;f=(s+d)%1;jo=np.maximum(ss(.86,.97,f),ss(.12,.02,f));face=ss(.70,.88,h);mi=ss(.10,.02,np.abs(((v*2)%1)-.0))+ss(.10,.02,1-((v*2)%1))
        c=mel(np.broadcast_to(rouille,(len(u),3)),ocre,ss(.35,.65,N1)*.6);c=mel(c,creme,ss(.35,1.,u)*.35);c=mel(c,chair,face*.75);c=mel(c,brun,jo*.50);c=mel(c,brun,np.clip(mi,0,1)*.35);return c*(.65+.7*N2)[:,None],(-.006*jo-.006*np.clip(mi,0,1)+.004*N2)*K
    return f
iles=[]
for g,sg in(('_G',1),('_D',-1)):
    for i,(az,ec,l) in enumerate(BR):
        r=Ruban(sg*(az+H.uniform(-3,3)),ec+H.uniform(-.09,.09),l+H.uniform(-.25,.25),i);n=['bras%d%s%s'%(i,c,g) for c in'abc'];q=[tuple(np.array([np.interp(t,r.S,r.C[:,j]) for j in range(3)])*K) for t in(0,.33,.67,1)]
        for j in range(3):a.os(n[j],q[j],q[j+1],n[j-1] if j else 'coupe')
        po=lambda u,P,n=n:{'coupe':1-ss(.0,.03,u),n[0]:ss(.0,.03,u)*(1-ss(.25,.41,u)),n[1]:ss(.25,.41,u)*(1-ss(.59,.75,u)),n[2]:ss(.59,.75,u)}
        j=a.piece(r,np.r_[np.linspace(0,.97,int(l/PAS*6)),.985,1],5,po,p_ruban(l),dens=.9,ile=iles[len(a.p)%5] if len(iles)>=5 else None)
        if len(iles)<5:iles.append(j)
fabrique(a,OUT,TX,rough=.62,ech=1/K)
