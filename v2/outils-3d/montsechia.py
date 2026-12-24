# Montsechia vidalii, forme à longues feuilles, d'après le rameau de Rubies (photo de la fiche). Maillage direct : tiges en tubes, feuilles charnues un peu arquées, sans texture. Unité : cm, axe z
import bpy,math,sys,os,numpy as np
from mathutils import Vector
r=np.random.default_rng(5);V=[];F=[];K=[];W=[];Z=Vector((0,0,1));H=6.;NB=6;LG=[]
def axe(t):return Vector((.35*math.sin(t*3.),.22*math.sin(t*4.4+.6)-.12,H*t))          # tige principale souple, t de 0 à 1
def poids(t,b=None,s=0):                                      # os de la tige, ou de la tige et d'un long rameau
    k=min(max(t*NB-.5,0),NB-1);i=min(int(k),NB-2);w={f'tige{i}':1-(k-i),f'tige{i+1}':k-i}
    if b is None:return w
    s=min(1,s*2);return {**{n:v*(1-s) for n,v in w.items()},b:s}
def tube(P,R,col,w,n=6,plat=1.,nor=None):                     # tube le long de P, rayons R ; plat aplatit suivant nor
    o=len(V)
    for i,p in enumerate(P):
        d=(P[min(i+1,len(P)-1)]-P[max(i-1,0)]).normalized();b=(nor or (Vector((1,.13,.2)))).cross(d).normalized();a=d.cross(b)
        for j in range(n):
            q=2*math.pi*j/n;V.append(p+b*math.cos(q)*R[i]+a*math.sin(q)*R[i]*plat);K.append(col(i/(len(P)-1)));W.append(w(i/(len(P)-1)))
    for i in range(len(P)-1):
        for j in range(n):F.append((o+i*n+j,o+i*n+(j+1)%n,o+i*n+n+(j+1)%n,o+i*n+n+j))
    F.append(tuple(o+j for j in range(n))[::-1]);F.append(tuple(o+(len(P)-1)*n+j for j in range(n)))
mix=lambda a,b,t:tuple(x+(y-x)*t for x,y in zip(a,b))
T0,T1=(.1,.14,.04),(.17,.27,.07)
def feuille(p,d,ax,l,w):                                      # d : départ ; ax : axe du rameau, vers lequel la feuille se recourbe
    v=r.uniform(.75,1.2);a=mix((.09,.17,.035),(.12,.24,.05),r.random());b=(.3,.42,.12)
    P=[p+d*l*s+ax*l*.75*s*s for s in(0,.3,.62,.9,1.)]
    tube(P,[l*.07,l*.1,l*.105,l*.09,l*.05],lambda t:tuple(v*c for c in mix(a,b,t*t)),lambda t:w,5,.75,ax)
def rameau(p,d,l,rad,w,n,lf):                                 # rameau feuillé : n paires de feuilles opposées, chaque paire tournée d'un quart de tour
    e=d.cross(Z).normalized() if abs(d.z)<.98 else Vector((1,0,0));h=d.cross(e);P=[p+d*l*s+Z*l*.25*s*s for s in np.linspace(0,1,5)];tube(P,[rad*(1-.5*i/4) for i in range(5)],lambda t:mix(T0,T1,t),w)
    for i in range(n):
        s=(i+.6)/(n+.0);s=min(s,1);q=p+d*l*s+Z*l*.25*s*s;ax=(d+Z*.5*s).normalized();u=e if i%2 else h;u=(u-ax*u.dot(ax)).normalized()
        for c in(1,-1):
            k=.45+.75*s;feuille(q,(u*c+ax*k).normalized(),ax,lf*(1-.3*s)*r.uniform(.88,1.12),w(s))
tube([axe(t) for t in np.linspace(0,1,26)],[.19-.13*t for t in np.linspace(0,1,26)],lambda t:mix(T0,T1,t),poids,9)      # 4 mm de diamètre au plus
N=17;long={2:1.75,3:2.1,6:1.5}                               # noeuds qui portent de longs rameaux, comme sur le fossile
for i in range(N):
    t=.07+.88*(i/(N-1))**.96;p=axe(t);ax=(axe(min(t+.02,1))-axe(t-.02)).normalized();a=math.pi/2*i+.35
    for c in(0,1):
        q=a+math.pi*c+r.uniform(-.12,.12);o=Vector((math.cos(q),math.sin(q),0));d=(o+ax*r.uniform(.6,.85)).normalized();pp=p+o*(.12-.07*t)
        if i==0:feuille(pp,(o+ax*.1).normalized(),ax,.42,poids(t));continue                      # deux feuilles isolées à la base
        if i in long:
            l=long[i]*r.uniform(.85,1.1);n=f'rameau{i}{c}';LG.append((n,pp,pp+d*l*.9,t));w=lambda s,t=t,n=n:poids(t,n,s);rameau(pp,d,l,.065,w,4,.34)
            for j in range(1,7):                             # ses propres petits rameaux, opposés
                s=j/7.2;m=pp+d*l*s+Z*l*.25*s*s;dd=(d+Z*.5*s).normalized();e=dd.cross(Z).normalized();h=dd.cross(e);v=e if j%2 else h
                for k in(1,-1):rameau(m,(v*k+dd*.9).normalized(),.26*(1.15-.5*s),.035,lambda _,s=s,w=w:w(s),3,.32)
        else:rameau(pp,d,.72*(1.12-.5*t),.05,lambda s,t=t:poids(t),5,.38)
rameau(axe(1),(axe(1)-axe(.97)).normalized(),.3,.05,lambda s:poids(1),4,.3)
bpy.ops.object.select_all(action='SELECT');bpy.ops.object.delete()
me=bpy.data.meshes.new('montsechia');me.from_pydata([tuple(v) for v in V],[],F);me.validate();ob=bpy.data.objects.new('montsechia',me);bpy.context.collection.objects.link(ob)
at=me.color_attributes.new('col','FLOAT_COLOR','POINT');at.data.foreach_set('color',np.array([(*k,1) for k in K],np.float32).ravel());me.color_attributes.active_color=at;me.polygons.foreach_set('use_smooth',np.ones(len(me.polygons),bool))
m=bpy.data.materials.new('montsechia');m.use_nodes=True;nt=m.node_tree;c=nt.nodes.new('ShaderNodeVertexColor');c.layer_name='col';bs=nt.nodes['Principled BSDF'];nt.links.new(c.outputs[0],bs.inputs['Base Color']);bs.inputs['Roughness'].default_value=.5;me.materials.append(m)
ar=bpy.data.armatures.new('os');ao=bpy.data.objects.new('squelette',ar);bpy.context.collection.objects.link(ao);bpy.context.view_layer.objects.active=ao;ao.select_set(True);bpy.ops.object.mode_set(mode='EDIT')
for i in range(NB):e=ar.edit_bones.new(f'tige{i}');e.head=axe(i/NB);e.tail=axe((i+1)/NB);e.parent=ar.edit_bones[f'tige{i-1}'] if i else None
for n,a,b,t in LG:e=ar.edit_bones.new(n);e.head=a;e.tail=b;e.parent=ar.edit_bones[f'tige{min(int(t*NB),NB-1)}']
bpy.ops.object.mode_set(mode='OBJECT')
G={b.name:ob.vertex_groups.new(name=b.name) for b in ar.bones}
for i,w in enumerate(W):
    for n,v in w.items():
        if v>.004:G[n].add([i],v,'REPLACE')
ob.parent=ao;ob.modifiers.new('a','ARMATURE').object=ao;bpy.ops.object.select_all(action='DESELECT');ob.select_set(True);ao.select_set(True)
out=sys.argv[-1]+'/out';zs=[v.z for v in V];xs=[v.x for v in V];rmax=.19;print('mesures',min(zs),max(zs),min(xs),max(xs))
bpy.ops.export_scene.gltf(filepath=out+'/montsechia.glb',use_selection=True,export_format='GLB',export_animations=False,export_yup=True,export_skins=True,export_vertex_color='MATERIAL')
print('FAIT montsechia',sum(len(f)-2 for f in F),'triangles',os.path.getsize(out+'/montsechia.glb')//1024,'Ko')
sys.path.insert(0,sys.argv[-1]);from sculpte import apercu;bpy.context.scene.render.engine='CYCLES';apercu(ob,'montsechia',out)
