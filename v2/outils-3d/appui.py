# appui.py -- glb : cherche les angles (repère du jeu) qui gardent la main posée quand le tronc se redresse, puis mesure sur le vrai maillage
import bpy,sys,numpy as np;from mathutils import Matrix,Quaternion,Vector
f=sys.argv[-1];bpy.ops.wm.read_factory_settings(use_empty=True);bpy.ops.import_scene.gltf(filepath=f);ar=[o for o in bpy.data.objects if o.type=='ARMATURE'][0];o=[o for o in bpy.data.objects if o.type=='MESH' and not o.name.startswith('Ico')][0]
AX={'X':(1,0,0),'Y':(0,0,1),'Z':(0,-1,0)};b=ar.data.bones;h=lambda n:np.array(ar.matrix_world@b[n].head_local)
def R(a,t):return np.array(Matrix.Rotation(t,3,Vector(AX[a])))
pt,p0,p1,p2=h('tronc'),h('bras_G'),h('avantbras_G'),h('main_G')
def poignet(th,q):
    G=R('Z',th);a=pt+G@(p0-pt);G=G@R('X',q[0])@R('Z',q[1]);e=a+G@(p1-p0);G=G@R('X',q[2])@R('Z',q[3]);return e+G@(p2-p1),G
def solve(th):
    q=np.zeros(4)
    for _ in range(60):
        r=poignet(th,q)[0]-p2;J=np.stack([(poignet(th,q+1e-4*np.eye(4)[i])[0]-p2-r)/1e-4 for i in range(4)],1);q=q-np.linalg.pinv(J)@r
    return q
T=.16;q=solve(T);k=q/T;print('ANGLES pour',T,q.round(3),'rapports',k.round(2),'reste mm',[round(1000*float(np.linalg.norm(poignet(t,k*t)[0]-p2)),1) for t in(.04,.08,.12,.16)])
n={v.index:v.name for v in o.vertex_groups};m=np.array([n[max(v.groups,key=lambda q:q.weight).group] for v in o.data.vertices])
def pose(d):
    for bo in ar.pose.bones:
        D=Matrix.Identity(3)
        for a,t in d.get(bo.name,[]):D=D@Matrix.Rotation(t,3,Vector(AX[a]))
        r=(ar.matrix_world@bo.bone.matrix_local).to_3x3().normalized();bo.rotation_mode='QUATERNION';bo.rotation_quaternion=(r.inverted()@D@r).to_quaternion()
    bpy.context.view_layer.update();e=o.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh();return np.array([o.matrix_world@v.co for v in e.vertices])
P0=pose({})
for t in(0,.08,.16):
    d={'tronc':[('Z',t)]}
    for c,s in(('_G',1),('_D',-1)):d['bras'+c]=[('X',s*k[0]*t),('Z',k[1]*t)];d['avantbras'+c]=[('X',s*k[2]*t),('Z',k[3]*t)];d['main'+c]=[('X',-s*(k[0]+k[2])*t),('Z',-(1+k[1]+k[3])*t)]
    P=pose(d);print('tronc',t,'plus bas (mm)',{g:round(1000*float(P[m==g,2].min()),1) for g in('main_G','main_D','pied_G','pied_D','bassin','tronc','queue4','machoire')},'glisse main mm',round(1000*float(np.linalg.norm((P-P0)[m=='main_G'],axis=1).max()),1))
