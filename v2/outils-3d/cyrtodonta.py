import sys;sys.path.insert(0,sys.argv[-1]);from nageoire import *
# Cyrtodonta carberryi, 4,2 x 2,5 cm, 1,9 cm d'épaisseur, d'après la fig. 11G de l'article (Acta Palaeontologica Polonica 61) : contour en losange arrondi, charnière droite, crochet vers l'avant (+x)
C=(.6,.48,.34);CH=(.72,.45,.34)
s=S(-2.3,2.3,1.15,-.1,2.75,.0115)
P=[(1.5,2.36),(1.88,2.16),(2.06,1.75),(1.98,1.25),(1.7,.72),(1.2,.3),(.5,.06),(-.3,.02),(-1.1,.2),(-1.75,.62),(-2.08,1.15),(-2.1,1.6),(-1.86,2.0),(-1.3,2.24),(-.3,2.36),(.7,2.42)]
P=np.array(P,np.float32);Q=np.array([.5*(P[i-1]*0+2*P[i]) for i in range(len(P))])
fin=cat(np.vstack([P[-2:],P,P[:2]]),8)[16:-9]                                          # contour adouci
x,z=np.meshgrid(s.ax[0],s.ax[2],indexing='ij');D=contour(fin,x,z);U=A(1.12,2.2)       # U : crochet
dl=np.hypot(x-U[0],z-U[1])
_a=np.arctan2(fin[:,1]-U[1],fin[:,0]-U[0]);_o=np.argsort(_a);rayon=lambda X,Z:np.hypot(X-U[0],Z-U[1])/np.interp(np.arctan2(Z-U[1],X-U[0]),_a[_o],np.hypot(*(fin-U).T)[_o],period=2*np.pi)      # 0 au crochet, 1 au bord
e=.93*np.sqrt(np.clip(1-(1-np.clip(-D/1.25,0,1))**2.2,0,1))*(.78+.22*ss(3.2,.8,dl))+.02
E3=(s.ax[1][None,:,None]-e[:,None,:])*.75;D3=np.broadcast_to(D[:,None,:],s.d.shape)
s.mix((slice(None),)*3,np.maximum(E3,D3).astype(np.float32),.01,C)
s.chain([(.75,.3,2.05,.3),(1.15,.2,2.3,.2),(1.42,.09,2.36,.1)],C,.22,6)              # crochet recourbé vers l'avant
s.mix((slice(None),)*3,np.maximum(np.maximum(E3+.085*.75,D3+.07),z[:,None,:]-2.16).astype(np.float32),.01,(.75,.7,.62),True)      # creux entre les valves
s.mix((slice(None),)*3,np.maximum(np.broadcast_to(s.ax[1][None,:,None],s.d.shape)-.018,z[:,None,:]-2.2).astype(np.float32),.004,(.2,.13,.09),True)      # fente
e2=e*.72;s.mix((slice(None),)*3,np.maximum(np.maximum((s.ax[1][None,:,None]-e2[:,None,:])*.75,D3+.2),z[:,None,:]-2.18).astype(np.float32),.02,CH)      # le corps mou, en retrait
s.os('sol',(-30,0,0),(-29,0,0),'',.001);s.os('corps',(-1.2,0,1.2),(1.2,0,1.3),'sol',.3)
s.os('valve',(0,.03,2.36),(0,.8,1.3),'corps',.3,True);R=fin[::9]
for i in range(len(R)):a,b=R[i],R[(i+1)%len(R)];s.os('bord%02d'%i,(a[0]*.985,.07,1.3+(a[1]-1.3)*.985),(b[0]*.985,.07,1.3+(b[1]-1.3)*.985),'valve',.05,True)      # suit la valve : sans eux, les deux bords resteraient collés
def peau(p,n,c):
    dl=np.hypot(p[:,0]-U[0],p[:,2]-U[1]);T=np.clip(rayon(p[:,0],p[:,2]),0,1);f=fbm(p*1.7,4);m=fbm(p*8,3,5);ext=np.abs(c-A(*C)).sum(1)<.12
    l=np.sin(T**1.5*64+2*f);g2=ss(.35,.95,np.sin(T**1.5*19+2.2*f+1))
    k=mel(c,(.36,.24,.15),ext*g2*.7);k=mel(k,(.8,.7,.54),ext*ss(.25,.85,1-dl/3.2)*.5);k=mel(k,(.24,.2,.14),ext*ss(.45,.7,f)*.35)
    return k*A(1,.88,.74)*(.4+.32*m)[:,None]*(1+.08*l*ext)[:,None],np.where(ext,.006*l-.007*g2+.004*(m-.5),.004*(m-.5))
finit(s,'cyrtodonta',peau,12000,1280,.5,sys.argv[-1]+'/out')
