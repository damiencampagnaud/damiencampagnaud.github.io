import sys;sys.path.insert(0,sys.argv[-1]);from nageoire import *
OE=(.03,.03,.035);PA=(.2,.13,.06)
s=S2(-.1,15.1,3.75,-.08,2.6,.032)
x,y=np.meshgrid(s.ax[0],s.ax[1],indexing='ij');ya=np.abs(y);sym=lambda P:np.array(P+[(a,-b) for a,b in P[::-1] if b>0],np.float32)
g=lambda a,c,l:np.exp(-((a-c)/l)**2)
pro=[(11.5+3.47*math.cos(a),3.5*math.sin(a)) for a in np.linspace(0,1.6,18)]+[(10.7,3.42),(10,3.22),(9.45,3.07),(9.1,3.05),(9.5,2.72),(9.9,2.38),(10.2,2.05),(10.22,0)]
opi=[(10.35,0),(10.35,1.9),(10.05,2.1),(9.6,2.13),(9.1,1.98),(8.6,1.68),(8.1,1.35),(7.6,1.0),(7.12,.72),(7.3,.45),(7.35,0)]
def bouclier(P,H0,H1,w,bas):
    D=contour(sym(P),x,y);b=np.clip(-D/w,0,1);H=H0+H1*(1-(1-b)**2)**.8;return D,H
D,H=bouclier(pro,.4,1.3,2.7,.3)
H=H+.22*np.sqrt(np.clip(1-(ya/1.95)**2,0,1))*ss(9.9,10.6,x)*ss(14.2,12.8,x)+.07*g(ya,1.98,.12)*ss(10.2,10.6,x)*ss(13.2,12.4,x)+.06*g(ya,0,.09)*ss(14.2,13.4,x)+.06*g(-D,.1,.09)-.05*g(-D,.28,.1)
s.mix((slice(None),)*3,np.maximum(np.maximum(s.ax[2][None,None]-H[:,:,None],.34-s.ax[2][None,None])*.75,D[:,:,None]).astype(np.float32),.04,None)
D,H=bouclier(opi,.42,.9,1.5,.3);H=H+.07*g(ya,0,.09)*ss(7.4,7.9,x)-.08*g(ya,.8,.16)*ss(7.7,8.3,x)
s.mix((slice(None),)*3,np.maximum(np.maximum(s.ax[2][None,None]-H[:,:,None],.36-s.ax[2][None,None])*.75,D[:,:,None]).astype(np.float32),.03,None)
s.chain([(10.2,0,1.75,.09,1),(10.19,1,1.6,.09,1),(10.15,2,1.05,.07,1)],None,.05,5,cut=True)      # charnière entre les deux boucliers
for a,b in(((9.35,2.0),(8.95,2.38)),((8.95,1.83),(8.52,2.18)),((8.5,1.58),(8.1,1.93)),((8.1,1.3),(7.73,1.66)),((7.72,1.05),(7.38,1.37))):s.chain([(a[0],a[1],.52,.12),((a[0]+b[0])/2+.02,(a[1]+b[1])/2,.52,.075),(b[0],b[1],.5,.014)],None,.03,4)
s.chain([(7.5,0,.62,.34,.95),(7.0,0,.62,.27,1),(5.5,0,.58,.22,1),(3,0,.48,.16,1),(1,0,.36,.09,1),(.05,0,.28,.02,1)],None,.05,6)      # aiguillon caudal
s.ell((12.32,1.98,1.52),(.3,.16,.17),OE,.05,rot=[[.97,.24,0],[-.24,.97,0],[0,0,1]])
s.tag=1;PT=[(12.9,1.7,.25),(12.2,2.1,.1),(11.5,2.3,-.05),(10.8,2.3,-.25),(10.2,2.2,-.45)]
for x0,l,dx in PT:s.chain([(x0,.5,.5,.16),(x0+dx*.4,l*.6,.42,.13),(x0+dx,l*.92,.22,.09),(x0+dx*1.3,l,.02,.06)],PA,.05,4)
s.tag=0
for q in(('tronc',(10.4,0,.8),(14.2,0,.8),'',3.4),('abdomen',(10.1,0,.8),(7.6,0,.7),'tronc',2.1),('dard1',(7.3,0,.62),(4,0,.53),'abdomen',.7),('dard2',(4,0,.53),(.1,0,.3),'dard1',.6)):s.os(*q)
for i,(x0,l,dx) in enumerate(PT):s.os('patte%d'%i,(x0,.6,.46),(x0+dx*1.2,l,.06),'tronc',.22,True)
def proj(V,N,tag,xz):return np.stack([V[:,0],3.53+V[:,1]],1)
def post(v):v=v.copy();v[:,0]-=7.5;return v
finit2(s,'mesolimulus',post,sys.argv[-1]+'/out',proj=proj,bosse=.03,rough=.38,tris=12000)
