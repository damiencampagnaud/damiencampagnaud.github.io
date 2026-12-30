# Dinosaures sur deux pattes : tête (dans ses propres unités, 1 = longueur du crâne), pattes, mains et peau. S'utilise avec detail_commun.py.
from detail_commun import *
class Loupe:                                                     # la tête est sculptée k fois trop grande puis réduite : elle garde ses détails sur un grand corps
    def __init__(s,cw,cs,k,xa,xb,sens=(1,0,0)):s.cw,s.cs,s.k,s.xa,s.xb,s.v=A(*cw),A(*cs),k,xa,xb,A(*sens)      # sens : le long du cou ; xa, xb : où commence et finit le passage
    def w(s,V):return ss(s.xa,s.xb,V@s.v)
    def __call__(s,V):w=s.w(V)[:,None];return V*(1-w)+w*(s.cw+(V-s.cs)/s.k)
    def inv(s,q):                                                # point voulu -> point à sculpter, et grossissement à cet endroit
        q=A(*q);a,b=0.,1.;e=lambda w:(1-w)+w/s.k;p=lambda w:(q-w*(s.cw-s.cs/s.k))/e(w)
        for _ in range(50):
            m=(a+b)/2
            if float(s.w(p(m)[None])[0])>=m:a=m
            else:b=m
        return p(a),1/e(a)
def croupe(corps,dx,haut,xc=.45):return [(x+dx*max(0,1-x/xc),t,b+haut*max(0,1-x/xc),w) for x,t,b,w in corps]      # arrière du corps avancé et remonté : il ne pend plus derrière la cuisse
def fesse(s,P,r,k=.09):                                           # muscles de l'arrière de la cuisse, de la base de la queue au jarret : une seule pente, pas deux boules
    h,g,c=[A(*p) for p in P];m=lambda p,q,t:p+(q-p)*t;f=A(-1,0,0)*r;s.chain([(*(h+f*.22+A(0,-h[1]*.40,r*.30)),r*.68),(*(m(h,g,.50)+f*.50+A(0,-h[1]*.15,0)),r*.68),(*(g+f*.60+A(0,-h[1]*.10,-r*.15)),r*.58),(*(m(g,c,.35)+f*.32),r*.45),(*(m(g,c,.72)+f*.12),r*.27)],k=k,n=6);s.ell((h[0]-r*.42,0,h[2]-r*.10),(r*.66,abs(h[1])*1.05,r*1.05),k=k*1.3)
class Tete:
    def __init__(t,s,o,L,pente,an,charn):t.s,t.o,t.L,t.c,t.n,t.an,t.h=s,A(*o),L,math.cos(pente),math.sin(pente),an,charn;t.R=np.array([[t.c,0,t.n],[0,1,0],[-t.n,0,t.c]])
    def j(t,x,z):x0,z0=t.h;c,n=math.cos(-t.an),math.sin(-t.an);return x0+(x-x0)*c-(z-z0)*n,z0+(x-x0)*n+(z-z0)*c       # gueule fermée -> gueule ouverte
    def w(t,x,y,z,bas=False):
        if bas:x,z=t.j(x,z)
        return t.o+t.L*(t.R@A(x,y,z))
    def loc(t,V):return ((V-t.o)@t.R/t.L).T
    def ch(t,P,col=CHAIR,k=.03,n=5,cut=False,bas=False):t.s.chain([(*t.w(*p[:3],bas),p[3]*t.L,*p[4:]) for p in P],col,k*t.L,n,cut)
    def el(t,c,r,col=CHAIR,k=.03,cut=False):t.s.ell(tuple(t.w(*c)),tuple(q*t.L for q in r),col,k*t.L,t.R,cut)
    def machoires(t,X,TO,WI,LI,J,e=1.,c=.20,bl=lambda x:1.):      # profils : dessus, demi-largeur, bord des lèvres ; J : mâchoire du bas (x, haut, bas, demi-largeur) ; e : épaisseur des lèvres ; c : coin de la gueule ; bl : resserre la lèvre du bas
        t.X,t.TO,t.WI,t.LI=X,TO,WI,LI;f=lambda P:lambda x:float(np.interp(x,X,P));lw,lz=f(WI),f(LI);JX,JT,JB,JW=zip(*J);jt=lambda x:float(np.interp(x,JX,JT));jw=lambda x:float(np.interp(x,JX,JW));t.lw,t.lz,t.jt,t.jw=lw,lz,jt,jw;D=(1,-1);u=lambda x:c+(x-.2)*(1-c)/.8;av=[c,u(.26)]+[x for x in X if x>u(.29)]
        t.ch([(x,0,(a+b+.014*e)/2,(a-b-.014*e)/2,w*.93/((a-b-.014*e)/2)) for x,a,w,b in zip(X,TO,WI,LI)],k=.036*e,n=6)
        for y in D:
            t.ch([(x,y*w*.88,b+.030*e,.030*e*(w/.12)**.4) for x,w,b in zip(X[1:],WI[1:],LI[1:])],k=.028*e);t.ch([(x,y*lw(x)*.90,lz(x)+.0085*e,.0148*e) for x in av],k=.012*e);t.ch([(x,y*lw(x)*.78,lz(x)+.030*e+.34*lw(x),.30*lw(x)) for x in map(u,(.24,.36,.50,.65,.80,.90))],k=.035*e)
        x1=X[-1];w1=WI[-1];b1=bl(x1);t.ch([(x1-.012*e,w1*.80,lz(x1)+.0095*e,.0148*e),(x1+.006*e,w1*.42,lz(x1)+.010*e,.0148*e),(x1+.010*e,0,lz(x1)+.010*e,.0148*e),(x1+.006*e,-w1*.42,lz(x1)+.010*e,.0148*e),(x1-.012*e,-w1*.80,lz(x1)+.0095*e,.0148*e)],k=.012*e)
        t.ch([(x,0,lz(x)+.008*e,.019*e,lw(x)*.76/(.019*e)) for x in av],GUEULE,.013*e)
        t.ch([(x,0,(a+b)/2,(a-b)/2,2*w*.95/(a-b)) for x,a,b,w in J],k=.03*e,n=6,bas=True)
        for y in D:
            t.ch([(x,y*lw(x)*.86*bl(x),lz(x)-.0195*e+.014*e*float(ss(u(.56),u(.40),np.array([x]))[0]),.0148*e) for x in av if x<x1-.03*e]+[(x1-.022*e,y*w1*.80*b1,lz(x1)-.0192*e,.0147*e),(x1-.012*e,y*w1*.42*b1,lz(x1)-.0190*e,.0145*e),(x1-.007*e,0,lz(x1)-.0190*e,.0145*e)],k=.014*e,bas=True)
            t.ch([(x,y*lw(x)*.78*bl(x),jt(x)-.006*e,.0195*e) for x in av if x<x1-.03*e],k=.018*e,bas=True)
        y0=x1-.03*e;t.ch([(x,0,jt(x)-.002*e,.0140*e,jw(x)*.78/(.0140*e)) for x in av if x<y0],GUEULE,.012*e,bas=True)
        t.ch([(u(x),0,jt(u(x))+h*e,r*e,l) for x,h,r,l in((.28,.010,.040,1.9),(.50,.008,.032,1.9),(.70,.006,.024,1.8),(.82,.004,.013,1.7))],GUEULE,.022*e,bas=True)      # langue
        a,b=t.h;q=t.j(u(.26),lz(c)+.017 if c!=.20 else -.045);t.ch([(u(.15),0,(b*.5-.02) if c==.20 else (lz(c)-.02*e),.050*e,2.0),((u(.30)+q[0])/2,0,(-.01+q[1])/2 if c==.20 else (lz(c)+q[1])/2,.034*e,3.0)],GUEULE,.03*e)
    def oeil(t,x,y,z,r,cap=0.):                                  # orbite creusée, deux paupières, globe ; cap : angle vers l'avant (félins, canidés)
        t.ye=(x,y,z,r);s=t.s;co,si=math.cos(cap),math.sin(cap);p=lambda g,a,b,c:(x+(a*co+b*si)*r,g*(y+(b*co-a*si)*r),z+(c*(.52 if c>.5 else .84)-.20*a if cap and abs(a)<2 and b>-1.1 else c)*r)
        for g in(1,-1):
            t.el((x,g*y,z),(1.34*r,1.05*r,1.12*r) if not cap else (1.20*r,1.20*r,1.12*r),k=.45*r,cut=True)
            t.ch([(*p(g,a,b,c),d*r) for a,b,c,d in((-1.36,-.64,.18,.32),(-.79,-.50,.80,.45),(.18,-.60,.95,.45),(1.24,-1.00,.38,.32))],k=.36*r);t.ch([(*p(g,a,b,c),d*r) for a,b,c,d in((-1.36,-.60,-.18,.31),(-.79,-.42,-.86,.38),(.18,-.54,-.97,.38),(1.24,-.98,-.42,.31))],k=.36*r)
            s.yeux.append((t.w(*p(g,-.02,-1.40 if not cap else -1.16,.02)),r*t.L*(1.22 if cap else 1.),A(.12*co+si,g*(co-.12*si),.12) if not cap else A(math.sin(cap+.30),g*math.cos(cap+.30),.08)))
    def dents(t,haut,bas,l,r,graine=11):                         # haut, bas : positions en x, de l'avant vers l'arrière ; l : longueur ; feuilles plates sans planche
        R0=np.random.default_rng(graine);e=lambda i,n:(1-.40*(i/max(1,n))**1.5)
        for g in(1,-1):
            for i,x in enumerate(haut):q=min(x,t.X[-1]-.012);t.s.dents.append(('tete',t.w(x,g*t.lw(q)*.72*(1 if x<t.X[-1]-.02 else .72),t.lz(x)+.010),t.R@A(-.12,0,-1),l*t.L*(.9+.2*R0.random())*e(i,len(haut)),r*t.L*e(i,len(haut))**.5))
            for i,x in enumerate(bas):t.s.dents.append(('machoire',t.w(x,g*t.jw(x)*.66,t.jt(x)-.004,True),t.R@A(*(lambda a,b:(b[0]-a[0]-.08,0,b[1]-a[1]))(t.j(x,0),t.j(x,1))),l*.82*t.L*(.9+.2*R0.random())*e(i,len(bas)),r*.92*t.L*e(i,len(bas))**.5))
def patte(s,h,g,c,b,R,rm,cap,D,co,pouce=None):                   # hanche, genou, cheville, boule du pied ; D : doigts (angle, longueur, grosseur, griffe)
    sg=np.sign(b[1]);s.membre((h,g,c),R);c_,b_=A(*c),A(*b);m=lambda t:c_+(b_-c_)*t;s.chain([(*c,R[5]),(*(m(.45)+A(-.10*rm,0,0)),rm*.90),(*m(.85),rm*1.02),(*b,rm*1.12)],k=.5*rm,n=5);s.ell((b[0]-.35*rm,b[1],rm*.62),(rm*1.15,rm*1.12,rm*.62),k=.5*rm)
    for i,(an,L,r,gr) in enumerate(D):
        a=cap+sg*math.radians(an);u=A(math.cos(a),math.sin(a),0);y0=(i-(len(D)-1)/2)*rm*.62*sg;B=A(b[0]+math.cos(cap)*rm*.3-math.sin(cap)*y0,b[1]+math.sin(cap)*rm*.3+math.cos(cap)*y0,0)
        s.chain([(*(B+u*L*t+A(0,0,r*q*.93+r*ar)),r*q) for t,q,ar in((-.12,1.15,.35),(.12,.98,.28),(.27,1.08,.10),(.43,.86,.16),(.57,1.00,.02),(.74,.76,.08),(.88,.86,0),(1.,.62,.05))],k=.40*r,n=4)
        s.griffes.append(('orteils'+co,B+u*L*.96+A(0,0,r*.78),u+A(0,0,.02),gr,r*.56,A(0,0,-.30)))
    if pouce:                                                    # premier orteil, petit et relevé, côté intérieur
        L,r,gr=pouce;q=m(.72)+A(-.2*rm,-sg*rm*.75,0);u=A(.45,-sg*.35,-.75);u/=np.linalg.norm(u);s.chain([(*q,r),(*(q+u*L*.5),r*.9),(*(q+u*L),r*.62)],k=.5*r,n=4);s.griffes.append(('pied'+co,q+u*L*.95,u+A(.3,0,0),gr,r*.55,A(-.1,0,-.25)))
def main(s,c,f,lp,rp,D,co):                                      # poignet, direction, longueur et épaisseur de la paume ; D : doigts (écart, angle, longueur, grosseur, griffe) ; paumes face à face, elles ne se tournent pas vers le sol
    sg=np.sign(c[1]);f=A(f[0],0,f[1]);f/=np.linalg.norm(f);w=A(-f[2],0,f[0]);p=A(0,-sg,0);c=A(*c)
    s.chain([(*c,rp*.80),(*(c+f*lp*.5),rp*1.02,.82),(*(c+f*lp),rp*1.05,.70)],k=.5*rp,n=4)
    for e,an,L,r,gr in D:
        d=f*math.cos(an)+w*math.sin(an);B=c+f*lp*.72+w*e;s.chain([(*(B+d*L*t+p*.30*L*t*t),r*q) for t,q in((0,1.1),(.22,1.0),(.38,1.10),(.56,.88),(.70,1.0),(.88,.80),(1.,.70))],k=.5*r,n=4)
        if gr:e_=d+p*.60;s.griffes.append(('main'+co,B+d*L*.95+p*.28*L,e_,gr,r*.66,p*.42-d*.05))
def axe(P,n=10):return cat(P,n)                                  # ligne du corps, de la queue à la nuque : x, y, z, rayon
def peau(s,t,Q,C,o={}):                                          # C : couleurs fond, sombre, tache, chaude, claire ; o : réglages
    FO,SO,TA,CH_,CL=[A(*c) for c in C];g=dict(ecaille=.016,plis=1.,cou=.055,bande=0.,museau=.55);g.update(o);u=s.u
    def f(V,N,mat):
        n_=len(V);x,y,z=V.T;gu=mat[:,0];D,K,JO,JU,AT=reperes(s,V);n=lambda q,oc=3,gr=1:fbm(V*q/u,oc,gr);pe=1-gu
        bd=np.full(n_,1e9);h=np.zeros(n_);arc=np.zeros(n_);L=0.
        for a,b in zip(Q[:-1],Q[1:]):                            # place le long du corps, hauteur relative (0 ventre, 1 dos)
            v=(b-a)[[0,2]];l=float(np.linalg.norm(v))+1e-9;v/=l;q=(x-a[0])*v[0]+(z-a[2])*v[1];tt=np.clip(q/l,0,1);r=a[3]+tt*(b[3]-a[3]);dx,dz=x-a[0]-tt*l*v[0],z-a[2]-tt*l*v[1];d=np.hypot(dx,dz)/r;m=d<bd;bd=np.where(m,d,bd);h=np.where(m,.5+.5*(dz*v[0]-dx*v[1])/r,h);arc=np.where(m,L+tt*l,arc);L+=l
        lx,ly,lz=t.loc(V);te=ss(.0,.10,lx)*ss(-.6,-.4,lz);h=np.clip(h,0,1.15);fr=arc/L;cou=ss(g['c0'],g['c0']+.04,fr)*(1-te)
        f1,f2,f3=n(6,4,1),n(17,3,5),n(2.2,3,3);pat,pat2=ss(.42,.6,n(5,2,21)),ss(.4,.62,n(9,2,33));mb=ss(1.75,1.15,D)*ss(.30,.75,np.where(K<1,K,1));ex_=ss(1.12,1.40,bd)*(1-te)*(z<np.interp(x,Q[:,0],Q[:,2]));K=np.where(mb>.05,K,0);K=K+(2.4-K)*np.clip(1-mb,0,1)*ex_;mb=np.maximum(mb,ex_);co=(1-mb)*(1-te)*pe
        dep=np.zeros(n_,np.float32);e=u*g['plis']
        dep-=.0085*e*pli((arc/u+.05*f1)/g['cou'])*cou*(.35+.65*pat)*pe*ss(1.05,.75,h)                                         # plis du cou
        dep-=.0070*e*pli((AT/u+.05*f1)/.045)*ss(.13,.18,AT/u)*ss(.40,.26,AT/u)*(.25+.75*pat)*ss(.98,.7,h)*(1-te)               # aisselles, aine
        dep-=.0062*e*pli((JU/u+.014*f2)/.026)*ss(1.6,.7,JO)*mb*(.45+.55*pat2)                                                  # articulations
        dep-=.0040*e*pli((arc/u+.10*(h-.5)+.07*f1)/.10,.2)*ss(g['c1'],g['c1']+.03,fr)*ss(g['c0'],g['c0']-.05,fr)*ss(.85,.6,h)*ss(.08,.25,h)*co*(.35+.65*pat)      # côtes devinées
        dep+=.0085*u*(f1-.47)*pe*(1-.75*te)*(1-.4*mb)
        E=g['ecaille']*u;d1,t1=centres(V/E,9,.8);d2,t2=centres(V/(E*(.62)),5,.8);b1=ss(.50,.14,d1);b2=ss(.50,.14,d2);dos=ss(.45,.8,h)*co;dep+=E*(.11*b1*(.5+.5*t1)*(.35+.65*dos)*(co+.8*mb)+.030*b2*te)*(1-.72*ss(-3.,-.6,lx))*pe
        vp=np.maximum(pli(arc/(u*.045),.13),pli((y/u+.02*(np.floor(arc/(u*.045)+.5)%2))/.055,.10))*ss(.17,.07,h)*co*ss(-.2,-.6,N[:,2]);dep-=.0030*u*vp
        met=mb*(K>=2)*ss(.35,-.1,-N[:,0]+.0*z);dep-=.0040*u*pli(z/(u*.034),.14)*mb*ss(1.95,2.15,K)*ss(.2,.7,N[:,0])*ss(.05,.09,z/u)                       # plaques sur le devant du pied
        col=np.broadcast_to(FO,(n_,3)).copy();col=mel(col,SO,ss(.50,.98,h+.45*(f3-.5))*.80*(1-te)*(1-mb*.6));col=mel(col,CH_,co*np.exp(-((h-.50+.30*(f1-.5))/.17)**2)*.55*ss(.35,.6,n(3.,3,9)))
        col=mel(col,CL,ss(.34,.06,h+.28*(f1-.5))*.90*(1-mb*.85)*(1-te))
        ta=ss(.57,.64,n(5.5,3,43)+.05*(h-.5))*ss(.35,.62,h)*(1-te)*(1-mb*.7);col=mel(col,TA,ta*.62)
        if g['bande']:w=.5+.5*np.cos(2*np.pi*(arc/u+.10*(f1-.5))/g['bande']);ba=ss(.62,.88,w+.8*(n(5,4,41)-.5))*ss(.28,.6,h)*ss(g.get('bfin',g['c1'])+.08,g.get('bfin',g['c1'])-.05,fr);col=mel(col,TA,ba*.70*(1-mb))
        # tête : dessus sombre, lèvres claires, bande à travers l'oeil
        ex,ey,ez,er=t.ye;lh=np.interp(lx,t.X,t.TO);col=mel(col,CH_,te*g['museau']*ss(.42,.80,lx)*pe);col=mel(col,SO,te*ss(.55,.92,lz/lh+.25*(f2-.5))*.75*pe);col=mel(col,CL,te*ss(.035,-.02,lz)*.75*pe)
        li=ez+(.10*(ex-lx) if 1 else 0)-.18*np.maximum(lx-ex,0);col=mel(col,TA,te*ss(er*1.05,er*.35,np.abs(lz-li))*ss(.86,.70,lx)*ss(.30,.55,np.abs(ly)/np.interp(lx,t.X,t.WI))*pe*.75);col=mel(col,TA,te*np.exp(-(np.hypot((lx-ex)/1.6,lz-ez)/er)**4)*.6*pe)
        col=mel(col,SO,mb*ss(1.3,2.3,K)*.55);col=mel(col,TA,mb*ss(.58,.64,n(7,3,51))*.5*g.get('tpatte',1.))
        col*=(.70+.60*f2)[:,None];col=mel(col,FO*1.5,b1*dos*.16*(1-ta));col*=(1-.30*vp)[:,None]
        for (a,b,c,ra),q in((t.nar,.95),(t.ore,.7)):col=mel(col,(.018,.013,.010),np.exp(-(np.sqrt((lx-a)**2+(np.abs(ly)-b)**2+(lz-c)**2)/ra)**4)*pe*q)
        lv=mel(np.broadcast_to(A(.42,.15,.12),(n_,3)),(.13,.03,.028),ss(.40,.18,lx));col=mel(col,lv*(.8+.4*f2)[:,None],ss(.3,.7,gu));col*=(1-.32*np.clip(-dep/(.0062*e),0,1)*(1-te)*pe)[:,None]
        return col,dep,np.clip(.8*co+.8*mb+.5*te,0,1)*pe,np.clip(.8*te+.35*mb,0,1)
    return f
def cou_vrai(s,LO,cou,xa,xb,xf,k=.05,l=.82):                     # cou mesuré à sa vraie taille à travers la loupe : pas de bourrelet là où la tête grossit ; il s'efface après xf
    i0,i1=np.searchsorted(s.ax[0],(xa,xb));X=[q.ravel() for q in np.meshgrid(s.ax[0][i0:i1],s.ax[1],s.ax[2],indexing='ij')];q=LO(np.stack(X,1).astype(np.float32));g=1+(LO.k-1)*LO.w(np.stack(X,1));xs,zs,rs=zip(*cou);r=np.interp(q[:,0],xs,rs)
    d=(np.hypot(q[:,1]/l,q[:,2]-np.interp(q[:,0],xs,zs))-r)*l*g+.75*np.maximum(X[0]-xf,0)+.75*np.maximum(xs[0]-X[0],0);s.mix((slice(i0,i1),slice(None),slice(None)),d.astype(np.float32).reshape(i1-i0,len(s.ax[1]),len(s.ax[2])),k,CHAIR)
