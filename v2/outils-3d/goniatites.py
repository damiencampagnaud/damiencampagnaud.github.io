# Goniatites crenistria, 7 cm : presque une boule (largeur 0,55 x diamètre), ombilic presque fermé, fines lignes de croissance ondulées
import sys;sys.path.insert(0,sys.argv[-1]);from ammo_commun import *
class M(Ammo):pass
m=M(R=4.02,wer=1.82,tours=3.4,hr=.93,wr=.96,n=2.05,loge=.7,paroi=.03)
def peau(p,n,t,u,v):
    f=fbm(p*1.6,4);k=np.arctan2(np.abs(v),u);o=.013*np.cos(k*4)-.012*np.cos(k*2);g=np.sin((t+o)*2*math.pi*95);b=ss(.35,.75,.5+.5*np.sin((t+o)*2*math.pi*11+2*(f-.5)))
    c=mel(np.tile(A(.62,.48,.32),(len(p),1)),(.36,.19,.09),b*.75);return c*(.84+.3*f+.035*g)[:,None],.0045*g+.006*(f-.5)
ammonite('goniatites',m,.024,peau,((.42,.26,.3),(.6,.42,.4)),(-4.3,6.6,2.3,-4.9,4.3))
