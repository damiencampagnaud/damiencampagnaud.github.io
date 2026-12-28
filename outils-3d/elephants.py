# Mammouths : pieds, trompe, défenses, oreilles, os et peau plissée. S'utilise avec primates.py ; chaque espèce apporte ses mesures. Mètres, z = 0 au sol.
from primates import *
IV,SA=(0,0,1),(0,1,0)      # ivoire, ongles
def dehors(s,x,z,y0=.05):                                          # demi-largeur du volume en (x,z)
    i,k=int((x-s.o[0])/s.h),int((z-s.o[2])/s.h);j=np.nonzero(s.d[i,:,k]<0)[0];return float(s.ax[1][j.max()]) if len(j) else y0
def pied(s,x,y,r,av,h=.62,e=1.):                                   # colonne, sole ronde, ongles ; av : pied avant ; e : échelle
    s.chain([(x-.01,y,h,r*.66),(x+.02,y,h*.68,r*.72,1.03),(x+.055*e,y,h*.39,r*.90),(x+.075*e,y,.11*e,r)],k=.05*e,n=5);s.ell((x+.075*e,y,.075*e),(r*1.10,r*1.03,.105*e),k=.05*e);s.ell((x-.13*e,y,.12*e),(r*.50,r*.57,.11*e),k=.06*e)
    for a in((-60,-20,20,60) if av else (-50,-17,17,50)):
        a=math.radians(a);d=A(math.cos(a),math.sin(a),0);R_=np.stack([d,A(-d[1],d[0],0),A(0,0,1)],1);s.ell((x+.075*e+d[0]*r*.99,y+d[1]*r*.95,.080*e),(.050*e,.070*e,.066*e),k=.03*e,rot=R_);s.ell((x+.075*e+d[0]*r*1.10,y+d[1]*r*1.06,.070*e),(.040*e,.074*e,.060*e),SA,.006,R_)
def trompe(s,TR,k=.07,e=1.):                                       # TR : stations (x,z,rayon,largeur) ; bout à deux doigts, le grand devant, le large derrière
    s.chain([(x,0,z,r,q) for x,z,r,q in TR],k=k,n=8);a,b=[A(q[0],0,q[1]) for q in TR[-2:]];d=un(b-a);f=un(A(-d[2],0,d[0]));f=f if TR[-2][0]<1e9 else -f;r=TR[-1][2]      # f : face de devant de la trompe
    s.chain([(*(b-d*r*.3+f*r*.55),r*.62),(*(b+d*r*.75+f*r*.62),r*.46),(*(b+d*r*1.45+f*r*.38),r*.26)],k=r*.4);s.ell(tuple(b+d*r*.35-f*r*.55),(r*.55,r*.95,r*.45),k=r*.4,rot=np.stack([d,A(0,1,0),f],1))
    for y in(1,-1):s.ell(tuple(b+d*r*.75+A(0,y*r*.36,0)),(r*.50,r*.24,r*.30),GUEULE,.006,np.stack([d,A(0,1,0),f],1),True)
def tete_m(s,M=lambda x,z:(x,z),e=1.):                             # tête de mammouth, tracée sur le Colomb : crâne haut en pointe, front creux, fourreaux des défenses vers le bas ; M : place un point du profil, e : épaisseurs
    def ch(P,k):s.chain([(M(q[0],q[2])[0],q[1]*e,M(q[0],q[2])[1],q[3]*e,*q[4:]) for q in P],k=k,n=6)
    ch([(3.98,0,3.52,.34,1.10),(4.20,0,3.50,.37,1.18),(4.42,0,3.36,.35,1.18),(4.60,0,3.16,.31,1.16),(4.74,0,2.94,.27,1.16)],k=.08)
    ch([(4.02,0,3.68,.28,1.05),(4.24,0,3.80,.255,1.05),(4.36,0,3.855,.235,1.0)],k=.12);ch([(4.40,0,3.72,.22,1.35),(4.53,0,3.48,.25,1.35),(4.64,0,3.28,.27,1.25)],k=.12)      # sommet du crâne, front
    for y in(1,-1):
        ch([(4.10,y*.36,3.36,.11),(4.32,y*.42,3.31,.095),(4.52,y*.385,3.29,.085),(4.66,y*.31,3.24,.08)],k=.08);ch([(4.44,y*.335,3.58,.065),(4.58,y*.345,3.53,.062),(4.71,y*.29,3.43,.055)],k=.06)      # pommette, arcade
        q=M(4.30,3.62);s.ell((q[0],y*.455*e,q[1]),(.17*e,.065*e,.13*e),k=.09,cut=True)                                         # creux de la tempe
        ch([(4.06,y*.28,3.36,.17),(4.02,y*.28,3.08,.18),(4.14,y*.24,2.93,.145),(4.30,y*.16,2.85,.13),(4.42,y*.08,2.73,.105)],k=.08);ch([(4.18,y*.31,3.20,.13),(4.36,y*.30,3.10,.14),(4.54,y*.27,3.00,.12)],k=.08)      # mâchoire, joue
        ch([(4.62,y*.25,3.06,.170),(4.76,y*.29,2.86,.162),(4.88,y*.335,2.66,.150)],k=.07);ch([(4.875,y*.340,2.635,.140),(4.895,y*.350,2.59,.134)],k=.03)      # fourreau de la défense, bourrelet de peau
class Defenses:
    def __init__(D,s,TU,k=.010):                                   # TU : ligne centrale (x,y,z,rayon), côté gauche
        D.TU=TU
        for y in(1,-1):s.chain([(a,y*b,c,r) for a,b,c,r in TU],IV,k,n=9)
        D.C=cat(TU,8);D.L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(D.C[:,:3],axis=0),axis=1))]
    def os(D,s,n=5,parent='tete'):                                 # chaîne d'os immobiles : la défense suit la tête, jamais la trompe
        q=[D.TU[i] for i in np.linspace(0,len(D.TU)-1,n+1).round().astype(int)]
        for y,c in((1,'_G'),(-1,'_D')):
            for i,(a,b) in enumerate(zip(q[:-1],q[1:])):s.os(f'defense{i}{c}',(a[0],y*a[1],a[2]),(b[0],y*b[1],b[2]),parent if i==0 else f'defense{i-1}{c}',.16)
    def ou(D,V):                                                   # -> distance le long de la défense (0 à 1), écart à l'axe
        q=V*A(1,0,1)+A(0,1,0)*np.abs(V[:,1:2]);j=np.concatenate([((q[i:i+20000,None]-D.C[None,:,:3])**2).sum(2).argmin(1) for i in range(0,len(q),20000)]) if len(q) else np.zeros(0,int);return D.L[j]/D.L[-1],q-D.C[j,:3]
    def ivoire(D,V,m):                                             # couleur et relief là où m est vrai : tachée à la base, veines en long, pointe polie
        l,o=D.ou(V[m]);g=np.stack([l*D.L[-1]*4.5+o[:,0]*30,o[:,1]*46,o[:,2]*46],1).astype(np.float32);v,w=fbm(g,3,82),fbm(V[m]*7,4,81);c=mel(np.broadcast_to(A(.230,.150,.080),(len(l),3)),A(.480,.370,.225),ss(.0,.30,l+.10*(w-.5)));c=mel(c,A(.560,.460,.310),ss(.6,1.,l));c=mel(c,A(.170,.105,.060),ss(.56,.80,w+.20*ss(.25,.0,l))*.55*ss(.9,.3,l));return c*(.80+.40*v)[:,None],.0022*(v-.5)
def oreille_e(s,t,b,y,e,rec=1.):                                   # pavillon plat, plaqué vers l'arrière ; b : attache (repère de la tête) ; e : échelle ; -> attache, milieu
    b=t.w(b[0],y*b[1],b[2]);w1,w2=un((-.72,y*.60,-.05)),un((-.95,y*.26*rec,-.14));up=un((.10,0,1.));R1,R2=[np.stack([un(np.cross(w,up)),w,np.cross(un(np.cross(w,up)),w)],1) for w in(w1,w2)];P=lambda a,c,u:tuple(b+(w1*a+w2*c+up*u)*e);q=max(1.,.034/(.037*e))
    s.chain([(*P(0,0,.13),.055*e),(*P(.02,0,0),.075*e),(*P(0,0,-.13),.055*e)],k=.05*e);s.ell(P(.17,0,0),(.038*e*q,.21*e,.30*e),k=.03,rot=R1);s.ell(P(.24,.13,-.03),(.037*e*q,.20*e,.30*e),k=.04*e,rot=R2);s.ell(P(.20,.05,-.27),(.036*e*q,.15*e,.20*e),k=.04*e,rot=R2)
    s.chain([(*P(.05,.02,.24),.034*e*q),(*P(.16,.04,.27),.036*e*q),(*P(.26,.12,.22),.036*e*q),(*P(.28,.25,.08),.034*e*q),(*P(.22,.27,-.12),.032*e*q)],k=.045);return b,A(*P(.24,.18,-.05))
def plis_e(s,t,p,co,mb,tr,te,ore,at,xc,xe,zv,zj):                 # plis de la peau d'éléphant ; xc : cou (début, fin) ; xe : arrière de l'épaule ; zv : ventre ; zj : coude, poignet -> relief, ombre des creux
    x,y,z,N=p.x,p.y,p.z,p.N;n=p.n;f0,f1,f2,f3=n(1.1,3,3),n(3.2,4,1),n(9,3,5),n(26,3,7)
    w=.13*(f1-.5)+.060*(f2-.5)+.10*(f0-.5);a1=pli((x*.88+z*.48+w)/.120,.12)*ss(.44,.66,n(2.2,4,71));a2=pli((z*.95-x*.31+1.1*w)/.105,.12)*ss(.46,.68,n(2.4,4,73));a3=pli((p.ay*.7+x*.72+w)/.095,.12)*ss(.50,.70,n(2.6,4,74));rs=np.maximum.reduce([a1,.8*a2,.7*a3])*(1-tr)*(1-ore)*(1-.35*te)*(.45+.55*f2)
    jo=sum(np.exp(-((z-q+.10*(f1-.5))/l)**2)*g for q,l,g in((zj[0],.27,1.),(zj[1],.20,.9),(.30,.10,.6)))*mb;pj=pli((z+.05*(f1-.5)+.12*np.abs(N[:,1])*(f2-.5)+.02*(f2-.5))/.066,.20)*np.clip(jo,0,1)
    an=pli((at+.010*(f2-.5)+.050*(f1-.5))/.056,.24)*tr*ss(.03,.40,at)*(.55+.45*ss(-.9,.2,N[:,0]))
    m=(xc[0]+xc[1])/2;pc=(.25+.75*ss(.40,.62,n(2.6,3,75)))*pli((x+.22*(z-zv)+.16*(f1-.5)+.05*(f2-.5))/.105,.16)*.75*ss(xc[0],xc[0]+.13,x)*ss(xc[1]+.05,xc[1]-.08,x)*(1-te)*(z>zv-.6)+pli((x-.20*(z-zv+.5)+.10*(f1-.5))/.15,.10)*ss(xe-.27,xe-.15,x)*ss(xe+.15,xe+.05,x)*ss(zv-1.3,zv-1.1,z)*ss(zv+.2,zv-.1,z)*co
    ex,ey,ez,er=t.ye;ro=np.hypot(p.lx-ex,(p.lz-ez)*1.15);py=pli((ro+.012*(f2-.5))/.034,.22)*ss(1.25*er,1.7*er,ro)*ss(4.4*er,2.6*er,ro)*(p.ay>.2)*te
    dep=.012*(f1-.5)+.005*(f2-.5)*(1-tr)-.0125*rs-.0140*pj-.0100*an*(.55+.9*f1)-.018*pc-.0085*py+.0022*(f3-.5)+ore*.0015*np.maximum(0,1-np.abs(np.sin(6.*np.arctan2(p.lz-.30,-(p.lx+.10)+.05)+2.2*f1))*3.2)
    return dep,np.clip(.95*rs+.85*pj+an+pc+.8*py,0,1),(f0,f1,f2,f3),ro/er
def franges(s,L,k=.5):                                              # longues mèches pendantes : L = (départ, direction, longueur, rayon) ; elles finissent en pointe
    for P,d,l,r in L:P=A(*P);d=un(d);g=A(0,0,-1);s.chain([(*(P-d*r*.6),r*.8),(*(P+d*l*.30),r),(*(P+(d*.62+g*.04)*l),r*.72),(*(P+(d*.94+g*.10)*l),max(.010,r*.16))],k=k*r,n=3)
def brin(V,d,f,k,al=10.):                                         # bruit étiré le long de d : une mèche garde sa teinte sur sa longueur ; f : mèches par mètre
    d=un(d);u=V@d;return fbm((V-u[:,None]*d)*f+(u*f/al)[:,None]*d+.9*(fbm(V*3,2,k+40)-.5)[:,None],3,k)
