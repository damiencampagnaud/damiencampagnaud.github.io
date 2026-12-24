# Plumes et poils : bandes découpées posées sur un modèle de sculpte2.py. La couleur de chaque mèche vient de la planche, à l'endroit où elle pousse.
import numpy as np,json,os,struct
H=os.path.dirname(os.path.abspath(__file__))
def source(oeil):      # sculpte2.py, avec la couleur d'œil voulue
    return open(H+'/sculpte2.py').read().replace('(.5,.2,.03)',repr(oeil)).replace('d.size<2e7','d.size<6e7').replace('cage_extrusion=tm*.008;r.max_ray_distance=tm*.02','cage_extrusion=tm*.013;r.max_ray_distance=tm*.035').replace('c_+A(.0,rr*.62,0)','c_+rr*.62*A(.42,.9,.08)')
def meches(nom,coin,plume,seed=3):      # python3 <animal>.py : texture des mèches (gris neutre) et, à droite, la queue découpée dans la planche
    from PIL import Image,ImageFilter
    f=json.load(open(f'{H}/ref/{nom}.json'));im=Image.open(f'{H}/ref/{nom}-f.png').convert('RGBA');rng=np.random.default_rng(seed);px=lambda q:(int(f['x0']+q[0]/f['s']),int(f['y1']-q[3]/f['s']),int(f['x0']+q[1]/f['s']),int(f['y1']-q[2]/f['s']))
    g=im.convert('RGB').crop(px(coin)).resize((704,512),Image.LANCZOS).convert('L');b=(np.array(g,np.float32)-np.array(g.filter(ImageFilter.GaussianBlur(30)),np.float32))*1.1+175;bas=np.zeros(704);haut=np.ones(704);x=np.arange(704)
    for x0 in np.arange(-10,712,5.):
        w=rng.uniform(5,16);l=rng.uniform(.45,1);p=1-np.abs(x-x0-rng.uniform(-4,4))/w;bas=np.maximum(bas,np.where(p>0,l*np.clip(p*1.6,0,1)**.45,0));haut=np.minimum(haut,np.where(p>0,.3-.28*np.clip(p*1.4,0,1)**.6*rng.uniform(.4,1),1))
    yy=np.linspace(0,1,512)[:,None];o=np.zeros((512,1024,4),np.float32);o[:,:704]=np.dstack([b*(1.03-.12*yy)]*3+[np.clip((bas-yy)*40+.5,0,1)*np.clip((yy-haut)*40+.5,0,1)*255])
    if plume:
        q=im.crop(px(plume)).resize((312,504),Image.LANCZOS);a=np.array(q,np.float32);m=(a[...,3:]>200).astype(np.float32);C=a[...,:3]*m;fl=lambda v:np.array(Image.fromarray(v.astype(np.uint8)).filter(ImageFilter.BoxBlur(9)),np.float32);c=np.stack([fl(C[...,k]) for k in range(3)],-1);w=fl(m[...,0]*255)[...,None]/255;a[...,:3]=np.where(m>0,a[...,:3],c/np.maximum(w,.02));o[4:508,708:1020]=a
    Image.fromarray(o.clip(0,255).astype(np.uint8)).save(f'{H}/ref/{nom}-meches.png')
def prj(e,r,k):      # projection : évite les pixels du contour (k), et garde l'œil peint bien en face de l'œil modelé
    def f(V,N,tag,xz):
        xz=xz-N[:,[0,2]]*(1-N[:,1:2]**2)*k;w=np.exp(-(((V[:,[0,2]]-e[[0,2]])**2).sum(1)/r**2)**2)[:,None];return xz*(1-w)+V[:,[0,2]]*w
    return f
def pelage(lo,nom,out,dx,regles,sens,plume=None,lacets=(),seed=11):
    import bpy;from mathutils import kdtree
    A=lambda *v:np.array(v,np.float32);rng=np.random.default_rng(seed);ob=lo.parent;me=lo.data;n=len(me.vertices);D=A(dx,0,0)
    v=np.zeros(n*3,np.float32);me.vertices.foreach_get('co',v);v=v.reshape(-1,3)+D;nr=np.zeros(n*3,np.float32);me.vertices.foreach_get('normal',nr);nr=nr.reshape(-1,3);X,Y,Z=v.T;corps=np.arange(n)<n-4*170
    k=kdtree.KDTree(n);[k.insert(p,i) for i,p in enumerate(v)];k.balance()
    f=json.load(open(f'{H}/ref/{nom}.json'));M=np.load(f'{H}/ref/{nom}-m.npy').astype(np.float32)
    def teinte(p):
        c=M[int(np.clip((f['y1']-p[2]/f['s'])/2,0,M.shape[0]-1)),int(np.clip((f['x0']+p[0]/f['s'])/2,0,M.shape[1]-1))]/255;c=c*.8+c.mean()*.2;return tuple(np.minimum(1,(c**2.2)/(175/255)**2.2))
    P=[];Nn=[];U=[];Q=[];O=[];K=[];L_=np.ptp(X)
    for masque,nb,l,L,ev,ecart in regles:
        pris=[]
        for i in rng.permutation(np.nonzero(corps&masque(X,Y,Z,nr))[0]):
            if len(pris)>=nb:break
            if pris and np.min(np.linalg.norm(v[pris]-v[i],axis=1))<ecart:continue
            pris.append(i);N=nr[i];g=np.asarray(sens(v[i],N),np.float32);t=g-N*(g@N);t/=np.linalg.norm(t)+1e-6;ll=L*rng.uniform(.8,1.2);la=l*rng.uniform(.7,1.1);p=v[i]-t*ll*.25;fr=.3*704/1024;u0=rng.uniform(0,704/1024-fr);u1=u0+fr;b=len(P);co=teinte(v[i])
            if rng.random()<.5:u0,u1=u1,u0
            for j in range(4):
                c=np.cross(N,t);c/=np.linalg.norm(c)+1e-6
                for e in(-.5,.5):
                    w=p+c*e*la;_,iv,_=k.find(w);h=(w-v[iv])@nr[iv];w=w+nr[iv]*max(0,min(ll*.3,L_*.0025+j*ev/6-h)) if h<ll*.12 else w
                    P.append(w);Nn.append(N*.75+A(0,0,.12));U.append((u0 if e<0 else u1,1-j/3));O.append(i);K.append(teinte(w) if j else co)
                t=t+A(0,0,-.2);t/=np.linalg.norm(t);p=p+t*ll/3
            Q+=[(b+2*j,b+2*j+2,b+2*j+3,b+2*j+1) for j in range(3)]
    for a,ro in lacets:      # la queue : la découpe de la planche, en éventail autour de sa racine
        x0,x1,z0,z1=plume;_,i,_=k.find((x1,0,(z0+z1)/2+(z1-z0)*.2))
        for s in(1,-1):
            b=len(P)
            for j in range(4):
                for e in range(4):
                    x=(x0-x1)*(1-j/3);z=z0+(z1-z0)*e/3-(z0+z1)/2;y=-z*np.sin(ro);z=z*np.cos(ro);yy=x*np.sin(a)+y;P.append(A(x1+x*np.cos(a),yy,z+(z0+z1)/2));Nn.append(A(0,s*.6,.6));U.append(((708+312*j/3)/1024,(4+504*e/3)/512));O.append(i);K.append((.72,.74,.78))
            Q+=[q if s<0 else q[::-1] for j in range(3) for e in range(3) for q in[(b+4*j+e,b+4*j+e+1,b+4*j+e+5,b+4*j+e+4)]]
    m=bpy.data.meshes.new('poils');m.from_pydata([tuple(p-D) for p in P],[],Q);uv=m.uv_layers.new(name=me.uv_layers[0].name);[setattr(uv.data[l.index],'uv',U[l.vertex_index]) for l in m.loops]
    ca=m.color_attributes.new('teinte','FLOAT_COLOR','POINT');ca.data.foreach_set('color',np.c_[np.array(K,np.float32),np.ones(len(K))].astype(np.float32).ravel());m.color_attributes.active_color=ca
    m.polygons.foreach_set('use_smooth',np.ones(len(Q),bool));m.normals_split_custom_set_from_vertices([tuple(q/np.linalg.norm(q)) for q in Nn])
    mt=bpy.data.materials.new('poils');mt.use_nodes=True;nt=mt.node_tree;bs=nt.nodes['Principled BSDF'];bs.inputs['Roughness'].default_value=1;bs.inputs['Specular IOR Level'].default_value=.1;im=nt.nodes.new('ShaderNodeTexImage');im.image=bpy.data.images.load(f'{H}/ref/{nom}-meches.png');vc=nt.nodes.new('ShaderNodeVertexColor');vc.layer_name='teinte';mu=nt.nodes.new('ShaderNodeMix');mu.data_type='RGBA';mu.blend_type='MULTIPLY';mu.inputs[0].default_value=1
    nt.links.new(im.outputs[0],mu.inputs[6]);nt.links.new(vc.outputs[0],mu.inputs[7]);nt.links.new(mu.outputs[2],bs.inputs['Base Color']);nt.links.new(im.outputs[1],bs.inputs['Alpha']);m.materials.append(mt)
    o=bpy.data.objects.new('poils',m);bpy.context.collection.objects.link(o)
    for g in lo.vertex_groups:o.vertex_groups.new(name=g.name)
    for j,i in enumerate(O):
        for g in me.vertices[i].groups:o.vertex_groups[g.group].add([j],g.weight,'REPLACE')
    o.parent=ob;o.modifiers.new('a','ARMATURE').object=ob;bpy.ops.object.select_all(action='DESELECT');[q.select_set(True) for q in(lo,o,ob)];F=f'{out}/{nom}.glb'
    bpy.ops.export_scene.gltf(filepath=F,use_selection=True,export_format='GLB',export_image_format='WEBP',export_image_quality=72,export_animations=False,export_yup=True,export_skins=True,export_vertex_color='ACTIVE')
    B=open(F,'rb').read();l=struct.unpack('<I',B[12:16])[0];J=json.loads(B[20:20+l])      # découpe franche plutôt que transparence
    print('couleurs',['COLOR_0' in p['attributes'] for q in J['meshes'] for p in q['primitives']],[q['name'] for q in J['materials']])
    for q in J['materials']:
        if q['name']=='poils':q.update(alphaMode='MASK',alphaCutoff=.4,doubleSided=False)
        if q['name']==nom:q.setdefault('extensions',{})['KHR_materials_specular']={'specularFactor':.4}
    j=json.dumps(J,separators=(',',':')).encode();j+=b' '*(-len(j)%4);R=B[20+l:];open(F,'wb').write(b'glTF'+struct.pack('<II',2,20+len(j)+len(R))+struct.pack('<I',len(j))+b'JSON'+j+R);print('FAIT poils',len(Q),'faces',os.path.getsize(F)//1024,'Ko')
