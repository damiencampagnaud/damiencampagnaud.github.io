# Repère d'échelle des vitrines : un humain de 1,75 m, en mannequin sans visage (teintes de plâtre, pour qu'on ne le croie pas de l'époque)
import sys;sys.path.insert(0,sys.argv[-1]);from ammo_commun import *
exec(sys.modules['ammo_commun']._src.replace('angle_limit=1.15','angle_limit=.8'))      # le bras plié se dépliait par-dessus le buste dans la texture
PEAU,CHEMISE,PANTALON,CHAUSSURE=(1,0,0),(0,1,0),(0,0,1),(1,1,1)      # numéros de matière, remplacés par les teintes dans peau()
s=plein(-.22,.3,.4,-.02,1.79,.0031)
# buste sous la chemise, bassin sous le pantalon (demi-épaisseur, puis largeur / épaisseur)
s.chain([(-.012,0,.90,.098,1.5),(-.008,0,.985,.1,1.47)],PANTALON,.03)
s.chain([(-.008,0,1.03,.099,1.42),(-.002,0,1.13,.1,1.45),(.004,0,1.24,.112,1.42),(.002,0,1.33,.112,1.5),(-.006,0,1.40,.086,1.75)],CHEMISE,.02,7)
for y in(1,-1):
    s.ell((.066,y*.075,1.315),(.045,.078,.06),CHEMISE,.05)                 # pectoraux
    s.ell((-.075,y*.085,1.33),(.045,.07,.1),CHEMISE,.05)                   # omoplates
    s.ell((-.07,y*.07,.92),(.062,.075,.085),PANTALON,.05)                  # fessiers
    s.chain([(-.018,y*.03,1.478,.036),(-.014,y*.1,1.438,.036),(-.01,y*.165,1.42,.046)],CHEMISE,.04)      # trapèzes, épaules
# tête lisse de mannequin, sans visage ni cheveux : 22,5 cm du menton au sommet
s.chain([(-.014,0,1.44,.055,1.02),(-.006,0,1.5,.051,1.02),(.0,0,1.57,.05,1.)],PEAU,.02)
s.ell((-.002,0,1.657),(.094,.074,.093),PEAU,.02);s.chain([(.018,0,1.62,.064,.9),(.04,0,1.585,.047,.95),(.052,0,1.562,.033,1.05)],PEAU,.05,7)
# col et boutonnière
s.chain([(.066,.012,1.415,.008),(.058,.04,1.447,.0105),(.01,.066,1.482,.012),(-.055,.045,1.497,.0125),(-.072,0,1.5,.0125),(-.055,-.045,1.497,.0125),(.01,-.066,1.482,.012),(.058,-.04,1.447,.0105),(.066,-.012,1.415,.008)],CHEMISE,.006,7)
# jambes : la gauche porte, la droite est un peu avancée
def jambe(y,dx,dy,a):
    q=lambda x,z,r,w=1.:(x+dx*float(1-ss(.1,.9,z)),y*(.088+dy*float(1-ss(.1,.9,z))),z,r,w)
    s.chain([q(-.01,.9,.092,.98),q(.004,.76,.086,.97),q(.012,.62,.074,.96),q(.012,.5,.064,.98),q(-.004,.4,.064,.97),q(-.014,.3,.061,.96),q(-.012,.18,.053,1.),q(-.002,.09,.055,1.)],PANTALON,.018,8)
    c=q(0,.05,.04);u=A(math.cos(a),y*math.sin(a),0);p=lambda f,z,r,w=1.:(c[0]+u[0]*f,c[1]+u[1]*f,z,r,w)
    s.chain([p(-.052,.045,.04),p(.0,.056,.045),p(.06,.045,.041,1.05),p(.11,.034,.034,1.3),p(.156,.027,.026,1.5)],CHAUSSURE,.012,7)
    s.chain([p(-.053,.008,.037,1.02),p(.03,.008,.035,1.02),p(.108,.008,.042,1.08),p(.152,.008,.034,1.15)],CHAUSSURE,.003,7,sz=2.6)
jambe(1,-.02,.012,.12);jambe(-1,.075,.045,.3)
# bras gauche le long du corps, manche roulée au coude
s.chain([(-.01,.18,1.405,.054),(-.016,.222,1.3,.052),(-.02,.243,1.2,.048),(-.018,.256,1.12,.047)],CHEMISE,.03,7)
s.chain([(-.017,.257,1.128,.0505),(-.016,.26,1.095,.0505)],CHEMISE,.004)
s.chain([(-.016,.26,1.1,.04),(-.006,.268,1.03,.0415),(.012,.276,.95,.033),(.026,.281,.88,.026,.85),(.031,.283,.85,.026,.8)],PEAU,.01,8)
s.chain([(.032,.283,.85,.026,.8),(.04,.282,.8,.037,.42),(.043,.28,.765,.038,.38)],PEAU,.012,6)
for i,(d,l) in enumerate(((.029,.078),(.0095,.088),(-.0095,.082),(-.027,.064))):
    s.chain([(.043+d,.281,.772,.0098),(.046+d*1.08,.279,.772-l*.5,.0092),(.043+d*1.02,.268,.772-l*.9,.0078)],PEAU,.004,6)
s.chain([(.052,.276,.835,.014),(.078,.267,.805,.0125),(.09,.261,.768,.0098)],PEAU,.01,6)
# bras droit, la main dans la poche
s.chain([(-.01,-.18,1.405,.054),(-.03,-.226,1.3,.052),(-.052,-.255,1.2,.048),(-.066,-.268,1.12,.047)],CHEMISE,.03,7)
s.chain([(-.06,-.268,1.118,.0505),(-.044,-.264,1.088,.0505)],CHEMISE,.004)
s.chain([(-.05,-.266,1.1,.04),(-.018,-.25,1.045,.0405),(.02,-.215,.985,.032),(.042,-.182,.935,.027),(.045,-.165,.9,.03)],PEAU,.008,8)
s.ell((.05,-.15,.865),(.043,.03,.068),PANTALON,.03);s.chain([(.012,-.158,.915,.007),(.04,-.186,.918,.007),(.075,-.155,.928,.007),(.088,-.118,.945,.006)],PANTALON,.006,7)
X,Y,Z=np.meshgrid(*s.ax,indexing='ij',sparse=True);s.d=np.maximum(s.d,-Z).astype(np.float32)      # semelles à plat
T_=np.array(((.6,.56,.5),(.47,.46,.42),(.25,.255,.25),(.1,.1,.1)),np.float32);M_=np.array((PEAU,CHEMISE,PANTALON,CHAUSSURE),np.float32)
def peau(p,n,c):
    w=np.exp(-60*((c[:,None]-M_[None])**2).sum(2));w/=w.sum(1,keepdims=True);x,y,z=p.T;ay=np.abs(y)
    pli=lambda f,g:np.abs(2*fbm(np.stack([x*f,y*f,z*g],1),3,3)-.95)                     # plis du tissu : crêtes d'un bruit étiré
    zc=np.exp(-((z-1.07)/.06)**2)+np.exp(-((z-1.13)/.07)**2)*(ay>.19);zp=.35+np.exp(-((z-.5)/.09)**2)+1.2*np.exp(-((z-.13)/.07)**2)+.6*np.exp(-((z-.86)/.05)**2)
    d=w[:,1]*(-.007*(.45+zc)*(1-ss(0,.3,pli(5,13))))+w[:,2]*(-.0065*zp*(1-ss(0,.3,pli(5,15))))
    ceint=np.exp(-((z-1.005)/.0165)**6)*(ay<.2)*(w[:,1]+w[:,2]>.7);boucle=ceint*(ay<.024)*(x>0);d+=.0045*ceint+.004*boucle
    dev=(x>.03)*w[:,1]*(z>1.02)*(z<1.41);pat=dev*np.exp(-((y)/.017)**8);d+=.0022*pat
    bt=dev*(np.hypot(y,((z-1.055+.04)%.08)-.04)<.0065);d+=.0022*bt
    po=dev*(np.maximum(np.abs(y-.083)/.044,np.abs(z-1.285)/.05)<1);d+=.0022*po-.0022*dev*(np.maximum(np.abs(y-.083)/.044,np.abs(z-1.318)/.004)<1)
    lac=w[:,3]*(z>.055)*(np.sin(x*420)>.2)*.0016;d+=lac
    col=w@T_;col=mel(col,(.13,.12,.11),ceint);col=mel(col,(.5,.48,.42),boucle);col=mel(col,(.3,.29,.27),bt*1.)
    s_=w[:,3]*(z<.022);col=mel(col,(.3,.29,.27),s_)
    f=fbm(p*30,3);return (col*(.94+.12*f)[:,None]).astype(np.float32),d
s.poids=lambda v,W,corps:W
s.os('corps',(0,0,.9),(0,0,1.4),'',1)
finit(s,'humain',peau,14000,1024,.82,sys.argv[-1]+'/out')
