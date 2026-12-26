# Meganeura monyi, 70 cm d'envergure. Ailes : contours et nervures principales relevés sur la planche de Brongniart 1893 (Commons), réseau de branches courbes et de petites nervures en travers refait dans le même style ; ni pointe colorée ni noeud, comme sur le fossile.
# Tête ronde, yeux énormes qui se touchent, mandibules dentées, pattes épineuses, thorax et abdomen de même épaisseur (Wikipédia, Meganeura et Meganisoptera, d'après des espèces voisines) ; allure générale d'après Meganeurites gracilipes. Couleurs et longueur du corps supposées.
import sys,os
OUTILS,OUT,TX=sys.argv[-3],sys.argv[-2],int(sys.argv[-1]);sys.path[:0]=[os.path.dirname(os.path.abspath(__file__)),OUTILS]
from pieces import *
a=Animal('meganeura');BRONZE,NOIR,JAUNE,OCRE=A(.060,.066,.024),A(.012,.012,.009),A(.56,.43,.085),A(.30,.19,.050)
for q in(('corps0',(0,0,.012),(.06,0,.01),''),('tete',(.07,0,.005),(.105,0,.003),'corps0'),('queue1',(-.02,0,.01),(-.12,0,.004),'corps0'),('queue2',(-.12,0,.004),(-.22,0,.003),'queue1'),('queue3',(-.22,0,.003),(-.31,0,.001),'queue2')):a.os(*q)
wq=chaine([-.31,-.22,-.12,-.03,.07],['queue3','queue2','queue1','corps0'])
# ---- ailes : tout est en pixels de la planche (0 à 997 le long de l'aile), puis ramené à .345 m
def I(P,dx=45):                                                              # courbe lisse passant par les points relevés
    q=np.array(P,float);q=np.vstack([q,q[-1]+(q[-1]-q[-2])*[1,.6]]);x=np.linspace(q[0,0],q[-1,0],600);y=np.interp(x,q[:,0],q[:,1]);k=np.exp(-(np.arange(-40,41)/16.)**2);k/=k.sum();z=np.convolve(np.pad(2*0+y,40,mode='reflect',reflect_type='odd'),k,'valid');return lambda X:np.interp(X,x-dx,z)
AV=dict(av=I([(45,262),(120,258),(200,255),(400,245),(600,235),(750,222),(860,219),(950,225),(1010,250),(1036,282),(1042,312)]),
 ar=I([(45,316),(52,345),(85,375),(110,410),(160,455),(210,485),(280,502),(350,497),(450,482),(550,470),(660,450),(760,420),(850,402),(930,380),(985,354),(1025,336),(1042,314)]),
 v=[I(q) for q in([(45,272),(200,267),(400,254),(600,241),(800,227),(950,234),(1025,272)],[(45,288),(200,283),(400,266),(600,249),(800,237),(940,248),(1030,300)],[(45,292),(200,297),(300,295),(420,288),(520,268),(640,256),(780,250),(900,270),(1000,320)],[(45,300),(200,297),(280,305),(330,310),(420,303),(560,292),(720,277),(850,290),(960,345)])],
 b=I([(45,305),(80,325),(150,334),(200,325),(260,335),(320,338),(400,322),(470,330),(560,360),(640,400),(720,440)]))
AR=dict(av=I([(45,500),(150,501),(300,518),(450,528),(650,532),(800,543),(900,560),(970,595),(1000,630),(1008,658)]),
 ar=I([(45,560),(50,600),(62,650),(80,705),(105,755),(160,800),(230,823),(310,827),(400,814),(520,806),(640,787),(750,770),(850,747),(930,717),(990,690),(1008,660)]),
 v=[I(q) for q in([(45,513),(300,530),(500,535),(700,539),(850,551),(960,592),(1000,640)],[(45,527),(300,542),(500,546),(700,548),(850,562),(940,592),(990,650)],[(45,530),(160,545),(300,553),(450,557),(600,556),(750,560),(870,592),(960,660)],[(45,535),(150,545),(240,565),(330,577),(480,577),(650,580),(800,612),(900,690)])],
 b=I([(45,548),(80,568),(150,580),(200,576),(270,595),(340,605),(400,605),(480,625),(570,670),(650,720),(720,770)]))
LX,SC=dict(av=997.,ar=963.),.345/997
def tirage(i,k):h=(np.asarray(i).astype(np.int64)*73856093^k*19349663)&0xffffffff;return ((h*2654435761&0xffffffff)>>16)/65535
def nervures(E,X,Y,base):                                                    # -> 0..1 : présence d'une nervure
    out=np.zeros(len(X));pr=lambda d,l,w=.9:np.clip((l+w-np.abs(d))/w,0,1);e=1.
    def trait(F,l):
        nonlocal out;d=(Y-F(X))/np.hypot(1,(F(X+4)-F(X-4))/8);out=np.maximum(out,pr(d,l))
    ep=np.interp(X,(0,300,1000),(4.6,3.4,2.0));out=np.maximum(out,pr(Y-E['av'](X),4.6));out=np.maximum(out,pr(Y-E['ar'](X),2.6))
    for i,F in enumerate(E['v']):trait(F,ep*(1.6 if i==0 else 1.1))
    trait(E['b'],ep*.85*ss(720,560,X))
    bas=lambda X:E['v'][3](X)+(E['b'](X)-E['v'][3](X))*ss(470,330,X)
    # entre les grandes nervures : petites nervures en travers
    L=[E['av'],*E['v'],bas]
    for i in range(5):m=(Y>L[i](X))&(Y<L[i+1](X))&((i>0)|(X>430));q=X/(12.5 if i else 10.)+.37*i;q=q+.22*(tirage(np.floor(q+.5),i)-.5);out=np.maximum(out,m*pr((q-np.round(q))*12.5,.55)*.85)
    # sous elles : branches courbes, et nervures en travers décalées d'un rang à l'autre
    C=lambda X:np.interp(X,(0,220,420,640,1000),(3.,5.5,14.,20.,18.));D=lambda X,Y:np.maximum(Y-bas(X),0.);PH=lambda X,Y:(X-C(X)*np.sqrt(D(X,Y))+5*np.sin(X/61.+Y/47.)+3*np.sin(X/23.-Y/31.))/17.;S=lambda X,Y:np.hypot(D(X,Y),C(X)*np.sqrt(D(X,Y))*.92)/11.
    f=PH(X,Y);gx,gy=PH(X+e,Y)-PH(X-e,Y),PH(X,Y+e)-PH(X,Y-e);g=np.hypot(gx,gy)/2+1e-6;m=(Y>bas(X))&(Y<E['ar'](X));out=np.maximum(out,m*pr((f-np.round(f))/g,1.15)*ss(.42,.22,g)*(.62+.38*(np.round(f)%3==0)));i=np.floor(f)
    s=S(X,Y);gs=np.hypot(S(X+e,Y)-S(X-e,Y),S(X,Y+e)-S(X,Y-e))/2+1e-6;j=s+.5*(i%2)+.35*tirage(i,7);out=np.maximum(out,m*pr((j-np.round(j))/gs,.5)*.88*ss(.42,.22,gs));return out
def aile(E,nom,R,beta,z0,sens):
    lx=LX[nom];d=A(math.sin(beta),math.cos(beta),0);f=A(math.cos(beta),-math.sin(beta),0);y0=float(E['v'][1](0.))
    def xy(u,v):X=lx*(1-(1-np.clip(u,0,1))**1.45);a_,b_=E['av'](X),E['ar'](X);return X,a_+(b_-a_)*v
    def pt(u,v):
        X,Y=xy(u,v);s,c=X*SC,-(Y-y0)*SC;w=np.clip((Y-E['av'](X))/60,0,1);z=z0+.055*s-.016*(s/.345)**2+.0016*np.sin(w*2*np.pi)*np.exp(-s/.22)-.05*np.maximum(-c,0)*(.4+s*1.6)+.0016*np.sin(np.maximum(-c,0)*170+s*38)*ss(.0,.03,-c)
        return np.array(R)+d*s[:,None]+f*c[:,None]+A(0,0,1)*(z-z0)[:,None]
    def peau(u,v,P,n):
        X,Y=xy(u,v);nv=nervures(E,X,Y,0);N1=fbm(P*14,3,3);t=X/lx;c=mel(np.broadcast_to(A(.20,.17,.090),(len(u),3)),A(.24,.095,.022),ss(.26,.0,t)*.85+.25*ss(.5,.7,N1));c=mel(c,A(.20,.18,.11),ss(.6,1.,t)*.6);c=mel(c,A(.40,.225,.065),np.clip(nv*1.6,0,1));am=.13+.32*ss(.20,.0,t)+.05*(N1-.5)+.12*ss(46,0,Y-E['av'](X));return c,.00028*nv,np.clip(np.maximum(am,.97*nv),0,1)
    a.piece(Nappe(pt,.345,.100,(.5,.4,(0,0,1))),26,9,sens+'_G',peau,sym=True,dens=1.,mat='aile',ombre=lambda u:.35+0*u)
a.os('aile1',(.040,.016,.024),(.10,.35,.040),'corps0',True);a.os('aile2',(-.008,.016,.020),(-.045,.34,.034),'corps0',True)
aile(AV,'av',(.040,.0145,.0275),math.radians(11),.0275,'aile1');aile(AR,'ar',(-.006,.0145,.0235),math.radians(-7),.0235,'aile2')
# ---- thorax, abdomen, tête
def grain(P,k):return fbm(P*42,4,k),fbm(P*150,3,k+3),fbm(P*520,2,k+6)
def p_tho(u,v,P,n):
    x,y,z=P.T;an=np.arctan2(np.abs(y),z-.008);N1,N2,N3=grain(P,5);c=mel(np.broadcast_to(BRONZE,(len(u),3)),NOIR,ss(.45,.65,N1)*.6);co=np.maximum.reduce([ss(.0030,.0016,np.abs(x-c0-.012*(an-1.4))) for c0 in(.050,.021,-.008)])*ss(.75,1.,an)
    ba=ss(.17,.10,np.abs(an-.42-2.*(x-.03)))*ss(-.012,.0,x)*ss(.0575,.055,x);la=ss(.0085,.0060,np.abs(x-.036-.012*(an-1.4)))*ss(.95,1.15,an)*ss(2.6,2.2,an);lb=ss(.0080,.0055,np.abs(x-.006-.012*(an-1.4)))*ss(.95,1.15,an)*ss(2.6,2.2,an);sp=ss(.0060,.0045,np.hypot(x+.020,np.abs(y)-.006))*(z>.0);pt=lambda cx,cy,rx,ry:ss(1.,.72,np.hypot((x-cx)/rx,(np.abs(y)-cy)/ry))*(z>.012);pla=np.maximum.reduce([pt(.030,.0,.0052,.0042),pt(.0165,.0052,.0055,.0036),pt(.0040,.0,.0050,.0044),pt(-.0085,.0050,.0050,.0034),pt(.0660,.0050,.0032,.0036)*1.])
    c=mel(c,JAUNE,np.maximum.reduce([ba*ss(.028,.034,x),la,lb,sp,pla])*.92);c=mel(c,NOIR,co*.9);po=ss(.25,.75,np.sin(np.arctan2(y,z)*60+N1*20)*np.sin(x*2600));return mel(c,OCRE,po*.12)*(.62+.76*N2)[:,None]*(.85+.3*N3)[:,None],-.0008*co+.0013*pla+.00045*(N2-.5)+.0003*(N3-.5)
a.piece(Tube([(.074,0,.005,0,0),(.0735,0,.005,.0070,.0075),(.0685,0,.0060,.0118,.0128),(.0615,0,.0068,.0122,.0138),(.0585,0,.0072,.0112,.0128),(.0555,0,.0078,.0150,.0172),(.048,0,.0088,.0205,.0242),(.034,0,.0095,.0235,.0285),(.010,0,.0095,.0245,.0290),(-.012,0,.0075,.0210,.0245),(-.028,0,.0060,.0160,.0178),(-.038,0,.0050,.0140,.0148),(-.0385,0,.005,0,0)],prof=lambda u,th,C:1+.030*np.cos(C[:,0]*330)*np.abs(np.cos(th))),30,24,lambda u,P:wq(P[:,0]),p_tho,dens=1.5)
B0,SG=-.034,.0282                                                            # abdomen : dix anneaux
def p_abd(u,v,P,n):
    x,y,z=P.T;q=(B0-x)/SG;i=np.floor(q);t=q-i;an=np.arctan2(np.abs(y),z-.003);N1,N2,N3=grain(P,11);c=mel(np.broadcast_to(BRONZE*.8,(len(u),3)),NOIR,ss(.40,.62,N1)*.7);cr=ss(.050,.015,np.minimum(t,1-t));car=ss(.10,.03,np.abs(an))*.8
    s1=ss(1.,.55,np.hypot((t-.32)/.17,(an-.62)/.38));s2=ss(1.,.55,np.hypot((t-.80)/.12,(an-.50)/.32));lat=ss(1.,.6,np.hypot((t-.5)/.36,(an-1.75)/.22));c=mel(c,JAUNE,np.maximum.reduce([s1*(i<9),s2,lat*.8])*.92*(1-.5*ss(6,10,q)));c=mel(c,NOIR,np.maximum(cr,car));c=mel(c,OCRE,ss(2.2,2.7,an)*.6);return c*(.62+.76*N2)[:,None]*(.85+.3*N3)[:,None],-.0008*cr+.0004*(N2-.5)+.00025*(N3-.5)
def pr_abd(u,th,C):t=((B0-C[:,0])/SG)%1;return 1+.055*np.sin(np.pi*np.clip(t,0,1))**.6-.045
a.piece(Tube([(-.030,0,.005,0,0),(-.0302,0,.005,.0135,.0142),(-.055,0,.0045,.0150,.0150),(-.10,0,.0040,.0142,.0145),(-.17,0,.0032,.0146,.0142),(-.24,0,.0024,.0138,.0130),(-.29,0,.0015,.0112,.0105),(-.311,0,.0010,.0080,.0075),(-.3165,0,.0008,.0040,.0040),(-.317,0,.0008,0,0)],prof=pr_abd),np.unique(np.r_[0,np.clip([(k+p)/10.15+.012 for k in range(10) for p in(.0,.04,.25,.6,.95)],0,1),.985,.995,1]),18,lambda u,P:wq(P[:,0]),p_abd,dens=1.4)
def p_noir(u,v,P,n):N2=fbm(P*220,3,40);return mel(np.broadcast_to(NOIR*1.6,(len(u),3)),OCRE,.18*ss(.5,.8,N2)+.25*ss(.3,1.,n[:,2]))*(.7+.6*N2)[:,None],.0002*(N2-.5)
a.piece(Tube([(-.309,.0040,.002,.0022,.0020),(-.322,.0068,.0035,.0024,.0020),(-.340,.0095,.0030,.0019,.0016),(-.356,.0085,.0005,.0010,.0009),(-.3565,.0084,.0004,0,0)],large=(0,1,0)),9,6,'queue3',p_noir,sym=True)
def p_tete(u,v,P,n):
    x,y,z=P.T;N1,N2,N3=grain(P,21);c=mel(np.broadcast_to(BRONZE,(len(u),3)),JAUNE,ss(.092,.098,x)*ss(.004,-.002,np.abs(z+.0035)-.0055)*.9);c=mel(c,NOIR,ss(.0012,.0004,np.abs(z+.0035))*(x>.09)*.8*ss(.1072,.1055,x)+ss(.0905,.086,x)*.5);bo=ss(.03,.16,1-u);return c*(1+.7*(N2-.5)*bo)[:,None],.0004*(N2-.5)*bo
a.piece(Tube([(.073,0,.004,0,0),(.0735,0,.004,.0085,.0085),(.080,0,.004,.0150,.0140),(.089,0,.003,.0165,.0150),(.098,0,.0005,.0130,.0128),(.1045,0,-.0020,.0085,.0090),(.1078,0,-.0030,.0040,.0045),(.1082,0,-.0030,0,0)],ex=2.2),18,20,'tete',p_tete,dens=1.7,ombre=lambda u:ss(.0,.14,np.minimum(u,1-u)))
EY,DY=A(.0900,.0112,.0088),A(.34,.62,.50);DY/=np.linalg.norm(DY)
def p_oeil(u,v,P,n):
    d,_=centres(P*1150,5,.7);b=ss(.60,.15,d);h=ss(-.5,.9,n[:,2]);c=mel(mel(np.broadcast_to(A(.050,.030,.010),(len(u),3)),A(.21,.125,.025),h),A(.40,.30,.08),ss(.55,1.,h)*.45);bd=ss(.4,1.,np.sin(P[:,2]*900+P[:,0]*260))*.30;po=ss(0,.12,np.minimum(u,1-u));return mel(c,NOIR,bd)*(1-.34*(1-b)*po)[:,None],.00007*b*po
a.piece(Tube([(*(EY+DY*.0132*k),*(np.array([.0158,.0142])*math.sqrt(max(0,1-k*k)))) for k in np.sin(np.linspace(-1,1,17)*math.pi/2)],large=(1,0,0)),16,24,'tete',p_oeil,sym=True,dens=2.6,mat='oeil',ombre=lambda u:ss(.0,.14,np.minimum(u,1-u)))
a.piece(Tube([(.1015,.0058,.0085,.0016,.0016),(.108,.0085,.0125,.0013,.0013),(.120,.0125,.0165,.0008,.0008),(.138,.0175,.0175,.00045,.00045),(.1385,.0176,.0175,0,0)],large=(0,1,0)),9,5,'tete',p_noir,sym=True)
def p_man(u,v,P,n):return mel(np.broadcast_to(A(.17,.060,.020),(len(u),3)),NOIR,ss(.35,.9,u)),0*u
for Q in([(.1000,.0068,-.0090,.0040,.0034),(.1068,.0066,-.0118,.0032,.0027),(.1108,.0036,-.0140,.0018,.0016),(.1115,.0008,-.0148,0,0)],[(.1070,.0052,-.0122,.0014,.0013),(.1088,.0020,-.0118,0,0)],[(.1050,.0050,-.0135,.0014,.0013),(.1062,.0018,-.0150,0,0)]):a.piece(Tube(Q,large=(1,0,0)),7,7,'tete',p_man,sym=True,dens=1.4)
# ---- pattes : fémur, tibia et tarse épineux
def p_pat(u,v,P,n):N2=fbm(P*200,3,50);j=np.maximum(ss(.035,.01,np.abs(u-.40)),ss(.03,.01,np.abs(u-.74)));c=mel(np.broadcast_to(NOIR*2.2,(len(u),3)),OCRE,ss(.38,.10,u)*.55);return mel(c,JAUNE,j*.6)*(.7+.6*N2)[:,None],.0003*(N2-.5)
ep=None
for i,(x,dx,l,b) in enumerate(((.047,.066,.95,.050),(.035,.026,1.10,.060),(.013,-.048,1.30,.062))):
    o='patte%d'%i;a.os(o,(x+dx*.1,.014,-.012),(x+dx,.066*l,-.05),'corps0',True);Q=[(x,.0105,-.010,.0056),(x+dx*.10,.018*l,-.0145,.0054),(x+dx*.42,.038*l,-.0125,.0046),(x+dx*.70,.0545*l,-.0145,.0036),(x+dx*.80,.0590*l,-.0200,.0032),(x+dx*.95,.0650*l,-b*.62,.0027),(x+dx*1.05,.0685*l,-b*.92,.0021),(x+dx*1.20,.0735*l,-b*1.08,.0015),(x+dx*1.42,.0800*l,-b*1.12,.0011),(x+dx*1.52,.0815*l,-b*1.18,.0004),(x+dx*1.521,.0815*l,-b*1.181,0)]
    t=Tube([(*q[:3],q[3]*.84,q[3]*.84) for q in Q],large=(1,0,0));a.piece(t,24,7,o+'_G',p_pat,sym=True,dens=1.1)
    for k in range(9):
        for sg in(1,-1):e=.20+.078*k;c,ta=t.axe(np.array([e]));c=c[0];ta=ta[0]/np.linalg.norm(ta[0]);w=np.cross(ta,A(0,1,.2))*sg;w/=np.linalg.norm(w);n=w*.75+ta*.55+A(0,-.25,-.35);n/=np.linalg.norm(n);r=.0125*(1-.5*abs(e-.55)/.45);j=a.piece(Tube([(*(c[:3]+w*c[3]*.6),.0009,.0009),(*(c[:3]+w*c[3]*.6+n*r),0,0)],large=(0,1,0)),1,3,o+'_G',p_noir,sym=True,ile=ep);ep=j if ep is None else ep
fabrique(a,OUT,TX,rough=.46,tn=1024)
