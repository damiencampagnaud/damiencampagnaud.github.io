# Qianodus duplicis, 12,6 cm (« 10 à 15 cm », J. Long 2022). SEULES LES SPIRALES DE DENTS SONT CONNUES : 2,5 mm au plus, deux rangées de dents décalées qui grandissent vers l'intérieur de la bouche, jusqu'à 8 par rangée,
# placées en travers de la mâchoire, sur les cotés, les plus grandes à l'avant (Andreev et al. 2022, manuscrit en accès libre de l'université de Birmingham). Ici, à leur vraie taille, 5 dents par rangée.
# TOUT LE CORPS EST SUPPOSÉ : poisson élancé à épines, d'après les « acanthodiens » et la reconstitution d'Apokryltaros montrée sur la fiche. Couleurs supposées, narines non dessinées.
import sys,os
OUTILS,OUT,TX=sys.argv[-3],sys.argv[-2],int(sys.argv[-1]);sys.path[:0]=[os.path.dirname(os.path.abspath(__file__)),OUTILS]
from epineux import *
a=Animal('qianodus');ACIER,BLEU,ARGENT,SOMBRE=A(.045,.105,.165),A(.165,.265,.315),A(.66,.69,.66),A(.016,.034,.060)
OU=[.292,.276,.260,.244,.228];ouies=lambda x:sum(.0050*ss(q-.0010,q+.0010,x)*ss(q+.0155,q+.003,x) for q in OU)
c=Corps([(.470,-.030),(.489,-.019),(.500,.001),(.493,.021),(.466,.042),(.426,.058),(.385,.068),(.30,.080),(.2,.086),(.1,.084),(0,.077),(-.1,.067),(-.2,.055),(-.3,.048),(-.38,.057),(-.45,.083),(-.5,.109)],
        [(.456,-.030),(.465,-.036),(.462,-.045),(.447,-.053),(.427,-.060),(.406,-.065),(.385,-.068),(.30,-.077),(.2,-.080),(.1,-.077),(0,-.068),(-.1,-.054),(-.2,-.034),(-.3,-.007),(-.38,.026),(-.45,.068),(-.5,.105)],7,
        [(.385,-.030),(.32,-.016),(.24,-.004),(.1,.004),(-.05,.008),(-.2,.013),(-.3,.021),(-.38,.042),(-.45,.076),(-.5,.107)],[(.385,.060),(.32,.065),(.24,.067),(.14,.063),(.04,.055),(-.06,.045),(-.16,.034),(-.26,.023),(-.34,.015),(-.41,.009),(-.46,.005),(-.5,.0006)],cav=.026,ouies=ouies,arc=(.26,.010))
w,wc=rig(a,c,[-.39,-.28,-.17,-.06,.06],.30,((.215,.045,-.045),(.05,.150,-.135)))
def motif(P,h,N1,N2):                                                        # marbrures serrées sur le dos, une bande sombre dans l'axe
    x=P[:,0];q=np.sin(x*2*np.pi/.062+4.5*(fbm(P*A(13,24,24),3,9)-.5)*2);return ss(.0,.8,q+.6*(N2-.5))*.70*ss(.44,.34,x)+ss(.58,.70,fbm(P*38,3,12))*.35
def plus(q,r,u,v,P,n,h,N2):
    x0=c.x0(u);z=P[:,2];co=ss(.55,.85,np.abs(n[:,1]))
    for g in OU:
        k=ss(.0040,.0012,np.abs(x0-g+.0012))*co;q=mel(q,NUIT,k*.92);r=r-.0008*k
    q=mel(q,BLEU*1.9,ss(.012,.004,np.abs(z-c.mil(P[:,0])-.020-.004*np.sin(P[:,0]*40)))*(u>c.ub)*ss(.20,.10,P[:,0])*.55*(np.abs(n[:,1])>.3));return q,r
a.piece(c,c.us(np.concatenate([[g-.003,g-.0010,g+.0010,g+.0035,g+.009] for g in OU])),VS,wc,p_corps(c,ACIER,BLEU,ARGENT,SOMBRE,motif,pas=.0070,N=70,tess=78.,plus=plus),dens=1.,ombre=bouche(c))
E1=p_epine(IVOIRE*A(1,1.05,1.15),ACIER*1.5,n=11,noeuds=0.,rel=.0011);V1=p_voile(BLEU*.80,ARGENT*.65,SOMBRE,rangs=30)
def nageoire(base,pointe,arriere,creux,r,os_,bombe=(0,0,0),cote=(0,1,0),sym=False,ep=.0036,large=(1,0,0)):
    C=courbe(base,pointe,bombe);a.piece(epine(C,r,.66,large),18,16,os_,E1,sym=sym,dens=1.6);i=[A(*q) for q in C[:-1]];bp=i[-1]*.45+i[-2]*.55;a.piece(voile([*i[:-1],bp],courbe(arriere,bp-(A(*base)-A(*arriere))*.05,creux,5),ep,cote),16,12,os_,V1,sym=sym,dens=1.1)
nageoire((.128,0,.068),(-.030,0,.198),(-.022,0,.062),(.020,0,-.008),.0085,fixe(w,.06),(.012,0,.014));nageoire((-.100,0,.052),(-.262,0,.182),(-.250,0,.034),(.020,0,-.006),.0085,fixe(w,-.16),(.012,0,.014))
nageoire((-.160,0,-.032),(-.278,0,-.128),(-.268,0,-.002),(.018,0,.006),.0072,fixe(w,-.20),(.008,0,-.010));nageoire((-.010,.018,-.052),(-.108,.050,-.122),(-.098,.014,-.038),(.014,0,.004),.0068,fixe(w,-.05),(.006,.002,-.008),(0,1,.4),sym=True)
nageoire((.232,.038,-.044),(.020,.172,-.142),(.108,.040,-.050),(-.002,.012,.004),.0115,'nageoire_G',(.006,.022,-.002),(0,.35,1),sym=True,ep=.0042,large=(1,-.5,0))
a.piece(voile([(-.255,0,-.012),(-.312,0,-.030),(-.366,0,-.060),(-.402,0,-.092)],[(-.490,0,.096),(-.446,0,.040),(-.418,0,-.030),(-.407,0,-.090)],.0038),18,18,lambda u,P:w(P[:,0]),p_voile(BLEU*.80,ARGENT*.65,SOMBRE,rangs=40),dens=1.1)
oeil(a,c,.418,.018,.0150,A(.62,.40,.12),ARGENT*.45,anneau=1.42)
# ---- spirales de dents, à leur vraie taille, le long des deux mâchoires
D=[]
def p_dent(u,v,P,n):N=fbm(P*500,2,3);return mel(np.broadcast_to(A(.80,.70,.50),(len(u),3)),A(.92,.89,.80),ss(.2,.8,u))*(.8+.4*N)[:,None],0*u
def dent(st,os_,nu,nv,sym=True):D.append(a.piece(Tube(st),nu,nv,os_,p_dent,sym=sym,dens=2.5,ile=D[0] if D else None,ombre=lambda u:.25+0*u))
for g,os_,F in((1,'tete',c.F[0]),(-1,'machoire',c.F[1])):
    for j,t in enumerate((72,52,34,18)):
        t=math.radians(t-(5 if g<0 else 0));lx,hy=float(F[0][0])-c.xc,float(c.lar(c.xc));p=np.array([c.xc+lx*math.sin(t)*.88,hy*math.cos(t)*.88,c.zm+g*.0085]);i=-np.array([hy*math.sin(t),lx*math.cos(t),0]);i/=np.linalg.norm(i);l=np.cross(i,(0,0,1));R=.0070*(1-.10*j);z=np.array([0,0,-g*1.])
        arc=lambda b,k=1.:p+i*R*.6+R*k*(i*math.sin(b)+z*math.cos(b))
        dent([(*arc(b,.72),R*.50*q,R*.36*q) for b,q in zip(np.linspace(-1.5,1.7,7),(.3,.75,1,1.05,1.05,.9,.3))],os_,8,8)
        for m in range(5):
            for d in(-1,1):b=-1.15+.56*m+.14*d;h=R*(.34+.13*m);o=arc(b,.95)+l*d*R*.30;s=arc(b+.16,.95+h/R)+l*d*R*.34;dent([(*o,R*.17+.0004*m,R*.17+.0004*m),(*(o*.5+s*.5),R*.12+.0002*m,R*.12+.0002*m),(*s,0,0)],os_,3,5)
fabrique(a,OUT,TX,rough=.34,tn=1024 if TX>1024 else None,ech=12.6)
