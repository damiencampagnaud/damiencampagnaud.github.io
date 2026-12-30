# Pentacrinites fossilis, lys de mer suspendu tête en bas sous un bois flotté : tige à section pentagonale, longs cirres serrés, petite coupe, cinq bras divisés en deux, rameaux du côté intérieur, pinnules en peigne.
# D'après les fossiles de Lyme Regis (Commons : Pentacrinus_briareus_Lias_Lyme_Regis, Pentacrinites_crinoid_fossil_arms) et la description de Wikipédia (tige, cirres, plus de 50 branches).
# Mètres, z vers le haut, 0 = attache au bois. Longueur de la tige, port des bras, nombre exact de cirres et couleurs : supposés.
import sys,os
OUTILS,OUT,TX=sys.argv[-3],sys.argv[-2],int(sys.argv[-1]);sys.path[:0]=[os.path.dirname(os.path.abspath(__file__)),OUTILS]
from pieces import *
a=Animal('pentacrinites');H=np.random.default_rng(5);ZC=-.335
ROSE,CREME,BRUN,OCRE,NUIT=A(.44,.095,.045),A(.72,.46,.27),A(.16,.055,.035),A(.52,.30,.13),A(.05,.018,.014)
axe=lambda z:np.stack([.030*np.sin(-z*7.5)+0*z,.016*np.sin(-z*11),z],-1)
R5=lambda th:1+.13*np.cos(5*th)                                                # section en étoile à cinq branches
def p_tige(L,pas):
    def f(u,v,P,n):                                                          # pile d'articles : un joint sombre tous les « pas », un article plus large de temps en temps
        s=u*L/pas;f_=s%1;jo=np.maximum(ss(.80,.98,f_),ss(.20,.02,f_));N1,N2=fbm(P*60,3,3),fbm(P*260,3,8);c=mel(np.broadcast_to(ROSE,(len(u),3)),CREME,ss(.3,.7,N1)*.65);c=mel(c,OCRE,ss(.5,.8,N2)*.35);c=mel(c,BRUN,jo*.70);return c*(.65+.7*N2)[:,None],.0004*(1-jo)
    return f
Z=np.linspace(.004,ZC,16);T_=Tube([(*axe(z),r,r) for z,r in zip(Z,np.linspace(.0050,.0078,16))],large=(1,0,0),prof=lambda u,th,C:R5(th))
for i,(z0,z1) in enumerate(((0,-.11),(-.11,-.22),(-.22,ZC))):a.os('tige%d'%(i+1),axe(np.array(z0)),axe(np.array(z1)),'tige%d'%i if i else '')
wt=chaine([0,.11,.22,-ZC],['tige1','tige2','tige3']);a.piece(T_,44,15,lambda u,P:wt(-P[:,2]),p_tige(.335,.0042),dens=1.)
# coupe : très petite
a.os('coupe',axe(np.array(ZC)),axe(np.array(ZC-.03)),'tige3');C0=axe(np.array(ZC))
a.piece(Tube([(*(C0+A(0,0,-z)),r,r) for z,r in((-.004,.0070),(.002,.0110),(.008,.0155),(.014,.0160),(.019,.0110),(.021,0))],large=(1,0,0),prof=lambda u,th,C:1+.10*np.cos(5*th)),14,20,'coupe',p_tige(.03,.006),dens=1.3)
# cirres : longs, sans branche, plus longs loin de la coupe
iles=[]
for i in range(130):
    t=i/129;z=-.012-.300*t+H.uniform(-.002,.002);l=(.105-.055*t)*H.uniform(.85,1.12);az=i*2.4+H.uniform(-.2,.2);u_=A(math.cos(az),math.sin(az),0);w=A(-u_[1],u_[0],0);el=H.uniform(.05,.55);n=8;P=[axe(np.array(z))+u_*.005];g=H.uniform(-.35,.35);tm=H.uniform(1.0,1.9)
    for k in range(n):q=k/(n-1);e=el-tm*q;P.append(P[-1]+l/n*(u_*math.cos(e)*math.cos(g*q)+w*math.sin(g*q)+A(0,0,1)*math.sin(e)))
    j=a.piece(Tube([(*p,.0019*(1-.62*k/n),.0016*(1-.62*k/n)) for k,p in enumerate(P)],large=tuple(w)),7,4,(lambda u,P_,z=z:{b:np.full(len(u),float(x[0])) for b,x in wt(np.array([-z])).items()}),p_tige(l,.0028),dens=.8,ile=iles[i%4] if len(iles)>=4 else None)
    if len(iles)<4:iles.append(j)
# ---- bras : cinq rayons, chacun divisé en deux ; rameaux du côté du bras jumeau ; pinnules : rubans découpés en peigne
NN=60;S_=np.linspace(0,1,NN+1)
def ligne(o,d0,l,th,az):                                                     # th(s) : ouverture par rapport à l'axe (0 = vers le bas) ; az(s) : direction autour de l'axe
    t,b=th(S_),az(S_);D=np.stack([np.sin(t)*np.cos(b),np.sin(t)*np.sin(b),-np.cos(t)],1);return o+np.vstack([[0,0,0],np.cumsum((D[1:]+D[:-1])/2,axis=0)])*l/NN
class Peigne:                                                                # ruban : u le long du bras, v de l'arête vers les pointes ; les pinnules partent en biais vers l'avant et se creusent vers l'axe
    def __init__(s,C,l,g,larg):
        s.C=C;s.L=l;s.per=larg;s.la=larg;T=np.gradient(C,axis=0);T/=np.linalg.norm(T,axis=1,keepdims=True);r=C-C0;r[:,2]=0;r/=np.linalg.norm(r,axis=1,keepdims=True)+1e-9;s.T=T;W=np.cross(T,r);s.W=g*W/(np.linalg.norm(W,axis=1,keepdims=True)+1e-9);s.N=-(r-T*(r*T).sum(1)[:,None])
    def __call__(s,u,v):
        i=lambda M:np.stack([np.interp(u,S_,M[:,k]) for k in range(3)],1);v=np.asarray(v,float);b=s.la*(ss(-.02,.10,u)*.6+.4)*(1-.35*u-.60*u**5);return i(s.C)+i(s.W)*(b*v*.86)[:,None]+i(s.N)*(b*(.10*v+.55*v*v))[:,None]+i(s.T)*(b*v*.55)[:,None]
    def normale(s,u,v,e=3e-3):u=np.clip(u,e,1-e);v=np.clip(v,e,1-e);n=np.cross(s(u+e,v)-s(u-e,v),s(u,v+e)-s(u,v-e));return n/(np.linalg.norm(n,axis=1,keepdims=True)+1e-15)
def p_peigne(l,pas=.0027):
    def f(u,v,P,n):
        s=u*l/pas-.6*v*v;d=np.abs((s%1)-.5)*2;larg=.62-.30*v;op=np.where(d<larg,1.,0.);op=np.where(v<.05,1.,op);N1=fbm(P*70,3,4);c=mel(np.broadcast_to(CREME,(len(u),3)),ROSE,ss(.75,.0,v)*.55+.25*ss(.4,.7,N1));c=mel(c,OCRE,ss(.6,1.,v)*.35);art=np.abs(np.sin(v*38))**6;c=mel(c,BRUN,art*.30);return c*(.72+.5*N1)[:,None],.0002*(1-d),op
    return f
ib,ir,pb,pr=[],[],[],[]
def bras(nom,C,l,r0,poids,ile_t,ile_p,larg,nu):
    st=[(*C[k],r0*(1-.72*S_[k]),r0*.9*(1-.72*S_[k])) for k in range(0,NN+1,4)];j=a.piece(Tube(st),nu,6,poids,p_tige(l,.0026),dens=.9,ile=ile_t[len(a.p)%3] if len(ile_t)>=3 else None)
    if len(ile_t)<3:ile_t.append(j)
    for g in(1,-1):
        j=a.piece(Peigne(C,l,g,larg),nu,2,poids,p_peigne(l),dens=1.5,mat='poil',ile=ile_p[len(a.p)%2] if len(ile_p)>=2 else None)
        if len(ile_p)<2:ile_p.append(j)
for m in range(5):
    for c,sg in enumerate((1,-1)):
        k=2*m+c;a0=m*2*math.pi/5+.3;L=.235*H.uniform(.92,1.06);f1,f2=H.uniform(0,6.28,2);th=lambda s,f1=f1:1.18*np.exp(-3.2*s)+.40+.26*np.sin(s*3.6+f1)*s+.10*s*s;az=lambda s,sg=sg,f2=f2:a0+sg*(.50*ss(.03,.30,s)-.10*s)+.16*np.sin(s*5+f2)*s
        C=ligne(C0+A(math.cos(a0)*.010,math.sin(a0)*.010,-.012),0,L,th,az);n=['bras%d%s'%(k,x) for x in'abc'];iv=[0,20,40,60]
        for j in range(3):a.os(n[j],C[iv[j]],C[iv[j+1]],n[j-1] if j else 'coupe')
        w0=chaine([0,.33,.67,1],n)
        bras('b',C,L,.0052,(lambda u,P,w0=w0:w0(u)),ib,pb,.021,22)
        for j in range(6):                                                   # rameaux
            s0=.16+.115*j;i0=int(s0*NN);l=.150*(1-.62*s0)*H.uniform(.88,1.1);f3=H.uniform(0,6.28);Cr=ligne(C[i0],0,l,lambda s,s0=s0,f3=f3:th(np.minimum(1,s0+s*l/L))*(1-.25*np.sin(3.1*s))+.10*np.sin(s*5+f3)*s,lambda s,s0=s0,f3=f3:az(np.minimum(1,s0+s*l/L))-sg*(.95*np.sin(np.minimum(1,s*2.2)*1.57)*np.exp(-1.6*s)+.10)+.18*np.sin(s*4+f3)*s)
            bras('r',Cr,l,.0030,(lambda u,P,s0=s0,l=l,L=L,w0=w0:w0(np.minimum(1,s0+u*l/L*.8))),ir,pr,.016,11)
fabrique(a,OUT,TX,rough=.62,pas=.02,ao=.8)
