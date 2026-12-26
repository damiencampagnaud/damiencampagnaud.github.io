# Seymouria baylorensis, 60 cm. Crâne, membres, cinq doigts et cinq orteils : squelettes de Commons (Hul, FMNH, Dallas) ; bouts des doigts ronds, sans griffes, et aucune écaille osseuse (Berman et al. 2000).
# Le grain de la peau et les couleurs ne sont pas connus : ce sont des choix.
import sys,os
OUTILS,OUT,H=sys.argv[-3],sys.argv[-2],float(sys.argv[-1]);sys.path[:0]=[os.path.dirname(os.path.abspath(__file__)),OUTILS]
from detail_commun import *
U=.14;s=Bete(-.012,.618,.126,-.005,.176,H,U);deux=(1,-1)
Yq=lambda x:float(.034*(1-ss(0,.2,x))*math.sin((.2-min(float(x),.2))*11))
corps=[(.0,.107,.1025,.0022),(.03,.1115,.101,.0052),(.07,.1185,.0975,.0098),(.11,.1255,.093,.0145),(.15,.133,.088,.0195),(.19,.1415,.081,.0275),(.23,.1505,.0735,.0375),(.27,.158,.0665,.0465),(.31,.1625,.061,.0525),(.35,.163,.058,.054),(.39,.159,.0595,.050),(.43,.1525,.067,.043),(.465,.151,.077,.041),(.49,.155,.085,.043)]
XC,TC,BC=[[q[i] for q in corps] for i in(0,1,2)]
s.chain([tb(x,t,b,w,Yq(x)) for x,t,b,w in corps],k=.009,n=6)
for i in range(24):x=.468-i*.0112;s.ell((x,Yq(x),np.interp(x,XC,TC)-.0012),(.0042,.0062,.0036),k=.004)                              # arcs neuraux larges et renflés
for y in deux:
    s.chain([(.45,y*.016,.146,.0115),(.36,y*.019,.150,.012),(.28,y*.018,.146,.0115),(.19,y*.0125+Yq(.19),.128,.0085)],k=.011)
    s.ell((.436,y*.037,.112),(.022,.013,.028),k=.012);s.ell((.444,y*.022,.079),(.024,.018,.013),k=.012);s.ell((.232,y*.028,.11),(.026,.015,.024),k=.012)
    s.chain([(.41,y*.0475,.083,.005),(.36,y*.0535,.079,.006),(.30,y*.0505,.081,.006),(.26,y*.042,.087,.004)],k=.011)
AVG,AVD=((.438,.034,.103),(.420,.074,.073),(.458,.084,.0185)),((.438,-.034,.103),(.398,-.072,.074),(.409,-.086,.0185))
ARG,ARD=((.228,.026,.104),(.250,.073,.076),(.202,.086,.019)),((.228,-.026,.104),(.268,-.069,.077),(.247,-.088,.019))
RA,RP=(.0225,.0190,.0145,.0142,.0116,.0106),(.0245,.0205,.0152,.0147,.0118,.0108)
for P,R in((AVG,RA),(AVD,RA),(ARG,RP),(ARD,RP)):s.membre(P,R)
FA,FP=(.60,.82,1.,.98,.66),(.55,.74,.92,1.06,.70);AA=(-42,-20,1,22,48)
for c,cap,L in((AVG[2],.18,FA),(AVD[2],-.30,FA),(ARG[2],.32,FP),(ARD[2],-.20,FP)):s.pied(c,.0325,cap,.0118,L,AA,.0037,U)
# ---------- crâne : large, en triangle, haut derrière, encoche de l'oreille
CX=(.475,.487,.502,.518,.534,.550,.565,.578,.588,.5915,.593);CW=(.0465,.050,.0505,.0485,.0445,.0385,.0315,.0245,.0180,.0150,.0130)
CT=np.interp(CX,(.47,.49,.51,.53,.55,.57,.585,.598),(.154,.1605,.1625,.1605,.1535,.144,.1355,.125));CB=np.interp(CX,(.47,.5,.53,.56,.598),(.1115,.1125,.1135,.1145,.1155));lw=lambda x:np.interp(x,CX,CW)
JB=np.interp(CX,(.47,.49,.51,.54,.57,.598),(.0865,.087,.0905,.0965,.102,.108))
s.chain([tb(x,t,b,w*.95) for x,t,b,w in zip(CX,CT,CB,CW)],k=.006,n=5);s.chain([tb(x,b+.001,j,w*.90) for x,b,j,w in zip(CX[:-1],CB,JB,CW)],k=.006,n=5)
for y in deux:
    s.chain([(x,y*w*.80,b+.0105,.0088*(w/.05)**.5) for x,b,w in zip(CX[1:8],CB[1:],CW[1:])],k=.007,n=5)                                 # joue pleine jusqu'à la lèvre
    s.chain([(x,y*w*.90,b+.0045,.0047) for x,b,w in zip(CX[1:],CB[1:],CW[1:])],k=.004,n=5);s.chain([(x,y*w*.865,b-.0050,.0043) for x,b,w in zip(CX[1:-1],CB[1:],CW[1:])],k=.004,n=5)    # lèvres
    s.chain([(x,y*(w*.99+.0016),b-.0003,.00115) for x,b,w in zip(CX[2:],CB[2:],CW[2:])],k=.0022,n=5,cut=True)                          # fente de la bouche
    s.chain([(.480,y*.039,.107,.010),(.500,y*.041,.107,.0085),(.52,y*.038,.108,.006)],k=.008)                                         # muscles de la mâchoire
    s.chain([(.475,y*.030,.1535,.0056),(.492,y*.034,.1575,.0060),(.512,y*.0345,.1575,.0056)],k=.007)                                    # rebord osseux au-dessus de l'oreille
    s.ell((.4875,y*.0498,.1385),(.0086,.0052,.0078),k=.0035,cut=True)                                                                  # tympan
    s.chain([(.524,y*.0315,.1525,.0062),(.536,y*.0325,.1510,.0070),(.548,y*.0285,.1460,.0052)],k=.006)                                  # orbite
    s.ell((.537,y*.0420,.1475),(.0083,.0080,.0072),k=.0028,cut=True)
    s.chain([(.5275,y*.0365,.1515,.0017),(.532,y*.0385,.1552,.0019),(.5400,y*.0378,.1555,.0019),(.5470,y*.0338,.1520,.0017)],k=.002,n=5);s.chain([(.5275,y*.0375,.1485,.0016),(.532,y*.0405,.1435,.0018),(.5395,y*.0398,.1425,.0018),(.5465,y*.0350,.1455,.0016)],k=.002,n=5)
    s.ell((.5865,y*.0135,.1300),(.0055,.0045,.0035),k=.004);s.ell((.5880,y*.0165,.1312),(.0024,.0022,.0025),k=.0014,cut=True)             # narine
    s.yeux.append((A(.5372,y*.0337,.1486),.0063,A(.14,y*1.,.18)))
s.chain([(.480,0,.095,.010,3.),(.455,0,.085,.012,2.8),(.43,0,.076,.011,2.7)],k=.012)                                                    # gorge
s.chain([(.584,-.0135,.111,.0052),(.590,-.007,.111,.0054),(.5915,0,.111,.0054),(.590,.007,.111,.0054),(.584,.0135,.111,.0052)],k=.005,n=5);s.chain([(.580,-.0175,.121,.0075),(.5885,-.008,.122,.0076),(.590,0,.122,.0076),(.5885,.008,.122,.0076),(.580,.0175,.121,.0075)],k=.006,n=5)      # menton, bout du museau
R0=np.random.default_rng(8)
for y in deux:
    for x in np.linspace(.528,.590,11):s.dents.append(('tete',A(x,y*lw(x)*.955,np.interp(x,CX,CB)+.0013),A(-.05,y*.1,-1),.0030+.0012*R0.random(),.00075))
for n in(('bassin',(.215,0,.112),(.31,0,.11),'',.055),('torse',(.31,0,.11),(.43,0,.108),'bassin',.055),('cou',(.44,0,.11),(.478,0,.118),'torse',.038),('tete',(.49,0,.126),(.59,0,.118),'cou',.042),('queue1',(.195,Yq(.195),.111),(.13,Yq(.13),.109),'bassin',.033),('queue2',(.13,Yq(.13),.109),(.065,Yq(.065),.107),'queue1',.022),('queue3',(.065,Yq(.065),.107),(.004,Yq(.004),.104),'queue2',.014)):s.os(*n)
for g,P,noms,pa in(('_G',AVG,('bras','avantbras','main'),'torse'),('_D',AVD,('bras','avantbras','main'),'torse'),('_G',ARG,('cuisse','jambe','pied'),'bassin'),('_D',ARD,('cuisse','jambe','pied'),'bassin')):
    a,b,c=P;s.os(noms[0]+g,a,b,pa,.024);s.os(noms[1]+g,b,(c[0],c[1],.015),noms[0]+g,.019);s.os(noms[2]+g,(c[0]+.004,c[1],.009),(c[0]+.03,c[1],.005),noms[1]+g,.018)
def peau(V,N,mat):
    x,y,z=V.T;D,K,JO,JU,AT=reperes(s,V);haut,bas=np.interp(x,XC,TC),np.interp(x,XC,BC);h=np.clip((z-bas)/(haut-bas),0,1.2);n=lambda f,o=3,g=1:fbm(V*f/U,o,g)
    fv,f1,f2=n(1.6,3,3),n(5,4,1),n(15,3,5);pat,pat2=ss(.42,.6,n(6,2,21)),ss(.4,.62,n(9,2,33));sol=(z<.0165)&(np.abs(y)>.062)
    K=np.where(sol,np.maximum(K,2.3),K);mb=np.where(sol,1,ss(1.75,1.15,D)*ss(.12,.4,np.where(K<1,K,1)));te=ss(.478,.492,x);co=(1-mb)*(1-te);crane=te*ss(.119,.126,z)*ss(-.2,.25,N[:,2]+.2)
    dep=np.zeros(len(V),np.float32)
    dep-=.00125*pli((x+.4*np.abs(y)+.008*f1)/.0078)*ss(.435,.455,x)*ss(.497,.478,x)*(.4+.6*pat)*ss(1.02,.8,h)
    dep-=.00115*pli((AT+.007*f1)/.0062)*ss(.018,.026,AT)*ss(.052,.036,AT)*(.3+.7*pat)*ss(.95,.7,h)*(1-te)
    dep-=.00105*pli((JU+.002*f2)/.0040)*ss(1.6,.7,JO)*mb*(.4+.6*pat2)
    dep-=.00080*pli((x+.12*z+.010*f1)/.0112,.2)*ss(.24,.27,x)*ss(.42,.39,x)*ss(.75,.5,h)*ss(.05,.2,h)*co*(.35+.65*pat)              # côtes devinées
    dep-=.00060*pli((x+.004*f1)/.0072)*ss(.2,.17,x)*co*(.4+.6*pat);dep+=.0015*(f1-.47)*(1-.6*te)*(1-.5*mb)
    d2,t2=centres(V/A(.0030,.0026,.0026),9,.8);b2=ss(.46,.14,d2)*(.3+.8*t2);dos=ss(.3,.75,h)*co;dep+=b2*.00036*(dos+.45*mb+.12*te)
    c1,_=centres(V/.0036,17,.9);creux=ss(.42,.1,c1);dep-=.00062*creux*crane
    BRUN,SOMBRE,TACHE,OCRE,CLAIR=A(.185,.105,.055),A(.085,.050,.032),A(.030,.020,.016),A(.40,.215,.060),A(.52,.40,.235)
    col=np.broadcast_to(BRUN,(len(V),3)).copy();col=mel(col,SOMBRE,ss(.5,1.,h+.4*(fv-.5))*.7*(1-te));col=mel(col,OCRE,co*np.exp(-((h-.34+.25*(f1-.5))/.16)**2)*.75);col=mel(col,CLAIR,ss(.27,.02,h+.25*(f1-.5))*.9*(1-mb*.8)*(1-te))
    t_=ss(.545,.60,n(3.6,3,41))*ss(.3,.55,h);t2_=ss(.585,.63,n(8,3,43));col=mel(col,TACHE,np.maximum(t_,t2_*.8)*.75*(1-te*.55))
    col=mel(col,CLAIR,te*ss(.119,.110,z)*.8);col=mel(col,OCRE,te*np.exp(-((z-.1195)/.0035)**2)*.5);col=mel(col,SOMBRE,te*ss(.142,.156,z)*.6)
    col=mel(col,TACHE,te*ss(.0062,.0025,np.abs(z-(.1475-.10*(.537-x)*ss(.537,.5,x)-.40*np.maximum(x-.537,0))))*ss(.020,.028,np.abs(y))*ss(.575,.555,x)*.75)            # bande sombre à travers l'oeil
    col=mel(col,SOMBRE,mb*ss(1.3,2.3,K)*.5);col=mel(col,TACHE,mb*ss(.56,.62,n(7,3,51))*.55)
    col*=(.70+.60*f2)[:,None];col=mel(col,OCRE,b2*.12);col*=(1-.32*creux*crane)[:,None]
    col=mel(col,A(.07,.042,.028),te*np.exp(-(np.hypot(np.hypot(x-.4875,z-.1385),(np.abs(y)-.047)*.6)/.0072)**2)*.6)
    col=mel(col,(.012,.01,.008),np.exp(-(np.linalg.norm(np.stack([x-.588,np.abs(y)-.0165,z-.1312],1),axis=1)/.0026)**4));fente=te*ss(.0016,.0006,np.abs(z-(np.interp(x,CX,CB)-.0003)))*ss(.507,.512,x);col=mel(col,(.05,.022,.018),fente*.85)
    col*=(1-.32*np.clip(-dep/.0009,0,1)*(1-te))[:,None]
    return col,dep,np.clip(.55*co+.6*mb+.25*te,0,1),np.clip(te+.4*mb,0,1)
finit(s,'seymouria',peau,.3,OUT,H>.0013,lambda c:c[:,0]>.482,tris=20000,rough=.62,relief=.0020,ombre=.30,iris=(.45,.24,.035),pupille=(.9,1.05),teteuv=1.45)
