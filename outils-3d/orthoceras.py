# Orthoceras, 20 cm en tout (taille supposée). Coquille : cône droit très mince, fin réseau de lignes, léger étranglement au milieu de la dernière loge (Wikipédia) ;
# proportions d'après les photos de Commons (musée d'histoire naturelle d'Estonie, n° 171543 ; Houston DSC01659). Tête, dix bras, yeux, entonnoir et couleurs supposés : seule la coquille est connue.
import sys,os
OUTILS,OUT,TX=sys.argv[-3],sys.argv[-2],int(sys.argv[-1]);sys.path[:0]=[os.path.dirname(os.path.abspath(__file__)),OUTILS]
from pieces import *
K=1/20;a=Animal('orthoceras');H=np.random.default_rng(5)
CREME,OCRE,ROUX,BRUN,NUIT=A(.62,.50,.33),A(.44,.27,.12),A(.29,.095,.040),A(.12,.045,.025),A(.030,.014,.012)
CHAIR,PALE,SOMBRE=A(.42,.135,.070),A(.66,.42,.28),A(.15,.035,.028)
T=lambda st,**k:Tube([tuple(c*K for c in q) for q in st],**k)
# ---- coquille : pointe en x=-10, ouverture en x=4.6
XO=4.6;ray=lambda x:.98*np.clip((x+10)/(XO+10),0,1)**.80*(1-.045*np.exp(-((x-2.7)/.55)**2))+.018*ss(XO-.5,XO,x)
xs=np.r_[-10,-9.98,-9.93,-9.8,-9.5,-9,-8,-6.5,-5,-3.5,-2,-.5,.8,1.6,2.2,2.7,3.2,3.8,4.2,4.45,XO]
co=[(x,0,0,(0 if x==-10 else float(ray(x))),(0 if x==-10 else float(ray(x)))) for x in xs]+[(XO+.035,0,0,.955,.955),(XO+.05,0,0,.90,.90),(XO+.055,0,0,.80,.80),(XO+.056,0,0,0,0)]
def p_coq(u,v,P,n):
    P=P/K;x,y,z=P.T;an=np.arctan2(z,y);N1,N2,N3=fbm(P*A(.7,1.4,1.4),4,3),fbm(P*5,3,8),fbm(P*17,2,9);dos=ss(-.55,.45,n[:,2])
    # bandes en vagues sur le dos, plus serrées vers la pointe
    q=(XO-x)/(.28+.62*np.clip((x+10)/14.6,.12,1));o=q+.13*np.sin(an*3+.6+q*.7)+.09*np.sin(an*8+q*2.3)+1.5*(fbm(P*A(.9,1.1,1.1)+3,3,6)-.5);b=np.abs((o%1)-.5)*2;ba=ss(.50,.66,b+.30*(N2-.5)+.35*(N1-.5))
    c=mel(np.broadcast_to(CREME,(len(u),3)),OCRE,ss(.35,.7,N1)*.45+.25*dos);c=mel(c,ROUX,ba*dos*.92);c=mel(c,BRUN,ba*dos*ss(.80,.97,b)*.65);c=mel(c,CREME,ss(-.35,-.8,n[:,2])*.5)
    s=x*2*np.pi/.105+1.6*(fbm(P*A(1.5,.8,.8),2,4)-.5);li=ss(.35,1.,np.sin(s));lo_=ss(.55,1.,np.sin(an*64));cr=np.maximum(li,.55*lo_*ss(-8.5,-6,x));cro=ss(.60,.78,fbm(A(1.1,0,0)*P+7,2,5))*ss(.2,1.,np.sin(x*2*np.pi/.62))      # lignes fines, arrêts de croissance
    c=mel(c,CREME,cr*.22);c=mel(c,BRUN,cro*.30);c=mel(c,A(.36,.33,.20),ss(.60,.75,fbm(P*2.3,4,12))*.30);c=mel(c,CREME*1.05,ss(-8.6,-9.9,x)*.7);bo=ss(XO-.16,XO-.02,x);c=mel(c,CREME,bo*.55);c=mel(c,NUIT,ss(XO+.045,XO+.054,x)*.9)
    return c*(.68+.64*N2)[:,None]*(.86+.28*N3)[:,None],(.0085*cr-.012*cro+.008*(N2-.5)+.004*(N3-.5))*K
tq=T(co);a.piece(tq,np.unique(np.r_[np.interp(np.r_[xs,-7.2,-5.7,-4.2,-2.7,-1.2,.2]*K,tq.D[:,0],tq.S),np.interp(np.array([XO+.035,XO+.05,XO+.055])*K,tq.D[:,0],tq.S),1]),36,'coquille',p_coq,dens=1.15)
# ---- tête : collerette du manteau, cou, tête qui s'élargit aux yeux, couronne des bras
def p_chair(k,x0=4.4):
    def f(u,v,P,n):
        P=P/K;N1,N2,N3=fbm(P*1.6,4,k),fbm(P*7,3,k+2),fbm(P*24,2,k+4);h=n[:,2];c=mel(np.broadcast_to(CHAIR,(len(u),3)),SOMBRE,ss(.42,.66,N1)*.6*ss(-.4,.5,h));c=mel(c,PALE,ss(.1,-.75,h+.3*(N2-.5))*.75);d,t=centres(P*4.6,k+5,.9);g=ss(.40,.24,d);c=mel(c,BRUN,g*(t<.55)*.75*ss(-.5,.3,h));c=mel(c,OCRE*1.3,g*(t>.86)*.6);pl=np.abs(np.sin(P[:,0]*9+2*N1+np.arctan2(P[:,2],P[:,1])*1.))
        c=mel(c,PALE,ss(5.02,4.80,P[:,0])*.35);return c*(.66+.68*N2)[:,None]*(.84+.32*N3)[:,None],(.030*g*(t<.55)+.016*(N2-.5)+.010*(N3-.5)-.010*(1-pl)*ss(5.6,5.0,P[:,0]))*K
    return f
TE=[(4.3,0,0,.55,.55),(4.5,0,0,.86,.86),(4.68,0,0,.915,.915),(4.84,0,-.005,.90,.90),(4.98,0,-.01,.80,.79),(5.18,0,-.02,.72,.70),(5.45,0,-.02,.74,.71),(5.80,0,-.01,.82,.73),(6.15,0,.0,.83,.72),(6.50,0,-.01,.74,.68),(6.80,0,-.02,.64,.63),(7.00,0,-.02,.56,.56),(7.12,0,-.02,.42,.42),(7.18,0,-.02,.18,.18),(7.19,0,-.02,0,0)]
a.os('coquille',(3*K,0,0),(-7*K,0,0));a.os('tete',(4.7*K,0,0),(6.9*K,0,0),'coquille')
a.piece(T(TE),24,28,lambda u,P:(lambda k:{'coquille':1-k,'tete':k})(ss(4.7,5.6,P[:,0]/K)),p_chair(20),dens=1.35)
# yeux : paupière charnue, globe sombre à l'iris doré, pupille ronde
EY=A(6.02,.76,.17);DY=A(.16,.96,.22)/np.linalg.norm(A(.16,.96,.22))
def coupe(c,d,r,P):q=((P/K-c)@d)/r;return q
def p_oeil(u,v,P,n):q=coupe(EY,DY,.25,P);g=np.arctan2(P[:,2]/K-EY[2],P[:,0]/K-EY[0]);c=mel(np.broadcast_to(A(.42,.25,.07),(len(u),3)),A(.09,.035,.012),.55*np.abs(np.sin(g*17))+.3*ss(.90,.80,q));c=mel(c,NUIT*.4,ss(.945,.955,q));return mel(c,NUIT,ss(.76,.70,q)),0*u
def p_paup(u,v,P,n):c,r=p_chair(33)(u,v,P,n);q=coupe(EY-DY*.09,DY,.36,P);return mel(mel(c,OCRE*1.2,ss(.60,.82,q)*.55),NUIT,ss(.88,.95,q)*.8),r
a.piece(boule((EY-DY*.09)*K,DY,.36*K,.80),12,20,'tete',p_paup,sym=True,dens=1.4);a.piece(boule((EY+DY*.02)*K,DY,.25*K),14,20,'tete',p_oeil,sym=True,dens=3.,mat='oeil')
# entonnoir
EN=[(4.9,0,-.50,.18,.14),(5.2,0,-.62,.34,.24),(5.7,0,-.74,.33,.25),(6.2,0,-.83,.25,.22),(6.6,0,-.90,.20,.19),(6.72,0,-.92,.215,.205),(6.76,0,-.927,.185,.175),(6.765,0,-.928,.10,.10),(6.766,0,-.929,0,0)]
def p_ent(u,v,P,n):c,r=p_chair(41)(u,v,P,n);c=mel(c,PALE,.35+0*u);return mel(c,NUIT,ss(6.752,6.764,P[:,0]/K)*.95),r
a.piece(T(EN),16,16,lambda u,P:(lambda k:{'coquille':1-k,'tete':k})(ss(4.9,5.6,P[:,0]/K)),p_ent,dens=1.1)
# ---- dix bras : face interne claire et plissée, sans ventouses (rien n'est connu)
def p_bras(l,ph):
    def f(u,v,P,n):
        P=P/K;N1,N2,N3=fbm(P*2,3,50),fbm(P*9,3,51),fbm(P*26,2,52);t=2*np.pi*(v-.25);di=ss(.25,.75,np.cos(t-ph));an=np.sin(u*l*2*np.pi/.115+.5*np.sin(t));c=mel(np.broadcast_to(CHAIR,(len(u),3)),SOMBRE,ss(.4,.65,N1)*.6);c=mel(c,OCRE,ss(.55,1,u)*.45);d,q=centres(P*6,9,.9);g=ss(.40,.25,d);c=mel(c,BRUN,g*(q<.5)*.7);c=mel(c,PALE,di*.85);c=mel(c,SOMBRE,di*ss(.2,-.9,an)*.45)
        return c*(.66+.68*N2)[:,None]*(.86+.28*N3)[:,None],(.014*di*an*(1-.6*u)+.016*g*(q<.5)*(1-di)+.010*(N2-.5)+.004*ss(.5,1,-np.sin(u*l*2*np.pi/.23)))*K
    return f
for i,d in enumerate((75,41,7,-27,-62)):
    d=math.radians(d);c,s=math.cos(d),math.sin(d);l=(.92,1.,1.04,1.,.90)[i];w=H.uniform(-.10,.10,4);R=lambda t:(.36+.62*t-.10*t*t+.05*math.sin(t*5+i))
    Q=[(6.72+3.25*l*t,(R(t)*.98)*c+w[0]*t*t,-.02+R(t)*s*.98+w[1]*math.sin(t*3.1)*t-.10*t*t,q,q*.92) for t,q in((0,.12),(.06,.20),(.15,.195),(.3,.170),(.45,.142),(.6,.112),(.75,.080),(.88,.050),(.96,.030),(.995,.014),(1.,0))]
    t=T(Q,large=(0,-s,c));P=lambda k:tuple(np.array([np.interp(k,t.S,t.D[:,j]) for j in range(3)]));a.os(f'bras{i}a',P(.05),P(.48),'tete',True);a.os(f'bras{i}b',P(.48),P(1.),f'bras{i}a',True)
    wb=lambda u,P,i=i:{'tete':1-ss(.03,.20,u),f'bras{i}a_G':ss(.03,.20,u)*(1-ss(.36,.60,u)),f'bras{i}b_G':ss(.36,.60,u)}
    a.piece(t,20,10,wb,p_bras(3.4*l,math.pi/2*1),sym=True,dens=1.)
fabrique(a,OUT,TX,rough=.40,tn=1024,ech=1/K)
