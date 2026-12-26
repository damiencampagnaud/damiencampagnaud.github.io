# Pentecopterus decorahensis, 1,7 m du bouclier au bout de la queue. Contours, segments, pattes et palettes relevés sur la reconstitution des auteurs (Lamsdell et al. 2015, fig. 20, CC BY 4.0) et leurs mesures :
# 12 segments sans pointes sur les côtés, bords arrière dentelés à partir du 7e, rangées de grosses écailles au milieu du dos, queue en lame d'épée 2,7 fois plus longue que large, bordée d'écailles,
# pattes III très grandes, tendues vers l'avant ; couleur brun rouge à brun jaune de la cuticule. Inconnus : bouclier de la tête et yeux (hypothèse des auteurs), port des pattes, taches.
import sys,os
OUTILS,OUT,TX=sys.argv[-3],sys.argv[-2],int(sys.argv[-1]);sys.path[:0]=[os.path.dirname(os.path.abspath(__file__)),OUTILS]
from pieces import *
a=Animal('pentecopterus');X=lambda y:.5-(y-160)/878;L=lambda d:d/878                # pixels de la figure 20A vers le modèle (longueur 1)
ROUX,SOMBRE,MIEL,AMBRE,NUIT,PALE=A(.185,.062,.026),A(.060,.020,.013),A(.46,.24,.075),A(.36,.135,.040),A(.018,.008,.007),A(.52,.36,.19)
def chair(P,n,k):
    N1,N2,N3=fbm(P*A(7,10,10),4,k),fbm(P*36,3,k+1),fbm(P*130,2,k+2);h=n[:,2];c=mel(np.broadcast_to(ROUX,(len(P),3)),SOMBRE,ss(.44,.64,N1)*.85);c=mel(c,AMBRE,ss(.52,.70,fbm(P*A(15,19,19),3,k+5))*.60);c=mel(c,PALE,ss(-.05,-.75,h)*.55);return c,N1,N2,N3,h
def lunules(x,s,f,k):                                                        # petites écailles en croissant, bombées vers l'arrière ; x le long du corps, s en travers
    a_=s*f;i=np.floor(a_);b_=x*f*.8+.5*(i%2);j=np.floor(b_);h=lambda m:(np.sin(i*12.9898+j*78.233+k*3.7+m*17.1)*43758.5)%1
    t=h(0);R=.18+.20*h(1);dx=b_-j-.5-.22*(h(2)-.5);dy=a_-i-.5-.22*(h(3)-.5);l=np.hypot(dx*.95,dy);p=h(4)<.82;return ss(.07,.02,np.abs(l-R))*ss(.10,-.12,dx/R-.0)*p,ss(R,R*.5,l)*p,t
def fini(c,N2,N3):return np.clip(c,0,1)*(.62+.76*N2)[:,None]*(.80+.40*N3)[:,None]
# ---- bouclier de la tête
CA=[(160,0,0),(160.6,46,10),(163,53,15),(170,58,20),(185,63,26),(205,70,32),(230,79,38),(255,88,43),(280,95,46),(305,99,47),(325,101,46),(340,100,43),(347,97,40),(350,90,35),(351,60,22),(351.2,0,0)]
plat=lambda u,th,C:np.where(np.sin(th)<0,1-.38*np.sin(th)**2,1.)
car=Tube([(X(y),0,.0,L(w),L(h)) for y,w,h in CA],prof=plat,ex=2.35)
def p_car(u,v,P,n):
    x,y,z=P.T;c,N1,N2,N3,h=chair(P,n,3);w=np.interp(-x,[-X(q[0]) for q in CA],[L(q[1]) for q in CA]);dos=h>0;rb=np.minimum(w-np.abs(y),X(160)-x);cr,co,t=lunules(x,v*L(445),88,5);g,_=centres(P*150,8,.8);g=ss(.4,.15,g)
    c=mel(c,MIEL,ss(.012,.004,rb)*dos*.50);c=mel(c,NUIT,ss(.004,.0,np.abs(rb-.0135))*dos*.65);c=mel(c,NUIT,cr*.35*dos);c=mel(c,MIEL,co*(t>.72)*.35*dos);yy=np.abs(y)
    f=np.exp(-((yy-.030-.10*(.42-x))/.007)**2)*ss(.30,.34,x)*ss(.44,.40,x)*dos;c=mel(c,SOMBRE,f*.5);oc=ss(.0042,.003,np.hypot(x-X(274),yy-.0042))*dos;ob=np.exp(-(np.hypot(x-X(274),y)/.011)**2)*dos;c=mel(c,MIEL,ob*.5);c=mel(c,NUIT,oc);ar=ss(.016,.004,x-X(348));c=mel(c,MIEL,ar*dos*.55);c=mel(c,NUIT,ss(.004,.0,x-X(349))*.8)
    # dessous : la plaque du ventre, avec ses lignes en terrasses, autour de la peau souple
    tv=ss(.5,.9,np.sin(rb*1500+4*N1))*(~dos);c=mel(c,NUIT,tv*.4);return fini(c,N2,N3),.0022*ss(.013,.006,rb)*dos-.0022*ss(.004,.0,np.abs(rb-.0135))*dos-.0012*cr+.0007*g+.0012*(N2-.5)-.004*f+.003*ob-.0006*tv
a.os('corps0',(X(345),0,0),(X(170),0,0));a.piece(car,np.unique(np.r_[0,np.interp([-X(q[0]) for q in CA],-car.D[:,0],car.S),np.linspace(.1,.86,14),1]),34,'corps0',p_car,dens=1.25)
# yeux en rein (forme supposée par les auteurs)
hz=lambda x,y:float(np.interp(-x,[-X(q[0]) for q in CA],[L(q[2]) for q in CA]))*(1-(abs(y)/float(np.interp(-x,[-X(q[0]) for q in CA],[L(q[1]) for q in CA])))**2.35)**(1/2.35)
arc=[(252,71),(243,69.5),(234,64),(228,55.5),(226,46)];EY=[A(X(y),L(d),hz(X(y),L(58))-.0010-max(0,d-58)*L(.32)) for y,d in arc];PA,PB,PC=EY[0],EY[2]*2-(EY[0]+EY[4])/2,EY[4];oe=[]
for t in (1-np.cos(np.linspace(0,np.pi,9)))/2:q=PA*(1-t)**2+PB*2*t*(1-t)+PC*t*t;r=(1-(2*t-1)**2)**.42;oe.append((*q,.0088*r,.0080*r))
a.piece(Tube(oe,large=(0,0,1)),14,12,'corps0',facettes(A(.030,.018,.011),A(.080,.050,.026),420),sym=True,dens=2.2,mat='oeil')
def p_soc(u,v,P,n):c,N1,N2,N3,h=chair(P,n,3);return fini(mel(c,MIEL,.45+0*u),N2,N3),.0006*(N3-.5)
a.piece(Tube([(*(A(q[0],q[1],q[2])-A(0,0,.0052)),q[4]*.85,q[3]*1.40) for q in oe],large=(0,0,1)),12,12,'corps0',p_soc,sym=True,dens=1.1)
# ---- douze segments qui se recouvrent, puis la queue
YB=[338,365,403,441,477,519,572,626,676,717,753,790,843];WB=[(93,95),(94,96),(97,99),(100,101),(101,100),(98,94),(92,84),(80,70),(67,59),(58,52),(50,46),(45,38)];EP=[.44,.46,.47,.47,.46,.46,.47,.50,.54,.58,.62,.66]
CO=[X(340),X(440),X(572),X(717),X(843),X(1038)]
for i in range(5):a.os(f'corps{i+1}',(CO[i],0,0),(CO[i+1],0,0),f'corps{i}')
wc=chaine([-.6]+CO[1:5][::-1]+[.6],['corps5','corps4','corps3','corps2','corps1'])
def gouttes(x,y,k):                                                          # trois à quatre rangées imparfaites de grosses écailles en goutte
    r=np.zeros_like(x);b=np.zeros_like(x)
    for j,yc in enumerate((-.0155,-.005,.006,.0165)):
        q=x/.0165+.37*j+.21*k;i=np.floor(q);h=(np.sin(i*37.7+j*11.3+k*5.1)*4375.85)%1;dx=(q-i-.5+.25*(h-.5))*.0165;dy=y-yc-.004*(h-.5);s=.0036*(.55+.75*h)*(1.05 if j in(1,2) else .75);l=np.hypot(dx/(1.75*s),dy/(s*(1-.45*np.clip(dx/(1.75*s),-1,1))));r=np.maximum(r,np.sqrt(np.clip(1-l*l,0,1)));b=np.maximum(b,ss(1.45,1.1,l)*ss(.85,1.05,l))
    return r,b
def segment(i):
    y0,y1=YB[i],YB[i+1];w0,w1=WB[i];p=y1-y0;e=EP[i];rec=min(16,p*.5);st=[(y0-rec,0,0),(y0-rec+.4,w0*.5,.5),(y0-rec+1,w0*.88,.86),(y0-2,w0*.955,.95),(y0+p*.2,w0*.985,.985),(y0+p*.55,(w0+w1)/2*1.01,1.01),(y0+p*.85,w1*1.015,1.02),(y1,w1*1.02,1.035),(y1+1.2,w1*.99,.99),(y1+.8,w1*.9,.86),(y1+.4,w1*.5,.45),(y1+.2,0,0)]
    st=[(X(y),0,0,L(w),L(w)*e*(k if w else 0)/(k if k else 1) if k else 0) for y,w,k in st];t=Tube(st,prof=plat,ex=2.15);meta=i>=6
    def peau(u,v,P,n):
        x,y,z=P.T;c,N1,N2,N3,h=chair(P,n,3);f=(X(y0)-x)/(X(y0)-X(y1));dos=h>.05;W=np.interp(f,(0,1),(L(w0),L(w1)));yn=np.abs(y)/W;cr,co,tt=lunules(x,v*L((w0+w1)/2*4.7),84 if not meta else 98,6+i);g,b=gouttes(x,y,i);m=ss(.20,.30,f)*ss(.97,.90,f)*dos;g,b=g*m,b*m;th=np.arctan2(z*2,y);ar=th*W*(1 if 1 else 0)
        c=mel(c,SOMBRE,ss(.22,.0,f)*.6);c=mel(c,MIEL,ss(.70,.95,f)*(.35+.4*N2)*(.55+.45*dos));c=mel(c,NUIT,cr*ss(.15,.3,f)*.42);c=mel(c,AMBRE,co*(tt>.6)*ss(.15,.3,f)*.45);c=mel(c,SOMBRE,np.exp(-(y/.030)**2)*dos*.35);c=mel(c,MIEL,g*.85);c=mel(c,NUIT,b*.6)
        den=np.abs(((y if 1 else ar)/.0072)%1-.5)*2;dt=(ss(.86,.99,f+.10*den) if meta else ss(.955,.995,f));c=mel(c,NUIT,dt*.8);an=ss(.03,.0,np.abs(f-.10));return fini(c,N2,N3),-.0013*cr*ss(.15,.3,f)+.0030*g-.0008*b-.0016*dt-.0010*an+.0012*(N2-.5)+.0005*(N3-.5)
    lo=ss(0,1,np.array([0.]));xm=X((y0+y1)/2);a.piece(t,np.unique(np.r_[0,.02,np.interp([X(y0-rec+1),X(y0-2),X(y0+p*.2),X(y0+p*.4),X(y0+p*.6),X(y0+p*.8),X(y0+p*.93),X(y1)][::1],t.D[::-1,0],t.S[::-1]),1-.0,(1+np.interp(X(y1),t.D[::-1,0],t.S[::-1]))/2]),30,lambda u,P,xm=xm:wc(np.full(len(u),X(y0))*.5+P[:,0]*.5),peau,dens=1.15)
for i in range(12):segment(i)
TE=[(832,0,0),(833,24,13),(843,31,17),(860,33,17),(900,36,16),(935,35,14),(965,30,11.5),(995,21,8.5),(1015,13,6),(1030,5.5,3),(1037,1.5,1),(1038,0,0)]
def p_telson(u,v,P,n):
    x,y,z=P.T;c,N1,N2,N3,h=chair(P,n,3);w=np.interp(-x,[-X(q[0]) for q in TE],[L(q[1]) for q in TE]);yn=np.abs(y)/(w+1e-4);cr,co,tt=lunules(x,y,70,9);s=((.5-x)/.0105+.5*(y>0))%1;l=np.hypot((s-.5)*2.1,(yn-.86)/.13);g=np.sqrt(np.clip(1-l*l,0,1))*ss(X(850),X(862),x)*0+np.sqrt(np.clip(1-l*l,0,1))*(x<X(855));b=ss(1.4,1.1,l)*ss(.85,1.05,l)*(x<X(855))
    c=mel(c,NUIT,cr*.35);c=mel(c,MIEL,ss(.62,.95,yn)*.35);c=mel(c,MIEL,g*.8);c=mel(c,NUIT,b*.55);c=mel(c,SOMBRE,ss(X(990),X(1035),x)*.6);return fini(c,N2,N3),-.0011*cr+.0026*g-.0007*b+.0012*(N2-.5)
a.piece(Tube([(X(y),0,0,L(w),L(h)) for y,w,h in TE],prof=plat),np.unique(np.r_[0,.02,np.linspace(.05,.97,17),.985,1]),24,'corps5',p_telson,dens=1.15)
# ---- pattes : articles emboîtés, épines ; tracés en pixels (écart au milieu, y) et hauteur
def p_art(k,serre=False):
    def f(u,v,P,n):
        c,N1,N2,N3,h=chair(P,n,3);cr,co,tt=lunules(-u*.045,v*.12,115,7+k);c=mel(c,AMBRE,.15+0*u);c=mel(c,NUIT,cr*.40);c=mel(c,MIEL,ss(.55,.80,u)*ss(.93,.86,u)*.42);de=np.abs((v*22)%1-.5)*2;c=mel(c,NUIT,ss(.86,.93,u+.05*de*serre)*.85);c=mel(c,SOMBRE,ss(.18,.05,u)*.7);return fini(c,N2,N3),-.0007*cr+.0012*(N2-.5)-.0010*ss(.86,.92,u)
    return f
def p_epine(u,v,P,n):c,N1,N2,N3,h=chair(P,n,3);st=ss(.3,1,np.sin(v*2*np.pi*9));return fini(mel(mel(c,MIEL,ss(.55,.1,u)*.75),NUIT,ss(.45,1.,u)*.85),N2,N3),-.0004*st
pt=lambda d,y,z:A(X(y),L(d),z)
def epine(p,q,r,os_,courbe=(0,0,0)):
    p,q=A(*p),A(*q);m=(p+q)/2+A(*courbe);a.piece(Tube([(*p,r*.9,r*.9),(*(p*.8+m*.2),r,r),(*(p*.25+m*.5+q*.25),r*.72,r*.72),(*(q*.75+m*.25),r*.36,r*.36),(*(q*.97+m*.03),r*.10,r*.10),(*q,0,0)],large=(0,.3,1)),6,6,os_,p_epine,sym=True,dens=.8)
def patte(nom,J,coude,plat_=1.,serre=False,par='corps0'):                    # J : articulations (écart, y, z, demi-largeur) ; coude : articulation où commence le second os
    Q=[(pt(*j[:3]),L(j[3])) for j in J];a.os(nom+'1',tuple(Q[0][0]),tuple(Q[coude][0]),par,True);a.os(nom+'2',tuple(Q[coude][0]),tuple(Q[-1][0]),nom+'1',True)
    for i in range(len(Q)-1):
        (p,r),(q,s)=Q[i],Q[i+1];d=q-p;l=np.linalg.norm(d);e=d/l;p2=p-e*min(r*.7,l*.35);s2=max(s,r*.80);T=[(0,0,0),(.01,.55,0),(.05,.80,0),(.25,.92,0),(.6,1.,0),(.86,1.08,0),(.93,1.10,0),(.96,1.02,0),(.98,.7,0),(1.,0,0)];rr=lambda t:r+(s2-r)*t
        a.piece(Tube([(*(p2+(q-p2)*t*1.03),rr(t)*k,rr(t)*k*plat_) for t,k,_ in T],large=tuple(np.cross(e,A(0,0,1)))),np.r_[0,.06,.16,.4,.62,.78,.86,.93,1],12,nom+('1_G' if i<coude else '2_G'),p_art(i,serre),sym=True,dens=1.05)
    return Q
def paire(Q,i,l,r,os_,dehors=1.,avant=.75,bas=-.25,t=.92,c=.0):                 # deux épines au bout de l'article i
    p,q=Q[i][0],Q[i+1][0];d=(q-p)/np.linalg.norm(q-p);w=np.cross(d,A(0,0,1));w/=np.linalg.norm(w);o=p+(q-p)*t;R=Q[i+1][1]*.75
    for g in(1,-1):
        v=d*avant+w*g*.55*dehors+A(0,0,bas);v/=np.linalg.norm(v);epine(o+w*g*R*.8+A(0,0,-R*.25),o+w*g*R*.8+v*L(l)*(1 if g>0 else .8),L(r),os_,tuple(-d*L(l)*c))
# II : courte, épineuse, vers l'avant ; longues épines du 4e article
q=patte('a',[(40,236,-.030,12),(58,218,-.028,12),(67,196,-.026,11),(68,174,-.026,10),(67,152,-.029,8),(66,132,-.034,5.5)],3);epine(q[-1][0],pt(63,108,-.044),L(5),'a2_G');[paire(q,i,l,r,'a1_G' if i<3 else 'a2_G',1.,.8,-.2) for i,l,r in((1,26,3.4),(3,27,3.4),(4,22,3))]
for g,z in((-1,-.045),(1,-.052)):epine(pt(60+g*3,186,-.034),pt(20+g*6,142,z),L(3.4),'a1_G',(0,.004,-.004))
# III : la grande patte de capture
q=patte('b',[(66,268,-.030,27),(100,248,-.022,27),(128,212,-.014,24),(147,182,-.010,18.5),(160,148,-.012,14.5),(167,108,-.020,12),(171,62,-.034,8)],3);epine(q[-1][0],pt(173,2,-.066),L(8),'b2_G',(0,.004,.004))
paire(q,1,30,4.5,'b1_G',.7,.9,-.2);paire(q,2,48,6,'b1_G',.6,1.,-.25);paire(q,3,50,6,'b2_G',.6,1.,-.25);paire(q,4,30,4.5,'b2_G',.8,.9,-.3)
epine(pt(161,84,-.026),pt(136,22,-.052),L(7.5),'b2_G',(0,.014,0));epine(pt(172,96,-.030),pt(180,52,-.060),L(5),'b2_G')
# IV : courte, tournée vers le bas
q=patte('c',[(74,296,-.032,14),(104,290,-.028,14),(126,291,-.026,13.5),(145,288,-.032,12.5),(160,276,-.046,10),(170,256,-.066,6.5)],3);epine(q[-1][0],pt(178,204,-.098),L(6),'c2_G',(0,.006,.004));paire(q,1,34,4.5,'c1_G',.8,.8,-.45);paire(q,2,50,5.5,'c1_G',.8,.8,-.45);paire(q,3,40,5,'c2_G',.8,.9,-.45);paire(q,4,24,3.6,'c2_G',.8,.9,-.4)
# V : fine, petites dents, trois pointes au bout
q=patte('d',[(76,322,-.032,12),(106,321,-.028,11.5),(128,328,-.030,11),(149,338,-.040,10),(168,346,-.056,8.5),(184,353,-.074,7)],3,serre=True);[epine(q[-1][0]+A(0,0,.001*g),pt(196+3*abs(g)-3,374+13*g,-.094),L(3.6),'d2_G') for g in(-1,0,1)];paire(q,3,13,2.6,'d2_G',1.,.7,-.4);paire(q,4,16,3,'d2_G',1.,.7,-.4)
# VI : la palette ; 6e article en feuille, 7e long et courbe, 8e ovale, 9e minuscule
q=patte('rame',[(70,345,-.032,16),(100,348,-.028,16),(118,366,-.027,15.5),(141,392,-.028,15)],2,.75,True)
def p_lame(u,v,P,n):
    c,N1,N2,N3,h=chair(P,n,3);th=2*np.pi*v;bd=np.abs(np.cos(2*np.pi*(v-.25)));d,_=centres(P*210,6,.8);g=ss(.32,.16,d);c=mel(c,AMBRE,.45+0*u);c=mel(c,MIEL,ss(.55,.95,bd)*.7);dt=ss(.90,.99,bd)*ss(.2,.8,np.abs(np.sin(u*62)));c=mel(c,NUIT,np.maximum(dt*.7,g*.55*ss(.95,.6,bd)));c=mel(c,NUIT,ss(.08,.0,u)*.6);nv=np.exp(-((np.cos(2*np.pi*(v-.25))+.15)/.10)**2)*ss(.05,.2,u)*ss(.95,.7,u);c=mel(c,SOMBRE,nv*.35);return fini(c,N2,N3),-.0006*g+.0012*nv+.0010*(N2-.5)
def lame(S,ep,os_,nu=14):a.piece(Tube([(*pt(d,y,z),L(w),L(max(0,ep*min(1,w/9)))) for d,y,z,w in S],large=(1,.35,0)),nu,14,os_,p_lame,sym=True,dens=1.25)
lame([(142,391,-.0245,0),(143,392,-.0245,8),(152,396,-.0240,13),(170,401,-.0235,16.5),(188,406,-.0235,14),(204,410,-.0240,7),(212,412,-.0245,2),(214,412.5,-.0245,0)],3.4,'rame2_G')
lame([(138,404,-.031,0),(139,406,-.031,9),(148,416,-.031,16),(166,426,-.0315,19.5),(186,433,-.0325,18.5),(200,439,-.0335,14),(208,443,-.034,7),(210,444,-.034,0)],5.,'rame2_G',16)
lame([(200,441,-.034,0),(201,442,-.034,7),(205,450,-.0345,10.5),(209,460,-.035,9.5),(212,468,-.0355,5),(213,471,-.0355,0)],3.6,'rame2_G',9);epine(pt(211,466,-.0355),pt(214,479,-.036),L(3.4),'rame2_G')
a.os_=None
# ---- dessous : chélicères, plaque centrale, hanches
def p_sous(u,v,P,n):c,N1,N2,N3,h=chair(P,n,3);return fini(mel(c,PALE,.25+0*u),N2,N3),.0014*(N2-.5)
a.piece(Tube([(X(262),0,-.030,0,0),(X(264),0,-.032,L(16),.006),(X(290),0,-.036,L(27),.010),(X(320),0,-.036,L(25),.010),(X(344),0,-.033,L(12),.006),(X(346),0,-.032,0,0)]),10,14,'corps0',p_sous,dens=.7)
for S in([(8,240,-.030,0),(8,238,-.031,6),(14,222,-.034,8),(20,208,-.036,7),(18,206,-.036,0)],[(18,212,-.037,0),(18,210,-.037,5),(17,196,-.040,4.5),(9,186,-.043,2.5),(5,184,-.044,0)],[(23,210,-.037,0),(23,208,-.037,4),(23,196,-.040,3.4),(15,186,-.043,1.6),(12,184,-.044,0)]):a.piece(Tube([(*pt(d,y,z),L(w),L(w)*.85) for d,y,z,w in S],large=(0,1,0)),8,8,'corps0',p_sous,sym=True,dens=.7)
fabrique(a,OUT,TX,rough=.42,tn=1024 if TX>1024 else None,ech=1.7)
