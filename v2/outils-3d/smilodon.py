import sys;sys.path.insert(0,sys.argv[-1]);import poils;exec(poils.source((.42,.23,.05)).replace("bpy.ops.uv.smart_project(angle_limit=1.15,island_margin=.002)","deplie(lo)"))
G=(.2,.045,.04);D=(.7,.6,.42);C=(.05,.035,.03)
s=S2(-.03,1.9,.27,-.015,1.13,.0046)
def ys(x,z):
    i,k=int((x-s.o[0])/s.h),int((z-s.o[2])/s.h);j=np.nonzero(s.d[i,:,k]<0)[0];return float(s.ax[1][j.max()])
s.chain([tb(*q) for q in((.17,.815,.62,.95),(.25,.865,.57,.9),(.35,.905,.545,.84),(.5,.92,.525,.8),(.65,.925,.48,.78),(.8,.925,.452,.78),(.93,.94,.45,.76),(1.05,1.0,.455,.72),(1.15,1.03,.458,.7),(1.24,1.03,.49,.68))],None,.045,6)
s.chain([(1.22,0,.77,.25,.7),(1.33,0,.82,.21,.72),(1.44,0,.88,.165,.78),(1.53,0,.91,.145,.86)],None,.05,7)
s.chain([tb(*q) for q in((1.54,1.045,.775,.9),(1.62,1.035,.775,.9),(1.68,1.0,.782,.84),(1.73,.955,.787,.8),(1.767,.915,.795,.76))],None,.03,7)
s.tag=1;s.chain([(1.5,.03,.8,.05,1.3),(1.6,.03,.782,.036,1.5),(1.7,.012,.768,.027,1.7),(1.768,0,.764,.024,1.5)],None,.012,7);s.tag=0      # mâchoire inférieure
s.ell((1.6,.09,.86),(.085,.04,.08),None,.05);s.ell((1.765,.04,.83),(.047,.034,.034),None,.02)
s.chain([(1.655,0,.789,.0062,30),(1.72,0,.79,.0062,30),(1.86,0,.791,.0062,30)],G,.003,6,cut=True)
s.chain([(1.645,0,.79,.026,2.2),(1.7,0,.788,.018,2.3)],G,.004);s.chain([(1.66,0,.786,.012,2.4),(1.72,0,.785,.01,2.6),(1.768,0,.783,.007,2.4)],(.42,.12,.11),.003)      # gorge et langue
CR=[(1.757,.058,.8,.025,.42),(1.752,.062,.755,.0235,.42),(1.742,.064,.71,.0205,.42),(1.722,.064,.655,.0135,.45),(1.682,.062,.6,.002,.6)];s.chain(CR,D,.004,12)
for i,y in enumerate((.008,.022,.036)):s.chain([(1.787-.006*i,y,.8,.006),(1.785-.006*i,y,.781,.0015)],D,.002,3);s.chain([(1.77-.006*i,y*.8,.775,.0055),(1.77-.006*i,y*.8,.793,.0015)],D,.002,3)
s.chain([(1.765,.038,.772,.009),(1.766,.038,.797,.0015)],D,.002,4)
a=.75;R=np.stack([A(math.cos(a),math.sin(a),0),A(-math.sin(a),math.cos(a),0),A(0,0,1)],1);ye=ys(1.54,1.0)
s.ell((1.535,ye+.012,1.025),(.045,.018,.055),None,.014,R);s.ell((1.547,ye+.026,1.022),(.03,.012,.04),None,.008,R,cut=True)
e=A(1.688,ys(1.688,.946)-.008,.946);s.ell(e+A(0,-.008,0),(.028,.016,.022),None,.012);s.eyes2=[(e+A(.006,-.001,0),.0185)]
s.chain([(.25,.08,.7,.165,.62),(.24,.115,.55,.145,.66),(.195,.128,.42,.105,.72),(.13,.132,.32,.077,.78),(.088,.134,.25,.069,.78),(.078,.134,.18,.058,.88),(.092,.134,.09,.053,1)],None,.04,7);s.ell((.14,.134,.04),(.092,.066,.047),None,.03)
s.chain([(1.16,.1,.74,.17,.6),(1.155,.128,.55,.128,.7),(1.15,.135,.41,.099,.8),(1.155,.136,.28,.078,.88),(1.16,.136,.17,.066,.95),(1.175,.136,.08,.062,1)],None,.04,7);s.ell((1.225,.136,.042),(.098,.074,.049),None,.03)
for x,y,rx in((.14,.134,.092),(1.225,.136,.098)):
    for q,l in((-.048,-.012),(-.017,.006),(.017,.006),(.048,-.012)):s.ell((x+rx*.78+l,y+q,.034),(.036,.019,.034),None,.007)
s.chain([(.17,0,.77,.055),(.1,0,.765,.044),(.045,0,.755,.038)],None,.03)
for n,a,b,p,r in(('bassin',(.25,0,.72),(.6,0,.72),'',.22),('torse',(.6,0,.72),(1.12,0,.75),'bassin',.25),('cou',(1.22,0,.8),(1.46,0,.9),'torse',.19),('tete',(1.52,0,.93),(1.74,0,.88),'cou',.12),('museau',(1.68,0,.825),(1.82,0,.825),'tete',.035),('machoire',(1.6,0,.755),(1.78,0,.755),'tete',.035),('queue',(.16,0,.77),(.04,0,.755),'bassin',.07)):s.os(n,a,b,p,r)
s.os('croc',(1.757,.062,.8),(1.7,.063,.61),'tete',.03,True);s.os('oreille',(1.53,ye,.99),(1.535,ye+.015,1.07),'tete',.03,True)
s.os('cuisse',(.25,.1,.66),(.2,.13,.42),'bassin',.15,True);s.os('jambe',(.2,.13,.42),(.085,.134,.25),'cuisse',.1,True);s.os('tarse',(.085,.134,.25),(.09,.134,.08),'jambe',.08,True);s.os('pied',(.09,.134,.06),(.22,.134,.03),'tarse',.08,True)
s.os('epaule',(1.16,.11,.7),(1.15,.135,.42),'torse',.14,True);s.os('avantbras',(1.15,.135,.42),(1.16,.136,.14),'epaule',.09,True);s.os('main',(1.165,.136,.08),(1.3,.136,.03),'avantbras',.09,True)
DX=.92;post=lambda v:v-A(DX,0,0);TC=cat(CR,8)
def deplie(lo):      # les canines à part, sinon elles recouvrent la lèvre sur la texture
    import bmesh
    o=dict(angle_limit=1.15,island_margin=.002);bpy.ops.uv.smart_project(**o);bpy.context.tool_settings.mesh_select_mode=(False,False,True);bm=bmesh.from_edit_mesh(lo.data)
    for q in bm.faces:c=A(*q.calc_center_median())+A(DX,0,0);c[1]=abs(c[1]);d=np.linalg.norm(TC[:,:3]-c,axis=1);q.select=bool(d.min()<TC[d.argmin(),3]*1.15 and c[2]<.79)
    bmesh.update_edit_mesh(lo.data);bpy.ops.uv.smart_project(**o);bpy.ops.mesh.select_all(action='SELECT');bpy.ops.uv.select_all(action='SELECT');bpy.ops.uv.average_islands_scale();bpy.ops.uv.pack_islands(margin=.002)
pj=poils.prj(e,.035,.015)
def pro(V,N,tag,xz):      # la mâchoire prend le pelage clair de la gorge : sur la planche, la canine la recouvre
    w=ss(.3,.7,tag)[:,None]*ss(1.6,1.66,V[:,0])[:,None];return pj(V,N,tag,xz)*(1-w)+np.stack([1.44+(V[:,0]-1.6)*.6,.8+(V[:,2]-.76)*.8+np.abs(V[:,1])*.4],1)*w
finit2(s,'smilodon',post,sys.argv[-1]+'/out',proj=pro,bosse=.005,rough=.85,tris=16000)
