# Sculpte un animal (champ de distance -> maillage -> peinture -> cuisson -> squelette -> GLB)
import bpy,openvdb,numpy as np,sys,os,math,time
from mathutils import Vector
rng=np.random.default_rng(7)
A=lambda *v:np.array(v,np.float32)
def cat(P,n):                       # interpolation douce entre stations
    P=np.array(P,np.float32)
    if len(P)==2:return P
    Q=np.vstack([2*P[0]-P[1],P,2*P[-1]-P[-2]]);o=[]
    for i in range(len(P)-1):
        a,b,c,d=Q[i:i+4]
        for t in np.linspace(0,1,n,endpoint=False):o.append(.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    return np.array(o+[P[-1]],np.float32)
class S:
    def __init__(s,x0,x1,y1,z0,z1,h):
        s.h=h;s.o=A(x0,-2*h,z0);s.n=[int((x1-x0)/h),int(y1/h)+2,int((z1-z0)/h)]
        s.ax=[s.o[i]+h*np.arange(s.n[i],dtype=np.float32) for i in range(3)]
        s.d=np.full(s.n,9.,np.float32);s.c=np.zeros(s.n+[3],np.float32);s.bones=[];s.eyes=[]
    def box(s,lo,hi):
        a=[max(0,int((lo[i]-s.o[i])/s.h)) for i in range(3)];b=[min(s.n[i],int((hi[i]-s.o[i])/s.h)+2) for i in range(3)]
        sl=tuple(slice(a[i],max(a[i],b[i])) for i in range(3))
        return sl,np.meshgrid(*[s.ax[i][sl[i]] for i in range(3)],indexing='ij',sparse=True)
    def mix(s,sl,d,k,col,cut=False):
        D=s.d[sl]
        if cut:
            h=np.clip(.5-.5*(D+d)/k,0,1);s.d[sl]=D+(-d-D)*h+k*h*(1-h)
            if col is not None:
                m=np.clip(1-(d+k*.3)/(k*.6),0,1)[...,None];s.c[sl]=s.c[sl]*(1-m)+A(*col)*m
            return
        h=np.clip(.5+.5*(D-d)/k,0,1);s.d[sl]=D+(d-D)*h-k*h*(1-h);s.c[sl]=s.c[sl]*(1-h[...,None])+A(*col)*h[...,None]
    # stations (x,y,z,r[,rapport largeur/hauteur]) ; sz aplatit en hauteur
    def chain(s,P,col,k=.05,n=6,sz=1.,cut=False,sx=1.):
        P=[tuple(p)+((1.,) if len(p)==4 else ()) for p in P];Q=cat(P,n);m=k+Q[:,3].max()*np.maximum(1,Q[:,4].max())+2*s.h
        sl,(X,Y,Z)=s.box(Q[:,:3].min(0)-m,Q[:,:3].max(0)+m)
        d=np.full(np.broadcast(X,Y,Z).shape,9.,np.float32)
        if not d.size:return
        for a,b in zip(Q[:-1],Q[1:]):
            v=b[:3]-a[:3];L=float(v@v)+1e-12
            t=np.clip(((X-a[0])*v[0]+(Y-a[1])*v[1]+(Z-a[2])*v[2])/L,0,1)
            r=np.maximum(a[3]+t*(b[3]-a[3]),1e-4);w=a[4]+t*(b[4]-a[4])
            q=np.sqrt(((X-a[0]-t*v[0])*sx)**2+((Y-a[1]-t*v[1])/w)**2+((Z-a[2]-t*v[2])*sz)**2)-r
            np.minimum(d,q*np.minimum(1,w)/max(1,sz,sx),out=d)
        s.mix(sl,d,k,col,cut)
    def ell(s,c,r,col,k=.05,rot=None,cut=False):   # ellipsoïde ; rot : matrice 3x3 (colonnes = axes)
        c=A(*c);r=A(*r);m=r.max()+k+2*s.h;sl,(X,Y,Z)=s.box(c-m,c+m)
        x,y,z=X-c[0],Y-c[1],Z-c[2]
        if rot is not None:
            R=np.array(rot,np.float32);x,y,z=[R[0,i]*x+R[1,i]*y+R[2,i]*z for i in range(3)]
        x,y,z=np.broadcast_arrays(x,y,z)
        if not x.size:return
        k0=np.sqrt((x/r[0])**2+(y/r[1])**2+(z/r[2])**2);k1=np.sqrt((x/r[0]**2)**2+(y/r[1]**2)**2+(z/r[2]**2)**2)+1e-9
        s.mix(sl,k0*(k0-1)/k1,k,col,cut)
    def plaque(s,p,nrm,r,ep,col,k,l=1.):            # écusson osseux posé sur la peau
        n=A(*nrm);n/=np.linalg.norm(n);t=A(1,0,0)-n*n[0];t/=np.linalg.norm(t);b=np.cross(n,t);s.ell(p,(r*l,r,ep),col,k,np.stack([t,b,n],1))
    def oeil(s,p,r,col=(.02,.015,.01)):s.eyes.append((p,r,col))
    def os(s,nom,a,b,par,r,sym=False):
        for g,y in((('_G',1),('_D',-1)) if sym else (('',1),)):
            s.bones.append((nom+g,A(a[0],a[1]*y,a[2]),A(b[0],b[1]*y,b[2]),(par+g if sym and any(x[0]==par+g for x in s.bones) else par),r))
def bruit(p,seed=0):                               # bruit de valeur 3D
    i=np.floor(p).astype(np.int64);f=p-i;f=f*f*(3-2*f);o=0
    for c in range(8):
        e=np.array([c&1,c>>1&1,c>>2&1]);q=i+e;h=(q[:,0]*374761393+q[:,1]*668265263+q[:,2]*2147483647+seed*974711)&0xffffffff
        h=((h^(h>>13))*1274126177)&0xffffffff;h=(h^(h>>16))&0xffff
        o=o+h/65535*np.prod(np.where(e,f,1-f),1)
    return o.astype(np.float32)
fbm=lambda p,o=4,seed=0:sum(bruit(p*2**i,seed+i)*.5**(i+1) for i in range(o))
def cell(p,seed=0):                                # écailles : distance au bord des cellules
    i=np.floor(p).astype(np.int64);d1=np.full(len(p),9.);d2=d1.copy()
    for x in(-1,0,1):
        for y in(-1,0,1):
            for z in(-1,0,1):
                q=i+np.array([x,y,z]);h=(q[:,0]*73856093^q[:,1]*19349663^q[:,2]*83492791^seed)&0xffffffff
                g=np.stack([((h*m&0xffffffff)>>16)/65535 for m in(2654435761,1597334677,3812015801)],1)
                d=((q+g-p)**2).sum(1);d2=np.where(d<d1,d1,np.minimum(d2,d));d1=np.minimum(d1,d)
    return (np.sqrt(d2)-np.sqrt(d1)).astype(np.float32)
ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
mel=lambda a,b,t:a+(np.asarray(b,np.float32)-a)*np.asarray(t)[:,None]
def finit(s,nom,peau,tris=9000,tex=1024,rough=.75,out=None):
    t0=time.time();d=np.concatenate([s.d[:,:1:-1],s.d[:,2:3]*0+s.d[:,2:3],s.d[:,3:]],1)
    c=np.concatenate([s.c[:,:1:-1],s.c[:,2:]],1);ny=d.shape[1];y0=-(s.n[1]-3)*s.h
    g=openvdb.FloatGrid(9.);g.copyFromArray(d);P,_,Q=(lambda r:(r[0],0,r[-1]) if len(r)==3 else (r[0],0,r[1]))(g.convertToPolygons(isovalue=0.,adaptivity=0.))
    f=np.clip(P,0,np.array(d.shape)-1.001);i=f.astype(int);w=f-i;col=0
    for e in range(8):
        b=np.array([e&1,e>>1&1,e>>2&1]);col=col+c[tuple((i+b).T)]*np.prod(np.where(b,w,1-w),1)[:,None]
    V=P*s.h+A(s.o[0],y0,s.o[2])
    def mesh(n,v,q):
        m=bpy.data.meshes.new(n);m.from_pydata([],[],[]);m.vertices.add(len(v));m.vertices.foreach_set('co',v.astype(np.float32).ravel())
        m.loops.add(q.size);m.loops.foreach_set('vertex_index',q.ravel().astype(np.int32));m.polygons.add(len(q));m.polygons.foreach_set('loop_start',np.arange(0,q.size,q.shape[1],dtype=np.int32))
        m.update();m.validate();o=bpy.data.objects.new(n,m);bpy.context.collection.objects.link(o);return o
    Q=np.asarray(Q)[:,::-1]
    hi=mesh('hi',V,Q);nr=np.zeros(len(V)*3,np.float32);hi.data.vertices.foreach_get('normal',nr);N=nr.reshape(-1,3)
    ctr=((V-V.mean(0))*N).sum()
    if ctr<0:
        hi.data.flip_normals();N=-N
    col,dep=peau(V,N,np.asarray(col,np.float32))
    # occlusion : on avance le long de la normale et on regarde si une autre surface approche
    oc=np.zeros(len(V));tm=max(s.n)*s.h
    for j,t in enumerate((.01,.022,.045,.08)):
        q=np.rint(P+N*t*tm/s.h).astype(int);ok=((q>=0)&(q<d.shape)).all(1);v=np.full(len(V),t*tm);v[ok]=np.minimum(t*tm,d[tuple(q[ok].T)]);oc+=(t*tm-v)/(t*tm)*(.32,.28,.22,.18)[j]
    col=col*(1-.8*np.clip(oc,0,1))[:,None]**1.1
    # version légère, avant le relief
    lo=hi.copy();lo.data=hi.data.copy();lo.name=nom;bpy.context.collection.objects.link(lo)
    hi.data.vertices.foreach_set('co',(V+N*dep[:,None]).astype(np.float32).ravel());hi.data.update()
    at=hi.data.color_attributes.new('col','FLOAT_COLOR','POINT');at.data.foreach_set('color',np.concatenate([np.clip(col,0,1),np.ones((len(V),1))],1).astype(np.float32).ravel())
    for o in(hi,lo):o.data.polygons.foreach_set('use_smooth',np.ones(len(o.data.polygons),bool))
    bpy.context.view_layer.objects.active=lo;bpy.ops.object.select_all(action='DESELECT');lo.select_set(True)
    m=lo.modifiers.new('d','DECIMATE');m.ratio=tris/(2*len(Q));bpy.ops.object.modifier_apply(modifier='d')
    bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.select_all(action='SELECT');bpy.ops.uv.smart_project(angle_limit=1.15,island_margin=.004);bpy.ops.object.mode_set(mode='OBJECT')
    # cuisson
    sc=bpy.context.scene;sc.render.engine='CYCLES';sc.cycles.samples=16;sc.cycles.device='CPU'
    mh=bpy.data.materials.new('hi');mh.use_nodes=True;nt=mh.node_tree;at=nt.nodes.new('ShaderNodeVertexColor');at.layer_name='col';em=nt.nodes.new('ShaderNodeEmission')
    nt.links.new(at.outputs[0],em.inputs[0]);nt.links.new(em.outputs[0],nt.nodes['Material Output'].inputs[0]);hi.data.materials.append(mh)
    ml=bpy.data.materials.new(nom);ml.use_nodes=True;nt=ml.node_tree;lo.data.materials.append(ml);bs=nt.nodes['Principled BSDF'];bs.inputs['Roughness'].default_value=rough
    size=max(s.n)*s.h;im={}
    r=sc.render.bake;r.use_selected_to_active=True;r.cage_extrusion=size*.012;r.max_ray_distance=size*.03;r.margin=6
    hi.select_set(True);lo.select_set(True);bpy.context.view_layer.objects.active=lo
    for k,ty in(('c','EMIT'),('n','NORMAL')):
        I=bpy.data.images.new(nom+'_'+k,tex,tex,alpha=False,float_buffer=False);I.colorspace_settings.name='sRGB' if k=='c' else 'Non-Color'
        n=nt.nodes.new('ShaderNodeTexImage');n.image=I;nt.nodes.active=n;im[k]=n;bpy.ops.object.bake(type=ty)
    nt.links.new(im['c'].outputs[0],bs.inputs['Base Color']);nm=nt.nodes.new('ShaderNodeNormalMap');nt.links.new(im['n'].outputs[0],nm.inputs[1]);nt.links.new(nm.outputs[0],bs.inputs['Normal'])
    bpy.data.objects.remove(hi)
    # yeux
    parts=[lo]
    for j,(e,r_,ce) in enumerate(s.eyes):
        me=bpy.data.materials.get('oeil%s'%(ce,)) or bpy.data.materials.new('oeil%s'%(ce,));me.use_nodes=True;b=me.node_tree.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(*ce,1);b.inputs['Roughness'].default_value=.12
        for y in((1,-1) if e[1]>1e-5 else (1,)):
            bpy.ops.mesh.primitive_uv_sphere_add(segments=20,ring_count=12,radius=r_,location=(e[0],e[1]*y,e[2]));o=bpy.context.object;o.data.materials.append(me);bpy.ops.object.shade_smooth();parts.append(o)
    # squelette : poids selon la distance aux os
    ar=bpy.data.armatures.new('os');ao=bpy.data.objects.new('squelette',ar);bpy.context.collection.objects.link(ao)
    bpy.ops.object.select_all(action='DESELECT');bpy.context.view_layer.objects.active=ao;ao.select_set(True);bpy.ops.object.mode_set(mode='EDIT')
    for n,a,b,pa,r_ in s.bones:
        e=ar.edit_bones.new(n);e.head=a;e.tail=b
        if pa:e.parent=ar.edit_bones[pa]
    bpy.ops.object.mode_set(mode='OBJECT')
    for o in parts:
        bpy.ops.object.select_all(action='DESELECT');o.select_set(True);bpy.context.view_layer.objects.active=o;bpy.ops.object.transform_apply()
        v=np.zeros(len(o.data.vertices)*3,np.float32);o.data.vertices.foreach_get('co',v);v=v.reshape(-1,3);W=[]
        if o is not lo:v[:]=v.mean(0)
        for n,a,b,pa,r_ in s.bones:
            u=b-a;t=np.clip(((v-a)@u)/(u@u),0,1);W.append(np.maximum(np.linalg.norm(v-a-t[:,None]*u,axis=1)/r_,.35)**-7.)
        W=np.array(W).T;th=np.sort(W,1)[:,-4:-3] if W.shape[1]>4 else 0;W=np.where(W>=th,W,0);W/=W.sum(1,keepdims=True)
        for j,bn in enumerate(s.bones):
            vg=o.vertex_groups.new(name=bn[0]);nz=np.nonzero(W[:,j]>.004)[0]
            for i in nz:vg.add([int(i)],float(W[i,j]),'REPLACE')
    bpy.ops.object.select_all(action='DESELECT');[o.select_set(True) for o in parts];bpy.context.view_layer.objects.active=lo;bpy.ops.object.join()
    lo.parent=ao;lo.modifiers.new('a','ARMATURE').object=ao
    if 'Cube' in bpy.data.objects:bpy.data.objects.remove(bpy.data.objects['Cube'])
    bpy.ops.object.select_all(action='DESELECT');lo.select_set(True);ao.select_set(True)
    bpy.ops.export_scene.gltf(filepath=f'{out}/{nom}.glb',use_selection=True,export_format='GLB',export_image_format='WEBP',export_image_quality=82,export_animations=False,export_yup=True,export_skins=True)
    print('FAIT',nom,len(lo.data.polygons),'faces',len(Q),'hautes',os.path.getsize(f'{out}/{nom}.glb')//1024,'Ko',round(time.time()-t0),'s')
    # aperçu
    apercu(lo,nom,out)
def apercu(lo,nom,out):
    sc=bpy.context.scene;v=np.array([lo.matrix_world@Vector(b) for b in lo.bound_box]);c=(v.min(0)+v.max(0))/2;L=np.linalg.norm(v.max(0)-v.min(0))
    for o in list(bpy.data.objects):
        if o.type in('LIGHT','CAMERA'):bpy.data.objects.remove(o)
    def li(p,e,s_):
        l=bpy.data.lights.new('l','AREA');l.energy=e*L*L;l.size=s_*L;o=bpy.data.objects.new('l',l);o.location=c+np.array(p)*L;o.rotation_euler=(Vector(c)-o.location).to_track_quat('-Z','Y').to_euler();sc.collection.objects.link(o)
    li((.5,.9,1.1),14,.5);li((-.9,.3,.5),5,.4);li((.3,-1,.6),4,.4)
    sc.world=bpy.data.worlds.new('w');sc.world.use_nodes=True;sc.world.node_tree.nodes['Background'].inputs[0].default_value=(.035,.06,.07,1)
    cam=bpy.data.cameras.new('c');cam.lens=60;co=bpy.data.objects.new('c',cam);sc.collection.objects.link(co);sc.camera=co
    sc.cycles.samples=24;sc.cycles.use_denoising=True;sc.render.resolution_x=760;sc.render.resolution_y=440;sc.view_settings.view_transform='AgX'
    for i,p in enumerate(((.55,1.35,.3),(1.3,.62,.45))):
        co.location=c+np.array(p)*L*1.12;co.rotation_euler=(Vector(c)-co.location).to_track_quat('-Z','Y').to_euler();sc.render.filepath=f'{out}/{nom}-{i}.png';bpy.ops.render.render(write_still=True)
