# Cyrtodonta carberryi : plus grand diamètre 4,2 cm (l'article dit 42 mm de long), 1,8 cm d'épaisseur. Contour relevé point par point sur la valve droite de la figure 11G1, épaisseur et avant tronqué sur la vue de dessus 11G2 (Jakobsen et al. 2016, Acta Palaeontologica Polonica 61) :
# forme oblique, bord du dos et bord avant droits, ventre arrondi, crochet tourné vers l'avant (+x), lignes de croissance parallèles au bord.
# Supposés : couleurs, place exacte du crochet (le fossile est un moule interne), bord du manteau visible entre les valves.
import sys,os
OUTILS,OUT,TX=sys.argv[-3],sys.argv[-2],int(sys.argv[-1]);sys.path[:0]=[os.path.dirname(os.path.abspath(__file__)),OUTILS]
from pieces import *
K=1/4;a=Animal('cyrtodonta')
CREME,SABLE,ROUX,BRUN,NUIT,CRAIE,ROSE=A(.62,.50,.33),A(.44,.29,.145),A(.27,.115,.045),A(.105,.050,.024),A(.030,.018,.012),A(.76,.71,.60),A(.90,.52,.36)
PX=[(125,490),(150,415),(220,335),(300,240),(370,170),(430,118),(490,84),(560,74),(640,78),(740,87),(850,98),(960,112),(1040,132),(1092,160),(1107,205),(1085,255),(1040,335),(1000,415),(955,492),(870,595),(760,665),(650,718),(540,750),(440,761),(350,745),(270,712),(190,655),(140,580)]      # pixels de la figure agrandie
Q=np.array([((x-616)/247,(761-y)/247) for x,y in PX],float);M=cat(np.vstack([Q[-3:],Q,Q[:4]]),16).astype(float)[48:-48];M=M[:-1];_s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(np.vstack([M,M[:1]]),axis=0),axis=1))];TOUR=_s[-1];_s/=TOUR
bord=lambda v:np.stack([np.interp(v%1,_s,np.r_[M[:,i],M[0,i]]) for i in(0,1)],-1)
U0=np.array([1.0,2.575]);_w=(0,.05,.12,.21,.33,.45,.58,.70,.81,.90,.96,1);_h=cat([(w,h) for w,h in zip(_w,(.36,.49,.62,.75,.845,.885,.82,.665,.465,.27,.125,0))],12);haut=lambda w:np.interp(w,_h[:,0],_h[:,1])
def anneau(w,v,ec=1.,dz=0.):                                                 # bord de la coquille à l'âge w (0 au crochet, 1 adulte) ; bords toujours emboîtés, sinon la surface se replie au crochet
    m=bord(v);e=1-w;c=U0[None]+np.stack([.14*e**2.0,.055*e+dz],1);return c+(m-U0)*(w*ec)[:,None]
UL=.80
_d=M-U0;_k=ss(.30,-.50,_d[:,1]/np.hypot(*_d.T));_k=np.convolve(np.r_[_k[-30:],_k,_k[:30]],np.ones(61)/61,'valid')      # 1 vers le ventre, 0 vers la charnière
def ep(w,v):m=np.interp(v%1,_s,np.r_[_k,_k[0]]);return haut(w)*m+.36*(1-w**1.3)*(1-m)      # épaisseur : la crête descend du crochet vers le ventre, le dos redescend vers la charnière
def valve(u,v):
    w=np.where(u<UL,(u/UL)**.85,1-.30*(u-UL)/(1-UL));p=anneau(w,v);y=ep(w,v);d=u>UL;y=np.where(d,np.maximum(y-.075*ss(0,.12,1-w),0),y);return np.stack([p[:,0],y,p[:,1]],1)*K
_c=np.abs(np.diff(np.unwrap(np.arctan2(*np.diff(np.vstack([M,M[:2]]),axis=0).T[::-1]))));_c=np.convolve(np.r_[_c[-9:],_c,_c[:9]],np.ones(19)/19,'valid');_c=np.cumsum(np.diff(_s)*TOUR/7+_c*.9);VV=np.interp(np.linspace(0,1,81),np.r_[0,_c/_c[-1]],_s)      # tranches plus serrées dans les virages du bord
HALTES=np.array([.30,.42,.53,.615,.70,.765,.83,.875,.92,.955,.985])
def p_valve(u,v,P,n):
    w=np.where(u<UL,(u/UL)**.85,1.);P=P/K;N1,N2,N3=fbm(P*1.3,4,2),fbm(P*5,3,5),fbm(P*17,2,6);g=w+.010*(N2-.5);d=u>UL*1.004
    r=np.zeros(len(u));b=r.copy()
    for i,h in enumerate(HALTES):e=g-h;f=.55+.45*math.sin(i*2.7)**2;r+=f*(ss(-.030,-.002,e)*ss(.012,.0,e));b=np.maximum(b,f*ss(-.004,.003,e)*ss(.020,.006,e))      # bourrelet, puis sillon d'arrêt
    q=g*70+.8*np.sin(g*21);l=.5+.5*np.sin(2*np.pi*q);am=.45+.55*ss(.35,.65,fbm(P*A(2,2,2),3,9))
    ba=.5+.5*np.sin(g*31+3.2*(N1-.5)+1.2);c=mel(np.broadcast_to(SABLE,(len(u),3)),CREME,ss(.10,1.0,ba+.9*(N2-.5)+.7*(N1-.5))*.85);c=mel(c,ROUX,ss(.55,1.05,.5+.5*np.sin(g*17+2.4+5*(N1-.5)))*.42);c=mel(c,BRUN,ss(.78,.97,w)*ss(.44,.62,N1+.30*(N2-.5)+.25*(w-.85))*.55)
    c=mel(c,CRAIE,ss(.34,.04,w+.18*(N2-.5))*.80);c=mel(c,BRUN,b*.27);c=mel(c,CREME,r*.22);c=mel(c,BRUN,ss(.55,.0,l)*am*.12);c=mel(c,NUIT,ss(.64,.74,N3)*ss(.45,.65,N1)*.40);c=mel(c,BRUN*.8,ss(-.1,.9,1-(P[:,2]/1.1))*ss(.42,.62,N2)*.35)
    vi=ss(0,.12,(u-UL)/(1-UL));c=np.where(d[:,None],mel(np.broadcast_to(A(.80,.72,.64),c.shape),A(.55,.40,.33),vi),c)
    return c*(.78+.44*N3)[:,None],np.where(d,0,.026*r-.020*b+.0085*l*am*ss(.03,.2,w)+.006*(N3-.5)-.02*ss(.70,.80,N2)*ss(.5,.1,w))*K
a.os('sol',(-30*K,0,0),(-29*K,0,0));a.os('corps',(-1.2*K,0,1.2*K),(1.2*K,0,1.3*K),'sol');a.os('valve',(0,.0,2.70*K),(0,.8*K,1.4*K),'corps',sym=True)
a.piece(Nappe(valve,4.6*K,TOUR*.8*K,(.5,.75,(0,1,0))),np.r_[0,.02,.05,np.linspace(.09,.70,20),.725,.75,.77,.785,.795,.80,.806,.83,.88,.94,1],VV,'valve_G',p_valve,sym=True,dens=1.)
def manteau(u,v):                                                            # corps mou, en retrait, bord finement plissé
    s=np.where(u<.5,1,-1);w=1-np.abs(2*u-1);w=np.sin(w*np.pi/2);p=anneau(w,v,.962+.008*np.sin(v*2*np.pi*46)*ss(.8,1,w),-.05);return np.stack([p[:,0],s*np.maximum(ep(w,v)*.62,.030*(1-w)),p[:,1]],1)*K
def p_mant(u,v,P,n):w=1-np.abs(2*u-1);c=mel(np.broadcast_to(ROSE,(len(u),3)),BRUN,ss(.80,.97,w)*(.10+.30*(np.sin(v*2*np.pi*46)>.2)));return c*(.8+.4*fbm(P/K*7,3,3))[:,None],0*u
a.piece(Nappe(manteau,3.4*K,TOUR*.6*K,(.25,.75,(0,1,0))),np.r_[0,.1,.2,.3,.36,.41,.45,.48,.5,.52,.55,.59,.64,.7,.8,.9,1],92,'corps',p_mant,dens=.42)
li=[(*bord(np.array([t]))[0],) for t in np.interp(np.linspace(0,1,9),(0,1),(0,1))];xs=np.linspace(.50,-.42,9);top=M[M[:,1]>2.4];top=top[np.argsort(top[:,0])]
def p_lig(u,v,P,n):return mel(np.broadcast_to(BRUN*.8,(len(u),3)),NUIT,ss(.3,.9,np.abs((v*9)%1-.5)*2))*(.8+.4*fbm(P/K*9,2,4))[:,None],.006*K*np.sin(v*2*np.pi*9)
a.piece(Tube([(x*K,0,(np.interp(x,top[:,0],top[:,1])-.035)*K,r*K*.9,r*K) for x,r in zip(xs,(.0,.05,.075,.085,.085,.08,.07,.045,0))]),14,10,'corps',p_lig,dens=.8)
fabrique(a,OUT,TX,rough=.52,ao=.62,tn=1024 if TX>1024 else None,ech=1/K)
