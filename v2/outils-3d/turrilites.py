# Turrilites costatus, 11 cm de haut : enroulé comme un escargot, vers la gauche. 20 côtes par tour, un rang de forts tubercules, puis deux rangs plus faibles
import sys;sys.path.insert(0,sys.argv[-1]);from ammo_commun import *
class M(Ammo):                                    # u : de haut (-1) en bas (+1) du tour ; v : vers l'extérieur
    phi=-math.pi/2;plan=False;recul=.62;soude=.03;Zc=9.6;rc=1.12;hh=1.5;hw=1.12;wer=1.3
    rho=lambda s,t:s.wer**t
    def centre(s,t):k=s.rho(t);a=s.phi+2*math.pi*t;return A(s.rc*k*math.cos(a),s.rc*k*math.sin(a),s.Zc*(1-k))
    def tube(s,x,y,z,tour):
        r=np.hypot(x,y);f=((s.phi-np.arctan2(y,x))%(2*np.pi))/(2*np.pi);t=-(f+tour);k=s.rho(t);u=-(z-s.Zc*(1-k))/(s.hh*k);v=(r-s.rc*k)/(s.hw*k)
        d=((np.abs(u)**s.n+np.abs(v)**s.n)**(1/s.n)-1)*s.hw*k*.9;return np.where(t<-s.tours,9.,d).astype(np.float32),t,u,v,k*s.R
    def relief(s,t,u,v,R):b=bosse(t*20,.24)*(v>-.2);g=lambda c,l:np.exp(-((u-c)/l)**2);return b*(.045*ss(-.8,-.45,u)*(1-ss(.05,.25,u))+.085*g(.12,.15)+.06*g(.5,.1)+.045*g(.74,.09))-.03*g(.32,.06)*(v>0)
    def repere(s):
        o=s.centre(0.);f=s.centre(.004)-s.centre(-.004);f/=np.linalg.norm(f);l=A(math.cos(s.phi),math.sin(s.phi),0);h=np.cross(l,f)*-1;h=h if h[2]>0 else -h;e=s.paroi*s.R;return o-h*.1,f,h,l,s.hh-e-.12,s.hw-e
m=M(R=2.3,tours=10.5,n=2.7,loge=.8,paroi=.04)
def peau(p,n,t,u,v):
    f=fbm(p*1.7,4);b=ss(.5,.66,fbm(p*A(1.6,1.6,1.1)+3,3,6));c=mel(np.tile(A(.58,.42,.28),(len(p),1)),(.26,.1,.07),b*.85);return c*(.82+.34*f)[:,None],.008*(f-.5)
ammonite('turrilites',m,.028,peau,((.6,.36,.34),(.74,.5,.44)),(-2.7,5.4,3.1,-2.6,9.7),bras=.8)
