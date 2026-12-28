# Australopithecus afarensis, « Lucy » (A.L. 288-1), 1,10 m. Os mesurés : fémur 28,1 cm, humérus 23,9 cm (Jungers 1982 ; Ruff et al. 2016, PLOS ONE) ; tibia et avant-bras incomplets : longueurs estimées. Bassin large et évasé, genoux rapprochés, gros orteil aligné.
# Crâne : reconstitutions « Australopithecus afarensis reconstruction » et « BH-021 » (Commons, CC BY-SA 3.0). Supposés : pelage, couleurs, peau, oreilles, nez et lèvres.
import sys,os
OUTILS,OUT,H=sys.argv[-3],sys.argv[-2],float(sys.argv[-1]);sys.path[:0]=[os.path.dirname(os.path.abspath(__file__)),OUTILS]
from primates import *
deux=(1,-1);s=Bete(-.24,.33,.28,-.01,1.13,H,.40)
# ---------- tronc droit, taille marquée, bassin large, cage thoracique en entonnoir
s.chain([(-.004,0,.535,.068,1.34),(-.010,0,.590,.080,1.42),(.010,0,.660,.074,1.32),(.020,0,.720,.088,1.30),(.010,0,.790,.088,1.34),(-.004,0,.850,.076,1.50),(-.010,0,.890,.054,1.75)],k=.03,n=7)
s.chain([(-.010,0,.890,.052,1.25),(.000,0,.930,.045,1.10),(.014,0,.965,.043,1.05),(.022,0,.995,.043,1.0)],k=.035,n=6)
for y in deux:
    s.ell((-.050,y*.052,.560),(.055,.060,.066),k=.035);s.ell((.002,y*.092,.640),(.046,.030,.036),k=.030)      # fesse, hanche évasée
    s.chain([(.050,y*.026,.862,.027),(.060,y*.066,.845,.033),(.036,y*.114,.860,.031)],k=.035);s.chain([(-.014,y*.032,.955,.026),(-.018,y*.075,.918,.031),(-.012,y*.128,.895,.034)],k=.035)
    s.chain([(-.058,y*.052,.870,.037),(-.064,y*.070,.805,.044),(-.046,y*.060,.725,.040),(-.044,y*.036,.640,.036)],k=.04);s.ell((-.008,y*.147,.870),(.046,.042,.050),k=.03)
s.ell((.034,0,.556),(.044,.046,.060),k=.035)
s.chain([(-.112,0,.87,.009),(-.106,0,.77,.011),(-.088,0,.67,.012),(-.096,0,.61,.008)],k=.035,cut=True)
# ---------- bras 23,9 et 21,5 cm ; jambes 28,1 et 24 cm ; un pas : jambe gauche et bras droit en avant, talon droit qui se lève
BR={1:((-.066,.190,.458),(-.10,.02,-1),(1,-.25,0)),-1:((.128,-.196,.484),(.32,-.03,-1),(1,.30,.25))};JA={1:(.112,.057,0),-1:(-.112,-.057,.34)};PO={}
for y in deux:
    a=(-.008,y*.150,.868);w,d,e=BR[y];c=ik(a,w,.239,.215,(-1,y*.24,0));membre(s,(a,c,w),(.041,.037,.030,.032,.027,.0185),.026);main_(s,w,d,e,(-.10,-y,0),.152,curl=.38,ep=1.0,pouce=(1.02,.55,.25));PO[y]=(a,c,w,A(*w)+un(d)*.14)
    a=(-.004,y*.064,.556);X_,Y_,l=JA[y];f=pied_h(s,X_,Y_,l);g=ik(a,f,.281,.240,(1,y*.07,0));membre(s,(a,g,tuple(f)),(.069,.061,.044,.044,.033,.0260),.030,1.1);PO[y]+=(a,g,tuple(f),X_,Y_)
t=tete_h(s,(.022,0,1.024),mus=.004,joue=.002)
# ---------- os (mêmes noms que l'ancien modèle pour le jeu)
for q in(('bassin',(-.004,0,.56),(.008,0,.67),'',.110),('torse',(.012,0,.69),(-.006,0,.875),'bassin',.115),('cou',(-.004,0,.915),(.018,0,.975),'torse',.055),('tete',(.018,0,.998),(.042,0,1.062),'cou',.080)):s.os(*q)
for y,c in((1,'_G'),(-1,'_D')):
    a,b,w,f,h,g,z,X_,Y_=PO[y];s.os('cuisse'+c,h,tuple(g),'bassin',.062);s.os('jambe'+c,tuple(g),z,'cuisse'+c,.042);s.os('pied'+c,(z[0]-.01,z[1],z[2]-.022),(X_+.12,Y_,.014),'jambe'+c,.034);s.os('bras'+c,a,tuple(b),'torse',.040);s.os('avantbras'+c,tuple(b),w,'bras'+c,.032);s.os('main'+c,tuple(A(*w)+(f-A(*w))*.05),tuple(f),'avantbras'+c,.034)
peau=pelage_h(s,t,((.095,.057,.035),(.340,.200,.112),(.032,.021,.015),(.150,.090,.062),(.265,.170,.122)),Z=1.1/1.2,xb=.116,amp=.0066,f=140,torse=.55)
finit(s,'lucy',peau,.01,OUT,H>.0026,lambda c:c[:,2]>.945,tris=28000,rough=.74,ombre=.20,relief=.0009,grain=(170.,330.),iris=(.105,.045,.016),pupille=(1.,1.),teteuv=2.0,uvang=1.20)
