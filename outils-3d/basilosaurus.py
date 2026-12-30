# Basilosaurus isis, 16 m : corps très long à la façon d'une anguille, crâne de 1,2 m, pattes arrière de 35 cm. Mesures et suppositions : voir basilos.py.
import sys,os
OUTILS,OUT,H=sys.argv[-3],sys.argv[-2],float(sys.argv[-1]);sys.path[:0]=[os.path.dirname(os.path.abspath(__file__)),OUTILS]
from basilos import *
on=lambda x:.16*math.sin((x-1.5)*.52)                            # le corps ondule doucement au repos
P=[(.10,.16,.05),(.45,.24,.085),(.9,.36,.140),(1.5,.50,.200),(2.3,.62,.260),(3.2,.72,.310),(4.3,.80,.355),(5.6,.86,.390),(7.0,.90,.415),(8.4,.94,.440),(9.7,1.00,.475),(10.8,1.10,.520),(11.8,1.20,.560),(12.7,1.24,.575),(13.4,1.18,.540),(13.95,1.04,.460),(14.35,.90,.380),(14.7,.80,.320),(15.0,.70,.260)]      # x, hauteur, demi-largeur
corps=[(x,1.05+on(x)+h*.46,1.05+on(x)-h*.54,w) for x,h,w in P]
def motif(c,x,y,z,h,f1,f2,n,te,SOM,CLA,E):                       # marbrures claires sur le dos
    m=ss(.56,.66,n(1.5,4,61)+.10*(f2-.5))*ss(.45,.75,h)*(1-te*.6);return mel(c,CLA*A(.55,.62,.62),m*.20)
baleine('basilosaurus',dict(L=16.05,k=1.05,u=1.25,demi=1.55,bas=-.02,haut=2.02,corps=corps,bras=((13.05,.40,.72),(-.62,.62,-.48),1.15),queue=(.20,1.05+on(.2),1.02),patte=((4.35,.27,.90),.36),tete=((14.88,0,1.05+on(15.0)-.02),1.13,-.03),oeil=.026,os=[-.10,.42,1.8,3.2,4.6,7.4,10.4,13.6,14.8],couleurs=((.050,.072,.085),(.110,.145,.158),(.270,.305,.300),(.66,.64,.56)),graine=9,cicatrices=16,motif=motif,brouillon=.0135,teteuv=2.6,z=1.05),OUT,H)
