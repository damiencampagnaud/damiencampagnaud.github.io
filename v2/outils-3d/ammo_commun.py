# Ammonites : une coquille en spirale décrite par ses mesures, une loge creuse, un corps qui coulisse dedans.
# t compte les tours : 0 à l'ouverture, -1 un tour plus tôt. u va du dos de la spire (-1) au bord extérieur (+1).
from sculpte import *
import sculpte,inspect
# finit() de sculpte.py suppose un animal symétrique et répartit les poids au plus proche os. Ici : grille entière, coquille rigide.
_src=inspect.getsource(sculpte.finit).split('\n')
_src='\n'.join('    t0=time.time();d=s.d;c=s.c;y0=s.o[1]' if l.strip().startswith('t0=time.time();d=np.conc') else '' if l.strip().startswith('c=np.concatenate([s.c') else l for l in _src)
_src=_src.replace('for y in((1,-1) if e[1]>1e-5 else (1,)):','for y in (1,):').replace('W/=W.sum(1,keepdims=True)\n','W/=W.sum(1,keepdims=True);W=s.poids(v,W,o is lo)\n')
def apercu(lo,nom,out):                          # deux vues carrées, l'animal entier
    sc=bpy.context.scene;v=np.array([lo.matrix_world@Vector(b) for b in lo.bound_box]);c=(v.min(0)+v.max(0))/2;L=np.linalg.norm(v.max(0)-v.min(0))
    for o in list(bpy.data.objects):
        if o.type in('LIGHT','CAMERA'):bpy.data.objects.remove(o)
    for p,e,z in(((.5,-.9,1.1),14,.5),((-.9,-.3,.5),5,.4),((.5,1,.6),6,.4),((1.2,-.3,.1),4,.4)):
        l=bpy.data.lights.new('l','AREA');l.energy=e*L*L;l.size=z*L;o=bpy.data.objects.new('l',l);o.location=c+np.array(p)*L;o.rotation_euler=(Vector(c)-o.location).to_track_quat('-Z','Y').to_euler();sc.collection.objects.link(o)
    sc.world=bpy.data.worlds.new('w');sc.world.use_nodes=True;sc.world.node_tree.nodes['Background'].inputs[0].default_value=(.035,.06,.07,1)
    cam=bpy.data.cameras.new('c');cam.lens=60;co=bpy.data.objects.new('c',cam);sc.collection.objects.link(co);sc.camera=co
    sc.cycles.samples=24;sc.cycles.use_denoising=True;sc.render.resolution_x=sc.render.resolution_y=560;sc.view_settings.view_transform='AgX'
    for i,p in enumerate(((.25,-1.6,.12),(1.25,-.95,.35),(1.25,-.95,.35))):
        if i==2:
            if not any('bras' in b.name for b in bpy.data.objects['squelette'].data.bones):break
            retrait(nom)
        co.location=c+np.array(p)*L*1.02;co.rotation_euler=(Vector(c)-co.location).to_track_quat('-Z','Y').to_euler();sc.render.filepath=f'{out}/{nom}-{i}.png';bpy.ops.render.render(write_still=True)
_src=_src.replace('r.cage_extrusion=size*.012;r.max_ray_distance=size*.03','r.cage_extrusion=size*.0035;r.max_ray_distance=size*.011')
exec(_src)
def plein(x0,x1,y1,z0,z1,h):                     # grille des deux côtés
    s=S(x0,x1,y1,z0,z1,h);s.o[1]=-y1;s.n[1]=int(2*y1/h);s.ax[1]=s.o[1]+h*np.arange(s.n[1],dtype=np.float32);s.d=np.full(s.n,9.,np.float32);s.c=np.zeros(s.n+[3],np.float32);return s
smin=lambda a,b,k:(lambda h:b+(a-b)*h-k*h*(1-h))(np.clip(.5+.5*(b-a)/k,0,1))
bosse=lambda x,l:np.exp(-(((x+.5)%1-.5)/l)**2)    # une bosse par unité de x
class Ammo:
    """R rayon à l'ouverture ; wer élargissement par tour ; tours ; hr hauteur du tour / rayon ; wr largeur / rayon ; n forme de la section ; phi angle de l'ouverture"""
    loge=.55;paroi=.03;soude=.022;plan=True;recul=2.;phi=math.radians(-62)
    def __init__(s,**k):s.__dict__.update(k)
    rho=lambda s,t:s.R*s.wer**t
    H=lambda s,t:s.hr*s.rho(t)
    L=lambda s,t:s.wr*s.rho(t)
    forme=lambda s,u,t:1.                          # largeur relative selon la hauteur dans le tour
    relief=lambda s,t,u,v,k:0.                      # en fraction du rayon local
    def tube(s,x,y,z,tour):                        # -> distance, t, u, v pour un tour donné
        # plan de la spire : (x,z), y sur le côté
        r=np.hypot(x,z);f=((s.phi-np.arctan2(z,x))%(2*np.pi))/(2*np.pi);t=-(f+tour);R=s.rho(t);H=s.H(t)/2;L=s.L(t)/2
        u=(r-R+H)/H;v=y/(L*s.forme(np.clip(u,-1.2,1.2),t));q=(np.abs(u)**s.n+np.abs(v)**s.n)**(1/s.n)
        d=(q-1)*np.minimum(H,L)*.92;d=np.where(t<-s.tours,9.,d);return d.astype(np.float32),t,u,v,R
    def coquille(s,x,y,z,detail=False):
        D=T=U=V=None
        for k in range(int(math.ceil(s.tours))):
            d,t,u,v,R=s.tube(x,y,z,k);b=s.relief(t,u,v,R);w=d-b*R
            if k==0:                                # la loge d'habitation est creuse
                e=s.paroi*s.R;creux=d+e
                if s.plan:creux=np.maximum(creux,s.rho(t-1)*.95-np.hypot(x,z))
                w=np.where(t>-s.loge,np.maximum(w,-creux),w)
            if D is None:D,T,U,V=w,t,u,v
            else:m=w<D;D=smin(D,w,s.soude*np.minimum(R,s.R)).astype(np.float32);T=np.where(m,t,T);U=np.where(m,u,U);V=np.where(m,v,V)
        return (D,T,U,V) if detail else D
    # repère à l'ouverture : centre, avant, haut (vers l'intérieur de la spire), côté
    def repere(s):
        ri=max(s.rho(0)-s.H(0),s.rho(-1) if s.H(0)>s.rho(0)-s.rho(-1) else 0);e=s.paroi*s.R;rb=(s.rho(0)+ri)/2;bh=(s.rho(0)-ri)/2-e;bl=s.L(0)/2*float(s.forme(np.array(.3),0.))-e
        c,z=math.cos(s.phi),math.sin(s.phi);return A(rb*c,0,rb*z),A(-z,0,c),A(-c,0,-z),A(0,1,0),bh,bl
    def centre(s,t):o=s.repere()[0];k=np.linalg.norm(o)/s.rho(0);a=s.phi+2*math.pi*t;return A(s.rho(t)*k*math.cos(a),0,s.rho(t)*k*math.sin(a))
    def pivot(s):                                  # cercle qui suit la loge : l'animal y coulisse en tournant autour de son centre
        p,q,r=[s.centre(t).astype(float) for t in(0,-.13,-.26)];a,b=q-p,r-p;n=np.cross(a,b);c=p+(np.cross(n,a)*(b@b)+np.cross(b,n)*(a@a))/(2*(n@n));return c.astype(np.float32),(n/np.linalg.norm(n)).astype(np.float32)
def tourne(p,c,axe,a):                             # rotation d'un point autour d'un axe
    v=p-c;return c+v*math.cos(a)+np.cross(axe,v)*math.sin(a)+axe*(axe@v)*(1-math.cos(a))
def retrait(nom):
    from mathutils import Quaternion
    ao=bpy.data.objects['squelette'];c,axe,an,f=RET;bpy.context.view_layer.update()
    def tour(n,ax,a):
        b=ao.pose.bones[n];b.rotation_mode='QUATERNION';b.rotation_quaternion=Quaternion(b.bone.matrix_local.to_3x3().inverted()@Vector(ax),a)
    tour('corps',axe,an)
    for n in ao.pose.bones.keys():
        if n.startswith('bras') and n[5]=='a':
            b=ao.data.bones[n];d=(b.tail_local-b.head_local).normalized();x=d.cross(Vector(f));tour(n,x.normalized(),x.length*.9)
    bpy.context.view_layer.update()
def ammonite(nom,m,h,peau,chair,boite,tris=15000,tex=1536,rough=.38,bras=1.,yeux=(.02,.015,.012),seul=False):     # seul : la coquille vide
    s=plein(*boite,h);t0=time.time()
    X,Y,Z=[a.astype(np.float32) for a in np.meshgrid(*s.ax,indexing='ij',sparse=True)]
    sh=np.empty(s.n,np.float32)
    for i in range(0,s.n[0],24):sh[i:i+24]=np.broadcast_to(m.coquille(X[i:i+24],Y,Z),(min(24,s.n[0]-i),s.n[1],s.n[2]))
    # le corps : un manteau dans la loge, la tête, cinq paires de bras courts, l'entonnoir
    o,f,ht,la,bh,bl=m.repere();c,axe=m.pivot();g=.91;s_large=bl;bl=min(bl,bh*1.35);a=min(bh,bl)*g;rw=min(1.7,s_large/bh) if m.plan else 1.
    P=lambda x,y=0.,z=0.:o+f*x*bh+la*y*bl+ht*z*bh   # x vers l'avant, en demi-hauteurs d'ouverture
    ray=np.linalg.norm(o-c);sens=1 if np.linalg.norm(tourne(o,c,axe,.05)-(o+f*.05*ray))<np.linalg.norm(tourne(o,c,axe,-.05)-(o+f*.05*ray)) else -1
    q=lambda d:tuple(tourne(o,c,axe,-sens*d*bh/ray))
    def tubeo(pts,col,k,n=6):s.chain([(*p,r) for p,r in pts],col,k,n)
    C,C2=chair
    s.chain([(*q(1.5),a*.5,rw),(*q(1.0),a*.84,rw),(*q(.5),a*.9,rw),(*P(0),a*.88,rw),(*P(.42),a*.8,(1+rw)/2),(*P(.8),a*.66,1),(*P(1.12),a*.5,1)],C,.04*bh,6)
    for y in(1,-1):
        ey=min(1,bh/bl)*(1+rw)/2
        s.ell(P(.45,y*.5*ey,.12),(a*.42,a*.36,a*.42),C,.12*bh)      # le globe de l'oeil
        d=P(.5,y*(.8*min(1,bh/bl)+(ey-min(1,bh/bl))*.62),.16);s.oeil(d,a*.27,yeux)
    tubeo([(tuple(P(.1,0,-.6)),a*.27),(tuple(P(.55,0,-.74)),a*.23),(tuple(P(.95,0,-.86)),a*.19)],C2,.08*bh);s.ell(P(1.1,0,-.9),(a*.16,)*3,(.03,.015,.012),.03*bh,cut=True)      # l'entonnoir, pour nager en crachant de l'eau
    B=[]
    for i,g_ in enumerate((78,42,6,-30,-64)):
        g_=math.radians(g_);cy,sz=math.cos(g_),math.sin(g_);l=(1.5,1.6,1.7,1.65,1.45)[i]*bras
        for y,cote in((1,'_G'),(-1,'_D')):
            w=min(1,bh/bl);Q=[P(.95,y*.3*cy*w,.3*sz),P(.95+.3*l,y*.42*cy*w,.42*sz),P(.95+.62*l,y*.6*cy*w,.6*sz),P(.95+.88*l,y*.72*cy*w,.7*sz),P(.95+l*1.1,y*.74*cy*w,.68*sz-.04)];rr=(.235,.2,.155,.105,.055);tubeo([(tuple(p),a*r) for p,r in zip(Q,rr)],C2,.05*bh,7);B.append((i,cote,Q))
    mou=np.maximum(s.d,2.4*s.h-sh)
    if seul:mou[:]=9.;s.eyes=[]
    cm=s.c;s.sh,s.mou=sh,mou;s.c=np.where((sh<mou)[...,None],A(1,1,1),cm).astype(np.float32);s.d=np.minimum(sh,mou)
    if seul:B=[]
    # os : la coquille, le corps qui pivote dans la loge, la tête, les bras
    s.os('coquille',(0,0,0),(0,0,m.R*.5),'',1);s.os('corps',tuple(c),tuple(c+A(0,.001,m.R*.3)),'coquille',.001);s.os('tete',tuple(P(0)),tuple(P(.9)),'corps',.8*bh)
    for i,cote,Q in B:s.os(f'bras{i}a{cote}',tuple(Q[0]),tuple(Q[2]),'tete',.2*bh);s.os(f'bras{i}b{cote}',tuple(Q[2]),tuple(Q[4]),f'bras{i}a{cote}',.2*bh)
    noms=[b[0] for b in s.bones]
    def lit(G,v):i=np.clip(np.rint((v-s.o)/s.h).astype(int),0,np.array(s.n)-1);return G[tuple(i.T)]
    s.est=lambda v:lit(sh,v)<lit(mou,v)            # vrai sur la coquille
    def poids(v,Wt,corps):
        Wt=Wt.copy();Wt[:,noms.index('coquille')]=0;Wt[:,noms.index('corps')]=0;Wt/=Wt.sum(1,keepdims=True)+1e-12
        if corps:k=s.est(v);Wt[k]=0;Wt[k,noms.index('coquille')]=1
        else:Wt[:]=0;Wt[:,noms.index('tete')]=1
        return Wt
    s.poids=poids;global RET;RET=(c,axe,sens*-m.recul*bh/ray,tuple(float(q_) for q_ in f))
    def peindre(p,n,col):
        k=s.est(p);D,T_,U,V_=m.coquille(p[:,0],p[:,1],p[:,2],True);ci,di=peau(p,n,T_,U,V_)
        f_=fbm(p*7/bh,4);tache=ss(.5,.62,fbm(p*4.5/bh,3,5));cm_=col*(.7+.6*f_)[:,None];cm_=mel(cm_,C2,tache*.55);cm_=mel(cm_,np.array(C)*.35,ss(.62,.7,fbm(p*11/bh,3,9))*.5)
        return np.where(k[:,None],ci,cm_).astype(np.float32),np.where(k,di,.012*bh*(f_-.45))
    print('grille',s.n,round(time.time()-t0),'s','pivot',[round(float(v),2) for v in c],'sens',sens,'rayon',round(float(ray),2),'bh',round(float(bh),2))
    finit(s,nom,peindre,tris,tex,rough,sys.argv[-1]+'/out')
