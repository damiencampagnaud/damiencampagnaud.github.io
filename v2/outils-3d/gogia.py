import sys;sys.path.insert(0,sys.argv[-1]);from sculpte import *
# Gogia spiralis, d'après KUMIP 314064 (université du Kansas) : corps et tige 3,2 cm, bras vrillés d'environ 5 cm. Debout, axe z
B=(.5,.36,.2);M=(.62,.47,.27)
s=S(-4.3,4.3,4.2,-.06,8.2,.026)
s.chain([(0,0,-.02,.42),(0,0,.06,.36),(.02,0,.35,.29),(.03,0,.9,.3),(.02,0,1.4,.31),(0,0,1.75,.38),(0,0,2.2,.53),(0,0,2.65,.57),(0,0,2.98,.44),(0,0,3.12,.26)],B,.04,8)
s.os('base',(0,0,0),(0,0,1.3),'',.45);s.os('coupe',(0,0,1.4),(0,0,3.),'base',.62)
AZ=[(16,.62,5.3),(52,.9,4.7),(88,.5,5.4),(125,.8,4.8),(163,.66,5.2)]      # azimut, écart à la verticale, longueur : 5 bras, doublés par la symétrie
for i,(az,ec,l) in enumerate(AZ):
    az=math.radians(az);u=A(math.cos(az),math.sin(az),0);v=A(-math.sin(az),math.cos(az),0);C=[];p=A(0,0,3.0)+u*.26;N=170
    for k in range(N+1):
        t=k/N;e=ec*(.55+.75*t-.35*t*t);d=u*math.sin(e)+A(0,0,1)*math.cos(e);n=u*math.cos(e)-A(0,0,1)*math.sin(e);C.append((p.copy(),n));p=p+d*l/N
    tours=l/.36;P=[]
    for k,(q,n) in enumerate(C):
        t=k/N;R=.075*min(1,t*9)*(1-.45*t);a=2*math.pi*tours*t;w=q+n*R*math.cos(a)+v*R*math.sin(a);P.append((*np.maximum(w,[-9,.03,-9]),.062-.03*t))
    s.chain(P,M,.012,2)
    K=[C[j][0] for j in (0,int(N*.33),int(N*.67),N)]
    for j in range(3):s.os('bras%d%s'%(i,'abc'[j]),K[j],K[j+1],'bras%d%s'%(i,'abc'[j-1]) if j else 'coupe',.13,True)
def peau(p,n,c):
    z=p[:,2];r=np.hypot(p[:,0],p[:,1]);co=(z<3.1)&(r<.62);tg=ss(1.75,1.45,z);d=np.where(z<1.6,cell(p*A(6,6,8)+3),cell(p*4.2+3));f=fbm(p*2.2,4);m=fbm(p*8,3,5)
    k=mel(c,(.33,.2,.11),ss(.4,.65,f)*.6);k=mel(k,(.72,.58,.36),ss(.12,.4,d)*co*.45);k=mel(k,(.12,.07,.04),co*ss(.11,.0,d)*.85)
    k=mel(k,(.36,.17,.12),(~co)*ss(3.6,7.6,z)*.55);k=mel(k,(.2,.11,.06),co*ss(.25,.0,z)*.4)
    return k*(.72+.55*m)[:,None],np.where(co,.024*ss(.0,.22,d)-.02+.006*(m-.5),.006*np.sin(z*70))
finit(s,'gogia',peau,15000,1024,.75,sys.argv[-1]+'/out')
