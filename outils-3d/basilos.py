# Outil commun aux premières baleines du Wadi al-Hitan (basilosauridés), dans la méthode de squalodon.py. Chaque animal donne ses mesures dans C, en mètres.
# Crâne et squelette mesurés sur Voss et coll., 2019 (Commons : Basilosaurus_and_Dorudon_skeletons, CC BY-SA 4.0) et Dorudon_atrox-lateral (PLoS ONE, CC BY 2.5) ; dents : 3 incisives, 1 canine, puis prémolaires et molaires triangulaires dentelées.
# Pas de melon sur le front, narines au milieu du museau, coude mobile, minuscules pattes arrière à trois orteils : établis. Pas d'aileron : aucun indice. Largeur du corps, forme de la petite nageoire caudale, couleurs : supposées.
from mosasaures import *
import detail_commun as dc
FNG=[(-.10,.150),(.10,.180),(.30,.185),(.48,.200),(.64,.198),(.80,.150),(.92,.070),(.99,-.030),(.985,-.110),(.90,-.170),(.74,-.205),(.56,-.200),(.36,-.165),(.16,-.150),(-.10,-.150)]      # palette arrondie
CAU=[(-.05,.34),(.04,.31),(.20,.235),(.42,.110),(.64,-.040),(.82,-.190),(.95,-.330),(.985,-.385),(.955,-.395),(.80,-.330),(.58,-.265),(.36,-.225),(.16,-.205),(.045,-.165),(-.05,-.165)]      # moitié de la nageoire caudale, à plat
def baleine(nom,C,OUT,H):
    L,k=C['L'],C['k'];deux=(1,-1);u=C['u'];demi=C['demi'];s=Bete(-.18*k,L+.10*k,demi,C['bas'],C['haut'],H,u)      # k : largeur du corps, sert d'unité pour les muscles
    corps=C['corps'];CX,CT,CB,CW=[np.array(q) for q in zip(*corps)];ci=lambda x,f:float(np.interp(x,CX,f));s.chain([tb(*q) for q in corps],k=.10*k,n=7);xs=lambda n,a=1,b=-2:np.linspace(CX[a],CX[b],n)
    for y in deux:                                               # muscles du dos et des flancs
        s.chain([(x,y*.32*ci(x,CW),ci(x,CT)-.48*ci(x,CW),.42*ci(x,CW)) for x in xs(12)],k=.16*k);s.chain([(x,y*.46*ci(x,CW),(ci(x,CT)+ci(x,CB))/2,.58*ci(x,CW)) for x in xs(12)],k=.14*k)
    FO,FU,fl=C['bras'];P=[(a*fl,b*fl) for a,b in FNG];g=lambda q,y:(q[0],y*q[1],q[2])
    qx,qz,ql=C['queue'];Q=[(a*ql,b*ql) for a,b in CAU];HO,hl=C['patte'];h=lambda y,a,b,c:(HO[0]+a*hl,y*(HO[1]+b*hl),HO[2]+c*hl)
    for y in deux:
        lame(s,g(FO,y),g(FU,y),(1,0,.10),P,.062*fl,.09*fl,.30,.11*fl);O,Uu,Vv,_=plan(g(FO,y),g(FU,y),(1,0,.10));s.ell(tuple(O+A(.06,-y*.02,.05)*fl),(.26*fl,.13*fl,.19*fl),k=.12*fl)
        s.chain([(*(O-Uu*.08*fl),.085*fl),(*(O+Uu*.18*fl),.072*fl),(*(O+Uu*.36*fl+Vv*.02*fl),.066*fl),(*(O+Uu*.52*fl),.048*fl)],k=.07*fl)      # bras et coude
        for a,b,c in((.13,.10,-.02),(.055,.03,-.08),(-.02,-.04,-.135),(-.09,-.11,-.175)):s.chain([(*(O+Uu*fl*t+Vv*fl*v),fl*r) for t,v,r in((.42,a*.7,.036),(.60,a,.034),(.76,b,.028),(.90,c,.018))],k=.022*fl)      # doigts devinés
        lame(s,(qx,0,qz),(0,y,0),(1,0,0),Q,.045*ql,.05*ql,.30,.09*ql)
        # patte arrière : cuisse dans la paroi du corps, genou, jambe, trois orteils
        s.chain([(*h(y,-.06,-.12,.18),.21*hl),(*h(y,.12,.04,-.02),.165*hl),(*h(y,.28,.12,-.17),.115*hl)],k=.12*hl);s.chain([(*h(y,.28,.12,-.17),.115*hl),(*h(y,.17,.15,-.34),.100*hl),(*h(y,.04,.17,-.52),.074*hl)],k=.05*hl)
        for a,b,l in((.0,.0,.36),(-.10,.05,.32),(.10,-.03,.24)):s.chain([(*h(y,.04,.17,-.52),.066*hl),(*h(y,.04-l*.35+a*.4,.17+b,-.52-l*.55),.054*hl),(*h(y,.04-l*.55+a,.17+b*1.4,-.52-l),.034*hl)],k=.040*hl)
    # ---------- tête : 0 = articulation de la mâchoire, 1 = bout du museau
    o,l,pe=C['tete'];t=Tete(s,o,l,pe,.30,(.02,-.055))
    X=(.0,.10,.20,.30,.42,.55,.66,.78,.88,.95,.985);TO=(.300,.308,.300,.278,.246,.210,.180,.143,.112,.084,.054);WI=(.212,.214,.204,.172,.122,.090,.078,.068,.060,.050,.034);LI=(-.045,-.044,-.040,-.034,-.026,-.018,-.012,-.008,-.006,-.008,-.011)
    t.machoires(X,TO,WI,LI,[(-.02,-.075,-.262,.196),(.10,-.074,-.258,.190),(.22,-.066,-.226,.158),(.34,-.055,-.188,.112),(.48,-.045,-.156,.084),(.64,-.036,-.128,.068),(.78,-.031,-.108,.058),(.88,-.030,-.090,.050),(.95,-.032,-.072,.037)])
    lw=lambda x:float(np.interp(x,X,WI));lz=lambda x:float(np.interp(x,X,LI));lt=lambda x:float(np.interp(x,X,TO))
    for y in deux:
        t.ch([(-.10,y*.125,.02,.135),(.05,y*.140,-.01,.105),(.18,y*.128,-.03,.070)],k=.08);t.ch([(.00,y*.095,.225,.060),(.13,y*.112,.225,.052),(.22,y*.122,.205,.042),(.33,y*.108,.172,.034),(.46,y*.066,.150,.026)],k=.07)      # joue ; tempe et large bord osseux au-dessus de l'oeil
        t.ch([(.36,y*.105,.060,.034),(.54,y*.072,.050,.028),(.74,y*.055,.040,.022),(.90,y*.044,.028,.017)],k=.035)
    ey=C['oeil'];t.oeil(.285,.158,.118,ey)
    for y in deux:t.ch([(.600,y*.016,lt(.60)+.004,.006),(.630,y*.021,lt(.63)+.004,.0105),(.665,y*.021,lt(.665)+.003,.0100),(.695,y*.015,lt(.695)+.003,.006)],k=.012,cut=True)      # deux narines, au milieu du museau
    t.ch([(.46,0,lt(.46)-.026,.030,1.6),(.60,0,lt(.60)-.017,.024,1.6),(.70,0,lt(.70)-.016,.020,1.5),(.80,0,lt(.80)-.016,.016,1.4)],k=.05)
    def croc(b,d,l,r,cb,*z):                                     # devant : cône ; au fond : triangle plat à bords dentelés
        d=d/np.linalg.norm(d);n=A(0,np.sign(b[1]) or 1.,0);n=n-(n@d)*d;n/=np.linalg.norm(n);e=np.cross(d,n);pl=r/l>.36;v=[];f=[];N_=8;R=((0,.86),(.10,1.),(.22,.88),(.27,.94),(.40,.68),(.45,.74),(.60,.46),(.65,.50),(.84,.20)) if pl else ((0,1),(.2,.92),(.45,.70),(.75,.36))
        for j,(q,w) in enumerate(R):
            for i in range(N_):a=2*math.pi*i/N_;v.append(b+d*l*q+e*w*r*math.cos(a)+n*w*r*(.40 if pl else .85)*math.sin(a)+cb*l*q*q)
            if j:f+=[((j-1)*N_+i,(j-1)*N_+(i+1)%N_,j*N_+(i+1)%N_,j*N_+i) for i in range(N_)]
        m=len(R);v.append(b+d*l+cb*l);f+=[((m-1)*N_+i,(m-1)*N_+(i+1)%N_,m*N_) for i in range(N_)];return [tuple(p) for p in v],f
    dc.cone=croc;HA=((.955,.070,.0165),(.895,.082,.0185),(.825,.084,.019),(.750,.090,.021),(.675,.062,.018),(.590,.080,.036),(.510,.084,.040),(.435,.070,.036),(.370,.050,.027),(.320,.040,.022));BA=((.925,.068,.016),(.860,.078,.018),(.790,.082,.019),(.712,.076,.0185),(.632,.064,.020),(.550,.078,.036),(.472,.086,.040),(.400,.066,.033),(.345,.046,.025))
    for y in deux:
        for x,a,r in HA:s.dents.append(('tete',t.w(x,y*lw(x)*.74,lz(x)+.014),t.R@A(.02 if x<.62 else .10,y*.12,-1),a*l,r*l))
        for x,a,r in BA:s.dents.append(('machoire',t.w(x,y*t.jw(x)*.66,t.jt(x)-.002,True),t.R@A(*(lambda a,b:(b[0]-a[0]+(.02 if x<.62 else .12),y*.10,b[1]-a[1]))(t.j(x,0),t.j(x,1))),a*l,r*l))
    # ---------- os
    zc=lambda x:(ci(x,CT)+ci(x,CB))/2;x_=C['os'];N_=['nageoire','queue4','queue3','queue2','queue1','bassin','torse','cou'];pa={'queue1':'bassin','queue2':'queue1','queue3':'queue2','queue4':'queue3','nageoire':'queue4','bassin':'','torse':'bassin','cou':'torse'}
    for i in(5,6,7,4,3,2,1,0):
        a,b=(x_[i],x_[i+1]) if i>4 else (x_[i+1],x_[i]);s.os(N_[i],(a,0,zc(a)),(b,0,zc(b)),pa[N_[i]],max(.42*k,ci((a+b)/2,CW)*.9))
    s.os('tete',tuple(t.w(.02,0,.09)),tuple(t.w(.95,0,.03)),'cou',.20*l);s.os('machoire',tuple(t.w(.05,0,-.09,True)),tuple(t.w(.93,0,-.05,True)),'tete',.095*l);s.os('mandibule',tuple(t.w(.06,.13,-.11,True)),tuple(t.w(.42,.070,-.08,True)),'machoire',.085*l,True);s.os('joue',tuple(t.w(.04,.15,.05)),tuple(t.w(.36,.095,.045)),'tete',.105*l,True)
    d_=A(*FU)/np.linalg.norm(A(*FU));o_=A(*FO);s.os('palette',tuple(o_+d_*.03*fl),tuple(o_+d_*.42*fl),'torse',.20*fl,True);s.os('main',tuple(o_+d_*.42*fl),tuple(o_+d_*.95*fl),'palette',.20*fl,True)
    s.os('patte',h(1,.10,.02,.06),h(1,.10,.17,-.95),'queue1' if HO[0]<x_[5] else 'bassin',.16*hl,True)
    SOM,MOY,FL,CLA=[A(*c) for c in C['couleurs']];NO=A(.007,.008,.010);CI=np.random.default_rng(C['graine']);E=k;SC=[(CI.uniform(.30,.97)*L,CI.uniform(.35,.95),CI.uniform(-.5,.5),CI.uniform(.25,.7)*E,CI.choice([-1,1])) for _ in range(C['cicatrices'])]
    def peau(V,N,mat):
        n_=len(V);x,y,z=V.T;gu=mat[:,0];pe=1-gu;n=lambda q,oc=3,gr=1:fbm(V*q/E,oc,gr);f1,f2,f3=n(.75,4,1),n(2.6,4,5),n(10.,3,3);lx,ly,lz_=t.loc(V);te=ss(-.22,.10,lx);ht,hb,hw=[np.interp(x,CX,q) for q in(CT,CB,CW)]
        h_=(z-hb)/(ht-hb);hj=(lz_+.18+.30*np.clip(lx,0,1)*ss(.0,-.03,lz_-np.interp(lx,X,LI)))/(np.interp(lx,X,TO)+.18);h_=np.clip(h_*(1-te)+te*hj,-.4,1.4);pal=np.clip(ss(1.06,1.28,np.abs(y)/np.maximum(hw,.01))*ss(FO[0]-1.1*fl,FO[0]-.9*fl,x)*ss(FO[0]+.42*fl,FO[0]+.34*fl,x),0,1)*(1-te);cau=ss(qx+.45*ql,qx+.25*ql,x)
        tt=h_-.36+.16*(f1-.5)+.07*(f2-.5);c=np.broadcast_to(CLA,(n_,3)).copy();c=mel(c,FL,ss(-.10,.10,tt));c=mel(c,MOY,ss(.08,.32,tt));c=mel(c,SOM,ss(.26,.56,tt+.10*(f1-.5)));c=C['motif'](c,x,y,z,h_,f1,f2,n,te,SOM,CLA,E);pat=ss(.62*hl,.50*hl,np.sqrt((x-HO[0]-.10*hl)**2+((z-HO[2]+.42*hl)*.75)**2))*ss(HO[1]-.05*hl,HO[1]+.06*hl,np.abs(y))*ss(-.04,-.10,h_);c=mel(c,mel(np.broadcast_to(FL,(n_,3)),MOY,ss(-.2,.6,N[:,2]+.4*f2)),pat)
        c=mel(c,mel(np.broadcast_to(MOY,(n_,3)),SOM,ss(-.3,.4,N[:,2])),pal);c=mel(c,mel(np.broadcast_to(FL,(n_,3)),SOM*1.05,ss(-.2,.3,N[:,2])),cau)
        ex,ey_,ez,er=t.ye;c=mel(c,NO*2,te*np.exp(-(np.hypot((lx-ex)/1.7,(lz_-ez)/1.25)/er)**4)*.75*pe);c=mel(c,NO,np.exp(-(np.hypot((lx-.648)/.050,(np.abs(ly)-.020)/.0115))**4)*(lz_>.12)*.85)
        for a,b,pt_,l_,sg in SC:                                  # longues griffures parallèles
            za=np.interp(a,CX,CB)+b*(np.interp(a,CX,CT)-np.interp(a,CX,CB));du,dv=x-a,z-za;r_=du*math.cos(pt_)+dv*math.sin(pt_);w_=-du*math.sin(pt_)+dv*math.cos(pt_)
            for o__ in(-.042,0,.046):c=mel(c,FL*1.7,np.exp(-((w_-o__*E+.25*r_*r_/E)/(.008*E))**2)*ss(l_/2,l_/2-.06*E,np.abs(r_))*(np.sign(y)==sg)*.45*pe)
        c=mel(c,CLA*.8,ss(.70,.76,n(4.4,3,41))*ss(.0,.12,tt)*.30);c=c*(.76+.30*f2+.18*f3)[:,None];lv=mel(np.broadcast_to(A(.44,.17,.15),(n_,3)),(.13,.03,.03),ss(.40,.18,lx));c=mel(c,lv*(.8+.4*f2)[:,None],ss(.3,.7,gu))
        go=pli((lx+.3*lz_)/.050,.13)*ss(-.10,-.17,lz_)*ss(-.42,-.25,lx)*ss(.26,.12,lx);co=pli((x+.25*np.abs(y)+.10*E*f1)/(.26*E),.10)*ss(-.02,-.22,lx)*ss(-.95,-.6,lx)*ss(.95,.5,h_);dep=E*(.0060*(f2-.5)+.0018*(f3-.5)-.0045*go-.0040*co)*pe;return c*(1-.14*np.clip(go+co,0,1))[:,None],dep.astype(np.float32),.05*pe,np.ones(n_)
    finit(s,nom,peau,L/2,OUT,H>C['brouillon'],lambda c:c[:,0]>o[0]-.12*l,tris=34000,rough=.36,relief=.0010,grain=(60.,140.),ombre=.06,iris=(.050,.028,.014),pupille=(1.25,.85),dents=(.74,.66,.48),teteuv=C['teteuv'],cb=A(-.14,0,0),post=lambda V:V-A(0,0,C['z']))
