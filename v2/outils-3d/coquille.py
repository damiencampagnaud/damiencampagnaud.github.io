# Coquille vide pour le décor de Lyme Regis, d'après Asteroceras obtusum : évolute, 23 côtes par tour courbées vers l'avant, une carène entre deux sillons
import sys;sys.path.insert(0,sys.argv[-1]);from ammo_commun import *
class M(Ammo):
    def relief(s,t,u,v,R):
        c=t*23-.5*np.clip(u,0,1)**2;am=ss(-.95,-.45,u)*(1-ss(.74,.95,u));e=.05*np.exp(-(v/.085)**2)-.028*np.exp(-((np.abs(v)-.25)/.1)**2)
        return .03*bosse(c,.23)*am+e*(u>.7)
m=M(R=5.88,wer=2.05,tours=5.2,hr=.56,wr=.45,n=2.4)
def peau(p,n,t,u,v):
    f=fbm(p*1.1,4);g=np.sin(t*2*math.pi*170+4*u*u);fl=ss(.42,.6,.5+.5*np.sin(t*2*math.pi*9+2.4*u*u+3*(f-.5)))*ss(-.6,.5,u+.5*(f-.5))
    c=mel(np.tile(A(.72,.57,.4),(len(p),1)),(.34,.12,.05),fl*.92);return c*(.84+.32*f+.03*g)[:,None],.0022*g+.006*(f-.5)
ammonite('coquille',m,.03,peau,((.62,.3,.2),(.72,.42,.28)),(-6.6,8.6,2.4,-6.9,6.6),tris=5000,tex=768,rough=.6,seul=True)
