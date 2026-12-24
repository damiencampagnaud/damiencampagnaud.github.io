# Mammuthus columbi. 1) python3 grille.py columbi 6 ; 2) python3 columbi.py (ivoire peint dans un coin vide) ; 3) python3 prep.py columbi ; 4) Blender
import sys
if '-P' not in sys.argv:
    from PIL import Image,ImageFilter;import numpy as np,json
    f=json.load(open('ref/columbi.json'));im=Image.open('ref/columbi.png').convert('RGBA').transpose(Image.FLIP_LEFT_RIGHT);I=np.array(im).astype(np.float32);H,W=I.shape[:2];X,Z=np.meshgrid((np.arange(W)-f['x0'])*f['s'],(f['y1']-np.arange(H))*f['s'])
    rng=np.random.default_rng(3);R=(X>1.45)&(X<3.2)&(Z>.1)&(Z<1.2);g=lambda h,w,b:np.array(Image.fromarray((rng.random((h,w))*255).astype(np.uint8)).resize((W,H),3).filter(ImageFilter.GaussianBlur(b))).astype(np.float32)/255
    k=(.76+.2*g(280,14,1.2)+.18*g(24,40,3))*(.72+.28*np.clip((X-1.45)/1.6*4,0,1));I[R]=np.concatenate([np.array([214,198,163])*k[...,None],np.full((H,W,1),255)],-1)[R].clip(0,255)
    Image.fromarray(I.astype(np.uint8)).save('ref/columbi-f.png');sys.exit()
sys.path.insert(0,sys.argv[-1]);import poils;exec(poils.source((.075,.032,.012)).replace("bpy.ops.uv.smart_project(angle_limit=1.15,island_margin=.002)","deplie(lo)"))
C=(.24,.2,.15);J=lambda z,a,b,y,w=.9,k=1.:((a+b)/2,y,z,(b-a)/2*k,w)
s=S2(-.05,8.1,1.3,-.03,4.85,.018)
def ys(x,z):
    i,k=int((x-s.o[0])/s.h),int((z-s.o[2])/s.h);j=np.nonzero(s.d[i,:,k]<0)[0];return float(s.ax[1][j.max()])
s.chain([tb(*q) for q in((.3,3.3,2.4,.8),(.5,3.57,2.0,.82),(.75,3.79,1.8,.86),(1.07,3.98,1.75,.9),(1.5,4.08,1.785,.9),(2,4.145,1.8,.86),(2.4,4.22,1.86,.8),(2.75,4.4,1.96,.72),(3.07,4.57,2.09,.66),(3.4,4.65,2.2,.62),(3.68,4.58,2.35,.58))],None,.2,6)
s.chain([(3.75,0,3.45,.98,.66),(4.05,0,3.55,.84,.68),(4.4,0,3.62,.76,.74)],None,.2,6)
s.ell((5.03,0,4.13),(.52,.5,.585),None,.18);s.ell((4.75,.2,3.9),(.42,.32,.5),None,.2)                            # dôme du crâne
s.chain([(4.7,0,3.65,.68,.8),(5.05,0,3.6,.6,.86),(5.3,0,3.7,.46,.95)],None,.15)
s.chain([(5.3,0,3.78,.44,.95),(5.46,0,3.4,.41,.92),(5.6,0,3.05,.345,.9),(5.7,0,2.7,.285,.95),(5.735,0,2.35,.243),(5.738,0,1.9,.207),(5.725,0,1.5,.184),(5.715,0,1.1,.16),(5.713,0,.75,.143),(5.7,0,.5,.13),(5.665,0,.3,.11),(5.61,0,.2,.075)],None,.12,7)
s.chain([(4.6,.15,3.4,.42,1.1),(4.95,.1,3.25,.31,1.25),(5.25,0,3.1,.17,1.4)],None,.14)                              # mandibule
s.chain([(5.15,.36,3.55,.26),(5.38,.41,3.2,.22),(5.52,.43,2.92,.185)],None,.12)                                                 # fourreaux des défenses
a=.42;R=np.stack([A(math.cos(a),math.sin(a),0),A(-math.sin(a),math.cos(a),0),A(0,0,1)],1);ye=ys(4.62,3.95)
s.ell((4.52,ye+.06,3.95),(.25,.05,.36),None,.07,R);s.ell((4.5,ye+.1,3.72),(.15,.04,.24),None,.05,R);s.ell((4.55,ye+.125,3.95),(.17,.02,.26),None,.04,R,cut=True)
e=A(5.355,ys(5.355,3.745)-.03,3.745);s.ell(e+A(0,-.03,0),(.1,.045,.08),None,.04);s.eyes2=[(e+A(.012,.004,0),.062)]
s.tag=1;TU=[(5.45,.43,3.02,.13),(5.57,.47,2.68,.137),(5.76,.55,2.27,.137),(6.04,.68,1.88,.132),(6.42,.81,1.57,.124),(6.88,.89,1.4,.114),(7.34,.87,1.46,.1),(7.7,.74,1.75,.084),(7.9,.55,2.15,.063),(7.93,.4,2.5,.037),(7.89,.33,2.7,.008)];s.chain(TU,None,.03,9);s.tag=0
s.chain([(.75,.42,2.9,.72,.62),J(2.2,.3,1.55,.6,.7),J(1.99,.3,1.46,.62,.74),J(1.75,.34,1.36,.63,.8),J(1.51,.39,1.22,.64,.86),J(1.28,.44,1.09,.64,.94),J(1.04,.44,1.04,.64,1.),J(.8,.43,1.02,.64),J(.57,.41,1.01,.64),J(.33,.4,1.07,.64),J(.16,.38,1.14,.64)],None,.18,7);s.ell((.79,.64,.1),(.41,.37,.13),None,.1)
s.chain([(3.6,.4,3.0,.62,.62),J(2.4,3.3,4.2,.62,.72),J(1.99,3.31,4.2,.65,.76),J(1.75,3.37,4.18,.66,.8),J(1.51,3.43,4.15,.66,.86),J(1.28,3.46,4.12,.66,.9),J(1.04,3.48,4.1,.66,.96),J(.8,3.49,4.09,.66),J(.57,3.5,4.06,.66),J(.33,3.47,4.1,.66),J(.16,3.44,4.18,.66)],None,.18,7);s.ell((3.83,.66,.1),(.4,.37,.13),None,.1)
for x,y in((.79,.64),(3.83,.66)):
    for a in(-60,-22,16,54):a=math.radians(a);s.ell((x+.385*math.cos(a),y+.345*math.sin(a),.09),(.07,.075,.1),C,.025)
s.chain([(.34,0,3.35,.16),(.19,0,3.1,.1),(.115,0,2.7,.066),(.09,0,2.2,.048),(.078,0,1.65,.042),(.066,0,1.25,.062),(.06,0,.95,.02)],None,.07,7)
for n,a,b,p,r in(('bassin',(.75,0,3.0),(1.9,0,3.0),'',1.0),('torse',(1.9,0,3.0),(3.5,0,3.3),'bassin',1.1),('cou',(3.8,0,3.45),(4.3,0,3.65),'torse',.75),('tete',(4.5,0,3.9),(5.35,0,3.7),'cou',.6),('trompe1',(5.62,0,3.0),(5.735,0,2.3),'tete',.28),('trompe2',(5.735,0,2.3),(5.725,0,1.6),'trompe1',.24),('trompe3',(5.725,0,1.6),(5.713,0,.9),'trompe2',.22),('trompe4',(5.713,0,.9),(5.63,0,.22),'trompe3',.22),('queue1',(.25,0,3.2),(.1,0,2.3),'bassin',.18),('queue2',(.1,0,2.3),(.06,0,1.0),'queue1',.2)):s.os(n,a,b,p,r)
for i,(p,q) in enumerate(((0,2),(2,4),(4,6),(6,10))):s.os('defense%d'%i,TU[p][:3],TU[q][:3],'tete' if i==0 else 'defense%d'%(i-1),.22,True)
s.os('cuisse',(.8,.45,2.8),(.8,.63,1.5),'bassin',.55,True);s.os('jambe',(.8,.63,1.5),(.72,.64,.45),'cuisse',.42,True);s.os('pied',(.72,.64,.38),(.95,.64,.08),'jambe',.42,True)
s.os('epaule',(3.7,.45,2.9),(3.78,.65,1.6),'torse',.5,True);s.os('avantbras',(3.78,.65,1.6),(3.78,.66,.45),'epaule',.42,True);s.os('main',(3.78,.66,.38),(4.0,.66,.08),'avantbras',.42,True)
E_=4/4.65;DX=2.7;post=lambda v:(v-A(DX,0,0))*E_      # garrot à 4 m
TC=cat(TU,8);TL=np.r_[0,np.cumsum(np.linalg.norm(np.diff(TC[:,:3],axis=0),axis=1))];print('FAIT défense',round(TL[-1]*E_,2),'m');TL/=TL[-1]
p1,p2=poils.prj(e,.24,.06),poils.prj(A(4.52,0,3.92),.42,0)
def proj(V,N,tag,xz):      # la défense prend l'ivoire peint à part : longueur en x, tour en z
    o=p2(V,N,tag,p1(V,N,tag,xz));i=np.nonzero(tag>.02)[0];q=V[i]*A(1,0,1)+A(0,1,0)*np.abs(V[i][:,1:2]);j=np.argmin(((q[:,None]-TC[None,:,:3])**2).sum(2),1);d=q-TC[j,:3];g=np.stack([1.55+1.5*TL[j],.65+.42*np.sin(np.arctan2(d[:,2],d[:,1])*.999)],1);w=tag[i]>.5;o[i[w]]=g[w];return o
def deplie(lo):      # les défenses à part, sinon elles recouvrent la tête sur la texture
    import bmesh
    o=dict(angle_limit=1.15,island_margin=.002);bpy.ops.uv.smart_project(**o);bpy.context.tool_settings.mesh_select_mode=(False,False,True);bm=bmesh.from_edit_mesh(lo.data)
    for q in bm.faces:c=A(*q.calc_center_median())/E_+A(DX,0,0);c[1]=abs(c[1]);d=np.linalg.norm(TC[:,:3]-c,axis=1);q.select=bool(d.min()<TC[d.argmin(),3]*1.25)
    bmesh.update_edit_mesh(lo.data);bpy.ops.uv.smart_project(**o);bpy.ops.mesh.select_all(action='SELECT');bpy.ops.uv.select_all(action='SELECT');bpy.ops.uv.average_islands_scale();bpy.ops.uv.pack_islands(margin=.002)
finit2(s,'columbi',post,sys.argv[-1]+'/out',proj=proj,bosse=.03,rough=.9,tris=16000)
