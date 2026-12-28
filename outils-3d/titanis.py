# Titanis walleri, 1,75 m de haut, crâne de 54 cm (36 à 56 cm estimés), cou relevé. Titanis n'est connu que par des os isolés : proportions prises sur le squelette de son proche parent Phorusrhacos (Degrange et al. 2019, « Phorusrhacos skeletal based on MPEF-PV », Commons, CC BY 4.0), tête sur « Phorusrhacos composite skull diagram new » (Commons), allure du squelette du musée de Floride (« Phorusrhacid skeleton », Amanda, Commons, CC BY 2.0).
# Attesté : bout du bec crochu, doigt du milieu très fort, grande taille ; chez ses parents : tête longue et étroite, bec aplati sur les côtés, ailes minuscules. Supposés : plumage, peau nue de la face, couleurs, aile sans griffe visible (discutée).
import sys,os
OUTILS,OUT,TX=sys.argv[-3],sys.argv[-2],int(sys.argv[-1]);sys.path[:0]=[os.path.dirname(os.path.abspath(__file__)),OUTILS]
from plumes import *
import plumes
S=6.;a=Animal('titanis');H=np.random.default_rng(8);NOIR,BRUN,ROUX,OCRE,CREME,PEAU,PATTE,CORNE=A(.020,.018,.018),A(.070,.053,.044),A(.215,.142,.098),A(.440,.350,.240),A(.700,.630,.520),A(.095,.165,.205),A(.460,.215,.055),A(.680,.390,.070)
def barbes(L,w,C,k,relief=.012,**o):f=plumes.barbes(L/S,w/S,C,k,relief=relief,**o);return lambda u,v,P,n:(lambda c,r:(c,r*S))(*f(u,v,P,n))
pt=lambda p,r,k=1.:(*p,r,r*k)
# ---------- corps et cou : un seul tube, du croupion à la nuque
ST=[(-60,0,87,1.5,1.5),(-54,0,88.5,5.5,5),(-44,0,90.5,11,10.5),(-30,0,92.5,16.2,17),(-14,0,92.6,19.8,22.6),(3,0,92,21.4,25),(18,0,92,21.6,25),(32,0,94.5,19.6,22.4),(43.5,0,99.5,15.8,18.2),(53,0,107,12.6,14.6),(60,0,116.5,10.6,12.2),(63.5,0,127.5,9.5,10.8),(63.5,0,138,8.9,9.9),(62.5,0,147,8.6,9.4),(65,0,155.5,8.2,8.8),(71.5,0,161.8,6.8,7.0),(77.5,0,165,4.2,4.2),(79.8,0,165.8,0,0)]
CO=Tube(ST);uz=lambda x,z:float(CO.S[np.argmin((CO.D[:,0]-x)**2+(CO.D[:,2]-z)**2)]);UQ=uz(-38,91.5);UC=uz(52,106);UT=uz(62.5,143)
UU=[0,uz(-44,90.5),uz(-4,93),uz(44,100),uz(63.5,128),1.02];wc=chaine(UU,['queue','bassin','torse','cou1','cou2'])
def dos(u,n):t=CO.axe(np.atleast_1d(np.asarray(u,float)))[1];t/=np.linalg.norm(t,axis=1,keepdims=True);g_=np.array([-.75,0,1.]);h=g_-t*(t@g_)[:,None];h/=np.linalg.norm(h,axis=1,keepdims=True);return (np.atleast_2d(n)*h).sum(1)
def p_corps(u,v,P,n):b=fbm(P*np.array([1.2,4,4])/S,4,3);c=mel(np.broadcast_to(BRUN*.9,(len(u),3)),OCRE*.55,ss(-.15,-.60,dos(u,n)));return c*(.5+.9*b)[:,None],.05*S*b
a.piece(CO,48,18,lambda u,X:wc(u),p_corps,dens=.26,ombre=lambda u:.22+0*u)
for q in(('bassin',(-4,0,95),(-42,0,91),''),('queue',(-42,0,91),(-74,0,82),'bassin'),('torse',(-4,0,95),(38,0,97),'bassin'),('cou1',(45,0,101),(63,0,125),'torse'),('cou2',(63,0,125),(63,0,151),'cou1')):a.os(*q)
# ---------- plumes modèles
def modele(L,w,C,k,**o):
    h={x:o.pop(x) for x in('dense','duvet','relief') if x in o};return a.piece(Plume((0,0,-4000-9*k),(1,0,0),(0,0,1),L*S,w*S,**o),1,1,'bassin',barbes(L*S,w*S,C,k,**h),dens=1.,ombre=lambda u:0*u+.30)
uni=lambda c0,c1,p0=.45,p1=.95:(lambda u,t,b:mel(np.broadcast_to(c0,(len(u),3)),c1,ss(p0,p1,u+.25*(b-.5))))
def lisere(c0,c1,bord,p=.86):                                      # plume sombre au bord clair
    f=uni(c0,c1,.2,.8);return lambda u,t,b:mel(f(u,t,b),bord,ss(p,p+.07,np.maximum(u,.30+.62*np.abs(t)*ss(.3,.7,u))+.07*(b-.5))*.85)
def barre(c0,bandes=3.2):return lambda u,t,b:mel(np.broadcast_to(c0,(len(u),3)),NOIR*1.6,ss(.55,.75,.5+.5*np.cos(2*np.pi*(u*bandes+.12*np.abs(t)+.10*(b-.5))))*ss(.15,.35,u)*.85)
DOS=[modele(3.0,.54,lisere(BRUN*(.75+.15*i),NOIR*1.5,OCRE*(.85+.15*i)),10+i,dense=11.,duvet=.7) for i in range(3)];NUI=[modele(3.0,.54,lisere(BRUN*.70,BRUN*.42,ROUX*1.2,.90),15+i,dense=11.,duvet=.7) for i in range(2)]
FLA=[modele(3.0,.54,barre(ROUX*(1.05+.2*i)),20+i,dense=11.,duvet=.8) for i in range(2)]+[modele(3.0,.54,lisere(ROUX*.7,ROUX*1.2,OCRE*1.2),23,dense=11.,duvet=.8)];VEN=[modele(3.0,.54,uni(OCRE*.7,CREME*(.85+.2*i),.2,.8),30+i,dense=11.,duvet=1.3) for i in range(2)]
COL=[modele(1.7,.42,uni(ROUX*.65,ROUX*(1.15+.25*i),.1,.8),40+i,dense=16.,duvet=1.1) for i in range(2)];NUQ=[modele(1.7,.42,uni(BRUN*.80,BRUN*(.45+.2*i),.1,.8),45+i,dense=16.,duvet=1.1) for i in range(2)];GOR=[modele(1.7,.42,uni(OCRE*.75,CREME*(.80+.2*i),.1,.8),50+i,dense=16.,duvet=1.1) for i in range(2)]
AIL=[modele(4.4,.62,barre(OCRE*1.05,4.2),60+i,asym=.8,dense=10.) for i in range(2)];CAU=[modele(4.6,.78,lambda u,t,b:mel(uni(BRUN,NOIR*1.4,.2,.7)(u,t,b),CREME*.9,ss(.86,.91,u+.05*(b-.5))*.85),65+i,asym=.9,dense=9.,duvet=1.) for i in range(2)]
pi=lambda L:L[H.integers(len(L))]
def var_corps(P,n,u):
    h=float(dos(u,n)[0])+.16*(H.random()-.5)
    if u>UC-.02:return pi(NUQ if h>.45 else COL if h>-.45 else GOR)
    return pi(NUI if h>.72 else DOS if h>.12 else FLA if h>-.55 else VEN)
lo=lambda u:S*float(np.interp(u,[0,UQ,UC-.20,UC-.09,UC+.04,UT,1],[2.0,2.15,1.95,1.45,1.05,.88,.80]))
creux=lambda P,n,u:UC-.12<u<UC+.05 and float(dos(u,n)[0])>.42
R=[];u=uz(-56,88)
while u<uz(77.5,165):R.append(u);u+=lo(u)*(.31 if u<UC else .29)/CO.L
couvre(a,CO,R,lambda u:lo(u)*(.33 if u<UC else .36),lo,lambda u:lo(u)*(.20 if u<UC else .25),wc,var_corps,H,lever=.090,rentre=.015*S,garde=lambda P,n,u:not creux(P,n,u))
couvre(a,CO,np.arange(UC-.125,UC+.055,.32*S/CO.L),.42*S,1.15*S,.27*S,wc,lambda P,n,u:pi(NUQ),H,lever=.05,rentre=.02*S,garde=creux)      # petites plumes là où le dos remonte vers le cou
# ---------- queue : touffe courte et souple
for i in range(9):
    k=i/8;an=math.radians(6+34*k);z=89.5-3.*k;po=lambda u_,X:{'queue':np.ones(len(u_))}
    for dz,l in((1.4,30),(-1.2,25)):a.piece(Plume((-49+3*k,5.2*k+.4,z+dz),(-math.cos(an),math.sin(an)*.8,-.30-.10*(dz<0)),(0,.45*k,np.sign(dz)),l*(1-.18*k)*(.92+.16*H.random()),4.6,asym=.9,arc=.05*k,chute=.16,doux=.2),[0,.2,.45,.7,.9,1],2,po,None,sym=True,ile=CAU[i%2])
# ---------- aile : toute petite, repliée contre le flanc
S_,E_,P_=np.array([32.,17.6,100.]),np.array([10.,22.4,95.]),np.array([26.,22.6,87.]);a.os('aile',S_,E_,'torse',True);a.os('avant',E_,P_,'aile',True)
AI=Tube([pt(S_+(4,-3,1),3.6),pt(S_,4.4),pt(S_*.5+E_*.5,3.9),pt(E_,3.1),pt(E_*.5+P_*.5,2.6),pt(P_,1.9),(*(P_+(1.2,0,-.8)),0,0)],large=(1,0,1));ue=float(AI.S[np.argmin(((AI.D[:,:3]-E_)**2).sum(1))]);wa=chaine([0,ue,1.02],['aile_G','avant_G'])
a.piece(AI,20,10,lambda u,X:wa(u),p_corps if False else (lambda u,v,P,n:(np.broadcast_to(BRUN*.7,(len(u),3))*(.5+.9*fbm(P*3/S,4,8))[:,None],0*u)),sym=True,dens=.4,ombre=lambda u:.3+0*u)
couvre(a,AI,np.arange(.03,.96,.36*S/AI.L),.42*S,1.55*S,.42*S,wa,lambda P,n,u:pi(DOS) if n[2]>.1 else pi(FLA),H,lever=.10,dire=lambda P,n,u:un((-.93,.02,-.36)),sym=False,garde=lambda P,n,u:n[1]>-.45,rentre=.05*S)
for i in range(9):k=i/8;B=E_*(1-k)+P_*k+(0,.4,-1.);a.piece(Plume(B,un((-.93,.05,-.34-.10*k)),(0,1,.1),21-4*k,3.0,asym=.8,arc=.03,chute=.05,bombe=.12,bout=.4),[0,.2,.45,.7,.9,1],2,'avant_G',None,sym=True,ile=AIL[i%2])
for p in a.p:
    if p['f'].__class__ is Plume and not p['sym'] and p['f'].B[2]>-300 and p['f'].B[1]>0:p['sym']=True
# ---------- pattes
HA,GE,CH,BO=np.array([-6.,9.5,100.]),np.array([16.,14.6,82.]),np.array([-11.,12.6,44.]),np.array([-2.,12.6,6.0])
CU=Tube([pt(HA+(-6,-4.,5),11.),pt(HA+(3.,.6,-3.),14.6),pt(HA*.40+GE*.60,14.),pt(GE+(-1.,.3,-2.),11.4),pt(GE*.78+CH*.22,10.4),pt(GE*.54+CH*.46,7.8),pt(GE*.30+CH*.70,5.),pt(GE*.10+CH*.90,3.5),pt(CH,3.3),(*(CH+(.4,0,-1.5)),0,0)],large=(0,1,0));uk=float(CU.S[np.argmin(((CU.D[:,:3]-GE)**2).sum(1))]);wj=chaine([0,uk,1.02],['cuisse_G','jambe_G'])
a.os('cuisse',HA,GE,'bassin',True);a.os('jambe',GE,CH,'cuisse',True);a.os('tarse',CH,BO,'jambe',True);a.os('orteils',BO,BO+(20,0,-2),'tarse',True)
n0=len(a.p);a.piece(CU,28,16,lambda u,X:wj(u),lambda u,v,P,n:(lambda b:(np.broadcast_to(ROUX*.6,(len(u),3))*(.45+.9*b)[:,None],.04*S*b))(fbm(P*2.5/S,4,18)),sym=True,dens=.30,ombre=lambda u:.25+0*u)
CUL=[modele(2.4,.56,uni(ROUX*.75,OCRE*(.85+.25*i),.15,.85),70+i,dense=12.,duvet=1.2) for i in range(2)]
lc=lambda u:S*float(np.interp(u,[0,uk,uk+.50*(1-uk),1],[1.9,1.7,1.3,1.0]));couvre(a,CU,np.arange(.015,uk+.86*(1-uk),.52*S/CU.L),.56*S,lc,lambda u:lc(u)*.27,wj,lambda P,n,u:pi(FLA) if u<uk*.80 else pi(CUL),H,lever=.09,dire=lambda P,n,u:un((-.45,.03,-.89)) if u<uk else un((-.50,.02,-.86)),sym=False,garde=lambda P,n,u:P[1]>2.2,rentre=.04*S)
for p in a.p[n0:]:
    if p['f'].B[2]>-300 if p['f'].__class__ is Plume else 0:p['sym']=True
def p_pied(u,v,P,n):                                             # grandes plaques devant, écailles rondes ailleurs
    l_=P[:,2].max()>16;s_=np.abs(((P[:,2] if l_ else P[:,0])*.42)%1-.5)*2;f=ss(.25,.6,n[:,0] if l_ else n[:,2]);d,t=centres(P*.62,3,.8);e=ss(.62,.3,d);b=fbm(P*5/S,3,19);c=np.broadcast_to(PATTE,(len(u),3))*(.55+.7*b)[:,None]*(1-.55*f*ss(.80,.97,s_))[:,None]*(1-.42*(1-f)*(1-e))[:,None]*(.85+.3*t)[:,None];return mel(c,BRUN*.8,.45*ss(.42,.7,b)),S*(.05*f*ss(1.,.8,s_)+.035*(1-f)*e)
a.piece(Tube([pt(CH+(GE-CH)*.30,2.6),pt(CH+(GE-CH)*.14,3.75),pt(CH+(-.2,0,0),4.0),pt(CH*.84+BO*.16,3.3),pt(CH*.5+BO*.5,2.75),pt(CH*.20+BO*.80,3.0),pt(BO+(-.2,0,2.2),3.7),pt(BO+(.5,0,-.4),3.8),pt(BO+(1.3,0,-2.4),3.2),pt(BO+(1.8,0,-3.9),2.0),(*(BO+(2.0,0,-4.7)),0,0)],large=(0,1,0)),22,14,lambda u,X:{'tarse_G':np.ones(len(u))},p_pied,sym=True,dens=1.05)
def p_griffe(u,v,P,n):b=fbm(P*6/S,3,15);st=.5+.5*np.cos(2*np.pi*v*11);return mel(np.broadcast_to(A(.150,.110,.080),(len(u),3)),A(.022,.018,.016),ss(.0,.6,u))*(.7+.5*b+.12*st)[:,None],.02*S*st*ss(.9,.2,u)
def orteil(B,an,L,r,gr,no,os_='orteils_G'):
    an=math.radians(an);d=np.array([math.cos(an),math.sin(an),0]);Q=[];n=no*3
    for i in range(n+1):t=i/n;z=r*.86*(1-.22*t)+.3;k=1+.13*math.cos(2*math.pi*t*no);Q.append((*(B*[1,1,0]+d*L*t+[0,0,max(z,B[2]*(1-t*3.2)+z*t*3.2) if t<.32 else z]),r*k*(1-.24*t),r*k*(1-.26*t)))
    e=np.array(Q[-1][:3]);a.piece(Tube(Q+[(*(e+d*1.2),0,0)],large=(-d[1],d[0],0)),3*no+6,12,os_,p_pied,sym=True,dens=1.05)
    a.piece(Tube([(*(e+d*(gr*t-1.2)+[0,0,.9+gr*.30*t-gr*.62*t*t]),r*.62*(1-t**1.7)+.02,r*.74*(1-t**1.5)+.02) for t in np.linspace(0,1,8)],large=(-d[1],d[0],0)),9,9,os_,p_griffe,sym=True,dens=1.)      # griffe forte et courbe
orteil(BO+(.8,.1,0),2,19.5,3.35,6.6,3);orteil(BO+(.3,1.5,0),29,14.5,2.6,5.0,4);orteil(BO+(.3,-1.5,0),-27,13.5,2.7,5.8,2)
PO=BO+[-2.6,-2.0,4.4];q=[PO+np.array([-3.2*t,-2.6*t,-2.8*t]) for t in np.linspace(0,1.3,5)];a.piece(Tube([pt(p,r) for p,r in zip(q,(1.6,1.6,1.45,1.5,1.2))]+[(*(q[-1]+(-.6,-.5,-.5)),0,0)],large=(0,1,0)),9,9,'tarse_G',p_pied,sym=True,dens=1.);a.piece(Tube([(*(q[-1]+np.array([-.75,-.55,-.62])*3.8*t),.95*(1-t**2)+.02,.95*(1-t**2)+.02) for t in np.linspace(0,1,7)],large=(0,1,0)),7,8,'tarse_G',p_griffe,sym=True,dens=.9)
# ---------- tête : x de l'arrière (0) au bout du bec (1), z au-dessus de la ligne de la bouche
LT=54.;XT=[-.05,-.02,.04,.12,.18,.25,.33,.40,.46,.51,.60,.70,.78,.85,.91,.955,.985,1.002,1.010];TOP=[.12,.255,.318,.350,.358,.366,.362,.346,.330,.330,.334,.322,.302,.272,.228,.182,.132,.085,.030];LAR=[.0,.080,.118,.138,.145,.145,.132,.112,.098,.090,.078,.068,.060,.052,.043,.035,.027,.018,.0];XM=[-.04,.02,.10,.22,.36,.50,.64,.78,.86,.905,.925];BAS=[.04,.090,.122,.132,.132,.124,.110,.082,.054,.026,.004]
CR=Crane((63,0,155.5),-7,LT,XT,TOP,LAR,XM,BAS);tw,loc,TA,TH=CR.w,CR.loc,CR.a,CR.h;top,lar,bas=CR.top,CR.lar,CR.bas
OE=np.array([.292,.109,.222]);RO=.037;NA=(.520,.238)
fb=lambda z:.400+.16*z+.06*ss(.26,.34,z)                       # bord du bec : de la bouche au front
def p_tete(u,v,P,n):
    x,y,z=loc(P);Q=P/S;b=fbm(Q*4,4,22);b2=fbm(Q*16,3,23);m=x-fb(z);be=ss(-.006,.006,m+.012*(b-.5));d,t=centres(P*.95,5,.8);e=ss(.60,.28,d)
    c=mel(np.broadcast_to(PEAU,(len(u),3)),PEAU*.45,ss(.24,.34,z))*(.72+.30*e)[:,None];c=mel(c,A(.500,.110,.050),np.exp(-(np.hypot((x-OE[0]-.015)/1.5,z-OE[2])/(RO*1.75))**4)*.62);c=mel(c,A(.42,.30,.16),ss(.075,.03,z)*.55)      # peau nue bleu-gris, tour de l'oeil rouge
    st=fbm(np.stack([x*5+z*2,np.hypot(x-.40,z)*44,0*x],1),3,31);co=mel(np.broadcast_to(CORNE,(len(u),3)),CORNE*A(1.15,1.25,1.5),ss(.42,.85,x));co=mel(co,A(.330,.225,.120),ss(.62,.30,z/np.maximum(top(np.clip(x,0,1)),.02)+.22*(st-.5))*.55);co=mel(co,A(.480,.150,.025),ss(.14,.0,m+.05*(st-.5))*.75);co=mel(co,A(.070,.045,.032),np.maximum(ss(.74,.965,x+.14*(st-.5)-.35*np.minimum(z,0))*.90,ss(.62,.95,z/np.maximum(top(np.clip(x,0,1)),.02)+.14*(st-.5))*.80));co=co*(.60+.80*st)[:,None]
    fi=np.exp(-((z-.150+.10*(x-NA[0])-.05*np.sin((x-.5)*9))/.008)**2)*ss(.47,.52,x)*ss(.80,.66,x);co=co*(1-.38*fi)[:,None]                                       # sillon du bec
    c=mel(c,co,be);na=np.hypot((x-NA[0])/.034,(z-NA[1]+.35*(x-NA[0]))/.0115);c=mel(c,A(.006,.004,.004),ss(1.2,.75,na)*.96);li=ss(.007,.002,z)*(n@TH<.6);c=mel(c,A(.014,.010,.008),li*ss(.05,.12,x)*.85);pal=(n@TH<-.6)*(z<.012);c=mel(c,A(.26,.075,.065),pal*.9)
    pau=ss(1.95,1.25,np.hypot(x-OE[0],z-OE[2])/RO);c=mel(c,NOIR*1.6,pau*.6);cr=np.exp(-(m/.010)**2);return c*(.68+.35*b+.32*b2)[:,None]*(1-.35*cr)[:,None],S*(.05*(1-be)*e+.05*be-.07*cr+.075*be*st-.06*fi-.16*ss(1.35,.5,na)+.012*b2)
def p_mach(u,v,P,n):
    x,y,z=loc(P);Q=P/S;b=fbm(Q*4,4,24);b2=fbm(Q*16,3,25);be=ss(-.006,.006,x-.40-.35*z);d,t=centres(P*.95,6,.8);e=ss(.60,.28,d);st=fbm(np.stack([x*4,z*34,0*x],1),3,32);c=mel(np.broadcast_to(PEAU*.85,(len(u),3)),A(.40,.28,.16),ss(-.10,-.02,z)*.5)*(.72+.30*e)[:,None]
    co=mel(np.broadcast_to(CORNE*.95,(len(u),3)),CORNE*A(1.2,1.28,1.4),ss(.42,.8,x));co=mel(co,A(.070,.045,.032),ss(.68,.90,x)*.82);co=mel(co,A(.480,.150,.025),ss(.55,.40,x)*.65)*(.72+.56*st)[:,None];c=mel(c,co,be);g=n@TH>.6;c=mel(c,A(.24,.07,.06),g*.95);c=mel(c,A(.014,.010,.008),ss(-.0075,-.0035,z)*(1-g)*ss(.05,.12,x)*.7);return c*(.68+.35*b+.32*b2)[:,None],S*(.05*(1-be)*e+.03*be*st+.012*b2)*(1-g)
a.os('tete',tw(.03,0,.12),tw(.95,0,.15),'cou2');a.os('machoire',tw(.05,0,-.03),tw(.92,0,-.05),'tete')
f_mach=CR.mach
def f_tete(u,v):                                                 # le bout du bec descend en crochet devant la mâchoire
    x,y,z=loc(CR.haut(u,v));D=.118*np.clip((x-.905)/.092,0,1)**1.25*(1-np.clip(z/.23,0,1)**1.4);z=z-D;y=y*(1-.80*ss(.012,-.105,z)*(x>.9));x=x-.050*np.clip((.09-z)/.20,0,1)**1.5*ss(.90,.98,x);return tw(x,y,z)
a.piece(Nappe(f_tete,LT*1.15,LT*1.05,(.5,.5,TH)),38,28,'tete',p_tete,dens=1.35,ombre=lambda u:.45+0*u);a.piece(Nappe(f_mach,LT*1.05,LT*.66,(.5,.0,-TH)),28,16,'machoire',p_mach,dens=1.15,ombre=lambda u:.45+0*u)
def f_lang(u,v):x=.22+.48*u;th=2*np.pi*v;e=np.sqrt(np.clip(1-(2*u-1)**4,0,1));return tw(x,.040*e*(1-.5*u)*np.cos(th),-.014+.012*np.sin(th)*e)
a.piece(Nappe(f_lang,LT*.5,LT*.12,(.5,.25,TH)),10,8,'machoire',lambda u,v,P,n:(np.broadcast_to(A(.36,.10,.09),(len(u),3))*(.7+.5*fbm(P*1.2,3,26))[:,None],0*u))
DO=un(TA*.16+np.array([0,1.,0])+TH*.04);CE=tw(*OE)-DO*.7;oeil(a,CE,DO,RO*LT*.92,A(.72,.33,.030),PEAU*.35,h=TH)
a.piece(Tube([pt(tw(x,y,z),r*LT) for x,y,z,r in((.15,.070,.274,.010),(.21,.092,.276,.017),(.29,.101,.272,.021),(.36,.092,.259,.017),(.42,.072,.243,.009))],large=TH),12,8,'tete',lambda u,v,P,n:(lambda b:(PEAU*.80*(.6+.8*b)[:,None],.05*S*b))(fbm(P*1.4,3,31)),sym=True,dens=1.2)      # arcade
class Peau:
    L=LT
    def __init__(s,f,t):s.f,s.n_=f,Nappe(f,LT,LT,t)
    def __call__(s,u,v):return s.f(np.asarray(u,float),np.asarray(v,float))
    def normale(s,u,v):return s.n_.normale(np.asarray(u,float),np.asarray(v,float))
def gt(P,n,u):x,y,z=[float(q[0]) for q in loc(P[None])];return (x<.18 or (x<.42 and z>.295 and y<.11)) and z>.03 and not(x<.04 and z<.20) and y>=-1e-6 and n@TH>-.3
def vt(P,n,u):x,y,z=[float(q[0]) for q in loc(P[None])];return pi(NUQ if z>.20+.5*max(0,.1-x) else COL if z>.07 else GOR)
lt=lambda u:S*float(np.interp(u,[0,.20,.45],[.95,.72,.48]))
couvre(a,Peau(f_tete,(.5,.5,TH)),np.arange(.012,.44,.026),lambda u:.30*S,lt,lambda u:lt(u)*.27,lambda u:{'tete':np.array([1.])},vt,H,lever=.10,garde=gt,rentre=.03*S,nu=(0,.5,.86,1),dire=lambda P,n,u:-TA*(1. if (P-CR.O)@TH>LT*.25 else .45)-TH*(.10 if (P-CR.O)@TH>LT*.25 else 1.))
couvre(a,Peau(f_mach,(.5,.0,-TH)),np.arange(.02,.17,.034),.30*S,lambda u:.8*S,lambda u:.22*S,lambda u:{'machoire':np.array([1.])},lambda P,n,u:pi(GOR),H,lever=.07,garde=lambda P,n,u:n@TH<.2 and P[1]>=-1e-6 and P[0]>tw(.09,0,0)[0],rentre=.03*S,nu=(0,.5,.86,1),dire=lambda P,n,u:-TA*.5-TH*.8)

print('FAIT plumes',sum(p['f'].__class__ is Plume for p in a.p),'faces',sum((len(p['u'])-1)*(p['nv'] if np.isscalar(p['nv']) else len(p['nv'])-1)*(2 if p['sym'] else 1) for p in a.p))
for p in a.p:
    if p['f'].__class__ is Plume and p['f'].B[2]<-300:p['cache']=True
fabrique(a,OUT,TX,rough=.80,tn=1024,pas=45.,ech=.01)
