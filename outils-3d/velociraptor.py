# Velociraptor mongoliensis, environ 1,9 m. Proportions : squelette composite MPC-D 100/982, 100/985 et AMNH 6515 (Commons, CC BY 4.0), cou redressé ; crâne : moulage photographié (Commons, CC BY 3.0), AMNH 6515 et MPC-D 100/25 ; pied : MPC-D 100/985 (Commons, CC BY 4.0).
# Attesté : museau long, bas et creusé au milieu ; trois doigts griffus tournés l'un vers l'autre ; deuxième orteil relevé avec sa griffe en faucille ; attaches de plumes sur l'avant-bras, environ 14 grandes plumes d'après leur espacement (Turner, Makovicky et Norell 2007).
# Déduit de ses proches parents (Zhenyuanlong, Microraptor) : plumage du corps, plumes de la main et éventail de la queue. Couleurs supposées.
import sys,os
OUTILS,OUT,TX=sys.argv[-3],sys.argv[-2],int(sys.argv[-1]);sys.path[:0]=[os.path.dirname(os.path.abspath(__file__)),OUTILS]
from plumes import *
import plumes
S=3.5;a=Animal('velociraptor');H=np.random.default_rng(5);NOIR,GRIS,CREME,ROUX,SABLE,PEAU,BRUN=A(.024,.020,.019),A(.170,.105,.060),A(.62,.47,.29),A(.270,.100,.034),A(.400,.235,.105),A(.120,.092,.075),A(.070,.034,.020)
def barbes(L,w,C,k,relief=.012,**o):f=plumes.barbes(L/S,w/S,C,k,relief=relief,**o);return lambda u,v,P,n:(lambda c,r:(c,r*S))(*f(u,v,P,n))      # même grain de plume que l'Archaeopteryx, à l'échelle
# ---------- corps et cou : un seul tube, de la queue à la nuque
ST=[(0,0,54.6,.35,.32),(14,0,55.4,.55,.55),(27,0,56.0,.80,.85),(44,0,55.0,1.15,1.25),(60,0,53.0,1.6,1.8),(77,0,50.4,2.4,2.9),(90,0,48.0,3.7,4.6),(99,0,45.8,5.4,6.8),(108,0,44.2,6.6,8.4),(118,0,42.9,7.2,9.0),(128,0,42.0,7.1,8.5),(136,0,42.6,6.3,7.3),(142,0,44.6,5.3,6.2),(147,0,48.0,4.5,5.3),(151,0,52.2,3.95,4.6),(154.6,0,56.8,3.6,4.1),(158.4,0,60.8,3.35,3.6),(162.6,0,63.3,3.0,3.1),(166.4,0,64.2,2.1,2.1),(167.8,0,64.3,0,0)]
CO=Tube(ST);uz=lambda x,z:float(CO.S[np.argmin((CO.D[:,0]-x)**2+(CO.D[:,2]-z)**2)]);UQ=uz(90,48);UE=uz(139,43.8);UC=uz(147,48);UT=uz(161,62.6)
UU=[0,uz(30,55.9),uz(62,52.8),uz(92,47.6),uz(112,43.7),uz(141,44.7),uz(153.5,55.4),1.02];wc=chaine(UU,['queue3','queue2','queue1','bassin','torse','cou','cou2'])
def dos(u,n):                                                    # 1 : dos ou nuque, -1 : ventre ou gorge, même quand le cou se redresse
    t=CO.axe(np.atleast_1d(np.asarray(u,float)))[1];t/=np.linalg.norm(t,axis=1,keepdims=True);h=np.array([0,0,1.])-t*t[:,2:];h/=np.linalg.norm(h,axis=1,keepdims=True);return (np.atleast_2d(n)*h).sum(1)
def p_corps(u,v,P,n):
    b=fbm(P*np.array([1.2,4,4])/S,4,3);c=mel(np.broadcast_to(ROUX*.55,(len(u),3)),CREME*.60,ss(-.15,-.60,dos(u,n))*ss(UQ,UQ+.1,u));return c*(.5+.9*b)[:,None],.05*S*b
a.piece(CO,52,16,lambda u,X:wc(u),p_corps,dens=.30,ombre=lambda u:.22+0*u)
for q in(('bassin',(112,0,43.7),(92,0,47.6),''),('queue1',(92,0,47.6),(62,0,52.8),'bassin'),('queue2',(62,0,52.8),(30,0,55.9),'queue1'),('queue3',(30,0,55.9),(1,0,54.7),'queue2'),('torse',(112,0,43.7),(139,0,43.8),'bassin'),('cou',(141,0,44.2),(153.5,0,55.4),'torse'),('cou2',(153.5,0,55.4),(163,0,62.8),'cou')):a.os(*q)
# ---------- plumes modèles : chacune est peinte une fois, puis reprise partout
def modele(L,w,C,k,**o):
    h={x:o.pop(x) for x in('dense','duvet','relief') if x in o};return a.piece(Plume((0,0,-4000-9*k),(1,0,0),(0,0,1),L*S,w*S,**o),1,1,'bassin',barbes(L*S,w*S,C,k,**h),dens=1.,ombre=lambda u:0*u+.30)      # ombre légère : toutes les copies partagent celle d'une seule plume
uni=lambda c0,c1,p0=.45,p1=.95:(lambda u,t,b:mel(np.broadcast_to(c0,(len(u),3)),c1,ss(p0,p1,u+.25*(b-.5))))
def barre(n_,fond,bout=.80,clair=.8):                                     # grande plume barrée, bout sombre
    def f(u,t,b):
        w=.5+.5*np.cos(2*np.pi*(u*n_+.10*(b-.5)+.10*np.abs(t)));c=mel(np.broadcast_to(fond,(len(u),3)),NOIR*1.4,ss(.55,.72,w)*.92);c=mel(c,NOIR*1.2,ss(bout,bout+.05,u+.04*(b-.5)));return mel(c,CREME*.9,ss(.955,.975,u+.03*(b-.5))*clair)
    return f
REM=[modele(5.8,.62,barre(4.5,SABLE*1.15),10+i,asym=.80,dense=10.) for i in range(3)];REC=[modele(5.2,.72,barre(4.,ROUX*1.35,.80,0.),20+i,asym=.85,dense=10.) for i in range(2)]
COU=[modele(2.9,.62,lambda u,t,b:mel(uni(ROUX*.75,ROUX*1.15,.2,.8)(u,t,b),BRUN*.8,ss(.84,.90,u+.05*(b-.5))*.85),30+i,dense=11.) for i in range(3)];DOS=[modele(2.1,.54,uni(ROUX*(.66+.06*i),ROUX*(1.0+.12*i),.25,.85),40+i,dense=13.,duvet=.5) for i in range(2)]+[modele(2.1,.54,lambda u,t,b:mel(uni(ROUX*.66,ROUX*1.05,.2,.7)(u,t,b),BRUN,ss(.80,.90,u+.10*(b-.5))*.75),43,dense=13.,duvet=.5)]
NUI=[modele(2.1,.54,uni(BRUN*1.3,BRUN*(.75+.15*i),.3,.8),45+i,dense=13.,duvet=.5) for i in range(2)]
FLA=[modele(2.1,.54,uni(SABLE*.55,SABLE*1.15,.3,.95),50+i,dense=13.,duvet=.6) for i in range(2)];VEN=[modele(2.1,.54,uni(CREME*.60,CREME*1.05,.2,.8),60+i,dense=13.,duvet=.9) for i in range(2)]
MNU=[modele(1.2,.32,uni(BRUN*1.3,BRUN*.8,.1,.8),65+i,dense=20.,duvet=1.2) for i in range(2)];NUQ=[modele(1.2,.32,uni(ROUX*.70,ROUX*(1.05+.12*i),.0,.8),70+i,dense=20.,duvet=1.2) for i in range(2)];GOR=[modele(1.2,.32,uni(CREME*.60,CREME*1.05,.2,.8),80+i,dense=20.,duvet=.9) for i in range(2)];MAS=[modele(1.,.27,uni(NOIR*1.8,NOIR*1.0,.2,.8),90+i,dense=24.,duvet=.8) for i in range(2)]
pi=lambda L:L[H.integers(len(L))]
def var_corps(P,n,u):
    h=float(dos(u,n)[0])+.10*(H.random()-.5);x=P[0];bande=math.cos(2*math.pi*(x+4*abs(h))/12.5)>(.25 if u<UQ+.02 else .60 if h>.30 else 2)
    if u>UC-.01:return pi((MNU if h>.60 else NUQ) if h>-.35 else GOR)
    if h>.05:return pi(NUI) if bande or h>.80 else pi(DOS)
    return pi(FLA if h>-.55 else VEN)
lo=lambda u:S*float(np.interp(u,[0,UQ*.55,UQ,UE,UC,UT,1],[.9,1.2,1.55,1.60,1.20,.95,.8]))
R=[];u=uz(40,55.3)
while u<uz(166.8,64.2):R.append(u);u+=lo(u)*(.38 if u<UC else .28)/CO.L
couvre(a,CO,R,lambda u:lo(u)*(.44 if u<UC else .37),lo,lambda u:lo(u)*(.27 if u<UC else .31),wc,var_corps,H,lever=.07,rentre=.025*S)
# ---------- queue : éventail étagé, une paire de plumes par vertèbre
XQ=np.linspace(66,2.,20)
for i,x in enumerate(XQ):
    zc=float(np.interp(x,[p[0] for p in ST[:9]],[p[2] for p in ST[:9]]));k=i/19;an=math.radians(np.interp(k,[0,.5,1],[36,34,12]));l=np.interp(k,[0,.3,.7,1],[10.,17.,22.,20.]);w_=wc(np.array([uz(x,zc)]));z={o:float(b[0]) for o,b in w_.items()};po=lambda u_,X,z=z:{o:np.full(len(u_),b) for o,b in z.items()};r=float(np.interp(x,[p[0] for p in ST[:9]],[p[3] for p in ST[:9]]))
    a.piece(Plume((x,r*.5,zc-.10*(i%2)),(-math.cos(an),math.sin(an),.02),(0,.10,1),l,2.5,asym=.85,arc=.045,chute=.03),[0,.15,.35,.6,.8,.92,.98,1],4,po,None,sym=True,ile=REC[i%2])
    for dz in(.35,-.40):
        for f,e in((.30,-.6),(.62,1.1)):a.piece(Plume((x+e,r*f,zc+dz*(1.5-f)),(-math.cos(an*.8*f),math.sin(an*.8*f),dz*.10),(0,.25,np.sign(dz)),7.2,1.7,chute=.07,doux=.3),[0,.4,.8,.95,1],2,po,None,sym=True,ile=pi(DOS if dz>0 else FLA))
# ---------- bras : replié ici ; le jeu l'ouvre avec la table imprimée à la fin
S_=np.array([137.,6.4,40.6]);h0,h1=un((-.86,.20,-.47)),un((-.30,.93,.02));f0,f1=un((.94,.14,-.26)),un((.62,.78,-.04));m0,m1=un((.34,.05,-.94)),un((.25,.94,-.10));LH,LF,LM=14.5,12.,6.6;N0,N1=un((.05,1.,.20)),un((-.05,-.05,1))
E_=S_+h0*LH;P_=E_+f0*LF;M_=P_+m0*LM
for q in(('aile',S_,E_,'torse'),('avant',E_,P_,'aile'),('main',P_,M_+m0*8,'avant')):a.os(*q,True)
def peau_bras(u,v,P,n):b=fbm(P*3/S,4,8);d,_=centres(P*1.9,7,.8);e=ss(.62,.3,d);return mel(np.broadcast_to(ROUX*.5,(len(u),3)),PEAU*.8,ss(.70,.80,u))*((.5+.9*b)*(.7+.3*e))[:,None],.04*S*b+.05*e
pt=lambda p,r,k=1.:(*p,r,r*k)
BR=Tube([pt(S_-h0*4+(0,-3.0,.8),3.2),pt(S_,3.7),pt(S_+h0*6,3.0),pt(E_-h0*2,2.0),pt(E_+(-.7,0,-.15),1.6),pt(E_+f0*3,2.0),pt(E_+f0*7,1.6),pt(P_-f0*1.5,1.25),pt(P_+(.3,0,0),1.25),pt(P_+m0*2.6,1.25),pt(P_+m0*5.4,1.15),pt(M_,1.0),(*(M_+m0*.7),0,0)],large=(1,0,.2));ub=[0]+[float(BR.S[np.argmin(((BR.D[:,:3]-p)**2).sum(1))]) for p in(E_,P_)]+[1.05];wb=chaine(ub,['aile_G','avant_G','main_G'])
a.piece(BR,32,11,lambda u,X:wb(u),peau_bras,sym=True,dens=.5,ombre=lambda u:.35+0*u)
TAB={'aile':axe_angle(rot(h0,N0,h1,N1))};RH=rot(h0,N0,h1,N1);RF=rot(f0,N0,f1,N1);RM=rot(m0,N0,m1,N1);TAB['avant'],TAB['main']=axe_angle(RH.T@RF),axe_angle(RF.T@RM)
nt,ns,np_=3,14,7;N=ns+np_+nt                                      # 14 plumes sur l'avant-bras
for i in range(N):
    if i<nt:k=i/nt;B=E_-h0*(5.5-5.*k);par,Rp='aile',RH;l=12.+4.*k
    elif i<nt+ns:k=(i-nt)/(ns-1);B=E_+f0*LF*(.02+.95*k);par,Rp='avant',RF;l=np.interp(k,[0,1],[16.,20.])
    else:k=(i-nt-ns)/(np_-1);B=P_+m0*(.5+5.4*k);par,Rp='main',RM;l=np.interp(k,[0,.4,1],[20.5,20.,15.])
    s=i/(N-1);d0=un(np.array([-.96,-.02,-.12])*(1-s)+np.array([-.86,.015,-.50])*s);an=math.radians(np.interp(i,[0,nt,nt+ns-1,N-1],[0,6,22,58]));d1=np.array([-math.cos(an),math.sin(an),-.03]);n_=un(N0+np.cross(N0,d0)*.10);B=B-N0*(.15+.045*i)
    nom='r%d'%i;a.os(nom,B,B+d0*l,par,True);TAB[nom]=axe_angle(Rp.T@rot(d0,N0,d1,N1))
    a.piece(Plume(B,d0,n_,l,2.15,asym=.80,arc=.035+.04*s,chute=.045,bombe=.10,bout=.26),[0,.12,.3,.5,.7,.85,.94,.985,1],4,nom+'_G',None,sym=True,ile=REM[i%3])
    for g in((1,-1) if i>=nt else (1,)):
        a.piece(Plume(B+N0*g*.5+d0*.3,un(d0+N0*g*.045),N0*g+np.cross(N0,d0)*.12,l*(.46 if g>0 else .36),2.1,arc=.03*g,chute=.01,bombe=.12),[0,.3,.6,.85,.96,1],2,nom+'_G',None,sym=True,ile=COU[i%3] if g>0 else FLA[i%2])
        if g>0:a.piece(Plume(B+N0*g*.8,un(d0+N0*g*.11),N0*g+np.cross(N0,d0)*.12,6.2,1.75,chute=.03,bombe=.16,doux=.3),[0,.35,.7,.93,1],2,nom+'_G',None,sym=True,ile=COU[(i+1)%3])
couvre(a,BR,np.r_[np.arange(.05,.74,.60*S/BR.L)],.56*S,1.45*S,.40*S,wb,lambda P,n,u:pi(DOS) if n@N0>-.2 or u<ub[1]+.08 else pi(FLA),H,lever=.10,dire=lambda P,n,u:un((-.9,0,-.36)) if u<ub[2]-.02 else un((-.80,0,-.60)),sym=False,garde=lambda P,n,u:P[1]>.7,rentre=.05*S)
for p in a.p:
    if p['f'].__class__ is Plume and p['f'].B[1]>0 and not p['sym'] and p['f'].B[2]>-300:p['sym']=True
# doigts : trois, libres, longs, griffes en crochet
def p_doigt(u,v,P,n):s_=.5+.5*np.cos(2*np.pi*u*15);b=fbm(P*9/S,3,14);d=ss(-.3,.6,n@N0);dd,_=centres(P*2.2,8,.8);e=ss(.62,.3,dd);c=mel(np.broadcast_to(PEAU,(len(u),3)),NOIR*2.,d*.55);return c*((.55+.5*b+.18*s_*d)*(.72+.28*e))[:,None],S*(.016*s_*d+.012*b)+.04*e
def p_griffe(u,v,P,n):b=fbm(P*np.array([6,6,6])/S,3,15);st=.5+.5*np.cos(2*np.pi*v*9);return mel(np.broadcast_to(A(.115,.085,.062),(len(u),3)),A(.012,.010,.010),ss(.05,.65,u))*(.7+.5*b)[:,None],.006*S*b+.02*st*ss(.8,.2,u)
def griffe(B,d,cb,L,r,os_,sym=True,ang=1.75,fin=.62):
    B,d,cb=np.asarray(B,float),un(d),un(cb);T=Tube([(*(B+d*L*math.sin(t*ang)/ang*1.35+cb*L*(1-math.cos(t*ang))/ang*1.35),r*(1-t**1.6)*fin+4e-3,r*(1-t**1.6)*1.+4e-3) for t in np.linspace(0,1,9)],large=np.cross(d,cb));a.piece(T,10,8,os_,p_griffe,sym=sym,dens=1.6)
bord=un(np.cross(N0,m0));bord=bord if bord[0]>0 else -bord
for b0,d,L,cu,gl in((P_+m0*1.6+bord*1.1,un(m0*.86+bord*.52),6.2,.18,4.6),(P_+m0*6.0+bord*.5,un(m0+bord*.20),11.6,.16,4.4),(P_+m0*5.6+N0*.9-bord*.4,un(m0+bord*.02+N0*.10),9.6,.2,3.6)):
    q=[b0+d*L*t+bord*.10*L*math.sin(t*3.1) for t in np.linspace(0,1,8)];rr=[.92,.70,.82,.62,.62,.72,.60,.54];a.piece(Tube([pt(p,r) for p,r in zip(q,rr)]+[(*(q[-1]+d*.2),0,0)],large=N0),18,9,'main_G',p_doigt,sym=True,dens=1.4);griffe(q[-1]-d*.2,un(d+bord*.35),un(-bord-m0*.05),gl,.66,'main_G')
# ---------- pattes
HA,GE,CH,BO=np.array([109.5,4.6,44.8]),np.array([117.6,8.6,29.6]),np.array([102.8,7.9,11.6]),np.array([108.6,7.9,1.75])
CU=Tube([pt(HA+(-3,-2.0,3.2),4.6),pt(HA+(1.0,.6,.0),6.0),pt(HA*.50+GE*.50,5.2),pt(GE+(-.2,.1,.7),3.3),pt(GE+(-.3,.1,-2.0),2.9),pt(GE*.72+CH*.28,3.05),pt(GE*.42+CH*.58,2.0),pt(GE*.14+CH*.86,1.25),pt(CH,1.15),(*(CH+(.1,0,-.4)),0,0)],large=(0,1,0));uk=float(CU.S[np.argmin(((CU.D[:,:3]-GE)**2).sum(1))]);wj=chaine([0,uk,1.02],['cuisse_G','jambe_G'])
a.os('cuisse',HA,GE,'bassin',True);a.os('jambe',GE,CH,'cuisse',True);a.os('pied',CH,BO,'jambe',True);a.os('orteils',BO,BO+(10,0,0),'pied',True)
def p_pied(u,v,P,n):                                             # plaques sur le devant, petites écailles ailleurs
    l_=P[:,2].max()>5.2;s_=np.abs(((P[:,2] if l_ else P[:,0])*1.0)%1-.5)*2;f=ss(.2,.6,n[:,0] if l_ else n[:,2]);d,t=centres(P*1.7,3,.8);e=ss(.62,.3,d);b=fbm(P*5/S,3,19);c=np.broadcast_to(PEAU*1.15,(len(u),3))*(.55+.35*b)[:,None]*(1-.45*f*ss(.80,.97,s_))[:,None]*(1-.30*(1-f)*(1-e))[:,None];return mel(c,NOIR*1.5,.35*ss(.4,.7,b)),S*(.03*f*ss(1.,.8,s_)+.022*(1-f)*e)
a.piece(CU,28,12,lambda u,X:wj(u),lambda u,v,P,n:(lambda b,c:(mel(np.broadcast_to(ROUX*.7,(len(u),3)),PEAU,ss(uk+.45*(1-uk),uk+.62*(1-uk),u))*(.45+.9*b)[:,None],.04*S*b))(fbm(P*2.5/S,4,18),0),sym=True,dens=.35,ombre=lambda u:.30+0*u)
CUL=[modele(2.2,.46,uni(SABLE*.60,SABLE*1.15,.35,.95),100+i,dense=13.,duvet=1.) for i in range(2)]
lc=lambda u:S*float(np.interp(u,[0,uk,uk+.5*(1-uk),1],[1.25,1.30,1.25,1.05]));couvre(a,CU,np.arange(.06,uk+.72*(1-uk),.50*S/CU.L),.50*S,lc,lambda u:lc(u)*.25,wj,lambda P,n,u:pi(DOS) if u<uk*.85 and n[1]>-.3 else pi(CUL),H,lever=.11,dire=lambda P,n,u:un((-.50,.05,-.86)) if u<uk else un((-.72,.03,-.68)),sym=False,garde=lambda P,n,u:P[1]>1.2,rentre=.04*S)
for p in a.p:
    if p['f'].__class__ is Plume and p['f'].B[1]>.5 and not p['sym'] and p['f'].B[2]>0:p['sym']=True
a.piece(Tube([pt(CH+(-.35,0,2.6),1.15),pt(CH+(-.15,0,.9),1.30),pt(CH,1.42),pt(CH*.75+BO*.25,1.08),pt(CH*.4+BO*.6,1.10),pt(BO+(-.35,0,1.0),1.42),pt(BO+(.25,0,0),1.48),(*(BO+(1.1,0,-.2)),0,0)],large=(0,1,0)),18,11,lambda u,X:{'pied_G':np.ones(len(u))},p_pied,sym=True,dens=1.5)
def orteil(an,L,r,gr,no=4):
    an=math.radians(an);d=np.array([math.cos(an),math.sin(an),0]);B=BO+d*.2;Q=[];n=no*3
    for i in range(n+1):
        t=i/n;z=r*.92+.07;k=1+.17*math.cos(2*math.pi*t*no);Q.append((*(B*[1,1,0]+d*L*t+[0,0,max(z,BO[2]*(1-t*4)+z*t*4) if t<.25 else z]),r*k*(1-.25*t),r*k*(1-.28*t)))
    e=np.array(Q[-1][:3]);T=Tube(Q+[(*(e+d*.3),0,0)],large=(-d[1],d[0],0));a.piece(T,3*no+6,10,'orteils_G',p_pied,sym=True,dens=1.5);griffe(e-d*.35+[0,0,.12],un(d+[0,0,.30]),(-d[0]*.1,-d[1]*.1,-1),gr,r*.62,'orteils_G')
orteil(2,9.6,1.02,3.6);orteil(26,8.8,.98,3.2,no=5)
BF=BO+[.4,-1.75,.5];q=[BF+np.array(p) for p in((-.6,.3,.1),(.7,0,.9),(1.7,0,2.2),(2.3,-.05,3.4),(2.9,-.05,4.4),(3.7,-.05,5.1))];a.os('griffe',BF,BF+(3.7,0,5.1),'pied',True)      # deuxième orteil, relevé, et sa griffe en faucille
a.piece(Tube([pt(p,r) for p,r in zip(q,(1.05,1.15,1.0,1.12,1.02,.92))]+[(*(q[-1]+(.35,0,.12)),0,0)],large=(0,1,0)),14,10,'griffe_G',p_pied,sym=True,dens=1.5);griffe(q[-1]+[-.35,0,-.05],(.72,-.02,.70),(.62,0,-.78),6.6,.98,'griffe_G',ang=1.75,fin=.46)
PO=CH*.30+BO*.70+[-.4,-1.1,0];q=[PO+np.array([.1*t,-1.0*t,-2.2*t]) for t in np.linspace(0,1.2,5)];a.piece(Tube([pt(p,r) for p,r in zip(q,(.60,.60,.54,.58,.46))]+[(*(q[-1]+(0,-.1,-.2)),0,0)],large=(1,0,0)),9,8,'pied_G',p_pied,sym=True,dens=1.4);griffe(q[-1],(.35,-.40,-.7),(.5,.1,-.4),2.0,.42,'pied_G')      # premier orteil, petit
# ---------- tête : mesurée sur le moulage ; x de l'arrière (0) au bout du museau (1), z au-dessus de la ligne de la bouche
LT=22.8;XT=[-.03,.0,.06,.15,.264,.38,.49,.61,.72,.80,.87,.93,.965,.99,1.004];TOP=[.12,.225,.285,.308,.298,.268,.232,.196,.172,.170,.178,.166,.132,.080,.018];LAR=[.0,.085,.128,.150,.150,.126,.100,.080,.068,.062,.057,.047,.036,.022,.0];XM=[-.03,.03,.12,.25,.40,.55,.70,.83,.92,.965,.985];BAS=[.03,.075,.105,.122,.114,.100,.090,.080,.064,.040,.008]
CR=Crane((164.2,0,62.2),-11,LT,XT,TOP,LAR,XM,BAS);tw,loc,TA,TH=CR.w,CR.loc,CR.a,CR.h;top,lar,bas=CR.top,CR.lar,CR.bas
OE=np.array([.268,.128,.172]);RO=.052
def p_tete(u,v,P,n):
    x,y,z=loc(P);Q=P/S;b=fbm(Q*4,4,22);b2=fbm(Q*14,3,23);mu=ss(.40,.50,x+.10*(b-.5)-.30*np.maximum(z-.12,0));d,t=centres(P*(2.6+1.2*ss(.5,.9,x))[:,None],5,.8);e=ss(.60,.28,d);h=z/np.maximum(top(np.clip(x,0,1)),.02);c=mel(np.broadcast_to(ROUX*.6,(len(u),3)),CREME*.6,ss(.045,.0,z)*ss(.55,.3,x)*.7)
    pe=mel(np.broadcast_to(PEAU*1.05,(len(u),3)),NOIR*1.9,ss(.52,.86,h+.35*(b-.5))*.88);pe=mel(pe,A(.52,.36,.20),ss(.075,.030,z+.02*(b-.5))*.80);pe=mel(pe,A(.38,.050,.020),np.exp(-(np.hypot((x-.47)/.105,(z-.150)/.040))**4)*.80)      # lèvres claires, tache rouge devant l'oeil
    c=mel(c,pe*(1-.38*(1-e))[:,None],mu);na=np.hypot((x-.885)/.026,(z-.112)/.0125);c=mel(c,A(.004,.003,.003),ss(1.25,.7,na)*.95);fo=np.exp(-(np.hypot((x-.50)/.085,(z-.125)/.042))**4);li=ss(.0065,.002,z)*(n@TH<.6);c=mel(c,A(.010,.007,.006),li*ss(.20,.26,x)*.8)
    pal=(n@TH<-.6)*(z<.012)*ss(.2,.3,x);c=mel(c,A(.30,.085,.075),pal*.9);pau=ss(1.9,1.2,np.hypot(x-OE[0],z-OE[2])/RO);c=mel(c,NOIR*1.1,pau*.85);return c*(.62+.45*b+.35*b2)[:,None],S*(.012*mu*e-.07*ss(1.35,.5,na)+.02*(1-mu)*b2+.010*b2*mu-.10*fo)
def p_mach(u,v,P,n):
    x,y,z=loc(P);Q=P/S;b=fbm(Q*4,4,24);b2=fbm(Q*14,3,25);mu=ss(.36,.50,x+.10*(b-.5));d,t=centres(P*2.9,6,.8);e=ss(.60,.28,d);c=mel(np.broadcast_to(CREME*.6,(len(u),3)),mel(np.broadcast_to(A(.52,.36,.20),(len(u),3)),PEAU*1.2,ss(-.03,-.075,z+.02*(b-.5))),mu);g=(n@TH>.6);c=mel(c*(1-.32*mu*(1-e))[:,None],A(.26,.075,.065),g*1.);c=mel(c,A(.010,.007,.006),(ss(-.0075,-.0035,z)*(1-g))*ss(.20,.26,x)*.7);return c*(.62+.45*b+.35*b2)[:,None],S*(.012*mu*e*(1-g)+.01*b2)
a.os('tete',tw(.06,0,.10),tw(.95,0,.08),'cou2');a.os('machoire',tw(.09,0,-.02),tw(.95,0,-.04),'tete')
f_tete,f_mach=CR.haut,CR.mach;a.piece(Nappe(f_tete,LT*1.1,LT*.80,(.5,.5,TH)),34,24,'tete',p_tete,dens=2.1,ombre=lambda u:.45+0*u);a.piece(Nappe(f_mach,LT*1.05,LT*.58,(.5,.0,-TH)),28,16,'machoire',p_mach,dens=1.8,ombre=lambda u:.45+0*u)
def p_dent(u,v,P,n):return mel(np.broadcast_to(A(.42,.32,.20),(len(u),3)),A(.72,.64,.48),ss(.0,.5,u)),0*u
il=None
for os_,g,X_ in(('tete',-1,np.r_[np.linspace(.975,.90,4),np.linspace(.865,.52,11)]),('machoire',1,np.linspace(.955,.50,13))):      # dents recourbées vers l'arrière, cachées gueule fermée
    for i,x in enumerate(X_):
        l=.044*(1-.45*ss(.75,.5,np.array([x]))[0])*(.85+.3*H.random())*(1 if g<0 else .72);b=tw(x,float(lar(x))*.74,.010*(g<0)-.012*(g>0));e=b+TH*g*l*LT-TA*.012*LT;j=a.piece(Tube([(*b,.26,.15),(*(b*.6+e*.4+TA*.05),.21,.12),(*(b*.25+e*.75+TA*.03),.12,.07),(*e,0,0)],large=TA),4,6,os_,p_dent,sym=True,ile=il,dens=1.);il=j if il is None else il
def f_lang(u,v):x=.26+.54*u;th=2*np.pi*v;w=.036*np.sqrt(np.clip(1-(2*u-1)**4,0,1));return tw(x,w*np.cos(th),-.012+.010*np.sin(th)*np.sqrt(np.clip(1-(2*u-1)**4,0,1)))
a.piece(Nappe(f_lang,LT*.5,LT*.1,(.5,.25,TH)),10,8,'machoire',lambda u,v,P,n:(np.broadcast_to(A(.36,.10,.09),(len(u),3))*(.7+.5*fbm(P*2.5,3,26))[:,None],0*u))
DO=un(TA*.20+np.array([0,1.,0])+TH*.10);CE=tw(*OE)-DO*.4;oeil(a,CE,DO,RO*LT,A(.62,.30,.025),NOIR*1.9,h=TH)
for g in(1,):a.piece(Tube([pt(tw(x,y,z),r*LT) for x,y,z,r in((.13,.112,.258,.010),(.19,.132,.250,.019),(.27,.140,.241,.020),(.35,.127,.220,.015),(.42,.105,.200,.005))],large=TH),12,8,'tete',lambda u,v,P,n:(lambda b:(BRUN*1.3*(.6+.8*b)[:,None],.03*S*b))(fbm(P*3,3,31)),sym=True,dens=1.8)      # arcade au-dessus de l'oeil
class Peau:                                                      # la tête vue comme un tube, pour y poser ses petites plumes
    L=LT
    def __init__(s,f,t):s.f,s.n_=f,Nappe(f,LT,LT,t)
    def __call__(s,u,v):return s.f(np.asarray(u,float),np.asarray(v,float))
    def normale(s,u,v):return s.n_.normale(np.asarray(u,float),np.asarray(v,float))
def gt(P,n,u):x,y,z=[float(q[0]) for q in loc(P[None])];return x<.40 and z>.020 and not(-.15<(x-OE[0])/RO<3.2 and abs(z-OE[2]-.10*(x-OE[0]))<RO*1.15) and math.hypot(x-OE[0],z-OE[2])>RO*1.45 and y>=-1e-6 and not(abs(z-.250)<.030 and .10<x<.42 and y>.10)
def vt(P,n,u):x,y,z=[float(q[0]) for q in loc(P[None])];return pi(MAS if abs(z-.165)<.045 or z>.272 else NUQ if z>.085 else GOR)
pete=lambda u:{'tete':np.array([1.])};lt=lambda u:S*float(np.interp(u,[0,.20,.38],[.86,.58,.40]))
couvre(a,Peau(f_tete,(.5,.5,TH)),np.arange(.030,.37,.022),lambda u:.25*S if u<.26 else .19*S,lt,lambda u:lt(u)*.28,pete,vt,H,lever=.12,garde=gt,rentre=.03*S,nu=(0,.5,.86,1),dire=lambda P,n,u:-TA-TH*.12)
couvre(a,Peau(f_mach,(.5,.0,-TH)),np.arange(.04,.32,.032),.25*S,lambda u:.6*S,lambda u:.16*S,lambda u:{'machoire':np.array([1.])},lambda P,n,u:pi(GOR),H,lever=.07,garde=lambda P,n,u:n@TH<.3 and P[1]>=-1e-6,rentre=.03*S,nu=(0,.5,.86,1),dire=lambda P,n,u:-TA+TH*.05)
print('plumes',sum(p['f'].__class__ is Plume for p in a.p),'faces',sum((len(p['u'])-1)*(p['nv'] if np.isscalar(p['nv']) else len(p['nv'])-1)*(2 if p['sym'] else 1) for p in a.p))
json.dump(TAB,open(OUT+'/velociraptor.json','w'),separators=(',',':'))
for p in a.p:
    if p['f'].__class__ is Plume and p['f'].B[2]<-300:p['cache']=True
D=np.array([100.,0,0])                                             # le modèle est centré sur l'animal
class Decale:
    def __init__(s,f):s.f,s.L,s.per,s.normale=f,f.L,f.per,f.normale
    def __call__(s,u,v):return s.f(u,v)-D
for p in a.p:
    p['f']=Decale(p['f'])
    if p['peau']:p['peau']=lambda u,v,P,n,q=p['peau']:q(u,v,P+D,n)
a.bones=[(n,p-D,q-D,pa) for n,p,q,pa in a.bones]
fabrique(a,OUT,TX,rough=.80,tn=1024,pas=28.,ech=.0095)
