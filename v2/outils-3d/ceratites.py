# Ceratites nodosus, 12,8 cm : côtes larges et peu nombreuses, un noeud au bout de chacune, bord extérieur large et plat
import sys;sys.path.insert(0,sys.argv[-1]);from ammo_commun import *
class M(Ammo):
    def relief(s,t,u,v,R):b=bosse(t*15,.21);w=np.abs(v);k=.4+.6*(1-ss(-.35,0.,t)*.5);return k*(.024*b*np.exp(-((u-.05)/.5)**2)*ss(.4,.8,w)+.05*b*np.exp(-((u-.68)/.2)**2)*ss(.45,.75,w))
m=M(R=7.5,wer=2.05,tours=4.2,hr=.72,wr=.52,n=2.9,loge=.6)
def peau(p,n,t,u,v):
    f=fbm(p*.9,4);g=np.sin(t*2*math.pi*120+2*u);b=ss(.35,.7,.5+.5*np.sin(t*2*math.pi*7.5+5*np.abs(u-.1)+3*(f-.5)));c=mel(np.tile(A(.56,.53,.38),(len(p),1)),(.17,.2,.15),b*.85);return c*(.82+.34*f+.03*g)[:,None],.004*g+.012*(f-.5)
ammonite('ceratites',m,.038,peau,((.55,.4,.34),(.68,.52,.4)),(-8.2,11.6,2.7,-9,8.2))
