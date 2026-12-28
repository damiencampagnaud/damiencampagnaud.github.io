# Dodo (Raphus cucullatus), 70 cm de haut (62,6 à 75 cm). Corps et pattes relevés sur le squelette du « Comparison of the skeletal anatomy of the dodo and solitaire » (Commons) et celui de Paris (« Paris dodo skeleton », Commons) ; tête sur le crâne d'Oxford (« Oxford Dodo skull », Commons) et la tête séchée d'Oxford, seule peau de dodo conservée ; allure de l'oiseau peint d'après nature par Ustad Mansur vers 1625 (« DodoMansur », Commons) : ventre rond mais dos horizontal, pas l'oiseau trop gras des cages d'Europe.
# Attesté par les os : bec renflé et crochu, front bombé, ailes minuscules, pattes fortes. Décrit au XVIIe siècle : plumage gris-brun, face nue grise, bec noir, jaune et vert, pattes jaunes, touffe de plumes claires. Supposés : nuances exactes, dessin des plumes.
import sys,os
OUTILS,OUT,TX=sys.argv[-3],sys.argv[-2],int(sys.argv[-1]);sys.path[:0]=[os.path.dirname(os.path.abspath(__file__)),OUTILS]
from plumes import *
import plumes
S=2.3;a=Animal('dodo');H=np.random.default_rng(6);NOIR,GRIS,BRUN,FAUVE,CREME,PEAU,PATTE,CORNE=A(.022,.020,.020),A(.235,.208,.190),A(.165,.120,.090),A(.540,.400,.260),A(.800,.735,.620),A(.520,.470,.410),A(.680,.390,.065),A(.660,.450,.110)
def barbes(L,w,C,k,relief=.012,**o):f=plumes.barbes(L/S,w/S,C,k,relief=relief,**o);return lambda u,v,P,n:(lambda c,r:(c,r*S))(*f(u,v,P,n))
pt=lambda p,r,k=1.:(*p,r,r*k)
# ---------- corps et cou : un seul tube, du croupion à la nuque
ST=[(-21.5,0,38.4,1.,1.),(-19,0,38.2,5.,5.4),(-14.5,0,37.2,9.4,10.),(-8,0,35.4,12.4,13.5),(-1,0,33.8,13.7,15.3),(6,0,33.2,13.6,15.7),(12.8,0,34.6,12.2,14.4),(18.4,0,38.0,9.6,11.6),(22.0,0,43.2,7.2,8.7),(23.4,0,49.0,5.7,6.6),(23.0,0,54.4,5.0,5.6),(22.4,0,59.0,4.9,5.4),(23.6,0,62.6,4.6,4.8),(26.2,0,64.8,3.2,3.2),(27.4,0,65.3,0,0)]
CO=Tube(ST);uz=lambda x,z:float(CO.S[np.argmin((CO.D[:,0]-x)**2+(CO.D[:,2]-z)**2)]);UQ=uz(-13,37.);UC=uz(21.2,41.8);UT=uz(22.6,58)
UU=[0,uz(-15.5,37.4),uz(-1,33.8),uz(18.8,38.4),uz(23.4,50),1.02];wc=chaine(UU,['queue','bassin','torse','cou1','cou2'])
def dos(u,n):t=CO.axe(np.atleast_1d(np.asarray(u,float)))[1];t/=np.linalg.norm(t,axis=1,keepdims=True);g_=np.array([-.75,0,1.]);h=g_-t*(t@g_)[:,None];h/=np.linalg.norm(h,axis=1,keepdims=True);return (np.atleast_2d(n)*h).sum(1)
def p_corps(u,v,P,n):b=fbm(P*np.array([1.2,4,4])/S,4,3);c=mel(np.broadcast_to(BRUN*.9,(len(u),3)),FAUVE*.6,ss(-.15,-.60,dos(u,n)));return c*(.5+.9*b)[:,None],.05*S*b
a.piece(CO,48,20,lambda u,X:wc(u),p_corps,dens=.26,ombre=lambda u:.22+0*u)
for q in(('bassin',(-3,0,36),(-14.5,0,38),''),('queue',(-14.5,0,39),(-26,0,45),'bassin'),('torse',(-3,0,36),(16.5,0,36.5),'bassin'),('cou1',(18.6,0,39),(23.4,0,50.5),'torse'),('cou2',(23.4,0,50.5),(22.6,0,61.5),'cou1')):a.os(*q)
# ---------- plumes modèles
def modele(L,w,C,k,**o):
    h={x:o.pop(x) for x in('dense','duvet','relief') if x in o};return a.piece(Plume((0,0,-4000-9*k),(1,0,0),(0,0,1),L*S,w*S,**o),1,1,'bassin',barbes(L*S,w*S,C,k,**h),dens=1.,ombre=lambda u:0*u+.30)
uni=lambda c0,c1,p0=.45,p1=.95:(lambda u,t,b:mel(np.broadcast_to(c0,(len(u),3)),c1,ss(p0,p1,u+.25*(b-.5))))
def lisere(c0,c1,bord,p=.86):                                      # plume sombre au bord clair
    f=uni(c0,c1,.2,.8);return lambda u,t,b:mel(f(u,t,b),bord,ss(p,p+.07,np.maximum(u,.30+.62*np.abs(t)*ss(.3,.7,u))+.07*(b-.5))*.80)
DOS=[modele(3.0,.62,lisere(GRIS*(.80+.15*i),BRUN*1.0,FAUVE*(.42+.10*i)),10+i,dense=11.,duvet=.8) for i in range(3)];NUI=[modele(3.0,.62,lisere(GRIS*.70,BRUN*.62,GRIS*1.5,.90),15+i,dense=11.,duvet=.8) for i in range(2)]
FLA=[modele(3.0,.62,lisere(GRIS*(.95+.15*i),BRUN*(1.45+.2*i),FAUVE*(.68+.12*i)),20+i,dense=11.,duvet=.9) for i in range(3)];VEN=[modele(3.0,.62,uni(FAUVE*.55,FAUVE*(1.05+.2*i)+GRIS*.3,.2,.85),30+i,dense=11.,duvet=1.3) for i in range(2)]
COL=[modele(1.7,.44,uni(BRUN*.85,BRUN*(1.5+.35*i)+GRIS*.25,.1,.85),40+i,dense=16.,duvet=1.1) for i in range(2)];NUQ=[modele(1.7,.44,uni(BRUN*.36,BRUN*(.40+.14*i),.1,.8),45+i,dense=16.,duvet=1.1) for i in range(2)];GOR=[modele(1.7,.44,uni(BRUN,FAUVE*(.50+.14*i)+GRIS*.12,.1,.8),50+i,dense=16.,duvet=1.1) for i in range(2)]
AIL=[modele(4.6,.60,uni(FAUVE*.8,CREME*A(.80,.72,.58)*(1.+.12*i),.05,.55),60+i,asym=.8,dense=10.) for i in range(2)];COU=[modele(2.4,.56,lisere(FAUVE*(.75+.15*i),FAUVE*1.1,CREME*.95),63+i,dense=11.,duvet=.7) for i in range(2)];CAU=[a.piece(Plume((0,0,-4900-9*i),(1,0,0),(0,0,1),14,3.2),1,1,'bassin',poils(lambda u,b,i=i:mel(np.broadcast_to(GRIS*2.2,(len(u),3)),CREME*A(1.05,1.,.90)*(1.10+.15*i),ss(.02,.40,u+.2*(b-.5))),81+i,13),dens=1.3,ombre=lambda u:.55+0*u) for i in range(3)]      # plumes de la queue : brins effilochés
pi=lambda L:L[H.integers(len(L))]
def var_corps(P,n,u):
    h=float(dos(u,n)[0])+.16*(H.random()-.5)
    if u>UC-.01:h+=.55*(H.random()-.5)+.9*float(ss(UT-.10,UT+.06,u));return pi(NUQ if h>.42 else COL if h>-.38 else GOR)
    return pi(NUI if h>.76 else DOS if h>.10 else FLA if h>-.58 else VEN)
lo=lambda u:S*float(np.interp(u,[0,UQ,UC-.20,UC-.08,UC+.05,UT,1],[2.0,2.15,1.95,1.50,1.10,.86,.74]))
creux=lambda P,n,u:UC-.12<u<UC+.05 and float(dos(u,n)[0])>.42
R=[];u=uz(-20.5,38.3)
while u<uz(26.2,64.8):R.append(u);u+=lo(u)*(.31 if u<UC else .29)/CO.L
couvre(a,CO,R,lambda u:lo(u)*(.37 if u<UC else .38),lo,lambda u:lo(u)*(.225 if u<UC else .26),wc,var_corps,H,lever=.095,rentre=.015*S,garde=lambda P,n,u:not creux(P,n,u))
couvre(a,CO,np.arange(UC-.125,UC+.055,.32*S/CO.L),.42*S,1.15*S,.27*S,wc,lambda P,n,u:pi(NUQ if u>UC-.03 else NUI),H,lever=.05,rentre=.02*S,garde=creux)
# ---------- queue : touffe de plumes claires, haute et recourbée
for i in range(56):                                              # réparties en pompon, chacune retombe vers l'extérieur
    k=(i+.5)/56;an=(i*2.39996)%(2*math.pi)-math.pi;an=an*.60;el=math.radians(82-72*k**.8);h_=np.array([-math.cos(an),math.sin(an),0]);z_=np.array([0,0,1.]);d=h_*math.cos(el)+z_*math.sin(el);B=np.array([-15.2,0,42.4])+h_*1.9*k+z_*(1.4-2.2*k)
    a.piece(Plume(B,d,z_*math.cos(el)-h_*math.sin(el),10.8*(.82+.35*H.random()),2.7,asym=1.,arc=.30*(H.random()-.5),chute=.58+.30*H.random(),bombe=.55,doux=.45,bout=.30,base=.45),[0,.16,.32,.46,.58,.69,.79,.89,1],2,lambda u_,X:{'queue':np.ones(len(u_))},None,ile=CAU[i%3],mat='poil')
# ---------- aile : toute petite, repliée contre le flanc
S_,E_,P_=np.array([14.2,10.6,40.]),np.array([4.4,15.4,37.6]),np.array([10.8,16.4,32.2]);a.os('aile',S_,E_,'torse',True);a.os('avant',E_,P_,'aile',True)
AI=Tube([pt(S_+(1.2,-4.6,.2),1.5),pt(S_+(0,-.9,0),2.1),pt(S_*.5+E_*.5,2.0),pt(E_,1.65),pt(E_*.5+P_*.5,1.45),pt(P_,1.1),(*(P_+(.6,0,-.5)),0,0)],large=(1,0,1));ue=float(AI.S[np.argmin(((AI.D[:,:3]-E_)**2).sum(1))]);wa=chaine([0,ue,1.02],['aile_G','avant_G'])
a.piece(AI,20,10,lambda u,X:wa(u),lambda u,v,P,n:(np.broadcast_to(FAUVE*.6,(len(u),3))*(.5+.9*fbm(P*3/S,4,8))[:,None],0*u),sym=True,dens=.4,ombre=lambda u:.3+0*u)
couvre(a,AI,np.arange(.03,.96,.40*S/AI.L),.46*S,1.55*S,.42*S,wa,lambda P,n,u:pi(DOS) if u<ue*.62 else pi(COU),H,lever=.10,dire=lambda P,n,u:un((-.93,.02,-.36)),sym=False,garde=lambda P,n,u:n[1]>-.45,rentre=.05*S)
for i in range(7):k=i/6;B=E_*(1-k)+P_*k+(0,.2,-.4);a.piece(Plume(B,un((-.90+.10*k,.17,-.30-.42*k)),(0,1,.1),8.6+5.2*math.sin(math.pi*(.25+.55*k)),1.5,asym=.8,arc=.05,chute=.10,bombe=.22,bout=.6),[0,.2,.45,.7,.9,1],2,'avant_G',None,sym=True,ile=AIL[i%2])
for p in a.p:
    if p['f'].__class__ is Plume and not p['sym'] and p['f'].B[2]>-300 and p['f'].B[1]>0 and p['ile'] not in CAU:p['sym']=True
# ---------- pattes
HA,GE,CH,BO=np.array([-6.,6.6,35.]),np.array([3.2,9.6,26.]),np.array([-4.6,8.2,13.4]),np.array([.2,8.2,2.7])
CU=Tube([pt(HA+(-2.4,-2.4,2),4.6),pt(HA+(1.,.4,-1.2),6.6),pt(HA*.40+GE*.60,6.7),pt(GE+(-.4,.1,-.8),5.7),pt(GE*.78+CH*.22,5.2),pt(GE*.54+CH*.46,4.2),pt(GE*.30+CH*.70,3.1),pt(GE*.10+CH*.90,2.2),pt(CH,2.0),(*(CH+(.2,0,-.7)),0,0)],large=(0,1,0));uk=float(CU.S[np.argmin(((CU.D[:,:3]-GE)**2).sum(1))]);wj=chaine([0,uk,1.02],['cuisse_G','jambe_G'])
a.os('cuisse',HA,GE,'bassin',True);a.os('jambe',GE,CH,'cuisse',True);a.os('tarse',CH,BO,'jambe',True);a.os('orteils',BO,BO+(9,0,-1),'tarse',True)
n0=len(a.p);a.piece(CU,28,16,lambda u,X:wj(u),lambda u,v,P,n:(lambda b:(np.broadcast_to(BRUN*.9,(len(u),3))*(.45+.9*b)[:,None],.04*S*b))(fbm(P*2.5/S,4,18)),sym=True,dens=.30,ombre=lambda u:.25+0*u)
CUL=[modele(2.4,.56,uni(GRIS*.9,FAUVE*(.70+.22*i),.15,.85),70+i,dense=12.,duvet=1.2) for i in range(2)]
lc=lambda u:S*float(np.interp(u,[0,uk,uk+.50*(1-uk),1],[1.8,1.6,1.25,.95]));couvre(a,CU,np.arange(.015,uk+.84*(1-uk),.52*S/CU.L),.56*S,lc,lambda u:lc(u)*.27,wj,lambda P,n,u:pi(FLA) if u<uk*.80 else pi(CUL),H,lever=.09,dire=lambda P,n,u:un((-.45,.03,-.89)) if u<uk else un((-.50,.02,-.86)),sym=False,garde=lambda P,n,u:P[1]>1.0,rentre=.04*S)
for p in a.p[n0:]:
    if p['f'].B[2]>-300 if p['f'].__class__ is Plume else 0:p['sym']=True
def p_pied(u,v,P,n):                                             # grandes plaques devant, écailles rondes ailleurs
    l_=P[:,2].max()>6.5;s_=np.abs(((P[:,2] if l_ else P[:,0])*.95)%1-.5)*2;f=ss(.25,.6,n[:,0] if l_ else n[:,2]);d,t=centres(P*1.5,3,.8);e=ss(.62,.3,d);b=fbm(P*5/S,3,19);c=np.broadcast_to(PATTE,(len(u),3))*(.60+.65*b)[:,None]*(1-.50*f*ss(.80,.97,s_))[:,None]*(1-.42*(1-f)*(1-e))[:,None]*(.85+.3*t)[:,None];return mel(c,BRUN*.9,.40*ss(.42,.7,b)),S*(.05*f*ss(1.,.8,s_)+.035*(1-f)*e)
a.piece(Tube([pt(CH+(GE-CH)*.30,1.5),pt(CH+(GE-CH)*.13,2.05),pt(CH+(-.1,0,0),2.2),pt(CH*.82+BO*.18,1.85),pt(CH*.5+BO*.5,1.55),pt(CH*.20+BO*.80,1.7),pt(BO+(-.1,0,1.),2.05),pt(BO+(.3,0,-.2),2.1),pt(BO+(.6,0,-1.1),1.7),pt(BO+(.8,0,-1.8),1.0),(*(BO+(.9,0,-2.1)),0,0)],large=(0,1,0)),22,14,lambda u,X:{'tarse_G':np.ones(len(u))},p_pied,sym=True,dens=1.05)
def p_griffe(u,v,P,n):b=fbm(P*6/S,3,15);st=.5+.5*np.cos(2*np.pi*v*11);return mel(np.broadcast_to(A(.130,.100,.075),(len(u),3)),A(.022,.018,.016),ss(.0,.5,u))*(.7+.5*b+.12*st)[:,None],.02*S*st*ss(.9,.2,u)
def orteil(B,an,L,r,gr,no,os_='orteils_G',nom=1):
    an=math.radians(an);d=np.array([math.cos(an),math.sin(an),0]);Q=[];n=no*3
    for i in range(n+1):t=i/n;z=r*.86*(1-.22*t)+.12;k=1+.12*math.cos(2*math.pi*t*no);Q.append((*(B*[1,1,0]+d*L*t+[0,0,max(z,B[2]*(1-t*3.2)+z*t*3.2) if t<.32 else z]),r*k*(1-.24*t),r*k*(1-.26*t)))
    e=np.array(Q[-1][:3]);a.piece(Tube(Q+[(*(e+d*.55),0,0)],large=(-d[1],d[0],0)),3*no+6,12,os_,p_pied,sym=True,dens=1.05)
    a.piece(Tube([(*(e+d*(gr*t-.5)+[0,0,.35+gr*.24*t-gr*.50*t*t]),r*.62*(1-t**1.7)+.01,r*.74*(1-t**1.5)+.01) for t in np.linspace(0,1,8)],large=(-d[1],d[0],0)),9,9,os_,p_griffe,sym=True,dens=1.)
orteil(BO+(.3,.0,0),3,9.4,1.42,2.7,3);orteil(BO+(.1,.8,0),36,7.2,1.25,2.2,3);orteil(BO+(.1,-.8,0),-33,7.0,1.28,2.3,2);orteil(BO+(-.6,-.5,0),-158,4.2,1.10,1.9,1,'tarse_G')      # pouce fort, posé au sol
# ---------- tête : x de l'arrière (0) au bout du bec (1), z au-dessus de la ligne de la bouche
LT=26.;XT=[-.05,-.02,.04,.11,.18,.25,.31,.37,.43,.50,.58,.66,.73,.80,.86,.92,.96,.99,1.005];TOP=[.10,.205,.262,.292,.302,.297,.280,.242,.204,.180,.168,.174,.202,.226,.228,.200,.154,.094,.03];LAR=[.0,.120,.168,.190,.194,.184,.162,.128,.100,.080,.068,.067,.080,.094,.096,.083,.063,.037,.0];XM=[-.04,.02,.10,.22,.36,.50,.64,.76,.84,.90,.925];BAS=[.04,.100,.135,.140,.128,.112,.098,.094,.082,.046,.004]
CR=Crane((20.6,0,60.6),-15,LT,XT,TOP,LAR,XM,BAS);tw,loc,TA,TH=CR.w,CR.loc,CR.a,CR.h;top,lar,bas=CR.top,CR.lar,CR.bas
g1,g2=[g.ravel() for g in np.meshgrid(np.linspace(.02,.98,160),np.linspace(.26,.74,160))];gx,gy,gz=loc(CR.haut(g1,g2));surf=lambda x,z:float(np.abs(gy[np.argmin((gx-x)**2+(gz-z)**2)]))     # largeur de la tête en un point
OE=np.array([.305,surf(.300,.172)-.003,.172]);RO=.043;NA=(.660,.075)
fb=lambda z:.655-.10*ss(.06,.20,z)                               # bord de la corne : le bec n'est corné que dans sa moitié avant, le reste est peau nue
def p_tete(u,v,P,n):
    x,y,z=loc(P);Q=P/S;b=fbm(Q*4,4,22);b2=fbm(Q*16,3,23);m=x-fb(z);be=ss(-.008,.008,m+.02*(b-.5));d,t=centres(P*2.4,5,.8);e=ss(.60,.28,d)
    c=mel(np.broadcast_to(PEAU,(len(u),3)),PEAU*.62,ss(.24,.32,z)*.7)*(.76+.28*e)[:,None];c=mel(c,A(.30,.33,.17),ss(.36,.56,x+.1*(b-.5))*.62);c=mel(c,A(.60,.48,.33),ss(.075,.02,z)*ss(.50,.36,x)*.5)       # peau nue grise, verdâtre vers le bec
    ri=.5+.5*np.sin(np.hypot((x-OE[0]),(z-OE[2]))*120+5*b);rd=np.hypot(x-OE[0],z-OE[2])/RO;c=c*(1-.22*ri*ss(5.2,1.8,rd))[:,None];rp=.5+.5*np.sin((x+.35*z)*190+5*b);rq=ss(.42,.52,x)*(1-be);c=c*(1-.24*rp*rq)[:,None]
    st=fbm(np.stack([x*5+z*2,np.hypot(x-.55,z)*44,0*x],1),3,31);co=mel(np.broadcast_to(CORNE,(len(u),3)),CORNE*A(1.10,1.15,1.25),ss(.62,.80,x));co=mel(co,A(.250,.260,.090),ss(.06,.0,m+.03*(st-.5))*.75);co=mel(co,A(.020,.016,.014),ss(.745,.850,x+.09*(st-.5)-.10*(z-.10))*.95);co=co*(.62+.76*st)[:,None]
    c=mel(c,co,be);na=np.hypot((x-NA[0])/.036,(z-NA[1]-.10*(x-NA[0]))/.0125);c=mel(c,A(.006,.004,.004),ss(1.2,.75,na)*.95);li=ss(.0065,.002,z)*(n@TH<.6);c=mel(c,A(.014,.010,.008),li*ss(.26,.46,x)*.85);pal=(n@TH<-.6)*(z<.012);c=mel(c,A(.26,.075,.065),pal*.9)
    pau=ss(1.8,1.2,rd);c=mel(c,PEAU*.35,pau*.55);cr=np.exp(-(m/.010)**2);r2=np.exp(-((x-.755-.10*(z-.1))/.008)**2)*be*ss(.02,.06,z);return c*(.68+.35*b+.32*b2)[:,None]*(1-.40*cr)[:,None]*(1-.28*r2)[:,None],S*(.05*(1-be)*e+.075*(1-be)*ri*ss(5.2,1.8,rd)+.07*rp*rq+.05*be-.08*cr-.05*r2+.06*be*st-.16*ss(1.35,.5,na)+.012*b2)
def p_mach(u,v,P,n):
    x,y,z=loc(P);Q=P/S;b=fbm(Q*4,4,24);b2=fbm(Q*16,3,25);be=ss(-.008,.008,x-.70-.35*z+.02*(b-.5));d,t=centres(P*2.4,6,.8);e=ss(.60,.28,d);st=fbm(np.stack([x*4,z*34,0*x],1),3,32);c=mel(np.broadcast_to(PEAU*.92,(len(u),3)),A(.60,.48,.33),ss(-.10,-.02,z)*.45);c=mel(c,A(.30,.33,.17),ss(.36,.60,x)*.55)*(.76+.28*e)[:,None]
    co=mel(np.broadcast_to(CORNE*.95,(len(u),3)),A(.020,.016,.014),ss(.76,.84,x)*.90)*(.72+.56*st)[:,None];c=mel(c,co,be);g=n@TH>.6;c=mel(c,A(.24,.07,.06),g*.95);c=mel(c,A(.014,.010,.008),ss(-.0085,-.004,z)*(1-g)*ss(.26,.46,x)*.7);return c*(.68+.35*b+.32*b2)[:,None],S*(.05*(1-be)*e+.03*be*st+.012*b2)*(1-g)
a.os('tete',tw(.05,0,.08),tw(.95,0,.12),'cou2');a.os('machoire',tw(.08,0,-.03),tw(.92,0,-.05),'tete')
f_mach=CR.mach
def f_tete(u,v):                                                 # le bout du bec descend en crochet devant la mâchoire
    x,y,z=loc(CR.haut(u,v));D=.100*np.clip((x-.88)/.115,0,1)**1.6*(1-np.clip(z/.22,0,1)**1.4);z=z-D;y=y*(1-.45*ss(.012,-.08,z)*(x>.88));x=x-.034*np.clip((.08-z)/.18,0,1)**1.5*ss(.89,.98,x);return tw(x,y,z)
a.piece(Nappe(f_tete,LT*1.15,LT*1.05,(.5,.5,TH)),38,30,'tete',p_tete,dens=1.5,ombre=lambda u:.45+0*u);a.piece(Nappe(f_mach,LT*1.05,LT*.66,(.5,.0,-TH)),28,16,'machoire',p_mach,dens=1.25,ombre=lambda u:.45+0*u)
def f_lang(u,v):x=.26+.46*u;th=2*np.pi*v;e=np.sqrt(np.clip(1-(2*u-1)**4,0,1));return tw(x,.045*e*(1-.5*u)*np.cos(th),-.016+.012*np.sin(th)*e)
a.piece(Nappe(f_lang,LT*.5,LT*.12,(.5,.25,TH)),10,8,'machoire',lambda u,v,P,n:(np.broadcast_to(A(.36,.10,.09),(len(u),3))*(.7+.5*fbm(P*3,3,26))[:,None],0*u))
DO=un(TA*.20+np.array([0,1.,0])+TH*.06);CE=tw(*OE)-DO*RO*LT*.66;oeil(a,CE,DO,RO*LT*.92,A(.78,.50,.10),PEAU*.42,h=TH)
def fold(L,k=1.):a.piece(Tube([pt(tw(x,surf(x,max(z,.012))*k-r*.68,z),r*LT) for x,z,r in L],large=TH),14,9,'tete',lambda u,v,P,n:(lambda b,e:(PEAU*(.62+.35*b+.28*e)[:,None],S*(.05*b+.05*e)))(fbm(P*2.2,3,33),ss(.60,.28,centres(P*2.4,5,.8)[0])),sym=True,dens=1.3)
fold([(.215,.200,.006),(.250,.222,.012),(.300,.228,.015),(.350,.212,.013),(.395,.182,.006)],.94)      # arcade
class Peau:
    L=LT
    def __init__(s,f,t):s.f,s.n_=f,Nappe(f,LT,LT,t)
    def __call__(s,u,v):return s.f(np.asarray(u,float),np.asarray(v,float))
    def normale(s,u,v):return s.n_.normale(np.asarray(u,float),np.asarray(v,float))
def gt(P,n,u):x,y,z=[float(q[0]) for q in loc(P[None])];return x<.16+.10*float(ss(.18,.29,z))+.075*float(ss(.10,.02,z)) and z>-.01 and not(x<.0 and z<.16) and y>=-1e-6 and n@TH>-.3      # capuchon de plumes à l'arrière du crâne
def vt(P,n,u):return pi(NUQ)
lt=lambda u:S*float(np.interp(u,[0,.20,.45],[1.0,.86,.62]))
couvre(a,Peau(f_tete,(.5,.5,TH)),np.arange(.010,.34,.030),lambda u:.36*S,lt,lambda u:lt(u)*.28,lambda u:{'tete':np.array([1.])},vt,H,lever=.10,garde=gt,rentre=.03*S,nu=(0,.5,.86,1),dire=lambda P,n,u:-TA*(1. if (P-CR.O)@TH>LT*.22 else .55)-TH*(.10 if (P-CR.O)@TH>LT*.22 else 1.))
couvre(a,Peau(f_mach,(.5,.0,-TH)),np.arange(.02,.27,.036),.36*S,lambda u:.85*S,lambda u:.24*S,lambda u:{'machoire':np.array([1.])},lambda P,n,u:pi(NUQ),H,lever=.07,garde=lambda P,n,u:n@TH<.2 and P[1]>=-1e-6 and loc(P[None])[0][0]<.235,rentre=.03*S,nu=(0,.5,.86,1),dire=lambda P,n,u:-TA*.7-TH*.6)

print('FAIT plumes',sum(p['f'].__class__ is Plume for p in a.p),'faces',sum((len(p['u'])-1)*(p['nv'] if np.isscalar(p['nv']) else len(p['nv'])-1)*(2 if p['sym'] else 1) for p in a.p))
for p in a.p:
    if p['f'].__class__ is Plume and p['f'].B[2]<-300:p['cache']=True
fabrique(a,OUT,TX,rough=.80,tn=1024,pas=18.,ech=.0104)
