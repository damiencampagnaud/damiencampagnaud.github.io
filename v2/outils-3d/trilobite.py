import sys;sys.path.insert(0,sys.argv[-1]);from nageoire import *
OE=(.01,.009,.01)
s=S2(-.1,7.6,1.95,-.42,.85,.0155)
B=np.linspace(4.36,.95,14);PB=A(4.35,4.08,3.8,3.5,3.22,2.95,2.67,2.39,2.1,1.82,1.55,1.27,1.0);SEG=[0,1,2,3,4,5,5,6,7,8,9,10,11]      # 13 segments au thorax ; la planche n'en montre que 12
XL=A(-.2,0,.12,.35,.6,.95,1.6,2.3,3.0,3.8,4.36);LG=A(.05,.1,.45,.72,.86,.93,1.1,1.21,1.27,1.27,1.22)
XP=A(0,.12,.3,.6,.95,1.4,2,2.6,3.2,3.8,4.36);PL=A(.1,.42,.68,.9,.95,1.08,1.22,1.27,1.27,1.27,1.22)
biais=lambda y,w:.17*np.clip((y-.5)/(w-.5+1e-3),0,1.2)**2      # les côtes partent un peu vers l'arrière
wa=lambda x:np.interp(x,(.1,.95,2.5,4.4),(.12,.36,.48,.52))
def seg(x,y):w=np.interp(x,XL,LG);u=x+biais(y,w);j=np.clip(np.searchsorted(-B,-u,'right')-1,0,12);return u,j,(B[j]-u)/(B[0]-B[1]),w
P=[(5.985,0)]+[(4.52+1.46*math.cos(a),1.47*math.sin(a)) for a in np.linspace(.12,1.5,16)]+[(4.35,1.53),(4.18,1.545),(4.4,1.36),(4.42,1.22)]
for i in range(13):w=float(np.interp((B[i]+B[i+1])/2,XL,LG));P+=[(B[i]-.02,w-.07),(B[i]-.12,w),(B[i+1]-.13,w+.02),(B[i+1]-.08,w-.05)]
P+=[(.72,.9),(.5,.83),(.28,.68),(.1,.42),(.01,.15),(0,0)];P=np.array(P+[(q[0],-q[1]) for q in P[-2:0:-1]],np.float32)
x,y=np.meshgrid(s.ax[0],s.ax[1],indexing='ij');D=contour(P,x,y);u,j,t,w=seg(x,np.abs(y));y=np.abs(y);th=(u<=B[0])&(u>B[-1]);ce=u>B[0]
g=lambda a,c,l:np.exp(-((a-c)/l)**2)
bord=np.clip(-D/.9,0,1);H=.07+.36*np.sqrt(1-(1-bord)**2)
ax_=np.sqrt(np.clip(1-(y/wa(x))**2,0,1));H=H+np.where(ce,0,.2*ax_*ss(.1,.6,x)-.05*g(y,wa(x),.05)*ss(.2,.7,x))
H=H+th*(.055*t*ss(1,.9,t)-.045*g(t,.45,.13)*(y>wa(x))*ss(wa(x),wa(x)+.12,y)*ss(w,w-.2,y))
gl=np.interp(x,(4.4,4.6,5.0,5.5,5.62),(.34,.42,.4,.27,.12));H=H+ce*(.2*np.sqrt(np.clip(1-(y/gl)**2,0,1))*ss(5.66,5.5,x)-.045*g(y,gl,.05)*(x<5.6))
H=H+ce*(.06*g(-D,.09,.07)-.07*g(-D,.23,.06))-.06*g(x,4.55,.05)*(y<1.2)-.05*g(u,B[0],.03);H=H+(~ce)*(~th)*(-.025*(np.sin(np.arctan2(y,x-1.05+1e-4)*11)>.2))*ss(.25,.5,y)*(-D>.1)
H=H+.12*np.sqrt(np.clip(1-((x-4.95-.25*(y-.7))/.17)**2-((y-.72)/.1)**2,0,1))
s.mix((slice(None),)*3,np.maximum(np.maximum(s.ax[2][None,None]-H[:,:,None],.0-s.ax[2][None,None])*.8,D[:,:,None]).astype(np.float32),.02,None)
s.ell((4.95,.735,.5),(.13,.07,.075),OE,.01,rot=[[.97,.24,0],[-.24,.97,0],[0,0,1]])
s.tag=1;PA=[]
for i in range(15):
    x0=5.0-.29*i;w0=float(np.interp(x0,np.r_[XL,5.2],np.r_[LG,1.15]))*(.98 if i>2 else 1.0);Q=[(x0,.22,.0,.055),(x0+.02,w0*.62,-.04,.05),(x0-.03,w0*.98,-.13,.04),(x0-.1,w0*1.12+.05,-.33,.022)];s.chain(Q,None,.02,5);PA.append(Q)
s.chain([(5.6,.16,-.0,.05),(6.05,.3,.02,.036),(6.6,.62,.14,.028),(7.1,1.05,.16,.022),(7.4,1.45,.08,.018)],None,.02,8);s.tag=0
for i,(a,b) in enumerate(((4.3,5.7),(4.3,3.3),(3.3,2.3),(2.3,1.3),(1.3,.1))):s.os('corps%d'%i,(a,0,.2),(b,0,.2),'corps%d'%(i-1) if i>1 else 'corps0' if i else '',.75)
for i,Q in enumerate(PA):s.os('patte%02d'%i,(Q[1][0],Q[1][1]*.8,-.06),Q[3][:3],'corps%d'%int(np.clip((4.6-Q[0][0])//1+1,0,4)),.1,True)
s.os('antenne1',(5.7,.18,.0),(6.5,.55,.12),'corps0',.09,True);s.os('antenne2',(6.5,.55,.12),(7.4,1.45,.08),'antenne1',.12,True)
tri=lambda a,l:np.abs((a/l)%2-1)*l
def proj(V,N,tag,xz):
    x,y=V[:,0],V[:,1];u,j,t,w=seg(x,np.abs(y));q=np.array(SEG)[j];th=(u<=B[0])&(u>B[-1]);X=np.where(th,PB[q]+(PB[q+1]-PB[q])*np.clip(t,.03,.97),np.where(u<=B[-1],x*1.0,x))-np.where(th,biais(np.abs(y),w),0)
    v=np.where(u<=B[0],y/np.maximum(w,.05)*np.interp(x,XP,PL)*.96,y*.98);L_=(tag>.5)|(V[:,2]<.03);return np.stack([np.where(L_,4.75+tri(x+V[:,2],.5),X),1.555+np.where(L_,.55+tri(y*1.3+V[:,2],.18),v)],1)
def post(v):v=v.copy();v[:,0]-=3;v[:,2]+=.36;return v
finit2(s,'trilobite',post,sys.argv[-1]+'/out',proj=proj,bosse=.012,tris=12500,rough=.42)
