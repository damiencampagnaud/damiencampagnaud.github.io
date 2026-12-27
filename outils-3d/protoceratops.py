# Protoceratops andrewsi, 2 m. Proportions : squelette dessiné (Commons, CC BY 4.0) ; crâne : mâle adulte dessiné (Commons, CC BY 4.0), AMNH 6414, 6466 et holotype vu de dessus ; mains et pieds : planches de l'étude du spécimen ZPAL MgD-II/3 (PeerJ 2019, CC BY 4.0).
# Tête très large aux joues, museau haut et étroit, petite bosse sur le nez mais pas de corne, bec crochu, grande collerette mince à deux ouvertures (cachées sous la peau) ; queue haute et aplatie, à cause des longues épines de ses vertèbres. Cinq doigts devant, quatre orteils derrière.
# Couleurs, écailles et chairs : des choix (tête bleue et ocre inspirée des agames, lézards de désert actuels).
import sys,os
OUTILS,OUT,H=sys.argv[-3],sys.argv[-2],float(sys.argv[-1]);sys.path[:0]=[os.path.dirname(os.path.abspath(__file__)),OUTILS]
from bipede import *
F=.235;U=.50;s=Bete(-.06,2.09,.30,-.015,.98,H,U);deux=(1,-1);PLAQ,CORNE=(0,1,0),(0,0,1)
corps=[(0,.452,.440,.007),(.076,.514,.458,.013),(.182,.578,.479,.020),(.288,.649,.522,.027),(.377,.702,.540,.034),(.438,.723,.550,.041),(.518,.720,.555,.051),(.589,.710,.550,.064),(.677,.709,.515,.086),(.748,.723,.462,.112),(.819,.750,.395,.140),(.907,.773,.361,.164),(.995,.789,.346,.180),(1.084,.797,.342,.186),(1.172,.790,.342,.182),(1.261,.762,.352,.168),(1.349,.727,.380,.146),(1.437,.695,.400,.124),(1.526,.679,.405,.106),(1.593,.678,.405,.096)]
s.chain([tb(*p) for p in corps],k=.022,n=6);Q=axe([(x,0,(t+b)/2,(t-b)/2) for x,t,b,w in corps],8)
for y in deux:
    s.chain([(x,y*w*.42,zt-.050,.042) for x,zt,w in((1.50,.679,.106),(1.35,.727,.146),(1.17,.790,.182),(1.0,.789,.180),(.83,.752,.145),(.70,.712,.10))],k=.03)                    # muscles du dos
    s.chain([(1.12,y*.128,.60,.080),(.98,y*.138,.59,.100),(.83,y*.096,.580,.074),(.70,y*.052,.585,.044),(.56,y*.026,.61,.026)],k=.04)                                            # hanche, muscle de la queue
    s.chain([(1.27,y*.128,.655,.040),(1.37,y*.128,.575,.052),(1.45,y*.098,.480,.058)],k=.035);s.ell((1.47,y*.050,.44),(.050,.045,.045),k=.035)                                     # omoplate, poitrine
ARG,ARD=((1.03,.115,.62),(1.150,.158,.400),(.900,.150,.205)),((1.03,-.115,.62),(1.080,-.158,.385),(.790,-.150,.205))
AVG,AVD=((1.42,.108,.475),(1.330,.158,.275),(1.440,.150,.100)),((1.42,-.108,.475),(1.305,-.158,.285),(1.345,-.150,.100))
RP,RA=[.122,.112,.070,.057,.034,.029],[.080,.066,.048,.041,.029,.027]
for P,b,cap,co in((ARG,(.965,.152,.030),.10,'_G'),(ARD,(.855,-.152,.030),-.10,'_D')):patte(s,*P,b,RP,.026,cap,((-30,.082,.0150,.034),(-9,.112,.0165,.038),(11,.116,.0165,.038),(32,.094,.0150,.034)),co)
for P,b,cap,co in((AVG,(1.468,.152,.026),.22,'_G'),(AVD,(1.373,-.152,.026),-.22,'_D')):
    n0=len(s.griffes);patte(s,*P,b,RA,.026,cap,((-44,.055,.0130,.026),(-21,.074,.0145,.030),(2,.080,.0145,.030),(26,.058,.0130,.0),(52,.044,.0115,.0)),co);s.griffes[n0:]=[('main'+co,*g[1:]) for g in s.griffes[n0:] if g[3]>0]
# ---------- crâne (1 = du bout du bec à l'articulation de la mâchoire), mesuré sur le dessin du mâle adulte
t=Tete(s,(1.648,0,.424),.355,.22,.055,(.02,-.08));L=t.L
X=(.0,.10,.20,.30,.42,.55,.68,.80,.88,.93);TO=(.730,.735,.705,.665,.668,.690,.615,.535,.450,.360);WI=(.285,.300,.290,.262,.222,.182,.146,.110,.080,.052);LI=(-.050,-.026,-.004,.006,.008,.006,.006,.010,.010,.006)
t.machoires(X,TO,WI,LI,[(-.02,-.060,-.180,.190),(.10,-.036,-.245,.215),(.22,-.012,-.285,.205),(.36,-.004,-.290,.176),(.50,.000,-.268,.146),(.64,.006,-.224,.114),(.76,.014,-.165,.082),(.85,.016,-.108,.054),(.895,.012,-.066,.032)])
a_,n_,o_,SA=A(-.695,.720),A(.720,.695),A(-.03,.715),1.45          # collerette : axe, dessus, attache, creux en selle
PH,RH=np.radians((0,14,30,55,90,115,135,150,180)),(.385,.420,.490,.560,.525,.500,.450,.410,.370)
def selle(p,y):w=ss(.10,.55,p);return w*SA*y*y+(1-w)*.95*(np.sqrt(y*y+.012)-.1095),w
def coll(x,y,z):                                                 # -> distance au bord, hauteur au-dessus de la selle, place du centre (0) au bord (1), ouverture
    dx,dz=x-o_[0],z-o_[1];p,h=a_[0]*dx+a_[1]*dz,n_[0]*dx+n_[1]*dz;y=np.abs(y);f,w=selle(p,y);g=w*2*SA*y+(1-w)*.95*y/np.sqrt(y*y+.012);ph=np.arctan2(y,p-.30);r=np.hypot(y,p-.30);R=np.interp(ph,PH,RH)*(1+.010*np.cos(ph*22))
    q=r/R;tr=np.exp(-(np.hypot((p-.43)/.165,(y-.235)/.165))**4);h=h+f+.030*tr;return r-R,h/np.sqrt(1+g*g),q,tr,p
def pc(p,y,h):v=o_+a_*p+n_*(h-float(selle(np.array([p]),np.array([y]))[0][0]));return v[0],y,v[1]
co_=np.array([t.w(a,b,c) for a in(-1.05,.15) for b in(-.75,.75) for c in(-.05,1.40)]);I=[slice(*np.searchsorted(s.ax[i],(co_[:,i].min(),co_[:,i].max()))) for i in range(3)];G=np.meshgrid(*[s.ax[i][I[i]] for i in range(3)],indexing='ij')
d,h,q,tr,pp_=coll(*t.loc(np.stack([e.ravel() for e in G],1).astype(np.float32)));ep=(.036-.010*ss(.2,.8,q)+.016*ss(.80,.95,q)-.006*tr)*np.sqrt(np.clip(1-np.clip(q,0,1.2)**12,.06,1));s.mix(tuple(I),(np.maximum(np.abs(h)-ep,d*.75)*L).reshape(G[0].shape).astype(np.float32),.040,PLAQ)
t.ch([(*pc(p,0,.012),r) for p,r in((-.02,.050),(.15,.040),(.35,.030),(.55,.022),(.66,.012))],PLAQ,.04,6)      # arête du milieu de la collerette
for y in deux:
    t.ch([(.30,y*.225,.33,.090),(.18,y*.300,.23,.090),(.09,y*.360,.10,.076),(.045,y*.405,-.005,.052)],k=.075);t.ch([(.10,y*.31,.42,.080),(.0,y*.33,.46,.075),(-.14,y*.36,.52,.055)],k=.08)      # joue évasée, tempe
    t.ch([(.052,y*.392,.010,.050),(.036,y*.432,-.045,.034),(.022,y*.462,-.095,.010)],CORNE,.014,7)                                      # pointe de la joue
    t.ch([(.02,y*.235,.15,.120),(.16,y*.240,.05,.105),(.32,y*.215,.030,.080),(.48,y*.165,.040,.052)],k=.08)                                # joue charnue
    t.ch([(.120,y*.185,.640,.070),(.235,y*.200,.665,.066),(.350,y*.175,.625,.052)],k=.06);t.ch([(.140,y*.232,.650,.034),(.235,y*.254,.660,.034),(.325,y*.236,.630,.027),(.385,y*.205,.600,.018)],k=.036)      # arcade
    t.ch([(.44,y*.050,.655,.055),(.535,y*.055,.682,.052),(.62,y*.050,.640,.042)],k=.05)                                                   # double bosse du nez
    t.el((.420,y*.232,.330),(.075,.030,.130),k=.06,cut=True);t.ch([(.775,y*.150,.330,.026),(.800,y*.138,.395,.032),(.782,y*.142,.452,.022)],k=.018,cut=True)               # creux devant l'oeil, narine haute
    t.ch([(x,y*t.lw(x)*.78,t.lz(x)-.040,.036) for x in(.14,.24,.36,.50,.62,.72,.80)]+[(.858,y*.026,-.020,.032)],k=.026,bas=True)              # lèvre du bas
t.ch([(.840,0,.375,.105,.70),(.915,0,.270,.092,.56),(.962,0,.150,.066,.52),(.978,0,.045,.044,.52),(.972,0,-.035,.024,.56),(.960,0,-.085,.008)],CORNE,.030,7)      # bec crochu
t.ch([(.700,0,-.052,.060,1.1),(.780,0,-.050,.062,1.1),(.860,0,-.026,.048,.9),(.915,0,.004,.028,.8),(.935,0,.024,.008)],CORNE,.022,6,bas=True)      # bec du bas
t.nar=(.790,.128,.392,.046);t.ore=(-.055,.300,.300,.020);t.oeil(.240,.262,.545,.062);t.dents([],[],.02,.008)
s.chain([(*t.w(.36,0,-.150),.095*L,1.5),(*t.w(.12,0,-.10),.165*L,1.4),(*t.w(-.10,0,.05),.250*L,1.05),(*t.w(-.30,0,.20),.300*L,.95),(1.47,0,.545,.125,.86)],k=.09*L)      # gorge et nuque
# ---------- os
for n in(('bassin',(.93,0,.60),(1.15,0,.60),'',.20),('torse',(1.15,0,.60),(1.46,0,.56),'bassin',.20),('queue1',(.83,0,.60),(.60,0,.63),'bassin',.14),('queue2',(.60,0,.63),(.34,0,.60),'queue1',.10),('queue3',(.34,0,.60),(.02,0,.45),'queue2',.08),('cou1',(1.48,0,.55),(1.57,0,.54),'torse',.14),('cou2',(1.57,0,.54),(1.66,0,.53),'cou1',.12)):s.os(*n)
s.os('tete',tuple(t.w(.02,0,.30)),tuple(t.w(.90,0,.26)),'cou2',.42*L)
s.os('machoire',tuple(t.w(.06,0,-.12)),tuple(t.w(.86,0,-.06,True)),'tete',.13*L);s.os('mandibule',tuple(t.w(.14,.17,-.070,True)),tuple(t.w(.86,.05,-.040,True)),'machoire',.130*L,True);s.os('joue',tuple(t.w(.08,.24,.15)),tuple(t.w(.90,.08,.13)),'tete',.150*L,True)
s.os('collerette',tuple(t.w(*pc(.08,0,0))),tuple(t.w(*pc(.62,0,.03))),'tete',.22*L);s.os('bouclier',tuple(t.w(*pc(.05,.28,0))),tuple(t.w(*pc(.60,.36,0))),'tete',.26*L,True)
for g,P,noms,pa,r,b in(('_G',AVG,('bras','avantbras','main'),'torse',(.075,.050,.045),(1.468,.152,.026)),('_D',AVD,('bras','avantbras','main'),'torse',(.075,.050,.045),(1.373,-.152,.026)),('_G',ARG,('cuisse','jambe','pied'),'bassin',(.115,.062,.045),(.965,.152,.030)),('_D',ARD,('cuisse','jambe','pied'),'bassin',(.115,.062,.045),(.855,-.152,.030))):
    a,b0,c=P;s.os(noms[0]+g,a,b0,pa,r[0]);s.os(noms[1]+g,b0,c,noms[0]+g,r[1]);s.os(noms[2]+g,c,b,noms[1]+g,r[2])
    if noms[2]=='pied':s.os('orteils'+g,b,(b[0]+.10,b[1],.015),'pied'+g,.05)
C=((.560,.360,.165),(.170,.085,.036),(.070,.030,.015),(.500,.230,.080),(.780,.640,.430));base=peau(s,t,Q,C,dict(c0=.90,c1=.48,ecaille=.020,cou=.06,museau=0.,plis=.9,bande=.235,bfin=.86,tpatte=.8))
OCRE,NUIT,BLEU,CREME=A(.560,.330,.085),A(.040,.030,.030),A(.040,.170,.230),A(.700,.560,.340)
def peau_(V,N,mat):
    gu,ca,co=mat.T;co=np.clip(co,0,1);c,dep,e,f=base(V,N,np.stack([gu,0*gu,0*gu],1));lx,ly,lz=t.loc(V);n=lambda q,o=3,g=1:fbm(V*q/F,o,g);f1,f2=n(7,3,61),n(24,3,62);ay=np.abs(ly);cp=(1-np.clip(ca*1.4,0,1))*(1-co)*(1-gu);x,y,z=V.T;m=lambda q,k:np.broadcast_to(q,(len(V),3))*1.
    te=ss(-.12,.0,lx)*ss(-.5,-.3,lz);fl=cp*(1-te)*ss(.16,.24,z)*ss(.30,.40,z+.05*(f1-.5));d1,t1=centres(V/.0165,23,.75);b1=ss(.56,.22,d1);dep=dep+.0021*b1*cp*(1-te)*(.35+.65*fl);c=c*(1-.34*(1-b1)*fl)[:,None]                    # petites écailles en mosaïque
    d2,t2=centres(V/.062,31,.6);g2=(t2>.25)*fl*ss(.05,.35,x);dep=dep+.0034*ss(.30,.20,d2)*g2;c=mel(c,A(.60,.42,.22)*(.7+.6*f2)[:,None],g2*ss(.30,.22,d2)*.55)                                                          # écailles plus grandes, dispersées
    lg=ss(.36,.29,z)*(1-te)*cp*(x<1.6);c=mel(c,A(.300,.165,.072)*(.7+.6*f2)[:,None],lg*.62);w=ss(.45,.85,.5+.5*np.cos(2*np.pi*(z+.022*(f1-.5))/.062))*ss(.05,.09,z);c=mel(c,A(*C[2])*(.7+.8*f2)[:,None],lg*w*.72);c=c*(1-.25*(1-b1)*lg)[:,None];dep=dep+.0010*b1*lg      # pattes rayées
    # face : bleu sur le museau et autour de l'oeil, ocre sur la joue
    lh=np.interp(lx,t.X,t.TO);fa=te*cp;c=mel(c,OCRE*(.75+.5*f2)[:,None],fa*ss(-.10,.06,lz)*.70);k=ss(.10,.24,lz-.42*(lx-.30)+.16*(f1-.5))*ss(.14,.30,lx+.10*(f1-.5));c=mel(c,BLEU*(.65+.8*f2)[:,None],fa*k*.80);c=mel(c,NUIT*(.7+.8*f2)[:,None],fa*ss(.86,1.02,lz/lh+.10*(f1-.5))*.55)
    ex,ey,ez,er=t.ye;c=mel(c,NUIT*1.3,fa*np.exp(-(np.hypot((lx-ex)/1.55,(lz-ez)/1.35)/er)**4)*.75);c=mel(c,CREME*(.7+.5*f2)[:,None],fa*ss(.10,.03,np.abs(lz-(.235+.10*(lx-.2)))+.05*(f1-.5))*ss(.62,.45,lx)*ss(.02,.12,lx)*.45)
    # collerette : deux grandes taches bleues cernées de sombre sur les ouvertures, rayons bruns, bord clair
    d,h,q,tr,p=coll(lx,ly,lz);ca=ca*ss(.115,.085,np.abs(h))*ss(1.18,1.08,q);av=ss(-.2,.4,h/.04);ph=np.arctan2(ay,p-.30);k=mel(m(A(*C[0]),0),OCRE,av*ss(.05,.32,q)*.9);ra=ss(.35,.80,.5+.5*np.cos(ph*9+1.2*(f1-.5)))*ss(.62,.80,q);k=mel(k,A(.150,.062,.024),av*ra*.75)
    r_=np.hypot((p-.43)/.185,(ay-.235)/.180)+.28*(f1-.5);k=mel(k,NUIT*1.2,av*ss(1.30,1.10,r_)*.92);k=mel(k,mel(m(BLEU*2.1,0),BLEU*.8,ss(.2,1.,r_)),av*ss(1.03,.88,r_)*.95);k=mel(k,CREME,av*ss(.92,.98,q)*.8);k=mel(k,A(.150,.085,.045),(1-av)*.6)
    vn=np.abs(n(5.5,4,71)-.5);dep=dep*(1-.8*ca)-ca*.0018*ss(.030,.0,vn)*av+ca*.0010*(f2-.5);d3,_=centres(V/.0125,37,.75);b3=ss(.56,.24,d3);dep=dep+.0011*b3*ca;k=k*((.70+.60*f2)*(1-.25*(1-b3)))[:,None];c=c*(1-ca[:,None])+k*ca[:,None]
    # bec, pointes des joues, griffes
    st=pli((ay*.3+f1*.25+lx*.5+lz*.2)/.030,.2);kc=mel(m(A(.115,.085,.058),0),A(.40,.30,.18),ss(.25,.05,lx));dep=dep*(1-co)+co*(.0014*(f2-.5)-.0008*st);c=c*(1-co[:,None])+(kc*(.72+.55*f2)[:,None])*co[:,None]
    bec=np.maximum(ss(.855,.895,lx+.10*(.12-lz)+.03*(f2-.5))*(lz<.44)*(lz>-.03),ss(.690,.735,lx-.15*(lz+.09))*(lz<=-.0))*(1-gu)*(lx>.6);c=mel(c,A(.100,.075,.052)*(.65+.7*f2)[:,None],bec*.92);dep=dep*(1-.85*bec);c=mel(c,(.018,.013,.010),np.exp(-((np.hypot((lx-t.nar[0])/.6,(lz-t.nar[2])/1.35)+0*ay)/t.nar[3])**4)*.90*(lx>.7))
    dj,tj=centres(V/.0115,29,.75);bj=ss(.55,.22,dj)*te*cp*(1-bec);dep=dep+.0011*bj;c=c*(1-.25*(1-ss(.55,.22,dj))*te*cp*(1-bec))[:,None]
    return c,dep,e*(1-.5*ca)*(1-.85*co)*(1-.85*bec),f*(1-ca)
def tete_(c):
    x,y,z=t.loc(c);d,h,q,_,_=coll(x,y,z);return ((x>.02)&(z>-.36)&~((x>.10)&(z<-.012-.13*(x-.05))))|((h>-.004)&(h<.22)&(q<1.8)&(x>-1.1)&(z>.35))
finit(s,'protoceratops',peau_,1.0,OUT,H>.0050,tete_,tris=34000,rough=.76,relief=.0010,grain=(320.,560.),iris=(.55,.30,.05),pupille=(1.1,.9),teteuv=1.7,cb=A(-.05,0,0))
