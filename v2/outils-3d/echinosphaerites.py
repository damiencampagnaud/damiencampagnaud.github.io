# Echinosphaerites aurantium, corps de 3,2 cm (Orviku 1927 : 16 à 46 mm). Boule presque lisse faite de plaques affleurantes, attache courte dessous, bouche en haut sur un petit col, pyramide de l'anus à côté :
# relevés sur les photos de Commons (Echinosphaerites_(1), n° 171030, 171052 du musée d'Estonie). Petits bras fourchus, à deux rangées de plaques (Wikipédia). Supposés : couleurs, nombre et longueur des bras.
import sys,os
OUTILS,OUT,TX=sys.argv[-3],sys.argv[-2],int(sys.argv[-1]);sys.path[:0]=[os.path.dirname(os.path.abspath(__file__)),OUTILS]
from pieces import *
K=1/5;a=Animal('echinosphaerites');H=np.random.default_rng(4);ZC=1.72
MIEL,OCRE,ROUX,BRUN,NUIT,CREME=A(.54,.36,.17),A(.40,.21,.075),A(.33,.105,.045),A(.13,.055,.028),A(.030,.014,.011),A(.72,.58,.38)
ST=[(-.10,0),(-.09,.20),(0,.30),(.10,.34),(.20,.46),(.36,.80),(.62,1.16),(1.0,1.44),(1.4,1.585),(1.75,1.62),(2.1,1.58),(2.5,1.42),(2.82,1.16),(3.05,.88),(3.20,.60),(3.28,.40),(3.36,.30),(3.46,.25),(3.53,.21),(3.55,.13),(3.552,0)]
T=lambda st,**k:Tube([tuple(c*K for c in q) for q in st],**k);corps=T([(0,0,z,r,r*.985) for z,r in ST],prof=lambda u,th,C:1+.012*np.sin(2*th+1)+.008*np.sin(3*th))
def semis(pas=.315):                                                         # centres des plaques, espacés sur la surface
    q=np.random.default_rng(8);u=q.uniform(0,1,14000);P=corps(u,q.uniform(0,1,14000))/K;G=np.zeros((0,4))
    for p in P:
        s=pas*(1-.45*ss(2.95,3.35,p[2])-.35*ss(.5,.1,p[2]))*q.uniform(.74,1.08)
        if not len(G) or (np.linalg.norm(G[:,:3]-p,axis=1)>s).all():G=np.vstack([G,[*p,q.uniform()]])
    return G
GR=semis();print('plaques',len(GR))
def plaques(P,n):                                                            # distance au joint, position le long du joint, tirage, distance au centre
    r=[]
    for i in range(0,len(P),50000):
        Q=P[i:i+50000];D=np.linalg.norm(Q[:,None]-GR[None,:,:3],axis=2);p=np.argpartition(D,2,axis=1)[:,:3];p=np.take_along_axis(p,np.argsort(np.take_along_axis(D,p,1),axis=1),1);k=np.arange(len(Q));A_,B=GR[p[:,0],:3],GR[p[:,1],:3];L=np.linalg.norm(B-A_,axis=1);e=(B-A_)/L[:,None];m=(A_+B)/2;w=np.cross(n[i:i+50000],e);w/=np.linalg.norm(w,axis=1,keepdims=True)+1e-9
        r.append(np.stack([((m-Q)*e).sum(1),((Q-m)*w).sum(1),GR[p[:,0],3],D[k,p[:,0]],(D[k,p[:,2]]**2-D[k,p[:,0]]**2)/(2*np.linalg.norm(GR[p[:,2],:3]-A_,axis=1))],1))
    return np.concatenate(r).T
def pose_(az,el):az,el=math.radians(az),math.radians(el);d=A(math.cos(el)*math.cos(az),math.cos(el)*math.sin(az),math.sin(el));return d
AN,GO=pose_(48,56),pose_(20,69)                                              # anus et petit pore, près de la bouche
def rosette(P,d,r,nb):                                                       # petite pyramide de plaques triangulaires : angle, rayon
    q=(P-A(0,0,ZC));q=q/np.linalg.norm(q,axis=1,keepdims=True)*1.6;c=d*1.6;e=np.cross(d,A(0,0,1));e/=np.linalg.norm(e);f=np.cross(d,e);x,y=(q-c)@e,(q-c)@f;ro=np.hypot(x,y)/r;ro=np.where((q@d)>0,ro,9);an=(np.arctan2(y,x)/(2*np.pi)*nb)%1;return ro,np.abs(an-.5)*2
def p_corps(u,v,P,n):
    P=P/K;z=P[:,2];N1,N2,N3=fbm(P*.9,4,3),fbm(P*4,3,8),fbm(P*17,2,9);c0,s,t,d1,c2=plaques(P+.012*(np.stack([fbm(P*6,2,k) for k in(1,2,3)],1)-.5),n)
    jo=ss(.011,.002,np.minimum(c0,c2));rh=ss(.02,-.03,c0*1.05+np.abs(s)*.75-.115);st=np.sin(s*2*np.pi/.030)*rh*ss(.004,.03,c0)*(.35+.9*N2)                       # losanges de fins canaux, à cheval sur les joints
    ra,qa=rosette(P,AN,.20,6);rg,qg=rosette(P,GO,.065,3);an=ss(1.06,.98,ra);go=ss(1.1,.95,rg);col=ss(3.22,3.40,z)
    k=mel(np.broadcast_to(MIEL,(len(u),3)),OCRE,ss(.35,.68,N1)*.75);k=mel(k,ROUX,ss(.50,.72,fbm(P*1.5+9,4,5))*.65);k=mel(k,CREME,ss(.55,1.,t)*.34);k=mel(k,ROUX,ss(.35,.0,t)*.50);k=mel(k,CREME,rh*.10+ss(.2,.8,st)*.16);k=mel(k,BRUN,ss(-.2,-.8,st)*.26);k=mel(k,BRUN,jo*(.35+.5*N1))
    k=mel(k,ROUX,col*.45);bou=ss(.13,.05,np.hypot(P[:,0],P[:,1]))*(z>3.45);k=mel(k,NUIT,bou);k=mel(k,OCRE*1.15,an*.55);k=mel(k,NUIT,an*np.maximum(ss(.80,.95,qa),ss(.12,.05,ra))*.45);k=mel(k,NUIT,ss(.10,.02,np.abs(ra-1.03))*.35);k=mel(k,NUIT,go*np.maximum(ss(.6,.9,qg),ss(.35,.1,rg))*.75)
    k=mel(k,A(.20,.19,.10),ss(.95,.1,z)*.55*(.35+N2));k=mel(k,BRUN,ss(.50,.70,fbm(P*2.6+4,4,15))*.45);d9,t9=centres(P*13,6,.9);k=mel(k,NUIT,ss(.30,.18,d9)*(t9<.14)*.40)
    r=.010*ss(0,.10,np.minimum(c0,c2))-.007*jo+.0020*st+.004*(N2-.5)+.004*(N3-.5);r=r*(1-an)+an*(.075*(1-ra)-.014*ss(.75,.95,qa))-.012*ss(.12,.02,np.abs(ra-1.04))+go*.02*(1-rg)-.03*bou
    return k*(.62+.76*N2)[:,None]*(.86+.28*N3)[:,None],r*K
a.os('corps',(0,0,.1*K),(0,0,2.9*K));a.piece(corps,np.unique(np.r_[np.linspace(0,1,37),np.interp([3.28,3.36,3.46,3.53],[q[0] for q in ST],np.interp(np.array([q[0] for q in ST])*K,corps.D[:,2],corps.S)),.004,.994]),44,'corps',p_corps,dens=1.)
def p_bras(l):
    def f(u,v,P,n):                                                          # deux rangées de petites plaques alternées, sillon clair vers l'intérieur
        P=P/K;N2=fbm(P*9,3,31);q=u*l/.052;d=(np.floor(v*2)%2)*.5;g=(q+d)%1;jo=np.maximum(ss(.84,.97,g),ss(.13,.02,g));mi=np.maximum(ss(.10,.02,(v*2)%1),ss(.90,.98,(v*2)%1));c=mel(np.broadcast_to(MIEL,(len(u),3)),ROUX,.35+.3*ss(.4,.7,N2));c=mel(c,CREME,ss(.4,1.,u)*.55);c=mel(c,BRUN,np.maximum(jo*.65,mi*.45));return c*(.66+.68*N2)[:,None],(-.006*jo-.005*mi+.003*N2)*K
    return f
def bras(Q,r0,r1,os_,l,ile=None,n=12):
    m=len(Q)-1;r=[r0+(r1-r0)*i/m for i in range(m+1)];S=[(*Q[0],r[0]*.8,r[0]*.8)]+[(*q,x,x*.85) for q,x in zip(Q[1:-1],r[1:-1])]+[(*(A(*Q[-1])*.93+A(*Q[-2])*.07),r1*.8,r1*.7),(*Q[-1],0,0)]
    return a.piece(T(S,large=(-Q[-1][1],Q[-1][0],.01)),n,6,os_,p_bras(l),sym=True,dens=1.1)
ile=None
for i,az in enumerate((60,175)):
    az=math.radians(az);u=A(math.cos(az),math.sin(az),0);w=A(-u[1],u[0],0);o=A(0,0,3.44)+u*.17;b=o+u*.24+A(0,0,.17)
    if i==1:o,b=o+A(0,.05,0),b+A(0,.06,0)
    j=bras([o,o+u*.10+A(0,0,.05),b-A(0,0,.04),b+A(0,0,.03)],.088,.070,'corps',.35,ile,6)
    for k,e in enumerate((1,-1) if i==0 else (1,)):
        L=(.95,1.05,.98)[i*2+k];p=[b+A(0,0,-.015)]+[b+(u*(.34*t+.10*t*t)+w*e*(.36*t-.10*t*t)+A(0,0,.86*t))*L for t in(.2,.45,.7,1.)];n='bras%d%d'%(i,k);a.os(n,tuple(p[0]*K),tuple(p[-1]*K),'corps',True);os_=lambda u,P,n=n:{'corps':1-ss(.0,.14,u),n+'_G':ss(.0,.14,u)}
        bras(p,.064,.022,os_,1.0,ile,14)
        for t,e2,l2 in((.30,-1,.46),(.55,1,.38)):                            # petites branches de côté
            q=b+(u*(.34*t+.10*t*t)+w*e*(.36*t-.10*t*t)+A(0,0,.86*t))*L;bras([q]+[q+(u*.42*s+w*e*e2*.55*s*(1-.35*s)+A(0,0,.72*s+.15*s*s))*l2 for s in(.3,.65,1.)],.034,.014,lambda u,P,n=n:{n+'_G':np.ones(len(u))},.45,ile,8)
fabrique(a,OUT,TX,rough=.55,tn=1024,ech=1/K,bas=.48)
