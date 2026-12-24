# Intérieur de la gueule : la fente est trop étroite pour la cuisson des textures, on lui donne une matière unie. À appeler après machoire.rigide
import bpy
def palais(nom,fente,x0,r,out,col=(.2,.055,.045)):      # fente(x) : hauteur de la fente ; x0 : fond de la gueule ; r : demi-épaisseur de la fente
    o=bpy.data.objects[nom];m=bpy.data.materials.new('palais');m.use_nodes=True;b=m.node_tree.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(*col,1);b.inputs['Roughness'].default_value=.55
    o.data.materials.append(m);k=len(o.data.materials)-1;n=0
    for p in o.data.polygons:
        c=p.center
        if p.material_index==0 and c.x>x0 and abs(p.normal.z)>.75 and abs(c.z-fente(c.x))<r*1.5 and (p.normal.z>0)==(c.z<fente(c.x)):p.material_index=k;n+=1
    assert n>40,'intérieur de la gueule non trouvé';bpy.ops.object.select_all(action='DESELECT');o.select_set(True);bpy.data.objects['squelette'].select_set(True)
    bpy.ops.export_scene.gltf(filepath=f'{out}/{nom}.glb',use_selection=True,export_format='GLB',export_image_format='WEBP',export_image_quality=72,export_animations=False,export_yup=True,export_skins=True);print('FAIT palais',nom,n,'faces')
