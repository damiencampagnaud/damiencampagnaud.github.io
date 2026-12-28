# Éponge ramifiée du fond marin du Cambrien, d'après Vauxia (schistes de Burgess, carrière Walcott) : fossile « VauxiaBurgess » (Commons) et panneau de reconstitution « Hazelia », où Vauxia est au premier plan (James St. John, Commons).
# Attestés : branches en tubes qui se divisent, réseau de fibres en mailles. Supposés : ouverture au bout des tubes, port en buisson, couleur (le jeu la teinte).
import sys
OUTILS,OUT,H=sys.argv[-3],sys.argv[-2],float(sys.argv[-1]);sys.path.insert(0,OUTILS)
from sculpte import *
B=(.86,.62,.30);s=S(-.56,.56,.56,-.05,1.06,H);r=np.random.default_rng(11);T_=[]
def br(p,d,L,r0,k):                                               # une branche : part vers l'extérieur puis se redresse, et se divise
    e=p.copy();P=[(*e,r0)];n=4;v=d.copy()
    for i in range(n):v=v+A(*r.normal(0,.05,2),.20);v/=np.linalg.norm(v);e=e+v*L/n;P.append((*e,r0*(1+.02*i)))
    s.chain(P,B,.014,4);T_.append(np.array(P)[:,:3])
    if k and e[2]<.82:
        a0=r.uniform(0,2*np.pi);w=np.cross(v,A(math.cos(a0),math.sin(a0),0));w/=np.linalg.norm(w)
        for a in(-1,1):u=v+w*a*r.uniform(.45,.80);u/=np.linalg.norm(u);br(e,u,L*r.uniform(.80,1.05),r0*.90,k-1)
    else:s.ell(tuple(e+v*r0*.2),(r0*1.13,)*3,B,.012);f.append((e,v,r0))
f=[]
for i in range(4):a=i*2.1+.3;br(A(math.cos(a)*.03,math.sin(a)*.03,-.02),A(math.cos(a)*.95,math.sin(a)*.95,.70)/1.3 if i else A(.05,.02,1.),.23+.03*(i%3),.0245,3)
for e,v,r0 in f:s.chain([(*(e-v*r0*.9),r0*.40),(*(e+v*r0*.6),r0*.58),(*(e+v*r0*1.8),r0*.72)],(.16,.085,.05),.008,3,cut=True)      # bout ouvert
s.ell((0,0,-.02),(.10,.10,.045),B,.05);s.os('base',(0,0,0),(0,0,.9),'',.3)
AX=np.concatenate([np.linspace(a,b,6)[:-1] for t in T_ for a,b in zip(t[:-1],t[1:])]);DI=np.concatenate([np.repeat((b-a)[None]/np.linalg.norm(b-a),5,0) for t in T_ for a,b in zip(t[:-1],t[1:])])
def peau(p,n,c):                                                  # mailles : fibres en long et en travers, le long de chaque tube
    j=np.concatenate([((q[:,None]-AX[None])**2).sum(2).argmin(1) for q in np.array_split(p,max(1,len(p)//20000))]);d=DI[j];w=p-AX[j];h=(AX[j]*d).sum(1)+(w*d).sum(1);u=np.cross(d,A(0,1,.01));u/=np.linalg.norm(u,axis=1,keepdims=True);v=np.cross(d,u);an=np.arctan2((w*v).sum(1),(w*u).sum(1))
    q=fbm(p*14,3);k=lambda x:np.abs(np.modf(np.abs(x))[0]-.5)*2;m=np.maximum(k(an*7/np.pi+.35*(q-.5)),k(h/.0165+.5*(q-.5))*.96);fi=ss(.45,.86,m);g=fbm(p*5,3,9);bas=ss(-.02,.35,p[:,2]);cr=ss(.25,.05,c[:,0]*0+np.clip(c[:,2]/.42,0,1))
    col=c*((.42+.66*fi)*(.72+.52*g)*(.58+.42*bas))[:,None];return mel(col,(.09,.05,.03),cr*.5),.0030*fi*(1-cr)-.0015+.006*(g-.5)
finit(s,'eponge',peau,6000,1024,.85,OUT)
