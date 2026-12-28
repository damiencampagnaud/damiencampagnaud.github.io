# Singes et hominidés : membres pliés, mains, pieds, visage, pelage. S'utilise avec bipede.py (repère de la tête). Mètres, x vers l'avant, y à gauche, z vers le haut.
from bipede import *
from types import SimpleNamespace
NU,ONGLE=(0,0,1),(0,1,0)                                         # peau nue ; ongles
un=lambda v:A(*v)/np.linalg.norm(A(*v))
def ik(a,c,l1,l2,vers):                                          # coude ou genou, plié du côté « vers »
    a,c=A(*a),A(*c);v=c-a;d=min(float(np.linalg.norm(v)),(l1+l2)*.999);v=v/np.linalg.norm(v);m=(l1*l1-l2*l2+d*d)/(2*d);w=A(*vers);w=w-v*(w@v);w/=np.linalg.norm(w);return a+v*m+w*math.sqrt(max(0,l1*l1-m*m))
def membre(s,P,R,k,mol=1.):                                      # P : attache, pli, bout ; R : attache, milieu, pli, dessous, milieu, bout ; mol : muscle à l'arrière du bas
    a,b,c=[A(*p) for p in P];m=lambda p,q,t:p+(q-p)*t;av=un(b-m(a,c,.5)) if np.linalg.norm(b-m(a,c,.5))>1e-4 else A(1,0,0)
    s.chain([(*a,R[0]),(*m(a,b,.4),R[1]),(*m(a,b,.8),(R[1]+2*R[2])/3),(*b,R[2])],k=k,n=6);s.chain([(*b,R[2]),(*m(b,c,.25),R[3]),(*m(b,c,.6),R[4]),(*c,R[5])],k=k*.5,n=6)
    s.chain([(*(m(a,b,.15)+av*R[1]*.25),R[1]*.60),(*(m(a,b,.45)+av*R[1]*.42),R[1]*.66),(*(m(a,b,.85)+av*R[2]*.2),R[2]*.6)],k=k*.7,n=5);s.chain([(*(m(a,b,.15)-av*R[1]*.25),R[1]*.60),(*(m(a,b,.5)-av*R[1]*.40),R[1]*.62),(*(m(a,b,.95)-av*R[2]*.25),R[2]*.55)],k=k*.7,n=5)
    s.chain([(*(m(b,c,.03)-av*R[2]*.2*mol),R[3]*.60),(*(m(b,c,.28)-av*R[3]*.40*mol),R[3]*.74),(*(m(b,c,.70)-av*R[4]*.1*mol),R[4]*.60)],k=k*.6,n=5);s.ell(tuple(b+av*R[2]*.35),(R[2]*.62,)*3,k=k*.5)
def main_(s,W,d,e,n,L,curl=.5,ep=1.,larg=1.,pouce=(1.,.75,.35),doigts=(.50,.56,.52,.42),col=NU,pl=0.):      # W : poignet ; d : vers les doigts ; e : côté du pouce ; n : côté de la paume ; pouce : longueur, écart, vers la paume
    W=A(*W);d=un(d);e=un(A(*e)-d*(A(*e)@d));n=un(A(*n)-d*(A(*n)@d)-e*(A(*n)@e));p=lambda q:tuple(float(x) for x in q);off=[q*larg for q in(.125,.043,-.040,-.118)];r=.050*L*ep
    for i,o in enumerate(off):
        b=W+d*(.46-.03*abs(i-1.3))*L+e*o*L;s.chain([(*p(W+e*o*.55*L),r*1.35),(*p(W+(b-W)*.5+e*o*.15*L-n*.10*r),r*1.30),(*p(b),r*1.22)],col if pl else CHAIR,k=.020*L*4,n=4)
        q=b;q0=b;dd=un(d+e*o*.35)
        for j,(f,g) in enumerate(((.46,.35),(.31,.95),(.23,1.45))):
            a=curl*g;v=dd*math.cos(a)+n*math.sin(a);q1=q+v*doigts[i]*L*f;R_=r*(1.-.10*j);s.chain([(*p(q),R_*1.06),(*p((q+q1)/2),R_*.93),(*p(q1),R_*(.98 if j<2 else .80))],col,k=.0028,n=4);q=q1
        w=dd*math.sin(a)-n*math.cos(a);s.ell(p(q-v*r*.25+w*r*.52),(r*.62,r*.52,r*.30),ONGLE,k=.0008,rot=np.stack([v,np.cross(w,v),w],1))
    lo,ec,pa=pouce;b=W+d*.10*L+e*.10*L*larg;v=un(d*(1-.6*ec)+e*ec+n*pa);q=b;s.chain([(*p(W+d*.04*L),r*1.4),(*p(b+v*.10*L),r*1.55),(*p(b+v*.19*L*lo),r*1.25)],CHAIR if not pl else col,k=.05*L,n=4);q=b+v*.19*L*lo
    for f,g in((.17,.0),(.13,.25)):v2=un(v*math.cos(g)+(d*.6+n*.4)*math.sin(g));q1=q+v2*f*L*lo;s.chain([(*p(q),r*1.15),(*p((q+q1)/2),r*1.02),(*p(q1),r*(1.05 if f>.15 else .88))],col,k=.0030,n=4);q=q1
    w=un(e*.3-n);w=un(w-v2*(w@v2));s.ell(p(q-v2*r*.2+w*r*.58),(r*.68,r*.62,r*.30),ONGLE,k=.0008,rot=np.stack([v2,np.cross(w,v2),w],1))
def oeil(s,t,x,y,z,r,cote=.28,ouvre=.62):                        # regard vers l'avant : orbite, deux paupières, globe
    t.ye=(x,y,z,r)
    for g in(1,-1):
        E=A(x,g*y,z);f=un((1,g*cote,-.04));u=un((-f[1],f[0],0))*g;v=np.cross(f,u)*g;w=lambda q:t.w(*q);s.ell(w(E+f*r*.55),(1.05*r,1.35*r,1.10*r),k=.40*r,rot=t.R@np.stack([f,u,v],1),cut=True)
        for sn,ha,ra in((1,ouvre,.30),(-1,ouvre*.80,.25)):
            s.chain([(*w(E+f*r*(.62+.10*math.sin(a))+u*r*1.12*math.cos(a)+v*sn*r*(ha*math.sin(a)**.8+.06)),ra*r) for a in np.linspace(.12,math.pi-.12,7)],NU,k=.22*r,n=3)
            s.chain([(*w(E+f*r*.40+u*r*1.25*math.cos(a)+v*sn*r*((ha+.42)*math.sin(a)**.8+.05)),.36*r) for a in np.linspace(.12,math.pi-.12,7)],NU,k=.40*r,n=3)
        s.yeux.append((w(E-f*r*.04),r*.98,t.R@f))
def pavillon(s,t,x,y,z,h,l):                                     # oreille ronde : fond, bord, creux
    for g in(1,-1):
        s.ell(t.w(x,g*y,z),(l*.92,.0055,h*.95),NU,k=.004,rot=t.R@np.array([[.90,.43*g,0],[-.43*g,.90,0],[0,0,1]]).T)
        P=[(x+l*(.80*math.cos(a)),g*(y+.004-.45*l*math.cos(a)),z+h*math.sin(a),.0042 if a<4.6 else .0050) for a in np.linspace(.55,5.0,10)];t.ch(P,NU,k=.004,n=3);t.el((x+l*.15,g*(y+.0065),z+.05*h),(l*.50,.0060,h*.56),NU,k=.004,cut=True)
def visage_nu(p,cx,ry,rz,cz,flou=.10):return ss(1+flou,1-flou,np.sqrt((p.ly/ry)**2+((p.lz-cz)/rz)**2)+.30*(p.f2-.5)+.10*(p.f1-.5))*ss(cx-.012,cx+.012,p.lx+.010*(p.f2-.5))
def reperes_p(s,t,V,N,mat):                                      # p.d[nom] : proximité (rayons) de chaque os
    p=SimpleNamespace();p.V,p.N=V,N;p.gu,p.on,p.co=[np.clip(m,0,1) for m in mat.T];p.x,p.y,p.z=V.T;p.ay=np.abs(p.y);p.lx,p.ly,p.lz=t.loc(V);p.n=lambda q,o=3,g=1:fbm(V*q,o,g);p.f1,p.f2,p.f3=p.n(9,4,1),p.n(45,3,5),p.n(150,2,3);p.d={};p.a={}
    for n,a,b,_,r in s.bones:
        q=b-a;e=np.clip(((V-a)@q)/(q@q),0,1);d=np.linalg.norm(V-a-e[:,None]*q,axis=1)/r;c=n[:-2] if n[-2:] in('_G','_D') else n
        if c in p.d:m=d<p.d[c];p.d[c]=np.where(m,d,p.d[c]);p.a[c]=np.where(m,e,p.a[c])
        else:p.d[c],p.a[c]=d,e
    return p
def meches_p(p,L,f=130,l=9):                                     # L : (sens du poil, poids) dans l'ordre, le dernier l'emporte ; -> 0 à 1
    o=0
    for i,(d,w) in enumerate(L):d=un(d);u=p.V@d;q=fbm((p.V-u[:,None]*d)*f+(u*f/l)[:,None]*d+1.6*A(1,.5,1)*(p.n(7,2,40+i)-.5)[:,None],3,11+i);o=q if i==0 else o*(1-w)+q*w
    return o
def touffes(s,t,sens,poids,amp,f=130,l=9):                        # mèches sculptées, avant finit : le contour devient poilu ; sens(p) : comme meches_p ; poids(p) : 0 sur la peau nue
    B=np.argwhere(np.abs(s.d)<amp*2.2);T=tuple(B.T)
    for i in range(0,len(B),400000):
        q=tuple(c[i:i+400000] for c in T);V=(B[i:i+400000]*s.h+s.o).astype(np.float32);p=reperes_p(s,t,V,None,np.clip(s.c[q],0,1));s.d[q]-=(amp*poids(p)*(meches_p(p,sens(p),f,l)-.40)*1.6).astype(np.float32)
def tete_h(s,o,mus=0.,joue=0.,L=1.,men=0.):                                   # tête d'australopithèque : petit crâne, face large et plate, bouche en avant ; 0 = trou de l'oreille ; mus : avancée de la bouche, joue : largeur des pommettes ; L : échelle ; men : hauteur de mâchoire en plus
    t=Tete(s,o,L,.02,0,(0,0));m=mus
    t.el((-.012,0,.018),(.075,.057,.052),k=.02);t.el((-.044,0,.002),(.044,.052,.042),k=.02);t.ch([(-.04,0,-.03,.042,1.05),(.00,0,-.045,.038,1.1),(.040,0,-.052,.026,1.35)],k=.03)
    t.ch([(.030,0,.000,.048,1.10),(.052,0,-.022,.036,1.22),(.070+m*.5,0,-.040,.0250,1.46),(.081+m,0,-.050,.0185,1.62)],k=.022)
    t.ch([(.026,-.063,.012,.0085),(.050,-.049,.0275,.0105),(.0665,-.026,.0335,.0112),(.0685,0,.0310,.0098),(.0665,.026,.0335,.0112),(.050,.049,.0275,.0105),(.026,.063,.012,.0085)],k=.011,n=5)
    for y in(1,-1):
        t.ch([(.066,y*.032,-.018,.0130),(.050,y*(.053+joue),-.014,.0138),(.018,y*(.064+joue),-.008,.0100)],k=.016);t.ch([(.004,y*.050,-.030,.018),(.020,y*.048,-.062-men*.6,.0165),(.050,y*.033,-.078-men,.0145),(.073+m*.6,y*.014,-.083-men,.0125)],k=.022);t.ch([(.022,y*.050,-.028,.017),(.042,y*.044,-.047,.014)],k=.022)
    t.el((.075+m*.6,0,-.080-men*.6),(.013,.018,.013+men*.5),k=.012);oeil(s,t,.0565,.0275,.0095,.0126,ouvre=.52)
    t.ch([(.064,0,.018,.0072),(.0700,0,.002,.0078),(.0785,0,-.013,.0096)],NU,k=.012);t.el((.0835+m*.5,0,-.0180),(.0085,.0120,.0070),NU,k=.006)
    for y in(1,-1):t.el((.0790+m*.5,y*.0125,-.0215),(.0085,.0082,.0066),NU,k=.005)
    for y in(1,-1):t.el((.0890+m*.5,y*.0088,-.0245),(.0070,.0043,.0034),NU,k=.002,cut=True)
    LV=[(.070+m*.4,.0390),(.088+m*.8,.0305),(.1025+m,.0165),(.1070+m,0)];lv=[(x,-w) for x,w in LV]+[(x,w) for x,w in LV[-2::-1]]
    t.ch([(x-.0075,w*.94,-.0455,.0118) for x,w in lv],NU,k=.010,n=5);t.ch([(x-.0095,w*.92,-.0645,.0110) for x,w in lv],NU,k=.010,n=5);t.ch([(x-.0033,w*.97,-.0513,.0049) for x,w in lv],NU,k=.004,n=5);t.ch([(x-.0050,w*.96,-.0588,.0052) for x,w in lv],NU,k=.004,n=5)
    LV[0]=tuple(.62*a+.38*b for a,b in zip(*LV[:2]));lv=[(x,-w) for x,w in LV]+[(x,w) for x,w in LV[-2::-1]];t.ch([(x+.0022,w*1.05,-.0552+.0025*(abs(w)/.037)**2,.0029) for x,w in lv],NU,k=.0028,n=8,cut=True);pavillon(s,t,-.004,.0610,.002,.0225,.0155);t.mus=m;return t
def pied_h(s,X,Y,leve=0.,ecart=0.):                                       # pied humain, gros orteil aligné, voûte ; X,Y : cheville ; leve : talon décollé (angle) ; ecart : gros orteil écarté (pente) ; -> cheville
    y=np.sign(Y);b0,c,n=A(X+.090,0,.012),math.cos(leve),math.sin(leve)
    def w(x,dy,z):
        q=A(x,Y+dy,z);u=q-b0
        return tuple(b0*A(1,0,1)+A(u[0]*c+u[2]*n,q[1],-u[0]*n+u[2]*c)) if u[0]<0 else tuple(q)
    s.chain([(*w(X-.032,0,.027),.0250,1.02),(*w(X+.004,0,.043),.0285,1.05),(*w(X+.045,-y*.001,.0365),.0205,1.50),(*w(X+.078,y*.002,.0230),.0158,2.10),(*w(X+.096,y*.003,.0175),.0125,2.40)],k=.016)
    for o,l,r in((-.0225,.040,.0122),(-.0045,.038,.0088),(.0085,.034,.0084),(.0200,.029,.0080),(.0300,.023,.0076)):
        b=A(X+.094-max(0,o)*.28,Y+y*(o+.003),.0140);e=-y*l*ecart*(o<-.02);q=[b,b+A(l*.45,y*o*.08+e*.45,.0035),b+A(l*.80,y*o*.12+e*.80,-.0010),b+A(l,y*o*.12+e,-.0045)];s.chain([(*q[0],r*1.10),(*q[1],r),(*q[2],r*1.02),(*q[3],r*.86)],NU,k=.0035,n=4);s.ell(tuple(q[3]+A(-.0010,0,r*.72)),(r*.62,r*.60,r*.28),ONGLE,k=.0008)
    s.chain([(*w(X-.030,0,.0120),.0118,1.8),(*w(X+.03,y*.012,.0115),.0105,1.4)],NU,k=.008);s.chain([(*w(X+.078,y*.002,.0112),.0108,3.0),(X+.100,Y+y*.003,.0110,.0104,3.0)],NU,k=.008);return A(*w(X,0,.058))
def pelage_h(s,t,C,Z=1.,xb=.13,amp=.0062,f=135,torse=.42):        # poils, peau et visage d'un hominidé ; C : fond, reflet, sombre, peau, peau claire ; Z : taille / 1,20 m ; xb : au-delà, c'est le bras ; torse : peau visible sur le ventre
    PO1,PO2,SO,PE,PC=[A(*c) for c in C];NO=A(.012,.008,.007);m=t.mus
    tet=lambda p:ss(-.081,-.051,p.lz-.15*p.lx);br=lambda p:ss(xb,xb+.02,p.ay+.02*(p.f1-.5))*ss(1.02,.98,p.z/Z)*ss(.44,.50,p.z/Z)
    def sens(p):te=tet(p);return [((-.18,0,-1),0),((-.25,0,-1),br(p)),((-.75,0,-.65),te*ss(-.02,.05,p.lz)*ss(.05,.03,p.lx)),((-.45,0,-1),te*ss(-.01,-.05,p.lz)),((.3,0,-1),ss(.32,.22,p.z/Z))]
    def nue(p):return np.clip(np.maximum.reduce([visage_nu(p,.028,.049,.068,-.022)*tet(p),ss(.35,.75,p.co+.35*(p.f2-.5)),ss(.030,.018,p.z)*ss(1.6,1.2,p.d['pied'])]),0,1)
    touffes(s,t,sens,lambda p:(1-nue(p))*(1-ss(.2,.5,p.on))*(.45+.55*ss(.10,.30,p.z))*(1-.62*tet(p)),amp,f,14)
    def peau(V,N,mat):
        n_=len(V);p=reperes_p(s,t,V,N,mat);d=p.d;f1,f2,f3=p.f1,p.f2,p.f3;x,z=p.x,p.z/Z;te=tet(p);mn=ss(1.3,.9,d['main']);st=.50*meches_p(p,sens(p),f,14)+.50*meches_p(p,sens(p),2*f,16);al=np.abs(p.ly)
        fa=visage_nu(p,.028,.049,.068,-.022)*te;ti=ss(.060,.030,p.ay+.02*(f1-.5))*ss(.60,.70,z)*ss(.98,.88,z)*ss(.045,.070,x)*torse;pa=mn*ss(.15,.55,-np.sign(p.y)*N[:,1]);nu=np.maximum(nue(p),pa);on=ss(.45,.6,p.on)
        c=mel(np.broadcast_to(PO1,(n_,3)),SO,ss(.42,.70,f1+.25*ss(.02,-.08,x)*ss(.7,.9,z))*.55);c=mel(c,SO,ss(.30,.10,z)*.40);c=mel(c,PO2,ss(.50,.86,st+.10*(f1-.5))*.72);c=mel(c,SO,ss(.40,.18,st)*.62);c=mel(c,PO2*.85,te*ss(.075,.045,p.ay)*ss(-.02,-.06,p.lz)*.35)
        k=mel(np.broadcast_to(PE,(n_,3)),PC,ss(.35,.75,f1)*.45);ex,ey,ez,er=t.ye;e=np.sqrt(((al-ey)/1.5)**2+((p.lz-ez)/1.15)**2)/er;k=mel(k,PE*.42,fa*np.exp(-(e/1.05)**4)*.75);k=mel(k,PC*1.10,fa*ss(-.030,-.060,p.lz)*.45);k=mel(k,PC*.95,fa*np.exp(-((p.lx-.082)**2+p.ly**2+(p.lz+.016)**2)/.012**2)*.25);k=mel(k,PE*.55,ss(.05,.02,p.z)*.5);k=mel(k,PC*.9,pa*.55)
        k=mel(k,PC*A(1.05,.80,.78),fa*np.exp(-((p.lz+.055)/.0095)**2)*ss(.042,.034,al)*(p.lx>.072)*.45);li=np.exp(-((p.lz+.0552-.0025*(al/.037)**2)/.0016)**2)*ss(.0385,.0365,al)*(p.lx>.066)*te;k=mel(k,NO,li*.95);na=np.exp(-(((al-.0088)/.0044)**2+((p.lz+.0245)/.0036)**2)**2)*(p.lx>.078)*te;k=mel(k,NO,na*.95)
        h=np.hypot(al-ey,(p.lz-ez)*1.2);h0=np.hypot(al-ey,p.lz-ez);ri=pli((p.lz+.25*al+.004*f1)/.0065,.20)*fa*ss(.040,.055,p.lz)*.5+pli((h+.002*f2)/.0052,.20)*fa*ss(.012,.016,h0)*ss(.030,.020,h0)*(p.lz<ez+.004)*.8+pli((p.lx*.4+p.lz)/.008,.18)*fa*ss(.034,.044,al)*ss(-.03,-.05,p.lz)*.4;ph=pli((x*.3+z)/.0075,.16)*mn*nu*(1-pa)*.35
        k=k*(.80+.26*f2+.22*f3)[:,None]*(1-.30*np.clip(ri+ph,0,1))[:,None];cl=mel(np.broadcast_to(A(.215,.150,.110),(n_,3)),PE,f1*.5)
        ti=ti*(1-nu);c=mel(c,k,ti);c=c*(.62+.76*st)[:,None]*(.86+.28*f2)[:,None];c=mel(c,k,nu);c=mel(c,cl,on);po=(1-nu)*(1-on)*(1-.65*ti)
        dep=po*(amp*(st-.5)*(1-.35*te)+.0030*(f1-.5))+.0016*po-.0011*(ri+ph)*nu+.0004*(f3-.5)*nu;return c,dep.astype(np.float32),(.10*po+.16*nu)*(1-on),np.ones(n_)
    return peau
