# Poissons à nageoires charnues et à tête plate, posés au fond (Tiktaalik, Laccognathus). Même bouche que epineux.py ; la tête suit un contour vu de dessus.
from cuirasses import *
import epineux
class Plat(Cuir):
    # contour : demi-largeur de la tête vue de dessus [(x, y)], du coin de la bouche au bout du museau ; bosses(x,y,haut) : relief ajouté, haut vaut 1 dessus et -1 dessous
    def __init__(s,*a,contour=(),bosses=None,**k):
        s.R=None;s.bosses=None;super().__init__(*a,**k);X=max(p[0] for p in a[0]);r=np.linspace(0,.999,200);C=np.array(sorted(contour));w=np.interp(s.xc+r*(X-s.xc),C[:,0],C[:,1])/(float(s.lar(s.xc))*(1-r**(2/s.ex))**(s.ex/2));s.R=(r,w/w[0],X-s.xc);s.bosses=bosses
    def surf(s,u,v):
        P=super().surf(u,v)
        if s.R:P[:,1]*=np.where(u<s.ub,np.interp((P[:,0]-s.xc)/s.R[2],s.R[0],s.R[1]),1.)
        if s.bosses:
            up=np.where((v%1>.25)&(v%1<.75),1.,-1.);t=np.clip((u-s.ua)/(s.ub-s.ua),0,1);y=P[:,1];n=np.stack([0*y,y*7,up],1);n/=np.linalg.norm(n,axis=1,keepdims=True);P=P+n*(s.bosses(P[:,0],y,up)*np.where(u<s.ub,ss(.02,.22,t)*(u>s.ua),1.)*ss(.02,.10,np.abs(np.sin(2*np.pi*(v-.25)))))[:,None]
        return P
    def cote(s,x,y):                                                         # ici : point du dessus de la tête le plus proche de (x,y)
        U,Q=[m.ravel() for m in np.meshgrid(np.linspace(s.ua*1.02,s.u_de(x-.1),500),np.linspace(.255,.499,240))];P=s(U,Q);i=np.argmin((P[:,0]-x)**2+(P[:,1]-y)**2);return P[i],s.normale(U[i:i+1],Q[i:i+1])[0]
VP=np.unique(np.r_[0,np.linspace(.012,.238,17),.246,.254,np.linspace(.262,.488,19),.5]);VP=np.unique(np.r_[VP,1-VP])
def rig2(a,c,xm,xb,cou,Q,bras=None,pelvis=None):                                       # xm : milieu du tronc (pivot) ; xb : bassin ; cou ; Q : coupures de la queue, de l'avant vers l'arrière
    z=lambda x:float(c.mil(x));p=lambda x:(x,0,z(x));a.os('bassin',p(xm),p(xb));a.os('tronc',p(xm),p(cou),'bassin');a.os('tete',p(cou),(c.xc+.07,0,z(c.xc)),'tronc');a.os('machoire',(c.xc,0,c.zm),(c.xc+.06,0,c.zm-.01),'tete');B=[xb,*Q,c.xf]
    for i in range(4):a.os(f'queue{i+1}',p(B[i]),p(B[i+1]),f'queue{i}' if i else 'bassin')
    if bras:a.os('bras',*bras,'tronc',sym=True);a.os('pelvis',*pelvis,'bassin',sym=True)
    w=chaine([c.xf-.1,*Q[::-1],xb,xm,cou,.7],['queue4','queue3','queue2','queue1','bassin','tronc','tete'])
    def corps(u,P):
        d=w(P[:,0]);t=(u-c.ua)/(c.ub-c.ua);d['tete']=np.where(u<c.ub,1.,d['tete']);[d.__setitem__(k,np.where(u<c.ub,0,z)) for k,z in list(d.items()) if k!='tete'];v=np.tile(VP,len(u)//len(VP));m=((v<.25)|(v>.75))*np.where(u<c.ub,1-.5*ss(.45,1.,t),.5*ss(c.xc-.045,c.xc,P[:,0]));d={k:z*(1-m) for k,z in d.items()};d['machoire']=m;return d
    return w,corps
def ecailles(s,q,rond=True,R=1.5):                                           # écailles qui se chevauchent vers l'arrière : s rangées, q colonnes -> distance au bord libre, tirage, écart au milieu
    e=np.full(len(s),-1.);al=0*s;dd=0*s;b=np.floor(s)-2
    for i in range(5):
        r=b+i;c=q+.5*(r%2);d=(c%1)-.5;l=np.clip(np.abs(d)/.58,0,1);z=r+R*(np.sqrt(1-l*l) if rond else 1-.86*l)-s;m=(e<0)&(z>=0);e=np.where(m,z,e);al=np.where(m,(np.sin(r*12.9898+np.floor(c)*78.233)*43758.5)%1,al);dd=np.where(m,d,dd)
    return np.maximum(e,0),al,dd
def p_charnu(c,dos,flanc,ventre,tache,clair,motif,xt,N=60,k=.17,rond=True,fosses=150.,creux=.0011,lim=-.15,pal=GUEULE,plus=None,rel=.0013,nue=None):
    # nue=(grains, plis, sillons) : peau humide d'amphibien au lieu des écailles
    # corps en écailles, tête en os ciselé sous une peau fine ; xt : arrière du crâne ; k : longueur des écailles par rapport à la largeur du corps
    X=np.linspace(c.xf,.5,900);G=np.r_[0,np.cumsum(1/(k*np.maximum(.55*c.lar(np.minimum(X,c.xc))+.012,.010))[1:]*np.diff(X))]
    def peau(u,v,P,n):
        x,y,z=P.T;N0,N1,N2,N3=fbm(P*A(6,10,10),3,2),fbm(P*A(20,26,26),4,5),fbm(P*95,3,3),fbm(P*380,2,4);xx=np.maximum(x,c.xf);hh=np.where(u<c.ub,(z-c.zm)/(c.haut(c.xc)-c.zm),(z-c.mil(xx))/(np.where(z>c.mil(xx),c.haut(xx)-c.mil(xx),c.mil(xx)-c.bas(xx))+1e-4));h=.45*n[:,2]+.55*np.clip(hh,-1.1,1.1)
        q=mel(np.broadcast_to(ventre*1.,(len(u),3)),flanc,ss(-.30,.22,h-lim+.35*(N1-.5)));q=mel(q,dos,ss(.10,.85,h+.6*(N0-.5)));q=mel(q,tache,motif(P,h,N1,N2)*ss(-.30,.15,h));q=mel(q,clair,ss(.60,.74,fbm(P*A(48,60,60),3,21))*ss(-.4,.1,h)*.30)
        e,al,dd=ecailles(np.interp(-x,-X[::-1],(G[-1]-G)[::-1]),v*N,rond);ec=ss(xt+.004,xt-.010,x)*(u>c.ub);bo=ss(.0,.16,e);st=.5+.5*np.cos(dd*2*np.pi*7);f=ss(1.35,.15,e)
        qe=q*(1+.34*(al-.5)+.20*(f-.5)+.10*(st-.5)*f)[:,None];qe=mel(qe,clair,(al>.90)*.22*ss(-.3,.2,h));qe=mel(qe,NUIT,(1-bo)*.62);re=rel*(bo*(.45+.55*f)+.10*st*f)
        if nue:qe,re=grenue(q,P,clair,h,x,c,nue)
        d,t=centres(P*A(1,1,1)*fosses,17,.9);cr=ss(.44,.12,d);qo=q*(1.06+.16*(t-.5))[:,None];qo=mel(qo,NUIT,cr*.38);qo=mel(qo,clair,ss(.44,.62,d)*.16*ss(-.4,.4,h));ro=-creux*cr+.0010*(fbm(P*A(60,60,60),3,45)-.5);q=mel(qo,qe,ec);r=ro*(1-ec)+re*ec
        L=np.abs(z-c.mil(xx)-.10*(c.haut(xx)-c.mil(xx)));li=ss(.0024,.0008,L)*ec*ss(.35,.6,np.abs(n[:,1]));q=mel(q,NUIT,li*.35);r=r-.0005*li
        X_,Z_=x-c.xc-.003,z-c.zm;d_=np.hypot(X_,Z_);pl=np.abs(fbm(np.stack([d_*80,np.arctan2(Z_,X_)*3,0*x],1),2,51)-.5);k_=np.exp(-(d_/.022)**2)*(u>c.ua)*ss(.75,.95,np.abs(y)/c.lar(c.xc));q=mel(q,NUIT,ss(.07,.0,pl)*k_*.5);r=r*(1-k_)-.0008*ss(.14,.0,pl)*k_
        if plus:q,r=plus(q,r,u,v,P,n,h,N2)
        w=ss(c.ua*1.02,c.ua*.94,u);t_=(u-c.ua)/(c.ub-c.ua);q=mel(q,flanc*.8+clair*.12,ss(.16,.03,np.abs(t_))*.55);q=mel(q,NUIT,ss(.022,.0,np.abs(t_))*.65);q=mel(q,pal,w);q=mel(q,NUIT,ss(c.ua*.45,c.ua*.1,u)*.85);return np.clip(q,0,1)*(.70+.40*N2+.20*N3)[:,None],r*(1-w)
    return peau
def p_lobe(dos,ventre,clair,N,rangs,rond=True):                              # bras charnu couvert d'écailles, dessous plus pâle
    def peau(u,v,P,n):
        N1,N2=fbm(P*40,3,7),fbm(P*200,3,8);e,al,dd=ecailles(u*rangs,v*N,rond);bo=ss(0,.16,e);f=ss(1.35,.15,e);q=mel(np.broadcast_to(ventre*1.,(len(u),3)),dos,ss(-.45,.25,n[:,2]+.6*(N1-.5)));q=q*(1+.30*(al-.5)+.18*(f-.5))[:,None];q=mel(q,clair,(al>.92)*.2);q=mel(q,NUIT,(1-bo)*.40);return q*(.70+.60*N2)[:,None],.0010*bo*(.45+.55*f)
    return peau
def dents(a,c,V0,l,r,crocs=(),retrait=.93,teinte=A(.72,.64,.48)):                        # petites dents coniques le long des lèvres, visibles gueule ouverte ; crocs : {(côté, rang): agrandissement}
    I=[];crocs=dict(crocs)
    def p(u,v,P,n):return mel(np.broadcast_to(teinte*.8,(len(u),3)),teinte*1.3,ss(.1,.7,u)),0*u
    for g,o in((1,'tete'),(-1,'machoire')):
        for i,t in enumerate(V0):
            v=.25+g*t;b=c(np.array([c.ua*(retrait if g>0 else .93)]),np.array([v]))[0]-A(0,0,0);d=A(-.10,-.22*(1-abs(t)*4*.9),-g*1.);m=crocs.get((g,i),1.);L,R=l*m,r*(1+.55*(m-1));b=b+A(0,0,g*.002)
            I.append(a.piece(Tube([(*b,R,R*.85),(*(b+d*L*.5),R*.62,R*.55),(*(b+d*L*.95+A(-.12,0,0)*L),0,0)]),4,7,o,p,sym=True,dens=2.5,ile=I[0] if I else None,ombre=lambda u:.2+0*u))
def p_rayons(dessus,dessous,bord,clair,n=34,motif=None):                     # éventail de rayons articulés, clairs sur une membrane plus sombre, bord usé ; écailles à la base
    def peau(u,v,P,no):
        k=(1-np.cos(2*np.pi*v))/2;N1,N2,N3=fbm(P*30,3,7),fbm(P*120,3,8),fbm(P*420,2,9);q=(k+.025*(N1-.5)*u)*n;f=np.abs(q%1-.5)*2;ra=ss(.85,.25,f);ar=np.abs(((u*30+.5*(np.floor(q)%2)))%1-.5)*2;w=ss(-.35,.35,no[:,2]+.5*(N1-.5)) if abs(no[:,2]).mean()>.25 else 0*u+1
        c=mel(np.broadcast_to(dessous*1.,(len(u),3)),dessus,w);c=mel(c*.62,c*.98+clair*.22,ra);c=c*(1-.22*ss(.75,1.,ar)*ra*ss(.12,.3,u))[:,None];c=mel(c,bord,ss(.62,1.10,.60*k+.55*u+.6*(N1-.5))*.70)
        if motif is not None:c=mel(c,bord,motif(P)*.6)
        return c*(.62+.46*N2+.30*N3)[:,None],.0016*ra*(1-.35*u)-.0004*ss(.75,1.,ar)*ra
    return peau
def queue(haut,bas,ep):                                                      # voile de queue d'une seule pièce, autour de la fin du corps : profils (x,z) du dessus et du dessous, de l'avant vers la pointe
    H,B=[cat([(x,z,0) for x,z in q],24).astype(float)[::-1] for q in(haut,bas)];x0,x1=haut[0][0],haut[-1][0]
    def f(u,v):x=x0+(x1-x0)*(1-(1-u)**1.35);h,b=np.interp(x,H[:,0],H[:,1]),np.interp(x,B[:,0],B[:,1]);s=np.cos(2*np.pi*v);g=(h-b)/2;return np.stack([x,ep*np.sin(2*np.pi*v)*(1-.55*s*s)*np.minimum(1,g/(ep*2.5)),(h+b)/2+g*s],1)
    n=Nappe(f,abs(x1-x0),2.1*max(h[1]-b[1] for h,b in zip(haut,bas)),(.5,.25,(0,1,0)));return n
def p_queue(c,dos,flanc,bord,clair,pas=.0042,motif=None):
    def peau(u,v,P,no):
        x,y,z=P.T;m=c.mil(np.maximum(x,c.xf));N1,N2,N3=fbm(P*30,3,7),fbm(P*120,3,8),fbm(P*420,2,9);d=np.abs(z-m);q=(x+d*1.05+.004*(N1-.5))/pas;f=np.abs(q%1-.5)*2;ra=ss(.85,.25,f);ar=np.abs((d/.0052+.5*(np.floor(q)%2))%1-.5)*2;g=np.abs(np.cos(2*np.pi*v))
        k=mel(np.broadcast_to(flanc*1.,(len(u),3)),dos,ss(-.02,.03,z-m));k=mel(k*.76,k*.98+clair*.22,ra);k=k*(1-.22*ss(.75,1.,ar)*ra)[:,None];k=mel(k,bord,ss(.70,1.05,g+.5*(N1-.5))*.65)
        if motif is not None:k=mel(k,bord,motif(P)*.6)
        return k*(.62+.46*N2+.30*N3)[:,None],.0014*ra*(1-.5*g)
    return peau

# ---------- premiers vertébrés à pattes (Acanthostega, Ichthyostega)
def grenue(q,P,clair,h,x,c,nue):                                             # petits grains serrés, plis fins en travers du corps, sillons réguliers des flancs
    g,pl,si=nue;d,t=centres(P*g,23,.9);b=ss(.52,.12,d);M=fbm(P*A(34,34,34),3,61);f=np.abs(fbm(P*A(75,13,13),3,62)-.5);f=ss(.055,.0,f)*pl;s=.5+.5*np.cos(2*np.pi*x/.030+.8*(M-.5));s=ss(.55,1.,s)*si*ss(.95,.3,np.abs(h))
    k=q*(.90+.16*b+.22*(t-.5)+.30*(M-.5)-.13*s)[:,None];k=mel(k,clair,(t>.93)*b*.30*ss(-.4,.2,h));k=mel(k,NUIT,f*.38);return k,.00042*b-.0008*f-.0011*s
def p_patte(dos,ventre,tache,clair,motif,g=230.,plis=()):                    # même peau sur les pattes et les doigts ; plis : hauteurs u des articulations
    def peau(u,v,P,n):
        N1=fbm(P*40,3,7);N2=fbm(P*200,3,8);d,t=centres(P*g,23,.9);b=ss(.52,.12,d);q=mel(np.broadcast_to(ventre*1.,(len(u),3)),dos,ss(-.55,.20,n[:,2]+.7*(N1-.5)));q=mel(q,tache,motif(P)*ss(-.4,.2,n[:,2]));f=0*u
        for p,e in plis:f=f+ss(.60,1.,.5+.5*np.cos((u-p)/e*2*np.pi*2.5+2*(N1-.5)))*np.exp(-((u-p)/e)**2)
        q=q*(.90+.16*b+.22*(t-.5))[:,None];q=mel(q,clair,(t>.93)*b*.25);q=mel(q,NUIT,np.minimum(f,1)*.35);return q*(.72+.56*N2)[:,None],.00040*b-.0010*np.minimum(f,1)
    return peau
def patte(a,noms,par,P,ie,iw,centre,doigts,PL,web=.55,large=(1,0,0),nu=34,nv=20,ex=2.1,ep=.0012,sol=None,PM=None):
    # P : stations (x,y,z,demi-largeur,demi-épaisseur) de l'épaule à la paume ; ie, iw : rangs du coude et du poignet ; doigts : [(angle en degrés, 0 devant et 90 dehors, longueur, rayon)] ; sol : hauteur du dessous des doigts
    q=[A(*p[:3]) for p in P];C=A(*centre);am=math.radians(np.mean([d[0] for d in doigts]));Lm=max(d[1] for d in doigts);a.os(noms[0],q[0],q[ie],par,sym=True);a.os(noms[1],q[ie],q[iw],noms[0],sym=True);a.os(noms[2],q[iw],C+A(math.cos(am),math.sin(am),0)*Lm,noms[1],sym=True)
    T=Tube(P,large=large,ex=ex);ax=T.axe(np.linspace(0,1,400))[0][:,:3];U=[np.linspace(0,1,400)[np.argmin(np.linalg.norm(ax-q[i],axis=1))] for i in(ie,iw)]
    def os_(u,X):e=ss(U[0]-.10,U[0]+.10,u);m=ss(U[1]-.07,U[1]+.05,u);k=ss(U[0]*.05,U[0]*.75,u);return {par:1-k,noms[0]+'_G':k*(1-e),noms[1]+'_G':k*e*(1-m),noms[2]+'_G':k*e*m}      # la racine reste prise dans le corps
    a.piece(T,nu,nv,os_,PL([(U[0],.085),(U[1],.05)]),sym=True,dens=1.15,ombre=lambda u:.3+.7*ss(U[0]*.4,U[0]*1.1,u));I=None;M=noms[2]+'_G';z0=C[2]
    H=lambda r,l,R:z0+(sol+R*.55-z0)*ss(.15,.95,r/l)+.10*l*np.sin(np.clip(r/l,0,1)*np.pi)*.55
    for g,l,R in doigts:
        g=math.radians(g);c,s=math.cos(g),math.sin(g);st=[(C[0]+c*l*k,C[1]+s*l*k,float(H(l*k,l,R)),R*w,R*w*.80) for k,w in((.12,.75),(.30,1.05),(.42,.92),(.55,1.04),(.68,.86),(.80,.96),(.90,.80),(.965,.50),(1.,0))]
        i=a.piece(Tube(st,large=(-s,c,0)),15,8,M,PL([(.33,.05),(.62,.05)]),sym=True,dens=1.25,ile=I);I=i if I is None else I
    if web:                                                                  # membrane tendue entre les doigts, bord en festons
        G=np.radians([d[0] for d in doigts]);Ld=[d[1] for d in doigts];o=np.argsort(G);G,Ld=G[o],np.array(Ld)[o];Rm=np.mean([d[2] for d in doigts])
        def f(u,v):
            k=(1-np.cos(2*np.pi*v))/2;g=G[0]+(G[-1]-G[0])*k;l=np.interp(g,G,Ld);j=np.interp(g,G,np.arange(len(G)));r=l*(.10+(web-.10)*u)*(1-.22*u*np.sin(np.pi*(j%1)));return np.stack([C[0]+np.cos(g)*r,C[1]+np.sin(g)*r,H(r,l,Rm)+np.sin(2*np.pi*v)*ep*(1-.6*u)],1)
        a.piece(Nappe(f,Lm*web,2*Lm*web*float(G[-1]-G[0]),(.5,.25,(0,0,1))),8,2*(4*len(G)),M,PM or PL([]),sym=True,dens=1.1)
