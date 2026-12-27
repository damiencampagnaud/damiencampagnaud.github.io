# Mégalodon, 10,5 m. Silhouette et nageoires mesurées sur la reconstitution publiée par Cooper et ses collègues en 2020 (dessin d'Oliver Demuth, « Otodus megalodon restoration », Commons, CC BY 4.0), déduite de cinq requins actuels.
# Dents plates et triangulaires, cinq fentes des ouïes, carène de chaque côté de la queue. On ne connaît du vrai animal que des dents, des vertèbres et des écailles : corps, nageoires, couleurs et cicatrices sont supposés.
import sys,os
OUTILS,OUT,H=sys.argv[-3],sys.argv[-2],float(sys.argv[-1]);sys.path[:0]=[os.path.dirname(os.path.abspath(__file__)),OUTILS]
from mosasaures import *
import detail_commun as dc
k=10.5/1326;E=.875;deux=(1,-1);px=lambda u:(1378-u)*k;pz=lambda v:(310-v)*k;Q=lambda u,y,v:(px(u),y*k,pz(v))
s=Bete(-.10,10.62,3.02,-2.75,1.98,H,.83)
corps=[(54,303,313,6),(62,299,321,14),(78,293,333,26),(100,286,347,41),(130,277,364,59),(160,267,377,75),(190,258,384,89),(215,252,402,96),(240,246,432,100),(270,239,452,105),(320,227,464,111),(380,215,470,115),(450,206,475,116),(520,202,476,113),(600,206,470,107),(700,220,451,92),(800,236,419,74),(880,250,387,57),(950,265,364,43),(1020,280,347,31),(1080,290,335,24),(1120,295,329,20),(1165,302,325,13),(1200,308,322,6)]
s.chain([tb(px(u),pz(a),pz(b),w*k) for u,a,b,w in corps],k=.10,n=6)
U_,TT,BB,WW=[np.array(q,float) for q in zip(*corps)];ci=lambda u,f:float(np.interp(u,U_,f));flanc=lambda u,v:ci(u,WW)*math.sqrt(max(.02,1-((v-(ci(u,TT)+ci(u,BB))/2)/((ci(u,BB)-ci(u,TT))/2))**2))
for y in deux:                                                   # muscles du dos et du flanc, joue
    s.chain([Q(u,y*.36*ci(u,WW),ci(u,TT)+.56*ci(u,WW))+(.46*ci(u,WW)*k,) for u in(330,430,540,660,780,900,1000)],k=.20);s.chain([Q(u,y*.44*ci(u,WW),(ci(u,TT)+ci(u,BB))/2)+(.58*ci(u,WW)*k,) for u in(420,540,660,780,900,1010,1090)],k=.16)
    s.chain([Q(100,y*30,338)+(.13,),Q(140,y*46,352)+(.17,),Q(185,y*60,356)+(.20,),Q(235,y*66,372)+(.26,)],k=.12)
s.chain([(px(u),0,pz(v),4.5*k,w/4.5) for u,v,w in((1010,315,26),(1060,315,33),(1110,314,34),(1155,314,24),(1185,315,10))],k=.05)      # carènes
# ---------- gueule sous le museau : arcade du haut, mâchoire sculptée ouverte de AN
AN=.31;HU,HV=214,372;Hh=A(*Q(HU,0,HV))
def ro(p,a=-AN):x,y,z=p[:3];c,n=math.cos(a),math.sin(a);x-=Hh[0];z-=Hh[2];return (Hh[0]+x*c-z*n,y,Hh[2]+x*n+z*c)+tuple(p[3:])
arc=lambda f,m=1.,v=0.:Q(206-72*m*math.cos(f),66*m*math.sin(f),v);F=np.radians(np.linspace(-96,96,17))
s.chain([arc(f,.93,368)+(.088,) for f in F],k=.10)
s.chain([ro(q) for q in [(px(u),0,pz((a+b)/2),(b-a)/2*k,w/((b-a)/2)) for u,a,b,w in((268,390,452,96),(240,386,447,90),(208,386,438,78),(182,387,428,66),(162,388,417,51),(148,389,407,35),(141,390,400,20))]],k=.07,n=6)
s.chain([ro(arc(f,.97,388)+(.050,)) for f in F],k=.045)
s.ell(Q(186,0,374),(.40,.40,.120),GUEULE,.05,cut=True);q=ro(Q(188,0,386));c_,n_=math.cos(-AN),math.sin(-AN);s.ell(q,(.36,.375,.060),GUEULE,.04,np.stack([A(c_,0,n_),A(0,1,0),A(-n_,0,c_)],1),cut=True)
s.ell(tuple((A(*Q(212,0,376))+A(*ro(Q(212,0,384))))/2),(.20,.42,.09),GUEULE,.05,cut=True)
s.chain([arc(f,.90,374)+(.036,) for f in F[1:-1]],GUEULE,.02);s.chain([ro(arc(f,.87,386)+(.034,)) for f in F[1:-1]],GUEULE,.02);s.ell(ro(Q(192,0,391)),(.26,.20,.05),GUEULE,.05)      # gencives, langue
s.chain([arc(f,1.0,377)+(.026,) for f in F],k=.03)              # lèvre du haut
C0=A(*Q(206,0,0));DN=[]
def croc(b,d,l,r,cb,*z):                                         # dent plate et triangulaire, bords un peu bombés, face tournée vers l'extérieur
    d=d/np.linalg.norm(d);n=b-C0;n[1]*=1.15;n=n-(n@d)*d;n/=np.linalg.norm(n);t=np.cross(d,n);v=[];f=[];N_=8
    for j,q in enumerate((0,.16,.36,.58,.80)):
        w=r*(1-q)**.88
        for i in range(N_):a=2*math.pi*i/N_;v.append(b+d*l*q+n*(.10*l*q*q)+t*w*math.cos(a)+n*w*.30*math.sin(a))
        if j:f+=[((j-1)*N_+i,(j-1)*N_+(i+1)%N_,j*N_+(i+1)%N_,j*N_+i) for i in range(N_)]
    v.append(b+d*l+n*.10*l);f+=[(4*N_+i,4*N_+(i+1)%N_,5*N_) for i in range(N_)];return [tuple(p) for p in v],f
dc.cone=croc
for y in deux:
    for i,f in enumerate(np.radians((4.5,13,21.5,30,39,48,57,66,75,84))):
        m=1-.060*i;b=A(*arc(y*f,.905,373.));s.dents.append(('tete',b,A(-.10,-.05*y,-1),.158*m,.064*m))
        b=A(*ro(arc(y*f,.865,388.)));s.dents.append(('machoire',b,A(*ro(Q(HU,0,0),-AN))-A(*ro(Q(HU,0,20),-AN))+A(-.01,-.012*y,0),.128*m,.049*m))
# ---------- ouïes, yeux, narines
OUI=[[(302+23*i+6*j-1.4*j*j+(1.2*i*(j-2)),288+4*i+(31-2*i)*j) for j in range(5)] for i in range(5)]
for y in deux:
    for L_ in OUI:
        s.chain([Q(u-7,y*(flanc(u,v)-3.2),v)+(.046*g,) for (u,v),g in zip(L_,(.6,1,1.1,1,.6))],k=.05);s.chain([Q(u+1.5,y*(flanc(u,v)+1.5),v)+(.030*g,) for (u,v),g in zip(L_,(.6,1,1.1,1,.6))],k=.018,cut=True)
    yo=flanc(139,314);O_=A(*Q(139,y*yo,314));s.ell(tuple(O_+A(0,y*.02,0)),(.085,.055,.075),k=.03,cut=True);s.chain([tuple(O_+A(a,y*b,c))+(.026,) for a,b,c in((-.095,.004,.0),(-.05,.012,.066),(.04,.0,.066),(.095,-.03,.0),(.045,-.004,-.066),(-.05,.010,-.066),(-.095,.004,.0))],k=.035)
    s.chain([tuple(O_+A(a,y*b,c))+(.045,) for a,b,c in((-.22,.0,.09),(-.02,-.008,.125),(.20,-.075,.085))],k=.10);s.yeux.append((O_-A(0,y*.050,0),.082,A(.14,y*1.,.04)))
    s.chain([Q(92,y*32,336)+(.012,),Q(97,y*35,338)+(.022,),Q(103,y*39,342)+(.010,)],k=.02,cut=True)
# ---------- nageoires
v_=lambda P,o:[(pz(v)-pz(o[1]),px(u)-px(o[0])) for u,v in P]
def imp(P,o,e,kk,fin,bord):lame(s,Q(o[0],0,o[1]),(0,0,1),(1,0,0),v_(P,o),e,kk,fin,bord)
imp([(498,222),(525,199),(556,163),(590,120),(622,86),(640,73),(649,75),(650,104),(655,142),(668,180),(688,206),(702,217),(690,222),(660,232),(580,235)],(600,215),.105,.10,.34,.16)
imp([(970,275),(985,262),(997,250),(1003,251),(1004,264),(1015,279),(1005,284),(985,290)],(992,275),.035,.04,.5,.05);s2=[(1004,338),(1018,354),(1031,370),(1037,370),(1038,354),(1050,343),(1035,336),(1015,330)]
lame(s,Q(1026,0,343),(0,0,-1),(1,0,0),[(pz(343)-pz(v),px(u)-px(1026)) for u,v in s2],.035,.04,.5,.05)
imp([(1085,297),(1118,276),(1155,234),(1200,192),(1255,150),(1320,117),(1378,103),(1384,107),(1371,120),(1366,130),(1330,163),(1286,210),(1246,258),(1222,300),(1224,340),(1240,390),(1262,440),(1278,466),(1276,476),(1250,466),(1205,430),(1158,378),(1120,342),(1085,329)],(1140,313),.085,.09,.40,.18)
s.chain([Q(1120,0,308)+(.13,.65),Q(1190,0,262)+(.105,.55),Q(1260,0,196)+(.075,.5),Q(1330,0,138)+(.045,.5),Q(1370,0,110)+(.020,.6)],k=.09)      # la colonne monte dans le lobe du haut
PO=Q(412,84,437);PU=(-.40,.76,-.51);PN=[(-.22,.56),(.10,.55),(.50,.49),(.95,.36),(1.42,.15),(1.88,-.13),(2.20,-.41),(2.30,-.545),(2.26,-.61),(2.12,-.60),(1.80,-.49),(1.40,-.42),(.98,-.42),(.60,-.52),(.32,-.66),(.18,-.64),(.05,-.50),(-.22,-.42)]
VO=Q(838,36,402);VU=(-.50,.42,-.76);VN=[(-.10,.24),(.08,.23),(.28,.13),(.46,-.03),(.54,-.14),(.52,-.18),(.36,-.17),(.18,-.22),(.08,-.26),(-.10,-.18)]
for y in deux:
    g=lambda q:(q[0],y*q[1],q[2]);lame(s,g(PO),g(PU),(1,0,.10),PN,.115,.11,.26,.22);lame(s,g(VO),g(VU),(1,0,0),VN,.045,.06,.4,.09);s.ell(tuple(A(*g(PO))+A(.10,-y*.12,.06)),(.50,.22,.24),k=.16)
# ---------- os (mêmes noms que l'ancien modèle pour la vitrine)
for n,a,c,p,r in(('torse',Q(500,0,335),Q(300,0,335),'',1.05),('tete',Q(262,0,325),Q(80,0,318),'torse',.60),('corps1',Q(540,0,335),Q(730,0,335),'torse',.98),('corps2',Q(730,0,335),Q(920,0,318),'corps1',.72),('corps3',Q(920,0,318),Q(1100,0,312),'corps2',.42),('caudale',Q(1110,0,312),Q(1290,0,300),'corps3',.55)):s.os(n,a,c,p,r)
s.os('machoire',ro(Q(212,0,398)),ro(Q(146,0,395)),'tete',.30);s.os('mandibule',ro(Q(220,56,404)),ro(Q(155,34,394)),'machoire',.24,True);s.os('joue',Q(215,66,350),Q(120,44,345),'tete',.27,True);s.os('gorge',Q(300,0,440),Q(250,0,432),'torse',.36)
d_=A(*PU)/np.linalg.norm(A(*PU));o_=A(*PO);s.os('pectorale',tuple(o_+d_*.05),tuple(o_+d_*2.1),'torse',.36,True)
SOM,MOY,FL,CLA,NO=A(.020,.027,.034),A(.050,.064,.074),A(.135,.158,.168),A(.700,.690,.650),A(.006,.007,.009)
CI=np.random.default_rng(5);SC=[(CI.uniform(250,900),CI.uniform(.52,.92),CI.uniform(-.8,.8),CI.uniform(18,46),CI.choice([-1,1])) for _ in range(20)]
def peau(V,N,mat):
    n_=len(V);x,y,z=V.T;gu=mat[:,0];pe=1-gu;u=1378-x/k;v=310-z/k;ay=np.abs(y)/k;n=lambda q,oc=3,gr=1:fbm(V*q,oc,gr);f1,f2,f3,f4=n(.6,4,1),n(2.2,4,5),n(8.,3,3),n(22.,2,9)
    ht,hb,hw=np.interp(u,U_,TT),np.interp(u,U_,BB),np.interp(u,U_,WW);h=np.clip((hb-v)/(hb-ht),-.6,1.6);hs=h+.0;lim=np.interp(u,[52,110,170,240,330,420,560,760,950,1100,1200],[.34,.36,.42,.50,.47,.44,.36,.40,.44,.46,.40])
    on=.22*(f1-.5)+.24*(f2-.5)+.07*(f3-.5);t=h-lim+on;c=np.broadcast_to(CLA,(n_,3)).copy();c=mel(c,FL,ss(-.030,.030,t));c=mel(c,MOY,ss(.02,.26,t+.10*(f2-.5)));c=mel(c,SOM,ss(.20,.62,t+.16*(f1-.5)))
    # nageoires : dessus sombre, dessous clair à bout sombre ; dos et queue sombres
    hd=lambda O,U,Vv:[((x-O[0])*w[0]+(np.abs(y)-O[1])*w[1]+(z-O[2])*w[2]) for w in(plan(O,U,Vv)[1:])]
    p,q_,_=hd(PO,PU,(1,0,.10));pec=ss(.02,.22,p)*ss(1.10,1.22,ay/np.maximum(hw,1)+ss(120,150,ay));ds=ss(-.12,.12,N[:,2]);cp=mel(np.broadcast_to(CLA*.95,(n_,3)),MOY*.9,ds);cp=mel(cp,SOM,ss(1.65,2.15,p+.3*(f2-.5)));c=mel(c,cp,pec)
    p2,_,_=hd(VO,VU,(1,0,0));pv=ss(.0,.10,p2)*ss(790,800,u)*ss(900,890,u)*ss(hb-6,hb+3,v);c=mel(c,mel(np.broadcast_to(CLA,(n_,3)),MOY,ss(-.2,.3,N[:,2]+.6*(p2-.25))),pv)
    dor=np.clip(ss(-2,6,ht-v)*(u>470)*(u<1060),0,1);cau=ss(1120,1160,u);c=mel(c,mel(np.broadcast_to(MOY,(n_,3)),SOM,ss(.3,.8,f1+.4*ss(200,90,v))),np.maximum(dor,cau));c=mel(c,FL*1.2,cau*ss(330,380,v)*.45);c=mel(c,CLA*.8,ss(-4,3,v-hb)*(u>1000)*(u<1060)*.6)
    # marbrures, cicatrices, pores du museau
    c=mel(c,SOM*.8,ss(.58,.72,n(3.4,3,41))*ss(-.02,.10,t)*.40*(1-pec));c=mel(c,FL*1.4,ss(.60,.72,n(5.5,3,33))*ss(.02,.2,t)*.30)
    for a,b,pt_,l,sg in SC:
        va=np.interp(a,U_,BB)-b*(np.interp(a,U_,BB)-np.interp(a,U_,TT));du,dv=u-a,v-va;r_=du*math.cos(pt_)+dv*math.sin(pt_);w_=-du*math.sin(pt_)+dv*math.cos(pt_)+.006*r_*r_;c=mel(c,FL*2.2,np.exp(-(w_/1.9)**2)*ss(l/2,l/2-8,np.abs(r_))*(np.sign(y)==sg)*.62*pe)
    po=ss(.74,.80,fbm(V*A(24,24,24),2,77))*ss(128,95,u);c=mel(c,NO,po*.55)
    ou=np.zeros(n_)
    for L_ in OUI:
        L=np.array(L_);uu=np.interp(v,L[:,1],L[:,0]);ou=np.maximum(ou,np.exp(-((u-uu-1.5)/2.0)**2)*ss(L[0,1]-6,L[0,1]+4,v)*ss(L[-1,1]+5,L[-1,1]-5,v))
    ou=ou*(ay>30);c=mel(c,NO,ou*.90)
    ey=np.hypot(u-139,v-314);c=mel(c,NO*1.4,np.exp(-(ey/11.5)**4)*.85*pe*(ay>30));c=mel(c,NO,np.exp(-(np.hypot((u-97)/6.5,(v-338)/3.6))**4)*.85*pe*(ay>20))
    c=c*(.74+.30*f2+.22*f3)[:,None];ro_=np.hypot((u-206)/72,ay/66);lv=mel(np.broadcast_to(A(.52,.16,.14),(n_,3)),(.16,.030,.028),ss(.62,.25,ro_));lv=mel(lv,A(.60,.27,.24),ss(.76,.86,ro_));c=mel(c,lv*(.8+.4*f2)[:,None],ss(.3,.7,gu))
    ry=pli((p*.25+q_)/.075,.20)*pec+pli((u*.7+v*.35)/7.,.20)*np.maximum(dor*ss(640,660,u+.0*v),ss(1200,1230,u));pg=pli((u+.35*v+10*f1)/13.,.12)*ss(400,425,v)*ss(300,320,u)*ss(420,395,u)*(1-pec)
    dep=(.0070*(f2-.5)+.0030*(f3-.5)-.0035*ry-.0050*pg)*pe-.010*ou;return c*(1-.12*np.clip(ry+pg,0,1))[:,None],dep.astype(np.float32),.16*pe,np.ones(n_)
finit(s,'megalodon',peau,5.25,OUT,H>.0200,lambda c:c[:,0]>px(245),tris=36000,rough=.46,relief=.0035,grain=(40.,90.),ombre=.16,iris=(.012,.011,.011),pupille=(1.,1.),dents=(.80,.76,.66),teteuv=2.2,cb=A(0,0,0),uvang=.70)
