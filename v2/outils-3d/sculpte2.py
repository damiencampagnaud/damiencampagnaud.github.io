# Suite de sculpte.py : la peau vient d'une planche de profil, projetée puis déroulée autour du corps
from sculpte import *
import json,sculpte
HERE=os.path.dirname(os.path.abspath(__file__))
class S2(S):                                     # canaux : r v b, couleur imposée, rayon local, étiquette
    def __init__(s,*a):
        super().__init__(*a);s.c=np.zeros(s.n+[6],np.float32)
    def mix(s,sl,d,k,col,cut=False):
        D=s.d[sl]
        if cut:
            h=np.clip(.5-.5*(D+d)/k,0,1);s.d[sl]=D+(-d-D)*h+k*h*(1-h)
            if col is not None:
                m=np.clip(1-(d+k*.3)/(k*.6),0,1)[...,None];s.c[sl][...,:4]=s.c[sl][...,:4]*(1-m)+A(*col,1)*m
            return
        h=np.clip(.5+.5*(D-d)/k,0,1);s.d[sl]=D+(d-D)*h-k*h*(1-h);v=np.zeros(D.shape+(6,),np.float32)
        if col is not None:v[...,:3]=A(*col);v[...,3]=1
        v[...,4]=s.R if np.isscalar(s.R) else np.broadcast_to(s.R,D.shape);v[...,5]=s.tag;s.c[sl]=s.c[sl]*(1-h[...,None])+v*h[...,None]
    R=.1;tag=0;eyes2=()
    def chain(s,P,col=None,k=.05,n=6,sz=1.,cut=False,sx=1.):
        P=[tuple(p)+((1.,) if len(p)==4 else ()) for p in P];Q=cat(P,n);m=k+(Q[:,3]*np.maximum(1,Q[:,4])).max()+2*s.h;sl,(X,Y,Z)=s.box(Q[:,:3].min(0)-m,Q[:,:3].max(0)+m)
        sh=np.broadcast(X,Y,Z).shape;d=np.full(sh,9.,np.float32);R=np.zeros(sh,np.float32)
        if not d.size:return
        for a,b in zip(Q[:-1],Q[1:]):
            v=b[:3]-a[:3];L=float(v@v)+1e-12;t=np.clip(((X-a[0])*v[0]+(Y-a[1])*v[1]+(Z-a[2])*v[2])/L,0,1);r=np.maximum(a[3]+t*(b[3]-a[3]),1e-4);w=a[4]+t*(b[4]-a[4])
            q=(np.sqrt(((X-a[0]-t*v[0])*sx)**2+((Y-a[1]-t*v[1])/w)**2+((Z-a[2]-t*v[2])*sz)**2)-r)*np.minimum(1,w)/max(1,sz,sx);u=q<d;d=np.where(u,q,d);R=np.where(u,np.broadcast_to(r,sh),R)
        s.R=R;s.mix(sl,d,k,col,cut);s.R=.1
    def ell(s,c,r,col=None,k=.05,rot=None,cut=False):s.R=float(np.mean(r));super().ell(c,r,col,k,rot,cut);s.R=.1
tb=lambda x,t,b,w,y=0:(x,y,(t+b)/2,(t-b)/2,w)
def finit2(s,nom,post,out,proj=None,plaques=None,tris=16000,tex=2048,rough=.8,bosse=.02,dents=None):
    t0=time.time();f=json.load(open(f'{HERE}/ref/{nom}.json'));d=np.concatenate([s.d[:,:1:-1],s.d[:,3:]],1);c=np.concatenate([s.c[:,:1:-1],s.c[:,3:]],1);y0=-(s.n[1]-3)*s.h
    g=openvdb.FloatGrid(9.);g.copyFromArray(d);r=g.convertToPolygons(isovalue=0.,adaptivity=0.);P=r[0];Q=np.asarray(r[-1] if len(r)==3 else r[1])
    q=np.clip(P,0,np.array(d.shape)-1.001);i=q.astype(int);w=q-i;ch=0
    for e in range(8):
        b=np.array([e&1,e>>1&1,e>>2&1]);ch=ch+c[tuple((i+b).T)]*np.prod(np.where(b,w,1-w),1)[:,None]
    V=P*s.h+A(s.o[0],y0,s.o[2])
    G=np.stack(np.gradient(d[tuple(slice(None) for _ in range(3))],s.h),-1) if d.size<2e7 else None
    N=0
    for e in range(8):
        b=np.array([e&1,e>>1&1,e>>2&1]);N=N+G[tuple((i+b).T)]*np.prod(np.where(b,w,1-w),1)[:,None]
    N/=np.linalg.norm(N,axis=1,keepdims=True)+1e-9;del G
    oc=np.zeros(len(V));tm=max(s.n)*s.h
    for j,t in enumerate((.008,.02,.04,.07)):
        a=np.rint(P+N*t*tm/s.h).astype(int);ok=((a>=0)&(a<d.shape)).all(1);v=np.full(len(V),t*tm);v[ok]=np.minimum(t*tm,d[tuple(a[ok].T)]);oc+=(t*tm-v)/(t*tm)*(.32,.28,.22,.18)[j]
    ao=(1-.72*np.clip(oc,0,1))
    # projection de profil, déroulée : pas de traînées sur le dos ni sous le ventre
    nx=N[:,[0,2]];m=np.linalg.norm(nx,axis=1);dec=ch[:,4]*(m-2/np.pi*np.arcsin(np.clip(m,0,1)));xz=V[:,[0,2]]-nx/(m[:,None]+1e-6)*dec[:,None]
    if proj:xz=proj(V,N,ch[:,5],xz)
    px=f['x0']+xz[:,0]/f['s'];py=f['y1']-xz[:,1]/f['s']
    if plaques:
        M=np.load(f'{HERE}/ref/{nom}-m.npy').astype(np.float32);col=M[np.clip(py/2,0,M.shape[0]-1).astype(int),np.clip(px/2,0,M.shape[1]-1).astype(int)];V=V+N*(plaques(col,V)*(1-ch[:,3]))[:,None]
    uv=np.stack([px/f['w'],1-py/f['h']],1);V=post(V).astype(np.float32);s.bones=[(n,post(a[None])[0],post(b[None])[0],p,r_) for n,a,b,p,r_ in s.bones]
    me=bpy.data.meshes.new('hi');me.vertices.add(len(V));me.vertices.foreach_set('co',V.ravel());Q=Q[:,::-1];me.loops.add(Q.size);me.loops.foreach_set('vertex_index',Q.ravel().astype(np.int32));me.polygons.add(len(Q));me.polygons.foreach_set('loop_start',np.arange(0,Q.size,4,dtype=np.int32));me.update();me.validate()
    hi=bpy.data.objects.new('hi',me);bpy.context.collection.objects.link(hi);nr=np.zeros(len(V)*3,np.float32);me.vertices.foreach_get('normal',nr)
    if (nr.reshape(-1,3)*N).sum()<0:me.flip_normals()
    me.polygons.foreach_set('use_smooth',np.ones(len(me.polygons),bool))
    li=np.zeros(len(me.loops),np.int32);me.loops.foreach_get('vertex_index',li);me.uv_layers.new(name='proj').data.foreach_set('uv',uv[li].astype(np.float32).ravel())
    for n,v in(('col',np.concatenate([np.clip(ch[:,:3]/np.maximum(ch[:,3:4],.05),0,1),np.clip(ch[:,3:4],0,1)],1)),('ao',np.repeat(ao[:,None],4,1))):me.color_attributes.new(n,'FLOAT_COLOR','POINT').data.foreach_set('color',v.astype(np.float32).ravel())
    lo=hi.copy();lo.data=me.copy();lo.name=nom;bpy.context.collection.objects.link(lo);bpy.context.view_layer.objects.active=lo;bpy.ops.object.select_all(action='DESELECT');lo.select_set(True)
    mo=lo.modifiers.new('d','DECIMATE');mo.ratio=tris/(2*len(Q));bpy.ops.object.modifier_apply(modifier='d')
    while lo.data.color_attributes:lo.data.color_attributes.remove(lo.data.color_attributes[0])
    lo.data.uv_layers.remove(lo.data.uv_layers[0]);bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.select_all(action='SELECT');bpy.ops.uv.smart_project(angle_limit=1.15,island_margin=.002);bpy.ops.object.mode_set(mode='OBJECT')
    mh=bpy.data.materials.new('hi');mh.use_nodes=True;nt=mh.node_tree;N_=nt.nodes;Lk=nt.links.new;bs=N_['Principled BSDF']
    u=N_.new('ShaderNodeUVMap');u.uv_map='proj';ti=N_.new('ShaderNodeTexImage');ti.image=bpy.data.images.load(f'{HERE}/ref/{nom}-c.png');ti.interpolation='Cubic';ti.extension='EXTEND';Lk(u.outputs[0],ti.inputs[0])
    th=N_.new('ShaderNodeTexImage');th.image=bpy.data.images.load(f'{HERE}/ref/{nom}-h.png');th.image.colorspace_settings.name='Non-Color';th.extension='EXTEND';Lk(u.outputs[0],th.inputs[0])
    va=N_.new('ShaderNodeVertexColor');va.layer_name='col';vo=N_.new('ShaderNodeVertexColor');vo.layer_name='ao'
    mx=N_.new('ShaderNodeMix');mx.data_type='RGBA';Lk(va.outputs[1],mx.inputs[0]);Lk(ti.outputs[0],mx.inputs[6]);Lk(va.outputs[0],mx.inputs[7])
    mu=N_.new('ShaderNodeMix');mu.data_type='RGBA';mu.blend_type='MULTIPLY';mu.inputs[0].default_value=1;Lk(mx.outputs[2],mu.inputs[6]);Lk(vo.outputs[0],mu.inputs[7])
    Lk(mu.outputs[2],bs.inputs['Emission Color']);bs.inputs['Emission Strength'].default_value=1;bs.inputs['Base Color'].default_value=(0,0,0,1)
    bu=N_.new('ShaderNodeBump');bu.inputs['Distance'].default_value=bosse;bu.inputs['Strength'].default_value=.9;Lk(th.outputs[0],bu.inputs['Height']);Lk(bu.outputs[0],bs.inputs['Normal']);hi.data.materials.append(mh)
    ml=bpy.data.materials.new(nom);ml.use_nodes=True;nt=ml.node_tree;lo.data.materials.clear();lo.data.materials.append(ml);b2=nt.nodes['Principled BSDF'];b2.inputs['Roughness'].default_value=rough
    sc=bpy.context.scene;sc.render.engine='CYCLES';sc.cycles.samples=4;sc.cycles.device='CPU';r=sc.render.bake;r.use_selected_to_active=True;r.cage_extrusion=tm*.008;r.max_ray_distance=tm*.02;r.margin=8;hi.select_set(True);im={}
    for k,ty in(('c','EMIT'),('n','NORMAL')):
        I=bpy.data.images.new(nom+'_'+k,tex,tex,alpha=False);I.colorspace_settings.name='sRGB' if k=='c' else 'Non-Color';n=nt.nodes.new('ShaderNodeTexImage');n.image=I;nt.nodes.active=n;im[k]=n;bpy.ops.object.bake(type=ty)
    im['c'].image.scale(1536,1536);im['n'].image.scale(1024,1024)      # plus léger à télécharger
    nt.links.new(im['c'].outputs[0],b2.inputs['Base Color']);nm=nt.nodes.new('ShaderNodeNormalMap');nt.links.new(im['n'].outputs[0],nm.inputs[1]);nt.links.new(nm.outputs[0],b2.inputs['Normal']);bpy.data.objects.remove(hi)
    # yeux brillants : iris ambré et pupille
    parts=[lo]
    for c_,rr in s.eyes2:
        for y in(1,-1):
            for q,r3,co in((c_,rr,(.5,.2,.03)),(c_+A(.0,rr*.62,0),rr*.52,(.01,.008,.006))):
                p=post((q*A(1,y,1))[None])[0];m3=bpy.data.materials.get('oeil%s'%(co,)) or bpy.data.materials.new('oeil%s'%(co,));m3.use_nodes=True;b=m3.node_tree.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(*co,1);b.inputs['Roughness'].default_value=.08
                bpy.ops.mesh.primitive_uv_sphere_add(segments=16,ring_count=10,radius=r3,location=p);o=bpy.context.object;o.data.materials.append(m3);bpy.ops.object.shade_smooth();bpy.ops.object.transform_apply();g_=o.vertex_groups.new(name='tete');g_.add(range(len(o.data.vertices)),1.,'REPLACE');parts.append(o)
    # squelette
    ar=bpy.data.armatures.new('os');ob=bpy.data.objects.new('squelette',ar);bpy.context.collection.objects.link(ob);bpy.ops.object.select_all(action='DESELECT');bpy.context.view_layer.objects.active=ob;ob.select_set(True);bpy.ops.object.mode_set(mode='EDIT')
    for n,a,b,pa,_ in s.bones:
        e=ar.edit_bones.new(n);e.head=a;e.tail=b
        if pa:e.parent=ar.edit_bones[pa]
    bpy.ops.object.mode_set(mode='OBJECT');v=np.zeros(len(lo.data.vertices)*3,np.float32);lo.data.vertices.foreach_get('co',v);v=v.reshape(-1,3);W=[]
    for n,a,b,pa,r_ in s.bones:
        x=b-a;t=np.clip(((v-a)@x)/(x@x),0,1);W.append(np.maximum(np.linalg.norm(v-a-t[:,None]*x,axis=1)/r_,.35)**-7.)
    W=np.array(W).T;th=np.sort(W,1)[:,-4:-3];W=np.where(W>=th,W,0);W/=W.sum(1,keepdims=True)
    for j,bn in enumerate(s.bones):
        vg=lo.vertex_groups.new(name=bn[0])
        for k in np.nonzero(W[:,j]>.004)[0]:vg.add([int(k)],float(W[k,j]),'REPLACE')
    bpy.ops.object.select_all(action='DESELECT');[o.select_set(True) for o in parts];bpy.context.view_layer.objects.active=lo;bpy.ops.object.join()
    lo.parent=ob;lo.modifiers.new('a','ARMATURE').object=ob
    if 'Cube' in bpy.data.objects:bpy.data.objects.remove(bpy.data.objects['Cube'])
    bpy.ops.object.select_all(action='DESELECT');lo.select_set(True);ob.select_set(True)
    bpy.ops.export_scene.gltf(filepath=f'{out}/{nom}.glb',use_selection=True,export_format='GLB',export_image_format='WEBP',export_image_quality=72,export_animations=False,export_yup=True,export_skins=True)
    print('FAIT',nom,len(lo.data.polygons),'faces',len(Q),'hautes',os.path.getsize(f'{out}/{nom}.glb')//1024,'Ko',v.min(0).round(2),v.max(0).round(2),round(time.time()-t0),'s');apercu(lo,nom,out)
