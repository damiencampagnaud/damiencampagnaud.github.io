# Cylindraspis triserrata (tortue géante de l'île Maurice) : dossière basse et arrondie, 70 cm. python3 grille.py cylindraspis .96 ; prep.py ; Blender
import sys;sys.path.insert(0,sys.argv[-1]);from neo_commun import *
C=(.06,.05,.045);s=S2(-.015,.985,.3,-.006,.48,.0025)
XT=(.017,.03,.05,.1,.15,.2,.3,.4,.5,.6,.65,.7,.707);ZT=(.222,.245,.28,.333,.364,.389,.42,.431,.426,.4,.38,.357,.352)
XR=(.017,.05,.1,.15,.2,.25,.35,.45,.5,.55,.6,.65,.7,.707);ZR=(.21,.221,.222,.204,.185,.176,.171,.171,.178,.2,.235,.285,.338,.344)
XW=(.015,.03,.06,.1,.16,.24,.34,.44,.53,.6,.65,.69,.709);LW=(.02,.075,.125,.17,.213,.242,.255,.252,.234,.2,.158,.095,.03)
def dome(x,y):
    w=np.interp(x,XW,LW);u=np.clip(y/w,0,1);return w,u,np.interp(x,XT,ZT),np.interp(x,XR,ZR)
x,y,z=np.meshgrid(*s.ax,indexing='ij',sparse=True);y=np.abs(y);w,u,t,r=dome(x,y)
zu=r+(t-r)*(1-u**2.2)**.62;d=np.maximum(np.maximum(z-zu,(r-.004+.03*(1-u))-z)*.7,np.maximum((y-w)*.75,np.maximum(.016-x,x-.708)))
s.tag=1;s.R=.02;s.mix((slice(None),)*3,d.astype(np.float32),.009,None);s.tag=0
s.tag=2;s.ell((.36,0,.195),(.3,.2,.045),None,.02);s.tag=0      # plastron
s.chain([tb(*q) for q in((.58,.32,.2,1.1),(.64,.335,.22,1),(.7,.345,.235,.92),(.75,.368,.265,.92),(.79,.395,.292,.92),(.825,.435,.33,.92),(.86,.459,.362,.9),(.895,.4625,.383,.88),(.925,.458,.393,.84),(.945,.445,.4,.72),(.956,.43,.408,.5))],None,.012,7)
s.chain([(.94,0,.425,.017,.9),(.953,0,.415,.0095,.8),(.957,0,.403,.003)],None,.007,4)
s.ell((.909,.031,.443),(.017,.009,.014),None,.006);s.eyes2=[(A(.91,.0345,.443),.0085)];s.ell((.948,.008,.446),(.003,.0025,.0025),C,.002,cut=True)
s.chain([(.903,.0,.417,.0013,45),(.93,0,.412,.0013,45),(.952,0,.411,.0013,45)],C,.0015,4,cut=True)
s.chain([(.07,0,.205,.03),(.035,0,.192,.017),(.004,0,.179,.004)],None,.01,5)
for P,X in((((.135,.095,.2,.058),(.118,.135,.17,.062),(.112,.15,.12,.057),(.108,.155,.07,.055),(.112,.157,.03,.058)),.112),(((.63,.095,.27,.062),(.645,.125,.21,.06),(.65,.143,.15,.058),(.643,.15,.1,.055),(.645,.152,.06,.054),(.65,.153,.03,.058)),.65)):
    s.chain(P,None,.02,7);Y=P[-1][1]
    for a in(-62,-24,14,50,85):a=math.radians(a);s.ell((X+.056*math.cos(a),Y+.052*math.sin(a),.016),(.014,.0145,.0165),(.1,.088,.08),.006)
s.chain([(.1,.155,-.03,.028,2.5),(.7,.155,-.03,.028,2.5)],None,.004,2,cut=True)      # dessous des pieds à plat
for q in(('tronc',(.15,0,.26),(.55,0,.27),'',.22),('cou1',(.68,0,.29),(.77,0,.33),'tronc',.075),('cou2',(.77,0,.33),(.85,0,.4),'cou1',.06),('tete',(.86,0,.42),(.95,0,.425),'cou2',.05),('queue',(.06,0,.203),(.005,0,.18),'tronc',.03)):s.os(*q)
for n,x_,y_ in(('arr',.118,.135),('av',.645,.125)):s.os('patte'+n,(x_,y_-.03,.2),(x_,y_+.015,.08),'tronc',.055,True);s.os('pied'+n,(x_,y_+.018,.06),(x_+.05,y_+.02,.015),'patte'+n,.05,True)
def proj(V,N,tag,xz):      # la dossière est dépliée du sommet au bord, le plastron garde sa bande peinte
    w,u,t,r=dome(V[:,0],np.abs(V[:,1]));a=np.arcsin(u)/1.571;f=np.clip(.25*u+.75*(.5*a+.5*u)**1.7,0,1);bas=r+.004
    g=np.stack([np.clip(V[:,0],.03,.695),t-.004-(t-.004-bas)*f],1);p=np.stack([np.clip(V[:,0],.2,.55),.156+.04*np.abs(V[:,1])],1);sous=(N[:,2]<-.3)[:,None]
    g=np.where(sous,p,g);return np.where((tag>1.45)[:,None],p,np.where(((tag>.5)&(tag<=1.45))[:,None],g,xz-N[:,[0,2]]*.003))
finit2(s,'cylindraspis',lambda v:v-A(.48,0,0),sys.argv[-1]+'/out',proj=proj,bosse=.004,rough=.78,tris=16000);yeux(sys.argv[-1]+'/out/cylindraspis.glb',(.06,.035,.02))
