# Squalodon calvertensis, 3 m. Crâne mesuré de profil sur le dessin d'Abel, 1912 (« Squalodon skull », Commons, domaine public) : long bec, dents pointues devant, triangulaires et dentelées au fond, évent sur le front.
# Corps, aileron, palettes, queue à plat, couleurs et cicatrices : supposés, d'après les dauphins actuels.
import sys,os
OUTILS,OUT,H=sys.argv[-3],sys.argv[-2],float(sys.argv[-1]);sys.path[:0]=[os.path.dirname(os.path.abspath(__file__)),OUTILS]
from mosasaures import *
import detail_commun as dc
E=.25;deux=(1,-1);s=Bete(-.05,3.07,.56,.02,.98,H,.24)
corps=[(.10,.556,.514,.018),(.20,.562,.502,.021),(.30,.582,.482,.026),(.40,.612,.452,.036),(.60,.672,.404,.070),(.80,.728,.368,.110),(1.0,.772,.332,.148),(1.2,.800,.304,.176),(1.4,.816,.286,.194),(1.6,.822,.282,.202),(1.8,.820,.292,.200),(2.0,.810,.318,.186),(2.12,.800,.348,.170),(2.24,.792,.392,.156),(2.34,.784,.440,.140)]
CX,CT,CB,CW=[np.array(q) for q in zip(*corps)];s.chain([tb(*q) for q in corps],k=.03,n=6);ci=lambda x,f:float(np.interp(x,CX,f))
for y in deux:
    s.chain([(x,y*.32*ci(x,CW),ci(x,CT)-.50*ci(x,CW),.42*ci(x,CW)) for x in(.5,.8,1.1,1.4,1.7,2.0,2.2)],k=.05);s.chain([(x,y*.46*ci(x,CW),(ci(x,CT)+ci(x,CB))/2-.02,.58*ci(x,CW)) for x in(.6,.9,1.2,1.5,1.8,2.05)],k=.04)
def imp(O,U,Vv,P,e,kk,fin,bord):lame(s,O,U,Vv,P,e,kk,fin,bord)
imp((1.10,0,.785),(0,0,1),(1,0,0),[(-.05,.24),(.012,.19),(.050,.12),(.085,.030),(.112,-.055),(.122,-.108),(.112,-.124),(.080,-.112),(.046,-.108),(.018,-.130),(-.05,-.13)],.020,.026,.36,.040)
FO=(1.99,.150,.420);FU=(-.55,.60,-.58);FN=[(-.05,.085),(.05,.098),(.15,.094),(.25,.066),(.34,.012),(.405,-.056),(.420,-.092),(.405,-.108),(.34,-.104),(.24,-.098),(.14,-.094),(.05,-.080),(-.05,-.070)]
QN=[(-.03,.24),(.02,.175),(.09,.110),(.18,.020),(.27,-.088),(.335,-.185),(.362,-.238),(.352,-.250),(.300,-.222),(.215,-.178),(.130,-.156),(.055,-.150),(.012,-.128),(-.03,-.12)]
for y in deux:
    g=lambda q:(q[0],y*q[1],q[2]);imp(g(FO),g(FU),(1,0,.10),FN,.023,.028,.34,.040);s.ell(tuple(A(*g(FO))+A(.02,-y*.02,.02)),(.10,.05,.07),k=.04);imp((.26,0,.535),(0,y,0),(1,0,0),QN,.019,.022,.34,.034)
# ---------- tête : 0 = articulation de la mâchoire, 1 = bout du bec
t=Tete(s,(2.315,0,.592),.670,.055,.30,(.02,-.040));L=t.L
X=(.0,.10,.20,.28,.36,.48,.62,.76,.88,.945,.980);TO=(.268,.258,.226,.176,.128,.098,.084,.074,.063,.050,.034);WI=(.196,.194,.172,.132,.096,.074,.063,.055,.048,.040,.028);LI=(-.030,-.028,-.024,-.018,-.012,-.008,-.006,-.005,-.006,-.008,-.010)
t.machoires(X,TO,WI,LI,[(-.02,-.060,-.190,.182),(.10,-.056,-.176,.176),(.22,-.046,-.144,.138),(.34,-.034,-.112,.094),(.48,-.028,-.092,.070),(.64,-.026,-.080,.057),(.78,-.026,-.070,.049),(.88,-.027,-.060,.042),(.945,-.030,-.050,.032)])
t.ch([(-.22,0,.165,.130,1.25),(-.08,0,.172,.128,1.25),(.05,0,.170,.118,1.25),(.15,0,.148,.106,1.2),(.24,0,.118,.082,1.15),(.32,0,.088,.056,1.1)],k=.08)                    # melon
for y in deux:
    t.ch([(-.04,y*.135,-.02,.110),(.10,y*.140,-.03,.085),(.22,y*.118,-.035,.055)],k=.07)
    t.ch([(.30,y*.095,.028,.026),(.44,y*.068,.022,.018),(.62,y*.054,.018,.014),(.80,y*.045,.014,.012)],k=.025)
    t.ch([(.10,y*.176,.110,.022),(.19,y*.168,.118,.024),(.28,y*.132,.092,.018)],k=.035)                                     # arcade
t.oeil(.185,.176,.066,.031)
t.ch([(.062,-.036,.300,.010),(.045,-.016,.306,.013),(.041,0,.307,.014),(.045,.016,.306,.013),(.062,.036,.300,.010)],k=.012,cut=True)      # évent en croissant
def croc(b,d,l,r,cb,*z):                                         # devant : cône pointu ; au fond : triangle plat à bords dentelés
    d=d/np.linalg.norm(d);n=A(0,np.sign(b[1]) or 1.,0);n=n-(n@d)*d;n/=np.linalg.norm(n);e=np.cross(d,n);pl=r/l>.36;v=[];f=[];N_=8;R=((0,1),(.14,.90),(.20,.78),(.34,.70),(.40,.56),(.55,.48),(.61,.34),(.80,.20)) if pl else ((0,1),(.2,.90),(.45,.66),(.75,.33))
    for j,(q,w) in enumerate(R):
        for i in range(N_):a=2*math.pi*i/N_;v.append(b+d*l*q-e*0+e*w*r*math.cos(a)+n*w*r*(.38 if pl else .85)*math.sin(a)+cb*l*q*q)
        if j:f+=[((j-1)*N_+i,(j-1)*N_+(i+1)%N_,j*N_+(i+1)%N_,j*N_+i) for i in range(N_)]
    m=len(R);v.append(b+d*l+cb*l);f+=[((m-1)*N_+i,(m-1)*N_+(i+1)%N_,m*N_) for i in range(N_)];return [tuple(p) for p in v],f
dc.cone=croc;lw=lambda x:float(np.interp(x,X,WI));lz=lambda x:float(np.interp(x,X,LI))
for y in deux:
    for i,x in enumerate(np.linspace(.955,.345,14)):pl=x<.62;s.dents.append(('tete',t.w(x,y*lw(x)*.72,lz(x)+.012),t.R@A(.04 if pl else .16,y*.10,-1),(.058 if pl else .056)*L,(.0240 if pl else .0105)*L))
    for i,x in enumerate(np.linspace(.935,.365,13)):pl=x<.62;q=t.j(x,0);s.dents.append(('machoire',t.w(x,y*t.jw(x)*.66,t.jt(x)+.012,True),t.R@A(*(lambda a,b:(b[0]-a[0]+(.02 if pl else .14),y*.08,b[1]-a[1]))(t.j(x,0),t.j(x,1))),(.052 if pl else .050)*L,(.0215 if pl else .0098)*L))
# ---------- os (mêmes noms que l'ancien modèle pour la vitrine)
for q in(('bassin',(1.6,0,.555),(1.05,0,.555),'',.24),('torse',(1.6,0,.555),(2.08,0,.57),'bassin',.24),('cou',(2.10,0,.58),(2.30,0,.60),'torse',.18),('queue1',(1.0,0,.555),(.65,0,.545),'bassin',.18),('queue2',(.65,0,.545),(.33,0,.535),'queue1',.12),('nageoire',(.30,0,.535),(.04,0,.535),'queue2',.17)):s.os(*q)
s.os('tete',tuple(t.w(.02,0,.09)),tuple(t.w(.95,0,.03)),'cou',.125);s.os('machoire',tuple(t.w(.05,0,-.08,True)),tuple(t.w(.93,0,-.045,True)),'tete',.062);s.os('mandibule',tuple(t.w(.06,.12,-.09,True)),tuple(t.w(.40,.060,-.06,True)),'machoire',.055,True);s.os('joue',tuple(t.w(.04,.14,.05)),tuple(t.w(.34,.085,.045)),'tete',.070,True)
d_=A(*FU)/np.linalg.norm(A(*FU));o_=A(*FO);s.os('palette',tuple(o_+d_*.01),tuple(o_+d_*.38),'torse',.085,True)
SOM,MOY,FL,CLA,NO=A(.030,.038,.050),A(.075,.092,.110),A(.215,.240,.260),A(.660,.650,.620),A(.007,.008,.010)
CI=np.random.default_rng(9);SC=[(CI.uniform(.7,2.2),CI.uniform(.42,.92),CI.uniform(-.45,.45),CI.uniform(.10,.22),CI.choice([-1,1])) for _ in range(13)]
def peau(V,N,mat):
    n_=len(V);x,y,z=V.T;gu=mat[:,0];pe=1-gu;n=lambda q,oc=3,gr=1:fbm(V*q,oc,gr);f1,f2,f3=n(2.4,4,1),n(8.,4,5),n(30.,3,3);lx,ly,lz_=t.loc(V);te=ss(-.10,.12,lx);ht,hb,hw=[np.interp(x,CX,q) for q in(CT,CB,CW)]
    h=(z-hb)/(ht-hb);hj=(lz_+.12+.30*np.clip(lx,0,1)*ss(.0,-.03,lz_-np.interp(lx,X,LI)))/(np.interp(lx,X,TO)+.12);h=np.clip(h*(1-te)+te*hj,-.4,1.4);p,q_,_=[((x-FO[0])*w[0]+(np.abs(y)-FO[1])*w[1]+(z-FO[2])*w[2]) for w in plan(FO,FU,(1,0,.10))[1:]];pal=ss(.0,.05,p)*ss(1.05,1.25,np.abs(y)/np.maximum(hw,.01))*ss(1.4,1.6,x)*ss(2.25,2.15,x)*(1-te);cau=ss(.42,.32,x)
    lim=np.interp(x,[.3,.8,1.3,1.8,2.2,2.5,3.],[.42,.34,.30,.33,.40,.44,.44]);tt=h-lim+.09*(f1-.5)+.05*(f2-.5);c=np.broadcast_to(CLA,(n_,3)).copy();c=mel(c,FL,ss(-.06,.06,tt));c=mel(c,MOY,ss(.06,.26,tt));cap=h-np.interp(x,[.3,.9,1.3,1.75,2.15,2.4,3.],[.55,.60,.50,.62,.72,.60,.60])+.06*(f1-.5);c=mel(c,SOM,ss(-.03,.05,cap)*.92)      # cape sombre sur le dos, flancs gris, ventre clair
    c=mel(c,mel(np.broadcast_to(MOY,(n_,3)),SOM,ss(-.3,.4,N[:,2])),pal);c=mel(c,mel(np.broadcast_to(FL,(n_,3)),SOM*1.1,ss(-.2,.3,N[:,2])),cau);c=mel(c,SOM,ss(.0,.02,z-ht)*(x>.85)*(x<1.45))
    ex,ey,ez,er=t.ye;c=mel(c,NO*2,te*np.exp(-(np.hypot((lx-ex)/1.8,(lz_-ez)/1.25)/er)**4)*.80*pe);ba=np.exp(-((lz_-ez-.02+.30*(lx-ex))/.022)**2)*ss(ex,ex+.05,lx)*ss(.42,.33,lx);c=mel(c,SOM,te*ba*.55);c=mel(c,NO,np.exp(-(np.hypot((lx-.047)/.030,ly/.046))**4)*(lz_>.2)*.75)
    for a,b,pt_,l,sg in SC:
        za=np.interp(a,CX,CB)+b*(np.interp(a,CX,CT)-np.interp(a,CX,CB));du,dv=x-a,z-za;r_=du*math.cos(pt_)+dv*math.sin(pt_);w_=-du*math.sin(pt_)+dv*math.cos(pt_)
        for o in(-.019,0,.019):c=mel(c,FL*1.9,np.exp(-((w_-o+.5*r_*r_)/.0036)**2)*ss(l/2,l/2-.03,np.abs(r_))*(np.sign(y)==sg)*.50*pe)      # griffures parallèles, comme chez les dauphins
    c=mel(c,CLA*.8,ss(.70,.76,n(13.,3,41))*ss(.0,.12,tt)*.35);c=c*(.80+.26*f2+.14*f3)[:,None];lv=mel(np.broadcast_to(A(.46,.17,.16),(n_,3)),(.13,.03,.03),ss(.36,.16,lx));c=mel(c,lv*(.8+.4*f2)[:,None],ss(.3,.7,gu))
    ry=pli((p*.2+q_)/.017,.16)*pal*.5;go=pli((lx+.3*lz_)/.05,.12)*ss(-.06,-.12,lz_)*ss(-.2,-.1,lx)*ss(.24,.12,lx);dep=(.0014*(f2-.5)+.0004*(f3-.5)-.0007*ry-.0010*go)*pe;return c,dep.astype(np.float32),.05*pe,np.ones(n_)
finit(s,'squalodon',peau,1.5,OUT,H>.0052,lambda c:c[:,0]>2.28,tris=32000,rough=.34,relief=.0010,grain=(60.,140.),ombre=.06,iris=(.045,.026,.014),pupille=(1.3,.8),dents=(.76,.69,.52),teteuv=1.9,cb=A(-.12,0,0),post=lambda V:V-A(0,0,.55))
