import sys;sys.path.insert(0,sys.argv[-1]);from nageoire import *
N=(.02,.008,.005)
s=S2(-.2,20.2,1.75,-.05,3.7,.036)
sl,(X_,Y_,Z_)=s.box(A(-.2,-.1,.4),A(14.3,1.4,3.2));u=np.clip(X_/14,0,1);r=.02+1.105*u**.93      # coquille : cône droit coupé net à l'ouverture
s.R=np.broadcast_to(r,np.broadcast(X_,Y_,Z_).shape);s.mix(sl,np.maximum(np.hypot(Y_,Z_-(1.98-.175*u))-r,np.maximum(X_-14,-X_)),.02,None)
s.ell((14.15,0,1.8),(.75,1.0,1.0),N,.03,cut=True)
s.chain([(13.7,0,1.76,.93),(14.3,0,1.74,.92),(14.85,0,1.76,.74),(15.3,0,1.73,.58),(15.7,0,1.71,.52)],None,.03,6)
s.chain([(14.25,0,1.05,.22),(14.6,0,.82,.2),(14.86,0,.52,.21)],None,.08,5);s.ell((14.98,0,.36),(.15,.15,.22),N,.03,cut=True)
s.ell((14.87,.62,1.87),(.3,.16,.3),None,.06);y=peau_y(s,14.87,1.87);s.eyes2=[(A(14.87,y-.07,1.87),.18)]
s.tag=1;BR=[]
for i,a in enumerate((75,41,7,-27,-62)):
    a=math.radians(a);c,z=math.cos(a),math.sin(a);l=(.93,1,1.02,.98,.92)[i];P=[(15.55,.34*c,1.7+.34*z,.19),(15.55+.85*l,.5*c,1.7+.5*z,.15),(15.55+2.05*l,.84*c,1.7+.85*z,.115),(15.55+3.2*l,1.15*c,1.7+1.2*z,.08),(15.55+4.3*l,1.4*c,1.7+1.5*z,.045)];s.chain(P,None,.04,7);BR.append(P)
s.tag=0
s.os('coquille',(12,0,1.8),(3,0,1.93),'',1.2);s.os('tete',(14.2,0,1.75),(15.5,0,1.72),'coquille',.75)
for i,P in enumerate(BR):s.os(f'bras{i}a',P[0][:3],P[2][:3],'tete',.2,True);s.os(f'bras{i}b',P[2][:3],P[4][:3],f'bras{i}a',.2,True)
tri=lambda a,l:np.abs((a/l)%2-1)*l
def proj(V,N,tag,xz):L_=(tag>.5)[:,None];xz=sans_oeil(14.87,1.87,.27,.0,-.5)(V,N,tag,xz);return np.where(L_,np.stack([14.12+tri(V[:,0],.42),1.25+tri(V[:,2]+V[:,1],1.0)],1),xz)
def post(v):v=v.copy();v[:,0]-=10;v[:,2]-=1.8;return v
finit2(s,'orthoceras',post,sys.argv[-1]+'/out',proj=proj,bosse=.03,rough=.42)
