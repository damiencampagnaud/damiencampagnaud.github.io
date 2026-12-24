import sys;sys.path.insert(0,sys.argv[-1]);from sculpte import *
# Echinosphaerites aurantium, thèque de 3,2 cm (Orviku 1927 : 16 à 46 mm, le plus souvent 25 à 35) : boule un peu rétrécie vers l'attache, petits bras fourchus autour de la bouche. Axe z
B=(.62,.42,.22);M=(.66,.5,.3);R=1.6;zc=1.78
s=S(-1.8,1.8,1.8,-.06,4.6,.0125)
s.ell((0,0,zc),(R,R,R),B,.02);s.chain([(0,0,-.02,.4),(0,0,.1,.32),(0,0,.4,.62),(0,0,.8,1.0)],B,.18,6)
s.chain([(0,0,3.28,.3),(0,0,3.46,.2),(0,0,3.54,.13)],M,.07,5);s.ell((0,0,3.6),(.07,.07,.12),(.05,.02,.015),.02,cut=True)
s.os('corps',(0,0,.1),(0,0,2.9),'',1.7)
for i,a in enumerate((60,180)):                 # la symétrie donne trois bras : 60, 180 et 300 degrés
    a=math.radians(a);u=A(math.cos(a),abs(round(math.sin(a),6)),0);v=A(-u[1],u[0],0);o=A(0,0,3.44)+u*.1;b=o+u*.3+A(0,0,.2);s.chain([(*o,.085),(*(o+u*.16+A(0,0,.12)),.075),(*b,.062)],M,.03,5);sy=i==0
    for j,e in enumerate((1,-1) if sy else (1,)):
        c1=b+u*.16+v*.17*e+A(0,0,.27);c2=c1+u*.02+v*.1*e+A(0,0,.34);s.chain([(*b,.06),(*c1,.048),(*c2,.026)],M,.025,6);s.os('bras%d%d'%(i,j),b if sy else b+A(0,.02,0),c2,'corps',.1,True)
        q=(b+c1)/2;s.chain([(*c1,.04),(*(c1+u*.2-v*.02*e+A(0,0,.2)),.022)],M,.02,4)
def peau(p,n,c):
    z=p[:,2];co=(np.linalg.norm(p-A(0,0,zc),axis=1)<R+.06)|(z<1);q=p*2.6+7;d=cell(q);f=fbm(p*1.1,4);m=fbm(p*9,3,5);g_=fbm(p*A(3,3,3)+20,3,8)
    k=mel(c,(.42,.22,.12),ss(.42,.68,f)*.65);k=mel(k,(.8,.64,.4),ss(.2,.6,d)*co*.4);k=mel(k,(.17,.09,.05),co*ss(.09,.0,d)*.85);k=mel(k,(.34,.27,.18),ss(.8,.0,z)*.5)
    st=np.sin(d*55)*co*ss(.06,.16,d)
    return k*(.5+.38*m)[:,None]*(1+.09*st)[:,None],np.where(co,.028*ss(.0,.16,d)-.02+.004*st+.006*(m-.5),.004*np.sin(z*60))
finit(s,'echinosphaerites',peau,14000,1280,.62,sys.argv[-1]+'/out')
