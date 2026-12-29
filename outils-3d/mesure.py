# Vue de côté, de face ou de dessus d'un modèle, à plat et sans perspective, fond transparent, cadrée au plus juste :
#   Blender -b -P mesure.py -- dossier-3d dossier-de-sortie nom[:cote|face|dessus|envergure[:n]] …   (n : ne garder que l'animal n° n d'un groupe, d'après ses os « …_n »)
# Imprime la largeur et la hauteur de l'image, en unités du modèle : elles servent à la mettre à l'échelle dans la fiche (images.js).
import bpy,bmesh,sys,math,numpy as np
from mathutils import Matrix,Vector
a=sys.argv[sys.argv.index('--')+1:];src,out=a[:2]
AXES={'cote':((1,0,0),(0,0,1)),'gauche':((-1,0,0),(0,0,1)),'face':((0,1,0),(0,0,1)),'dessus':((1,0,0),(0,1,0)),'envergure':((0,1,0),(-1,0,0))}      # droite et haut de l'image
for n in a[2:]:
    nom,v,seul=(n.split(':')+['',''])[:3];v=v or 'cote'
    bpy.ops.wm.read_factory_settings(use_empty=True);bpy.ops.import_scene.gltf(filepath=f'{src}/{nom}.glb');sc=bpy.context.scene
    for o in list(sc.objects):
        if o.type=='MESH' and o.name.startswith('Icosphere'):bpy.data.objects.remove(o)      # forme d'os ajoutée par l'import
    for o in sc.objects if seul else []:
        if o.type=='MESH':
            g={x.index for x in o.vertex_groups if x.name.endswith('_'+seul)};b=bmesh.new();b.from_mesh(o.data);q=b.verts.layers.deform.verify()
            bmesh.ops.delete(b,geom=[x for x in b.verts if not g&set(x[q].keys())],context='VERTS');b.to_mesh(o.data);b.free()
    bpy.context.view_layer.update();dg=bpy.context.evaluated_depsgraph_get();P=[]
    for o in sc.objects:
        if o.type=='MESH':
            e=o.evaluated_get(dg);q=np.empty(len(e.data.vertices)*3,'f');e.data.vertices.foreach_get('co',q);M=np.array(e.matrix_world);P.append(q.reshape(-1,3)@M[:3,:3].T+M[:3,3])
    V=np.concatenate(P);r,h=(np.array(x,float) for x in AXES[v]);d=np.cross(r,h);X,Y,Z=V@r,V@h,V@d
    w,t=np.ptp(X),np.ptp(Y);L=max(w,t,np.ptp(Z));c=(X.min()+X.max())/2*r+(Y.min()+Y.max())/2*h+(Z.min()+Z.max())/2*d
    sc.render.engine='CYCLES';sc.cycles.samples=40;sc.cycles.use_denoising=True;sc.render.film_transparent=True;sc.view_settings.view_transform='Standard'
    k=min(900/w,700/t);sc.render.resolution_x=max(8,round(w*k));sc.render.resolution_y=max(8,round(t*k))
    wd=bpy.data.worlds.new('w');sc.world=wd;wd.use_nodes=True;wd.node_tree.nodes['Background'].inputs[0].default_value=(.86,.88,.88,1);wd.node_tree.nodes['Background'].inputs[1].default_value=.75
    def lampe(x,y,z,e,s):
        l=bpy.data.lights.new('l','AREA');l.energy=e*L*L;l.size=s*L;o=bpy.data.objects.new('l',l);sc.collection.objects.link(o);o.location=Vector(c+(x*r+y*h+z*d)*L);o.rotation_euler=(Vector(c)-o.location).to_track_quat('-Z','Y').to_euler()
    lampe(-1.1,1.5,1.8,55,1.2);lampe(1.7,.4,1.3,16,1.6)
    cam=bpy.data.cameras.new('c');cam.type='ORTHO';cam.ortho_scale=max(w,t);cam.clip_end=L*10;cam.clip_start=L*.01;co=bpy.data.objects.new('c',cam);sc.collection.objects.link(co);sc.camera=co
    m=Matrix.Identity(4)
    for i in range(3):m[i][0],m[i][1],m[i][2],m[i][3]=r[i],h[i],d[i],c[i]+d[i]*L*3
    co.matrix_world=m
    s=sc.render.image_settings;s.file_format='WEBP';s.quality=88;s.color_mode='RGBA';sc.render.filepath=f'{out}/{nom}-m.webp';bpy.ops.render.render(write_still=True);print('MESURE',nom,v,round(float(w),5),round(float(t),5))
