# Longs poils : bandes découpées posées sur un modèle après finit. Elles suivent le sens du poil, retombent, et copient les os de la peau dessous.
from detail_commun import *
from mathutils import Vector
from mathutils.bvhtree import BVHTree
un_=lambda v:v/(np.linalg.norm(v)+1e-9)
def touffe_image(nom,g=3,T=512,var=4):                             # var mèches côte à côte : brins serrés à la racine, séparés à la pointe ; gris neutre, la teinte vient des sommets
    R=np.random.default_rng(g);o=np.zeros((T,T,4),np.float32);l=T//var;y=np.linspace(0,1,T)[:,None]      # y : 0 racine, 1 pointe
    for v in range(var):
        x=np.arange(l)[None]/l;al=np.zeros((T,l),np.float32);te=np.full((T,l),.55,np.float32);pr=np.zeros((T,l),np.float32)
        for i in range(60):
            c=R.uniform(.10,.90);b=.5+(c-.5)*R.uniform(.40,1.05)+R.uniform(-.09,.09);fin=R.uniform(.45,1.)*(1-.62*abs(2*c-1)**1.5);deb=R.uniform(0,.16);w=R.uniform(.014,.028);ce=c+(b-c)*y**1.4+.014*np.sin(y*R.uniform(4,10)+i);la=w*np.clip(1-(y/fin)**3,0,1)**.7;d=np.abs(x-ce);m=np.clip((la-d)*l*.9+.5,0,1)*(y<fin)*(y>deb);z=R.random();q=(m>.3)&(z>=pr);te=np.where(q,R.uniform(.50,1.)*(1-.35*np.clip(d/(la+1e-4),0,1)),te);pr=np.where(q,z,pr);al=np.maximum(al,m)
        o[:,v*l:(v+1)*l,:3]=(te*(.72+.28*y))[...,None];o[:,v*l:(v+1)*l,3]=al
    I=bpy.data.images.new(nom+'_crin',T,T,alpha=True);I.pixels.foreach_set(np.concatenate([np.clip(o[...,:3],0,1)**(1/2.2),o[...,3:]],2).ravel());I.pack();return I
def crin(nom,out,dx,zones,sens,teinte,qual=60,graine=4,var=4):     # zones : (poids(V,N), nombre, longueur, largeur, écart, retombée, levée) ; sens(V,N) -> direction ; teinte(V,hasard) -> couleur racine, couleur pointe
    lo=bpy.data.objects[nom];ob=lo.parent;me=lo.data;R=np.random.default_rng(graine);D=A(dx,0,0);n=len(me.vertices);v=np.zeros(n*3,np.float32);me.vertices.foreach_get('co',v);v=v.reshape(-1,3);me.calc_loop_triangles();m0=[i for i,m in enumerate(me.materials) if m and m.name.startswith(nom)];tri=np.array([t.vertices[:] for t in me.loop_triangles if t.material_index in m0]);a,b,c=[v[tri[:,i]] for i in range(3)];cr=np.cross(b-a,c-a);ar=np.linalg.norm(cr,axis=1)/2+1e-12;FN=cr/(2*ar[:,None]);bv=BVHTree.FromPolygons([tuple(q) for q in v],[tuple(int(i) for i in t) for t in tri])
    P,NN,U,O,C,Q=[],[],[],[],[],[];nb=0
    for poids,nombre,lo_,la_,ecart,chute,lever in zones:
        w=ar*np.clip(poids((a+b+c)/3+D,FN),0,None);k=R.choice(len(tri),nombre*5,p=w/w.sum());r1,r2=np.sqrt(R.random(len(k))),R.random(len(k));p=a[k]*(1-r1)[:,None]+b[k]*(r1*(1-r2))[:,None]+c[k]*(r1*r2)[:,None];g={};gar=[]
        for i,q in enumerate(p):                                   # points espacés d'au moins « écart »
            z=tuple((q//ecart).astype(int))
            if any(np.linalg.norm(q-p[j])<ecart for dx_ in(-1,0,1) for dy in(-1,0,1) for dz in(-1,0,1) for j in g.get((z[0]+dx_,z[1]+dy,z[2]+dz),())):continue
            g.setdefault(z,[]).append(i);gar.append(i)
            if len(gar)>=nombre:break
        p=p[gar];N=FN[k[gar]];ce=(a+b+c)/3;NL=np.stack([un_((FN*(ar*np.exp(-((ce-q)**2).sum(1)/.05))[:,None]).sum(0)) for q in p]);NL[:,2]=np.maximum(NL[:,2],.05);NL=np.stack([un_(q) for q in NL]);NL=np.stack([un_(q+.8*max(0,.7-m@q)*m) for q,m in zip(NL,N*A(1,1,0)+1e-6)]);S_=sens(p+D,NL);c0,c1=teinte(p+D,NL,R.random((len(p),3)))
        for i in range(len(p)):
            nn=N[i];t=un_(S_[i]-nn*(nn@S_[i]));L=lo_*R.uniform(.78,1.2);l=la_*R.uniform(.8,1.2);q=p[i]-t*L*.10-nn*.012;u0=R.integers(var)/var;u1=u0+1/var;base=len(P);tr=tri[k[gar[i]]];os_=int(tr[np.argmin(np.linalg.norm(v[tr]-p[i],axis=1))]);nb+=1
            if R.random()<.5:u0,u1=u1,u0
            for j in range(4):
                e=un_(np.cross(nn,t))
                for s in(-.5,.5):
                    x=q+e*s*l;h=bv.find_nearest(Vector(x),.5)
                    if h[0] is not None and j:
                        y,ny=np.array(h[0]),np.array(h[1]);he=(x-y)@ny;mi=.010+lever*j/3*(.6+.8*((i*7)%5)/4)
                        if he<mi and he>-.12:x=x+ny*(mi-he)
                    x[2]=max(x[2],.02);P.append(x);NN.append(un_(NL[i]+A(0,0,.15)));U.append((u0 if s<0 else u1,j/3));O.append(os_);C.append(c0[i]*(1-j/3)+c1[i]*(j/3))
                t=un_(t+A(0,0,-1)*chute);q=q+t*L/3
            Y=np.array(P[base:]).reshape(4,2,3).mean(1);d=np.diff(Y,axis=0);ld=np.linalg.norm(d,axis=1)
            if ld.max()>L*.55 or min((d[0]@d[1])/(ld[0]*ld[1]+1e-9),(d[1]@d[2])/(ld[1]*ld[2]+1e-9))<.55:                      # mèche pliée par un creux : on l'enlève
                del P[base:],NN[base:],U[base:],O[base:],C[base:];nb-=1;continue
            Q+=[(base+2*j,base+2*j+2,base+2*j+3,base+2*j+1) for j in range(3)]
    m=bpy.data.meshes.new('crin');m.from_pydata([tuple(q) for q in P],[],Q);uv=m.uv_layers.new(name=me.uv_layers[0].name);li=np.zeros(len(m.loops),np.int32);m.loops.foreach_get('vertex_index',li);uv.data.foreach_set('uv',np.array(U,np.float32)[li].ravel());ca=m.color_attributes.new('teinte','FLOAT_COLOR','POINT');ca.data.foreach_set('color',np.c_[np.clip(np.array(C),0,1),np.ones(len(C))].astype(np.float32).ravel());m.color_attributes.active_color=ca;m.polygons.foreach_set('use_smooth',np.ones(len(Q),bool));m.normals_split_custom_set_from_vertices([tuple(q) for q in NN])
    mt=mater('crin',(1,1,1),.92);nt=mt.node_tree;bs=nt.nodes['Principled BSDF'];im=nt.nodes.new('ShaderNodeTexImage');im.image=touffe_image(nom,var=var);vc=nt.nodes.new('ShaderNodeVertexColor');vc.layer_name='teinte';mu=nt.nodes.new('ShaderNodeMix');mu.data_type='RGBA';mu.blend_type='MULTIPLY';mu.inputs[0].default_value=1;z_=nt.nodes.new('ShaderNodeMath');z_.operation='GREATER_THAN';z_.inputs[1].default_value=.42
    for x,y in((im.outputs[0],mu.inputs[6]),(vc.outputs[0],mu.inputs[7]),(mu.outputs[2],bs.inputs['Base Color']),(im.outputs[1],z_.inputs[0]),(z_.outputs[0],bs.inputs['Alpha'])):nt.links.new(x,y)
    m.materials.append(mt);o=bpy.data.objects.new('crin',m);bpy.context.collection.objects.link(o);G={}
    for j,i in enumerate(O):
        for g in me.vertices[i].groups:G.setdefault(g.group,[]).append((j,g.weight))
    for g in lo.vertex_groups:
        vg=o.vertex_groups.new(name=g.name)
        for j,w in G.get(g.index,()):vg.add([j],w,'REPLACE')
    o.parent=ob;o.modifiers.new('a','ARMATURE').object=ob;bpy.ops.object.select_all(action='DESELECT');[q.select_set(True) for q in(lo,o,ob)]
    bpy.ops.export_scene.gltf(filepath=f'{out}/{nom}.glb',use_selection=True,export_format='GLB',export_image_format='WEBP',export_image_quality=qual,export_animations=False,export_yup=True,export_skins=True);print('FAIT crin',nb,'mèches',os.path.getsize(f'{out}/{nom}.glb')//1024,'Ko')
