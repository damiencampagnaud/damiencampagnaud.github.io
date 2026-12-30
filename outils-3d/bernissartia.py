# Bernissartia fagesii, 60 cm (Wikipédia), sculpté 5 fois plus grand que nature : l'animal fait 3 m ici, la vitrine le remet à l'échelle (taille .2).
# Crâne, dents et cuirasse d'après les squelettes de Bernissart (Commons : Bernissartia_fagesii_skull, Bernissartia_fagesii_-_Bernissart_-_RBINS) : museau de longueur moyenne, creux derrière le bout du museau, dents pointues devant et rondes au fond.
# Quatre rangées de plaques osseuses sur le dos (Commons : Neosuchian_osteoderms). Peau, crêtes de la queue, port des pattes et couleurs : supposés, d'après les petits crocodiles actuels.
import sys,os
OUTILS,OUT,H=sys.argv[-3],sys.argv[-2],float(sys.argv[-1]);sys.path[:0]=[os.path.dirname(os.path.abspath(__file__)),OUTILS]
from bipede import *
import detail_commun as dc
U=.62;s=Bete(-.04,3.06,.62,-.02,.66,H,U);deux=(1,-1)
Yq=lambda x:float(.15*(1-ss(0,1.25,x))*math.sin((1.25-min(float(x),1.25))*3.2))
corps=[(.0,.112,.088,.008),(.2,.152,.082,.020),(.45,.208,.082,.036),(.7,.262,.090,.056),(.92,.306,.100,.082),(1.1,.336,.108,.114),(1.26,.356,.112,.146),(1.42,.372,.110,.176),(1.6,.384,.104,.196),(1.78,.386,.102,.198),(1.94,.378,.110,.180),(2.08,.366,.130,.152),(2.20,.360,.158,.128),(2.30,.364,.182,.114),(2.40,.372,.200,.108)]
XC,TC,BC,WC=[[q[i] for q in corps] for i in range(4)];ci=lambda x,f:float(np.interp(x,XC,f))
s.chain([tb(x,t,b,w,Yq(x)) for x,t,b,w in corps],k=.04,n=7)
for y in deux:
    s.chain([(x,Yq(x)+y*.40*ci(x,WC),ci(x,TC)-.42*ci(x,WC),.40*ci(x,WC)) for x in(.5,.8,1.1,1.4,1.7,2.0,2.25)],k=.05)
    s.ell((2.02,y*.125,.255),(.12,.060,.075),k=.05);s.ell((1.22,y*.110,.240),(.12,.055,.070),k=.05)
    s.chain([(1.14,y*.075,.215,.055),(.94,y*.050+Yq(.94),.205,.045),(.72,y*.030+Yq(.72),.185,.032)],k=.05);s.chain([(2.42,y*.070,.270,.048),(2.28,y*.080,.240,.050),(2.12,y*.085,.225,.052)],k=.05)
AVG,AVD=((2.04,.150,.262),(1.935,.300,.195),(2.060,.345,.062)),((2.00,-.150,.262),(1.865,-.280,.205),(1.900,-.355,.062))
ARG,ARD=((1.24,.130,.262),(1.400,.325,.215),(1.215,.365,.064)),((1.21,-.130,.262),(1.420,-.285,.215),(1.360,-.375,.064))
RA,RP=(.066,.056,.042,.043,.033,.030),(.086,.072,.049,.050,.037,.034)
for P,R in((AVG,RA),(AVD,RA),(ARG,RP),(ARD,RP)):s.membre(P,R)
for c,cap,L,l,o,A_ in((AVG[2],.22,(.62,.86,1.,.92,.66),.092,'main_G',(-42,-20,2,24,50)),(AVD[2],-.36,(.62,.86,1.,.92,.66),.092,'main_D',(-42,-20,2,24,50)),(ARG[2],.30,(.66,.92,1.06,.98),.130,'pied_G',(-26,-8,10,28)),(ARD[2],-.20,(.66,.92,1.06,.98),.130,'pied_D',(-26,-8,10,28))):s.pied(c,l,cap,.036,L,A_,.0135,U,o)
s.griffes=[(o,b+d*.003+A(0,0,.003),d,l*1.0,r*1.05) for o,b,d,l,r in s.griffes]
# ---------- tête : 0 = articulation de la mâchoire, 1 = bout du museau
t=Tete(s,(2.475,0,.292),.545,.02,.26,(.0,-.060));L=t.L
X=(-.02,.08,.18,.28,.40,.52,.64,.76,.84,.90,.955,.985);TO=(.225,.232,.226,.196,.152,.128,.112,.098,.094,.098,.092,.062);WI=(.232,.236,.222,.196,.162,.138,.120,.106,.092,.098,.092,.064);LI=(-.030,-.032,-.030,-.024,-.018,-.022,-.026,-.018,.004,-.006,-.018,-.016)
t.machoires(X,TO,WI,LI,[(-.10,-.050,-.165,.212),(.02,-.052,-.188,.222),(.14,-.050,-.178,.200),(.28,-.042,-.146,.168),(.42,-.036,-.122,.138),(.56,-.040,-.108,.116),(.70,-.040,-.098,.100),(.82,-.020,-.086,.090),(.90,-.024,-.080,.084),(.955,-.036,-.072,.060)])
lw=lambda x:float(np.interp(x,X,WI));lz=lambda x:float(np.interp(x,X,LI));lt=lambda x:float(np.interp(x,X,TO))
t.ch([(-.03,0,.200,.040,4.2),(.08,0,.205,.036,4.3),(.17,0,.200,.032,4.0)],k=.03)                                  # dessus du crâne plat
for y in deux:
    t.ch([(-.06,y*.170,.02,.090),(.08,y*.165,.0,.075),(.20,y*.140,-.01,.050)],k=.06);t.ch([(.165,y*.115,.205,.030),(.235,y*.112,.210,.036),(.305,y*.092,.186,.028),(.40,y*.055,.146,.018)],k=.030)      # muscles ; bosse des yeux, vers le haut
    t.ch([(.34,y*.120,.050,.026),(.52,y*.092,.040,.022),(.70,y*.072,.036,.018)],k=.04);t.ch([(.030,y*.205,.120,.012),(.085,y*.212,.128,.013),(.135,y*.205,.125,.010)],k=.018,cut=True)      # fente de l'oreille, sous le bord du crâne
    t.ch([(.930,y*.022,lt(.93)+.012,.011),(.955,y*.026,lt(.955)+.010,.011)],k=.010,cut=True)
t.ch([(.90,0,.092,.022,1.7),(.945,0,.092,.024,1.7)],k=.025)                                                          # narines sur une petite bosse, au bout
t.oeil(.245,.140,.168,.036)
def dent(b,d,l,r,cb,*z):                                         # devant : cône pointu ; au fond : bouton arrondi
    d=d/np.linalg.norm(d);n=np.cross(d,A(1,0,0));n/=np.linalg.norm(n)+1e-9;e=np.cross(d,n);bo=r/l>.42;R=((0,.72),(.25,.96),(.5,1.),(.72,.86),(.90,.52)) if bo else ((0,1),(.25,.90),(.5,.66),(.78,.32));v=[];f=[];N_=7
    for j,(q,w) in enumerate(R):
        v+=[b+d*l*q+cb*l*q*q*(0 if bo else 1)+(e*math.cos(a)+n*math.sin(a))*w*r for a in np.linspace(0,2*math.pi,N_,endpoint=False)]
        if j:f+=[((j-1)*N_+i,(j-1)*N_+(i+1)%N_,j*N_+(i+1)%N_,j*N_+i) for i in range(N_)]
    m=len(R);v.append(b+d*l+cb*l*(0 if bo else 1));f+=[((m-1)*N_+i,(m-1)*N_+(i+1)%N_,m*N_) for i in range(N_)];return [tuple(p) for p in v],f
dc.cone=dent
HA=[(.965,.030,.0085),(.935,.040,.0095),(.900,.044,.0100),(.865,.032,.0085),(.760,.032,.0085),(.720,.044,.0105),(.680,.052,.0120),(.640,.040,.0105),(.595,.030,.0095),(.550,.027,.0100)]+[(.505-.042*i,.026+.002*i,(.0125,.0150,.0172,.0185,.0180,.0150)[i]) for i in range(6)]
BA=[(.935,.036,.0085),(.905,.040,.0095),(.870,.034,.0090),(.822,.062,.0125),(.778,.034,.0090),(.735,.030,.0085),(.690,.030,.0085),(.645,.030,.0090),(.600,.028,.0095),(.555,.026,.0105)]+[(.512-.042*i,.025+.002*i,(.0125,.0150,.0170,.0180,.0165)[i]) for i in range(5)]
for y in deux:
    for x,a,r in HA:s.dents.append(('tete',t.w(x,y*lw(min(x,.955))*.80,lz(x)+.006),t.R@A(.0,y*.10,-1),a*L*1.15,r*L*1.15))
    for x,a,r in BA:s.dents.append(('machoire',t.w(x,y*t.jw(x)*.74,t.jt(x)-.004,True),t.R@A(*(lambda a,b:(b[0]-a[0],y*.06,b[1]-a[1]))(t.j(x,0),t.j(x,1))),a*L*1.10,r*L*1.10))
# ---------- os
q=lambda x,z:(x,Yq(x),z)
for n in(('bassin',(1.10,0,.24),(1.50,0,.25),'',.17),('torse',(1.50,0,.25),(2.02,0,.25),'bassin',.17),('cou1',(2.06,0,.26),(2.26,0,.275),'torse',.125),('cou2',(2.26,0,.275),(2.44,0,.29),'cou1',.11),('queue1',q(1.06,.23),q(.84,.20),'bassin',.10),('queue2',q(.84,.20),q(.62,.17),'queue1',.075),('queue3',q(.62,.17),q(.40,.145),'queue2',.055),('queue4',q(.40,.145),q(.20,.12),'queue3',.042),('queue5',q(.20,.12),q(.0,.10),'queue4',.034)):s.os(*n)
s.os('tete',tuple(t.w(.02,0,.09)),tuple(t.w(.95,0,.03)),'cou2',.105);s.os('machoire',tuple(t.w(.0,0,-.10,True)),tuple(t.w(.93,0,-.05,True)),'tete',.052);s.os('mandibule',tuple(t.w(.02,.15,-.11,True)),tuple(t.w(.60,.070,-.07,True)),'machoire',.050,True);s.os('joue',tuple(t.w(.04,.17,.06)),tuple(t.w(.60,.085,.040)),'tete',.060,True)
for g,P,noms,pa in(('_G',AVG,('bras','avantbras','main'),'torse'),('_D',AVD,('bras','avantbras','main'),'torse'),('_G',ARG,('cuisse','jambe','pied'),'bassin'),('_D',ARD,('cuisse','jambe','pied'),'bassin')):
    a,b,c=P;s.os(noms[0]+g,a,b,pa,.066);s.os(noms[1]+g,b,(c[0],c[1],.052),noms[0]+g,.052);s.os(noms[2]+g,(c[0]+.014,c[1],.032),(c[0]+.115,c[1],.016),noms[1]+g,.052)
FA,SO,NO,OC,CL=A(.270,.225,.115),A(.110,.098,.055),A(.028,.026,.018),A(.400,.270,.100),A(.560,.490,.320)
def peau(V,N,mat):
    x,y,z=V.T;n_=len(V);gu=mat[:,0];pe=1-gu;D,K,JO,JU,AT=reperes(s,V);n=lambda f,o=3,g=1:fbm(V*f/U,o,g);lx,ly,lz_=t.loc(V);te=ss(-.10,-.02,lx)
    haut,bas,la=[np.interp(x,XC,q) for q in(TC,BC,WC)];xs=np.linspace(0,3.1,400);yr=y-np.interp(x,xs,[Yq(a) for a in xs]);h=np.clip((z-bas)/(haut-bas),0,1.2);f1,f2,f3=n(6,4,1),n(17,3,5),n(2.4,3,9);pat=ss(.42,.6,n(6,2,21))
    mb=ss(1.7,1.12,D)*ss(.12,.4,np.where(K<1,K,1));mb=np.where((z<.075)&(np.abs(yr)>.22),1,mb);co=(1-mb)*(1-te)*pe;dep=np.zeros(n_,np.float32)
    # cuirasse : quatre rangées de plaques carénées sur le dos, deux sur la queue
    pas=.082;i=np.floor(x/pas);fx=x/pas-i;lar=np.where(x>1.12,.082,np.interp(x,(.0,.5,1.12),(.018,.040,.082)));rg=np.abs(yr)/lar;nr=np.where(x>1.12,2,1);j=np.floor(rg);fy=rg-j;dans=ss(nr+.02,nr-.06,rg)*ss(.62,.76,h)*ss(2.36,2.30,x)*ss(.03,.12,x)*co
    bo=np.minimum.reduce([fx,1-fx,fy,1-fy]);pl=ss(.0,.085,bo);ca=np.exp(-((fy-.5)/.13)**2)*ss(.0,.35,1-fx);trou=ss(.30,.18,centres(np.stack([x,yr*1.05,0*x],1)/.0135,7,.8)[0]);dep+=(.0070*pl+.0115*ca*pl*ss(1.,.35,fx*0+np.abs(fx-.45))-.0022*trou*pl-.002)*dans
    # crêtes de la queue
    cr=ss(.98,.86,x)*co*ss(.80,.98,h);dep+=.026*cr*np.exp(-((np.abs(yr)-np.interp(x,(.45,.95),(.0,.045)))/.012)**2)*ss(.0,.75,1-fx)*ss(.02,.25,x)
    # écailles : rectangulaires et en rangs sur les flancs et le ventre, petites sur les pattes et la gorge
    d2,t2=centres(V/A(.030,.026,.024),3,.45);d3,t3=centres(V/.0145,9,.75);b2,b3=ss(.52,.16,d2),ss(.50,.16,d3);ven=ss(.22,.08,h)*co*ss(-.2,-.6,N[:,2]);dep+=(b2*(.5+.5*t2)*.0062*co*(1-dans)*(1-ven)+b3*(.4+.6*t3)*.0030*(mb+.25*te*ss(.35,.10,lx)))*pe
    vp=np.maximum(pli(x/.036,.11),pli((yr+.018*(np.floor(x/.036+.5)%2))/.040,.10))*ven;dep-=.0028*vp;dep-=.0050*pli((JU+.010*f2)/.0185)*ss(1.5,.7,JO)*mb*pat;dep-=.0045*pli((x+.4*np.abs(yr)+.03*f1)/.038)*ss(2.12,2.22,x)*ss(2.46,2.40,x)*ss(.75,.5,h)*(.4+.6*pat)*pe
    # crâne sculpté de petits creux
    d4,_=centres(V/.0125,15,.85);cra=te*ss(.05,.10,lz_-np.interp(lx,X,LI))*pe;dep-=.0024*ss(.34,.16,d4)*cra;dep+=.0040*(f1-.47)*pe
    c=np.broadcast_to(FA,(n_,3)).copy();c=mel(c,SO,ss(.40,.90,h+.35*(f3-.5))*.80*(1-te));c=mel(c,OC,co*np.exp(-((h-.45+.25*(f1-.5))/.16)**2)*.45);c=mel(c,CL,ss(.32,.08,h+.25*(f1-.5))*.90*(1-mb*.8)*(1-te))
    w=.5+.5*np.cos(2*np.pi*(x+.05*(f1-.5))/.262);ba=ss(.58,.84,w+.8*(n(5,4,41)-.5))*ss(.18,.45,h+.3*(n(4,3,47)-.5))*ss(2.4,2.2,x)*(1-mb);c=mel(c,NO,ba*.62)
    c=mel(c,OC,dans*ca*pl*.45);c*=(1-.45*dans*(1-pl))[:,None];hl=np.interp(lx,X,TO);c=mel(c,SO,te*ss(.30,.85,lz_/hl+.3*(f2-.5))*.70*pe);c=mel(c,CL,te*ss(-.01,-.05,lz_)*.80*pe);ta=ss(.58,.64,n(9,3,43));c=mel(c,NO,te*ta*ss(-.12,.02,lz_)*.50*pe)
    c=mel(c,SO,mb*ss(1.1,2.2,K)*.55);c=mel(c,NO,mb*ss(.56,.62,n(7,3,51))*.55);c*=(.68+.44*f2+.24*n(40,2,8))[:,None];c=mel(c,FA*1.6,b2*co*(1-dans)*(1-ba)*.16);c*=(1-.28*vp)[:,None]*(1-.30*cra*ss(.34,.16,d4))[:,None]
    ex,ey_,ez,er=t.ye;c=mel(c,NO,te*np.exp(-(np.hypot((lx-ex)/1.35,(lz_-ez)/1.1)/er)**4)*.65*pe);c=mel(c,(.012,.010,.008),np.exp(-(np.hypot((lx-.945)/.026,(np.abs(ly)-.025)/.012))**4)*(lz_>.06)*.95)
    lv=mel(np.broadcast_to(A(.62,.38,.27),(n_,3)),(.24,.09,.07),ss(.40,.10,lx));c=mel(c,lv*(.8+.4*f2)[:,None],ss(.3,.7,gu));return c,dep,np.clip(.35*co*(1-dans)+.5*mb,0,1)*pe,np.clip(.7*te+.4*mb,0,1)
finit(s,'bernissartia',peau,1.5,OUT,H>.0060,lambda c:c[:,0]>2.38,tris=30000,rough=.56,relief=.0020,ombre=.36,iris=(.52,.36,.07),pupille=(.36,1.2),dents=(.72,.62,.42),teteuv=1.7,cb=A(-.14,0,0))
