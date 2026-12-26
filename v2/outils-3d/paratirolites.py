# Paratirolites kittli, 13 cm : flancs qui s'écartent, bord plat, 11 gros tubercules par tour chez le jeune, effacés chez l'adulte
import sys;sys.path.insert(0,sys.argv[-1]);from ammo_commun import *
class M(Ammo):
    forme=lambda s,u,t:.86+.14*u
    def relief(s,t,u,v,R):am=.024+.085*(1-ss(-1.1,-.55,t));return am*bosse(t*11,.2)*np.exp(-((u-.42)/.34)**2)*ss(.55,.9,np.abs(v))
m=M(R=7.54,wer=1.92,tours=4.6,hr=.55,wr=.62,n=3.2,loge=.6)
def peau(p,n,t,u,v):
    f=fbm(p*.9,4);g=np.sin(t*2*math.pi*110+1.5*u);b=ss(.5,.72,fbm(p*.55+9,3,4)+.12*np.sin(t*2*math.pi*11));c=mel(np.tile(A(.6,.45,.28),(len(p),1)),(.27,.12,.08),b*.9);return c*(.82+.34*f+.03*g)[:,None],.004*g+.01*(f-.5)
ammonite('paratirolites',m,.038,peau,((.5,.36,.2),(.66,.5,.3)),(-8.2,11.6,3.3,-8.9,8.2))
