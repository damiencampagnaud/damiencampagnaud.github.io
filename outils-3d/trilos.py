# Trilobites en plaques séparées : tête, segments articulés qui se recouvrent, queue ; pattes à deux branches. Construits sur une longueur de 1 (avant en +.5), sur une moitié puis en miroir.
# Une espèce = un objet de réglages (voir trilobite.py) : contours, lobe central, bouclier, yeux, couleurs.
from pieces import *
from types import SimpleNamespace
SEUIL=.80                                                                    # part de la texture pour le dessus ; le reste pour le dessous
def loin(P,Q):                                                               # distance à une ligne brisée
    a,b=Q[:-1],Q[1:];d=np.full(len(P),9.)
    for p,q in zip(a,b):e=q-p;t=np.clip(((P-p)@e)/(e@e+1e-12),0,1);d=np.minimum(d,np.linalg.norm(P-p-t[:,None]*e,axis=1))
    return d
def lisse(P,n=3):                                                            # arrondit les angles d'une ligne brisée
    P=np.array(P,float)
    for _ in range(n):P=np.concatenate([P[:1],np.stack([.75*P[:-1]+.25*P[1:],.25*P[:-1]+.75*P[1:]],1).reshape(-1,2),P[-1:]])
    return P
profil=lambda x,y:lisse(np.stack([x,y],1)).T
class Ligne:                                                                 # la même, lue dans une grille (rapide)
    def __init__(s,Q,n=420):s.x=np.linspace(-.62,.62,n);s.y=np.linspace(-.02,.46,n//2);X,Y=np.meshgrid(s.x,s.y,indexing='ij');s.d=loin(np.stack([X.ravel(),Y.ravel()],1),np.array(Q,float)).reshape(X.shape)
    def __call__(s,x,y):
        i=np.clip((x-s.x[0])/(s.x[1]-s.x[0]),0,len(s.x)-1.001);j=np.clip((np.abs(y)-s.y[0])/(s.y[1]-s.y[0]),0,len(s.y)-1.001);a,b=i.astype(int),j.astype(int);f,g=i-a,j-b;d=s.d
        return d[a,b]*(1-f)*(1-g)+d[a+1,b]*f*(1-g)+d[a,b+1]*(1-f)*g+d[a+1,b+1]*f*g-.0012
class Plaque:                                                                # u : du milieu vers le bord ; v : de l'avant vers l'arrière dessus, puis retour dessous
    def __init__(s,W,avant,arriere,haut,ep=.007,rentre=None,sol=.05):s.W,s.av,s.ar,s.haut,s.ep,s.rentre,s.sol=W,avant,arriere,haut,ep,rentre,sol;s.L=W*1.15;s.per=float(max(avant(np.zeros(1))-arriere(np.zeros(1))))/SEUIL*1.05
    def plan(s,u,v):
        y=s.W*np.sin(np.clip(u,0,1)*np.pi/2);t=np.where(v<=SEUIL,v/SEUIL,1-(v-SEUIL)/(1-SEUIL));t=.5-.5*np.cos(np.pi*np.clip(t,0,1))*(.55+.45*np.abs(np.cos(np.pi*np.clip(t,0,1))));a,b=s.av(y),s.ar(y);x=a+(b-a)*t;return x,(y*s.rentre(x) if s.rentre else y),t
    def __call__(s,u,v):
        x,y,t=s.plan(u,v);z=s.haut(x,y,t);k=np.where(v<=SEUIL,0,np.sin(np.pi*np.clip((v-SEUIL)/(1-SEUIL),0,1))**.5);return np.stack([x,y,z-(s.ep+.32*np.maximum(z-s.sol,0))*k],1)
    def normale(s,u,v,e=3e-3):
        u=np.clip(u,.004,.996);v=np.clip(v,.004,.996);n=np.cross(s(u+e,v)-s(u-e,v),s(u,v+e)-s(u,v-e));n/=np.linalg.norm(n,axis=1,keepdims=True)+1e-15;n=n*np.where((n[:,2]>0)==(v<=SEUIL),1,-1)[:,None]
        m=u<.03;n[m,1]*=(u[m]/.03);return n/np.linalg.norm(n,axis=1,keepdims=True)
forme=lambda r:r[0]+.35*r[1]                                                 # les sillons fins vont surtout dans la texture : le maillage reste lisse
def bosse(x,c,l):return np.exp(-((x-c)/l)**2)
def trilobite(E,OUT,TX):
    a=Animal(E.nom);xc,xp,n=E.xc,E.xp,E.n;B=np.linspace(xc,xp,n+1);p=B[0]-B[1];Z0=E.z0
    dome=lambda d:E.dome*np.clip(1-(1-np.clip(d/E.pente,0,1))**2,0,1)**.82;w=lambda x:np.interp(x,*E.large);ax=lambda x:np.interp(x,*E.axe);lobe=lambda y,r:np.clip(1-(y/np.maximum(r,1e-4))**2,0,1)**.80
    # os : une chaîne de cinq, la tête puis le thorax et la queue
    # enroule=(hauteur des charnières, longueur du levier) : une articulation par segment, et un levier invisible qui soulève la boule (voir calymene.py)
    en=getattr(E,'enroule',None);OT,OQ=('corps00','corps%02d'%(n+1)) if en else ('corps0','corps4');N=np.linspace(xc-.01,xp,4);plus_t,plus_s,plus_q=[getattr(E,k,None) for k in('plus_t','plus_s','plus_q')]
    if en:
        zh=en[0];a.os('leve1',(xc-en[1],0,zh),(xc,0,zh));a.os('leve2',(xc,0,zh),(xc+.04,0,zh),'leve1');a.os('corps00',(xc,0,zh),(.46,0,zh),'leve2')
        for i in range(n+1):a.os('corps%02d'%(i+1),(B[i],0,zh),(B[i+1] if i<n else -.48,0,zh),'corps%02d'%i)
    else:
        a.os('corps0',(xc-.01,0,Z0+.05),(.46,0,Z0+.05),'')
        for i in range(1,5):h=N[i-1];q=N[i] if i<4 else -.48;a.os('corps%d'%i,(h,0,Z0+.05),(q,0,Z0+.05),'corps%d'%(i-1))
    ef=getattr(E,'efface',(1,1,1))                                          # sillons du lobe central plus ou moins effacés : tête, thorax, queue
    osx=lambda x:OT if x>=xc else 'corps%02d'%(1+min(n,int((xc-x)/p))) if en else 'corps%d'%min(4,1+int((xc-.01-x)/(N[0]-N[1])+.02))
    def chair(P,k,u=None):                                                   # couleur et grain communs de la carapace
        P=P*E.grain;N1,N2,N3=fbm(P*A(9,13,13),4,k),fbm(P*34,3,k+4),fbm(P*130,2,k+7);c=np.broadcast_to(E.fond,(len(P),3)).copy();c=mel(c,E.sombre,ss(.42,.58,N1)*.85);c=mel(c,E.clair,ss(.58,.72,fbm(P*A(20,26,26),3,k+9))*.55);return c,N1,N2,N3
    def fini(c,r,N2,N3,P,v,k):
        d,t=centres(P*E.grain*210,k,.9);gr=ss(.42,.18,d);c=mouchete(c,P*E.grain,70,E.nuit,E.clair,k+2,.8);c=c*(.58+.84*N2)[:,None]*(.74+.52*N3)[:,None]*(.92+.16*gr)[:,None];des=v>SEUIL;c=np.where(des[:,None],E.sombre*(.7+.6*N2)[:,None],c);return c,np.where(des,0,r+.0012*(N2-.5)+.0008*(N3-.5)+E.granule*gr)
    # ---- tête
    T_=np.linspace(0,np.pi/2,60);BORD=[(E.xg+(.5-E.xg)*math.cos(t)**(2/E.ex),E.W*math.sin(t)**(2/E.ex)) for t in T_]+E.flanc;Dt=Ligne(BORD);yb=np.array([b[1] for b in BORD[:60]]);xb=np.array([b[0] for b in BORD[:60]]);avant=lambda y:np.interp(y,yb,xb)
    gl=lambda x:np.interp(x,*E.glab);xg0=E.glab[0][-1];sut=Ligne(E.suture);ex_,ey_,el,ew,cs=E.oeil
    def rel_t(x,y,D):                                                        # relief : grandes formes, puis sillons
        g=lobe(y,gl(x))*ss(xg0,xg0-.045,x);oc=ss(xc+.030,xc+.022,x);z=E.hg*g;f=-.010*ef[0]*bosse(y,gl(x),.010)*ss(xg0+.01,xg0-.02,x)-.007*ef[0]*bosse(x,xg0+.004,.012)*(y<gl(np.full_like(x,xg0))*1.1+.02)
        z=z+E.rebord*bosse(D,E.lb*.42,E.lb*.5);f=f-E.sillon*bosse(D,E.lb,E.lb*.28);r=(x-E.arr(y));f=f-.008*bosse(r,E.sp,.008)*ss(.02,.05,y)*ss(E.W*.98,E.W*.80,y)-.007*bosse(x,xc+.036,.006)*(y<gl(x)*1.02)
        for c in E.sg:f=f-.0055*bosse(x-.5*(y-gl(x)),c,.0065)*ss(.35,.7,y/gl(x))*(y<gl(x)*1.03)
        dx,dy=(x-ex_)*cs[0]+(y-ey_)*cs[1],-(x-ex_)*cs[1]+(y-ey_)*cs[0];q=(dx/el)**2+(dy/ew)**2;z=z+E.ho*np.sqrt(np.clip(1-q*.62,0,1))
        if E.crete:t=np.clip((y-gl(x))/(ey_-.02-gl(x)+1e-4),0,1);z=z+.006*bosse(x,E.crete+(ex_+.012-E.crete)*t,.007)*(y>gl(x)*.95)*(y<ey_)
        return plus_t(x,y,D,z,f) if plus_t else (z,f)
    haut_t=lambda x,y,t:Z0+dome(Dt(x,y))+forme(rel_t(x,y,Dt(x,y)))
    te=Plaque(E.W,avant,E.arr,haut_t,.006,E.rentre,Z0)
    def p_tete(u,v,P,n_):
        x,y=P[:,0],P[:,1];D=Dt(x,y);c,N1,N2,N3=chair(P,3);z,f=rel_t(x,y,D);c=mel(c,E.or_,ss(E.lb*1.0,E.lb*.6,D)*.65);c=mel(c,E.nuit,ss(-.002,-.008,f)*.65);c=mel(c,E.or_,lobe(y,gl(x))*ss(xg0,xg0-.05,x)*.28);s=sut(x,y);li=ss(.0030,.0008,s)*(D>.002);c=mel(c,E.nuit,li*.75);ve=np.abs(np.sin(np.arctan2(y-ey_*.6,x-ex_+.05)*46+3*N1))*ss(E.lb*1.3,E.lb*2.2,D)*(y>gl(x)*1.2);c=mel(c,E.sombre,ve*.22);return fini(c,-.0014*li+.75*f+.0006*ve+.0012*(N1-.5),N2,N3,P,v,5)
    vt=np.r_[np.linspace(0,SEUIL,E.nt+1),SEUIL+.03,.90,.97,1];a.piece(te,np.linspace(0,1,E.nu+1),vt,OT,p_tete,sym=True,dens=1.5)
    def p_lobule(u,v,P,n_):c,N1,N2,N3=chair(P,3);c=mel(c,E.or_,ss(-.2,.9,n_[:,2])*.30);c=mel(c,E.nuit,ss(.15,-.35,n_[:,2])*.7);return fini(c,.0012*(N1-.5),N2,N3,P,0*v,5)
    for x,y,r_,m in getattr(E,'lobules',()):a.piece(boule((x,y,float(haut_t(np.array([x]),np.array([y]),0)[0])+r_*m),(1,.2,0),r_,1.08),16,22,OT,p_lobule,sym=True,dens=1.5)
    # yeux : lobe et surface à facettes en croissant
    zo=float(haut_t(np.array([ex_]),np.array([ey_]),0)[0]);co=lambda k:(ex_+k*el*.92*cs[0],ey_+k*el*.92*cs[1]+ew*(.62-.55*k*k),zo-.006-.006*k*k)
    if E.yeux:a.piece(Tube([(*co(k),r*ew*.74,r*getattr(E,'hoe',E.ho*.80)) for k,r in((-1.,0),(-.94,.45),(-.7,.85),(-.35,1.),(0,1.05),(.35,1.),(.7,.85),(.94,.45),(1.,0))],large=(0,1,0)),14,10,OT,facettes(E.teinte,E.reflet,620,E.nuit),sym=True,dens=1.8,mat=E.yeux)
    # ---- segments
    def segment(i):
        xm=(B[i]+B[i+1])/2;W=float(w(xm));A_=float(ax(xm));bi=lambda y,k=E.biais*(.15+1.25*i/(n-1)):k*np.clip((y-A_)/(W-A_),0,1.1)**2;s_=lambda y:y/W
        av=lambda y:B[i]+p*(.34 if not en else .34+.46*(1-ss(A_,A_*1.25,y)))*(1-ss(A_,W*.75,y)*.5)-bi(y)-p*E.pointe*ss(.78,1.,s_(y))**1.6;ar=lambda y:B[i+1]-p*.06-bi(y)+p*E.arrondi*ss(.86,1.,s_(y))**2
        def rel(x,y):t=(B[i]-bi(y)-x)/p;pl=ss(A_*1.02,A_*1.02+.02,y);z=E.ha*lobe(y,A_)+.0085*ss(-.3,1.,t)-.012*ss(.0,-.30,t);f=-.0085*ef[1]*bosse(y,A_,.009)-.0095*bosse(t,.42+.10*s_(y),.15)*pl*ss(.95,.80,s_(y))-.007*bosse(t,.12,.09)*(1-pl);z,f=plus_s(t,y,A_,W,pl,z,f) if plus_s else (z,f);return z,f,t,pl
        haut=lambda x,y,t:Z0+dome(W-y)+forme(rel(x,y))
        def peau(u,v,P,n_):
            x,y=P[:,0],P[:,1];z,f,t,pl=rel(x,y);c,N1,N2,N3=chair(P,3);c=mel(c,E.or_,ss(.62,.90,t)*(1-ss(.96,1.02,t))*.50*(.4+N2));c=mel(c,E.or_,(1-pl)*ss(.15,.5,t)*.25);c=mel(c,E.or_,ss(.90,.97,s_(y))*.5);c=mel(c,E.nuit,ss(-.003,-.0085,f)*.62);c=mel(c,E.nuit,ss(.98,1.03,t)*.8);tub=E.tubercule*bosse(t,.62,.12)*bosse(y,0,.010);return fini(c,.75*f+tub+.0010*(N1-.5),N2,N3,P,v,5)
        a.piece(Plaque(W,av,ar,haut,.004,None,Z0),np.r_[np.linspace(0,.42,6),.5,.6,.7,.8,.88,.94,.98,1],np.r_[np.linspace(0,SEUIL,10),SEUIL+.05,.93,1],osx(xm),peau,sym=True,dens=1.35);return haut,bi,W,A_
    SG=[segment(i) for i in range(n)]
    # ---- queue
    Wq=E.Wq;Lq=B[-1]+.5;QB=[(xp+E.qa-(xp+E.qa+.5)*math.sin(t)**(2/E.exq),Wq*math.cos(t)**(2/E.exq)) for t in np.linspace(0,np.pi/2,60)];enc=lambda y:E.encoche*np.exp(-(y/.05)**2);QB=[(x+enc(y),y) for x,y in QB];Dq=Ligne(QB);qy=np.array([b[1] for b in QB])[::-1];qx=np.array([b[0] for b in QB])[::-1];arq=lambda y:np.interp(y,qy,qx);aq=lambda x:np.interp(x,*E.axq);x1=E.axq[0][0]
    avq=lambda y:xp+p*.30-E.biais*np.clip((y-.05)/(Wq-.05),0,1)**2-(p*.30+max(0,-E.qa-E.biais)*1.)*ss(.8,1.,y/Wq)**2
    def rel_q(x,y,D):
        q=lobe(y,aq(x))*ss(x1-.004,x1+.03,x);t=(xp-x)/(xp-x1);z=E.ha*.92*q*(1-.35*np.clip(t,0,1))-E.plat*ss(E.lbq*1.25,E.lbq*.75,D)+.002*bosse(D,.004,.006);f=-.008*ef[2]*bosse(y,aq(x),.008)*(x>x1)-.006*ef[2]*bosse(x,x1,.010)*(y<aq(np.full_like(x,x1+.03)))
        an=np.sin(np.clip(t,0,1)*np.pi*E.nq);an=ss(.80,1.,np.abs(np.cos(np.clip(t,0,1)*np.pi*(E.nq+1))))*(t>.05)*(t<.80);f=f-E.rq*an*(y<aq(x));an2=np.arctan2(np.maximum(y-aq(x)*.6,0),np.maximum(x-x1+.02,1e-3));cote=ss(.6,1.,np.sin(an2*E.nc))*ss(aq(x)*1.1,aq(x)*1.1+.02,y)*ss(E.lbq*.9,E.lbq*1.5,D);f=f-E.rc*cote;return plus_q(x,y,D,t,z,f) if plus_q else (z,f)
    hq=lambda x,y,t:Z0+dome(Dq(x,y))+forme(rel_q(x,y,Dq(x,y)))
    def p_queue(u,v,P,n_):
        x,y=P[:,0],P[:,1];D=Dq(x,y);z,f=rel_q(x,y,D);c,N1,N2,N3=chair(P,3);c=mel(c,E.or_,ss(E.lbq*1.1,E.lbq*.7,D)*.60);c=mel(c,E.or_,lobe(y,aq(x))*(x>x1)*.25);c=mel(c,E.nuit,ss(-.0015,-.007,f)*.6);te_=ss(.55,1,np.sin(D*900))*ss(E.lbq,E.lbq*.8,D);c=mel(c,E.sombre,te_*.25);return fini(c,.75*f+.0004*te_+.0010*(N1-.5),N2,N3,P,v,5)
    a.piece(Plaque(Wq,avq,arq,hq,.008,None,Z0),np.linspace(0,1,E.nu-3),np.r_[np.linspace(0,SEUIL,E.ntq+1),SEUIL+.02,SEUIL+.05,.90,.95,.98,1],OQ,p_queue,sym=True,dens=1.4)
    # ---- dessous : corps mou, pattes à deux branches, antennes
    def p_mou(u,v,P,n_):N2=fbm(P*40,3,60);an=np.sin(P[:,0]*2*np.pi/p);return mel(np.broadcast_to(E.patte,(len(u),3)),E.nuit,.35+.3*ss(.2,1,an))*(.7+.6*N2)[:,None],.0012*an
    wc=chaine([-.6,*B[::-1],.5],['corps%02d'%i for i in range(n+1,-1,-1)]) if en else chaine([-.6,float(N[3]),float(N[2]),float(N[1]),float(N[0]),.5],['corps4','corps3','corps2','corps1','corps0']);a.piece(Tube([(-.44,0,Z0+.006,0,0),(-.43,0,Z0+.006,.02,.010),(xp,0,Z0+.010,float(ax(xp))*1.2,.020),(0,0,Z0+.014,float(ax(0.))*1.25,.026),(xc,0,Z0+.014,float(ax(xc))*1.3,.028),(.36,0,Z0+.010,.055,.020),(.40,0,Z0+.008,0,0)]),26,10,lambda u,P:wc(P[:,0]),p_mou,dens=.6)
    ile=ilb=None;XL=np.r_[np.linspace(xc+.17,xc+.02,4),(B[:-1]+B[1:])/2-p*.1,np.linspace(xp-.02,xp-.02-getattr(E,'pq',.026)*(E.npq-1),E.npq)]
    def p_patte(u,v,P,n_):
        f=(u*7)%1;N2=fbm(P*60,3,70);c=mel(np.broadcast_to(E.patte,(len(u),3)),E.clair,ss(.3,.8,f)*.35);c=mel(c,E.nuit,np.maximum(ss(.90,.98,f),ss(.08,0,f))*.75);return mel(c,E.nuit,ss(.8,1.,u)*.5)*(.7+.6*N2)[:,None],-.0010*np.maximum(ss(.92,1.,f),ss(.06,0,f))
    def p_branche(u,v,P,n_):la=np.abs(np.sin(u*95));return mel(np.broadcast_to(E.branchie,(len(u),3)),E.nuit,(1-la)*.7),.0010*la
    for i,x in enumerate(XL):
        W=float(w(x)) if xp<=x<=xc else E.W*.93 if x>xc else float(np.interp(x,qx[np.argsort(qx)],qy[np.argsort(qx)]));A_=float(ax(np.clip(x,xp,xc)))*(.9 if x>=xp else .7);k=np.clip(W/float(w(0.)),.45,1.05);dx=.030*(x-.05)/.3;q_=x<xp;W2=max(W*(.90 if q_ else .985),A_+.05)
        if q_ and x<-.36:A_=min(A_,W*.6);W2=W*.64;dx=max(dx,-.449-x)          # sous le bout de la queue : pattes courtes, qui ne dépassent pas derrière
        par=osx(x);nm='patte%02d'%i
        b=A(x,A_*.8,Z0+.004-.010*q_);Q=[(b,1.05),(A(x+dx*.3,A_+(W2-A_)*.28,Z0+.014*k-.022*q_),1.),(A(x+dx*.6-.004,A_+(W2-A_)*.55,Z0+.006*k-.020*q_),.86),(A(x+dx-.012,A_+(W2-A_)*.80,Z0*.50),.66),(A(x+dx-.022,W2,Z0*.10),.40),(A(x+dx-.026,W2+.012,-.001),.12),(A(x+dx-.0262,W2+.0124,-.002),0)]
        t=Tube([(*q,.0092*r*k,.0112*r*k) for q,r in Q],large=(1,0,0),prof=lambda u,th,C:1+.16*((u*7)%1)**1.5-.06);a.os(nm,tuple(b+A(0,.01,0)),tuple(Q[4][0]),par,True);wp=lambda u,P,par=par,nm=nm:{par:1-ss(.02,.18,u),nm+'_G':ss(.02,.18,u)};j=a.piece(t,16,6,wp,p_patte,sym=True,dens=1.2,ile=ile);ile=j if ile is None else ile
        if x>xp and W>A_+.05:c0=A(x-.004,A_+.012,Z0+.012);c1=A(x-.030,A_+(W-A_)*.78,Z0+.010*k);t=Tube([(*(c0+(c1-c0)*q),.021*r,.0016*(r>0)) for q,r in((0,.0),(.03,.5),(.2,.95),(.5,1.),(.8,.75),(.97,.3),(1.,0))],large=(1,0,-.25));j=a.piece(t,9,6,wp,p_branche,sym=True,dens=.9,ile=ilb);ilb=j if ilb is None else ilb
    def p_ant(u,v,P,n_):r=np.sin(u*2*np.pi*44);return mel(mel(np.broadcast_to(E.patte,(len(u),3)),E.clair,.25+0*u),E.nuit,ss(.2,1,-r)*.55+.3*u),.0006*r
    q=[(.42,.045,Z0+.002),(.49,.060,Z0+.004),(.56,.085,Z0+.022),(.64,.125,Z0+.040),(.72,.180,Z0+.042),(.785,.245,Z0+.026)];t=Tube([(*c,r,r) for c,r in zip(q,(.0066,.0062,.0052,.0042,.0032,.0018))]+[(.788,.248,Z0+.025,0,0)],large=(0,0,1));a.os('antenne1',q[0],q[2],OT,True);a.os('antenne2',q[2],q[5],'antenne1',True);a.piece(t,30,7,lambda u,P:{OT:1-ss(.05,.2,u),'antenne1_G':ss(.05,.2,u)*(1-ss(.35,.55,u)),'antenne2_G':ss(.35,.55,u)},p_ant,sym=True,dens=1.6)
    if hasattr(E,'ajoute'):E.ajoute(SimpleNamespace(**locals()))                 # pièces propres à l'espèce : tours des yeux, épines (voir erbenochile.py)
    print('pattes',len(XL));fabrique(a,OUT,TX,rough=E.rough,ech=E.taille)
