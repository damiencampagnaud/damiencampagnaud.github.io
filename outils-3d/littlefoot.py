# Australopithecus, « Little Foot » (StW 573), environ 1,28 m. Os mesurés (Heaton et al. 2019, prépublication bioRxiv 497636) : fémur 33,5 cm, humérus 29,0 cm, radius ≈ 23,5 cm ; tibia 28,5 cm d'après l'indice publié (85,1).
# Crâne : photos de l'université du Witwatersrand (Commons, CC BY 4.0 et CC BY-SA 3.0) : bourrelet épais, pommettes larges et avancées, mâchoire haute. Gros orteil un peu écarté : discuté. Supposés : pelage, couleurs, peau, oreilles, nez et lèvres.
import sys,os
OUTILS,OUT,H=sys.argv[-3],sys.argv[-2],float(sys.argv[-1]);sys.path[:0]=[os.path.dirname(os.path.abspath(__file__)),OUTILS]
from primates import *
deux=(1,-1);s=Bete(-.30,.40,.32,-.01,1.32,H,.40);F=1.14
m=lambda x,y,z,*r:(x*F,y*F,.659+(z-.556)*F,*[q*F for q in r[:1]],*r[1:])                     # tronc dessiné à la taille de Lucy, agrandi au-dessus des hanches
ch=lambda P,**a:s.chain([m(*p) for p in P],**a);el=lambda c,r,**a:s.ell(m(*c),tuple(q*F for q in r),**a)
# ---------- tronc droit, bassin large, cage thoracique en entonnoir
ch([(-.004,0,.535,.070,1.36),(-.010,0,.590,.082,1.42),(.012,0,.660,.079,1.32),(.022,0,.720,.092,1.30),(.010,0,.790,.090,1.34),(-.004,0,.850,.078,1.50),(-.010,0,.890,.056,1.75)],k=.034,n=7)
ch([(-.010,0,.890,.054,1.25),(.000,0,.930,.048,1.10),(.014,0,.965,.046,1.05),(.022,0,.995,.045,1.0)],k=.04,n=6)
for y in deux:
    el((-.050,y*.052,.560),(.055,.060,.066),k=.04);el((.002,y*.092,.640),(.046,.030,.036),k=.034)
    ch([(.050,y*.026,.862,.028),(.060,y*.066,.845,.035),(.036,y*.114,.860,.033)],k=.04);ch([(-.014,y*.032,.955,.028),(-.018,y*.075,.918,.034),(-.012,y*.128,.895,.036)],k=.04)
    ch([(-.058,y*.052,.870,.038),(-.064,y*.070,.805,.046),(-.046,y*.060,.725,.041),(-.044,y*.036,.640,.036)],k=.045);el((-.008,y*.147,.870),(.047,.043,.052),k=.034)
el((.034,0,.556),(.044,.046,.060),k=.04)
ch([(-.112,0,.87,.009),(-.106,0,.77,.011),(-.088,0,.67,.012),(-.096,0,.61,.008)],k=.04,cut=True)
# ---------- un pas : jambe droite et bras gauche en avant, talon gauche qui se lève
BR={1:((.185,.226,.590),(.34,.02,-1),(1,-.30,.25)),-1:((-.125,-.226,.545),(-.12,-.03,-1),(1,.25,0))};JA={-1:(.118,-.066,0),1:(-.135,.066,.34)};PO={}
for y in deux:
    a=(-.009,y*.171,1.013);w,d,e=BR[y];c=ik(a,w,.290,.240,(-1,y*.24,0));membre(s,(a,c,w),(.047,.042,.034,.037,.031,.0212),.030);main_(s,w,d,e,(-.10,-y,0),.170,curl=.40,ep=1.02,pouce=(1.02,.55,.25));PO[y]=(a,c,w,A(*w)+un(d)*.155)
    a=(-.005,y*.073,.659);X_,Y_,l=JA[y];f=pied_h(s,X_,Y_,l,.24);g=ik(a,f,.335,.285,(1,y*.07,0));membre(s,(a,g,tuple(f)),(.079,.070,.050,.050,.037,.0285),.034,1.1);PO[y]+=(a,g,tuple(f),X_,Y_)
t=tete_h(s,(.026,0,1.194),mus=.003,joue=.0065,L=1.08,men=.007)
# ---------- os (mêmes noms que l'ancien modèle pour le jeu)
for n,a,b,q,r in(('bassin',(-.004,0,.56),(.008,0,.67),'',.110),('torse',(.012,0,.69),(-.006,0,.875),'bassin',.115),('cou',(-.004,0,.915),(.018,0,.975),'torse',.055),('tete',(.018,0,.998),(.042,0,1.062),'cou',.080)):s.os(n,m(*a),m(*b),q,r*F)
for y,c in((1,'_G'),(-1,'_D')):
    a,b,w,f,h,g,z,X_,Y_=PO[y];s.os('cuisse'+c,h,tuple(g),'bassin',.071);s.os('jambe'+c,tuple(g),z,'cuisse'+c,.048);s.os('pied'+c,(z[0]-.01,z[1],z[2]-.022),(X_+.12,Y_,.014),'jambe'+c,.036);s.os('bras'+c,a,tuple(b),'torse',.046);s.os('avantbras'+c,tuple(b),w,'bras'+c,.036);s.os('main'+c,tuple(A(*w)+(f-A(*w))*.05),tuple(f),'avantbras'+c,.038)
peau=pelage_h(s,t,((.110,.050,.025),(.400,.185,.080),(.036,.018,.011),(.150,.092,.066),(.265,.172,.126)),Z=1.28/1.2,xb=.140,amp=.0072,f=125,torse=.50)
finit(s,'littlefoot',peau,.01,OUT,H>.0028,lambda c:c[:,2]>1.10,tris=28000,rough=.74,ombre=.20,relief=.0009,grain=(160.,310.),iris=(.105,.045,.016),pupille=(1.,1.),teteuv=2.0,uvang=1.20)
