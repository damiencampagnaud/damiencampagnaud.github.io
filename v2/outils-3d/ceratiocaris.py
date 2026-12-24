import sys;sys.path.insert(0,sys.argv[-1]);from sculpte import *
# Un individu en cm (bouclier de 1 cm), puis un petit groupe : boucliers de 0,25 à 1 cm
K=(.5,.33,.15);M=(.62,.42,.24);P=(.66,.5,.34);C=(.12,.06,.04)
s=S(-1.12,1.06,.26,-.4,.32,.0056)
s.chain([(.02,0,.035,.115,.62),(.15,0,.02,.18,.62),(.35,0,-.005,.225,.6),(.55,0,-.01,.225,.58),(.75,0,.012,.18,.56),(.9,0,.045,.11,.52),(.985,0,.075,.045,.5)],K,.02,8)
s.chain([(.0,0,.155,.016),(.3,0,.222,.014),(.6,0,.218,.014),(.9,0,.15,.014),(1.02,0,.092,.012)],K,.03,6)      # charnière du dos
s.chain([(.06,0,-.14,.055,.9),(.3,0,-.17,.1,.95),(.55,0,-.17,.1,.95),(.78,0,-.1,.07,.9),(.93,0,-.01,.03,.9)],C,.02,6,cut=True)      # les deux valves s'ouvrent vers le bas
s.chain([(-.02,0,.03,.075,.8),(.2,0,-.02,.08,.8),(.5,0,-.05,.08,.7),(.75,0,-.02,.06,.7),(.9,0,.02,.03,.7)],M,.015,6)
for i in range(8):x=.68-.07*i;s.chain([(x,.03,-.09,.017,.7),(x-.015,.045,-.2,.015,.6),(x-.05,.04,-.268+.03*abs(i-3.5)/3.5,.006)],P,.01,4)      # petites pattes
Z=[(.03,.03),(-.1,.015),(-.2,-.005),(-.3,-.03),(-.4,-.06),(-.5,-.095),(-.6,-.135),(-.7,-.18)]
for i,((a,b),(c,d)) in enumerate(zip(Z[:-1],Z[1:])):r=.088-.0065*i;s.chain([(a,0,b,r*.93,.82),(c+.012,0,d+.004,r,.82)],M,.008,2)
s.chain([(-.68,0,-.165,.045,.9),(-.8,0,-.215,.027),(-.95,0,-.285,.015),(-1.09,0,-.355,.004)],M,.012,6)      # pointe centrale
s.chain([(-.69,.03,-.165,.026,1.),(-.77,.075,-.18,.022,.6),(-.87,.13,-.205,.005)],M,.008,5)      # deux lames plus courtes
for q in(('corps',(.05,0,.02),(.95,0,.06),'',.3),('abd1',(-.02,0,.025),(-.3,0,-.03),'corps',.11),('abd2',(-.3,0,-.03),(-.66,0,-.16),'abd1',.11),('telson',(-.7,0,-.18),(-1.05,0,-.34),'abd2',.08),('pattes1',(.6,0,-.1),(.58,0,-.25),'corps',.07),('pattes2',(.42,0,-.1),(.4,0,-.27),'corps',.07),('pattes3',(.24,0,-.1),(.22,0,-.25),'corps',.07)):s.os(*q)
def peau(p,n,c):
    x,z=p[:,0],p[:,2];f=fbm(p*9,4);g=fbm(p*28+3,3);coq=ss(.08,.03,np.abs(c-A(*K)).sum(1));dos=ss(-.1,.2,z)
    k=c*(.75+.5*f)[:,None];k=mel(k,(.2,.11,.05),coq*dos*.55);k=mel(k,(.7,.5,.26),coq*ss(-.05,-.2,z)*.5);st_=np.abs((z*26+x*2.5+.5*f)%1-.5);k=mel(k,(.28,.16,.07),coq*ss(.14,.02,st_)*.16);an=np.abs(((x+.14)/.1)%1-.5)*(x<-.03)+(x>=-.03);k=mel(k,(.3,.16,.08),(x>-.72)*ss(.2,.04,an)*.75)
    return k,-.008*(x>-.72)*ss(.2,.04,an)+.004*(g-.45)-coq*.0014*ss(.14,.02,st_)
finit(s,'ceratiocaris',peau,3600,1024,.34,sys.argv[-1]+'/out')
# Le groupe : (x, y, z, cap, taille du bouclier en cm)
o=bpy.data.objects['ceratiocaris'];ar=bpy.data.objects['squelette'];from mathutils import Matrix;L=[]
for i,(x,y,z,c,e) in enumerate(((.3,-.9,.1,.1,1.),(-1.9,-.3,.75,-.25,.8),(1.7,.5,.85,.2,.7),(-.4,.9,1.25,-.1,.55),(2.1,-.8,-.05,.35,.45),(-1.7,-1.1,-.3,-.05,.5),(-2.6,.8,.1,.3,.35),(.9,1.1,-.1,-.3,.6),(-.1,-.2,.75,.25,.25))):
    b=ar.copy();b.data=ar.data.copy();m=o.copy();m.data=o.data.copy();[bpy.context.collection.objects.link(q) for q in(b,m)];m.parent=None;m.modifiers.clear();T_=Matrix.Translation((x,y,z))@Matrix.Rotation(c,4,'Z')@Matrix.Rotation(.12*math.sin(i*2.3),4,'Y')@Matrix.Scale(e,4)
    b.data.transform(T_);m.data.transform(T_)
    for h in b.data.bones:h.name=f'{h.name}_{i}'
    for h in m.vertex_groups:h.name=f'{h.name}_{i}' if not h.name.endswith(f'_{i}') else h.name
    L.append((b,m))
for h in(o,ar):bpy.data.objects.remove(h)
def joint(k):
    bpy.ops.object.select_all(action='DESELECT');[q[k].select_set(True) for q in L];bpy.context.view_layer.objects.active=L[0][k];bpy.ops.object.join();return L[0][k]
ar=joint(0);o=joint(1);o.parent=ar;o.modifiers.new('a','ARMATURE').object=ar;o.name='ceratiocaris'
bpy.ops.object.select_all(action='DESELECT');o.select_set(True);ar.select_set(True)
bpy.ops.export_scene.gltf(filepath=sys.argv[-1]+'/out/ceratiocaris.glb',use_selection=True,export_format='GLB',export_image_format='WEBP',export_image_quality=82,export_animations=False,export_yup=True,export_skins=True)
bpy.context.view_layer.update();os.rename(sys.argv[-1]+'/out/ceratiocaris-0.png',sys.argv[-1]+'/out/ceratiocaris-seul.png');apercu(o,'ceratiocaris',sys.argv[-1]+'/out');print('FAIT groupe',len(o.data.polygons),[g.name for g in o.vertex_groups][:9])
