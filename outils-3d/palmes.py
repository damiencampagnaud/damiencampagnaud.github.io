# Outil commun aux reptiles nageurs à pattes palmées et long museau (Nothosaurus, Mesosaurus). Même méthode que plesiosaurus.py : sculptés à 3,2 m de long, tête grossie par la loupe puis réduite.
# Chaque animal donne ses mesures dans C, relevées sur une silhouette ou un squelette (x : 0 au bout de la queue, 3,2 au bout du museau).
from sauropode import *
from mosasaures import poly,signe,plan,lame
def construit(nom,C,OUT,H):
    U=.5;T=C['tete'];xt,zt=C['nuque'];k=C['loupe'];L=T['L']*k;xs=xt+.215;LO=Loupe((xt,0,zt),(xs,0,zt),k,xt-.485,xt+.015)
    s=Bete(-.05,xs+L*1.06,C['demi'],C['bas'],C['haut'],H,U);deux=(1,-1);corps,cou=C['corps'],C['cou'];BX,BT,BB,BW=[np.array(q) for q in zip(*corps)]
    s.chain([tb(*q) for q in corps],k=.03,n=6);s.chain([(x,0,z,r,l) for x,z,r,l in cou if x<cou[0][0]+.22],k=.04,n=5);tube(s,LO,cou,cou[0][0]+.03,xs+.35,xs+.05,k=.012)
    for y in deux:                                               # muscles du dos, épaules, bassin
        s.chain([(x,y*.30*np.interp(x,BX,BW),np.interp(x,BX,BT)-f_*np.interp(x,BX,BW),g_*np.interp(x,BX,BW)) for x,f_,g_ in C['dos']],k=.06)
        for c,r in C['masses']:s.ell((c[0],y*c[1],c[2]),r,k=.05)
    # ---------- pattes : bras, avant-bras, doigts longs réunis par une membrane
    for n,P,R,M in C['pattes']:
        d,L_,W_,D,e=M
        for y in deux:
            q=[(p[0],y*p[1],p[2]) for p in P];s.chain([(*q[0],R[0]),(*(A(*q[0])*.5+A(*q[1])*.5),R[1]),(*q[1],R[2]),(*(A(*q[1])*.6+A(*q[2])*.4),R[3]),(*q[2],R[4])],k=.035,n=5);s.membres.append((q,(R[0],R[1],R[2],R[2],R[3],R[4])))
            O,Uu,Vv,Ww=plan(q[2],(d[0],y*d[1],d[2]),(d[3],y*d[4],d[5]));bout=[]
            s.chain([(*(O-Uu*L_*.06),R[4]),(*(O+Uu*L_*.14),R[4]*1.02,1.15),(*(O+Uu*L_*.30),R[4]*.70,1.3)],k=.02,n=4)
            for i,(an,l,r) in enumerate(D):
                a=math.radians(an);v=W_*(1-2*i/(len(D)-1))*.5;f=lambda t,h=0:O+Uu*L_*(.16+t*l*math.cos(a))+Vv*(v*(1-.0*t)+L_*t*l*math.sin(a))+Ww*h;bout.append((f(1.)-O,a))
                s.chain([(*f(t),e*r*q_) for t,q_ in((-.08,1.25),(.14,1.),(.30,1.16),(.46,.88),(.60,1.04),(.74,.78),(.86,.86),(.99,.60))],k=.008,n=4)
                g=Uu*math.cos(a)+Vv*math.sin(a);s.griffes.append((n+'3'+('_G' if y>0 else '_D'),f(.97),g,L_*C.get('griffe',.10),e*.42,-Ww*.25*y))
            uv=lambda w:(float(w@Uu),float(w@Vv));Q=[uv(b*.93) for b,_ in bout];c=[(-.02*L_,W_*.42)]+[(Q[0][0]*.5,(Q[0][1]+W_*.45)/2*1.02)]
            for i,p in enumerate(Q):
                c.append(p)
                if i<len(Q)-1:c.append(((p[0]+Q[i+1][0])/2*.93,(p[1]+Q[i+1][1])/2*.97))      # bord creux entre deux doigts
            c+=[(Q[-1][0]*.5,(Q[-1][1]-W_*.45)/2*1.02),(-.02*L_,-W_*.42)];lame(s,O,Uu,Vv,c,e*C.get('voile',.40),.012,.62,.010)
    if C.get('crete'):lame(s,(0,0,0),(1,0,0),(0,0,1),C['crete'],.010,.03,.8,.03)
    # ---------- tête
    X_,TO,WI,LI=T['X'],T['TO'],T['WI'],T['LI'];t=Tete(s,(xs,0,zt+T['dz']),L,T['pente'],T['an'],T['charn']);t.machoires(X_,TO,WI,LI,T['J'],T['e'],T.get('coin',.20));w=lambda x:float(np.interp(x,X_,WI));h=lambda x:float(np.interp(x,X_,TO));ex,ey,ez,er=T['oeil']
    for y in deux:
        for P,kk in T['muscles']:t.ch([(x,y*a,z,r) for x,a,z,r in P],k=kk)
    naseaux(t,*T['narine']);t.oeil(ex,ey,ez,er)
    R0=np.random.default_rng(5)
    for y in deux:                                               # dents : (x, longueur, rayon, écart vers l'extérieur, avance) ; elles se croisent hors des lèvres, gueule fermée
        for x,l,r,o,v in T['dh']:s.dents.append(('tete',t.w(x,y*(t.lw(x)*.86),t.lz(x)+.004),t.R@A(v,y*o,-1),l*L*(.88+.24*R0.random()),r*L))
        for x,l,r,o,v in T['db']:q=t.lw(x)*(.95 if l>.06 else .80);a=t.w(x,y*q,t.jt(x)-.006,True);b=t.w(x+v,y*(q+o),t.jt(x)+.994,True);s.dents.append(('machoire',a,b-a,l*L*(.88+.24*R0.random()),r*L))
    s.chain([(*t.w(*p[:3]),p[3]*L,p[4]) for p in T['gorge']],k=.07*L)
    # ---------- os
    iv=lambda x,z:tuple(LO.inv((x,0,z))[0])
    for n,a,b,pa,r in C['os']:s.os(n,iv(*a),iv(*b),pa,r)
    s.os('tete',tuple(t.w(.0,0,.06)),tuple(t.w(.95,0,.02)),'cou3',.17*L);s.os('machoire',tuple(t.w(.05,0,-.050)),tuple(t.w(.92,0,-.030,True)),'tete',.08*L);s.os('mandibule',tuple(t.w(.14,.6*w(.14),-.050,True)),tuple(t.w(.85,.6*w(.85),-.028,True)),'machoire',.085*L,True);s.os('joue',tuple(t.w(.12,.7*w(.12),.07)),tuple(t.w(.92,.6*w(.92),.022)),'tete',.09*L,True)
    for n,P,R,M in C['pattes']:
        d=A(*M[0][:3]);d/=np.linalg.norm(d);a,b,c=[A(*p) for p in P];pa=C['attache'][n];s.os(n,tuple(a),tuple(b),pa,.075,True);s.os(n+'2',tuple(b),tuple(c),n,.065,True);s.os(n+'3',tuple(c),tuple(c+d*M[1]),n+'2',.085,True)
    SOM,MOY,FL,CLA,TAC=[A(*c) for c in C['couleurs']];cx,cz,cr,_=[np.array(q) for q in zip(*cou)];x0=cou[0][0]
    def peau_(V,N,mat):
        n_=len(V);W=LO(V);x,y,z=W.T;gu=mat[:,0];pe=1-gu;n=lambda q,oc=3,gr=1:fbm(W*q,oc,gr);lx,ly,lz=t.loc(V);te=ss(-.02,.10,lx);kc=ss(x0-.05,x0+.10,x);D,K,JO,JU,AT=reperes(s,V);mb=ss(1.9,1.2,D)*ss(.10,.45,np.where(K<1,K,1))*(1-te)
        ht=np.interp(x,BX,BT)*(1-kc)+kc*(np.interp(x,cx,cz)+np.interp(x,cx,cr));hb=np.interp(x,BX,BB)*(1-kc)+kc*(np.interp(x,cx,cz)-np.interp(x,cx,cr));h=(z-hb)/(ht-hb);h=h*(1-te)+te*(lz+.08)/(np.interp(lx,X_,TO)+.08);h=np.clip(h,0,1.4)
        f1,f2,f3=n(2.8,4,1),n(9,4,5),n(30,3,3);bw=np.interp(x,BX,BW);nag=np.maximum(mb,ss(1.25,1.6,np.abs(y)/bw)*(x<x0+.1)*(1-te))
        hh=.62*h+.38*(.5+.5*N[:,2])+.24*(f1-.5)+.14*(f2-.5);hh=hh*(1-nag)+nag*(.60+.32*N[:,2]+.20*(f2-.5))
        col=mel(np.broadcast_to(CLA,(n_,3)),FL,ss(.26,.40,hh));col=mel(col,MOY,ss(.40,.60,hh));col=mel(col,SOM,ss(.60,1.,hh));col=mel(col,TAC,C['motif'](x,y,h,f1,f2,n)*(1-nag)*(1-te)*pe);col=mel(col,TAC,nag*ss(.56,.63,n(11,3,51))*.55)
        col=mel(col,FL*1.35,ss(.58,.68,n(24,3,33))*ss(.45,.75,hh)*.30);col=mel(col,MOY*.8,ss(.60,.68,n(13,3,41))*ss(.40,.22,hh)*.55)
        li=ez-.10*(ex-lx)*(lx<ex)-.13*np.maximum(lx-ex,0);col=mel(col,TAC,te*ss(er*.95,er*.30,np.abs(lz-li))*ss(ex+.36,ex+.10,lx)*ss(.45,.7,np.abs(ly)/np.interp(lx,X_,WI))*pe*.75);col=mel(col,TAC,te*np.exp(-(np.hypot((lx-ex)/1.45,lz-ez)/(er*1.12))**4)*.55*pe)
        nr=t.nar;col=mel(col,(.012,.010,.009),te*np.exp(-(np.sqrt((lx-nr[0])**2+(np.abs(ly)-nr[1])**2+(lz-nr[2])**2)/nr[3])**4)*pe)
        col=col*(.70+.38*f2+.24*f3)[:,None];lv=mel(np.broadcast_to(A(.42,.17,.15),(n_,3)),(.12,.03,.03),ss(.40,.18,lx));col=mel(col,lv*(.8+.4*f2)[:,None],ss(.3,.7,gu))
        d1,t1=centres(W/A(.030,.021,.021),3,.75);d2,t2=centres(W/.0125,9,.8);b1,b2=ss(.50,.14,d1),ss(.50,.14,d2);dos=ss(.42,.75,h)*(1-te)*(1-mb);ve=pli((x+.02*f1)/.042,.14)*ss(.24,.05,h)*(1-te)*(1-nag)      # petites écailles supposées, plaques souples sous le ventre
        pc=pli((x+.10*(h-.5)+.03*f1)/.046,.17)*ss(.62,.25,h)*ss(x0+.1,x0+.3,x)*(1-te);co=pli((x+.10*(h-.5)+.03*f1)/.070,.20)*ss(C['cotes'][0],C['cotes'][0]+.1,x)*ss(C['cotes'][1],C['cotes'][1]-.1,x)*ss(.12,.3,h)*ss(.88,.62,h)*(1-nag);ar=pli((JU+.012*f2)/.022)*ss(1.6,.7,JO)*mb
        col=col*(1-.16*(1-b1)*dos-.10*(1-b2)*(1-dos)*(1-te)-.14*np.clip(pc+ve+ar,0,1)-.10*co)[:,None];dep=.0030*(f2-.5)+.0010*(f3-.5)+.0026*b1*dos+.0011*b2*(1-dos)*(1-.6*te)-.0022*pc-.0018*ve-.0022*co-.0030*ar
        return col,(dep*pe).astype(np.float32),(.30+.20*nag)*pe,np.ones(n_)
    finit(s,nom,peau_,1.6,OUT,H>C['brouillon'],lambda c:c[:,0]>xt-.02,tris=26000,rough=.50,relief=.0020,grain=(60.,130.),ombre=.22,iris=C['iris'],pupille=C.get('pupille',(1.,1.)),dents=(.72,.64,.47),teteuv=2.5,cb=A(-.10,0,0),post=LO)
