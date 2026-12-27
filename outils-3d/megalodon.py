import sys;sys.path.insert(0,sys.argv[-1]);from neo_commun import *
G=(.26,.07,.065);D=(.82,.79,.7)
s=S2(-.1,10.7,2.65,-.1,4.8,.027)
s.chain([tb(*q) for q in((.95,2.62,2.42,1.),(1.35,2.72,2.33,1.15),(1.75,2.81,2.2,.95),(2.3,2.86,2.03,.85),(3.,2.98,1.8,.8),(4.,3.15,1.56,.8),(5.,3.35,1.35,.8),(6.,3.5,1.26,.8),(7.,3.55,1.28,.82),(7.8,3.5,1.36,.85),(8.3,3.4,1.6,.9))],None,.12,6)
s.chain([tb(*q) for q in((8.3,3.42,1.75,.95),(8.9,3.32,2.1,1.12),(9.4,3.17,2.24,1.3),(9.75,3.05,2.26,1.32),(10.05,2.95,2.34,1.25),(10.3,2.83,2.5,1.15))],None,.1,7)
# nageoires impaires : tranches verticales aplaties
def fin(P,e,sz=2.):s.chain([((a+b)/2,0,z,(b-a)/2,e/((b-a)/2)) for z,a,b in P],None,.07,6,sz=sz)
fin(((3.35,5.25,6.85),(3.65,5.3,6.65),(3.95,5.4,6.36),(4.25,5.46,6.08),(4.5,5.5,5.86),(4.64,5.52,5.68)),.07)
fin(((4.24,.02,.22),(4.02,.13,.58),(3.7,.28,.92),(3.4,.42,1.15),(3.1,.55,1.38),(2.8,.65,1.6),(2.5,.7,1.7),(2.2,.68,1.5),(1.9,.6,1.27),(1.6,.47,1.06),(1.3,.3,.83),(1.08,.17,.55),(.97,.11,.27)),.065)
fin(((2.86,2.4,2.8),(3.02,2.42,2.66),(3.16,2.42,2.52)),.03);fin(((2.02,2.18,2.5),(1.92,2.18,2.36)),.03)
# pectorales : sculptées presque à plat, leur peau est relue sur la planche
an=math.radians(24);pc=lambda t:(.62+t*math.cos(an),1.72-t*math.sin(an));s.tag=1
s.chain([((a+b)/2,*pc(t),(b-a)/2,1.) for t,a,b in((0,6.5,7.72),(.42,6.45,7.52),(.82,6.38,7.25),(1.2,6.26,6.93),(1.5,6.14,6.62),(1.68,6.06,6.36))],None,.09,6,sz=7.)
s.tag=2;s.chain([((a+b)/2,.3+t*.8,1.62-t*.5,(b-a)/2,1.) for t,a,b in((0,3.3,3.85),(.25,3.3,3.62),(.4,3.3,3.45))],None,.05,5,sz=6.);s.tag=0
# mâchoire : sculptée ouverte, relue fermée ; dents cachées quand elle se referme
Hh=A(8.75,0,2.2);th=-.3;ro=lambda x,z,t=th:(Hh[0]+(x-Hh[0])*math.cos(t)-(z-Hh[2])*math.sin(t),Hh[2]+(x-Hh[0])*math.sin(t)+(z-Hh[2])*math.cos(t))
def b(x,y,z,r,w=1.):a=ro(x,z);return(a[0],y,a[1],r,w)
s.tag=3;s.chain([b(8.5,0,1.86,.36,1.9),b(8.95,0,1.92,.285,2.1),b(9.3,0,1.98,.225,2.4),b(9.6,0,2.04,.165,2.9),b(9.83,0,2.09,.11,3.4)],None,.1,7);s.tag=0
s.ell((9.38,0,2.22),(.4,.3,.1),G,.05,cut=True);q=b(9.42,0,2.23,0);s.ell(q[:3],(.36,.26,.07),G,.05,np.stack([A(math.cos(th),0,math.sin(th)),A(0,1,0),A(-math.sin(th),0,math.cos(th))],1),cut=True)
s.chain([(9.28+.68*math.cos(f),.5*math.sin(f),2.27+.02*math.cos(f),.085,.8) for f in np.radians((0,20,40,60,80,100,118))],None,.05,5)
s.tag=3;s.chain([b(9.24+.66*math.cos(f),.47*math.sin(f),2.125,.085,.8) for f in np.radians((0,20,40,60,80,100,118))],None,.05,5);s.tag=0      # lèvres : couvre les dents, gueule fermée
for i,f in enumerate(np.radians((7,21,35,49,63,77,90))):
    x,y=9.28+.56*math.cos(f),.37*math.sin(f);l=.2-.012*i;s.chain([(x,y,2.3,.062,1.),(x-.01,y*.99,2.3-l*.55,.046,1.),(x-.03,y*.97,2.3-l,.008,1.)],D,.015,4)
for i,f in enumerate(np.radians((7,22,38,54,70,86))):
    x,y=9.24+.52*math.cos(f),.33*math.sin(f);l=.17-.01*i;s.chain([b(x,y,2.12,.05),b(x-.01,y*.99,2.14+l*.55,.036),b(x-.03,y*.97,2.14+l,.008)],D,.015,4)
s.ell((9.83,.4,2.67),(.09,.05,.08),None,.05);s.eyes2=[(A(9.83,.425,2.67),.06)]
for n,a,c,p,r in(('torse',(7.2,0,2.4),(8.6,0,2.45),'',1.2),('tete',(8.8,0,2.6),(10.3,0,2.68),'torse',.55),('corps1',(6.8,0,2.4),(5.2,0,2.38),'torse',1.15),('corps2',(5.2,0,2.38),(3.6,0,2.4),'corps1',.95),('corps3',(3.6,0,2.4),(2.,0,2.48),'corps2',.7),('caudale',(1.9,0,2.5),(.6,0,2.52),'corps3',.6)):s.os(n,a,c,p,r)
s.os('machoire',b(8.85,0,1.92,0)[:3],b(9.85,0,2.02,0)[:3],'tete',.4);s.os('levre',(9.05,.45,2.32),(9.75,.36,2.34),'tete',.24,True);s.os('gencive',b(9.0,.44,2.05,0)[:3],b(9.7,.34,2.08,0)[:3],'machoire',.24,True);s.os('pectorale',(7.1,.65,1.7),(6.35,pc(1.6)[0],pc(1.6)[1]),'torse',.42,True)
def proj(V,N,tag,xz):
    w3=ss(2.35,2.65,tag)[:,None];xz=xz*(1-w3)+np.stack(ro(xz[:,0],xz[:,1],-th),1)*w3
    # la nageoire peinte sur le flanc ne se dépose pas sur le ventre
    w=((1-ss(.3,.7,tag))*ss(6.2,6.4,xz[:,0])*(1-ss(7.62,7.8,xz[:,0]))*(1-ss(1.86,1.96,xz[:,1])))[:,None];xz=xz*(1-w)+np.stack([xz[:,0]-1.65,xz[:,1]],1)*w
    t=np.clip((V[:,1]-.62)/math.cos(an),0,1.8);w1=(ss(.3,.7,tag)*(1-ss(1.3,1.7,tag)))[:,None];de=ss(-.2,.2,N[:,2])[:,None]
    return xz*(1-w1)+(np.stack([V[:,0],1.74-t],1)*de+np.stack([V[:,0]-1.8,1.45+.06*t],1)*(1-de))*w1
def post(v):v=v-A(5.25,0,2.4);return v
finit2(s,'megalodon',post,sys.argv[-1]+'/out',proj=proj,bosse=.015,rough=.62,tris=15000);yeux(sys.argv[-1]+'/out/megalodon.glb',(.01,.01,.012))
