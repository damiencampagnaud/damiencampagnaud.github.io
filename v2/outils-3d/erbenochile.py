# Erbenochile erbeni, 4 cm (taille estimée). Relevé sur les photos de Commons : E. erbeni (Houston DSC01508 ; Erbenochile_erbeni ; Erbenochile_eye, gros plan des lentilles) et E. issoumourensis, espèce soeur (face, profil, arrière).
# 11 segments ; yeux en tours, 35 files de lentilles (560 par oeil), auvent au sommet, dessus creusé et ouvert vers l'intérieur ; joues prolongées en pointes ; une épine par anneau ; petits piquants sur la bande arrière des côtes ;
# côtes finies en pointe, 11 paires d'épines à la queue et une au milieu. Pattes, antennes et couleurs supposées.
import sys,os
OUTILS,OUT,TX=sys.argv[-3],sys.argv[-2],int(sys.argv[-1]);sys.path[:0]=[os.path.dirname(os.path.abspath(__file__)),OUTILS]
from trilos import *
rond=lambda q:np.sqrt(np.clip(1-q*q,0,1))
def tete(x,y,D,z,f):                                                         # devant de la glabelle gonflé, anneau de la nuque
    d=np.hypot((x-.405)/.090,y/.142);z=np.maximum(z,.066*np.clip(1-d*d,0,1)**.5);f=f-.012*bosse(d,1.06,.08)*(x>.33);m=y<E.glab_(x);z=z+.012*rond((x-.192)/.022)*m;return z,f-.010*bosse(x,.222,.006)*m
def anneau(t,y,A_,W,pl,z,f):                                                 # anneaux en boudin ; côtes : sillon profond, bande arrière relevée
    b=rond((t-.52)/.50)*(t>0);return z+(1-pl)*.010*b+pl*.009*rond((t-.68)/.30)*ss(1.,.85,y/W)-.017*ss(.80,1.05,t)+.007*ss(.0,-.3,t),f+.0035*pl*bosse(t,.42+.10*y/W,.15)*ss(.95,.8,y/W)
def bout(x,y,D,t,z,f):                                                       # queue : onze côtes en éventail, qui s'arrêtent au bord lisse
    aq=E.axq_(x);an=np.arctan2(np.maximum(y-aq*.6,0),np.maximum(x+.478,1e-3))*7.;g=ss(aq*1.08,aq*1.08+.014,y)*ss(E.lbq*.85,E.lbq*1.35,D);return z+.005,f-.0085*g*(.5+.5*np.cos(2*np.pi*an))**1.3
class E:
    nom='erbenochile';taille=4.;xc=.171;xp=-.250;n=11;z0=.050;W=.362;xg=.205;ex=2.1;dome=.100;pente=.24;grain=1.1;efface=(1.,1.,1.)
    large=((-.26,-.16,-.04,.08,.18),(.212,.254,.280,.286,.280));axe=((-.26,-.12,0,.18),(.062,.080,.090,.094));glab=profil(*((.16,.20,.24,.30,.37,.43,.470,.488),(.094,.088,.080,.096,.122,.134,.116,.085)));glab_=staticmethod(lambda x:np.interp(x,*E.glab))
    arr=staticmethod(lambda y:.171-.030*ss(.09,.125,y)-.175*ss(.268,.362,y)**1.25);rentre=staticmethod(lambda x:1-.075*np.clip((.21-x)/.24,0,1)**1.7);flanc=[(.10,.357),(.03,.348),(-.03,.336)]
    suture=lisse([(.488,.02),(.470,.110),(.400,.140),(.345,.150),(.325,.215),(.270,.262),(.225,.275),(.205,.315),(.195,.352)])
    oeil=(.250,.178,.100,.085,(1.,0.));ho=.022;crete=0;hg=.030;ha=.026;lb=.020;rebord=.003;sillon=.004;sp=.022;sg=(.252,.300,.345)
    biais=.030;pointe=.55;arrondi=.10;tubercule=0;Wq=.198;qa=-.012;exq=1.75;encoche=0;axq_=staticmethod(lambda x:np.interp(x,*E.axq));axq=profil(*((-.470,-.455,-.40,-.25),(.010,.022,.040,.060)));lbq=.026;plat=.006;nq=11;rq=.0050;nc=1;rc=0;npq=5;pq=.032;nu=32;nt=34;ntq=24
    plus_t,plus_s,plus_q=staticmethod(tete),staticmethod(anneau),staticmethod(bout);yeux=None
    granule=.0006;fond,sombre,clair,or_,nuit=A(.120,.092,.046),A(.036,.030,.024),A(.36,.28,.14),A(.44,.25,.080),A(.010,.009,.008);patte,branchie=A(.15,.095,.055),A(.22,.11,.08);rough=.68
    @staticmethod
    def ajoute(k):
        a,OT,Z0=k.a,k.OT,k.Z0;h=lambda x,y,f=k.haut_t:float(f(np.array([x]),np.array([y]),0)[0])
        # ---- yeux
        cx,cy=E.oeil[:2];zp=h(cx,cy);PU=(0,.60,.635,.665,.70,1)
        def tour(u,ph,plus=0.):
            c,s=np.cos(ph),np.sin(ph);inn=(1-c)/2;H=.158*(1-.40*ss(.50,1.,inn));t=np.interp(u,PU,(0,.93,.945,.965,1.,1.));q=np.interp(u,(.70,1),(1,0));av=np.interp(u,PU,(0,0,.9,1.,.75,0))*.015*(1-ss(.55,.85,inn))
            r=q+0*u;pied=.055*inn**2*(1-t)**2+.014*(1-t)**5;rx,ry=.077*r+pied+av+plus,.068*r+pied+av+plus;x=cx+s*rx-.004*t;y=cy+c*ry+.012*t;zb=k.haut_t(x,y,0)-.010
            zt=np.where(u<=.70,zb+(zp+H-zb)*t,zp+H*q**2+.095*(1-q**2));return np.stack([x,y,zt],1)
        def p_tour(u,v,P,n_):
            c,N1,N2,N3=k.chair(P,3);inn=(1-np.cos(2*np.pi*(v+.5)))/2;c=mel(c,E.or_,ss(.625,.655,u)*ss(.76,.70,u)*(1-ss(.6,.85,inn))*.75);c=mel(c,E.sombre,ss(.74,.95,u)*.45);return k.fini(c,.0014*(N1-.5),N2,N3,P,0*v,5)
        a.piece(Nappe(lambda u,v:tour(u,2*np.pi*(v+.5)),.34,.50,(.3,.5,(0,1,0))),np.r_[np.linspace(0,.60,7),.617,.635,.65,.665,.683,.70,.76,.84,.92,1],30,OT,p_tour,sym=True,dens=1.5)
        AR=math.radians(138);NF,NL=35,16
        def p_lentilles(u,v,P,n_):                                           # 35 files de 16 lentilles rondes, décalées d'une demi-lentille d'une file à l'autre
            X=u*(NF+1)-.5;i=np.floor(X);Y=v*(NL+1.5)-.5-.5*(i%2);j=np.floor(Y);d=np.hypot((X-i-.5)*1.02,(Y-j-.5)*.92);ok=(i>=0)*(i<NF)*(j>=0)*(j<NL);b=rond(d/.47)*ok
            c=mel(np.broadcast_to(A(.030,.024,.018),(len(u),3)),A(.150,.070,.020),b*.9);c=mel(c,A(.46,.27,.09),b*ss(.30,.0,np.hypot(X-i-.5,Y-j-.66))*.75);return c,.0034*b
        a.piece(Nappe(lambda u,v:tour(.045+.545*np.clip(v,0,1),(u*2-1)*AR,.0016),.36,.15,(.5,.5,(0,1,0))),32,7,OT,p_lentilles,sym=True,dens=3.4,mat='oeil')
        # ---- épines
        def p_ep(u,v,P,n_):N2=fbm(P*60,3,80);c=mel(np.broadcast_to(E.fond,(len(u),3)),E.or_,ss(.0,.45,u));c=mel(c,E.clair*1.25,ss(.55,1.,u)*.8);return c*(.62+.76*N2)[:,None],.0008*(N2-.5)
        ile={}
        def epine(pts,os_,nu,nv,sorte,sym):
            j=a.piece(Tube([(*c,r,r) for c,r in pts],large=(0,1,0) if sorte=='dos' else (0,0,1)),nu,nv,os_,p_ep,sym=sym,dens=1.3,ile=ile.get(sorte),ombre=lambda u:.3+0*u);ile.setdefault(sorte,j)
        def dos(x,z,l,os_):epine([(A(x,0,z-.012),.0125),(A(x-.03*l,0,z+.10*l),.0100),(A(x-.16*l,0,z+.48*l),.0066),(A(x-.42*l,0,z+.84*l),.0034),(A(x-.55*l,0,z+.97*l),.0014),(A(x-.56*l,0,z+.975*l),0)],os_,8,7,'dos',False)
        x=.186;dos(x,h(x,0),.085,OT)
        for i,(haut,bi,W,A_) in enumerate(k.SG):
            H=lambda x,y:float(haut(np.array([x]),np.array([y]),0)[0]);X=lambda y,t:k.B[i]-float(bi(np.float64(y)))-t*k.p;o=k.osx((k.B[i]+k.B[i+1])/2)
            x=X(0,.62);dos(x,H(x,0),.095+.045*min(i,7)/7,o)
            for j,y in enumerate(np.linspace(A_+.026,W*.93,9)):              # piquants des côtes, un peu irréguliers
                y=y+.007*math.sin(i*5.3+j*3.1);x=X(y,.72);z=H(x,y);l=.0115+.0045*math.sin(i*3.3+j*7.1);n=A(-.55,.30+.4*y/W,.80);n/=np.linalg.norm(n);b=A(x,y,z);epine([(b-n*.004,.0046),(b+n*l*.45,.0027),(b+n*l,0)],o,2,4,'piquant',True)
            y=W*.90;x=X(y,.62)-k.p*.25;q=.6+.4*i/10;b=A(x,y,H(x,y)-.006);epine([(b+A(.016,-.018,-.004),.004),(b,.0115),(A(x-.020,W+.004,Z0-.002),.0105),(A(x-.020-.040*q,W+.020,Z0-.012),.0070),(A(x-.020-.085*q,W+.026,Z0-.020),.0030),(A(x-.020-.100*q,W+.026,Z0-.022),0)],o,7,6,'cote',True)
        epine([(A(.050,.332,Z0-.010),.003),(A(.005,.329,Z0+.003),.0105),(A(-.030,.323,Z0+.004),.0115),(A(-.070,.311,Z0-.002),.0062),(A(-.104,.299,Z0-.010),.0010),(A(-.105,.2985,Z0-.010),0)],OT,6,6,'cote',True)      # bout de la joue
        hq=lambda x:float(k.hq(np.array([x]),np.array([0.]),0)[0])
        for i in range(4):x=E.xp-.012-.030*i;dos(x,hq(x),.105-.022*i,k.OQ)
        for i in range(12):                                                  # queue : 11 paires, et une au milieu
            an=(i+.35)/11.35*math.pi/2 if i<11 else math.pi/2;c,s=math.cos(an)**(2/E.exq),math.sin(an)**(2/E.exq);x0=E.xp+E.qa;b=A(x0-(x0+.5)*s,E.Wq*c,Z0+.004);u=A(-.60-.40*math.sin(an),.62*math.cos(an)**1.3,0);u/=np.linalg.norm(u);l=.090-.030*i/11
            epine([(b-u*.034-A(0,0,.004),.003),(b-u*.018+A(0,0,.003),.0085),(b+u*.010,.0085),(b+u*l*.55-A(0,0,.008),.0050),(b+u*l*.93-A(0,0,.016),.0018),(b+u*l-A(0,0,.017),0)],k.OQ,7,6,'cote',i<11)
        # ---- tubercules de la glabelle
        H=np.random.default_rng(8);pts=[]
        while len(pts)<36:
            x,y=H.uniform(.275,.472),H.uniform(.008,.112)
            if y<E.glab_(x)-.026 and all(math.hypot(x-q[0],y-q[1])> .016 for q in pts):pts.append((x,y))
        def p_tub(u,v,P,n_):c,N1,N2,N3=k.chair(P,3);c=mel(c,E.or_,ss(.3,1.,n_[:,2])*.6);return k.fini(c,0*u,N2,N3,P,0*v,5)
        t0=None
        for x,y in pts:r=H.uniform(.0048,.0082);j=a.piece(boule((x,y,h(x,y)-r*.35),(1,.2,0),r),4,6,OT,p_tub,sym=True,dens=1.2,ile=t0);t0=j if t0 is None else t0
trilobite(E,OUT,TX)
