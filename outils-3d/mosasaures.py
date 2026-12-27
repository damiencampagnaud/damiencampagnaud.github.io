# Outil commun aux mosasaures : corps, nageoires, queue en croissant, tête de varan marin, os et peau. Chaque animal donne ses mesures dans C (points relevés sur un dessin : u vers la queue, v vers le bas).
from bipede import *
def poly(P,n=7):P=np.array(P,float);P=np.r_[P[-2:],P,P[:3]];Q=cat([(*p,0,0) for p in P],n)[:,:2];return Q[2*n:-3*n+1]
def signe(P,x,z):
    d=np.full(x.shape,9e9);sg=np.ones(x.shape)
    for a,b in zip(P,np.roll(P,-1,0)):
        v=b-a;L=v@v
        if L<1e-14:continue
        p_,q_=x-a[0],z-a[1];t=np.clip((p_*v[0]+q_*v[1])/L,0,1);d=np.minimum(d,(p_-t*v[0])**2+(q_-t*v[1])**2);c=np.stack([z>=a[1],z<b[1],v[0]*q_>v[1]*p_]);sg*=np.where(c.all(0)|(~c).all(0),-1,1)
    return sg*np.sqrt(d)
def plan(O,Uu,Vv):O,Uu=A(*O),A(*Uu);Uu=Uu/np.linalg.norm(Uu);Vv=A(*Vv);Vv=Vv-(Vv@Uu)*Uu;Vv/=np.linalg.norm(Vv);return O,Uu,Vv,np.cross(Uu,Vv)
def lame(s,O,Uu,Vv,P,e,k,fin=.45,bord=.030):                     # nageoire : contour (longueur, largeur) dans un plan ; e : demi-épaisseur à la base ; fin : ce qu'il en reste au bout
    O,Uu,Vv,Ww=plan(O,Uu,Vv);P=poly(P);C=O+P[:,:1]*Uu+P[:,1:]*Vv;m=3*k+4*s.h+e
    sl,(X,Y,Z)=s.box(C.min(0)-m,C.max(0)+m);q=[(X-O[0])*w[0]+(Y-O[1])*w[1]+(Z-O[2])*w[2] for w in(Uu,Vv,Ww)];d=signe(P,q[0],q[1]);t=np.clip(q[0]/P[:,0].max(),0,1)
    th=e*(1-(1-fin)*t)*(.30+.70*np.clip(-d/bord,0,1)**.55);s.mix(sl,np.maximum(d,(np.abs(q[2])-th)*.8).astype(np.float32),k,CHAIR)
def construit(nom,C,OUT,H):
    k,u0,v0,L=C['k'],C['u0'],C['v0'],C['long'];E=L/12;px=lambda u:(u0-u)*k;pz=lambda v:(v0-v)*k;deux=(1,-1);s=Bete(-.10*E,L+.10*E,C['demi'],C['bas'],C['haut'],H,.95*E)
    corps=[(px(u),pz(a),pz(b),w*k) for u,a,b,w in C['corps']];CX,CT,CB,CW=[np.array(q)[::-1] for q in zip(*corps)];ci=lambda x,f:float(np.interp(x,CX,f));s.chain([tb(*q) for q in corps],k=.10*E,n=6)
    for y in deux:                                               # muscles du dos et de la queue, épaule, hanche
        xs=np.linspace(CX[-2],CX[1],9);s.chain([(x,y*.30*ci(x,CW),ci(x,CT)-.46*ci(x,CW),.40*ci(x,CW)*float(np.interp(x,[CX[0],CX[4]],[.35,1]))) for x in xs],k=.20*E);s.chain([(x,y*.50*ci(x,CW),(ci(x,CT)+ci(x,CB))/2,.60*ci(x,CW)*float(np.interp(x,[CX[0],CX[4]],[.35,1]))) for x in np.linspace(C['ARO'][0]+.4*E,CX[1],7)],k=.16*E)
        for o,g in((C['AVO'],1.),(C['ARO'],.70)):s.ell((o[0]+.10*E*g,y*o[1]*.92,o[2]+.10*E*g),(.44*E*g,.18*E*g,.28*E*g),k=.16*E)
    for n,o,U_,P,e in(('avant',C['AVO'],C['AVU'],C['AVN'],.074*E),('arriere',C['ARO'],C['ARU'],C['ARN'],.058*E)):
        P=np.array(P);lo=P[:,0].max()
        for y in deux:
            f=lambda q:(q[0],y*q[1],q[2]);lame(s,f(o),f(U_),(1,0,.12),P,e,.075*E,.34,.16*lo);O,Uu,Vv,_=plan(f(o),f(U_),(1,0,.12))
            for a,b,c in((.17,.13,.02),(.09,.05,-.10),(.01,-.05,-.20),(-.07,-.14,-.27)):      # doigts devinés sous la peau
                s.chain([(*(O+Uu*lo*t+Vv*lo*v),e*r) for t,v,r in((.28,a*.8,.98),(.45,a,.90),(.64,b,.74),(.80,c,.52))],k=.035*E)
            s.chain([(*(O-Uu*.12*lo),e*1.7),(*(O+Uu*.10*lo),e*1.45),(*(O+Uu*.30*lo),e*1.05)],k=.09*E)
    # queue en croissant : la colonne descend dans le lobe du bas
    Q=C['queue'];o=C['axe'][1];lame(s,(px(o[0]),0,pz(o[1])),(0,0,1),(1,0,0),[(pz(v)-pz(o[1]),px(u)-px(o[0])) for u,v in Q],.060*E,.09*E,.62,.20*E);s.chain([(px(u),0,pz(v),r*k,l) for u,v,r,l in C['axe']],k=.07*E)
    # ---------- tête
    T=C['tete'];L_=T['L'];t=Tete(s,T['o'],L_,T['pente'],T['an'],(.05,-.060));X_,TO,WI,LI=T['X'],T['TO'],T['WI'],T['LI'];t.machoires(X_,TO,WI,LI,T['J']);w=lambda x:float(np.interp(x,X_,WI));h=lambda x:float(np.interp(x,X_,TO));ex,ey,ez,er=T['oeil']
    for y in deux:
        t.ch([(-.06,y*w(0)*.72,.03,.115),(.06,y*w(.06)*.78,.02,.095),(.17,y*w(.17)*.82,.005,.070),(.27,y*w(.27)*.84,.010,.045)],k=.08)                               # muscles de la mâchoire
        t.ch([(-.02,y*w(0)*.55,h(0)*.72,.050),(.10,y*w(.1)*.62,h(.1)*.78,.044),(ex-.08,y*w(.24)*.72,h(.24)*.80,.036)],k=.05);zs=lambda x,c:min(ez+er*c,h(x)*.82);t.ch([(ex-.10,y*ey*.82,zs(ex-.10,1.55),.024),(ex+.01,y*ey*.82,zs(ex,1.75),.027),(ex+.11,y*ey*.72,zs(ex+.11,1.35),.022),(ex+.24,y*w(ex+.24)*.55,h(ex+.24)*.86,.014)],k=.05)      # tempe, arcade au-dessus de l'oeil
        t.ch([(ex+.14,y*w(ex+.14)*.80,.050,.030),(.66,y*w(.66)*.80,.040,.024),(.84,y*w(.84)*.80,.028,.018)],k=.05);nx=T['nar'];t.ch([(nx-.045,y*w(nx)*.50,h(nx)*.93,.007),(nx,y*w(nx)*.56,h(nx)*.90,.011),(nx+.04,y*w(nx)*.56,h(nx+.04)*.88,.007)],k=.012,cut=True)      # lèvre charnue, narine en fente reculée
    t.oeil(ex,ey,ez,er);t.dents(T['dh'],T['db'],T['dl'],T['dr'],7);s.chain([(*t.w(.34,0,-.115),.055*L_,2.0),(*t.w(.12,0,-.110),.095*L_,1.8),(*t.w(-.12,0,-.10),.150*L_,1.3)],k=.12*L_)
    # ---------- os
    for q in C['os']:s.os(*q)
    s.os('tete',tuple(t.w(.0,0,.10)),tuple(t.w(.95,0,.03)),'cou',.23*L_);s.os('machoire',tuple(t.w(.05,0,-.060)),tuple(t.w(.92,0,-.07,True)),'tete',.12*L_);s.os('mandibule',tuple(t.w(.14,.13,-.075,True)),tuple(t.w(.85,.065,-.055,True)),'machoire',.13*L_,True);s.os('joue',tuple(t.w(.12,.14,.08)),tuple(t.w(.92,.055,.030)),'tete',.13*L_,True)
    for n,o,U_,P,pa in(('avant',C['AVO'],C['AVU'],C['AVN'],'torse'),('arriere',C['ARO'],C['ARU'],C['ARN'],'bassin')):l=np.array(P)[:,0].max();d=A(*U_)/np.linalg.norm(A(*U_));o=A(*o);s.os(n,tuple(o-d*.10*E),tuple(o+d*l*.42),pa,.17*l,True);s.os(n+'2',tuple(o+d*l*.42),tuple(o+d*l),n,.16*l,True)
    SOM,MOY,FL,CLA,TAC=[A(*c) for c in C['couleurs']];xq=px(C['queue'][0][0])
    def peau(V,N,mat):
        n_=len(V);x,y,z=V.T;gu=mat[:,0];pe=1-gu;n=lambda q,oc=3,gr=1:fbm(V*q/E,oc,gr);lx,ly,lz=t.loc(V);te=ss(-.30,.16,lx);ht=np.interp(x,CX,CT);hb=np.interp(x,CX,CB);h_=(z-hb)/(ht-hb);h_=h_*(1-te)+te*(lz+.115)/(np.interp(lx,X_,TO)+.115);h_=np.clip(h_,0,1.5)
        q_=ss(xq+.05*E,xq-.45*E,x);bw=np.interp(x,CX,CW);nag=np.clip(ss(1.08,1.40,np.abs(y)/bw)*(1-q_)+ss(-.02,-.22,(z-hb)/(ht-hb))*(1-q_),0,1)*(1-te);f1,f2,f3,f4=n(.55,4,1),n(1.9,4,5),n(6.5,3,3),n(16,2,9)
        hh=.70*h_+.30*(.5+.5*N[:,2])+.30*(f1-.5)+.16*(f2-.5);nm=ss(.0,.9,nag+.5*(f2-.5));hh=hh*(1-nm)+nm*(.62+.36*N[:,2]+.14*(f2-.5));hh=hh*(1-q_)+q_*(.74+.5*(f1-.5)+.3*(f2-.5))
        col=mel(np.broadcast_to(CLA,(n_,3)),FL,ss(.28,.44,hh));col=mel(col,MOY,ss(.42,.60,hh));col=mel(col,SOM,ss(.60,.98,hh));col=mel(col,TAC,C['motif'](x/E,y/E,h_,f1,f2,n)*(1-te*.55)*(1-nm*.6)*(1-q_*.5)*pe)
        col=mel(col,SOM*.8,ss(.60,.72,n(3.6,3,41))*ss(.46,.26,hh)*.55);col=mel(col,FL*1.5,ss(.60,.70,n(5.2,3,33))*ss(.50,.75,hh)*.38);cs=ss(.67,.71,fbm(V/E*A(1.4,6,6),3,60))*ss(.35,.6,hh)*(1-nag);col=mel(col,CLA*.75,cs*.22)      # taches du ventre, reflets, griffures pâles
        col=mel(col,TAC,te*np.exp(-(np.hypot((lx-ex)/1.6,lz-ez)/(er*1.12))**4)*.60*pe);col=mel(col,TAC,te*np.exp(-(np.hypot((lx-nx)/3.2,lz-h(nx)*.90)/.014)**4)*pe*.9)
        col=col*(.70+.38*f2+.24*f3)[:,None];lv=mel(np.broadcast_to(A(.40,.17,.15),(n_,3)),(.12,.03,.03),ss(.40,.18,lx));col=mel(col,lv*(.8+.4*f2)[:,None],ss(.3,.7,gu))
        go=pli((lx+.05*(lz)+.02*f1)/.036,.18)*ss(-.02,-.09,lz)*ss(-.42,-.25,lx)*ss(.24,.08,lx);ve=pli((x/E+.05*f1)/.20,.14)*ss(.24,.02,h_)*(1-te)*(1-nag)*(1-q_);ra=pli((h_*.0+z/E*.55+x/E*.85+.05*f1)/.085,.20)*q_      # plis de la gorge et du ventre, rayons de la queue
        dep=E*(.0085*(f2-.5)+.0036*(f3-.5)-.0062*go-.0050*ve-.0018*ra);return col*(1-.16*np.clip(go+ve,0,1)-.05*ra)[:,None],(dep*pe).astype(np.float32),(.55+.15*nag)*pe,np.ones(n_)
    finit(s,nom,peau,L/2,OUT,H>C['brouillon'],lambda c:c[:,0]>T['o'][0]-.05*L_,tris=30000,rough=.50,relief=.0050*E,grain=C['grain'],ombre=.24,iris=C['iris'],pupille=(1.,1.),dents=(.66,.58,.43),teteuv=2.3,cb=A(-.40*E,0,0))
