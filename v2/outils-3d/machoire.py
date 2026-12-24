# Mâchoire rigide : appelée après finit2. Les sommets étiquetés (tag 1, devant la charnière) suivent l'os « machoire » seul, puis le GLB est réexporté.
import bpy,numpy as np
from mathutils.kdtree import KDTree
def rigide(nom,V,tag,H,rampe,out):      # V : sommets fins après post ; H : charnière après post ; rampe : distance où la peau passe du crâne à la mâchoire
    o=bpy.data.objects[nom];p=(V[:,0]>H[0]-rampe*.2)&(np.hypot(V[:,0]-H[0],V[:,2]-H[2])<rampe*40);I=np.nonzero(p)[0];k=KDTree(len(I))
    for j,i in enumerate(I):k.insert(V[i],j)
    k.balance();T=np.clip(tag[I],0,1);ga,gt=o.vertex_groups['machoire'],o.vertex_groups['tete'];n=0
    yeux={v for q in o.data.polygons if q.material_index for v in q.vertices}
    for v in o.data.vertices:
        if v.index in yeux:continue
        c=np.array(v.co);W={g.group:g.weight for g in v.groups};m=W.pop(ga.index,0.)
        if c[0]>H[0]-rampe*.2:
            _,j,_=k.find(v.co);t=np.clip(np.hypot(c[0]-H[0],c[2]-H[2])/rampe,0,1);w=float(T[j]*t*t*(3-2*t))
        elif m:w=0.
        else:continue
        W[gt.index]=W.get(gt.index,0.)+m;s=sum(W.values()) or 1.
        for g,x in W.items():o.vertex_groups[g].add([v.index],x/s*(1-w),'REPLACE')
        if w>.002:ga.add([v.index],w,'REPLACE');n+=1
        elif m:ga.remove([v.index])
    bpy.ops.object.select_all(action='DESELECT');o.select_set(True);bpy.data.objects['squelette'].select_set(True)
    bpy.ops.export_scene.gltf(filepath=f'{out}/{nom}.glb',use_selection=True,export_format='GLB',export_image_format='WEBP',export_image_quality=72,export_animations=False,export_yup=True,export_skins=True)
    assert n>100,'mâchoire non trouvée';print('FAIT mâchoire',nom,n,'sommets')
