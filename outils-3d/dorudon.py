# Dorudon atrox, 5 m : corps court et musclé, crâne de 95 cm, pattes arrière de 13 cm (supposé : même proportion que Basilosaurus, un peu plus). Mesures et suppositions : voir basilos.py.
import sys,os
OUTILS,OUT,H=sys.argv[-3],sys.argv[-2],float(sys.argv[-1]);sys.path[:0]=[os.path.dirname(os.path.abspath(__file__)),OUTILS]
from basilos import *
on=lambda x:.05*math.sin((x-.3)*1.25)
P=[(.06,.085,.026),(.20,.130,.042),(.42,.210,.068),(.75,.330,.112),(1.15,.450,.165),(1.6,.560,.218),(2.1,.660,.268),(2.6,.740,.310),(3.05,.785,.335),(3.42,.760,.325),(3.72,.670,.285),(3.92,.580,.245),(4.08,.510,.212),(4.2,.440,.175)]
corps=[(x,.55+on(x)+h*.47,.55+on(x)-h*.53,w) for x,h,w in P]
def motif(c,x,y,z,h,f1,f2,n,te,SOM,CLA,E):                       # petites taches sombres sur les flancs, reflet pâle derrière l'oeil
    c=mel(c,SOM,ss(.60,.68,n(5.5,3,71))*ss(.15,.35,h)*ss(.75,.5,h)*(1-te)*.55);return mel(c,CLA*.75,ss(.57,.66,n(2.2,4,63))*ss(.42,.58,h)*ss(.86,.70,h)*(1-te)*.35)
baleine('dorudon',dict(L=5.02,k=.62,u=.42,demi=.86,bas=-.02,haut=1.08,corps=corps,bras=((3.42,.235,.39),(-.60,.62,-.50),.62),queue=(.10,.55+on(.1),.56),patte=((1.28,.115,.415),.135),tete=((4.10,0,.55+on(4.1)-.015),.90,-.04),oeil=.030,os=[-.06,.20,.60,1.02,1.45,2.05,2.75,3.62,4.06],couleurs=((.095,.090,.080),(.190,.182,.160),(.380,.365,.315),(.72,.68,.58)),graine=4,cicatrices=10,motif=motif,brouillon=.0056,teteuv=1.7,z=.55),OUT,H)
