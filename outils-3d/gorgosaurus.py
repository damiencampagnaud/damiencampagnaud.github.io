# Gorgosaurus libratus, 8,5 m. Silhouette et posture : dessin de S. Weasel d'après le spécimen NMC 2120 (Commons, domaine public) ; squelettes AMNH 5428 et 5458 (Matthew et Brown 1923, domaine public) ; crâne : AMNH 5336 (photo P. Jordão, CC BY-SA 2.0) et moulage de Houston (photo Bramfab, CC BY-SA 4.0).
# Plus svelte que T. rex : crâne plus bas et plus étroit, petite corne pointue devant chaque oeil, oeil rond, longues pattes, très petits bras à deux doigts. Lèvres, peau sans plumes, couleurs et tissus mous : des choix.
import sys,os
OUTILS,OUT,H=sys.argv[-3],sys.argv[-2],float(sys.argv[-1]);sys.path[:0]=[os.path.dirname(os.path.abspath(__file__)),OUTILS]
from bipede import *
U=1.6;LO=Loupe((7.46,0,2.36),(7.62,0,2.44),1.9,7.05,7.42);s=Bete(-.05,9.50,.76,-.03,3.50,H,U);deux=(1,-1)
corps=[(.0,2.44,2.405,.016),(.35,2.53,2.43,.036),(.7,2.60,2.46,.054),(1.06,2.64,2.46,.072),(1.44,2.64,2.41,.092),(1.94,2.60,2.31,.118),(2.45,2.56,2.20,.146),(2.95,2.54,2.10,.176),(3.46,2.565,2.00,.210),(3.83,2.61,1.91,.238),(4.22,2.65,1.77,.282),(4.60,2.69,1.62,.332),(4.98,2.735,1.53,.382),(5.35,2.75,1.47,.425),(5.73,2.74,1.46,.455),(6.10,2.70,1.50,.450),(6.42,2.645,1.60,.395),(6.66,2.60,1.72,.315)]
cou=[(6.50,2.14,.50),(6.66,2.19,.44),(6.82,2.245,.390),(6.96,2.30,.360),(7.10,2.350,.340),(7.24,2.385,.325),(7.36,2.40,.302),(7.48,2.39,.262),(7.64,2.36,.21)]
s.chain([tb(x,t,b,w) for x,t,b,w in corps],k=.09,n=6);cou_vrai(s,LO,[(p[0],p[2],p[3]) for p in cat([(x,0,z,r) for x,z,r in cou],8)],6.44,8.20,7.70,.075,.76)
q=[]
for x,z,r in cou[1:-1]:p,e=LO.inv((x,0,z));q.append((p[0],0,p[2],r*e))
Q=axe([(x,0,(t+b)/2,(t-b)/2) for x,t,b,w in corps[:-1]]+q,8)
for y in deux:
    s.chain([(6.50,y*.12,2.33,.130),(5.95,y*.145,2.47,.135),(5.15,y*.15,2.55,.135),(4.30,y*.125,2.45,.120),(3.30,y*.095,2.34,.095),(2.20,y*.06,2.42,.060)],k=.10)              # muscles du dos et de la queue
    s.chain([(5.42,y*.24,2.25,.215),(5.03,y*.26,2.27,.240),(4.62,y*.20,2.23,.180)],k=.15);s.chain([(4.82,y*.21,1.95,.235),(4.10,y*.18,2.10,.190),(3.20,y*.125,2.21,.110)],k=.16)      # bassin, muscle de la queue
    s.chain([(6.05,y*.365,2.28,.090),(6.38,y*.345,2.02,.135),(6.55,y*.27,1.80,.135)],k=.12);s.ell((6.52,y*.15,1.72),(.20,.16,.14),k=.12)                                      # omoplate, poitrine
RJ=(.425,.395,.222,.205,.128,.108);DO=((-24,.40,.061,.120),(-1,.49,.066,.126),(23,.41,.058,.112))
JG=((5.02,.25,2.05),(5.68,.41,1.30),(5.03,.39,.63),(5.26,.38,.122));JD=((5.02,-.25,2.05),(5.26,-.41,1.09),(4.52,-.39,.60),(4.70,-.38,.122))      # patte gauche devant : c'est elle qu'on voit dans la vitrine
patte(s,*JG,RJ,.102,.08,DO,'_G',(.13,.030,.068));patte(s,*JD,RJ,.102,-.06,DO,'_D',(.13,.030,.068))
s.u=.75;RB=(.115,.092,.058,.055,.044,.038)
BG=((6.58,.29,1.80),(6.40,.375,1.54),(6.53,.365,1.385));BD=((6.58,-.29,1.80),(6.43,-.375,1.52),(6.58,-.365,1.39))
DM=((.020,.26,.150,.027,.080),(-.017,-.16,.178,.029,.084))                                             # deux doigts
s.membre(BG,RB);s.membre(BD,RB);main(s,BG[2],(.46,-.89),.088,.050,DM,'_G');main(s,BD[2],(.62,-.78),.088,.050,DM,'_D');s.u=U
# ---------- crâne : long, plus bas et plus étroit que chez T. rex
t=Tete(s,(7.62,0,2.44),.97*1.9,.29,.30,(.03,-.105))
X=(.0,.10,.20,.30,.42,.55,.68,.80,.88,.94,.985);TO=(.335,.360,.366,.352,.316,.284,.260,.234,.204,.165,.108);WI=(.190,.212,.208,.186,.152,.130,.116,.107,.097,.081,.055);LI=(-.070,-.048,-.022,-.004,-.004,-.018,-.025,-.017,-.006,.002,.008)
t.machoires(X,TO,WI,LI,[(-.02,-.080,-.232,.160),(.10,-.054,-.236,.188),(.22,-.036,-.220,.176),(.36,-.022,-.208,.146),(.52,-.034,-.192,.120),(.68,-.042,-.182,.107),(.82,-.034,-.172,.094),(.91,-.022,-.152,.074),(.950,-.024,-.122,.053)])
for y in deux:
    t.ch([(.04,y*.160,.12,.076),(.12,y*.176,.02,.076),(.25,y*.154,.005,.052)],k=.06);t.ch([(.05,y*.130,.262,.044),(.15,y*.146,.300,.040),(.25,y*.138,.312,.034)],k=.045)       # joue, arcade
    t.ch([(.310,y*.134,.322,.036),(.360,y*.132,.350,.034),(.396,y*.128,.384,.021),(.413,y*.126,.410,.008)],k=.026,n=6);t.ch([(.235,y*.156,.316,.030,.9),(.190,y*.168,.296,.030,.9),(.160,y*.176,.264,.022,.9)],k=.025)      # petite corne devant l'oeil, bosse derrière
    t.ch([(.46,y*.040,.300,.018),(.56,y*.036,.276,.017),(.66,y*.034,.258,.018),(.76,y*.032,.238,.016),(.84,y*.028,.212,.014)],k=.020)                                            # nez rugueux
    t.el((.500,y*.156,.150),(.130,.026,.070),k=.075,cut=True)                                                                                                                 # grande fenêtre devant l'oeil
    t.ch([(.872,y*.084,.136,.013),(.898,y*.075,.128,.020),(.922,y*.066,.112,.013)],k=.010,cut=True);t.el((.030,y*.208,.13),(.014,.016,.030),k=.018,cut=True)                   # narine, oreille
    t.ch([(x,y*t.lw(x)*.87,t.lz(x)+.0005,.0185) for x in(.28,.34,.40,.46,.52,.58)],k=.014,bas=True);t.ch([(x,y*t.lw(x)*.74,t.lz(x)-.030,.034) for x in(.16,.24,.32,.40,.48,.56)],k=.030,bas=True)                                                                          # lèvre du bas, remontée au coin de la gueule
t.nar=(.898,.064,.127,.027);t.ore=(.030,.200,.13,.022);t.oeil(.292,.176,.252,.0315)
t.dents([.972,.955,.936,.914],[],.038,.0140);t.dents(list(np.linspace(.885,.42,13)),[],.074,.0205);t.dents([],list(np.linspace(.915,.44,14)),.062,.0182)
s.chain([(*t.w(.30,0,-.130),.075*t.L,1.5),(*t.w(.08,0,-.11),.125*t.L,1.3),(*t.w(-.06,0,-.08),.150*t.L,1.05)],k=.08*t.L)                                                 # gorge
for n in(('bassin',(4.80,0,2.12),(5.45,0,2.10),'',.50),('torse',(5.45,0,2.10),(6.60,0,2.10),'bassin',.52),('queue1',(4.42,0,2.15),(3.46,0,2.26),'bassin',.34),('queue2',(3.46,0,2.26),(2.40,0,2.38),'queue1',.24),('queue3',(2.40,0,2.38),(1.27,0,2.53),'queue2',.17),('queue4',(1.27,0,2.53),(.02,0,2.42),'queue3',.11)):s.os(*n)
iv=lambda x,z:tuple(LO.inv((x,0,z))[0]);s.os('cou1',iv(6.72,2.21),iv(7.06,2.41),'torse',.33);s.os('cou2',iv(7.06,2.41),iv(7.42,2.46),'cou1',.31);s.os('tete',tuple(t.w(.06,0,.12)),tuple(t.w(.95,0,.09)),'cou2',.215)
s.os('machoire',tuple(t.w(.05,0,-.135)),tuple(t.w(.92,0,-.08,True)),'tete',.115);s.os('mandibule',tuple(t.w(.13,.155,-.105,True)),tuple(t.w(.85,.075,-.06,True)),'machoire',.130,True);s.os('joue',tuple(t.w(.11,.170,.055)),tuple(t.w(.92,.075,.06)),'tete',.120,True)
for g,(a,b,c,d) in(('_G',JG),('_D',JD)):s.os('cuisse'+g,a,b,'bassin',.38);s.os('jambe'+g,b,c,'cuisse'+g,.21);s.os('pied'+g,c,d,'jambe'+g,.13);s.os('orteils'+g,(d[0]+.04,d[1],.07),(d[0]+.46,d[1],.05),'pied'+g,.135)
for g,(a,b,c),f in(('_G',BG,(.46,-.89)),('_D',BD,(.62,-.78))):s.os('bras'+g,a,b,'torse',.105);s.os('avantbras'+g,b,c,'bras'+g,.066);s.os('main'+g,c,(c[0]+f[0]*.23,c[1],c[2]+f[1]*.23),'avantbras'+g,.072)
C=((.205,.180,.080),(.040,.042,.028),(.014,.014,.012),(.500,.260,.060),(.780,.660,.410));base=peau(s,t,Q,C,dict(c0=.79,c1=.54,ecaille=.0125,cou=.060,museau=.10,bande=.30,bfin=.95,plis=1.5,tpatte=0.))
def peau_(V,N,mat):
    c,dep,e,f=base(V,N,mat);lx,ly,lz=t.loc(V);pe=1-mat[:,0];f1=fbm(V*13,3,72);f2=fbm(V*32,3,73);haut=np.interp(lx,t.X,t.TO)
    cr=pe*ss(.40,.48,lx)*ss(.93,.84,lx)*ss(.060,.025,haut-lz)*(lz>.08);dep=dep+.011*(f2-.45)*cr-.005*pli((lx+.05*f1)/.052,.18)*cr*ss(.065,.04,np.abs(ly))      # dessus du nez rugueux
    c=mel(c,A(.300,.060,.030)*(.6+.8*f2)[:,None],cr*.55);k=np.hypot((lx-.385)*.8,lz-.365);c=mel(c,A(.520,.090,.034)*(.7+.6*f2)[:,None],pe*ss(.075,.030,k)*.90);k=np.hypot(lx-.195,(lz-.295)*.9);c=mel(c,A(.400,.080,.034),pe*ss(.070,.025,k)*.65)      # petite corne et bosse de l'oeil rouges
    pl=pe*ss(.36,.46,lx)*ss(.93,.85,lx)*ss(.02,.05,lz)*ss(.16,.10,lz);dep=dep-.0042*pli((lx+.35*lz+.05*f1)/.062,.12)*pl                                         # grandes plaques plates sur le museau
    return c,dep,e,f
finit(s,'gorgosaurus',peau_,4.2,OUT,H>.0145,lambda c:c[:,0]>7.32,tris=33000,rough=.70,relief=.0026,grain=(125.,220.),iris=(.62,.36,.05),pupille=(.95,.95),teteuv=2.0,cb=A(-.07,0,0),post=LO)
