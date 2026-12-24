import sys;sys.path.insert(0,sys.argv[-1]);from sculpte import *
B=(.3,.29,.27);s=S(-1.2,1.2,1.,-.5,.95,.018)
for c,r in(((0,0,0),(.8,.6,.5)),((.45,.2,-.05),(.5,.45,.4)),((-.4,.15,.15),(.5,.45,.45)),((.1,.35,.0),(.6,.35,.35))):s.ell(c,r,B,.12)
s.os('base',(0,0,-.3),(0,0,.5),'',1)
def peau(p,n,c):
    f=fbm(p*2.2,5);w=ss(.03,0,np.abs(fbm(p*1.7,4,3)-.47));st=np.sin(p[:,2]*22+4*f)
    return c*(.45+1.0*f)[:,None]*(1-.5*w)[:,None],.05*(f-.45)-.02*w+.006*st
finit(s,'rocher',peau,1400,512,.95,sys.argv[-1]+'/out')
