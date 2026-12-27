# Singes et hominidés : membres pliés, mains, pieds, visage, pelage. S'utilise avec bipede.py (repère de la tête). Mètres, x vers l'avant, y à gauche, z vers le haut.
from bipede import *
from types import SimpleNamespace
NU,ONGLE=(0,0,1),(0,1,0)                                         # peau nue ; ongles
un=lambda v:A(*v)/np.linalg.norm(A(*v))
def ik(a,c,l1,l2,vers):                                          # coude ou genou, plié du côté « vers »
    a,c=A(*a),A(*c);v=c-a;d=min(float(np.linalg.norm(v)),(l1+l2)*.999);v=v/np.linalg.norm(v);m=(l1*l1-l2*l2+d*d)/(2*d);w=A(*vers);w=w-v*(w@v);w/=np.linalg.norm(w);return a+v*m+w*math.sqrt(max(0,l1*l1-m*m))
def membre(s,P,R,k,mol=1.):                                      # P : attache, pli, bout ; R : attache, milieu, pli, dessous, milieu, bout ; mol : muscle à l'arrière du bas
    a,b,c=[A(*p) for p in P];m=lambda p,q,t:p+(q-p)*t;av=un(b-m(a,c,.5)) if np.linalg.norm(b-m(a,c,.5))>1e-4 else A(1,0,0)
    s.chain([(*a,R[0]),(*m(a,b,.4),R[1]),(*m(a,b,.8),(R[1]+2*R[2])/3),(*b,R[2])],k=k,n=6);s.chain([(*b,R[2]),(*m(b,c,.25),R[3]),(*m(b,c,.6),R[4]),(*c,R[5])],k=k*.5,n=6)
    s.chain([(*(m(a,b,.15)+av*R[1]*.25),R[1]*.60),(*(m(a,b,.45)+av*R[1]*.42),R[1]*.66),(*(m(a,b,.85)+av*R[2]*.2),R[2]*.6)],k=k*.7,n=5);s.chain([(*(m(a,b,.15)-av*R[1]*.25),R[1]*.60),(*(m(a,b,.5)-av*R[1]*.40),R[1]*.62),(*(m(a,b,.95)-av*R[2]*.25),R[2]*.55)],k=k*.7,n=5)
    s.chain([(*(m(b,c,.03)-av*R[2]*.2*mol),R[3]*.60),(*(m(b,c,.28)-av*R[3]*.40*mol),R[3]*.74),(*(m(b,c,.70)-av*R[4]*.1*mol),R[4]*.60)],k=k*.6,n=5);s.ell(tuple(b+av*R[2]*.35),(R[2]*.62,)*3,k=k*.5)
def main_(s,W,d,e,n,L,curl=.5,ep=1.,larg=1.,pouce=(1.,.75,.35),doigts=(.50,.56,.52,.42),col=NU,pl=0.):      # W : poignet ; d : vers les doigts ; e : côté du pouce ; n : côté de la paume ; pouce : longueur, écart, vers la paume
    W=A(*W);d=un(d);e=un(A(*e)-d*(A(*e)@d));n=un(A(*n)-d*(A(*n)@d)-e*(A(*n)@e));p=lambda q:tuple(float(x) for x in q);off=[q*larg for q in(.125,.043,-.040,-.118)];r=.050*L*ep
    for i,o in enumerate(off):
        b=W+d*(.46-.03*abs(i-1.3))*L+e*o*L;s.chain([(*p(W+e*o*.55*L),r*1.35),(*p(W+(b-W)*.5+e*o*.15*L-n*.10*r),r*1.30),(*p(b),r*1.22)],col if pl else CHAIR,k=.020*L*4,n=4)
        q=b;q0=b;dd=un(d+e*o*.35)
        for j,(f,g) in enumerate(((.46,.35),(.31,.95),(.23,1.45))):
            a=curl*g;v=dd*math.cos(a)+n*math.sin(a);q1=q+v*doigts[i]*L*f;R_=r*(1.-.10*j);s.chain([(*p(q),R_*1.06),(*p((q+q1)/2),R_*.93),(*p(q1),R_*(.98 if j<2 else .80))],col,k=.0028,n=4);q=q1
        w=dd*math.sin(a)-n*math.cos(a);s.ell(p(q-v*r*.25+w*r*.52),(r*.62,r*.52,r*.30),ONGLE,k=.0008,rot=np.stack([v,np.cross(w,v),w],1))
    lo,ec,pa=pouce;b=W+d*.10*L+e*.10*L*larg;v=un(d*(1-.6*ec)+e*ec+n*pa);q=b;s.chain([(*p(W+d*.04*L),r*1.4),(*p(b+v*.10*L),r*1.55),(*p(b+v*.19*L*lo),r*1.25)],CHAIR if not pl else col,k=.05*L,n=4);q=b+v*.19*L*lo
    for f,g in((.17,.0),(.13,.25)):v2=un(v*math.cos(g)+(d*.6+n*.4)*math.sin(g));q1=q+v2*f*L*lo;s.chain([(*p(q),r*1.15),(*p((q+q1)/2),r*1.02),(*p(q1),r*(1.05 if f>.15 else .88))],col,k=.0030,n=4);q=q1
    w=un(e*.3-n);w=un(w-v2*(w@v2));s.ell(p(q-v2*r*.2+w*r*.58),(r*.68,r*.62,r*.30),ONGLE,k=.0008,rot=np.stack([v2,np.cross(w,v2),w],1))
def oeil(s,t,x,y,z,r,cote=.28,ouvre=.62):                        # regard vers l'avant : orbite, deux paupières, globe
    t.ye=(x,y,z,r)
    for g in(1,-1):
        E=A(x,g*y,z);f=un((1,g*cote,-.04));u=un((-f[1],f[0],0))*g;v=np.cross(f,u)*g;w=lambda q:t.w(*q);s.ell(w(E+f*r*.55),(1.05*r,1.35*r,1.10*r),k=.40*r,rot=t.R@np.stack([f,u,v],1),cut=True)
        for sn,ha,ra in((1,ouvre,.30),(-1,ouvre*.80,.25)):
            s.chain([(*w(E+f*r*(.62+.10*math.sin(a))+u*r*1.12*math.cos(a)+v*sn*r*(ha*math.sin(a)**.8+.06)),ra*r) for a in np.linspace(.12,math.pi-.12,7)],NU,k=.22*r,n=3)
            s.chain([(*w(E+f*r*.40+u*r*1.25*math.cos(a)+v*sn*r*((ha+.42)*math.sin(a)**.8+.05)),.36*r) for a in np.linspace(.12,math.pi-.12,7)],NU,k=.40*r,n=3)
        s.yeux.append((w(E-f*r*.04),r*.98,t.R@f))
def pavillon(s,t,x,y,z,h,l):                                     # oreille ronde : fond, bord, creux
    for g in(1,-1):
        s.ell(t.w(x,g*y,z),(l*.92,.0055,h*.95),NU,k=.004,rot=t.R@np.array([[.90,.43*g,0],[-.43*g,.90,0],[0,0,1]]).T)
        P=[(x+l*(.80*math.cos(a)),g*(y+.004-.45*l*math.cos(a)),z+h*math.sin(a),.0042 if a<4.6 else .0050) for a in np.linspace(.55,5.0,10)];t.ch(P,NU,k=.004,n=3);t.el((x+l*.15,g*(y+.0065),z+.05*h),(l*.50,.0060,h*.56),NU,k=.004,cut=True)
def visage_nu(p,cx,ry,rz,cz,flou=.10):return ss(1+flou,1-flou,np.sqrt((p.ly/ry)**2+((p.lz-cz)/rz)**2)+.30*(p.f2-.5)+.10*(p.f1-.5))*ss(cx-.012,cx+.012,p.lx+.010*(p.f2-.5))
def reperes_p(s,t,V,N,mat):                                      # p.d[nom] : proximité (rayons) de chaque os
    p=SimpleNamespace();p.V,p.N=V,N;p.gu,p.on,p.co=[np.clip(m,0,1) for m in mat.T];p.x,p.y,p.z=V.T;p.ay=np.abs(p.y);p.lx,p.ly,p.lz=t.loc(V);p.n=lambda q,o=3,g=1:fbm(V*q,o,g);p.f1,p.f2,p.f3=p.n(9,4,1),p.n(45,3,5),p.n(150,2,3);p.d={};p.a={}
    for n,a,b,_,r in s.bones:
        q=b-a;e=np.clip(((V-a)@q)/(q@q),0,1);d=np.linalg.norm(V-a-e[:,None]*q,axis=1)/r;c=n[:-2] if n[-2:] in('_G','_D') else n
        if c in p.d:m=d<p.d[c];p.d[c]=np.where(m,d,p.d[c]);p.a[c]=np.where(m,e,p.a[c])
        else:p.d[c],p.a[c]=d,e
    return p
def meches_p(p,L,f=130,l=9):                                     # L : (sens du poil, poids) dans l'ordre, le dernier l'emporte ; -> 0 à 1
    o=0
    for i,(d,w) in enumerate(L):d=un(d);u=p.V@d;q=fbm((p.V-u[:,None]*d)*f+(u*f/l)[:,None]*d+1.6*A(1,.5,1)*(p.n(7,2,40+i)-.5)[:,None],3,11+i);o=q if i==0 else o*(1-w)+q*w
    return o
def touffes(s,t,sens,poids,amp,f=130,l=9):                        # mèches sculptées, avant finit : le contour devient poilu ; sens(p) : comme meches_p ; poids(p) : 0 sur la peau nue
    B=np.argwhere(np.abs(s.d)<amp*2.2);T=tuple(B.T)
    for i in range(0,len(B),400000):
        q=tuple(c[i:i+400000] for c in T);V=(B[i:i+400000]*s.h+s.o).astype(np.float32);p=reperes_p(s,t,V,None,np.clip(s.c[q],0,1));s.d[q]-=(amp*poids(p)*(meches_p(p,sens(p),f,l)-.40)*1.6).astype(np.float32)
