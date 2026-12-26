# Erbenoceras advolvens, 15,6 cm : l'une des premières ammonites. Les tours ne se touchent pas encore. Côtes simples et serrées
import sys;sys.path.insert(0,sys.argv[-1]);from ammo_commun import *
class M(Ammo):
    def relief(s,t,u,v,R):c=t*42+.35*(u-1)**2*.5;return .017*bosse(c,.26)*ss(-1.,-.2,u)
m=M(R=9.2,wer=2.15,tours=2.75,hr=.33,wr=.31,n=2.1,paroi=.02,loge=.6)
def peau(p,n,t,u,v):
    f=fbm(p*.7,4);r=bosse(t*42+.35*(u-1)**2*.5,.26);c=mel(np.tile(A(.3,.24,.17),(len(p),1)),(.66,.54,.36),r*.7*ss(-.6,.6,u)+.15);return c*(.75+.5*f)[:,None],.012*(f-.5)
ammonite('erbenoceras',m,.045,peau,((.34,.36,.3),(.52,.5,.36)),(-9.4,12.8,2.2,-9.9,9.6))
