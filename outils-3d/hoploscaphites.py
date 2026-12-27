# Hoploscaphites constrictus, 5,1 cm : l'une des toutes dernières. Coquille serrée, puis une loge allongée qui se recourbe en crochet ; tubercules jusqu'à l'ouverture
import sys;sys.path.insert(0,sys.argv[-1]);from ammo_commun import *
TT=np.linspace(-.62,0,60);RR=np.interp(TT,[-.62,-.5,-.38,-.25,-.12,0],[.80,.865,.95,1.0,.985,.93]);RR=np.convolve(np.pad(RR,5,mode='reflect',reflect_type='odd'),np.ones(11)/11,'valid')
class M(Ammo):
    phi=math.radians(-42)
    rho=lambda s,t:s.R*np.where(np.asarray(t)<-.62,.80*2.2**(np.asarray(t)+.62),np.interp(t,TT,RR))
    H=lambda s,t:s.rho(t)*np.interp(t,[-.7,-.3,0],[.92,.62,.42])
    L=lambda s,t:s.rho(t)*np.interp(t,[-.7,-.3,0],[.74,.72,.56])
    def relief(s,t,u,v,R):w=np.abs(v);c=t*44+.5*u;fin=.011*bosse(c,.27)*ss(-.7,.1,u);tub=.05*bosse(t*21,.17)*np.exp(-((u-.66)/.16)**2)*ss(.35,.6,w)*ss(-.75,-.5,t);return fin+tub
m=M(R=2.72,tours=3.2,n=2.3,loge=.42,paroi=.03)
def peau(p,n,t,u,v):
    f=fbm(p*2.4,4);b=ss(.4,.62,.5+.5*np.sin(t*2*math.pi*6+1.6*u+3*(f-.5)));c=mel(np.tile(A(.7,.6,.46),(len(p),1)),(.45,.2,.08),b*.85);return c*(.84+.32*f)[:,None],.004*(f-.5)
ammonite('hoploscaphites',m,.0155,peau,((.46,.26,.2),(.72,.56,.24)),(-2.9,4.3,1.35,-3,3.9))
