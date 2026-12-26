# Eryops megacephalus, 2 m. Crâne : Commons « Eryops megacephalus Tubingen » et squelette monté du jeu. Quatre doigts devant (squelette monté), cinq derrière, sans griffes.
# Peau : bosses ovales de la « momie » décrite par Romer et Witter en 1941 ; leur taille exacte est un choix.
import sys,os
OUTILS,OUT,H=sys.argv[-3],sys.argv[-2],float(sys.argv[-1]);sys.path[:0]=[os.path.dirname(os.path.abspath(__file__)),OUTILS]
from detail_commun import *
U=.6;s=Bete(-.04,2.06,.565,-.02,.66,H,U);deux=(1,-1)
HX,HZ,AN=1.43,.375,.3                                            # charnière ; la gueule est sculptée ouverte de 0,3 rad, l'animation la referme
def ro(x,z,a=-AN):return HX+(x-HX)*math.cos(a)-(z-HZ)*math.sin(a),HZ+(x-HX)*math.sin(a)+(z-HZ)*math.cos(a)
Yq=lambda x:float(.10*(1-ss(0,.62,x))*math.sin((.62-min(float(x),.62))*4.4))
corps=[(.0,.40,.384,.008),(.06,.418,.366,.022),(.16,.445,.338,.045),(.3,.475,.305,.074),(.44,.502,.272,.108),(.56,.525,.236,.146),(.68,.548,.196,.186),(.82,.572,.158,.222),(.96,.587,.138,.242),(1.1,.586,.145,.238),(1.22,.576,.17,.212),(1.33,.566,.215,.188),(1.43,.556,.265,.172)]
s.chain([tb(x,t,b,w,Yq(x)) for x,t,b,w in corps],k=.04,n=6)
for i in range(23):x=1.40-i*.0385;zz=np.interp(x,[q[0] for q in corps],[q[1] for q in corps]);s.ell((x,Yq(x),zz-.004),(.013,.011,.013),k=.014)      # vertèbres sous la peau
for y in deux:
    s.chain([(1.36,y*.06,.535,.05),(1.1,y*.07,.55,.05),(.8,y*.065,.53,.048),(.5,y*.045+Yq(.5),.475,.036)],k=.05)                     # muscles du dos
    s.ell((1.27,y*.165,.42),(.085,.05,.12),k=.05);s.ell((1.3,y*.09,.25),(.1,.08,.07),k=.05);s.ell((.62,y*.12,.42),(.1,.07,.1),k=.05)      # épaule, poitrine, bassin
    s.chain([(1.22,y*.215,.27,.022),(1.05,y*.232,.235,.026),(.86,y*.218,.24,.024),(.7,y*.18,.275,.018)],k=.045)                        # pli de peau du flanc
AVG,AVD=((1.29,.165,.35),(1.225,.345,.255),(1.36,.385,.072)),((1.27,-.165,.35),(1.13,-.335,.265),(1.175,-.395,.075))
ARG,ARD=((.62,.12,.35),(.685,.33,.262),(.505,.385,.074)),((.62,-.12,.35),(.765,-.31,.268),(.70,-.395,.074))
RA,RP=(.10,.083,.063,.062,.05,.045),(.112,.09,.066,.064,.05,.046)
for P,R in((AVG,RA),(AVD,RA),(ARG,RP),(ARD,RP)):s.membre(P,R)
F4,A4,F5,A5=(.72,.95,1.,.78),(-34,-9,16,44),(.55,.78,.95,1.,.74),(-38,-16,4,24,48)
for c,cap,L,a,l in((AVG[2],.16,F4,A4,.108),(AVD[2],-.34,F4,A4,.108),(ARG[2],.30,F5,A5,.118),(ARD[2],-.16,F5,A5,.118)):s.pied(c,l*1.22,cap,.056,L,a,.0172,U)
# ---------- crâne : large, plat, arrondi devant, yeux relevés
CX=(1.40,1.44,1.52,1.60,1.69,1.755,1.823,1.89,1.94,1.95,1.956);CW=(.198,.205,.201,.192,.178,.163,.142,.113,.086,.074,.064)
CT=np.interp(CX,(1.38,1.5,1.6,1.7,1.8,1.9,1.96,2.0),(.552,.556,.545,.522,.50,.476,.455,.43));lw=lambda x:np.interp(x,CX,CW)
s.chain([tb(x,t,.392,w*.97) for x,t,w in zip(CX[:-1],CT,CW)],k=.03,n=5)
s.chain([(1.925,-.072,.425,.027),(1.952,-.038,.424,.027),(1.960,0,.424,.027),(1.952,.038,.424,.027),(1.925,.072,.425,.027)],k=.028,n=5)     # bout du museau, large et rond
for y in deux:
    s.chain([(x,y*w*.93,.412,.021) for x,w in zip(CX,CW)],k=.022,n=5);s.chain([(x,y*w*.90,.398,.012) for x,w in zip(CX[1:],CW[1:])],k=.01,n=5)      # bord du crâne et lèvre
    s.chain([(1.46,y*.15,.50,.045),(1.55,y*.14,.505,.036),(1.66,y*.13,.488,.026)],k=.04)                                             # joue
    s.chain([(1.59,y*.087,.529,.028),(1.655,y*.091,.539,.032),(1.72,y*.085,.519,.026)],k=.03)                                       # orbite relevée
    s.chain([(1.71,y*.062,.512,.016),(1.80,y*.052,.490,.015),(1.89,y*.04,.466,.013)],k=.035)                                           # crête du museau
    s.ell((1.658,y*.126,.551),(.027,.026,.023),k=.008,cut=True)
    s.chain([(1.630,y*.106,.552,.006),(1.645,y*.115,.567,.0065),(1.665,y*.115,.567,.0065),(1.686,y*.104,.549,.006)],k=.006,n=5);s.chain([(1.630,y*.112,.546,.006),(1.645,y*.123,.537,.0065),(1.667,y*.122,.535,.0065),(1.686,y*.108,.542,.006)],k=.006,n=5)       # paupières
    s.ell((1.918,y*.055,.473),(.017,.015,.011),k=.012);s.ell((1.924,y*.060,.482),(.0085,.008,.010),k=.005,cut=True)                      # narine
    s.ell((1.478,y*.2005,.505),(.028,.0135,.028),k=.018,cut=True)                                                                         # creux du tympan
    s.yeux.append((A(1.658,y*.1025,.550),.0205,A(.10,y*1.,.32)))
s.chain([(1.40,0,.385,.02,8.),(1.55,0,.391,.012,13.5),(1.7,0,.391,.012,11.5),(1.82,0,.391,.012,8.),(1.92,0,.391,.012,4.5)],GUEULE,.008)
# mâchoire du bas
JX=(1.36,1.45,1.55,1.65,1.75,1.84,1.90,1.94,1.962);JB=(.235,.228,.252,.274,.293,.310,.322,.330,.336);R_=lambda x,z:ro(x,z)
s.chain([(ro(1.945,.357)[0],-.05,ro(1.945,.357)[1],.017),(ro(1.962,.357)[0],0,ro(1.962,.357)[1],.017),(ro(1.945,.357)[0],.05,ro(1.945,.357)[1],.017)],k=.014,n=5)     # menton
P=[]
for x,b in zip(JX[:-1],JB):q=ro(x,(.374+b)/2);P.append((q[0],0,q[1],(.374-b)/2,lw(x+.012)*.95/((.374-b)/2)))
s.chain(P,k=.03,n=5)
for y in deux:
    s.chain([(ro(x,.36)[0],y*lw(x+.014)*.91,ro(x,.36)[1],.0155) for x in(*JX[1:7],1.932)],k=.014,n=5)
    s.chain([(1.40,y*.16,.40,.06),(1.45,y*.172,.355,.05),(1.5,y*.165,.33,.036)],k=.04)                                                  # muscles de la mâchoire
q=[ro(x,.372) for x in(1.5,1.62,1.74,1.84,1.91)];s.chain([(a,0,b,.007,w) for (a,b),w in zip(q,(23.,21.,18.,13.,7.))],GUEULE,.008)
q=[ro(x,.378) for x in(1.5,1.62,1.74,1.82)];s.chain([(a,0,b,r,3.) for (a,b),r in zip(q,(.03,.028,.022,.012))],GUEULE,.016)               # langue large et plate
s.chain([(1.38,0,.36,.04,3.2),(1.48,0,.366,.03,4.6)],GUEULE,.02)
# dents coniques, nombreuses, avec de grands crocs
R0=np.random.default_rng(5)
for y in deux:
    for i,x in enumerate(np.linspace(1.50,1.946,27)):
        l=(.019+.008*R0.random())*(1.75 if i in(20,24) else 1)*(.8+.35*(i/27));s.dents.append(('tete',A(x,y*lw(x)*.865,.394),A(-.05,-y*.12,-1),l,.0046 if i not in(20,24) else .0062))
    for i,x in enumerate(np.linspace(1.52,1.945,25)):
        l=(.016+.007*R0.random())*(1.6 if i in(21,) else 1);a=ro(x,.366);n=ro(x,1.366);s.dents.append(('machoire',A(a[0],y*lw(x+.014)*.80,a[1]),A(n[0]-a[0]-.08,-y*.05,n[1]-a[1]),l,.0044))
# ---------- os : mêmes noms que l'ancien modèle
q=lambda x,z:(x,Yq(x),z)
for n in(('bassin',(.55,0,.38),(.95,0,.37),'',.25),('torse',(.95,0,.37),(1.32,0,.38),'bassin',.25),('tete',(1.42,0,.46),(1.95,0,.43),'torse',.12),('machoire',(HX,0,.34),(ro(1.94,.36)[0],0,ro(1.94,.36)[1]),'tete',.085),('queue1',q(.5,.385),q(.3,.39),'bassin',.13),('queue2',q(.3,.39),q(.14,.39),'queue1',.09),('queue3',q(.14,.39),q(.015,.392),'queue2',.07)):s.os(*n)
s.os('mandibule',(1.44,.15,.33),(ro(1.93,.35)[0],.055,ro(1.93,.35)[1]),'machoire',.085,True);s.os('joue',(1.42,.16,.47),(1.93,.06,.43),'tete',.085,True)
for g,P,noms,pa in(('_G',AVG,('bras','avantbras','main'),'torse'),('_D',AVD,('bras','avantbras','main'),'torse'),('_G',ARG,('cuisse','jambe','pied'),'bassin'),('_D',ARD,('cuisse','jambe','pied'),'bassin')):
    a,b,c=P;s.os(noms[0]+g,a,b,pa,.09);s.os(noms[1]+g,b,(c[0],c[1],.06),noms[0]+g,.075);s.os(noms[2]+g,(c[0]+.015,c[1],.035),(c[0]+.12,c[1],.018),noms[1]+g,.07)
def peau(V,N,mat):
    x,y,z=V.T;gu=mat[:,0];D,K,JO,JU,AT=reperes(s,V);haut=np.interp(x,[q[0] for q in corps],[q[1] for q in corps]);bas=np.interp(x,[q[0] for q in corps],[q[2] for q in corps]);h=np.clip((z-bas)/(haut-bas),0,1.2);n=lambda f,o=3,g=1:fbm(V*f/U,o,g)
    fv,f1,f2=n(2.2,3,3),n(6,4,1),n(17,3,5);pat,pat2=ss(.42,.6,n(7,2,21)),ss(.4,.62,n(10,2,33))
    K=np.where((z<.066)&(np.abs(y)>.3),np.maximum(K,2.3),K);mb=np.where((z<.066)&(np.abs(y)>.3),1,ss(1.75,1.15,D)*ss(.12,.4,np.where(K<1,K,1)));te=ss(1.42,1.47,x);co=(1-mb)*(1-te)*(1-gu);crane=te*ss(.40,.425,z+.0*x)*ss(-.25,.2,N[:,2]+.25)
    dep=np.zeros(len(V),np.float32)
    dep-=.0052*pli((x+.45*np.abs(y)+.03*f1)/.034)*ss(1.22,1.31,x)*ss(1.53,1.42,x)*(.4+.6*pat)*ss(.98,.8,h)*(1-gu)                 # cou et gorge
    dep-=.0048*pli((AT+.03*f1)/.026)*ss(.08,.11,AT)*ss(.22,.15,AT)*(.3+.7*pat)*ss(.95,.7,h)*(1-te)                             # aisselles
    dep-=.0042*pli((JU+.008*f2)/.0165)*ss(1.6,.7,JO)*mb*(.4+.6*pat2)                                                         # articulations
    dep-=.0036*pli((z+.16*x+.05*f1)/.042,.2)*ss(.72,.85,x)*ss(1.25,1.15,x)*ss(.62,.4,h)*ss(.03,.15,h)*pat*co                    # plis couchés du flanc
    dep-=.0030*pli((x+.02*f1)/.030)*ss(.6,.45,x)*ss(.02,.12,x)*co*(.4+.6*pat);dep+=.007*(f1-.47)*(1-gu)*(1-.6*te)*(1-.5*mb)
    # bosses ovales, allongées dans le sens du corps, plus grosses sur le dos
    d1,t1=centres(V/A(.030,.021,.021),3,.75);d2,t2=centres(V/A(.0145,.0105,.0105),9,.8);dos=ss(.25,.7,h)*co
    b1=ss(.46,.12,d1)*(t1>.42)*(.45+.9*t1);b2=ss(.46,.14,d2)*(.4+.7*t2);dep+=(b1*.0052*(dos*.95+.12*mb*ss(2,1.2,K))+b2*.0019*(co*.9+mb*.8+te*.12))*(1-gu)
    # crâne : os sculpté de creux et d'arêtes juste sous une peau fine
    c1,_=centres(V/.0155,17,.9);creux=ss(.42,.1,c1);dep-=.0030*creux*crane
    OCRE,OMBRE,TACHE,CLAIR=A(.150,.135,.058),A(.060,.060,.032),A(.018,.019,.013),A(.46,.37,.17)
    col=np.broadcast_to(OCRE,(len(V),3)).copy();col=mel(col,OMBRE,ss(.4,1.,h+.4*(fv-.5))*.75);col=mel(col,CLAIR,np.maximum(ss(.38,.05,h+.3*(f1-.5)),0)*.92*(1-mb*.8)*(1-te))
    t_=ss(.545,.60,n(4.2,3,41))*ss(.18,.45,h);t2_=ss(.60,.64,n(9,3,43));col=mel(col,TACHE,np.maximum(t_,t2_*.8)*.80*(1-te*.6))
    gr=ss(.46,.62,fv)*co*ss(.75,.5,h)*ss(.22,.36,h);col=mel(col,A(.30,.155,.05),gr*.45)
    col=mel(col,CLAIR,te*ss(.425,.385,z)*ss(1.44,1.52,x)*.75*(1-gu));col=mel(col,OMBRE,te*ss(.47,.53,z)*.5)
    col=mel(col,TACHE,te*ss(.075,.02,np.abs(z-(.470+.12*(x-1.66))))*ss(1.76,1.66,x)*ss(.105,.13,np.abs(y))*.6)                         # bande sombre derrière l'oeil
    col=mel(col,OMBRE,mb*ss(1.2,2.2,K)*.6);col=mel(col,TACHE,mb*ss(.55,.61,n(8,3,51))*.65)
    col*=(.68+.64*f2)[:,None];col=mel(col,CLAIR,b1*dos*.17);col=mel(col,OCRE*1.5,b2*.18*(1-gu));col*=(1-.38*creux*crane)[:,None]
    col=mel(col,A(.05,.036,.022),te*np.exp(-(np.hypot(np.hypot((x-1.478),(z-.505)),(np.abs(y)-.165)*.6)/.024)**2)*.45)                   # tympan
    nar=np.exp(-(np.linalg.norm(np.stack([x-1.924,np.abs(y)-.060,z-.478],1),axis=1)/.0085)**4);col=mel(col,(.012,.01,.008),nar)
    lv=mel(np.broadcast_to(A(.40,.13,.10),(len(V),3)),(.13,.03,.028),ss(1.75,1.45,x));col=mel(col,lv*(.8+.4*f2)[:,None],gu);col*=(1-.3*np.clip(-dep/.004,0,1)*(1-te))[:,None]
    return col,dep,np.clip(.5*co+.7*mb+.25*te,0,1)*(1-gu),np.clip(te+.4*mb,0,1)
finit(s,'eryops',peau,1.,OUT,H>.0045,lambda c:c[:,0]>1.45,tris=22000,rough=.58,relief=.0022,ombre=.32,iris=(.42,.24,.04),pupille=(1.25,.85),teteuv=1.5,cb=A(-.12,0,0))
