import sys;sys.path.insert(0,sys.argv[-1]);from sculpte import *
# Ozarkodina guizhouensis, 4,5 cm : seules de minuscules pièces de la bouche sont connues. Corps repris des conodontes de Granton (Clydagnathus, 4 à 5 cm) : anguille, grands yeux, muscles en V, nageoire de queue à rayons
B=(.3,.3,.24);N=(.5,.5,.42);D=(.8,.72,.52);C=(.12,.045,.05)
s=S(-2.32,2.32,.27,-.3,.3,.0075)
Q=[(-2.05,0,0,.022,.5),(-1.75,0,0,.058,.45),(-.9,0,0,.1,.5),(0,0,0,.115,.54),(.9,0,0,.112,.56),(1.5,0,0,.1,.64),(1.85,0,0,.09,.8),(2.06,0,.004,.078,.95),(2.19,0,.004,.045,1.1)];s.chain(Q,B,.035,10);st=cat(Q,12)
s.chain([(-2.23,0,.015,.03,.3),(-2.05,0,.03,.11,.1),(-1.75,0,.035,.14,.075),(-1.35,0,.03,.135,.08),(-1,0,.02,.12,.1)],N,.025,8)      # nageoire de la queue, plus longue sur le dos
s.chain([(-2.12,0,-.01,.05,.2),(-1.9,0,-.035,.085,.11),(-1.65,0,-.04,.09,.1),(-1.4,0,-.02,.095,.1)],N,.025,6)
s.ell((2.07,.062,.035),(.062,.036,.056),B,.025);s.oeil(A(2.075,.068,.037),.048,(.012,.011,.012))
s.ell((2.15,0,-.045),(.075,.042,.026),C,.017,cut=True)      # bouche, sous le museau
for i in range(5):y=.034-.004*i;x=2.19-.027*i;s.chain([(x,y,-.028,.0095),(x-.007,y*.8,-.055,.005)],D,.005,3)
s.chain([(2.05,.037,-.072,.015),(2.12,.034,-.076,.0135),(2.18,.018,-.072,.0125),(2.195,0,-.07,.0125)],B,.013,5)      # lèvre du bas
for i in range(7):s.os('corps%d'%i,(1.86-.56*i,0,0),(1.3-.56*i,0,0),'corps%d'%(i-1) if i else '',.25)
s.os('tete',(1.87,0,.015),(2.19,0,.025),'corps0',.135);s.os('levre',(2.04,0,-.068),(2.19,0,-.067),'tete',.043)
def peau(p,n,c):
    x,z=p[:,0],p[:,2];r=np.interp(x,st[:,0],st[:,3]);u=np.abs(z)/r;v=np.abs(((x+np.abs(z)*.9)*14)%1-.5);corps=ss(1.02,.88,u)*ss(1.88,1.75,x);nag=(x<-.7)*ss(.95,1.05,u);f=fbm(p*38,4);f2=fbm(p*10+7,3)
    bouche=np.abs(c-A(*C)).sum(1)<.12;dent=c[:,0]>.62;ray=np.abs((x*42+z*16)%1-.5)
    k=mel(np.broadcast_to(A(.72,.6,.5),c.shape),(.34,.24,.24),ss(-.2,.9,z/r+.9*(f2-.45)));k=mel(k,(.2,.12,.13),corps*ss(.12,.02,v)*.55);k=mel(k,(.8,.74,.62),corps*ss(.16,.06,np.abs(u))*.35);k=mel(k,(.62,.55,.48),nag*.7);k=mel(k,(.26,.2,.2),nag*ss(.2,.05,ray)*.6);k=mel(k,C,bouche*1.);k=mel(k,D,dent*1.)
    return k*(.85+.3*f)[:,None],(-corps*.0042*ss(.12,0,v)-nag*.002*ss(.2,.05,ray)+.0014*(f-.45))*(~dent)
finit(s,'ozarkodina',peau,10000,1024,.3,sys.argv[-1]+'/out')
