# Palaeoniscum capensis, 30 cm (taille d'après Broom 1913, lue dans un résumé). Formes d'après la planche de K. Zittel sur Palaeoniscum freieslebeni, l'espèce la mieux connue du genre (domaine public) :
# museau rond qui dépasse une grande bouche, oeil très en avant, écailles épaisses en losange, une seule dorsale au milieu du dos, queue très fourchue dont le lobe du haut porte des écailles. Supposés : couleurs, longueur exacte des nageoires.
import sys,os
OUTILS,OUT,TX=sys.argv[-3],sys.argv[-2],int(sys.argv[-1]);sys.path[:0]=[os.path.dirname(os.path.abspath(__file__)),OUTILS]
from epineux import *
a=Animal('palaeoniscum');ACIER,OR,ARGENT,BRUN=A(.050,.085,.105),A(.400,.330,.170),A(.700,.690,.610),A(.075,.062,.036)
XO=.262;ouies=lambda x:.0080*ss(XO-.003,XO+.003,x)*ss(.40,.31,x)
c=Corps([(.482,-.034),(.494,-.020),(.500,.002),(.494,.028),(.473,.052),(.437,.074),(.390,.092),(.33,.109),(.25,.125),(.15,.133),(.05,.129),(-.05,.115),(-.15,.093),(-.25,.067),(-.33,.053),(-.40,.068),(-.46,.104),(-.5,.142)],
        [(.468,-.034),(.473,-.042),(.469,-.052),(.452,-.064),(.430,-.074),(.410,-.082),(.390,-.089),(.33,-.107),(.25,-.123),(.15,-.127),(.05,-.121),(-.05,-.103),(-.15,-.075),(-.25,-.042),(-.33,-.014),(-.40,.032),(-.46,.086),(-.5,.138)],7,
        [(.390,-.032),(.33,-.020),(.25,-.008),(.12,.0),(-.05,.004),(-.2,.013),(-.33,.022),(-.40,.052),(-.46,.096),(-.5,.140)],[(.390,.063),(.33,.071),(.25,.075),(.15,.071),(.05,.062),(-.05,.050),(-.15,.037),(-.25,.025),(-.33,.017),(-.40,.011),(-.46,.006),(-.5,.0006)],ouies=ouies,arc=(XO,.030))
w,wc=rig(a,c,[-.38,-.27,-.16,-.05,.07],.27,((.235,.058,-.090),(.135,.125,-.155)))
raies=lambda P,h,N1,N2:ss(.52,.74,.5+.5*np.sin(P[:,0]*88+7*(N1-.5))+.5*(N2-.5))*ss(.20,.62,h)*ss(.30,.24,P[:,0])*.75
def plus(q,r,u,v,P,n,h,N2):                                                  # os lisses de la joue, volet des ouïes, reflet doré du flanc
    x,y,z=P.T;x0=c.x0(u);co=ss(.2,.5,np.abs(n[:,1]))*(u>c.ub);q=mel(q,OR*1.35,ss(.42,.0,np.abs(h-.10))*ss(XO,XO-.03,x)*.35);q=mel(q,NUIT,ss(.0045,.001,np.abs(x0-XO+.002))*co*.85)
    for xa,za,xb,zb in((.392,.050,.372,-.062),(.340,.078,.318,-.090),(.340,.000,.262,.018)):t=np.clip(((x-xa)*(xb-xa)+(z-za)*(zb-za))/((xb-xa)**2+(zb-za)**2),0,1);d=np.hypot(x-xa-t*(xb-xa),z-za-t*(zb-za));j=ss(.0030,.0008,d)*co*(x0>XO);q=mel(q,NUIT,j*.55);r=r-.0012*j
    return q,r
a.piece(c,c.us(np.r_[XO-.008,XO-.0035,XO-.001,XO+.001,XO+.0035,XO+.008]),VS,wc,p_corps(c,ACIER,OR*.85,ARGENT,ACIER*.45,raies,pas=.0125,N=54,tess=30.,plus=plus),dens=1.,ombre=bouche(c))
def p_nage(rangs=30):                                                        # rayons fins et serrés, articulés, sous une peau dorée ; bord avant épais garni de petites écailles
    def peau(u,v,P,n):
        k=(1-np.cos(2*np.pi*v))/2;N1,N2=fbm(P*40,3,7),fbm(P*260,3,8);q=k*rangs;f=np.abs(q%1-.5)*2;ra=ss(1.,.35,f)*ss(.02,.10,k);g=ss(.30,.06,np.abs((u*26+.5*(np.floor(q)%2))%1-.5));av=ss(.075,.03,k)
        col=mel(np.broadcast_to(OR*.80,(len(u),3)),ARGENT*.95,ra*.55);col=mel(col,ACIER*1.2,ss(.50,1.1,.55*k+.65*u+.5*(N1-.5))*.80);col=mel(col,NUIT,(1-ra)*.30+g*ra*.22);col=mel(col,ARGENT*.7,av*.6);col=mel(col,NUIT,av*ss(.5,.9,np.abs((u*34)%1-.5)*2)*.6);return col*(.70+.6*N2)[:,None],.0010*ra+.0014*av
    return peau
F=lambda LE,TE,os_,sym=False,ep=.0042,cote=(0,1,0),d=1.1,r=30:a.piece(voile(LE,TE,ep,cote),16,14,os_,p_nage(r),sym=sym,dens=d)
F([(.005,0,.106),(-.030,0,.160),(-.075,0,.207),(-.115,0,.234)],[(-.138,0,.080),(-.120,0,.128),(-.114,0,.182),(-.124,0,.230)],fixe(w,-.05))
F([(-.162,0,-.056),(-.200,0,-.106),(-.236,0,-.146),(-.264,0,-.167)],[(-.282,0,-.016),(-.266,0,-.062),(-.258,0,-.114),(-.271,0,-.163)],fixe(w,-.20))
F([(.050,.026,-.104),(.012,.050,-.143),(-.028,.066,-.172)],[(-.045,.018,-.088),(-.044,.038,-.122),(-.043,.062,-.166)],fixe(w,.0),True,.0036,(0,1,.5),1.2,22)
F([(.258,.052,-.088),(.205,.098,-.126),(.140,.138,-.160)],[(.212,.044,-.094),(.172,.080,-.122),(.130,.128,-.163)],'nageoire_G',True,.0040,(0,.5,1),1.3,22)
a.piece(voile([(-.300,0,-.020),(-.350,0,-.070),(-.402,0,-.120),(-.446,0,-.154)],[(-.496,0,.132),(-.438,0,.058),(-.404,0,-.030),(-.449,0,-.148)],.0042),20,20,lambda u,P:w(P[:,0]),p_nage(44),dens=1.15)
DT=None                                                                      # petites dents pointues
for g in(1,-1):
    F_=c.F[0] if g>0 else c.F[1];lx,hy=float(F_[0][0])-c.xc,float(c.lar(c.xc))
    for t in np.linspace(.35,1.45,11):
        q=A(c.xc+lx*math.sin(t)*.95,hy*math.cos(t)*.95,c.zm+.0015*g);k=a.piece(Tube([(*q,.0022,.0022),(*(q-A(.0006,0,.0050*g)),.0015,.0015),(*(q-A(.0016,0,.0100*g)),0,0)]),2,5,'tete' if g>0 else 'machoire',lambda u,v,P,n:(np.broadcast_to(IVOIRE*1.2,(len(u),3)),0*u),sym=True,dens=.5,ile=DT);DT=k if DT is None else DT
oeil(a,c,.432,.022,.0225,A(.62,.46,.14),ACIER*.8+ARGENT*.16,anneau=1.30,plaques=0,enf=.70)
fabrique(a,OUT,TX,rough=.34,tn=1024 if TX>1024 else None,ech=30)
