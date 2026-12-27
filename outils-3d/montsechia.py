# Montsechia vidalii, deux rameaux posés côte à côte : la forme à longues feuilles et la forme à petites feuilles, qui porte les fruits. Gomez et al. 2015 (PNAS) les trouvent dans les mêmes couches, jamais attachées l'une à l'autre.
# Mesures lues sur les barres d'échelle de leurs figures 1 et 2 : rameaux de 4 à 5 cm, tige de 1 mm, longues feuilles de 2 mm opposées deux à deux, petites feuilles en écailles et en spirale, fruits de 1,8 x 0,9 mm par deux, au bout des petits rameaux, percés d'un pore.
# Ni racine, ni pétale. Couleurs et port dans l'eau supposés. Maillage direct, une petite texture commune. Unité : le centimètre, z vers le haut
import sys,os
OUTILS,OUT,TX=sys.argv[-3],sys.argv[-2],int(sys.argv[-1]);sys.path[:0]=[os.path.dirname(os.path.abspath(__file__)),OUTILS]
from pieces import *
R=np.random.default_rng(11);V,N,UV,CO,F,PO=[],[],[],[],[],[];OS=[];nb=[0];Z=A(0,0,1.);un=lambda v:v/(np.linalg.norm(v)+1e-12)
# texture : quatre bandes horizontales (feuille, tige, fruit, écaille) ; u le long, v autour
BANDES={'feuille':(0,.40),'tige':(.40,.64),'fruit':(.64,.84),'ecaille':(.84,1.)}
def anneaux(P,ra,rb,larg,bande,teinte,poids,n,us=None,bout=True):             # tube le long de P, demi-axes ra (selon larg) et rb ; poids : liste de {os: poids} par anneau
    P=np.asarray(P,float);m=len(P);T=np.gradient(P,axis=0);T/=np.linalg.norm(T,axis=1,keepdims=True)+1e-12;L=larg-T*(T@larg)[:,None];L/=np.linalg.norm(L,axis=1,keepdims=True)+1e-12;M=np.cross(T,L);ra,rb=np.asarray(ra,float),np.asarray(rb,float);q=np.linspace(0,2*np.pi,n+1);c,s=np.cos(q),np.sin(q)
    X=P[:,None]+L[:,None]*(ra[:,None]*c)[...,None]+M[:,None]*(rb[:,None]*s)[...,None];d=np.gradient(np.maximum(ra,rb))/(np.linalg.norm(np.gradient(P,axis=0),axis=1)+1e-9);nn=L[:,None]*(c*rb[:,None])[...,None]+M[:,None]*(s*ra[:,None])[...,None];nn/=np.linalg.norm(nn,axis=2,keepdims=True)+1e-12;nn=nn-T[:,None]*np.clip(d,-3,3)[:,None,None];nn/=np.linalg.norm(nn,axis=2,keepdims=True)
    o=nb[0];a,b=BANDES[bande];us=np.linspace(0,1,m) if us is None else np.asarray(us);uv=np.stack(np.broadcast_arrays(us[:,None]*.98+.01,a+.012+(b-a-.024)*np.linspace(0,1,n+1)[None]),-1)
    V.append(X.reshape(-1,3));N.append(nn.reshape(-1,3));UV.append(uv.reshape(-1,2));CO.append(np.tile(np.asarray(teinte,float),(m*(n+1),1)));PO.extend([w for w in poids for _ in range(n+1)]);g=o+np.arange(m*(n+1)).reshape(m,n+1);nb[0]+=m*(n+1)
    F.append(np.stack([g[:-1,:-1],g[:-1,1:],g[1:,1:],g[1:,:-1]],-1).reshape(-1,4))
def melange(a,b,k):return {n:w for n,w in {**{n:v*(1-k) for n,v in a.items()},**{n:v*k+a.get(n,0)*(1-k) for n,v in b.items()}}.items() if w>.004}
class Axe:                                                                   # une tige souple : points, rayon, os en chaîne
    def __init__(s,nom,P,r0,r1,no,par='',w0=None):
        s.P=cat([(*p,0) for p in P],10)[:,:3].astype(float);d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(s.P,axis=0),axis=1))];s.L=d[-1];s.u=d/s.L;s.r=lambda u:r0+(r1-r0)*u;s.w0=w0;s.noms=[f'{nom}{i}' for i in range(no)]
        for i,n in enumerate(s.noms):OS.append((n,s(i/no),s((i+1)/no),s.noms[i-1] if i else par))
    def __call__(s,u):return A(*[np.interp(u,s.u,s.P[:,k]) for k in range(3)])
    def dir(s,u):return un(s(min(1,u+.01))-s(max(0,u-.01)))
    def poids(s,u):
        n=len(s.noms);k=min(max(u*n-.5,0),n-1);i=min(int(k),max(n-2,0));w={s.noms[i]:1-(k-i)};
        if n>1:w[s.noms[i+1]]=k-i
        return melange(s.w0,w,min(1,u*n*1.6)) if s.w0 else w
    def tige(s,m,n,teinte):us=np.linspace(0,1,m);r=np.array([s.r(u) for u in us]);r[-1]*=.35;anneaux([s(u) for u in us],r,r,A(.3,1,.1),'tige',teinte,[s.poids(u) for u in us],n,us=(us*s.L/2.)%1.0001 if s.L<2 else us)
    def cote(s,u,a):t=s.dir(u);e=un(np.cross(t,A(.31,.9,.12)));h=np.cross(t,e);return e*math.cos(a)+h*math.sin(a)
VERT=lambda k:A(1.,1.,1.)*k
def longue(ax,u,d,l,w,k):                                                    # longue feuille charnue, en alêne : part de côté puis se redresse vers le bout du rameau, pointe arrondie
    t=ax.dir(u);p=ax(u)+d*ax.r(u)*.7;s=np.array([0,.22,.55,.86,1.]);P=[p+d*l*(.80*x-.18*x*x)+t*l*(.10*x+.66*x*x) for x in s];r=l*A(.070,.115,.125,.085,.004);anneaux(P,r,r*.72,un(np.cross(t,d)),'feuille',VERT(k)*A(1+R.uniform(-.1,.12),1,1),[w]*5,5)
def ecaille(ax,u,d,l,w,k):                                                   # petite feuille en écaille, plaquée sur le rameau
    t=ax.dir(u);p=ax(u)+d*ax.r(u)*.55;s=np.array([0,.45,1.]);P=[p+d*l*(.62*x-.24*x*x)+t*l*(.72*x+.12*x*x) for x in s];r=l*A(.20,.34,.01);anneaux(P,r,r*.45,un(np.cross(t,d)),'ecaille',VERT(k),[w]*3,4)
def fruit(p,d,larg,l,w,k):                                                   # fruit fermé, en goutte, un pore sombre près de la pointe (peint)
    s=np.array([0,.08,.24,.44,.62,.76,.87,.95,.99,1.]);r=l*A(.05,.13,.215,.245,.225,.165,.105,.080,.055,.0);anneaux([p+d*l*x for x in s],r,r*.86,larg,'fruit',VERT(k),[w]*10,10,us=s)
arc=lambda p,d,t,l,mont,cour,n=6:[p+d*l*(x-.22*cour*x**3)+Z*l*mont*x*x+t*l*cour*.34*math.sin(math.pi*x*.9)*x for x in np.linspace(0,1,n)]      # rameau souple qui se redresse et se courbe de côté
# ---- forme à longues feuilles
X0=A(-1.55,.0,0);T1=Axe('tige',[X0+A(.16*math.sin(h*1.1),.10*math.sin(h*.9+1),h) for h in np.linspace(0,5.4,8)],.062,.030,5);T1.tige(30,9,VERT(.95))
def garni(ax,pas,l,k0,deb=.05,tw=0.):                                       # feuilles opposées, chaque paire tournée d'un quart de tour, une petite touffe de jeunes feuilles à l'aisselle
    n=int(ax.L*(1-deb)/pas)
    for i in range(n+1):
        u=deb+(1-deb)*i/(n+.35);a=tw+math.pi/2*i+R.uniform(-.2,.2);w=ax.poids(u);e=1-.45*ss(.8,1.,np.float64(u))
        for c in(0,1):
            d=ax.cote(u,a+math.pi*c);k=k0*R.uniform(.80,1.18)*(1+.28*u);longue(ax,u,d,l*e*R.uniform(.86,1.14),w,k)
            if R.random()<.40:longue(ax,min(1,u+.012),un(d+ax.cote(u,a+math.pi*c+1.57)*R.choice([-.7,.7])),l*.55*e,w,k*1.2)
    for a in(0,1.6,3.1,4.7):longue(ax,.985,un(ax.cote(.98,a)*.55+ax.dir(.98)*.6),l*.55,ax.poids(1.),k0*1.4)      # bourgeon
NL=9
for i in range(NL):
    u=.10+.80*i/(NL-1);p=T1(u);w=T1.poids(u)
    for c in(0,1):
        a=math.pi/2*i+math.pi*c+.5+R.uniform(-.25,.25);d=T1.cote(u,a);l=(2.5-1.5*u)*R.uniform(.78,1.12);b=Axe(f'rameau{i}{"ab"[c]}',arc(p,d,np.cross(Z,d),l,.55,R.choice([-1,1])*R.uniform(.5,1.3)),.027,.012,2,'tige%d'%min(4,int(u*5)),w);b.tige(12,6,VERT(1.02));garni(b,.155,.205,.92,.10,R.uniform(0,3))
garni(T1,.30,.22,.88,.06)
# ---- forme à petites feuilles, avec ses fruits
X1=A(1.65,.15,.25);T2=Axe('axe',[X1+A(.13*math.sin(h*1.3+2),.12*math.sin(h*1.),h) for h in np.linspace(0,4.7,8)],.055,.026,5);T2.tige(26,8,VERT(.8))
def ecailles(ax,pas,l,k0):                                                   # en spirale serrée
    n=int(ax.L/pas)
    for i in range(n):u=(i+.5)/n;ecaille(ax,u,ax.cote(u,2.39996*i),l*(1-.35*u)*R.uniform(.9,1.1),ax.poids(u),k0*R.uniform(.78,1.2)*(1+.25*u))
ecailles(T2,.030,.125,.86);NF=0
for i in range(26):
    u=.05+.90*i/25;p=T2(u);w=T2.poids(u);a=2.39996*i+1.;d=T2.cote(u,a);l=(1.75-1.05*u)*R.uniform(.8,1.15);b=Axe(f'brin{i}_',arc(p,d,np.cross(Z,d),l,.50,R.uniform(-.7,.7)),.022,.013,2,'axe%d'%min(4,int(u*5)),w);b.tige(8,4,VERT(.85));ecailles(b,.029,.108,.98)
    if i%2==0:                                                  # deux fruits au bout, serrés, la pointe un peu écartée
        t=b.dir(1.);q=un(np.cross(t,b.cote(.99,.3)));NF+=1
        for c in(1,-1):fruit(b(1.)+q*c*.026-t*.01,un(t+q*c*.30),q,.18*R.uniform(.92,1.06),b.poids(1.),R.uniform(.88,1.12))
        for k in range(4):ecaille(b,.985,b.cote(.98,k*1.57),.085,b.poids(1.),1.1)
# ---- texture
mel=lambda a,b,t:a+(b-a)*np.asarray(t)[...,None]
T=min(TX,1024);C=np.zeros((T,T,3),np.float32);r=np.zeros((T,T),np.float32);U,Q=np.meshgrid((np.arange(T)+.5)/T,(np.arange(T)+.5)/T);tour=lambda q,s,k,g:fbm(np.stack([U*s,np.cos(2*np.pi*q)*g,np.sin(2*np.pi*q)*g],-1).reshape(-1,3),4,k).reshape(T,T)
for nom,(a,b) in BANDES.items():
    m=(Q>=a)&(Q<b);q=(Q-a-.012)/(b-a-.024);n1,n2=tour(q,5,3,1.1),tour(q,22,7,4.)
    if nom in('feuille','ecaille'):
        c=mel(mel(np.broadcast_to(A(.026,.135,.030),(T,T,3)),A(.070,.290,.060),ss(.05,.75,U)),A(.190,.440,.110),ss(.72,1.,U)*.75);cel=np.sin(U*150+6*n2)*np.sin(q*2*np.pi*9+4*n1);c=mel(c,A(.030,.080,.018),ss(.2,1.,cel)*.22);c=mel(c,A(.30,.42,.12),(np.abs(((q*2)%1)-.5)<.05)*.35*ss(1.,.7,U));c=mel(c,A(.17,.10,.035),ss(.60,.78,n1)*.35);z=.010*cel+.03*(n1-.5)
    elif nom=='tige':
        st=np.sin(q*2*np.pi*14+2*n1);c=mel(np.broadcast_to(A(.070,.160,.045),(T,T,3)),A(.190,.100,.055),ss(.35,.75,n1)*.75);c=mel(c,A(.060,.060,.022),ss(.2,1.,st)*.35);z=.03*st+.03*(n2-.5)
    else:
        st=np.sin(q*2*np.pi*13+3*n1);c=mel(np.broadcast_to(A(.300,.270,.110),(T,T,3)),A(.460,.130,.095),ss(.10,.75,U+.35*(n1-.5)));c=mel(c,A(.210,.080,.050),ss(.3,1.,st)*.30+ss(.80,.98,U)*.35);c=mel(c,A(.020,.012,.010),ss(.034,.020,np.hypot((U-.925)*.9,(q-.25)*.28)));z=.02*st+.04*(n2-.5)      # pore, sur le côté près de la pointe
    c=c*(.72+.56*n2)[...,None];C[m]=c[m];r[m]=z[m]
gy,gx=np.gradient(r*60);M=np.stack([-gx,-gy,np.ones_like(gx)],2);M/=np.linalg.norm(M,axis=2,keepdims=True)
# ---- objet : maillage, matière, squelette
V,N,UV,CO,F=[np.concatenate(z) for z in(V,N,UV,CO,F)];[bpy.data.objects.remove(o) for o in list(bpy.data.objects)]
me=bpy.data.meshes.new('montsechia');me.from_pydata(V.tolist(),[],F.tolist());ob=bpy.data.objects.new('montsechia',me);bpy.context.collection.objects.link(ob);uv=me.uv_layers.new(name='uv');li=np.zeros(len(me.loops),np.int32);me.loops.foreach_get('vertex_index',li);uv.data.foreach_set('uv',UV[li].astype(np.float32).ravel());me.polygons.foreach_set('use_smooth',np.ones(len(F),bool));me.normals_split_custom_set_from_vertices(N.tolist())
# ombre au coeur de la touffe : plus sombre près des tiges principales
ce=np.where(V[:,:1]<.05,T1(.5)[None],T2(.5)[None]);d=np.hypot(V[:,0]-ce[:,0],V[:,1]-ce[:,1]);CO=np.clip(CO*(.62+.42*ss(.05,1.1,d))[:,None],0,1.25)/1.25
at=me.color_attributes.new('col','FLOAT_COLOR','POINT');at.data.foreach_set('color',np.c_[CO,np.ones(len(CO))].astype(np.float32).ravel());me.color_attributes.active_color=at
def image(n,a,cs):I=bpy.data.images.new(n,T,T);I.colorspace_settings.name=cs;I.pixels.foreach_set(np.concatenate([a,np.ones((T,T,1))],2).astype(np.float32).ravel());I.pack();return I
srgb=lambda c:np.where(c<=.0031308,c*12.92,1.055*np.maximum(c,1e-9)**(1/2.4)-.055)
m=bpy.data.materials.new('peau');m.use_nodes=True;nt=m.node_tree;b=nt.nodes['Principled BSDF'];b.inputs['Roughness'].default_value=.42;i=nt.nodes.new('ShaderNodeTexImage');i.image=image('montsechia_c',srgb(np.clip(C*1.25,0,1)),'sRGB');vc=nt.nodes.new('ShaderNodeVertexColor');vc.layer_name='col';mx=nt.nodes.new('ShaderNodeMix');mx.data_type='RGBA';mx.blend_type='MULTIPLY';mx.inputs[0].default_value=1.
nt.links.new(i.outputs[0],mx.inputs[6]);nt.links.new(vc.outputs[0],mx.inputs[7]);nt.links.new(mx.outputs[2],b.inputs['Base Color']);e=nt.nodes.new('ShaderNodeTexImage');e.image=image('montsechia_n',M*.5+.5,'Non-Color');w=nt.nodes.new('ShaderNodeNormalMap');nt.links.new(e.outputs[0],w.inputs[1]);nt.links.new(w.outputs[0],b.inputs['Normal'])
nt.links.new(i.outputs[0],b.inputs['Emission Color']);b.inputs['Emission Strength'].default_value=.12;me.materials.append(m)      # feuilles minces : un peu de lumière les traverse
ar=bpy.data.armatures.new('os');ao=bpy.data.objects.new('squelette',ar);bpy.context.collection.objects.link(ao);bpy.ops.object.select_all(action='DESELECT');bpy.context.view_layer.objects.active=ao;ao.select_set(True);bpy.ops.object.mode_set(mode='EDIT')
for n,a_,b_,p in OS:
    q=ar.edit_bones.new(n);q.head=a_;q.tail=b_
    if p:q.parent=ar.edit_bones[p]
bpy.ops.object.mode_set(mode='OBJECT');G={n:ob.vertex_groups.new(name=n) for n,*_ in OS}
for j,w_ in enumerate(PO):
    for n,v in w_.items():G[n].add([j],float(v),'REPLACE')
ob.parent=ao;ob.modifiers.new('a','ARMATURE').object=ao;ob.select_set(True);bpy.ops.export_scene.gltf(filepath=f'{OUT}/montsechia.glb',use_selection=True,export_format='GLB',export_image_format='WEBP',export_image_quality=80,export_animations=False,export_yup=True,export_skins=True,export_vertex_color='MATERIAL')
print('FAIT montsechia',len(F)*2,'triangles',os.path.getsize(f'{OUT}/montsechia.glb')//1024,'Ko, os',len(OS),'paires de fruits',NF,'boîte',V.min(0).round(2),V.max(0).round(2))
