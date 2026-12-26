# Anomalocaris canadensis. Comptes : 13 paires de grandes nageoires et 3 petites au cou, 14 articles par bras, 3 paires de lames à la queue, bouche à 3 grandes plaques
# (Daley et Edgecombe 2014, lu sur Wikipédia) ; plaques de la tête et bras d'après les schémas de Junnn11 (Commons). Couleurs et nervures supposées.
import sys,os
OUTILS,OUT,TX=sys.argv[-3],sys.argv[-2],int(sys.argv[-1]);sys.path[:0]=[os.path.dirname(os.path.abspath(__file__)),OUTILS]
from pieces import *
a=Animal('anomalocaris');NF=13;X=np.linspace(.232,-.462,NF);PAS=X[0]-X[1]
DOS,SOMBRE,VENTRE,FEU,NUIT=A(.285,.058,.034),A(.060,.014,.018),A(.56,.34,.19),A(.62,.215,.055),A(.026,.009,.018)
CO=[(-.585,0,.024,0,0),(-.575,0,.0235,.009,.008),(-.54,0,.020,.017,.014),(-.47,0,.013,.028,.023),(-.38,0,.008,.041,.032),(-.25,0,.009,.057,.043),(-.12,0,.013,.071,.053),(0,0,.016,.082,.060),(.10,0,.016,.085,.063),(.19,0,.013,.079,.061),(.26,0,.008,.065,.056),(.30,0,.004,.059,.053),(.335,0,.0,.060,.052),(.37,0,-.003,.050,.040),(.392,0,-.005,.030,.024),(.399,0,-.005,0,0)]
def seg(x):q=(X[0]+PAS*.62-x)/PAS;return q,q-np.floor(q),(q>0)&(q<NF)          # q : numéro du segment depuis la tête ; reste : 0 devant, 1 derrière
def annele(u,th,C):q,f,o=seg(C[:,0]);return 1+o*(.075*f**1.6-.02)*(.35+.65*ss(-.5,.3,np.sin(th)))
corps=Tube(CO,prof=annele);zb=lambda x:[float(np.interp(x,[c[0] for c in CO],[c[k] for c in CO])) for k in(2,3,4)]
us=[0,.004,.012];xs=[q[0] for q in CO];tx=corps.D[:,0]
for i in range(NF-1,-1,-1):
    for f in(.985,.7,.35,.015):us.append(float(np.interp(X[0]+PAS*.62-PAS*(i+f),tx,corps.S)))
us=np.unique(np.r_[us,np.interp([.285,.30,.315,.33,.345,.36,.372,.382,.390,.396],tx,corps.S),1])
def p_corps(u,v,P,n):
    x,y,z=P.T;q,f,o=seg(x);h=n[:,2];yn=np.abs(y)/(np.interp(x,tx,corps.D[:,3])+1e-4);N1,N2,N3=fbm(P*9,3,3),fbm(P*30,3,7),fbm(P*110,2,9);dos=ss(-.15,.35,h)
    c=np.broadcast_to(DOS,(len(u),3)).copy();marb=ss(.47,.60,fbm(P*A(13,17,17),4,11));c=mel(c,SOMBRE,np.maximum(ss(.35,.75,N1+.25*(h-.4))*.5,marb*.75)*dos);c=mel(c,FEU,ss(.60,.72,fbm(P*A(34,34,34),3,12))*dos*.45);c=mel(c,VENTRE,ss(.15,-.55,h+.25*(N2-.5))*.95);c=mel(c,FEU,o*dos*ss(.62,.90,f)*(1-ss(.93,.985,f))*.45*(.3+1.1*N2));c=mel(c,NUIT,o*(ss(.955,.99,f)+ss(.06,.0,f))*(.35+.6*dos))
    # lames des branchies : deux champs de fines lamelles par segment, séparés au milieu du dos
    ch=o*ss(.10,.16,yn)*ss(.74,.62,yn)*ss(.10,.2,f)*ss(.66,.56,f)*(h>.15);la=np.abs(np.sin(y*560+.5*N2));c=mel(c,NUIT,ch*(1-la)*.75);c=mel(c,A(.55,.20,.16),ch*la*.35)
    c=mouchete(c,P,125,NUIT,A(.80,.50,.27),3,dos*(1-ch));c*=(.66+.68*N2)[:,None]*(.8+.4*N3)[:,None];tache=ss(.60,.66,fbm(P*A(26,26,26),2,15))*dos*(1-ch);c=mel(c,NUIT,tache*.5)
    r=o*(-.0022*(ss(.965,1.,f)+ss(.045,.0,f)))+ch*la*.0016+.0018*(N2-.5)+.0011*(N3-.5)+.0007*np.sin(f*22+3*N2)*o*ss(.62,.7,f)*dos+.0012*ss(.62,.72,fbm(P*75,2,16))*dos*(1-ch);return c,r
wc=chaine([-.6,-.26,-.04,.18,.40],['corps3','corps2','corps1','corps0']);a.piece(corps,us,30,lambda u,P:wc(P[:,0]),p_corps,dens=1.25)
for i in range(4):a.os('corps%d'%i,(.4-.22*i,0,.01),(.18-.22*i,0,.01),'corps%d'%(i-1) if i else '')
a.os('tete',(.34,0,0),(.42,0,0),'corps0')
# nageoires : chacune glisse sous la suivante ; nervures dans la moitié avant
def nageoire(x,y0,z0,L,c,chute,fuite,ep=.0042,pente=.13):
    b=A(x,y0,z0);d=lambda t:b+A(-fuite*L*t**1.35,L*t*math.cos(chute*(.6+.5*t)),-L*t*math.sin(chute*(.6+.5*t)));return Tube([(*d(t),c*w,ep*e) for t,w,e in((0,.66,1.7),(.12,.80,1.5),(.3,.97,1.15),(.5,1.,.95),(.7,.86,.8),(.86,.58,.65),(.96,.27,.5),(1.,0,0))],large=(1,0,pente),ph=.5)
def p_nage(k):
    def peau(u,v,P,n):
        th=2*np.pi*(v+.5);c0=np.cos(th);haut=np.sign(n[:,2]);N2,N3=fbm(P*26,3,20+k),fbm(P*90,2,9);bord=1-np.sqrt(np.clip(1-c0*c0,0,1));nerv=ss(.35,.95,np.sin(u*92+1.6*c0))*ss(-.15,.25,c0)*ss(.03,.12,u)*ss(.97,.85,u);ray=np.abs(np.sin((c0*7+u*2.2)*3.1))
        c=np.broadcast_to(mel(DOS[None],FEU,np.array([.32]))[0],(len(u),3)).copy();c=mel(c,FEU,ss(.30,.85,u)*.32);c=mel(c,SOMBRE,np.maximum(ss(.30,.0,u)*.55,ss(.46,.62,fbm(P*A(15,15,15),3,11))*.6*(haut>0)));c=mel(c,NUIT,np.maximum(ss(.80,.97,np.abs(c0)),ss(.86,.985,u))*.85);c=mel(c,VENTRE,(haut<0)*.55);c=mel(c,NUIT,nerv*.42);t=ss(.60,.67,fbm(P*38,2,31+k))*ss(.2,.45,u);c=mel(c,A(.92,.55,.24),t*.55*(haut>0))
        c=mouchete(c,P,110,NUIT,A(.85,.52,.26),4,(haut>0)*.8);c*=(.66+.66*N2)[:,None]*(.85+.3*N3)[:,None];return c,nerv*.0014-.0007*(1-ray)*ss(.1,.4,u)*ss(.3,-.2,c0)+.0007*(N2-.5)+.0003*(N3-.5)
    return peau
def lobe(nom,x,y0,z0,L,c,chute,fuite,k,par,nu=13):
    t=nageoire(x,y0,z0,L,c,chute,fuite);m=t.axe(np.array([.45]))[0][0];e=t.axe(np.array([1.]))[0][0];a.os(nom,(x,y0+.012,z0),tuple(m[:3]),par,True);a.os(nom+'b',tuple(m[:3]),tuple(e[:3]),nom,True)
    def w(u,P):s2=ss(.30,.62,u);return {par:1-ss(.02,.16,u),nom+'_G':ss(.02,.16,u)*(1-s2),nom+'b_G':s2}
    a.piece(t,np.r_[0,.05,.12,.2,.3,.4,.5,.6,.7,.8,.88,.94,.98,1] if nu==13 else nu,14,w,p_nage(k),sym=True)
for i,x in enumerate(X):
    z,w,b=zb(x);f=1-i/12;L=.225*(math.sin(math.pi*(.26+.50*f))**1.1 if f<.75 else math.sin(math.pi*(.26+.50*.75))**1.1*(1-.55*(f-.75)))*(1 if i else .86);lobe('lobe%02d'%i,x,w*.80,z-b*.25,L,.0545*(.62+.38*min(1,L/.2)),.42,.62,i,'corps%d'%min(3,max(0,int((.4-x)/.22))))
for j,(x,L) in enumerate(((.262,.082),(.288,.066),(.312,.050))):
    z,w,b=zb(x);t=nageoire(x,w*.82,z-b*.2,L,.0165,.5,.55,.0032);a.piece(t,9,10,'corps0' if j<2 else 'tete',p_nage(20+j),sym=True)
# queue : trois paires de lames et un lobe au bout
def lame(p,q,c,cote,k,sym=True):
    p,q=A(*p),A(*q);m=lambda t:p+(q-p)*t+A(0,0,.016*math.sin(math.pi*t));t=Tube([(*m(t),c*w,.0036*e) for t,w,e in((0,.35,1.5),(.2,.62,1.3),(.45,.95,1.),(.7,1.,.8),(.88,.66,.6),(.97,.26,.4),(1.,0,0))],large=cote,ph=.5)
    def w(u,P):s2=ss(.05,.35,u);return {'corps3':1-s2,('eventail_G' if sym else 'corps3'):s2} if sym else {'corps3':np.ones(len(u))}
    a.piece(t,12,12,w,p_nage(k),sym=sym)
a.os('eventail',(-.50,.012,.02),(-.64,.08,.08),'corps3',True)
lame((-.500,.014,.017),(-.700,.150,.055),.034,(.15,.75,.65),40);lame((-.520,.011,.020),(-.735,.100,.110),.033,(.15,.6,.8),41);lame((-.540,.008,.024),(-.722,.047,.160),.030,(.15,.45,.9),42);lame((-.555,0,.022),(-.665,0,.030),.017,(0,1,0),43,False)
# tête : carapace ovale, plaques latérales, bouche en disque
def p_plaque(u,v,P,n):
    N2,N3=fbm(P*34,3,50),fbm(P*120,2,51);b=ss(.80,.90,u);c=np.broadcast_to(mel(DOS[None],SOMBRE,np.array([.35]))[0],(len(u),3)).copy();c=mel(c,FEU,(1-b)*ss(.45,.8,u)*.4);c=mel(c,NUIT,ss(.74,.80,u)*(1-ss(.84,.9,u))*.9);c=mouchete(c,P,130,NUIT,A(.80,.50,.27),6);c*=(.7+.6*N2)[:,None];return c,-.0018*ss(.75,.80,u)*(1-ss(.84,.89,u))+.0009*(N2-.5)+.0005*(N3-.5)
def bouclier(c,nrm,cote,ra,rb,h,os_,sym,k):                                  # disque bombé : l'axe du tube sort de la peau, le rebord est au bout
    c,nrm=A(*c),A(*nrm)/np.linalg.norm(nrm);t=Tube([(*(c+nrm*h*z),ra*r,rb*r) for r,z in((1.,-1.2),(1.02,-.2),(1.,.30),(.94,.55),(.86,.60),(.72,.80),(.45,1.0),(.2,1.08),(0,1.1))],large=cote);t.per=6.*max(ra,rb);t.L=1.15*max(ra,rb);t.S=np.linspace(0,1,len(t.S));a.piece(t,16,26,os_,k,sym=sym,dens=1.3)
def p_boucl(u,v,P,n):return p_plaque(1-u*.55-.02,v,P,n)
bouclier((.352,0,.046),(.36,0,.93),(0,1,0),.050,.040,.021,'tete',False,p_boucl);bouclier((.352,.050,-.008),(.20,.96,-.12),(1,0,.15),.036,.027,.013,'tete',True,p_boucl)
def p_bouche(u,v,P,n):
    ang=(v*360-90+720)%120;N2=fbm(P*60,3,60);g=np.minimum(ang,120-ang)<13;m=np.array([27.,43.,60.,77.,93.]);mo=np.abs(ang[:,None]-m).min(1)<6.2;fin=np.where(g,np.minimum(ang,120-ang)/13,np.where(mo,np.abs(ang[:,None]-m).min(1)/6.2,np.abs(((ang/3.3)%1)-.5)*2));lig=ss(.80,1.,fin);c=mel(np.broadcast_to(A(.50,.27,.15),(len(u),3)),A(.72,.50,.31),g*.75+mo*.3);c=mel(c,NUIT,lig*.85);tu=ss(.6,.68,fbm(P*170,2,61))*ss(.5,.62,u)*ss(.80,.72,u);c=mel(c,SOMBRE,tu*.6+ss(.80,.92,u));return c*(.75+.5*N2)[:,None],-.0016*lig+.0012*tu+.0006*(N2-.5)
t=Tube([(.318+dx,0,-.036-dz,.043*r,.043*r) for r,dz,dx in((.96,0,0),(1.,.012,0),(.96,.020,0),(.80,.025,0),(.55,.025,0),(.30,.022,0),(.20,.014,0),(.15,.0,0),(0,-.004,0))],large=(0,1,0));t.per=.27;t.L=.075;a.piece(t,20,48,'tete',p_bouche,dens=1.3)
# yeux pédonculés
def p_tige(u,v,P,n):N2=fbm(P*40,3,70);r=np.sin(u*46);return mel(np.broadcast_to(DOS,(len(u),3)),NUIT,ss(.3,1,r)*.5+.2*N2)*(.7+.6*N2)[:,None],.0011*r
a.piece(Tube([(.335,.030,.018,.022,.020),(.334,.062,.030,.0165,.015),(.334,.090,.041,.0155,.014),(.334,.112,.049,.020,.018)],large=(1,0,0)),10,14,'tete',p_tige,sym=True)
def boule(c,d,r,al=1.):c,d=A(*c),A(*d)/np.linalg.norm(d);z=np.linspace(-1,1,17);return Tube([(*(c+d*r*al*k),r*math.sqrt(max(0,1-k*k)),r*math.sqrt(max(0,1-k*k))) for k in np.sin(z*math.pi/2)],large=(1,0,0))
a.piece(boule((.334,.128,.056),(0,.94,.34),.036,.86),16,24,'tete',facettes((.085,.020,.018),(.42,.17,.05),430),sym=True,dens=1.3,mat='oeil')
# bras : 14 articles, aplatis, plus hauts que larges ; paires d'épines dessous, alternées, avec leurs petites pointes
NA=14;BR=[(.352,.026,-.018,.024,.030),(.400,.033,-.016,.026,.038),(.455,.043,-.014,.0245,.038),(.515,.053,-.020,.022,.034),(.575,.059,-.036,.0195,.030),(.630,.060,-.063,.0165,.0255),(.672,.056,-.100,.0135,.0205),(.690,.049,-.143,.0105,.0155),(.680,.042,-.180,.0075,.011),(.655,.037,-.203,.0045,.007),(.632,.034,-.208,0,0)]
def article(u,th,C):f=(u*NA)%1;return 1+.13*f**1.5-.05
bras=Tube(BR,large=(0,1,.12),prof=article);a.os('bras1',(.375,.030,-.016),(.515,.053,-.020),'tete',True);a.os('bras2',(.515,.053,-.020),(.645,.059,-.075),'bras1',True);a.os('bras3',(.645,.059,-.075),(.632,.034,-.208),'bras2',True)
UB=[np.interp(x,bras.D[:,0][:np.argmax(bras.D[:,0])],bras.S[:np.argmax(bras.D[:,0])]) for x in(.515,.645)];wb=chaine([0,UB[0],UB[1],1],['bras1_G','bras2_G','bras3_G'])
def wbras(u,P):d=wb(u);t=1-ss(.03,.13,u);return {**{k:z*(1-t) for k,z in d.items()},'tete':t}
def p_bras(u,v,P,n):
    f=(u*NA)%1;th=2*np.pi*(v-.25);bas=-np.sin(th);N1,N2,N3=fbm(P*16,3,80),fbm(P*45,3,81),fbm(P*140,2,82);mem=ss(.0,.35,bas)*ss(.30*(.3+bas),.0,np.minimum(f,1-f)-.02)
    c=np.broadcast_to(mel(DOS[None],SOMBRE,np.array([.30]))[0],(len(u),3)).copy();c=mel(c,SOMBRE,ss(.42,.62,N1)*.75);c=mel(c,FEU,ss(.55,.9,f)*(1-ss(.93,.98,f))*.42*(.3+1.1*N2)*ss(.4,-.2,bas));c=mel(c,NUIT,np.maximum(ss(.95,.99,f),ss(.05,.0,f))*.9);c=mel(c,NUIT,mem*.8);c=mel(c,VENTRE,ss(.55,.95,bas)*(1-mem)*.35);c=mel(c,NUIT,ss(.72,1.,u)*.5);c=mouchete(c,P,135,NUIT,A(.80,.50,.27),5);c*=(.66+.68*N2)[:,None]*(.8+.4*N3)[:,None]
    return c,-.0020*np.maximum(ss(.96,1.,f),ss(.04,.0,f))-.0014*mem+.0014*(N2-.5)+.0010*(N3-.5)+.0010*ss(.62,.72,fbm(P*95,2,83))
a.piece(bras,segs(NA),16,wbras,p_bras,sym=True,dens=1.7)
def p_epine(u,v,P,n):return mel(np.broadcast_to(A(.11,.024,.024),(len(u),3)),A(.62,.36,.20),ss(.25,1.,u)*.85),0*u
ile=None
def epine(p,d,l,r,cb,os_):
    global ile
    p,d,cb=A(*p),A(*d)/np.linalg.norm(d),A(*cb);t=Tube([(*(p+d*l*k+cb*l*k*k),r*w,r*w) for k,w in((-.1,1.05),(.25,.92),(.6,.6),(.88,.26),(1.,0))],large=(0,1,.01));j=a.piece(t,5,6,os_,p_epine,sym=True,dens=1.5,ile=ile);ile=j if ile is None else ile
q,t,Wd,N=bras.repere((np.arange(NA)+.55)/NA);osb=lambda u:max((z[0],n) for n,z in wb(np.array([u])).items())[1]
for i in range(1,NA):
    u=(i+.55)/NA;l=(.056 if i%2 else .036)*(1-.55*(i/NA)**1.5)*(1.12 if i==3 else 1);o=osb(u)
    for sd in(-1,1):
        p=q[i,:3]-N[i]*q[i,4]*.90+Wd[i]*sd*q[i,3]*.38;d=-N[i]+Wd[i]*sd*.22+t[i]*.30;d/=np.linalg.norm(d);epine(p,d,l,.0050*(1-.45*i/NA),t[i]*.16,o)
        if i<11:
            for k,av in((.42,1),(.50,-1)):epine(p+d*l*k,d*.55+t[i]*av*.8,l*.34,.0022,(0,0,0),o)
    if i>8:epine(q[i,:3]+N[i]*q[i,4]*.9,N[i]*.8+t[i]*.9,.017,.0030,t[i]*.2,o)
fabrique(a,OUT,TX,rough=.52,tn=TX)
