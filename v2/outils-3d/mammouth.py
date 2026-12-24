# 1) python3 grille.py mammouth 5.6 ; 2) python3 mammouth.py (retouche de la planche) ; 3) python3 prep.py mammouth ; 4) Blender
import sys
if '-P' not in sys.argv:      # défense effacée du pelage et de la trompe, ivoire peint à part dans un coin vide
    from PIL import Image,ImageDraw,ImageFilter;import numpy as np,json
    f=json.load(open('ref/mammouth.json'));im=Image.open('ref/mammouth.png').convert('RGBA').transpose(Image.FLIP_LEFT_RIGHT);I=np.array(im).astype(np.float32);H,W=I.shape[:2];X,Z=np.meshgrid((np.arange(W)-f['x0'])*f['s'],(f['y1']-np.arange(H))*f['s'])
    pol=Image.new('L',(W,H));ImageDraw.Draw(pol).polygon([(f['x0']+x/f['s'],f['y1']-z/f['s']) for x,z in((3.98,2.09),(4.27,2.09),(4.33,1.8),(4.46,1.57),(4.58,1.48),(4.64,1.45),(5.0,1.26),(5.3,1.35),(5.36,1.85),(5.6,1.95),(5.65,1.3),(5.3,1.0),(4.9,1.0),(4.55,1.14),(4.25,1.4),(4.1,1.68))],fill=255);m=np.array(pol.filter(ImageFilter.MaxFilter(9)))>0
    o=I.copy();ga=lambda z:np.interp(z,[.3,.9,1.5,1.75],[4.275,4.285,4.25,4.28]);dr=lambda z:np.interp(z,[.25,.5,1,1.2,1.6,1.9],[4.44,4.49,4.55,4.575,4.605,4.59])
    zt=1.05-np.abs((Z-1.05)%1.2-.6)*.9;u=(X-ga(Z))/(dr(Z)-ga(Z));tr=m&(Z<1.75)&(u>0)&(u<1);xs=ga(zt)+u*(dr(zt)-ga(zt));o[m]=0
    o[tr]=I[(f['y1']-zt/f['s']).astype(int).clip(0,H-1)[tr],(f['x0']+xs/f['s']).astype(int).clip(0,W-1)[tr]]
    yy,xx=np.where(m&~tr&(X<4.36)&(Z>1.72));o[yy,xx]=I[yy-int(.42/f['s']),xx]
    rng=np.random.default_rng(3);R=(X>4.8)&(X<5.55)&(Z>.05)&(Z<.45);g=lambda h,w,b:np.array(Image.fromarray((rng.random((h,w))*255).astype(np.uint8)).resize((W,H),3).filter(ImageFilter.GaussianBlur(b))).astype(np.float32)/255
    k=(.72+.26*g(280,14,1.2)+.2*g(24,40,3))*(.72+.28*np.clip((X-4.8)/.75*4,0,1));o[R]=np.concatenate([np.array([216,199,162])*k[...,None],np.full((H,W,1),255)],-1)[R].clip(0,255)
    Image.fromarray(o.astype(np.uint8)).save('ref/mammouth-f.png')
    # mèches : le détail du pelage de la planche, sur un brun uni, découpé en longues pointes
    a=np.array(im.convert('RGB'));c=Image.fromarray(a[int(f['y1']-2.05/f['s']):int(f['y1']-1.35/f['s']),int(f['x0']+.62/f['s']):int(f['x0']+2.3/f['s'])]).resize((1024,512),Image.LANCZOS);b=np.array(c).astype(np.float32)
    b=(b-np.array(c.filter(ImageFilter.GaussianBlur(40))).astype(np.float32))*1.15+b.mean((0,1));bas=np.zeros(1024);haut=np.ones(1024)
    for x0 in np.arange(-10,1030,5.):      # chaque mèche : une pointe de largeur et de longueur variées
        w=rng.uniform(5,17);l=rng.uniform(.45,1);x=np.arange(1024);p=1-np.abs(x-x0-rng.uniform(-4,4))/w;bas=np.maximum(bas,np.where(p>0,l*np.clip(p*1.6,0,1)**.45,0));haut=np.minimum(haut,np.where(p>0,.3-(.3-.02)*np.clip(p*1.4,0,1)**.6*rng.uniform(.4,1),1))
    yy=np.linspace(0,1,512)[:,None];al=np.clip((bas-yy)*40+.5,0,1)*np.clip((yy-haut)*40+.5,0,1)*255;b*=(1.04-.16*yy)[...,None]
    Image.fromarray(np.dstack([b,al]).clip(0,255).astype(np.uint8)).save('ref/mammouth-meches.png');sys.exit()
sys.path.insert(0,sys.argv[-1]);exec(open(sys.argv[-1]+'/sculpte2.py').read().replace('(.5,.2,.03)','(.075,.032,.012)').replace('c_+A(.0,rr*.62,0)','c_+rr*.62*A(.5,.86,.05)').replace("bpy.ops.uv.smart_project(angle_limit=1.15,island_margin=.002)","deplie(lo)"))      # yeux brun sombre
import struct
from mathutils import kdtree
C=(.2,.17,.12)
s=S2(-.05,5.68,1.0,-.05,3.5,.0128)
def ys(x,z):
    i,k=int((x-s.o[0])/s.h),int((z-s.o[2])/s.h);j=np.nonzero(s.d[i,:,k]<0)[0];return float(s.ax[1][j.max()])
s.chain([tb(*q) for q in((.3,2.0,1.35,.8),(.5,2.25,1.12,.8),(.75,2.44,1.02,.88),(1,2.55,.98,.95),(1.5,2.75,.94,.93),(2,2.95,.96,.86),(2.35,3.14,1.05,.78),(2.65,3.22,1.18,.7),(2.9,3.2,1.32,.66),(3.15,3.11,1.5,.62),(3.4,3.1,1.72,.58))],None,.15,6)
s.chain([(3.45,0,2.55,.48,.85),(3.72,0,2.6,.5,.88),(3.95,0,2.5,.42,.9)],None,.15);s.ell((3.72,0,2.98),(.36,.36,.42),None,.14);s.ell((3.66,.16,3.06),(.2,.17,.24),None,.12)
s.chain([(3.95,0,2.72,.34,.95),(4.12,0,2.4,.32,.9),(4.28,0,2.1,.275,.85),(4.38,0,1.8,.215,.88),(4.425,0,1.5,.178),(4.425,0,1.2,.152),(4.415,0,.9,.134),(4.39,0,.6,.116),(4.365,0,.35,.1),(4.33,0,.18,.085),(4.27,0,.11,.06)],None,.09,7)
s.chain([(3.6,.1,2.3,.27,1.2),(3.85,.08,2.13,.2,1.2),(4.08,0,2.02,.11,1.2)],None,.1)
s.chain([(3.92,.22,2.55,.17),(4.05,.27,2.25,.14),(4.13,.29,2.03,.12)],None,.08)
a=.45;R=np.stack([A(math.cos(a),math.sin(a),0),A(-math.sin(a),math.cos(a),0),A(0,0,1)],1);ye=ys(3.46,2.78)
s.ell((3.47,ye+.025,2.78),(.13,.035,.165),None,.05,R);s.ell((3.5,ye+.062,2.77),(.08,.013,.115),None,.03,R,cut=True)
e=A(3.97,ys(3.97,2.69)-.022,2.69);s.ell(e+A(0,-.022,0),(.075,.032,.06),None,.03);s.eyes2=[(e+A(.014,.004,0),.05)]
s.tag=1;TU=[(4.1,.27,2.12,.085),(4.17,.31,1.93,.09),(4.27,.375,1.69,.09),(4.43,.46,1.45,.086),(4.66,.56,1.23,.08),(4.94,.63,1.12,.073),(5.22,.62,1.16,.064),(5.42,.54,1.31,.053),(5.52,.42,1.52,.041),(5.53,.32,1.72,.028),(5.49,.25,1.9,.006)];s.chain(TU,None,.02,9);s.tag=0
s.chain([(.55,.32,1.75,.5,.7),(.52,.42,1.3,.42,.8),(.47,.46,.95,.34,.85),(.41,.47,.62,.29,.92),(.38,.47,.35,.27,1),(.4,.47,.14,.28,1.05)],None,.14,7);s.ell((.46,.47,.08),(.36,.3,.12),None,.08)
s.chain([(2.88,.3,2.0,.42,.75),(2.88,.42,1.5,.36,.8),(2.88,.47,1.05,.31,.88),(2.9,.47,.65,.28,.95),(2.89,.47,.35,.265,1),(2.9,.47,.14,.275,1.05)],None,.14,7);s.ell((2.94,.47,.08),(.34,.29,.12),None,.08)
for x,rx in((.46,.36),(2.94,.34)):
    for a in(-62,-22,18,58):a=math.radians(a);s.ell((x+rx*.95*math.cos(a),.47+.285*math.sin(a),.07),(.06,.066,.085),C,.02)
s.chain([(.34,0,2.05,.13),(.27,0,1.85,.075),(.22,0,1.6,.055),(.14,0,1.4,.06),(.09,0,1.2,.075),(.07,0,1.02,.02)],None,.05,7)
for n,a,b,p,r in(('bassin',(.6,0,1.8),(1.6,0,1.9),'',.75),('torse',(1.6,0,1.9),(2.85,0,2.2),'bassin',.8),('cou',(3.0,0,2.4),(3.45,0,2.6),'torse',.5),('tete',(3.55,0,2.75),(4.1,0,2.4),'cou',.42),('trompe1',(4.27,0,2.1),(4.42,0,1.6),'tete',.2),('trompe2',(4.42,0,1.6),(4.425,0,1.1),'trompe1',.17),('trompe3',(4.425,0,1.1),(4.39,0,.6),'trompe2',.16),('trompe4',(4.39,0,.6),(4.3,0,.12),'trompe3',.16),('queue1',(.32,0,2.0),(.2,0,1.55),'bassin',.13),('queue2',(.2,0,1.55),(.07,0,1.0),'queue1',.15)):s.os(n,a,b,p,r)
for i,(p,q) in enumerate(((1,3),(3,5),(5,7),(7,10))):s.os('defense%d'%i,TU[p][:3],TU[q][:3],'tete' if i==0 else 'defense%d'%(i-1),.17,True)
s.os('cuisse',(.55,.35,1.6),(.48,.46,.95),'bassin',.36,True);s.os('jambe',(.48,.46,.95),(.4,.47,.3),'cuisse',.3,True);s.os('pied',(.4,.47,.25),(.55,.47,.06),'jambe',.3,True)
s.os('epaule',(2.88,.35,1.85),(2.88,.47,1.05),'torse',.34,True);s.os('avantbras',(2.88,.47,1.05),(2.89,.47,.3),'epaule',.3,True);s.os('main',(2.89,.47,.25),(3.05,.47,.06),'avantbras',.3,True)
TC=cat(TU,8);TL=np.r_[0,np.cumsum(np.linalg.norm(np.diff(TC[:,:3],axis=0),axis=1))];TL/=TL[-1]
def proj(V,N,tag,xz):      # la défense prend l'ivoire peint à part : longueur en x, tour en z
    i=np.nonzero(tag>.02)[0];q=V[i]*A(1,0,1)+A(0,1,0)*np.abs(V[i][:,1:2]);j=np.argmin(((q[:,None]-TC[None,:,:3])**2).sum(2),1);d=q-TC[j,:3];g=np.stack([4.83+.69*TL[j],.25+.17*np.sin(np.arctan2(d[:,2],d[:,1])*.999)],1);o=xz-N[:,[0,2]]*(1-N[:,1:2]**2)*.06;k=np.exp(-(((V[:,[0,2]]-e[[0,2]])**2).sum(1)/.11**2)**2)[:,None];o=o*(1-k)+V[:,[0,2]]*k;w=(tag[i]>.5);o[i[w]]=g[w];return o
rng=np.random.default_rng(11);post=lambda v:v-A(2.75,0,0)
def poils(lo,nom,out):     # touffes de poils découpées, posées sur le corps : longues sous le ventre et la gorge, courtes ailleurs
    ob=lo.parent;me=lo.data;n=len(me.vertices);v=np.zeros(n*3,np.float32);me.vertices.foreach_get('co',v);v=v.reshape(-1,3)+A(2.75,0,0);nr=np.zeros(n*3,np.float32);me.vertices.foreach_get('normal',nr);nr=nr.reshape(-1,3)
    ta=np.array([sum(g.weight for g in q.groups if lo.vertex_groups[g.group].name.startswith(('defense','trompe'))) for q in me.vertices]);X,Y,Z=v.T;ay=np.abs(Y)
    k=kdtree.KDTree(n);[k.insert(p,i) for i,p in enumerate(v)];k.balance()
    pt=(ta<.06)&(np.arange(n)<n-4*170)&~((X>3.78)&(X<4.15)&(Z>2.5)&(Z<3.02))&~((np.abs(X-3.47)<.24)&(Z>2.5)&(Z<3.14)&(ay>.25))&(Z>.3)&~((X>4.05)&(Z<2.75));F=[]
    def pose(pred,nb,l,L,ev,ecart):
        c=np.nonzero(pt&pred)[0];pris=[]
        for i in rng.permutation(c):
            if len(pris)>=nb:break
            if pris and np.min(np.linalg.norm(v[pris]-v[i],axis=1))<ecart:continue
            pris.append(i);F.append((i,L*rng.uniform(.8,1.2),l*rng.uniform(.85,1.2),ev))
    dos=(nr[:,2]>.35);ventre=(X>.8)&(X<2.65)&(Z<1.35)&(nr[:,2]<.25)
    pose(ventre&(ay>.3),104,.36,.56,.07,.10);pose((X>.75)&(X<2.7)&(Z>1.25)&~dos,150,.34,.6,.022,.14);pose((X>2.5)&(X<3.5)&(Z>1.1)&(Z<2.6)&~dos,80,.34,.55,.025,.14)
    pose((X>3.3)&(X<4.08)&(Z<2.35)&(Z>1.8),56,.3,.44,.05,.09);pose((X<.95)&(Z>.9)&~dos,80,.32,.5,.025,.13);pose((Z<1.15)&(Z>.42)&((X<.95)|(X>2.45)),130,.24,.36,.035,.11)
    pose(dos&(X<3.3),175,.3,.42,.018,.11);pose((X>3.35)&(X<4.05)&(Z>2.95),80,.22,.34,.03,.085);pose((X<.24)&(Z<1.5),14,.12,.3,.03,.06);pose((X>3.4)&(X<4.0)&(Z>2.3)&(Z<2.95)&~dos,44,.24,.36,.015,.1)
    P=[];Nn=[];U=[];Q=[];O=[]
    for i,L,l,ev in F:
        N=nr[i];g=A(-.25 if v[i][0]<3.3 else 0,0,-1) if N[2]<.8 else A(-1 if v[i][0]<3.6 else .8,.25*np.sign(v[i][1]),-.2);t=g-N*(g@N);t/=np.linalg.norm(t)+1e-6;p=v[i]-t*L*.25+N*.006;u0=rng.uniform(0,1-l/1.28);u1=u0+l/1.28
        if rng.random()<.5:u0,u1=u1,u0
        b=len(P)
        for j in range(4):
            c=np.cross(N,t);c/=np.linalg.norm(c)+1e-6
            for e in(-.5,.5):
                w=p+c*e*l;_,iv,_=k.find(w);h=(w-v[iv])@nr[iv];w=w+nr[iv]*max(0,min(.12,.014+j*ev/6-h)) if h<.05 else w      # la mèche épouse le corps sans y entrer
                w[2]=max(w[2],.02);P.append(w);Nn.append(nr[i]*.75+A(0,0,.12));U.append((u0 if e<0 else u1,1-j/3));O.append(i)
            t=t+A(0,0,-.35);t/=np.linalg.norm(t);p=p+t*L/3
        Q+=[(b+2*j,b+2*j+2,b+2*j+3,b+2*j+1) for j in range(3)]
    m=bpy.data.meshes.new('poils');m.from_pydata([tuple(p-A(2.75,0,0)) for p in P],[],Q);uv=m.uv_layers.new(name=me.uv_layers[0].name);[setattr(uv.data[l.index],'uv',U[l.vertex_index]) for l in m.loops]
    m.polygons.foreach_set('use_smooth',np.ones(len(Q),bool));m.normals_split_custom_set_from_vertices([tuple(q/np.linalg.norm(q)) for q in Nn])
    mt=bpy.data.materials.new('poils');mt.use_nodes=True;nt=mt.node_tree;bs=nt.nodes['Principled BSDF'];bs.inputs['Roughness'].default_value=1;bs.inputs['Specular IOR Level'].default_value=.05;im=nt.nodes.new('ShaderNodeTexImage');im.image=bpy.data.images.load(HERE+'/ref/mammouth-meches.png');nt.links.new(im.outputs[0],bs.inputs['Base Color']);nt.links.new(im.outputs[1],bs.inputs['Alpha']);m.materials.append(mt)
    o=bpy.data.objects.new('poils',m);bpy.context.collection.objects.link(o)
    for g in lo.vertex_groups:o.vertex_groups.new(name=g.name)
    for j,i in enumerate(O):
        for g in me.vertices[i].groups:o.vertex_groups[g.group].add([j],g.weight,'REPLACE')
    o.parent=ob;o.modifiers.new('a','ARMATURE').object=ob;bpy.ops.object.select_all(action='DESELECT');[q.select_set(True) for q in(lo,o,ob)];f=f'{out}/{nom}.glb'
    bpy.ops.export_scene.gltf(filepath=f,use_selection=True,export_format='GLB',export_image_format='WEBP',export_image_quality=72,export_animations=False,export_yup=True,export_skins=True)
    B=open(f,'rb').read();l=struct.unpack('<I',B[12:16])[0];J=json.loads(B[20:20+l])      # découpe franche plutôt que transparence
    for q in J['materials']:
        if q['name']=='poils':q.update(alphaMode='MASK',alphaCutoff=.4,doubleSided=False);q['pbrMetallicRoughness']['baseColorFactor']=[.66,.76,.88,1]
        if q['name']=='mammouth':q.setdefault('extensions',{})['KHR_materials_specular']={'specularFactor':.3}      # peau et mèches au même ton
    j=json.dumps(J,separators=(',',':')).encode();j+=b' '*(-len(j)%4);R=B[20+l:];open(f,'wb').write(b'glTF'+struct.pack('<II',2,20+len(j)+len(R))+struct.pack('<I',len(j))+b'JSON'+j+R)
    print('FAIT poils',len(F),'touffes',os.path.getsize(f)//1024,'Ko');apercu0(lo,nom,out)
def deplie(lo):      # les défenses à part, sinon elles recouvrent la trompe sur la texture
    import bmesh
    o=dict(angle_limit=1.15,island_margin=.002);bpy.ops.uv.smart_project(**o);bpy.context.tool_settings.mesh_select_mode=(False,False,True);bm=bmesh.from_edit_mesh(lo.data)
    for q in bm.faces:c=A(*q.calc_center_median())+A(2.75,0,0);c[1]=abs(c[1]);d=np.linalg.norm(TC[:,:3]-c,axis=1);q.select=bool(d.min()<TC[d.argmin(),3]*1.25)
    bmesh.update_edit_mesh(lo.data);bpy.ops.uv.smart_project(**o);bpy.ops.mesh.select_all(action='SELECT');bpy.ops.uv.select_all(action='SELECT');bpy.ops.uv.average_islands_scale();bpy.ops.uv.pack_islands(margin=.002)
apercu0,apercu=apercu,poils
finit2(s,'mammouth',post,sys.argv[-1]+'/out',proj=proj,bosse=.05,rough=.9,tris=9500)
