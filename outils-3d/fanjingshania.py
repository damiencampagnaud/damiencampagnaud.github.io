# Fanjingshania renovata, 15 cm (« 10 à 15 cm », J. Long 2022). Connu en morceaux : plaques de l'épaule soudées à l'épine pectorale, épines à crêtes et nodules, petites épines sous la gorge (admédianes, prépectorales),
# plaques des ouïes, petites plaques de la tête et du tour de l'oeil, écailles (Andreev et al. 2022 et 2025, figures CC BY 4.0). Silhouette, ordre des épines et queue d'après le dessin de reconstitution de cet article (2025, fig. 1b)
# et d'après Climatius, son proche parent. Nombre d'épines du ventre, longueur des épines et couleurs supposés ; narines non dessinées ; aucune dent, on n'en connaît pas.
import sys,os
OUTILS,OUT,TX=sys.argv[-3],sys.argv[-2],int(sys.argv[-1]);sys.path[:0]=[os.path.dirname(os.path.abspath(__file__)),OUTILS]
from epineux import *
a=Animal('fanjingshania');OCRE,ROUILLE,BRUN,CREME=A(.42,.23,.070),A(.23,.095,.032),A(.075,.036,.020),A(.66,.57,.40)
XO=.255;ouies=lambda x:.0095*ss(XO-.003,XO+.003,x)*ss(.40,.30,x)
c=Corps([(.482,-.040),(.495,-.028),(.500,-.008),(.494,.020),(.473,.049),(.440,.072),(.400,.090),(.33,.110),(.25,.121),(.15,.124),(.05,.118),(-.05,.104),(-.15,.086),(-.25,.070),(-.33,.066),(-.40,.082),(-.46,.112),(-.5,.137)],
        [(.476,-.040),(.483,-.048),(.479,-.059),(.462,-.071),(.442,-.079),(.420,-.085),(.400,-.090),(.33,-.103),(.25,-.108),(.15,-.108),(.05,-.101),(-.05,-.084),(-.15,-.060),(-.25,-.028),(-.33,.004),(-.40,.048),(-.46,.097),(-.5,.133)],7,
        [(.400,-.040),(.33,-.025),(.25,-.010),(.12,.004),(-.05,.008),(-.2,.020),(-.33,.036),(-.40,.065),(-.46,.105),(-.5,.135)],[(.400,.080),(.33,.086),(.25,.088),(.15,.081),(.05,.069),(-.05,.054),(-.15,.039),(-.25,.025),(-.33,.016),(-.40,.0105),(-.46,.0055),(-.5,.0006)],ouies=ouies,arc=(XO,.035))
PB=A(.232,.082,-.066);w,wc=rig(a,c,[-.38,-.27,-.16,-.05,.07],.27,(tuple(PB*A(1,.8,1)),(.07,.185,-.135)))
barre=lambda P,h,N1,N2:ss(.05,.65,np.sin(P[:,0]*2*np.pi/.118+1.2+2.4*(fbm(P*A(9,14,14),3,9)-.5)*2)+.7*(N2-.5))*ss(.36,.24,P[:,0])*.85+ss(.60,.72,fbm(P*32,3,12))*ss(.22,.32,P[:,0])*.6
def plus(q,r,u,v,P,n,h,N2):                                                  # lames des ouïes en éventail sous la joue, bord du volet, plaques d'os de l'épaule
    x,y,z=P.T;x0=c.x0(u);b=(z+.115+.45*(.40-x)*(x<.40)*.35)/.0135;f=b%1;zo=ss(.396,.345,x)*ss(XO+.002,XO+.008,x0)*ss(.015,-.005,z)*(u>c.ub)*ss(.35,.6,np.abs(n[:,1]));r=r+zo*(.0020*(1-f)-r);q=mel(q,CREME*.75,zo*.30*(1-f));q=mel(q,BRUN*.6,zo*ss(.20,.04,np.minimum(f,1-f))*.75);q=mel(q,NUIT,ss(.004,.001,np.abs(x0-XO+.002))*ss(.2,.5,np.abs(n[:,1]))*.8)
    d=np.linalg.norm((P-PB*np.array([1,0,1])-np.stack([0*x,np.sign(y)*PB[1],0*x],1))/A(.062,.075,.030),axis=1)+.35*(N2-.5);g=ss(1.05,.85,d)*(u>c.ub);t,_=centres(P*230,8,.85);q=mel(q,CREME*.72,g*.75);q=mel(q,BRUN,g*ss(.25,.5,t)*.45);r=r*(1-g)+g*.0016*ss(.48,.15,t);return q,r
a.piece(c,c.us(np.r_[XO-.008,XO-.0035,XO-.001,XO+.001,XO+.0035,XO+.008]),VS,wc,p_corps(c,ROUILLE*.95,OCRE,CREME,BRUN*.75,barre,plus=plus),dens=1.,ombre=bouche(c))
E1=p_epine(IVOIRE,ROUILLE);V1=p_voile(OCRE*.85,CREME*.8,BRUN)
def nageoire(base,pointe,arriere,creux,r,os_,bombe=(0,0,0),cote=(0,1,0),sym=False,ep=.0042,large=(1,0,0),dv=1.):  # une épine et sa membrane ; l'épine dépasse la membrane
    C=courbe(base,pointe,bombe);a.piece(epine(C,r,.66,large),18,18,os_,E1,sym=sym,dens=1.7);n=len(C);i=[A(*q) for q in C[:n-1]];bp=i[-1]*.45+i[-2]*.55;a.piece(voile([*i[:-1],bp],courbe(arriere,bp-(A(*base)-A(*arriere))*.05,creux,5),ep,cote),16,12,os_,V1,sym=sym,dens=1.1*dv)
nageoire((.112,0,.098),(-.030,0,.243),(-.040,0,.090),(.018,0,-.006),.0125,fixe(w,.06),(.010,0,.014));nageoire((-.118,0,.075),(-.262,0,.205),(-.262,0,.058),(.018,0,-.004),.0115,fixe(w,-.17),(.010,0,.013))
nageoire((-.150,0,-.045),(-.268,0,-.135),(-.268,0,-.012),(.016,0,.004),.0095,fixe(w,-.20),(.008,0,-.010));nageoire((-.030,.020,-.064),(-.128,.056,-.138),(-.128,.016,-.050),(.012,0,.004),.0085,fixe(w,-.07),(.006,.002,-.008),(0,1,.4),sym=True)
for x in(.150,.100,.050,.005):nageoire((x+.006,.036-.02*(.15-x),float(c.bas(x))+.024),(x-.052,.072-.02*(.15-x),float(c.bas(x))-.026),(x-.040,.032-.02*(.15-x),float(c.bas(x-.04))+.018),(.004,0,0),.0074,fixe(w,x-.02),(.004,.002,-.004),(0,1,.5),sym=True,ep=.003,dv=.9)
nageoire((.262,.052,-.060),(.028,.205,-.142),(.112,.066,-.074),(-.004,.010,.004),.0170,'nageoire_G',(.004,.030,-.004),(0,.35,1),sym=True,ep=.0048,large=(1,-.5,0),dv=1.2)
for x,y,l,r in((.300,.030,.020,.0085),(.272,.050,.026,.0100),(.238,.026,.026,.0120),(.205,.030,.022,.0100)):z=float(c.bas(x))+.024;a.piece(epine(courbe((x+.004,y*.9,z),(x-l*.85,y+.008,z-.024-l),(.003,0,-.002)),r,.80),10,14,fixe(w,x),E1,sym=True,dens=1.6)
a.piece(voile([(-.262,0,-.012),(-.318,0,-.036),(-.372,0,-.066),(-.412,0,-.088)],[(-.488,0,.122),(-.446,0,.058),(-.424,0,-.010),(-.418,0,-.086)],.0045),18,18,lambda u,P:w(P[:,0]),p_voile(OCRE*.85,CREME*.8,BRUN,rangs=40),dens=1.1)
oeil(a,c,.432,.026,.0165,A(.52,.25,.040),OCRE*.62+CREME*.10,anneau=1.50,plaques=5)
fabrique(a,OUT,TX,rough=.42,tn=1024 if TX>1024 else None,ech=15)
