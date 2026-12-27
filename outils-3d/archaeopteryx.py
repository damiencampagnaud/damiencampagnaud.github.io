# Archaeopteryx lithographica, 50 cm du museau au bout de la queue, la taille maximale. Proportions des os : planches de J. A. Headden (Commons, CC BY 3.0) et fossile de Berlin ; crâne : dessin de Conty (Commons, CC BY 3.0) et fossile de Berlin.
# Plumes d'après les fossiles : grandes plumes asymétriques aux ailes, une paire par vertèbre à la queue, « culottes » jusqu'aux chevilles. Trois doigts griffus libres, deuxième orteil relevé, pouce du pied non retourné, petites dents, pas de bec.
# Couleurs supposées : une seule plume a été étudiée (une couverture, noir mat). Plumes de la tête et du cou supposées : elles ne sont pas conservées.
import sys,os
OUTILS,OUT,TX=sys.argv[-3],sys.argv[-2],int(sys.argv[-1]);sys.path[:0]=[os.path.dirname(os.path.abspath(__file__)),OUTILS]
from plumes import *
a=Animal('archaeopteryx');H=np.random.default_rng(5);NOIR,GRIS,CREME,ROUX,PEAU=A(.028,.025,.025),A(.150,.120,.092),A(.50,.43,.32),A(.150,.055,.018),A(.105,.088,.070)
# ---------- corps et cou : un seul tube, de la queue à la nuque
ST=[(-23.5,0,18.3,.16,.14),(-18,0,18.1,.30,.26),(-12,0,17.8,.45,.40),(-7,0,17.5,.72,.70),(-3.6,0,17.2,1.25,1.35),(-.8,0,16.9,2.0,2.35),(2.2,0,16.9,2.45,2.85),(5.6,0,17.5,2.65,3.05),(8.8,0,18.6,2.50,2.85),(11.2,0,19.9,2.02,2.35),(12.7,0,21.4,1.58,1.85),(13.3,0,23.0,1.32,1.50),(13.6,0,24.4,1.20,1.30),(14.3,0,25.5,1.10,1.12),(15.3,0,26.05,.95,.90),(16.2,0,26.2,.6,.55),(16.5,0,26.2,0,0)]
CO=Tube(ST);uz=lambda x,z:float(CO.S[np.argmin((CO.D[:,0]-x)**2+(CO.D[:,2]-z)**2)]);UQ=uz(-3.6,17.2);UE=uz(11.2,20);UC=uz(12.8,21.7);UT=uz(15.7,26.15)
UU=[0,uz(-17,18.1),uz(-10,17.7),uz(-3.4,17.2),uz(3.4,17),uz(12,20.6),uz(13.4,23.4),1.02];wc=chaine(UU,['queue3','queue2','queue1','bassin','torse','cou','cou2'])
def p_corps(u,v,P,n):b=fbm(P*np.array([1.2,4,4]),4,3);c=mel(np.broadcast_to(NOIR*1.5,(len(u),3)),CREME*.45,ss(.1,-.75,n[:,2])*ss(UQ,UQ+.1,u));c=mel(c,ROUX*.50+NOIR*.5,ss(UE,UC,u)*ss(-.35,.1,n[:,2]));return c*(.5+.9*b)[:,None],.05*b
a.piece(CO,46,16,lambda u,X:wc(u),p_corps,dens=.30)
for q in(('bassin',(1,0,16.9),(-3.4,0,17.2),''),('queue1',(-3.4,0,17.2),(-10,0,17.7),'bassin'),('queue2',(-10,0,17.7),(-17,0,18.1),'queue1'),('queue3',(-17,0,18.1),(-23.4,0,18.3),'queue2'),('torse',(3.4,0,17),(11.2,0,20),'bassin'),('cou',(12,0,20.6),(13.4,0,23.4),'torse'),('cou2',(13.4,0,23.4),(15.0,0,26),'cou')):a.os(*q)
# ---------- plumes modèles : chacune est peinte une fois, puis reprise partout
def modele(L,w,C,k,**o):
    h={x:o.pop(x) for x in('dense','duvet','relief') if x in o};return a.piece(Plume((0,0,-400-k),(1,0,0),(0,0,1),L,w,**o),1,1,'bassin',barbes(L,w,C,k,**h),dens=1.,ombre=lambda u:0*u+1)
uni=lambda c0,c1,p0=.45,p1=.95:(lambda u,t,b:mel(np.broadcast_to(c0,(len(u),3)),c1,ss(p0,p1,u+.25*(b-.5))))
def rem(u,t,b):                                                  # grande plume : claire à la base, noire au bout et sur le côté avant
    c=mel(np.broadcast_to(A(.60,.54,.45),(len(u),3)),NOIR*1.5,np.maximum(ss(.56,.72,u+.10*(b-.5)-.10*np.abs(t)),(t<0)*ss(.30,.52,u)*.8));return mel(c,NOIR*1.6,ss(.22,.05,u)*.6)
REM=[modele(13.,1.15,rem,10+i,asym=.42,dense=10.) for i in range(3)];REC=[modele(8.,.95,lambda u,t,b:mel(mel(np.broadcast_to(GRIS*1.1,(len(u),3)),NOIR*1.2,ss(.42,.60,u+.1*(b-.5))),CREME*.9,ss(.86,.93,u+.05*(b-.5))*.75),20+i,asym=.75,dense=10.) for i in range(2)]
COU=[modele(4.,.8,uni(NOIR*1.5,NOIR*.75,.5,.9),30+i,dense=11.) for i in range(3)];DOS=[modele(2.3,.62,uni(GRIS*.55,NOIR*1.05,.35,.8),40+i,dense=13.,duvet=.25) for i in range(3)]
FLA=[modele(2.3,.62,uni(CREME*.35,GRIS*.75,.4,.95),50+i,dense=13.,duvet=.6) for i in range(2)];VEN=[modele(2.3,.62,uni(CREME*.55,CREME*.95,.2,.8),60+i,dense=13.,duvet=.9) for i in range(2)]
NUQ=[modele(1.2,.34,uni(ROUX*.40+NOIR*.6,ROUX*.80,.0,.8),70+i,dense=20.,duvet=1.2) for i in range(2)];GOR=[modele(1.2,.34,uni(CREME*.45,CREME*.85,.2,.8),80+i,dense=20.,duvet=.9) for i in range(2)];MAS=[modele(.9,.26,uni(NOIR*1.6,NOIR*1.0,.2,.8),90+i,dense=24.,duvet=.8) for i in range(2)]
pi=lambda L:L[H.integers(len(L))]
def var_corps(P,n,u):
    h=n[2]+.30*(H.random()-.5)
    if u>UC-.01:return pi(NUQ if h>-.15 else GOR)
    return pi(DOS if h>.12 else FLA if h>-.35 else VEN)
lo=lambda u:float(np.interp(u,[0,UQ,UE,UC,UT,1],[1.3,2.1,2.1,1.15,.90,.8]))
R=[];u=UQ-.13
while u<uz(16.25,26.2):R.append(u);u+=lo(u)*(.36 if u<UC else .27)/CO.L
couvre(a,CO,R,lambda u:lo(u)*(.44 if u<UC else .36),lo,lambda u:lo(u)*(.27 if u<UC else .31),wc,var_corps,H,lever=.10)
# ---------- queue : une paire de plumes par vertèbre
XQ=np.linspace(-4.4,-23.2,17)
for i,x in enumerate(XQ):
    q,_=CO.axe(np.array([uz(x,17.8)]));k=i/16;an=math.radians(np.interp(k,[0,.5,1],[34,29,9]));l=np.interp(k,[0,.25,.7,1],[4.6,6.6,8.4,7.6]);z=wc(np.array([uz(x,17.8)]));z={o:float(b[0]) for o,b in z.items()};po=lambda u_,X,z=z:{o:np.full(len(u_),b) for o,b in z.items()}
    a.piece(Plume((x,q[0,3]*.5,q[0,2]-.03*(i%2)),(-math.cos(an),math.sin(an),.02),(0,.10,1),l,.95,asym=.75,arc=.045,chute=.03),[0,.15,.35,.6,.8,.92,.98,1],4,po,None,sym=True,ile=REC[i%2])
    for dz in(.12,-.14):
        for f,e in((.30,-.2),(.62,.35)):a.piece(Plume((x+e,q[0,3]*f,q[0,2]+dz*(1.5-f)),(-math.cos(an*.8*f),math.sin(an*.8*f),dz*.35),(0,.25,np.sign(dz)),2.7,.55,chute=.07*1,doux=.3),[0,.4,.8,.95,1],2,po,None,sym=True,ile=pi(DOS if dz>0 else FLA))
# ---------- ailes : repliées ici ; le jeu les ouvre avec la table imprimée à la fin
S_=np.array([9.4,2.05,19.0]);h0,h1=un((-.88,.27,-.32)),un((-.34,.93,.12));f0,f1=un((.90,.13,-.36)),un((.38,.92,.06));m0,m1=un((-.36,.10,-.93)),un((-.02,1.,.03));LH,LF,LM=7.6,6.9,6.9;N0,N1=un((.05,1.,.28)),un((.0,-.05,1))
E_=S_+h0*LH;P_=E_+f0*LF;M_=P_+m0*LM
for q in(('aile',S_,E_,'torse'),('avant',E_,P_,'aile'),('main',P_,M_,'avant')):a.os(*q,True)
def peau_bras(u,v,P,n):b=fbm(P*3,4,8);return NOIR*1.6*(.5+.9*b)[:,None],.04*b
pt=lambda p,r,k=1.:(*p,r,r*k)
BR=Tube([pt(S_-h0*1.2+(0,-.9,.2),1.0),pt(S_,1.15),pt(S_+h0*3,.95),pt(E_-h0*.6,.62),pt(E_+(-.25,0,-.05),.50),pt(E_+f0*1.2,.62),pt(E_+f0*3.6,.52),pt(P_-f0*.5,.40),pt(P_+(.12,0,0),.40),pt(P_+m0*1.4,.36),pt(P_+m0*3.4,.27),(*(P_+m0*3.6),0,0)],large=(.3,0,1));ub=[0]+[float(BR.S[np.argmin(((BR.D[:,:3]-p)**2).sum(1))]) for p in(E_,P_)]+[1.05];wb=chaine(ub,['aile_G','avant_G','main_G'])
a.piece(BR,30,10,lambda u,X:wb(u),peau_bras,sym=True,dens=.4)
TAB={'aile':axe_angle(rot(h0,N0,h1,N1))};RH=rot(h0,N0,h1,N1);RF=rot(f0,N0,f1,N1);RM=rot(m0,N0,m1,N1);TAB['avant'],TAB['main']=axe_angle(RH.T@RF),axe_angle(RF.T@RM)
ns,np_,nt=12,11,5;N=ns+np_+nt
for i in range(N):
    if i<nt:k=i/nt;B=E_-h0*(5.2-4.9*k);par,Rp='aile',RH;l=5.4+2.6*k
    elif i<nt+ns:k=(i-nt)/(ns-1);B=E_+f0*LF*(.02+.95*k);par,Rp='avant',RF;l=np.interp(k,[0,1],[8.6,10.4])
    else:k=(i-nt-ns)/(np_-1);B=P_+m0*(.25+3.5*k);par,Rp='main',RM;l=np.interp(k,[0,.35,.8,1],[10.9,12.6,12.6,9.6])
    s=i/(N-1);d0=un(np.array([-.945,-.02,-.20])*(1-s)+np.array([-.80,.015,-.60])*s);an=math.radians(np.interp(i,[0,nt,nt+ns-1,N-1],[0,4,20,76]));d1=np.array([-math.cos(an),math.sin(an),0]);n_=un(N0+np.cross(N0,d0)*.10);B=B-N0*(.05+.018*i)
    nom='r%d'%i;a.os(nom,B,B+d0*l,par,True);TAB[nom]=axe_angle(Rp.T@rot(d0,N0,d1,N1))
    a.piece(Plume(B,d0,n_,l,1.18,asym=.42,arc=.035+.05*s,chute=.035,bombe=.10,bout=.22),[0,.12,.3,.5,.7,.85,.94,.985,1],4,nom+'_G',None,sym=True,ile=REM[i%3])
    for g in((1,-1) if i>=nt else (1,)):
        a.piece(Plume(B+N0*g*.16+d0*.1,un(d0+N0*g*.045),N0*g+np.cross(N0,d0)*.12,l*(.36 if g>0 else .30),.86,arc=.03*g,chute=.01,bombe=.12),[0,.3,.6,.85,.96,1],2,nom+'_G',None,sym=True,ile=COU[i%3] if g>0 else FLA[i%2])
        if g>0:a.piece(Plume(B+N0*g*.24+d0*.0,un(d0+N0*g*.11),N0*g+np.cross(N0,d0)*.12,2.5,.66,chute=.03,bombe=.16,doux=.3),[0,.35,.7,.93,1],2,nom+'_G',None,sym=True,ile=COU[(i+1)%3] if g>0 else VEN[i%2])
couvre(a,BR,np.r_[np.arange(.05,.90,.62/BR.L)],.56,1.5,.40,wb,lambda P,n,u:pi(DOS) if n@N0>-.2 or u<ub[1]+.08 else pi(FLA),H,lever=.10,dire=lambda P,n,u:un((-.9,0,-.36)) if u<ub[2]-.02 else un((-.72,0,-.70)),sym=False,garde=lambda P,n,u:P[1]>.2,rentre=.05)
a.p[-1]                                                          # (les plumes du bras sont mises en miroir ci-dessous)
for p in a.p:
    if p['f'].__class__ is Plume and p['f'].B[1]>0 and not p['sym']:p['sym']=True
# doigts : libres, griffes courbes et pointues
def p_doigt(u,v,P,n):s_=.5+.5*np.cos(2*np.pi*u*13);b=fbm(P*9,3,14);d=ss(-.3,.6,n@N0);c=mel(np.broadcast_to(PEAU,(len(u),3)),NOIR*2.,d*.55);return c*(.55+.5*b+.18*s_*d)[:,None],.018*s_*d+.012*b
def p_griffe(u,v,P,n):b=fbm(P*np.array([6,6,6]),3,15);return mel(np.broadcast_to(A(.060,.048,.040),(len(u),3)),A(.012,.010,.010),ss(.1,.7,u))*(.7+.5*b)[:,None],.006*b
def griffe(B,d,cb,L,r,os_,sym=True):
    B,d,cb=np.asarray(B,float),un(d),un(cb);T=Tube([(*(B+d*L*math.sin(t*1.75)/1.75*1.35+cb*L*(1-math.cos(t*1.75))/1.75*1.35),r*(1-t**1.6)*.62+1e-3,r*(1-t**1.6)*1.+1e-3) for t in np.linspace(0,1,7)],large=np.cross(d,cb));a.piece(T,7,7,os_,p_griffe,sym=sym,dens=1.6)
AV=un(np.cross(np.cross(m0,N0),m0));bord=un(np.cross(N0,m0));bord=bord if bord[0]>0 else -bord
for b0,d,L,cu in((P_+m0*.5+bord*.25,un(m0*.80+bord*.62),2.5,.18),(P_+m0*3.2+bord*.05,un(m0+bord*.10),3.3,.16),(P_+m0*3.0+N0*.30,un(m0+bord*.02+N0*.16),2.6,.20)):
    q=[b0+d*L*t+(-N0*.0-bord*cu*L*.0+bord*.10*L*math.sin(t*3.1))for t in np.linspace(0,1,8)];rr=[.22,.17,.20,.15,.15,.18,.15,.13];a.piece(Tube([pt(p,r) for p,r in zip(q,rr)]+[(*(q[-1]+d*.06),0,0)],large=N0),16,8,'main_G',p_doigt,sym=True,dens=1.4);griffe(q[-1]-d*.05,un(d+bord*.35),un(-bord-m0*.05),1.25,.17,'main_G')
# ---------- pattes
HA,GE,CH,BO=np.array([.6,1.25,16.4]),np.array([4.9,2.35,12.4]),np.array([1.0,2.25,4.95]),np.array([2.35,2.25,.42])
CU=Tube([pt(HA+(-.8,-.6,1.2),1.35),pt(HA+(.3,.15,.0),1.75),pt(HA*.45+GE*.55,1.45),pt(GE+(-.05,.05,.15),.92),pt(GE+(.05,.05,-.55),.80),pt(GE*.72+CH*.28,.86),pt(GE*.40+CH*.60,.58),pt(GE*.12+CH*.88,.36),pt(CH,.33),(*(CH+(.02,0,-.1)),0,0)],large=(0,1,0));uk=float(CU.S[np.argmin(((CU.D[:,:3]-GE)**2).sum(1))]);wj=chaine([0,uk,1.02],['cuisse_G','jambe_G'])
a.os('cuisse',HA,GE,'bassin',True);a.os('jambe',GE,CH,'cuisse',True);a.os('pied',CH,BO,'jambe',True);a.os('orteils',BO,BO+(3,0,0),'pied',True)
a.piece(CU,26,12,lambda u,X:wj(u),lambda u,v,P,n:(lambda b:(GRIS*.9*(.4+.9*b)[:,None],.04*b))(fbm(P*2.5,4,18)),sym=True,dens=.35)
CUL=[modele(2.6,.52,uni(GRIS*.6,CREME*.40,.45,.95),100+i,dense=13.,duvet=1.) for i in range(2)]
lc=lambda u:float(np.interp(u,[0,uk,.92,1],[2.1,1.9,2.3,1.9]));couvre(a,CU,np.arange(.06,.985,.62/CU.L),.62,lc,lambda u:lc(u)*.24,wj,lambda P,n,u:pi(CUL) if u>.25 else pi(FLA+CUL),H,lever=.14,dire=lambda P,n,u:un((-.50,.05,-.86)) if u<uk else un((-.62,.03,-.78)),sym=False,garde=lambda P,n,u:P[1]>.5)
for p in a.p:
    if p['f'].__class__ is Plume and p['f'].B[1]>.2 and not p['sym'] and p['f'].B[2]>0:p['sym']=True
def p_pied(u,v,P,n):                                             # plaques sur le devant, petites écailles ailleurs
    s_=np.abs(((P[:,2] if P[:,2].max()>1.5 else P[:,0])*3.4)%1-.5)*2;f=ss(.2,.6,n[:,0]*(P[:,2].max()>1.5)+n[:,2]*(P[:,2].max()<=1.5));d,t=centres(P*5.5,3,.8);e=ss(.62,.3,d);b=fbm(P*5,3,19);c=np.broadcast_to(PEAU*1.0,(len(u),3))*(.55+.35*b)[:,None]*(1-.45*f*ss(.80,.97,s_))[:,None]*(1-.30*(1-f)*(1-e))[:,None];return mel(c,NOIR*1.5,.35*ss(.4,.7,b)),.03*f*ss(1.,.8,s_)+.022*(1-f)*e
a.piece(Tube([pt(CH+(-.03,0,.25),.34),pt(CH,.40),pt(CH*.75+BO*.25,.27),pt(CH*.4+BO*.6,.26),pt(BO+(-.10,0,.28),.34),pt(BO+(.05,0,0),.36),(*(BO+(.25,0,-.05)),0,0)],large=(0,1,0)),16,10,lambda u,X:{'pied_G':np.ones(len(u))},p_pied,sym=True,dens=1.5)
def orteil(an,L,r,gr,leve=0.,B=None,no=4):
    an=math.radians(an);d=np.array([math.cos(an),math.sin(an),0]);B=BO+d*.05 if B is None else B;Q=[];n=no*3
    for i in range(n+1):
        t=i/n;z=r*.92+.02+leve*L*(math.sin(min(1,t*1.5)*math.pi/2)*.62-.10*t);k=1+.17*math.cos(2*math.pi*t*no);Q.append((*(B*[1,1,0]+d*L*t*(1-.25*leve)+[0,0,max(z,BO[2]*(1-t*4)+z*t*4) if t<.25 else z]),r*k*(1-.25*t),r*k*(1-.28*t)))
    e=np.array(Q[-1][:3]);T=Tube(Q+[(*(e+d*.08),0,0)],large=(-d[1],d[0],0));a.piece(T,3*no+4,9,'orteils_G',p_pied,sym=True,dens=1.5);griffe(e-d*.10+[0,0,.02],un(d+[0,0,.30+leve*.5]),un([-d[0]*.1,-d[1]*.1,-1]),gr,r*.60,'orteils_G')
orteil(-4,3.7,.25,1.15);orteil(27,3.3,.23,1.0,no=5);orteil(-33,2.5,.24,1.35,leve=.75,no=2)
PO=CH*.32+BO*.68+[-.1,-.28,0];q=[PO+np.array([.02*t,-.55*t,-.75*t]) for t in np.linspace(0,1.2,5)];a.piece(Tube([pt(p,r) for p,r in zip(q,(.17,.17,.15,.17,.13))]+[(*(q[-1]+(0,-.03,-.05)),0,0)],large=(1,0,0)),9,8,'pied_G',p_pied,sym=True,dens=1.4);griffe(q[-1],(.25,-.55,-.5),(.3,.2,-.8),.75,.14,'pied_G')
# ---------- tête : longueur 6 cm ; x de l'arrière (0) au bout du museau (1), z au-dessus de la ligne de la bouche, en longueurs de tête
LT=6.0;OT=np.array([14.55,0,25.35]);PE=math.radians(-13);TA=np.array([math.cos(PE),0,math.sin(PE)]);TH=np.array([-math.sin(PE),0,math.cos(PE)]);tw=lambda x,y,z:OT+TA*(np.asarray(x,float)*LT)[...,None]+np.array([0,1,0])*(np.asarray(y,float)*LT)[...,None]+TH*(np.asarray(z,float)*LT)[...,None];loc=lambda P:(((P-OT)@TA)/LT,P[:,1]/LT,((P-OT)@TH)/LT)
XT=[-.02,.0,.05,.135,.235,.335,.46,.60,.72,.85,.93,.975,1.0,1.006];TOP=[.10,.17,.250,.302,.314,.290,.232,.176,.134,.092,.066,.045,.020,.004];LAR=[.0,.090,.138,.180,.188,.176,.134,.100,.080,.060,.047,.034,.016,.0]
XM=[-.02,.03,.12,.25,.34,.46,.60,.75,.88,.95,.982,.990];BAS=[.02,.060,.090,.108,.104,.090,.074,.060,.048,.038,.018,.004]
from numpy import interp as I_
def lisse(X,Y):xs=np.linspace(X[0],X[-1],400);y=I_(xs,X,Y);k=np.exp(-(np.arange(-18,19)/9.)**2);k/=k.sum();z=np.convolve(np.pad(y,18,mode='reflect',reflect_type='odd'),k,'valid');z[-6:]=y[-6:];return lambda x:I_(x,xs,z)
top,lar,bas=lisse(XT,TOP),lisse(XT,LAR),lisse(XM,BAS)
def f_tete(u,v):
    x=XT[0]+(XT[-1]-XT[0])*(1-(1-u)**1.35);th=2*np.pi*(v-.25);c,s_=np.cos(th),np.sin(th);w,h=np.maximum(lar(x),0),np.maximum(top(x),0);y=w*np.sign(c)*np.abs(c)**.88*(1+.10*np.maximum(s_,0)*ss(.55,.35,x));z=np.where(s_>0,h*np.abs(s_)**.92,.010*np.abs(s_)*ss(1.,.9,x));return tw(x,y,z)
def f_mach(u,v):
    x=XM[0]+(XM[-1]-XM[0])*(1-(1-u)**1.35);th=2*np.pi*(v-.25);c,s_=np.cos(th),np.sin(th);w=np.maximum(lar(np.minimum(x,.995)),0)*.95;h=np.maximum(bas(x),0);return tw(x,w*np.sign(c)*np.abs(c)**.88,np.where(s_<0,-h*np.abs(s_)**.92-.006,-.006-.004*np.abs(s_)))
OE=np.array([.335,.136,.158]);RO=.064
def p_tete(u,v,P,n):
    x,y,z=loc(P);b=fbm(P*4,4,22);b2=fbm(P*14,3,23);mu=ss(.50,.60,x+.10*(b-.5)-.25*np.maximum(z-.10,0));d,t=centres(P*12,5,.8);e=ss(.60,.28,d);c=mel(np.broadcast_to(NOIR*1.8,(len(u),3)),ROUX,ss(.17,.26,z)*ss(.60,.40,x)*.6);c=mel(c,CREME*.6,ss(.045,.0,z)*ss(.55,.3,x)*.7)
    pe=mel(np.broadcast_to(PEAU*.62,(len(u),3)),NOIR*1.7,ss(.40,.72,z/np.maximum(top(np.clip(x,0,1)),.02)+.4*(b-.5))*.8);pe=mel(pe,PEAU*1.5,ss(.022,.004,z)*.6);c=mel(c,pe*(1-.38*(1-e))[:,None],mu);na=np.hypot((x-.885)/.020,(z-.052)/.0085);c=mel(c,A(.004,.003,.003),ss(1.25,.7,na)*.95);li=ss(.0075,.002,z)*(n@TH<.6);c=mel(c,A(.010,.007,.006),li*ss(.36,.42,x)*.8)
    pau=ss(1.9,1.2,np.hypot(x-OE[0],z-OE[2])/RO);c=mel(c,NOIR*1.1,pau*.85);return c*(.62+.45*b+.35*b2)[:,None],.012*mu*e-.07*ss(1.35,.5,na)+.02*(1-mu)*b2+.010*b2*mu
def p_mach(u,v,P,n):
    x,y,z=loc(P);b=fbm(P*4,4,24);b2=fbm(P*14,3,25);mu=ss(.46,.60,x+.10*(b-.5));d,t=centres(P*12,6,.8);e=ss(.60,.28,d);c=mel(np.broadcast_to(CREME*.36,(len(u),3)),PEAU*.80,mu);g=(n@TH>.6);c=mel(c*(1-.32*mu*(1-e))[:,None],A(.16,.05,.045),g*1.);c=mel(c,A(.010,.007,.006),(ss(-.0085,-.0045,z)*(1-g))*ss(.36,.42,x)*.7);return c*(.62+.45*b+.35*b2)[:,None],.012*mu*e*(1-g)+.01*b2
a.os('tete',tw(.08,0,.08),tw(.95,0,.05),'cou2');a.os('machoire',tw(.16,0,-.005),tw(.95,0,-.03),'tete')
uf=lambda u:ss(.0,.10,u);a.piece(Nappe(f_tete,LT*1.1,LT*.85,(.5,.5,TH)),30,22,'tete',p_tete,dens=2.3,ombre=lambda u:.45+0*u);a.piece(Nappe(f_mach,LT*1.05,LT*.62,(.5,.0,-TH)),24,16,'machoire',p_mach,dens=2.0,ombre=lambda u:.45+0*u)
def p_dent(u,v,P,n):return np.broadcast_to(A(.62,.55,.42),(len(u),3))*(.55+.45*u)[:,None],0*u
il=None
for os_,g,X_ in(('tete',-1,np.r_[np.linspace(.965,.88,4),np.linspace(.84,.60,8)]),('machoire',1,np.linspace(.945,.58,11))):
    for x in X_:b=tw(x,float(lar(x))*.74,.012*(g<0)-.010*(g>0));e=b+TH*g*.026*LT+TA*.008*LT;j=a.piece(Tube([(*b,.055,.040),(*(b*.45+e*.55),.045,.034),(*e,0,0)],large=TA),2,5,os_,p_dent,sym=True,ile=il,dens=1.);il=j if il is None else il
def f_lang(u,v):x=.40+.44*u;th=2*np.pi*v;w=.036*np.sqrt(np.clip(1-(2*u-1)**4,0,1));return tw(x,w*np.cos(th),-.012+.010*np.sin(th)*np.sqrt(np.clip(1-(2*u-1)**4,0,1)))
a.piece(Nappe(f_lang,2.6,.5,(.5,.25,TH)),8,8,'machoire',lambda u,v,P,n:(np.broadcast_to(A(.26,.075,.07),(len(u),3))*(.7+.5*fbm(P*9,3,26))[:,None],0*u))
# yeux : iris brun orangé, paupières de peau sombre
DO=un(np.array([.22,1.,.10]));CE=tw(*OE)-DO*.10
def p_oeil(u,v,P,n):r=np.sqrt(np.maximum(1-((P-CE)@DO/(RO*LT))**2,0))*((P-CE)@DO>0)+2*((P-CE)@DO<=0);b=fbm(P*40,3,27);c=mel(np.broadcast_to(A(.33,.125,.018),(len(u),3))*(.55+.9*b)[:,None],A(.012,.008,.006),ss(.70,.80,r));return mel(c,A(.002,.002,.002),ss(.47,.42,r)),0*u
a.piece(boule(CE,DO,RO*LT),16,18,'tete',p_oeil,sym=True,mat='oeil',dens=2.4,ombre=lambda u:.2+0*u)
E1=un(np.cross(DO,TH));E2=np.cross(E1,DO)
def f_pau(u,v):
    t,p=2*np.pi*u,2*np.pi*v;hb=ss(-.6,.6,np.sin(t));R_=RO*LT*np.stack([np.cos(t)*1.0,np.sin(t)*(.86-.06*hb)],1);r=.050*(1+.15*np.abs(np.cos(t)));D=E1*R_[:,:1]+E2*R_[:,1:];D/=np.linalg.norm(D,axis=1,keepdims=True)
    return CE+E1*R_[:,:1]+E2*R_[:,1:]+DO*(RO*LT*(.47+.09*hb))[:,None]+D*(r*np.cos(p)*1.5)[:,None]+DO*(r*np.sin(p))[:,None]
a.piece(Nappe(f_pau,2.7,.6,(.25,.25,DO)),22,7,'tete',lambda u,v,P,n:(NOIR*1.9*(.6+.7*fbm(P*16,3,28))[:,None],.012*fbm(P*22,2,29)),sym=True,dens=2.)
class Peau:                                                      # la tête vue comme un tube, pour y poser ses petites plumes
    L=LT
    def __call__(s,u,v):return f_tete(np.asarray(u,float),np.asarray(v,float))
    normale=staticmethod(lambda u,v:a_n(u,v))
nt_=Nappe(f_tete,LT,LT,(.5,.5,TH));a_n=lambda u,v:nt_.normale(np.asarray(u,float),np.asarray(v,float))
def gt(P,n,u):x,y,z=[float(q[0]) for q in loc(P[None])];return x<.58 and z>.012 and not(-.2<(x-OE[0])/RO<1.25*3 and abs(z-OE[2]-.10*(x-OE[0]))<RO*1.12) and math.hypot(x-OE[0],z-OE[2])>RO*1.30 and y>=-1e-6
def vt(P,n,u):x,y,z=[float(q[0]) for q in loc(P[None])];return pi(MAS if abs(z-.150)<.055+.03*H.random() or x>.47 else NUQ if z>.15 else GOR)
pete=lambda u:{'tete':np.array([1.])};lt=lambda u:float(I_(u,[0,.25,.45],[.80,.55,.28]))
couvre(a,Peau(),np.arange(.035,.50,.026),lambda u:.25 if u<.3 else .19,lt,lambda u:lt(u)*.28,pete,vt,H,lever=.13,garde=gt,rentre=.03,nu=(0,.5,.86,1),dire=lambda P,n,u:-TA-TH*.12)
nm_=Nappe(f_mach,LT,LT,(.5,.0,-TH))
class PeauM(Peau):
    def __call__(s,u,v):return f_mach(np.asarray(u,float),np.asarray(v,float))
    normale=staticmethod(lambda u,v:nm_.normale(np.asarray(u,float),np.asarray(v,float)))
couvre(a,PeauM(),np.arange(.05,.40,.034),.25,lambda u:.6,lambda u:.16,lambda u:{'machoire':np.array([1.])},lambda P,n,u:pi(GOR),H,lever=.07,garde=lambda P,n,u:n@TH<.3 and P[1]>=-1e-6,rentre=.03,nu=(0,.5,.86,1),dire=lambda P,n,u:-TA+TH*.05)
# les plumes modèles ne servent que de texture : on retire leur géométrie
print('plumes',sum(p['f'].__class__ is Plume for p in a.p),'faces',sum((len(p['u'])-1)*(p['nv'] if np.isscalar(p['nv']) else len(p['nv'])-1)*(2 if p['sym'] else 1) for p in a.p))
json.dump(TAB,open(OUT+'/archaeopteryx.json','w'),separators=(',',':'))
for p in a.p:
    if p['f'].__class__ is Plume and p['f'].B[2]<-300:p['cache']=True
fabrique(a,OUT,TX,rough=.62,tn=1024,pas=8.)
