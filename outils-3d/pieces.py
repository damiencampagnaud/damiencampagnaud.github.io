# Animaux faits de pièces nettes (segments, nageoires, épines) : chaque pièce est un tube paramétré, aplati ou non, peint directement dans sa texture.
# Rien n'est sculpté en volume : les bords restent propres et le maillage régulier. Repère : x vers l'avant, y à gauche, z vers le haut.
# Appel : Blender -b -P <animal>.py -- <outils-3d> <sortie> <taille de texture, 2048 ; 1024 = brouillon>
from sculpte import *
from detail_commun import centres,mater
class Tube:
    # st : stations (x,y,z,demi-largeur,demi-épaisseur) ; large : sens de la largeur ; prof(u,th,C) : facteur de rayon ; ph : où passe la couture (-.25 dessous)
    def __init__(s,st,large=(0,1,0),prof=None,ex=2.,ph=-.25):
        s.D=cat(st,24).astype(np.float64);s.D[:,3:]=np.maximum(s.D[:,3:],0);d=np.linalg.norm(np.diff(s.D[:,:3],axis=0),axis=1)+np.abs(np.diff(s.D[:,3]))*.5;s.S=np.r_[0,np.cumsum(d)];s.L=s.S[-1];s.S/=s.L;s.T=np.gradient(s.D[:,:3],axis=0);s.large=np.array(large,float);s.prof,s.ex,s.ph=prof,ex,ph
        a,b=s.D[:,3],s.D[:,4];s.per=float((np.pi*np.sqrt(2*(a*a+b*b))).max())
    def axe(s,u):return np.stack([np.interp(u,s.S,s.D[:,k]) for k in range(5)],1),np.stack([np.interp(u,s.S,s.T[:,k]) for k in range(3)],1)
    def repere(s,u):
        q,t=s.axe(u);t/=np.linalg.norm(t,axis=1,keepdims=True)+1e-12;W=s.large-t*(t@s.large)[:,None];W/=np.linalg.norm(W,axis=1,keepdims=True)+1e-12;return q,t,W,np.cross(t,W)
    def __call__(s,u,v):
        q,t,W,N=s.repere(u);th=2*np.pi*(v+s.ph);c,z=np.cos(th),np.sin(th);e=2/s.ex;c,z=np.sign(c)*np.abs(c)**e,np.sign(z)*np.abs(z)**e;k=s.prof(u,th,q[:,:3]) if s.prof else 1.
        return q[:,:3]+W*(q[:,3]*k*c)[:,None]+N*(q[:,4]*k*z)[:,None]
    def normale(s,u,v,e=2e-3):
        u=np.clip(u,.004,.996);n=np.cross(s(u+e,v)-s(u-e,v),s(u,v+e)-s(u,v-e));n/=np.linalg.norm(n,axis=1,keepdims=True)+1e-15;return n*np.where(((s(u,v)-s.axe(u)[0][:,:3])*n).sum(1)<0,-1,1)[:,None]
class Nappe:                                                                 # surface libre : f(u,v) -> points ; L, per : longueurs approchées ; t : (u,v,direction du dehors) en un point sûr
    def __init__(s,f,L,per,t):s.f,s.L,s.per,s.sg=f,L,per,1;s.sg=1 if s.normale(np.array([t[0]]),np.array([t[1]]))[0]@np.array(t[2],float)>0 else -1
    def __call__(s,u,v):return s.f(np.asarray(u,float),np.asarray(v,float))
    def normale(s,u,v,e=2e-3):u=np.clip(u,2*e,1-2*e);n=np.cross(s(u+e,v)-s(u-e,v),s(u,v+e)-s(u,v-e));return s.sg*n/(np.linalg.norm(n,axis=1,keepdims=True)+1e-15)
class Animal:
    def __init__(s,nom):s.nom=nom;s.p=[];s.bones=[]
    def os(s,nom,a,b,par='',sym=False):
        for g,y in((('_G',1),('_D',-1)) if sym else (('',1),)):s.bones.append((nom+g,A(a[0],a[1]*y,a[2]),A(b[0],b[1]*y,b[2]),par+g if sym and any(x[0]==par+g for x in s.bones) else par))
    # nu : nombre de tranches ou liste des u ; os : nom, ou fonction (u,P) -> {os: poids} ; ile : partage la texture d'une autre pièce ; sym : aussi en miroir à droite
    def piece(s,f,nu,nv,os_,peau=None,sym=False,dens=1.,mat='peau',ile=None,ombre=None):          # ombre(u) : part gardée de l'ombre cuite (bouche fermée au repos, mais qui s'ouvre)
        s.p.append(dict(f=f,u=np.linspace(0,1,nu+1) if np.isscalar(nu) else np.array(nu,float),nv=nv,os=os_,peau=peau,sym=sym,dens=dens,mat=mat,ile=ile,ombre=ombre));return len(s.p)-1
def segs(n,pts=(.03,.4,.75,.97)):return np.r_[0,[(i+p)/n for i in range(n) for p in pts],1]
def atlas(L,T,pad=4):                                                        # range les rectangles par étagères, à la plus grande échelle qui tient
    def pose(k):
        R={};x=y=h=0
        for i,w,q in sorted(((i,max(6,int(a*k)),max(6,int(b*k))) for i,a,b in L),key=lambda r:-r[2]):
            if w+2*pad>T:return
            if x+w+2*pad>T:x=0;y+=h;h=0
            if y+q+2*pad>T:return
            R[i]=(x+pad,y+pad,w,q);x+=w+2*pad;h=max(h,q+2*pad)
        return R
    lo,hi=1.,1e5
    for _ in range(40):
        m=(lo+hi)/2
        if pose(m):lo=m
        else:hi=m
    return pose(lo),lo
def fabrique(s,out,T,rough=.5,ao=.9,tn=None,qual=80,ech=1.,bas=0.,pas=.12):         # bas : enfonce le modèle dans le sol ; ech : modèle construit sur une unité, exporté à cette taille ; pas : portée de l'ombre cuite ; une pièce « cache » ne sert que de texture aux autres
    t0=time.time();P=s.p;R,k=atlas([(i,p['f'].L*p['dens'],p['f'].per*p['dens']) for i,p in enumerate(P) if p['ile'] is None],T);C=np.zeros((T,T,3),np.float32);M=np.tile(np.float32([.5,.5,1]),(T,T,1));AL=None;pad=4
    for i,(x,y,w,h) in R.items():
        p=P[i];U,Vv=np.meshgrid((np.arange(-pad,w+pad)+.5)/w,(np.arange(-pad,h+pad)+.5)/h);u=np.clip(U.ravel(),0,1);v=Vv.ravel();X=p['f'](u,v);n=p['f'].normale(u,v);c,r,*al=p['peau'](u,v%1,X,n);c=np.clip(c,0,1).reshape(U.shape+(3,));r=np.asarray(r).reshape(U.shape);G=X.reshape(U.shape+(3,))
        du=np.linalg.norm(np.gradient(G,axis=1),axis=2)+2e-5;dv=np.linalg.norm(np.gradient(G,axis=0),axis=2)+2e-5;gu,gv=[np.clip(g,-1.6,1.6) for g in(np.gradient(r,axis=1)/np.maximum(du,.25/k),np.gradient(r,axis=0)/np.maximum(dv,.25/k))];m=np.stack([-gu,-gv,np.ones_like(gu)],2);m/=np.linalg.norm(m,axis=2,keepdims=True)
        sl=np.s_[y-pad:y+h+pad,x-pad:x+w+pad];C[sl]=c;M[sl]=m*.5+.5
        if al:                                                               # troisième valeur : opacité (membranes) ; seules les matières 'aile' et 'poil' s'en servent
            if AL is None:AL=np.ones((T,T),np.float32)
            AL[sl]=np.asarray(al[0]).reshape(U.shape)
    t1=time.time();V,N,UV,F,MA,W,DF=[],[],[],[],[],[],[];nv0=0
    for i,p in enumerate(P):
        if p.get('cache'):continue
        x,y,w,h=R[p['ile'] if p['ile'] is not None else i];us=p['u'];nv=p['nv'];U,Q=np.meshgrid(us,np.linspace(0,1,nv+1) if np.isscalar(nv) else np.array(nv,float),indexing='ij');u,v=U.ravel(),Q.ravel();X=p['f'](u,v);n=p['f'].normale(u,v);w_=(lambda u_,X,o=p.get('os2'),v=v:o(u_,v)) if p.get('os2') else p['os'] if callable(p['os']) else (lambda u,X,o=p['os']:{o:np.ones(len(u))});g=np.arange(len(u)).reshape(U.shape);q=np.stack([g[:-1,:-1],g[1:,:-1],g[1:,1:],g[:-1,1:]],-1).reshape(-1,4)
        fn=np.cross(X[q[:,1]]-X[q[:,0]],X[q[:,3]]-X[q[:,0]])+np.cross(X[q[:,3]]-X[q[:,2]],X[q[:,1]]-X[q[:,2]]);
        if (fn*n[q].mean(1)).sum()<0:q=q[:,::-1]
        de=X*0.
        if p.get('repos'):                                                   # deuxième forme de la pièce, une fois les os tournés comme dans s.G : déplacement à appliquer avant les os
            pw=w_(u,X);som=sum(pw.values());Mo=sum((z/som)[:,None,None]*s.G[b][0] for b,z in pw.items());To=sum((z/som)[:,None]*s.G[b][1] for b,z in pw.items());print('FAIT deuxième forme, plus petit déterminant',round(float(np.abs(np.linalg.det(Mo)).min()),3));de=np.linalg.solve(Mo,(p['repos'](u,v)-To)[...,None])[...,0]-X
        for g_ in((1,-1) if p['sym'] else (1,)):
            Y=X*[1,g_,1];V.append(Y);DF.append(de*[1,g_,1]);N.append(n*[1,g_,1]);UV.append(np.stack([(x+u*w)/T,(y+v*h)/T],1));F.append((q if g_>0 else q[:,::-1])+nv0);MA+=[p['mat']]*len(q);d=w_(u,X)
            W.append({(b[:-2]+'_D' if g_<0 and b.endswith('_G') else b):(nv0,z) for b,z in d.items()});nv0+=len(u)
    V,N,UV,F=[np.concatenate(z) for z in(V,N,UV,F)];V=V*ech-A(0,0,bas);me=bpy.data.meshes.new(s.nom);me.from_pydata(V.tolist(),[],F.tolist());uv=me.uv_layers.new(name='uv');li=np.zeros(len(me.loops),np.int32);me.loops.foreach_get('vertex_index',li);uv.data.foreach_set('uv',UV[li].astype(np.float32).ravel());me.polygons.foreach_set('use_smooth',np.ones(len(F),bool));me.normals_split_custom_set_from_vertices(N.tolist())
    [bpy.data.objects.remove(o) for o in list(bpy.data.objects)];o=bpy.data.objects.new(s.nom,me);bpy.context.collection.objects.link(o);DF=np.concatenate(DF)*ech;forme=bool(np.abs(DF).max()>0)
    if forme:o.shape_key_add(name='Basis');kr=o.shape_key_add(name='repos');kr.data.foreach_set('co',(V+DF).astype(np.float32).ravel());kr.value=0.
    mats=sorted(set(MA));ims={}
    def image(n,a,cs,op=None):I=bpy.data.images.new(n,a.shape[1],a.shape[0],alpha=op is not None);I.colorspace_settings.name=cs;I.pixels.foreach_set(np.concatenate([a,np.ones(a.shape[:2]+(1,),np.float32) if op is None else op[...,None]],2).astype(np.float32).ravel());I.pack();return I
    srgb=lambda c:np.where(c<=.0031308,c*12.92,1.055*np.maximum(c,1e-9)**(1/2.4)-.055)
    AO=bpy.data.images.new('ao',1024,1024);noeuds=[]
    for n in mats:
        m=mater(n,(1,1,1),{'peau':rough,'poil':.85,'membrane':.62,'bec':.46,'oeil':.13}.get(n,.35));me.materials.append(m);a=m.node_tree.nodes.new('ShaderNodeTexImage');a.image=AO;m.node_tree.nodes.active=a;noeuds.append((m,a))
    me.polygons.foreach_set('material_index',np.array([mats.index(a) for a in MA],np.int32));sc=bpy.context.scene;sc.render.engine='CYCLES';sc.cycles.device='CPU';sc.cycles.samples=24;sc.render.bake.margin=6;sc.world=sc.world or bpy.data.worlds.new('w');sc.world.light_settings.distance=pas*ech
    bpy.context.view_layer.objects.active=o;o.select_set(True);bpy.ops.object.bake(type='AO');z=np.zeros(1024*1024*4,np.float32);AO.pixels.foreach_get(z);z=z.reshape(1024,1024,4)[:,:,0];r=T//1024;z=np.repeat(np.repeat(z,r,0),r,1)
    for _ in range(2*(r>1)):z=(z+np.roll(z,1,0)+np.roll(z,1,1)+np.roll(z,(1,1),(0,1)))/4
    for i,(x,y,w,h) in R.items():
        if P[i]['ombre']:z[y-pad:y+h+pad,x-pad:x+w+pad]=1-(1-z[y-pad:y+h+pad,x-pad:x+w+pad])*np.asarray(P[i]['ombre'](np.clip((np.arange(-pad,w+pad)+.5)/w,0,1)))[None]
    ic=image(s.nom+'_c',srgb(C*(1-ao*(1-np.clip(z,0,1)))[...,None]),'sRGB',AL);q=1 if not tn or tn>=T else T//tn;im=image(s.nom+'_n',M[::q,::q] if q==1 else M.reshape(T//q,q,T//q,q,3).mean((1,3)),'Non-Color')
    for m,a in noeuds:
        nt=m.node_tree;b=nt.nodes['Principled BSDF'];a.image=ic;nt.links.new(a.outputs[0],b.inputs['Base Color']);AL is not None and m.name=='aile' and nt.links.new(a.outputs[1],b.inputs['Alpha'])
        if m.name=='membrane':nt.links.new(a.outputs[0],b.inputs['Emission Color']);b.inputs['Emission Strength'].default_value=.20      # peau fine : elle laisse passer un peu de lumière
        if AL is not None and m.name=='poil':z_=nt.nodes.new('ShaderNodeMath');z_.operation='GREATER_THAN';z_.inputs[1].default_value=.45;nt.links.new(a.outputs[1],z_.inputs[0]);nt.links.new(z_.outputs[0],b.inputs['Alpha'])      # poils découpés net, sans demi-transparence
        e=nt.nodes.new('ShaderNodeTexImage');e.image=im;w=nt.nodes.new('ShaderNodeNormalMap');nt.links.new(e.outputs[0],w.inputs[1]);nt.links.new(w.outputs[0],b.inputs['Normal'])
    ar=bpy.data.armatures.new('os');ob=bpy.data.objects.new('squelette',ar);bpy.context.collection.objects.link(ob);bpy.ops.object.select_all(action='DESELECT');bpy.context.view_layer.objects.active=ob;ob.select_set(True);bpy.ops.object.mode_set(mode='EDIT')
    for n,a,b,pa in s.bones:
        e=ar.edit_bones.new(n);e.head=a*ech-A(0,0,bas);e.tail=b*ech-A(0,0,bas)
        if pa:e.parent=ar.edit_bones[pa]
    bpy.ops.object.mode_set(mode='OBJECT');noms={b[0] for b in s.bones}
    for d in W:
        for b,(i0,z) in d.items():
            assert b in noms,b;vg=o.vertex_groups.get(b) or o.vertex_groups.new(name=b)
            for j in np.nonzero(z>.004)[0]:vg.add([int(i0+j)],float(z[j]),'REPLACE')
    o.parent=ob;o.modifiers.new('a','ARMATURE').object=ob;o.select_set(True);bpy.ops.export_scene.gltf(filepath=f'{out}/{s.nom}.glb',use_selection=True,export_format='GLB',export_image_format='WEBP',export_image_quality=qual,export_animations=False,export_yup=True,export_skins=True,export_morph=forme,export_morph_normal=False)
    e=np.ptp(V,axis=0);print('FAIT',s.nom,len(F),'quads',os.path.getsize(f'{out}/{s.nom}.glb')//1024,'Ko, longueur',round(e[0],3),'largeur',round(e[1],3),'densité',round(k),'textures',round(t1-t0),'s, total',round(time.time()-t0),'s')
def chaine(X,noms):                                                          # poids doux le long d'une suite d'os, d'après une coordonnée croissante
    def w(x):
        o={}
        for i,n in enumerate(noms):
            a=1. if i==0 else ss(X[i]-.5*(X[i]-X[i-1])*.5,X[i]+.25*(X[i+1]-X[i]),x);b=1. if i==len(noms)-1 else 1-ss(X[i+1]-.25*(X[i+1]-X[i]),X[i+1]+.25*((X[i+2] if i+2<len(X) else X[i+1])-X[i+1])+1e-6,x);o[n]=np.broadcast_to(np.minimum(a,b),x.shape).astype(float)
        t=sum(o.values())+1e-9;return {n:z/t for n,z in o.items()}
    return w
def mouchete(c,P,f,sombre,clair,k,dos=1.):                                   # petites taches serrées, sombres et claires
    d,t=centres(P*f,k,.95);c=mel(c,sombre,ss(.36,.22,d)*(t<.42)*.62*dos);return mel(c,clair,ss(.26,.14,d)*(t>.86)*.55*dos)
def facettes(teinte,reflet,f,fond=(.012,.008,.008)):                         # oeil à facettes, sans pupille dessinée
    def peau(u,v,X,n):
        d,_=centres(X*f,5,.85);b=ss(.62,.15,d);h=ss(-.4,.9,n[:,2]);c=mel(np.broadcast_to(A(*fond),(len(u),3)),teinte,(.25+.75*h)*(.35+.65*b));return mel(c,reflet,b*ss(.55,1.,h)*.55),b*.10/f
    return peau
def boule(c,d,r,al=1.):                                                      # ellipsoïde d'axe d
    c,d=A(*c),A(*d)/np.linalg.norm(d);return Tube([(*(c+d*r*al*k),r*math.sqrt(max(0,1-k*k)),r*math.sqrt(max(0,1-k*k))) for k in np.sin(np.linspace(-1,1,17)*math.pi/2)],large=(1,0,0) if abs(d[0])<.8 else (0,1,0))
