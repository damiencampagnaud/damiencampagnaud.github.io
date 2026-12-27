# Lystrosaurus murrayi, 1 m (taille de la fiche). Profil : squelette d'Abel (1919) ; crâne : Abel (1912) et Commons « Lystrosaurus murrayi skull » ; largeur et pose des pattes : squelettes montés (Dinosaurium, L. hedini).
# Peau grenue, tannée, sans poils : momies du Karoo décrites en 2022. Couleurs, gorge et longueur visible des défenses : choix.
import sys,os
OUTILS,OUT,H=sys.argv[-3],sys.argv[-2],float(sys.argv[-1]);sys.path[:0]=[os.path.dirname(os.path.abspath(__file__)),OUTILS]
from detail_commun import *
U=.28;s=Bete(-.02,1.02,.27,-.008,.385,H,U);deux=(1,-1);CORNE,IVOIRE=(0,1,0),(0,0,1)
HX,HZ,AN=.848,.214,.30                                           # charnière ; la gueule est sculptée ouverte de 0,30 rad, l'animation la referme
def ro(x,z,a=-AN):return HX+(x-HX)*math.cos(a)-(z-HZ)*math.sin(a),HZ+(x-HX)*math.sin(a)+(z-HZ)*math.cos(a)
corps=[(.0,.222,.208,.0065),(.03,.245,.206,.015),(.06,.267,.205,.024),(.09,.289,.200,.035),(.12,.309,.190,.050),(.155,.327,.172,.070),(.20,.340,.154,.088),(.25,.349,.139,.102),(.31,.356,.127,.115),(.38,.361,.119,.123),(.45,.363,.116,.1255),(.52,.362,.118,.122),(.58,.359,.124,.115),(.64,.353,.134,.104),(.69,.345,.149,.090),(.735,.335,.168,.076),(.775,.328,.184,.067),(.815,.326,.197,.063)]
XC,TC,BC=[[q[i] for q in corps] for i in(0,1,2)]
s.chain([tb(*q) for q in corps],k=.02,n=6)
for i in range(22):x=.70-i*.026;s.ell((x,0,np.interp(x,XC,TC)-.002),(.0085,.0065,.0075),k=.012)                                     # épines du dos, à peine visibles
for y in deux:
    s.chain([(.80,y*.030,.305,.028),(.68,y*.034,.327,.026),(.50,y*.036,.342,.024),(.30,y*.034,.334,.024),(.17,y*.024,.305,.018)],k=.03)   # muscles du dos et de la nuque
    s.chain([(.665,y*.072,.318,.020),(.685,y*.084,.275,.027),(.700,y*.082,.235,.032)],k=.03)                                        # omoplate, haute et étroite
    s.ell((.715,y*.045,.180),(.048,.040,.036),k=.03);s.ell((.215,y*.060,.268),(.068,.036,.055),k=.03)                              # poitrine, hanche
AVG,AVD=((.700,.078,.232),(.650,.163,.168),(.688,.172,.044)),((.694,-.078,.232),(.622,-.157,.172),(.628,-.176,.046))
ARG,ARD=((.215,.062,.238),(.268,.128,.170),(.212,.136,.046)),((.212,-.062,.238),(.292,-.118,.172),(.272,-.136,.046))
RA,RP=(.060,.052,.040,.0385,.0325,.0315),(.066,.055,.038,.0365,.0300,.0290)
for P,R in((AVG,RA),(AVD,RA),(ARG,RP),(ARD,RP)):s.membre(P,R)
F,G_=(.74,.95,1.,.96,.78),(.72,.93,1.,.97,.76)
for c,cap,L,l,o in((AVG[2],.10,F,.054,'main_G'),(AVD[2],-.22,F,.054,'main_D'),(ARG[2],.16,G_,.050,'pied_G'),(ARD[2],-.12,G_,.050,'pied_D')):s.pied(c,l,cap,.0315,L,(-40,-19,1,21,43),.0112,U,o)
s.griffes=[(o,b+d*.003+A(0,0,.0020),d,.0225,.0076) for o,b,d,l,r in s.griffes]                                                      # griffes larges et émoussées
# ---------- crâne : face abrupte tournée vers le bas, orbites hautes, arcades larges derrière
s.chain([(.812,0,.262,.066,1.10),(.850,0,.272,.067,1.08),(.890,0,.279,.061,1.07),(.915,0,.283,.054,1.11),(.938,0,.262,.048,1.08),(.957,0,.240,.040,1.08),(.966,0,.222,.032,1.12)],k=.016,n=7)
s.chain([(.945,0,.312,.010,1.8),(.966,0,.285,.010,1.6),(.984,0,.252,.009,1.5),(.992,0,.224,.008,1.5)],k=.024,n=6)                         # arête du museau, à peine marquée
for y in deux:
    s.chain([(.9635,y*.0375,.2170,.0125),(.945,y*.0420,.2430,.0145),(.920,y*.0480,.2660,.0155),(.890,y*.0545,.2830,.0165),(.850,y*.0590,.2960,.0200),(.812,y*.0500,.3000,.0220)],k=.024,n=6)      # de la racine de la défense à l'arcade, d'un seul trait
    s.ell((.846,y*.054,.256),(.044,.0235,.044),k=.026)                                                                            # muscle de la mâchoire, à fleur
    s.chain([(.952,y*.0290,.2320,.0150),(.930,y*.0350,.2330,.0165),(.905,y*.0400,.2370,.0180),(.880,y*.0450,.2430,.0190)],k=.018,n=5);s.chain([(.957,y*.0330,.2150,.0085),(.935,y*.0385,.2135,.0082),(.910,y*.0435,.2150,.0082),(.888,y*.0475,.2190,.0082)],k=.011,n=5)          # bord de la joue, qui recouvre la mâchoire
    s.chain([(.888,y*.046,.3150,.0125),(.914,y*.0465,.3215,.0120),(.938,y*.0415,.3130,.0115)],k=.018)                                # bord de l'orbite, au ras du crâne
    s.ell((.9155,y*.0620,.3060),(.0190,.0145,.0165),k=.007,cut=True)
    s.chain([(.8975,y*.0535,.3090,.0036),(.9055,y*.0580,.3180,.0050),(.9200,y*.0580,.3190,.0050),(.9340,y*.0505,.3105,.0036)],k=.005,n=5);s.chain([(.8975,y*.0550,.3035,.0034),(.9065,y*.0600,.2940,.0046),(.9205,y*.0590,.2925,.0046),(.9340,y*.0515,.3005,.0034)],k=.005,n=5)      # paupières
    s.ell((.958,y*.0320,.2860),(.0130,.0100,.0120),k=.016);s.chain([(.9615,y*.0418,.2885,.0020),(.9660,y*.0400,.2845,.0028)],k=.0055,n=4,cut=True)      # narine en virgule, devant et sous l'oeil
    s.chain([(.9665,y*.0385,.219,.0086),(.9640,y*.0395,.202,.0080),(.9600,y*.0398,.186,.0062),(.9555,y*.0392,.171,.0022)],IVOIRE,.0025,n=6)      # défense
    s.yeux.append((A(.9155,y*.0432,.3060),.0140,A(.16,y*1.,.08)))
for z,r,e in((.2260,.0100,.0030),(.2120,.0068,.0075),(.2030,.0046,.0095),(.1960,.0020,.0100)):s.chain([(.9600+e,-.0335,z,r),(.9730+e,-.0235,z-.0015,r),(.9810+e,-.0110,z,r),(.9835+e,0,z-.0004,r),(.9810+e,.0110,z,r),(.9730+e,.0235,z-.0015,r),(.9600+e,.0335,z,r)],CORNE,.006,n=5)      # bec du haut : une lame de corne
s.chain([(.845,0,.222,.010,3.6),(.89,0,.220,.0075,5.2),(.925,0,.216,.0065,4.6),(.955,0,.213,.0055,3.8)],GUEULE,.005)                    # palais
# ---------- mâchoire du bas : courte et haute, bout retroussé derrière le bec
J=[(.835,.216,.180,.044),(.865,.213,.171,.047),(.895,.2115,.168,.043),(.922,.208,.1650,.036),(.945,.2055,.1655,.0305),(.9590,.203,.1705,.0240)]
s.chain([(ro(x,(t+b)/2)[0],0,ro(x,(t+b)/2)[1],(t-b)/2,2*w/(t-b)) for x,t,b,w in J],k=.010,n=6)
for z,r in((.1790,.0110),(.1905,.0090),(.1995,.0056),(.2075,.0022)):s.chain([(ro(x,z)[0],y,ro(x,z)[1],r) for x,y in((.9440,-.0215),(.9560,-.0130),(.9600,0),(.9560,.0130),(.9440,.0215))],CORNE,.005,n=5)      # bec du bas, en pelle
q=[ro(x,z) for x,z in((.865,.2125),(.90,.2085),(.932,.2045))];s.chain([(a,0,b,.0045,w) for (a,b),w in zip(q,(7.4,7.0,5.0))],GUEULE,.004)
q=[ro(x,z) for x,z in((.865,.2155),(.90,.2130),(.928,.2090),(.940,.2070))];s.chain([(a,0,b,r,2.2) for (a,b),r in zip(q,(.0110,.0100,.0080,.0045))],GUEULE,.006)      # langue épaisse
s.chain([(.838,0,.206,.015,2.6),(.868,0,.212,.010,4.)],GUEULE,.008)
s.chain([(.862,0,.178,.018,2.1),(.825,0,.190,.024,2.0),(.785,0,.200,.030,1.8)],k=.022)                                                # gorge
for n in(('bassin',(.215,0,.250),(.40,0,.245),'',.13),('torse',(.40,0,.245),(.66,0,.245),'bassin',.13),('cou',(.69,0,.255),(.80,0,.262),'torse',.085),('tete',(.835,0,.275),(.975,0,.245),'cou',.068),('machoire',(HX,0,HZ-.012),(ro(.955,.188)[0],0,ro(.955,.188)[1]),'tete',.030),('queue1',(.135,0,.258),(.075,0,.240),'bassin',.055),('queue2',(.075,0,.240),(.008,0,.216),'queue1',.030)):s.os(*n)
for g,P,noms,pa in(('_G',AVG,('bras','avantbras','main'),'torse'),('_D',AVD,('bras','avantbras','main'),'torse'),('_G',ARG,('cuisse','jambe','pied'),'bassin'),('_D',ARD,('cuisse','jambe','pied'),'bassin')):
    a,b,c=P;s.os(noms[0]+g,a,b,pa,.056);s.os(noms[1]+g,b,(c[0],c[1],.038),noms[0]+g,.045);s.os(noms[2]+g,(c[0]+.008,c[1],.022),(c[0]+.062,c[1],.011),noms[1]+g,.042)
def peau(V,N,mat):
    x,y,z=V.T;gu,co_,iv=mat.T;au=np.clip(gu+co_+iv,0,1);D,K,JO,JU,AT=reperes(s,V);haut,bas=np.interp(x,XC,TC),np.interp(x,XC,BC);h=np.clip((z-bas)/(haut-bas),0,1.2);n=lambda f,o=3,g=1:fbm(V*f/U,o,g)
    fv,f1,f2=n(1.8,3,3),n(5,4,1),n(15,3,5);pat,pat2=ss(.42,.6,n(6,2,21)),ss(.4,.62,n(9,2,33));sol=(z<.036)&(np.abs(y)>.10)
    K=np.where(sol,np.maximum(K,2.3),K);mb=np.where(sol,1,ss(1.75,1.15,D)*ss(.12,.4,np.where(K<1,K,1)));te=ss(.815,.850,x);co=(1-mb)*(1-te);pe=1-au
    dep=np.zeros(len(V),np.float32)
    dep-=.0030*pli((x+.35*np.abs(y)-.25*(z-.25)+.016*f1)/.0185)*ss(.705,.745,x)*ss(.845,.805,x)*(.45+.55*pat)*ss(1.05,.85,h)             # plis du cou
    dep-=.0026*pli((AT+.016*f1)/.0140)*ss(.050,.066,AT)*ss(.118,.090,AT)*(.3+.7*pat)*ss(.92,.65,h)*(1-te)                             # aisselles, aine
    dep-=.0024*pli((JU+.005*f2)/.0088)*ss(1.6,.7,JO)*mb*(.45+.55*pat2)                                                             # articulations
    dep-=.0011*pli((x+.10*z+.02*f1)/.0245,.22)*ss(.30,.36,x)*ss(.62,.56,x)*ss(.80,.55,h)*ss(.08,.25,h)*co*(.3+.7*pat)                    # côtes à peine devinées
    dep-=.0015*pli((x+.010*f1)/.0150)*ss(.17,.13,x)*co*(.4+.6*pat);dep-=.0016*pli((z+.25*x+.02*f1)/.0170)*ss(.30,.08,h)*ss(.3,.4,x)*ss(.66,.6,x)*co*pat
    dep+=.0030*(f1-.47)*pe*(1-.6*te)*(1-.4*mb)
    d1,t1=centres(V/.0074,9,.85);d2,_=centres(V/.0046,17,.9);creux=ss(.40,.08,d2)*pe;verrue=ss(.46,.12,d1)*(t1>.55)*pe                        # peau grenue des momies : petits creux et grains
    dep-=.00060*creux*(1-.35*te);dep+=.00095*verrue*(.25+.75*ss(.25,.7,h)*co+.35*mb)
    dep-=.0008*pli((z+.03*f2)/.0085,.2)*co_*.5
    BRUN,SOMBRE,TACHE,ROUX,CLAIR=A(.205,.135,.090),A(.090,.062,.047),A(.040,.029,.025),A(.36,.150,.075),A(.46,.35,.245)
    col=np.broadcast_to(BRUN,(len(V),3)).copy();col=mel(col,SOMBRE,ss(.45,1.,h+.4*(fv-.5))*.80*(1-te));col=mel(col,CLAIR,ss(.34,.04,h+.28*(f1-.5))*.80*(1-mb*.85)*(1-te))
    t_=ss(.50,.60,n(5.5,4,41))*ss(.35,.75,h);t2_=ss(.56,.63,n(11,3,43));col=mel(col,TACHE,np.maximum(t_,t2_*.7)*.58*(1-te*.6))
    col=mel(col,ROUX,te*np.exp(-(((x-.866)/.040)**2+((z-.262)/.040)**2))*ss(.03,.055,np.abs(y))*.34*pe);col=mel(col,ROUX,ss(.72,.78,x)*(1-te)*ss(.55,.25,h)*.30)
    col=mel(col,SOMBRE,te*ss(.300,.335,z)*.65*pe);col=mel(col,CLAIR,te*ss(.208,.180,z)*.55*pe);col=mel(col,TACHE,te*np.exp(-(((x-.9155)/.025)**2+((z-.306)/.022)**2)**2)*ss(.03,.045,np.abs(y))*.30)
    col=mel(col,SOMBRE,mb*ss(1.1,2.2,K)*.65);col=mel(col,TACHE,mb*ss(.56,.62,n(6,3,51))*.45)
    col*=(.72+.56*f2)[:,None];col*=(1-.30*creux)[:,None];col=mel(col,CLAIR,verrue*ss(.3,.7,h)*co*.16)
    nar=np.exp(-(np.linalg.norm(np.stack([x-.9650,np.abs(y)-.0385,z-.2850],1),axis=1)/.0036)**4)*pe*.85;col=mel(col,(.014,.010,.008),nar)
    corne=mel(np.broadcast_to(A(.066,.047,.035),(len(V),3)),(.20,.135,.080),ss(.35,.75,.6*fbm(V*A(45,45,8)/U*.5,4,61)+.4*f2)*.42);col=mel(col,corne*(.8+.4*f2)[:,None],ss(.35,.65,co_))
    hn=te*ss(-.0032,.0032,.266-13*y*y+.020*(f1-.5)-z)*np.maximum(ss(.944,.956,x),ss(.930,.940,x)*ss(.222,.214,z)*ss(.040,.034,np.abs(y)))*ss(.186,.190,z)*ss(.935,.945,x+.35*(z-.19))*(1-ss(.35,.65,iv))*(1-ss(.35,.65,gu));col=mel(col,corne*(.8+.4*f2)[:,None],hn);dep+=.0006*hn
    bx,bz=HX+(x-HX)*math.cos(AN)-(z-HZ)*math.sin(AN),HZ+(x-HX)*math.sin(AN)+(z-HZ)*math.cos(AN);hb=te*ss(.9400,.9445,bx+.25*(bz-.19))*ss(.176,.186,bz)*ss(.193,.189,z)*(1-ss(.35,.65,iv))*(1-ss(.35,.65,gu));col=mel(col,corne*(.8+.4*f2)[:,None],hb);dep+=.0008*hb;hn=np.maximum(hn,hb)      # bec du bas, lu gueule fermée
    ivo=mel(np.broadcast_to(A(.60,.49,.32),(len(V),3)),(.25,.16,.08),ss(.190,.216,z)*.85+.35*ss(.5,.7,fbm(V*A(90,90,12)/U*.3,3,71)));col=mel(col,ivo,ss(.35,.65,iv))
    lv=mel(np.broadcast_to(A(.34,.12,.10),(len(V),3)),(.11,.028,.026),ss(.90,.86,x));col=mel(col,lv*(.8+.4*f2)[:,None],ss(.35,.65,gu))
    col*=(1-.32*np.clip(-dep/.0022,0,1)*pe)[:,None]
    return col,dep,np.clip(.40*co+.6*mb+.30*te,0,1)*pe*(1-hn),np.clip(.5*te+.4*mb,0,1)
finit(s,'lystrosaurus',peau,.5,OUT,H>.0024,lambda c:c[:,0]>.835,tris=22000,rough=.66,relief=.0027,ombre=.30,iris=(.20,.095,.030),pupille=(1.25,1.25),teteuv=1.45)
