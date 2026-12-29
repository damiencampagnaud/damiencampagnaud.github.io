# Image de reconstitution d'une fiche, à partir du modèle 3D (Blender) : fond transparent, cadrée au plus près de l'animal
#   Blender -b -P reconstitution.py -- modele.glb image.webp [vue x,y,z] [marge] [bouchon : rayon, pour fermer le trou au centre de la spirale]
import bpy,sys,os,math,numpy as np
from mathutils import Vector
a=sys.argv[sys.argv.index('--')+1:];src,out=a[:2];vue=tuple(map(float,a[2].split(','))) if len(a)>2 else (.62,-1,.16);marge=float(a[3]) if len(a)>3 else 1.12
bpy.ops.wm.read_factory_settings(use_empty=True);bpy.ops.import_scene.gltf(filepath=src);sc=bpy.context.scene
for o in list(sc.objects):
    if o.type=='MESH' and not any(m.type=='ARMATURE' for m in o.modifiers):bpy.data.objects.remove(o)      # formes d'os ajoutées par l'import
bpy.context.view_layer.update();dg=bpy.context.evaluated_depsgraph_get();P=[]
for o in sc.objects:
    if o.type=='MESH':e=o.evaluated_get(dg);P+=[e.matrix_world@v.co for v in e.data.vertices]
V=np.array([tuple(p) for p in P]);c=(V.min(0)+V.max(0))/2;L=np.ptp(V,axis=0).max();d=np.array(vue);d/=np.linalg.norm(d)
cp=bpy.context.preferences.addons['cycles'].preferences;cp.compute_device_type='METAL';cp.get_devices();sc.render.engine='CYCLES';sc.cycles.device='GPU'      # carte graphique du Mac
for v in cp.devices:v.use=v.type=='METAL'
sc.cycles.samples=96;sc.cycles.use_denoising=True;sc.render.film_transparent=True
sc.view_settings.view_transform='Standard'
w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;g=w.node_tree.nodes['Background'];g.inputs[0].default_value=(.86,.88,.88,1);g.inputs[1].default_value=.7      # une lumière douce tout autour
def lampe(p,e,s):
    l=bpy.data.lights.new('l','AREA');l.energy=e*L*L;l.size=s*L;o=bpy.data.objects.new('l',l);sc.collection.objects.link(o);o.location=c+np.array(p)*L;o.rotation_euler=(Vector(c)-o.location).to_track_quat('-Z','Y').to_euler()
lampe((-1.2,-1.8,1.9),52,1.2);lampe((1.9,-1.1,.5),13,1.6);lampe((.4,1.8,1.4),16,1.2)
cam=bpy.data.cameras.new('c');cam.lens=85;co=bpy.data.objects.new('c',cam);sc.collection.objects.link(co);sc.camera=co;co.rotation_euler=(-Vector(d)).to_track_quat('-Z','Y').to_euler();co.location=c+d*L*5
bpy.context.view_layer.update();R=np.array(co.rotation_euler.to_matrix());Q=(V-c)@R;ctr=(Q.min(0)+Q.max(0))/2;sz=np.ptp(Q,axis=0);k=min(1500/sz[0],1000/sz[1]);sc.render.resolution_x,sc.render.resolution_y=int(sz[0]*k*marge),int(sz[1]*k*marge)
dist=max(sz[0],sz[1])*marge/2/(cam.sensor_width/2/85)+sz[2]/2;co.location=c+R@np.array([ctr[0],ctr[1],0])+d*dist
if len(a)>4:      # le centre de l'enroulement est à l'origine du modèle
    bpy.ops.mesh.primitive_uv_sphere_add(radius=float(a[4])*L,location=(0,0,0));bpy.context.object.scale=(1,.15,1);m=bpy.data.materials.new('b');m.use_nodes=True;q=m.node_tree.nodes['Principled BSDF'];q.inputs['Base Color'].default_value=(.09,.065,.045,1);q.inputs['Roughness'].default_value=1;q.inputs['Specular IOR Level'].default_value=0;bpy.context.object.data.materials.append(m)
s=sc.render.image_settings;s.file_format='PNG';s.color_mode='RGBA';t=out+'.png';sc.render.filepath=t;bpy.ops.render.render(write_still=True)
im=bpy.data.images.load(t);W,H=im.size;q=np.empty(W*H*4,'f');im.pixels.foreach_get(q);q=q.reshape(H,W,4);p=np.argwhere(q[...,3]>.02);(y0,x0),(y1,x1)=p.min(0),p.max(0)+1      # on rogne le vide
assert min(y0,x0,H-y1,W-x1)>0,'animal coupé : augmenter la marge'
q=q[y0:y1,x0:x1];n=bpy.data.images.new('n',x1-x0,y1-y0,alpha=True);n.pixels.foreach_set(np.ascontiguousarray(q).ravel());n.file_format='WEBP';n.filepath_raw=out;n.save(quality=86);os.remove(t);print('FAIT',out,*n.size)
