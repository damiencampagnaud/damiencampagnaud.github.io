# Trilobites peints à la main (asaphiscus, asaphus) : une carapace décrite par sa hauteur H(x,y), des pattes et des antennes comme sur trilobite.py
from nageoire import *
g=lambda a,c,l:np.exp(-((a-c)/l)**2)
SOL=.34                                          # hauteur du dessous de la carapace
def trilobite(nom,L,contourP,xc,xp,ns,axe,relief_,teintes,oeil,h,gros=1.,tris=12500,rough=.4):
    """L longueur ; xc arrière de la tête ; xp avant de la queue ; ns segments ; axe(x) demi-largeur du lobe central (arrière en x=0)"""
    wmax=max(p[1] for p in contourP);s=S(-.15,L+2.3*gros,wmax+.75*gros,-.05,SOL+1.9*gros,h)
    B=np.linspace(xc,xp,ns+1);P=[tuple(p) for p in contourP];P=np.array(P+[(q[0],-q[1]) for q in P[-2:0:-1]],np.float32)
    x,y=np.meshgrid(s.ax[0],s.ax[1],indexing='ij');D=contour(P,x,y);y=np.abs(y)
    w=np.interp(x,*larg(contourP));biais=.2*gros*np.clip((y-axe(x))/(w-axe(x)+1e-3),0,1.2)**2;u=x+biais;j=np.clip(np.searchsorted(-B,-u,'right')-1,0,ns-1);t=(B[j]-u)/(B[0]-B[1]);th=(u<=xc)&(u>xp)
    H=relief_(x,y,D,w,u,t,th)+SOL
    s.tag=0;d=np.maximum(np.maximum(s.ax[2][None,None]-H[:,:,None],SOL-s.ax[2][None,None])*.8,D[:,:,None]).astype(np.float32)
    s.mix((slice(None),)*3,d,.02,teintes['corps'])
    for c,r,rot,*co in oeil:s.ell(c,r,co[0] if co else (.015,.012,.01),.012,rot)
    PA=[];n=ns+5;x0=xc+(L-xc)*.45
    for i in range(n):
        xi=x0-(x0-.25)*i/(n-1);wi=float(np.interp(xi,*larg(contourP)));Q=[(xi,.16*wi,SOL-.0,.06*gros),(xi+.03,wi*.6,SOL-.03,.055*gros),(xi-.04,wi*.96,.2,.042*gros),(xi-.12,wi*1.07+.04,.02,.022*gros)];s.chain(Q,teintes['patte'],.02,5);PA.append(Q)
    a=L-.35;AN=[(a,.16,SOL,.055*gros),(L+.25*gros,.34,SOL+.03,.038*gros),(L+.8*gros,.7,SOL+.16,.03*gros),(L+1.35*gros,1.15,SOL+.18,.023*gros),(L+1.75*gros,1.6,SOL+.06,.018*gros)];s.chain(AN,teintes['patte'],.02,8)
    m=np.linspace(xc+.05,.1,5)
    for i,(a_,b_) in enumerate([(xc-.05,L-.3)]+list(zip(m[:-1],m[1:]))):s.os('corps%d'%i,(a_,0,SOL+.2),(b_,0,SOL+.2),'corps%d'%(i-1) if i else '',.8*gros)
    for i,Q in enumerate(PA):s.os('patte%02d'%i,(Q[1][0],Q[1][1]*.8,SOL-.06),Q[3][:3],'corps%d'%(0 if Q[0][0]>xc else min(4,1+int((xc-Q[0][0])/(xc-.1)*4))),.1*gros,True)
    s.os('antenne1',AN[0][:3],AN[2][:3],'corps0',.09*gros,True);s.os('antenne2',AN[2][:3],AN[4][:3],'antenne1',.12*gros,True)
    def peau(p,n_,c):return teintes['peau'](p,n_,c,lambda X,Y:champ(X,Y))
    def champ(X,Y):                              # mêmes repères que le relief, pour peindre
        Y=np.abs(Y);w_=np.interp(X,*larg(contourP));bi=.2*gros*np.clip((Y-axe(X))/(w_-axe(X)+1e-3),0,1.2)**2;U=X+bi;J=np.clip(np.searchsorted(-B,-U,'right')-1,0,ns-1);return Y,w_,U,(B[J]-U)/(B[0]-B[1]),(U<=xc)&(U>xp),-contour(P,X,Y)
    s.eyes=[];dec=A(-L/2,0,0);s.o[0]+=dec[0];s.ax[0]=s.ax[0]+dec[0];s.bones=[(n_,a_+dec,b_+dec,pa,r_) for n_,a_,b_,pa,r_ in s.bones]      # centré sur x=0
    finit(s,nom,lambda p,n_,c:peau(p-dec,n_,c),tris,1536,rough,sys.argv[-1]+'/out')
def larg(P):Q=sorted((float(a),float(b)) for a,b in P);xs=[q[0] for q in Q];return xs,[q[1] for q in Q]
def bords(xc,xp,ns,wf,gros=1.):                  # les bouts arrondis des segments, de l'avant vers l'arrière
    B=np.linspace(xc,xp,ns+1);R=[]
    for i in range(ns):
        l=B[i]-B[i+1];w=wf((B[i]+B[i+1])/2)
        R+=[(B[i]-.14*gros-.1*l,w-.09*gros),(B[i]-.14*gros-.35*l,w),(B[i]-.14*gros-.75*l,w+.012),(B[i]-.14*gros-1.02*l,w-.05*gros)]
    return R
