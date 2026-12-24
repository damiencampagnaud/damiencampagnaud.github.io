import sys;sys.path.insert(0,sys.argv[-1]);from sculpte import *
B=(.72,.5,.24)
s=S(-.5,.5,.5,-.03,1.05,.006);r=np.random.default_rng(4)
def br(p,d,L,r0,k):
    q=p+d*L*.5+A(*r.normal(0,.02,3));e=p+d*L;s.chain([(*p,r0),(*q,r0*.92),(*e,r0*.95)],B,.03,6)
    if k:
        for a in(-1,1):
            v=d+A(a*r.uniform(.25,.6),r.uniform(-.1,.4),.25);v/=np.linalg.norm(v);br(e,v,L*r.uniform(.6,.85),r0*.86,k-1)
    else:s.ell(e+d*r0*.5,(r0*.5,r0*.5,r0*.9),(.2,.1,.05),.02,cut=True)
br(A(0,.0,0),A(.03,.03,1.),.3,.06,3)
s.os('base',(0,0,0),(0,0,.9),'',.3)
def peau(p,n,c):
    e=cell(p*26);f=fbm(p*8,3);return c*((.55+.6*ss(0,.4,e))*(.7+.6*f)*(.6+.5*np.clip(p[:,2],0,1)))[:,None],.008*ss(0,.4,e)-.004
finit(s,'eponge',peau,5000,512,.8,sys.argv[-1]+'/out')
