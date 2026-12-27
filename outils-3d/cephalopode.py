# Le corps d'une ammonite, posé dans la loge de n'importe quelle coquille : manteau, tête, yeux, entonnoir, dix bras. Dérivé de asteroceras.py. Tout est supposé (parties molles presque inconnues) ; aucune ventouse.
# Mêmes os que les autres ammonites : coquille > corps > tete > bras0a_G… (3d/ammonite.js). Repère du corps : x vers l'avant, z vers la spire, y sur le côté ; unité : le centimètre
from pieces import *
def corps(a,O,MO,SC,K,centre,teintes,graine=5,bras=1.,retrait=(0,-.13,-.26),fond=1.):     # O : milieu de l'ouverture ; MO : avant, côté, haut en lignes ; SC : taille ; centre(t) : milieu de la loge, t en tours ; retrait : trois points de la loge qui fixent le cercle où le corps glisse
    CHAIR,PALE,SOMBRE,OCRE,NUIT=teintes;H=np.random.default_rng(graine);mo=lambda p:(O+SC*np.asarray(p,float)@MO)*K;loc=lambda P:(P/K-O)@MO.T/SC
    class Pose:
        def __init__(s,f,c):s.f,s.c=f,A(1,c,1);s.L,s.per=f.L*K*SC,f.per*K*SC
        def __call__(s,u,v):return mo(s.f(u,v)*s.c)
        def normale(s,u,v):return s.f.normale(u,v)*s.c@MO
    def pose(f,nu,nv,os_,peau,sym=False,**k):
        ile=None
        for c in((1,-1) if sym else (1,)):
            o=os_ if isinstance(os_,str) else (lambda u,X,c=c:{(b[:-2]+'_D' if c<0 and b.endswith('_G') else b):w for b,w in os_(u,loc(X)*A(1,c,1)).items()})
            j=a.piece(Pose(f,c),nu,nv,o,lambda u,v,X,n:(lambda q,r:(q,r*K*SC))(*peau(u,v,loc(X),n@MO.T)),ile=ile,**k);ile=j if ile is None else ile
    p0,p1,p2=[centre(t).astype(float) for t in retrait];q,r=p1-p0,p2-p0;n=np.cross(q,r);PIV=p0+(np.cross(n,q)*(r@r)+np.cross(r,n)*(q@q))/(2*(n@n));AXE=n/np.linalg.norm(n)*(1 if np.cross(n,p0-PIV)@(p1-p0)>0 else -1)      # cercle le plus proche de la loge ; tourner autour de AXE fait rentrer
    tr=lambda w:[round(float(x),3) for x in(w[0],w[2],-w[1])];print('BROUILLON js axe',tr(AXE),'f',tr(MO[0]),'h',tr(MO[2]),'l',tr(MO[1]),'rayon',round(float(np.linalg.norm(p0-PIV)),2))
    a.os('coquille',(0,0,0),(0,0,.3));a.os('corps',PIV*K,(PIV+A(0,0,2.))*K,'coquille');a.os('tete',mo((.1,0,0)),mo((1.9,0,0)),'corps')
    ce=lambda t:loc(centre(t)*K)
    def p_chair(k):
        def f(u,v,P,n):
            N1,N2,N3=fbm(P*1.4,4,k),fbm(P*6,3,k+2),fbm(P*21,2,k+4);h=n[:,2];c=mel(np.broadcast_to(CHAIR,(len(u),3)),SOMBRE,ss(.42,.66,N1)*.65*ss(-.4,.5,h));c=mel(c,PALE,ss(.1,-.75,h+.3*(N2-.5))*.75);d,t=centres(P*4.,k+5,.9);g=ss(.40,.24,d);c=mel(c,NUIT,g*(t<.5)*.6*ss(-.5,.3,h));c=mel(c,PALE,g*(t>.80)*.55);pl=np.abs(np.sin(P[:,0]*8+2*N1+np.arctan2(P[:,2],P[:,1])))
            c=mel(c,PALE,ss(.55,.25,P[:,0])*.35);return c*(.66+.68*N2)[:,None]*(.84+.32*N3)[:,None],.034*g*(t<.5)+.018*(N2-.5)+.011*(N3-.5)-.011*(1-pl)*ss(1.1,.4,P[:,0])
        return f
    TE=[(*ce(-.15*fond),0,0),(*ce(-.145*fond),.62,.56),(*ce(-.12*fond),.86,.86),(*ce(-.07*fond),1.00,1.02),(.02,0,.02,1.10,1.10),(.35,0,.0,1.12,1.13),(.70,0,-.02,1.04,1.07),(1.10,0,0,.98,1.00),(1.55,0,.04,.94,.96),(2.00,0,.04,.86,.88),(2.40,0,.02,.72,.74),(2.68,0,.0,.52,.54),(2.80,0,.0,.24,.25),(2.82,0,0,0,0)]
    melC=lambda x0,x1:(lambda u,P:(lambda k:{'corps':1-k,'tete':k})(ss(x0,x1,P[:,0])))
    pose(Tube(TE),26,26,melC(.2,1.1),p_chair(20),dens=1.3)
    EY=A(1.55,.90,.26);DY=A(.16,.96,.20)/np.linalg.norm(A(.16,.96,.20));niv=lambda c,d,r,P:((P-c)@d)/r;RO=.34
    # à droite, la peinture reçoit des points en miroir : les deux côtés partagent la texture du côté gauche
    def p_oeil(u,v,P,n):q=niv(EY,DY,RO,P);g=np.arctan2(P[:,2]-EY[2],P[:,0]-EY[0]);c=mel(np.broadcast_to(A(.40,.27,.08),(len(u),3)),A(.09,.035,.012),.55*np.abs(np.sin(g*17))+.3*ss(.90,.80,q));c=mel(c,NUIT*.4,ss(.945,.955,q));return mel(c,NUIT,ss(.76,.70,q)),0*u
    def p_paup(u,v,P,n):c,r=p_chair(33)(u,v,P,n);q=niv(EY-DY*.12,DY,.49,P);return mel(mel(c,PALE,ss(.60,.82,q)*.5),NUIT,ss(.88,.95,q)*.8),r
    pose(boule(EY-DY*.12,DY,.49,.80),12,20,'tete',p_paup,sym=True,dens=1.4);pose(boule(EY+DY*.03,DY,RO),14,20,'tete',p_oeil,sym=True,dens=3.,mat='oeil')
    EN=[(.5,0,-.78,.28,.18),(.85,0,-.86,.40,.26),(1.25,0,-.93,.38,.28),(1.7,0,-.98,.30,.26),(2.05,0,-1.01,.24,.23),(2.20,0,-1.02,.26,.25),(2.25,0,-1.022,.22,.21),(2.26,0,-1.023,.12,.12),(2.262,0,-1.024,0,0)]
    def p_ent(u,v,P,n):c,r=p_chair(41)(u,v,P,n);c=mel(c,PALE,.35+0*u);return mel(c,NUIT,ss(2.235,2.26,P[:,0])*.95),r
    pose(Tube(EN),16,16,melC(.2,1.1),p_ent,dens=1.1)
    def p_bras(l,d):                                                         # face interne claire et plissée
        dd=A(0,math.cos(d),math.sin(d))
        def f(u,v,P,n):
            N1,N2,N3=fbm(P*1.8,3,50),fbm(P*7,3,51),fbm(P*22,2,52);di=ss(.25,.75,-(n@dd));an=np.sin(u*l*2*np.pi/.15+.5*n[:,1]);c=mel(np.broadcast_to(CHAIR,(len(u),3)),SOMBRE,ss(.4,.65,N1)*.65);c=mel(c,OCRE,ss(.55,1,u)*.35);e,q=centres(P*4.6,9,.9);g=ss(.40,.25,e);c=mel(c,NUIT,g*(q<.5)*.55);c=mel(c,PALE,di*.85);c=mel(c,SOMBRE,di*ss(.2,-.9,an)*.45)
            return c*(.66+.68*N2)[:,None]*(.86+.28*N3)[:,None],.018*di*an*(1-.6*u)+.020*g*(q<.5)*(1-di)+.012*(N2-.5)
        return f
    for i,d in enumerate((78,42,6,-30,-64)):
        d=math.radians(d);c,s=math.cos(d),math.sin(d);l=(.90,1.,1.05,1.,.88)[i]*bras;w=H.uniform(-.14,.14,4);RR=lambda t:.42+.85*t-.16*t*t+.07*math.sin(t*5+i)
        Q=[(2.25+4.0*l*t,RR(t)*.92*c+w[0]*t*t,.02+RR(t)*s+w[1]*math.sin(t*3.1)*t-.16*t*t,q,q*.92) for t,q in((0,.15),(.06,.25),(.15,.245),(.3,.212),(.45,.176),(.6,.140),(.75,.100),(.88,.063),(.96,.036),(.995,.016),(1.,0))]
        t=Tube(Q,large=(0,-s,c));P=lambda k,c_:mo(A(*[np.interp(k,t.S,t.D[:,j]) for j in range(3)])*A(1,c_,1))
        for g,c_ in(('_G',1),('_D',-1)):a.os(f'bras{i}a{g}',P(.05,c_),P(.48,c_),'tete');a.os(f'bras{i}b{g}',P(.48,c_),P(1.,c_),f'bras{i}a{g}')
        pose(t,20,10,lambda u,P,i=i:{'tete':1-ss(.03,.20,u),f'bras{i}a_G':ss(.03,.20,u)*(1-ss(.36,.60,u)),f'bras{i}b_G':ss(.36,.60,u)},p_bras(4.2*l,d),sym=True,dens=1.)
