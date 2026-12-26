# Proterosuchus fergusi, 3,5 m. Crâne : dessin de J. A. Headden (Commons, CC BY 3.0) et fossile « Proterosuchus fergusi 43 » ; 47,7 cm pour le plus grand. Pente du museau : « Triassic archosauromorph head reconstructions » (E, NMQR 880). Dos bas et pattes écartées : silhouette « Proterosuchus Scale ».
# Dents par côté : 9 au crochet, 31 en haut, 28 en bas. Peau à écailles (restes décrits par Thornley en 1970) ; leur dessin, les couleurs et le tympan sont des choix. Dents cachées par des lèvres gueule fermée : même planche que le museau. Pas de plaques osseuses.
import sys,os
OUTILS,OUT,H=sys.argv[-3],sys.argv[-2],float(sys.argv[-1]);sys.path[:0]=[os.path.dirname(os.path.abspath(__file__)),OUTILS]
from detail_commun import *
U=.72;s=Bete(-.04,3.56,.63,-.02,.66,H,U);deux=(1,-1)
HX,HZ,AN=3.045,.440,.30                                          # charnière ; la gueule est sculptée ouverte de 0,3 rad, l'animation la referme
def ro(x,z,a=-AN):return HX+(x-HX)*math.cos(a)-(z-HZ)*math.sin(a),HZ+(x-HX)*math.sin(a)+(z-HZ)*math.cos(a)
Yq=lambda x:float(.17*(1-ss(0,1.35,x))*math.sin((1.35-min(float(x),1.35))*3.3))
corps=[(.0,.150,.138,.006),(.2,.194,.148,.017),(.45,.254,.160,.030),(.7,.314,.172,.046),(.95,.368,.184,.066),(1.2,.412,.196,.092),(1.42,.442,.205,.124),(1.6,.459,.198,.150),(1.8,.469,.178,.174),(2.0,.475,.163,.191),(2.2,.476,.160,.191),(2.38,.472,.172,.172),(2.52,.468,.200,.144),(2.64,.474,.240,.112),(2.75,.492,.282,.092),(2.86,.519,.328,.082),(2.96,.549,.370,.081),(3.05,.568,.405,.086)]
XC,TC,BC=[[q[i] for q in corps] for i in(0,1,2)]
s.chain([tb(x,t,b,w,Yq(x)) for x,t,b,w in corps],k=.04,n=7)
for i in range(50):x=2.84-i*.052;e=np.interp(x,(0,1.2,2.9),(.45,1,.9));s.ell((x,Yq(x),np.interp(x,XC,TC)-.002*e),(.0165*e,.010*e,.0135*e),k=.018*e)      # épines des vertèbres sous la peau
for y in deux:
    s.chain([(2.95,y*.034,.525,.034),(2.70,y*.045,.455,.038),(2.45,y*.058,.440,.040),(2.0,y*.064,.446,.042),(1.6,y*.056,.428,.042),(1.2,y*.040+Yq(1.2),.380,.032),(.8,y*.022+Yq(.8),.308,.020)],k=.05)      # muscles du dos
    s.chain([(2.44,y*.120,.425,.034),(2.49,y*.143,.365,.048),(2.51,y*.140,.310,.055)],k=.05);s.ell((2.52,y*.075,.270),(.110,.062,.055),k=.06)         # omoplate, poitrine
    s.ell((1.62,y*.105,.345),(.125,.070,.080),k=.05);s.chain([(1.52,y*.075,.300,.062),(1.30,y*.058+Yq(1.3),.285,.050),(1.05,y*.036+Yq(1.05),.265,.034)],k=.05)      # bassin et muscle qui tire la cuisse depuis la queue
    s.chain([(3.02,y*.060,.475,.040),(2.88,y*.052,.420,.038),(2.72,y*.055,.350,.040)],k=.04)                                        # muscles du cou
AVG,AVD=((2.50,.145,.325),(2.415,.325,.250),(2.540,.378,.078)),((2.47,-.145,.325),(2.320,-.300,.262),(2.345,-.388,.080))
ARG,ARD=((1.62,.125,.335),(1.735,.340,.268),(1.560,.402,.082)),((1.60,-.125,.335),(1.800,-.305,.272),(1.790,-.402,.082))
RA,RP=(.092,.075,.053,.054,.041,.037),(.112,.090,.058,.060,.045,.041)
for P,R in((AVG,RA),(AVD,RA),(ARG,RP),(ARD,RP)):s.membre(P,R)
FA,FP=(.62,.85,1.,.96,.62),(.52,.74,.92,1.06,.70);AA=(-40,-19,1,22,48)
for c,cap,L,l,o in((AVG[2],.14,FA,.118,'main_G'),(AVD[2],-.32,FA,.118,'main_D'),(ARG[2],.24,FP,.160,'pied_G'),(ARD[2],-.16,FP,.160,'pied_D')):s.pied(c,l,cap,.044,L,AA,.0165,U,o)
s.griffes=[(o,b+d*.004+A(0,0,.004),d,l*1.25,r*1.15) for o,b,d,l,r in s.griffes]
# ---------- crâne : long et étroit, bout du museau recourbé en crochet
CX=(3.05,3.10,3.15,3.20,3.27,3.34,3.40,3.435,3.455);CW=(.093,.090,.079,.066,.052,.043,.037,.033,.030)
CT=(.574,.583,.585,.582,.569,.555,.541,.529,.518);CB=(.441,.444,.447,.449,.4535,.459,.466,.474,.480);lw=lambda x:np.interp(x,CX,CW);lz=lambda x:np.interp(x,CX,CB)
s.chain([tb(x,t,b+.006,w*.93) for x,t,b,w in zip(CX,CT,CB,CW)],k=.016,n=6)
s.chain([(3.430,0,.5000,.0300,1.0),(3.455,0,.4860,.0275,.98),(3.471,0,.4700,.0240,.94),(3.4755,0,.4560,.0185,.96),(3.4735,0,.4475,.0125,1.05)],k=.014,n=7)      # le bout du museau descend en pente et s'arrête au niveau du menton
for y in deux:
    s.chain([(x,y*w*.90,b+.012,.0125*(w/.05)**.4) for x,b,w in zip(CX[1:],CB[1:],CW[1:])],k=.012,n=5);s.chain([(x,y*w*.90,b+.0035,.0062) for x,b,w in zip(CX[2:],CB[2:],CW[2:])],k=.005,n=5)      # bord de la mâchoire, lèvre fine
    s.chain([(3.450,y*.0220,.4770,.0066),(3.4595,y*.0190,.4620,.0064),(3.4650,y*.0135,.4500,.0056)],k=.006,n=5)                            # bord denté du crochet
    s.chain([(3.075,y*.080,.525,.030),(3.120,y*.080,.500,.034),(3.170,y*.068,.485,.024)],k=.03)                                        # muscles de la mâchoire
    s.chain([(3.09,y*.066,.560,.016),(3.15,y*.063,.568,.015),(3.19,y*.055,.572,.014),(3.232,y*.049,.568,.0145),(3.270,y*.041,.555,.011)],k=.018)      # arcade et sourcil
    s.chain([(3.28,y*.032,.553,.010),(3.35,y*.027,.540,.009),(3.42,y*.020,.520,.008)],k=.018)                                          # arête du museau
    s.ell((3.322,y*.055,.507),(.040,.0095,.017),k=.018,cut=True)                                                                  # creux devant l'oeil
    s.ell((3.226,y*.0690,.5330),(.0225,.0170,.0185),k=.008,cut=True)
    s.chain([(3.2030,y*.0560,.5365,.0048),(3.2130,y*.0595,.5475,.0066),(3.2290,y*.0575,.5500,.0066),(3.2470,y*.0500,.5400,.0048)],k=.006,n=5);s.chain([(3.2030,y*.0585,.5300,.0046),(3.2140,y*.0620,.5180,.0052),(3.2300,y*.0595,.5165,.0052),(3.2470,y*.0520,.5260,.0046)],k=.006,n=5)      # paupières
    s.chain([(3.4640,y*.0270,.4920,.0032),(3.4710,y*.0255,.4840,.0038),(3.4760,y*.0225,.4755,.0028)],k=.004,n=5,cut=True)              # narine en fente, sur le côté du crochet
    s.ell((3.074,y*.0985,.517),(.0110,.0045,.0140),k=.012,cut=True)                                                               # tympan
    s.yeux.append((A(3.2255,y*.0452,.5335),.0165,A(.12,y*1.,.14)))
s.chain([(3.06,0,.436,.022,2.3),(3.15,0,.4475,.0085,6.6),(3.24,0,.4535,.0075,6.0),(3.34,0,.4600,.0070,4.8),(3.42,0,.4720,.0060,4.0)],GUEULE,.006)      # palais
# ---------- mâchoire du bas : basse et droite
J=[(3.00,.445,.412,.082),(3.06,.449,.412,.083),(3.12,.4485,.407,.076),(3.20,.4480,.404,.058),(3.30,.4500,.416,.0425),(3.37,.4535,.423,.0345),(3.42,.4590,.431,.0275),(3.438,.4600,.439,.0195)];JX,JT,JB,JW=zip(*J);jw=lambda x:np.interp(x,JX,JW);jt=lambda x:np.interp(x,JX,JT)
s.chain([(ro(x,(t+b)/2)[0],0,ro(x,(t+b)/2)[1],(t-b)/2,2*w*.95/(t-b)) for x,t,b,w in J],k=.014,n=6)
q=[ro(*p) for p in((3.415,.4500),(3.436,.4490),(3.4470,.4460))];s.chain([(a,0,b,r,w) for (a,b),r,w in zip(q,(.0150,.0135,.0110),(1.75,1.6,1.3))],k=.010,n=5)      # bout de la mâchoire, logé derrière la pointe du museau
for y in deux:                                                   # lèvre du bas : elle passe devant les dents du haut et rejoint la lèvre du haut
    q=[(*ro(x,lz(x)-.0085),lw(x)*.87,.0064) for x in(3.12,3.17,3.23,3.30,3.37,3.42)]+[(*ro(x,z),w,.0060) for x,z,w in((3.4400,.4660,.0245),(3.4500,.4560,.0195),(3.4560,.4475,.0120),(3.4575,.4445,0.))]
    s.chain([(a,y*w,b,r) for a,b,w,r in q],k=.007,n=5);s.chain([(ro(x,jt(x)-.002)[0],y*lw(x)*.80,ro(x,jt(x)-.002)[1],.0085) for x in(3.12,3.20,3.30,3.37,3.42)],k=.008,n=5)
q=[ro(x,jt(x)-.0005) for x in(3.08,3.18,3.28,3.36,3.415)];s.chain([(a,0,b,.0060,w) for (a,b),w in zip(q,(7.4,6.6,4.9,3.9,3.0))],GUEULE,.005)
q=[ro(x,jt(x)+.003) for x in(3.09,3.18,3.28,3.35,3.385)];s.chain([(a,0,b,r,2.3) for (a,b),r in zip(q,(.017,.0145,.0115,.0075,.0035))],GUEULE,.010)      # langue
s.chain([(3.03,0,.434,.022,2.1),(3.08,0,.440,.015,3.4)],GUEULE,.014)
s.chain([(3.13,0,.418,.034,1.8),(3.02,0,.405,.048,1.7),(2.92,0,.375,.052,1.4)],k=.04)                                                 # gorge
# dents coniques, recourbées vers l'arrière
R0=np.random.default_rng(11)
for y in deux:
    for i in range(9):t=i/8;s.dents.append(('tete',A(3.4490+.0190*t,y*(.0170-.0095*t),.4755-.0280*t),A(-.50+.25*t,y*.04,-1),(.0170+.002*R0.random())*(1-.58*t),.0040))
    for i,x in enumerate(np.linspace(3.428,3.190,31)):s.dents.append(('tete',A(x,y*lw(x)*.735,lz(x)+.0030),A(-.22,y*.02,-1),(.0195+.0055*R0.random())*(1-.42*(i/30)**1.5),.0042*(1-.25*i/30)))
    for i,x in enumerate(np.linspace(3.432,3.200,28)):
        a=ro(x,jt(x)-.0035);n=ro(x,1+jt(x)-.0035);s.dents.append(('machoire',A(a[0],y*jw(x)*.64,a[1]+.0020),A(n[0]-a[0]-.18,-y*.02,n[1]-a[1]),(.0170+.0045*R0.random())*(1-.35*i/27),.0036))
q=lambda x,z:(x,Yq(x),z)
for n in(('bassin',(1.45,0,.33),(1.95,0,.33),'',.20),('torse',(1.95,0,.33),(2.52,0,.33),'bassin',.20),('cou1',(2.58,0,.35),(2.80,0,.40),'torse',.14),('cou2',(2.80,0,.40),(3.00,0,.47),'cou1',.11),('tete',(3.06,0,.51),(3.46,0,.50),'cou2',.085),('machoire',(HX,0,HZ-.012),(ro(3.42,.442)[0],0,ro(3.42,.442)[1]),'tete',.048),('queue1',q(1.40,.32),q(1.12,.30),'bassin',.13),('queue2',q(1.12,.30),q(.84,.265),'queue1',.10),('queue3',q(.84,.265),q(.56,.232),'queue2',.075),('queue4',q(.56,.232),q(.28,.19),'queue3',.055),('queue5',q(.28,.19),q(.01,.145),'queue4',.04)):s.os(*n)
s.os('mandibule',(3.08,.072,.420),(ro(3.40,.440)[0],.030,ro(3.40,.440)[1]),'machoire',.048,True);s.os('joue',(3.06,.075,.500),(3.44,.024,.500),'tete',.070,True)
for g,P,noms,pa in(('_G',AVG,('bras','avantbras','main'),'torse'),('_D',AVD,('bras','avantbras','main'),'torse'),('_G',ARG,('cuisse','jambe','pied'),'bassin'),('_D',ARD,('cuisse','jambe','pied'),'bassin')):
    a,b,c=P;s.os(noms[0]+g,a,b,pa,.090);s.os(noms[1]+g,b,(c[0],c[1],.066),noms[0]+g,.070);s.os(noms[2]+g,(c[0]+.018,c[1],.040),(c[0]+.145,c[1],.020),noms[1]+g,.070)
def peau(V,N,mat):
    x,y,z=V.T;gu=mat[:,0];D,K,JO,JU,AT=reperes(s,V);haut,bas=np.interp(x,XC,TC),np.interp(x,XC,BC);h=np.clip((z-bas)/(haut-bas),0,1.2);n=lambda f,o=3,g=1:fbm(V*f/U,o,g)
    yq=np.array([Yq(a) for a in np.linspace(0,3.6,400)]);yr=y-np.interp(x,np.linspace(0,3.6,400),yq)
    fv,f1,f2=n(1.6,3,3),n(6,4,1),n(17,3,5);pat,pat2=ss(.42,.6,n(6,2,21)),ss(.4,.62,n(9,2,33));sol=(z<.078)&(np.abs(yr)>.25)&(x>1.3)
    K=np.where(sol,np.maximum(K,2.3),K);mb=np.where(sol,1,ss(1.75,1.15,D)*ss(.12,.4,np.where(K<1,K,1)));te=ss(3.03,3.08,x);co=(1-mb)*(1-te)*(1-gu);pe=1-gu
    dep=np.zeros(len(V),np.float32)
    dep-=.0055*pli((x+.40*np.abs(yr)-.35*(z-.4)+.035*f1)/.040)*ss(2.58,2.68,x)*ss(3.09,3.02,x)*(.4+.6*pat)*ss(1.,.72,h)*pe               # cou et gorge
    dep-=.0050*pli((AT+.035*f1)/.031)*ss(.095,.125,AT)*ss(.25,.18,AT)*(.3+.7*pat)*ss(.92,.65,h)*(1-te)                              # aisselles, aine
    dep-=.0046*pli((JU+.010*f2)/.0195)*ss(1.6,.7,JO)*mb*(.45+.55*pat2)                                                            # articulations
    dep-=.0030*pli((x+.18*z+.05*f1)/.062,.2)*ss(1.72,1.85,x)*ss(2.42,2.32,x)*ss(.78,.55,h)*ss(.08,.25,h)*co*(.35+.65*pat)                # côtes devinées
    dep+=.0065*(f1-.47)*pe*(1-.65*te)*(1-.5*mb)
    # écailles : grandes et allongées sur le dos et la queue, petites sur le flanc, larges plaques souples sous le ventre
    d1,t1=centres(V/A(.034,.024,.024),3,.7);d2,t2=centres(V/A(.0165,.0125,.0125),9,.75);dos=ss(.50,.80,h)*co;ventre=ss(.16,.06,h)*co*ss(-.2,-.6,N[:,2])
    b1=ss(.50,.12,d1);b2=ss(.48,.14,d2);dep+=(b1*(.45+.55*t1)*.0050*dos+b2*(.4+.6*t2)*.0022*(co*(1-dos)*(1-ventre)+.9*mb)+b2*.0010*te)*pe
    vp=np.maximum(pli(x/.034,.13),pli((yr+.02*(np.floor(x/.034+.5)%2))/.040,.10));dep-=.0022*vp*ventre
    FAUVE,SOMBRE,BANDE,ROUX,CLAIR=A(.225,.150,.070),A(.090,.070,.042),A(.026,.024,.018),A(.330,.150,.055),A(.500,.390,.225)
    col=np.broadcast_to(FAUVE,(len(V),3)).copy();col=mel(col,SOMBRE,ss(.45,1.,h+.4*(fv-.5))*.75*(1-te));col=mel(col,ROUX,co*np.exp(-((h-.42+.25*(f1-.5))/.17)**2)*.50);col=mel(col,CLAIR,ss(.30,.05,h+.26*(f1-.5))*.88*(1-mb*.8)*(1-te))
    ph=(x+.10*(f1-.5)+.05*(h-.5))/.235;w=.5+.5*np.cos(2*np.pi*ph);ba=ss(.60,.86,w+.95*(n(5,4,41)-.5))*ss(.20,.55,h+.35*(n(4,3,47)-.5))*ss(3.0,2.85,x)*(1-mb);col=mel(col,BANDE,ba*.68*(.75+.5*f2))                           # bandes sombres, déchirées
    col=mel(col,BANDE,ss(.575,.63,n(9,3,43))*ss(.3,.6,h)*(1-te)*(1-mb)*.55)
    lu=ss(.462,.480,z+.10*(3.45-x)*0+.0*x);col=mel(col,CLAIR,te*ss(.485,.462,z-.035*ss(3.44,3.1,x)*-1+0*lu)*.55*pe);col=mel(col,SOMBRE,te*ss(.535,.575,z+.10*(x-3.2)*ss(3.2,3.25,x))*.75*pe)
    col=mel(col,BANDE,te*ss(.0165,.005,np.abs(z-(.531-.10*(3.226-x)*ss(3.226,3.0,x)-.10*np.maximum(x-3.226,0))))*ss(.024,.034,np.abs(y))*ss(3.42,3.30,x)*pe*.80)      # bande sombre à travers l'oeil
    col=mel(col,SOMBRE,mb*ss(1.1,2.2,K)*.6);col=mel(col,BANDE,mb*ss(.55,.61,n(7,3,51))*.65)
    col*=(.70+.60*f2)[:,None];col=mel(col,FAUVE*1.5,b1*dos*.20*(1-ba));col=mel(col,CLAIR,b2*(co*(1-dos)+mb)*.10);col*=(1-.30*vp*ventre)[:,None]
    r=lambda c,l:np.exp(-(np.linalg.norm(np.stack([x-c[0],np.abs(y)-c[1],z-c[2]],1)/A(*l),axis=1))**4)
    col=mel(col,(.045,.034,.024),r((3.074,.093,.517),(.013,.013,.017))*.6);col=mel(col,(.014,.011,.009),np.clip(r((3.4675,.026,.488),(.0050,.007,.0065))+r((3.4735,.024,.480),(.0045,.007,.0065)),0,1)*pe)
    lv=mel(np.broadcast_to(A(.40,.13,.10),(len(V),3)),(.12,.028,.026),ss(3.20,3.08,x));col=mel(col,lv*(.8+.4*f2)[:,None],ss(.3,.7,gu));col*=(1-.32*np.clip(-dep/.0046,0,1)*(1-te)*pe)[:,None]
    return col,dep,np.clip(.75*co+.75*mb+.45*te,0,1)*pe,np.clip(.8*te+.3*mb,0,1)
finit(s,'proterosuchus',peau,1.75,OUT,H>.0060,lambda c:c[:,0]>3.05,tris=24000,rough=.62,relief=.0028,ombre=.42,iris=(.50,.30,.04),pupille=(.42,1.15),teteuv=1.55,cb=A(-.20,0,0))
