# Grands nageurs à peau nue, cuirassés ou non (Dunkleosteus, Titanichthys, Cladoselache). Même bouche que epineux.py.
# Les plaques d'os sont des polygones vus de profil (x,z), peints dans l'ordre sur le corps ; leurs bords donnent les jointures, le bombé et l'épaisseur de la cuirasse.
from epineux import *
from mathutils.kdtree import KDTree
def dedans(x,z,poly):
    r=np.zeros(x.shape,bool)
    for (x0,z0),(x1,z1) in zip(poly,poly[1:]+poly[:1]):
        m=(z0>z)!=(z1>z);r^=m&(x<(x1-x0)*(z-z0)/((z1-z0) if z1!=z0 else 1e-9)+x0)
    return r
def lisse2(P,n=8):return [tuple(q[:2]) for q in cat([(x,z,0) for x,z in P],n)]      # polyligne adoucie
class Cuir(Corps):
    # plaques : [(sorte, polygone)] ; sorte 1 = os, 2 = fente des ouïes, 3 = os pâle de la mâchoire ; ep : épaisseur de la cuirasse ; bombe : bombé de chaque plaque ; relief(x,z,si) : volume libre ajouté
    def __init__(s,*a,plaques=(),pente=0.,levre=0.,ep=.005,bombe=.004,creux=.010,relief=None,**k):
        s.G=None;s.relief=relief;s.pente=pente;s.levre=levre;s.ep,s.bombe,s.creux=ep,bombe,creux;super().__init__(*a,**k)
        if not plaques:return
        U=np.linspace(s.ua*.97,1,1500);V=np.linspace(0,.5,460);uu,vv=np.meshgrid(U,V,indexing='ij');P=s(uu.ravel(),vv.ravel());L=np.zeros(uu.size,int)
        for i,(k_,p) in enumerate(plaques):L[dedans(P[:,0],P[:,2],list(p))]=i+1
        L=L.reshape(uu.shape);P=P.reshape(uu.shape+(3,));T=np.array([0]+[k_ for k_,_ in plaques]);B=(T[L]==1)|(T[L]==3)
        def bords(M):
            R=[]
            for q in(0,1):A0,A1=(M[:-1],M[1:]) if q==0 else (M[:,:-1],M[:,1:]);P0,P1=(P[:-1],P[1:]) if q==0 else (P[:,:-1],P[:,1:]);m=A0!=A1;R.append((P0[m]+P1[m])/2)
            return np.concatenate(R)
        s.gU,s.gV=U[::2],V[::2];Q=P[::2,::2].reshape(-1,3)
        def dist(R):
            t=KDTree(len(R));[t.insert(p,i) for i,p in enumerate(R.tolist())];t.balance();return np.array([t.find(q)[2] for q in Q.tolist()]).reshape(len(s.gU),len(s.gV))
        s.dS,s.dE=dist(bords(L)),dist(bords(B));s.Lb,s.Ty=L[::2,::2],T;s.P1=P[::2,::2];s.G=1
    def lire(s,u,v):                                                         # -> sorte de plaque, numéro, distance à la jointure, distance signée au bord de la cuirasse
        v=np.minimum(v%1,1-v%1);a=np.clip((u-s.gU[0])/(s.gU[1]-s.gU[0]),0,len(s.gU)-1.001);b=np.clip(v/(s.gV[1]-s.gV[0]),0,len(s.gV)-1.001);i,j=a.astype(int),b.astype(int);f,g=a-i,b-j;bi=lambda M:(M[i,j]*(1-f)+M[i+1,j]*f)*(1-g)+(M[i,j+1]*(1-f)+M[i+1,j+1]*f)*g
        n=s.Lb[np.rint(a).astype(int),np.rint(b).astype(int)];k=s.Ty[n];os_=((s.Ty[s.Lb]==1)|(s.Ty[s.Lb]==3))*2.-1;return k,n,bi(s.dS),bi(s.dE*os_),bi((s.Ty[s.Lb]==2)*1.)
    def surf(s,u,v):
        P=super().surf(u,v)
        if s.pente:P[:,2]+=s.pente*np.maximum(P[:,0]-s.xc,0)*(u<s.ub)              # bouche qui descend vers l'arrière : les profils avant xc sont donnés sans cette pente
        if s.G is None and s.relief is None:return P
        x,y,z=P.T;xm=np.minimum(x,s.xc);zc=s.mil(xm);d=np.stack([np.maximum(x-s.xc,0)*1.,y,z-zc],1);d/=np.linalg.norm(d,axis=1,keepdims=True)+1e-9;h=0*x
        if s.G:k,n,dS,dE,fe=s.lire(u,v);h=s.ep*ss(-.002,.014,dE)+s.bombe*(1-np.exp(-dS/.022))*(dE>0)*ss(0,.012,dE)-s.creux*fe*ss(0,.010,dS)*(.25+.75*ss(.095,.045,z))
        if s.relief:h=h+s.relief(x,z,(z-zc),y)*ss(s.xf+.004,s.xf+.055,x)
        t=np.clip((u-s.ua)/(s.ub-s.ua),0,1);h=h*np.where(u<s.ub,ss(.04,.30,t)*(u>s.ua),1.)+s.levre*np.exp(-((t-.13)/.085)**2)*ss(.0,.05,t)*(u<s.ub);return P+d*h[:,None]
def aile(LE,TE,ep,cote=(0,1,0),base=1.6,n=20):                               # nageoire charnue : profil épais à l'avant, raccord évasé dans le corps
    F,B=[cat([tuple(p) for p in q],n).astype(float) for q in(LE,TE)];tF,tB=[np.r_[0,np.cumsum(np.linalg.norm(np.diff(q,axis=0),axis=1))] for q in(F,B)];tF,tB=tF/tF[-1],tB/tB[-1];nn=np.array(cote,float);nn/=np.linalg.norm(nn);I=lambda u,t,Q:np.stack([np.interp(u,t,Q[:,i]) for i in range(3)],1)
    def f(u,v):
        k=(1-np.cos(2*np.pi*v))/2;a,b=I(u,tF,F),I(u,tB,B);c=np.linalg.norm(b-a,axis=1);e=ep*(1-.80*u)*np.minimum(1,c/(ep*5))*(1+base*np.exp(-u/.07));return a+(b-a)*k[:,None]+nn*(np.sin(2*np.pi*v)*(1-.70*k)*e)[:,None]
    return Nappe(f,float(np.linalg.norm(np.diff(F,axis=0),axis=1).sum()),2.05*float(np.linalg.norm(I(np.linspace(0,1,40),tF,F)-I(np.linspace(0,1,40),tB,B),axis=1).max()),(.4,.2,nn))
levres=lambda c:(lambda u:.12+.23*ss(c.ua*.93,c.ua*1.05,u)+.65*ss(c.ub-.004,c.ub+.012,u))      # les dents ne laissent pas d'ombre peinte sur la mâchoire
US=lambda n:1-(1-np.linspace(0,1,n+1))**1.7                                  # tranches serrées vers la pointe
def p_aile(dessus,dessous,bord,rayons=46,grain=1.):                          # rayons fins sous la peau, bord arrière usé, dessous pâle ; dessus et dessous d'après la normale
    def peau(u,v,P,n):
        k=(1-np.cos(2*np.pi*v))/2;N1,N2,N3=fbm(P*14,3,7),fbm(P*70,3,8),fbm(P*300*grain,2,9);q=(k+.02*(N1-.5))*rayons;f=np.abs(q%1-.5)*2;ra=ss(1.,.2,f)*ss(.10,.35,u);w=ss(-.35,.35,n[:,2]+.5*(N1-.5)) if abs(n[:,2]).mean()>.25 else 0*u+1
        c=mel(np.broadcast_to(dessous*1.,(len(u),3)),dessus,w);c=c*(1-.20*ra*(.4+.6*k))[:,None];c=mel(c,bord,ss(.55,1.05,.55*k+.62*u+.5*(N1-.5))*.75);c=mel(c,bord*.6,ss(.985,.999,k)*.6);return c*(.66+.40*N2+.28*N3)[:,None],-.0006*ra*(1-.4*u)+.0004*N3
    return peau
def p_cuir(c,dos,flanc,ventre,sombre,os_=None,osc=None,pale=None,limite=0.,dents=.30,motif=None,plus=None,pal=GUEULE,chevrons=.030,tub=165.,os_ventre=0.,rayures=.30,grain=1.,ocre=None,plis=0.):
    # peau nue contre-ombrée, limite déchiquetée ; os : stries de croissance parallèles aux jointures, fines bosses, usure des bords
    def peau(u,v,P,n):
        x,y,z=P.T;N0,N1,N2,N3=fbm(P*A(5,9,9),3,2),fbm(P*A(16,26,26),4,5),fbm(P*95,3,3),fbm(P*380,2,4);B=np.broadcast_to
        hh=np.where(u<c.ub,(z-c.zm)/(np.where(z<c.zm,c.zm-c.bas(c.xc),c.haut(c.xc)-c.zm) if c.pente else c.haut(c.xc)-c.zm),(z-c.mil(x))/(np.where(z>c.mil(x),c.haut(np.maximum(x,c.xf))-c.mil(x),c.mil(x)-c.bas(np.maximum(x,c.xf)))+1e-4));h=.38*n[:,2]+.62*np.clip(hh,-1.1,1.1);h=h+(.35+.6*n[:,2]-h)*ss(c.xf+.12,c.xf+.03,x)
        g=h-limite+dents*(N1-.5)*2*.5+.10*(N2-.5);q=mel(B(ventre*1.,(len(u),3)),flanc,ss(-.05,.05,g));q=mel(q,dos,ss(.10,.85,h+.5*(N0-.5)))
        if motif is not None:q=mel(q,sombre,motif(P,h,N1,N2)*ss(-.05,.10,g))
        q=mel(q,ventre*.75,ss(.62,.80,N1)*ss(-.2,.5,h)*.10);ch=np.abs(((x+.55*np.abs(z-c.mil(x)))/chevrons)%1-.5)*2;ar=ss(.16,.0,x)*ss(.55,1.,ch)*ss(.95,.6,np.abs(hh))*(u>c.ub);q=q*(1-.09*ar)[:,None];gr,_=centres(P*A(210,260,260),9,.9);gr=ss(.45,.10,gr);q=q*(.94+.14*gr+.30*(N2-.5)+.22*(N1-.5))[:,None];r=.0006*N2+.0003*N3-.0004*ar+.00020*gr
        L=np.abs(z-c.mil(x)-.20*(c.haut(np.maximum(x,c.xf))-c.mil(x)));li=ss(.0026,.0008,L)*ss(.16,.10,x)*ss(-.26,-.20,x)*(u>c.ub)*ss(.35,.6,np.abs(n[:,1]));q=mel(q,sombre*.7,li*.40);r=r-.0006*li
        if c.G:
            k,nb,dS,dE,fe=c.lire(u,v);m=ss(-.0008,.0012,dE);al=((nb*12.9898+3.1)*4.137)%1;d,t=centres(P*tub,6,.9);bo=ss(.42,.12,d);st=np.sin(dS/.0052*2*np.pi/1.7+3*(N1-.5)+2.*(N0-.5));vi=ss(.018,.0,dS)
            o=mel(B(osc*1.,(len(u),3)),os_,ss(-.15,.55,h+.55*(N0-.5)));o=o*(.90+.20*al)[:,None];o=mel(o,sombre,ss(.52,.72,N1)*.40);o=mel(o,pale,bo*.07*grain*ss(-.3,.5,h)+vi*.16*(.4+N2*.8));o=o*(1+.030*st*ss(.004,.012,dS)*ss(.45,.65,N1)+.30*(N2-.5)+.18*(N0-.5))[:,None]
            if (k==3).any():o=mel(o,(pale*.52+ventre*.35)*(.75+.5*N2)[:,None],(k==3)*.75)
            if ocre is not None:o=mel(o,ocre,ss(.46,.70,fbm(P*A(17,22,22),4,41))*ss(-.1,.5,h)*.60);o=mel(o,sombre,ss(.50,.72,fbm(P*A(38,46,46),4,43))*.50);o=o*(.72+.56*fbm(P*A(70,70,150),3,44))[:,None];r=r+.0016*(fbm(P*A(55,80,80),4,45)-.5)
            if os_ventre:o=mel(o,ventre*.92,ss(.06,-.05,g)*os_ventre)
            sc=np.abs(fbm(np.stack([x*24+z*70,y*30,z*30-x*60],1),2,21)-.5);sr=ss(.012,.0,sc)*ss(.55,.70,fbm(P*11,2,23));o=mel(o,pale,sr*rayures);j=ss(.0026,.0006,dS)*m;o=mel(o,NUIT,j*.80);q=mel(q,o,m);r=r*(1-m)+m*(.0009*bo*grain+.00012*st*ss(.004,.012,dS)+.0016*N2*grain-.0019*ss(.0034,.0004,dS)-.0006*sr);q=mel(q,NUIT,ss(.006,.0,-dE)*(1-m)*.55);q=mel(q,NUIT,fe*(.10+.78*ss(.095,.045,z)))
        if plis:                                                              # plis de peau en éventail autour des coins de la bouche
            X_,Z_=x-c.xc-.004,z-c.zm;d_=np.hypot(X_,Z_);an=np.arctan2(Z_,X_);pl=np.abs(fbm(np.stack([d_*70,an*3.2,0*x],1),2,51)-.5);k_=np.exp(-(d_/.055)**2)*(u>c.ua)*plis;q=mel(q,NUIT,ss(.07,.0,pl)*k_*.6);r=r-.0016*ss(.14,.0,pl)*k_
        if plus:q,r=plus(q,r,u,v,P,n,h,N2)
        w=ss(c.ua*1.02,c.ua*.94,u);t_=(u-c.ua)/(c.ub-c.ua);q=mel(q,NUIT,ss(.05,.0,np.abs(t_))*.45);q=mel(q,pal,w);q=mel(q,NUIT,ss(c.ua*.45,c.ua*.1,u)*.85);return np.clip(q,0,1)*(.70+.40*N2+.20*N3)[:,None],r*(1-w)
    return peau
def p_os(c,g,clair,brun,long=.05):                                          # lames des mâchoires (g=1 haut, -1 bas) : racine brune, stries d'usure en hauteur, tranchant poli et plus gris
    def peau(u,v,P,n):
        x,y,z=P.T;s=g*(c.zm+c.pente*np.maximum(x-c.xc,0)-z)/long;N0,N1,N2,st=fbm(P*45,3,4),fbm(P*120,3,5),fbm(P*420,2,6),fbm(P*A(330,330,26),3,7)
        q=mel(np.broadcast_to(brun*1.,(len(u),3)),clair,ss(.02,.52,s+.34*(N1-.5)+.22*(st-.5)));q=mel(q,brun*1.4,ss(.44,.68,st)*.70*ss(1.1,.3,s));q=mel(q,clair*A(1.18,1.20,1.24),ss(.45,.95,s+.25*(N0-.5))*.55);q=mel(q,brun*.7,ss(.55,.75,N0)*.35)
        return np.clip(q,0,1)*(.72+.38*N2+.18*N1)[:,None],.0013*(st-.5)+.0007*N1
    return peau
def lame(c,g,t0,t1,k,bord,e,racine=.016,recul=.10):                   # lame d'os d'un seul tenant, le long de la mâchoire : bord [(t, hauteur)] de l'avant vers l'arrière, section en coin, tranchant au bout
    def f(u,v):
        t=t0+(t1-t0)*u;H=np.interp(-t,[-p[0] for p in bord],[p[1] for p in bord])
        F=c.F[0] if g>0 else c.F[1];lx,hy=float(F[0][0])-c.xc,float(c.lar(c.xc));X,Yy=lx*np.sin(t),hy*np.cos(t);n=np.stack([np.sin(t)/lx,np.cos(t)/hy],1);n/=np.linalg.norm(n,axis=1,keepdims=True);s=(1-np.cos(2*np.pi*v))/2;d=np.sin(2*np.pi*v)*e*(1-.94*s**1.25)*(.35+.65*np.minimum(ss(0,.10,u),ss(1,.86,u)));up=-racine+(racine+H)*s
        r=k-recul*np.maximum(up,0)/.06;return np.stack([c.xc+X*r+n[:,0]*d,Yy*r+n[:,1]*d,c.zm+c.pente*X*r-g*up],1)
    return Nappe(f,float(.10*abs(t1-t0)),.13,(.5,.25,(math.sin((t0+t1)/2),math.cos((t0+t1)/2),0)))
def p_gencive(teinte):                                                      # chair humide au pied des lames
    def peau(u,v,P,n):N1,N2=fbm(P*90,3,5),fbm(P*300,2,6);return teinte*(.55+.6*N1+.3*N2)[:,None],.0010*N1
    return peau
def longe(c,g,t,k=1.,z=0.):                                                 # point au bord de la mâchoire (g=1 haut, -1 bas) ; t : 0 au coin gauche, pi/2 devant
    F=c.F[0] if g>0 else c.F[1];lx,hy=float(F[0][0])-c.xc,float(c.lar(c.xc));return np.array([c.xc+lx*math.sin(t)*k,hy*math.cos(t)*k,c.zm+z+c.pente*lx*math.sin(t)*k])
