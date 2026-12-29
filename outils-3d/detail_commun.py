# Vertébrés détaillés sculptés d'après squelette, sans planche (méthode du Dimetrodon). Mètres, x vers l'avant, y à gauche, z vers le haut.
# u : échelle de l'animal (1 pour les 4,6 m du Dimetrodon). Appel : Blender -b -P <animal>.py -- <outils-3d> <sortie> <finesse>
from sculpte import *
import bmesh
GUEULE,CHAIR=(1,0,0),(0,0,0)
tb=lambda x,t,b,hw,y=0.:(x,y,(t+b)/2,(t-b)/2,hw/((t-b)/2))       # station : haut, bas, demi-largeur
class Bete(S):
    def __init__(s,x0,x1,y1,z0,z1,h,u):
        S.__init__(s,x0,x1,y1,z0,z1,h);s.u=u;s.o[1]=-y1;s.n[1]=int(2*y1/h);s.ax[1]=s.o[1]+h*np.arange(s.n[1],dtype=np.float32);s.d=np.full(s.n,9.,np.float32);s.c=np.zeros(s.n+[3],np.float32);s.griffes=[];s.dents=[];s.yeux=[];s.membres=[]
    def chain(s,P,col=CHAIR,k=.05,n=6,cut=False):                # comme S.chain, mais chaque tronçon ne calcule que son voisinage
        P=[tuple(p)+((1.,) if len(p)==4 else ()) for p in P];Q=cat(P,n);R=Q[:,3]*np.maximum(1,Q[:,4]);m=k+R.max()+3*s.h
        sl,(X,Y,Z)=s.box(Q[:,:3].min(0)-m,Q[:,:3].max(0)+m);d=np.full((X.shape[0],Y.shape[1],Z.shape[2]),9.,np.float32)
        if not d.size:return
        ax=[X.ravel(),Y.ravel(),Z.ravel()]
        for a,b,ra,rb in zip(Q[:-1],Q[1:],R[:-1],R[1:]):
            g=k+max(ra,rb)+3*s.h;lo=np.minimum(a[:3],b[:3])-g;hi=np.maximum(a[:3],b[:3])+g;q=tuple(slice(*np.searchsorted(ax[i],(lo[i],hi[i]))) for i in range(3))
            x,y,z=X[q[0]],Y[:,q[1]],Z[:,:,q[2]];v=b[:3]-a[:3];L=float(v@v)+1e-12;t=np.clip(((x-a[0])*v[0]+(y-a[1])*v[1]+(z-a[2])*v[2])/L,0,1)
            r=np.maximum(a[3]+t*(b[3]-a[3]),1e-4);w=a[4]+t*(b[4]-a[4]);e=np.sqrt((x-a[0]-t*v[0])**2+((y-a[1]-t*v[1])/w)**2+(z-a[2]-t*v[2])**2)-r;d[q]=np.minimum(d[q],e*np.minimum(1,w))
        s.mix(sl,d,k,col,cut)
    def ell(s,c,r,col=CHAIR,k=.05,rot=None,cut=False):S.ell(s,c,r,col,k,rot,cut)
    def membre(s,P,R):                                           # P : attache, coude ou genou, poignet ou cheville
        k=s.u;a,b,c=[A(*p) for p in P];r=R;out=A(0,np.sign(a[1]),0);m=lambda p,q,t:p+(q-p)*t;s.membres.append((P,R))
        s.chain([(*a,r[0]),(*m(a,b,.45),r[1]),(*b,r[2])],k=.06*k,n=5);s.chain([(*b,r[2]),(*m(b,c,.3),r[3]),(*m(b,c,.7),r[4]),(*c,r[5])],k=.03*k,n=5)
        s.ell(tuple(b+out*.012*k),(r[2]*.95,r[2]*.85,r[2]*.9),k=.03*k)
        mu=m(a,b,.42);s.chain([(*(m(a,b,.1)+A(-.055,0,.02)*k),r[1]*.6),(*(mu+A(-.066,0,-.012)*k),r[1]*.74),(*(m(a,b,.9)+A(-.02,0,0)*k),r[2]*.6)],k=.05*k,n=4)
        mu=m(b,c,.3);s.chain([(*m(b,c,.02),r[2]*.6),(*(mu+(out*.03+A(-.022,0,.01))*k),r[3]*.74),(*m(b,c,.75),r[4]*.6)],k=.022*k,n=4)
        mu=m(a,b,.45);s.chain([(*(m(a,b,.12)+A(.05,0,.03)*k),r[1]*.62),(*(mu+(A(.052,0,.02)+out*.01)*k),r[1]*.66),(*(m(a,b,.92)+A(.012,0,.005)*k),r[2]*.55)],k=.03*k,n=4)
    def pied(s,c,l,cap,larg,L,ang,ep,k,griffe=None):             # L : longueur relative des doigts, du pouce au dernier ; ang : leur éventail ; ep : épaisseur ; bouts ronds sans griffe
        sg=np.sign(c[1]);x0,y0=c[0],c[1];n=len(L);uu=lambda a:(math.cos(cap+sg*a),math.sin(cap+sg*a));f=uu(0)
        s.chain([(x0,y0,.105*k,larg*.78),(x0+f[0]*.05*k,y0+f[1]*.05*k,.06*k,larg*.9,1.),(x0+f[0]*.1*k,y0+f[1]*.1*k,.043*k,larg*.72,1.25)],k=.03*k,n=5)
        s.ell((x0-f[0]*.012*k,y0-f[1]*.012*k,.036*k),(larg*.72,larg*.72,.036*k),k=.035*k)
        for i in range(n):
            d=uu(math.radians(ang[i]));t=(i-(n-1)/2)/((n-1)/2)*1.1*larg*.8;bx,by=x0+f[0]*.085*k-f[1]*t*sg,y0+f[1]*.085*k+f[0]*t*sg;q=l*L[i];p=lambda v,z,r:(bx+d[0]*v*q,by+d[1]*v*q,z*k,r*ep)
            s.chain([p(-.1,.045,1.05),p(.18,.043,.95),p(.36,.05,1.02),p(.56,.037,.86),p(.74,.038,.94),p(.95,.026,.86)],k=.014*k,n=4)
            if griffe:s.griffes.append((griffe,A(*p(.9,.028,0)[:3]),A(d[0],d[1],0),.052*k,.0135*k))
def lit(G,q):
    q=np.clip(q,0,np.array(G.shape[:3])-1.001);i=q.astype(int);w=(q-i).astype(np.float32);o=0
    for e in range(8):b=np.array([e&1,e>>1&1,e>>2&1]);k=np.prod(np.where(b,w,1-w),1);v=G[tuple((i+b).T)];o=o+v*(k[:,None] if v.ndim>1 else k)
    return o
pli=lambda v,l=.17:np.exp(-((v-np.round(v))/l)**2)               # sillon étroit entre deux bourrelets
def centres(p,seed=0,al=1.):                                     # cellules : distance au centre le plus proche, tirage de la cellule
    i=np.floor(p).astype(np.int64);d1=np.full(len(p),9.);t1=np.zeros(len(p))
    for x in(-1,0,1):
        for y in(-1,0,1):
            for z in(-1,0,1):
                q=i+np.array([x,y,z]);h=(q[:,0]*73856093^q[:,1]*19349663^q[:,2]*83492791^seed)&0xffffffff;g=np.stack([((h*m&0xffffffff)>>16)/65535 for m in(2654435761,1597334677,3812015801)],1)*al+(1-al)/2
                d=((q+g-p)**2).sum(1);m=d<d1;d1=np.where(m,d,d1);t1=np.where(m,((h*2246822519&0xffffffff)>>16)/65535,t1)
    return np.sqrt(d1).astype(np.float32),t1.astype(np.float32)
def reperes(s,V):                                                # par rapport aux pattes : proximité, avancée, articulations, attache
    u=s.u;n=len(V);D=np.full(n,9.,np.float32);K=np.zeros(n,np.float32);JO=D.copy();JU=K.copy();AT=D.copy()
    for Pm,Rm in s.membres:
        p=[A(*q) for q in Pm]+[A(Pm[2][0]+.14*u,Pm[2][1],.03*u)]
        for a,b,r0,o in((p[0],p[1],(Rm[1]+Rm[2])/2,0),(p[1],p[2],Rm[4],1),(p[2],p[3],Rm[5]*1.2,2)):
            v=b-a;L=np.linalg.norm(v);t=np.clip((V-a)@v/L**2,0,1);d=np.linalg.norm(V-a-t[:,None]*v,axis=1)/r0;m=d<D;D=np.where(m,d,D);K=np.where(m,o+t,K)
        for q,l in((p[1],Rm[2]),(p[2],Rm[5])):d=np.linalg.norm(V-q,axis=1)/l;dv=(p[2]-p[0])/np.linalg.norm(p[2]-p[0]);m=d<JO;JO=np.where(m,d,JO);JU=np.where(m,(V-q)@dv,JU)
        AT=np.minimum(AT,np.linalg.norm(V-p[0],axis=1))
    return D,K,JO,JU,AT
def cone(b,d,l,r,cb,aplat=1.,n=7,k=5):                           # base, direction, longueur, rayon, courbure
    d=d/np.linalg.norm(d);c0=np.cross(d,cb if np.linalg.norm(cb) else A(0,1,0));c0/=np.linalg.norm(c0);w=np.cross(d,c0);v=[];q=[]
    for i in range(k):
        t=i/k;c=b+d*l*t+cb*l*t*t;rr=r*(1-t**1.7)*(1+.18*math.sin(math.pi*min(1,t*1.6)));v+=[c+c0*rr*aplat*math.cos(a)+w*rr*math.sin(a) for a in np.linspace(0,2*math.pi,n,endpoint=False)]
    v.append(b+d*l+cb*l)
    for i in range(k-1):q+=[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for j in range(n)]
    q+=[((k-1)*n+j,(k-1)*n+(j+1)%n,k*n) for j in range(n)];return v,q
def mater(n,c,r):m=bpy.data.materials.new(n);m.use_nodes=True;b=m.node_tree.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(*c,1);b.inputs['Roughness'].default_value=r;return m
def voisins(W,bones,me):                                          # un point ne suit que les os de sa partie du corps : une main près de la cuisse ne s'y accroche pas
    n=len(W);E=np.zeros(len(me.edges)*2,np.int32);me.edges.foreach_get('vertices',E);a,b=E.reshape(-1,2).T;d=W.argmax(1);l=np.arange(n);m=d[a]==d[b];i,j=a[m],b[m]
    while True:                                                    # morceaux d'un seul tenant de même os principal
        o=l.copy();np.minimum.at(l,i,l[j]);np.minimum.at(l,j,l[i]);l=l[l]
        if (o==l).all():break
    c=np.bincount(l,minlength=n);f=d.copy()
    for k in range(len(bones)):
        q=np.where(d==k)[0]
        if len(q):f[q[l[q]!=l[q][c[l[q]].argmax()]]]=-1            # hors du plus grand morceau : à rendre au voisin
    while True:
        o=(f<0).sum();p=(f[a]<0)&(f[b]>=0);f[a[p]]=f[b[p]];p=(f[b]<0)&(f[a]>=0);f[b[p]]=f[a[p]]
        if (f<0).sum()==o:break
    f=np.where(f<0,d,f);N=[x[0] for x in bones];K=len(N);D=np.full((K,K),99);np.fill_diagonal(D,0)
    for k,x in enumerate(bones):
        if x[3]:g=N.index(x[3]);D[k,g]=D[g,k]=1
    for k in range(K):D=np.minimum(D,D[:,k:k+1]+D[k:k+1])
    return np.where(D[f]<=2,W,0)
def finit(s,nom,peau,dx,out,brouillon,tete,tris=24000,tn=1536,qual=72,rough=.68,grain=(60.,112.),relief=.0026,ombre=.44,iris=(.40,.17,.028),dents=(.70,.60,.42),pupille=(1.,1.),teteuv=1.7,cb=A(-.2,0,0),post=None,uvang=.95,poil=(230.,.42,.0016),poids=None):
    # peau(V,N,mat) -> couleur, relief, force du grain (écailles ou granulation), part de grain fin, et pour un pelage (sens du poil, poids de chaque sens) ; tete(V) -> vrai sur la tête, qui reçoit plus de détail
    # uvang : à baisser si une partie très courbe se replie sur elle-même dans la texture (taches)
    # post(V) : remet à l'échelle une tête sculptée plus grande que nature, pour garder ses détails
    T0=time.time();u=s.u;H=s.h;DX=A(dx,0,0);post=post or (lambda v:v);pt=lambda p:post(np.asarray(p,np.float32)[None])[0];s.bones=[(n,pt(a),pt(b),pa,r) for n,a,b,pa,r in s.bones]
    g=openvdb.FloatGrid(9.);g.copyFromArray(s.d);r=g.convertToPolygons(isovalue=0.,adaptivity=0.);P=np.asarray(r[0]);Q=np.asarray(r[-1] if len(r)==3 else r[1])[:,::-1];del g
    V=(P*H+s.o).astype(np.float32);mat=np.clip(lit(s.c,P),0,1);N=np.stack([lit(s.d,P+A(*(1.5*(j==i) for j in range(3))))-lit(s.d,P-A(*(1.5*(j==i) for j in range(3)))) for i in range(3)],1);N/=np.linalg.norm(N,axis=1,keepdims=True)+1e-9
    tm=max(s.n)*H;oc=np.zeros(len(V),np.float32)
    for j,t in enumerate((.006,.014,.03,.06)):q=P+N*t*tm/H;oc+=(t*tm-np.minimum(t*tm,lit(s.d,q)+H*np.linalg.norm(q-np.clip(q,0,A(*s.n)-1),axis=1)))/(t*tm)*(.32,.28,.22,.18)[j]      # hors de la grille : pas d'ombre
    ao=1-.78*np.clip(oc,0,1);s.c=s.d=None;col,dep,ec,fin,*po=peau(V,N,mat);col=np.clip(col,0,1)*ao[:,None]**1.05
    def mesh(n,v,q):
        m=bpy.data.meshes.new(n);m.vertices.add(len(v));m.vertices.foreach_set('co',v.astype(np.float32).ravel());m.loops.add(q.size);m.loops.foreach_set('vertex_index',q.ravel().astype(np.int32));m.polygons.add(len(q));m.polygons.foreach_set('loop_start',np.arange(0,q.size,q.shape[1],dtype=np.int32));m.update();m.validate();o=bpy.data.objects.new(n,m);bpy.context.collection.objects.link(o);m.polygons.foreach_set('use_smooth',np.ones(len(m.polygons),bool));return o
    HD=post(V+N*dep[:,None])-DX;V=post(V)-DX;hi=mesh('hi',V,Q);nr=np.zeros(len(V)*3,np.float32);hi.data.vertices.foreach_get('normal',nr)
    if (nr.reshape(-1,3)*N).sum()<0:hi.data.flip_normals()
    lo=hi.copy();lo.data=hi.data.copy();lo.name=nom;bpy.context.collection.objects.link(lo);hi.data.vertices.foreach_set('co',HD.astype(np.float32).ravel());hi.data.update()
    for n,v in(('col',col),('m',np.stack([ec,fin,0*ec],1))):hi.data.color_attributes.new(n,'FLOAT_COLOR','POINT').data.foreach_set('color',np.concatenate([v,np.ones((len(V),1))],1).astype(np.float32).ravel())
    mh=bpy.data.materials.new('hi');mh.use_nodes=True;nt=mh.node_tree;NN=nt.nodes;Lk=nt.links.new;bs=NN['Principled BSDF']
    def nd(t,**k):
        n=NN.new(t)
        for a,v in k.items():setattr(n,a,v)
        return n
    def mt(op,a,b=None,c=None):
        n=nd('ShaderNodeMath',operation=op)
        for i,v in enumerate((a,b,c)):
            if v is None:continue
            if hasattr(v,'node'):Lk(v,n.inputs[i])
            else:n.inputs[i].default_value=v
        return n.outputs[0]
    co=nd('ShaderNodeTexCoord').outputs['Object'];cm=nd('ShaderNodeVertexColor',layer_name='col');mm=nd('ShaderNodeVertexColor',layer_name='m');sp=nd('ShaderNodeSeparateColor');Lk(mm.outputs[0],sp.inputs[0]);E_,F_=sp.outputs[0],sp.outputs[1]
    def vor(sc_):n=nd('ShaderNodeTexVoronoi',feature='DISTANCE_TO_EDGE');n.inputs['Scale'].default_value=sc_/u;n.inputs['Randomness'].default_value=.85;Lk(co,n.inputs['Vector']);return mt('SMOOTH_MIN',mt('MULTIPLY',n.outputs['Distance'],4.),1.,.4)
    g1,g2=vor(grain[0]),vor(grain[1]);gr=mt('ADD',mt('MULTIPLY',g1,mt('SUBTRACT',1.,F_)),mt('MULTIPLY',g2,F_));no=nd('ShaderNodeTexNoise');no.inputs['Scale'].default_value=170./u;no.inputs['Detail'].default_value=3;Lk(co,no.inputs['Vector'])
    hh=mt('ADD',mt('MULTIPLY',mt('MULTIPLY',gr,E_),relief*u),mt('MULTIPLY',no.outputs[0],.0008*u));bu=nd('ShaderNodeBump');bu.inputs['Distance'].default_value=1.;bu.inputs['Strength'].default_value=1.;Lk(hh,bu.inputs['Height']);Lk(bu.outputs[0],bs.inputs['Normal'])
    omb=mt('SUBTRACT',1.,mt('MULTIPLY',mt('MULTIPLY',mt('SUBTRACT',1.,gr),E_),ombre))
    if po:                                                       # poils fins dessinés dans la texture : bruit étiré dans le sens du poil
        D,Wp=po[0];cr=None
        for j,d in enumerate(D):
            if j%3==0:
                w3=np.zeros((len(V),4),np.float32);w3[:,3]=1;w3[:,:min(3,len(D)-j)]=Wp[:,j:j+3];hi.data.color_attributes.new(f'w{j}','FLOAT_COLOR','POINT').data.foreach_set('color',w3.ravel());at=nd('ShaderNodeVertexColor',layer_name=f'w{j}');sw=nd('ShaderNodeSeparateColor');Lk(at.outputs[0],sw.inputs[0])
            d=A(*d)/np.linalg.norm(d);do=nd('ShaderNodeVectorMath',operation='DOT_PRODUCT');Lk(co,do.inputs[0]);do.inputs[1].default_value=d;sc_=nd('ShaderNodeVectorMath',operation='SCALE');sc_.inputs[0].default_value=d;Lk(mt('MULTIPLY',do.outputs['Value'],.93),sc_.inputs['Scale']);su=nd('ShaderNodeVectorMath',operation='SUBTRACT');Lk(co,su.inputs[0]);Lk(sc_.outputs[0],su.inputs[1])
            tn_=nd('ShaderNodeTexNoise');tn_.inputs['Scale'].default_value=poil[0];tn_.inputs['Detail'].default_value=2.;Lk(su.outputs[0],tn_.inputs['Vector']);v=mt('MULTIPLY',mt('MINIMUM',mt('MAXIMUM',mt('MULTIPLY_ADD',tn_.outputs[0],-3.2,2.1),0.),1.),sw.outputs[j%3]);cr=v if cr is None else mt('ADD',cr,v)
        omb=mt('MULTIPLY',omb,mt('SUBTRACT',1.,mt('MULTIPLY',cr,poil[1])));Lk(mt('SUBTRACT',hh,mt('MULTIPLY',cr,poil[2])),bu.inputs['Height'])
    mu=nd('ShaderNodeVectorMath',operation='SCALE');Lk(cm.outputs[0],mu.inputs[0]);Lk(omb,mu.inputs['Scale']);hi.data.materials.append(mh);parts=[]
    def groupe(n,L,m):
        if not L:return
        manque={o for o,_ in L}-{b[0] for b in s.bones};assert not manque,('os inconnu, la pièce resterait fixe',n,manque)
        v,q,vg=[],[],{}
        for os_,(a,b) in L:vg.setdefault(os_,[]).extend(range(len(v),len(v)+len(a)));q+=[tuple(i+len(v) for i in f) for f in b];v+=a
        me=bpy.data.meshes.new(n);me.from_pydata([tuple(p) for p in post(np.array(v,np.float32))-DX],[],q);me.update();o=bpy.data.objects.new(n,me);bpy.context.collection.objects.link(o);o.data.materials.append(m);me.polygons.foreach_set('use_smooth',np.ones(len(me.polygons),bool));bm=bmesh.new();bm.from_mesh(me);bmesh.ops.recalc_face_normals(bm,faces=bm.faces);bm.to_mesh(me);bm.free()
        for k,i in vg.items():o.vertex_groups.new(name=k).add(i,1.,'REPLACE')
        parts.append(o)
    groupe('dents',[(o,cone(b,d,l,r,cb,.9,6,4)) for o,b,d,l,r in s.dents],mater('dents',dents,.35));groupe('griffes',[(o,cone(b,d,l,r,*(e or [A(0,0,-.4)]),.8)) for o,b,d,l,r,*e in s.griffes],mater('griffes',(.035,.026,.02),.4))
    for c,rr,d in s.yeux:
        d=d/np.linalg.norm(d);rr,c=float(np.linalg.norm(pt(c+A(rr,0,0))-pt(c))),pt(c)
        for i,(k,r_,cc,ro) in enumerate(((0,1.,(.03,.014,.006),.12),(.10,.955,iris,.08),(.70,.46,(.004,.003,.003),.04))):
            bpy.ops.mesh.primitive_uv_sphere_add(segments=20,ring_count=12,radius=rr*r_,location=tuple(c-DX+d*rr*k));o=bpy.context.object
            if i==2:o.scale=(pupille[0],1,pupille[1])
            bpy.ops.object.shade_smooth();bpy.ops.object.transform_apply();o.data.materials.append(bpy.data.materials.get(f'oeil{i}') or mater(f'oeil{i}',cc,ro));o.vertex_groups.new(name='tete').add(range(len(o.data.vertices)),1.,'REPLACE');parts.append(o)
    if brouillon:
        Lk(mu.outputs[0],bs.inputs['Base Color']);bs.inputs['Roughness'].default_value=rough;[bpy.data.objects.remove(o) for o in list(bpy.data.objects) if o is lo or o.name in('Cube','Light','Camera')];bpy.ops.wm.save_as_mainfile(filepath=f'{out}/{nom}.blend');print('BROUILLON',nom,len(V),'points',round(time.time()-T0),'s');return
    Lk(mu.outputs[0],bs.inputs['Emission Color']);bs.inputs['Emission Strength'].default_value=1;bs.inputs['Base Color'].default_value=(0,0,0,1)
    bpy.context.view_layer.objects.active=lo;bpy.ops.object.select_all(action='DESELECT');lo.select_set(True);mo=lo.modifiers.new('d','DECIMATE');mo.ratio=tris/(2*len(Q));bpy.ops.object.modifier_apply(modifier='d')
    me=lo.data;nf=len(me.polygons);ce=np.zeros(nf*3,np.float32);me.polygons.foreach_get('center',ce);tf=tete(ce.reshape(-1,3)+DX);bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.select_mode(type='FACE')
    for k in(tf,~tf):bpy.ops.mesh.select_all(action='DESELECT');bpy.ops.object.mode_set(mode='OBJECT');me.polygons.foreach_set('select',k);bpy.ops.object.mode_set(mode='EDIT');bpy.ops.uv.smart_project(angle_limit=uvang,island_margin=.002)
    def tout():bpy.ops.mesh.select_all(action='SELECT');bpy.ops.uv.select_all(action='SELECT')
    tout();bpy.ops.uv.average_islands_scale();bpy.ops.object.mode_set(mode='OBJECT');ul=me.uv_layers[0].data;uv=np.zeros(len(ul)*2,np.float32);ul.foreach_get('uv',uv);uv=uv.reshape(-1,2);lt=np.zeros(nf,np.int32);me.polygons.foreach_get('loop_total',lt);uv[np.repeat(tf,lt)]*=teteuv;ul.foreach_set('uv',uv.ravel())
    bpy.ops.object.mode_set(mode='EDIT');tout();bpy.ops.uv.pack_islands(rotate=True,scale=True,margin=.0018);bpy.ops.object.mode_set(mode='OBJECT')
    sc=bpy.context.scene;sc.render.engine='CYCLES';sc.cycles.samples=6;sc.cycles.device='CPU';ml=mater(nom,(1,1,1),rough);lo.data.materials.clear();lo.data.materials.append(ml);nt=ml.node_tree;b2=nt.nodes['Principled BSDF'];r=sc.render.bake;r.use_selected_to_active=True;r.cage_extrusion=.016*u;r.max_ray_distance=.036*u;r.margin=8;bpy.ops.object.select_all(action='DESELECT');hi.select_set(True);lo.select_set(True);bpy.context.view_layer.objects.active=lo;im={}
    for k,ty,tx in(('c','EMIT',2048),('n','NORMAL',tn)):
        I=bpy.data.images.new(nom+'_'+k,tx,tx,alpha=False);I.colorspace_settings.name='sRGB' if k=='c' else 'Non-Color';n=nt.nodes.new('ShaderNodeTexImage');n.image=I;nt.nodes.active=n;im[k]=n;bpy.ops.object.bake(type=ty)
    nt.links.new(im['c'].outputs[0],b2.inputs['Base Color']);nm=nt.nodes.new('ShaderNodeNormalMap');nt.links.new(im['n'].outputs[0],nm.inputs[1]);nt.links.new(nm.outputs[0],b2.inputs['Normal']);bpy.data.objects.remove(hi)
    ar=bpy.data.armatures.new('os');ob=bpy.data.objects.new('squelette',ar);bpy.context.collection.objects.link(ob);bpy.ops.object.select_all(action='DESELECT');bpy.context.view_layer.objects.active=ob;ob.select_set(True);bpy.ops.object.mode_set(mode='EDIT')
    for n,a,b,pa,_ in s.bones:
        e=ar.edit_bones.new(n);e.head=a-DX;e.tail=b-DX
        if pa:e.parent=ar.edit_bones[pa]
    bpy.ops.object.mode_set(mode='OBJECT');v=np.zeros(len(lo.data.vertices)*3,np.float32);lo.data.vertices.foreach_get('co',v);v=v.reshape(-1,3)+DX;W=[]
    for n,a,b,pa,r_ in s.bones:q=b-a;t=np.clip(((v-a)@q)/(q@q),0,1);W.append(np.maximum(np.linalg.norm(v-a-t[:,None]*q,axis=1)/r_,.35)**-7.)
    W=voisins(np.array(W).T,s.bones,lo.data);th=np.sort(W,1)[:,-4:-3];W=np.where(W>=th,W,0);W/=W.sum(1,keepdims=True)
    if poids:W=poids(v,W,[b[0] for b in s.bones])      # retouche des accroches propre à un animal
    for j,bn in enumerate(s.bones):
        vg=lo.vertex_groups.new(name=bn[0])
        for k in np.nonzero(W[:,j]>.004)[0]:vg.add([int(k)],float(W[k,j]),'REPLACE')
    bpy.ops.object.select_all(action='DESELECT');[o.select_set(True) for o in parts+[lo]];bpy.context.view_layer.objects.active=lo;bpy.ops.object.join();lo.parent=ob;lo.modifiers.new('a','ARMATURE').object=ob;bpy.ops.object.select_all(action='DESELECT');lo.select_set(True);ob.select_set(True)
    bpy.ops.export_scene.gltf(filepath=f'{out}/{nom}.glb',use_selection=True,export_format='GLB',export_image_format='WEBP',export_image_quality=qual,export_animations=False,export_yup=True,export_skins=True)
    print('FAIT',nom,len(lo.data.polygons),'faces',len(Q),'hautes',os.path.getsize(f'{out}/{nom}.glb')//1024,'Ko',round(time.time()-T0),'s')
