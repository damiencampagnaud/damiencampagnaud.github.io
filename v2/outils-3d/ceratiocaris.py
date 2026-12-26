# Ceratiocaris winneshiekensis : un individu (bouclier = 1 cm), puis un groupe de neuf, boucliers de 2,5 mm à 1 cm. Formes et proportions d'après Briggs et al. 2015 (Journal of Paleontology 89, fig. 1 et description) :
# valves lisses en forme de citron, charnière bombée, corne à l'avant, pointe à l'arrière, hauteur maximale en avant du milieu, arête le long du ventre ; 7 anneaux d'abdomen, le dernier deux fois plus long ; queue (telson) plus longue que quatre anneaux,
# avec une rainure, encadrée de deux pointes trois fois plus courtes ; environ neuf paires de pattes sous le bouclier, des pattes nageuses doubles sous les six premiers anneaux, de plus en plus petites.
# Supposés : couleurs, forme exacte des pattes, oeil (une seule tache ronde, sur un fossile). Antennes non dessinées : aucune n'est conservée.
import sys,os
OUTILS,OUT,TX=sys.argv[-3],sys.argv[-2],int(sys.argv[-1]);sys.path[:0]=[os.path.dirname(os.path.abspath(__file__)),OUTILS]
from pieces import *
a=Animal('ceratiocaris')
AMBRE,MIEL,BRUN,NUIT,PALE,CHAIR=A(.315,.135,.040),A(.50,.285,.100),A(.105,.040,.018),A(.022,.011,.009),A(.66,.52,.32),A(.50,.30,.15)
B=cat([(1.,.048,.040,.004),(.965,.060,.020,.016),(.92,.074,-.018,.036),(.85,.089,-.078,.068),(.75,.101,-.142,.098),(.64,.109,-.182,.114),(.52,.112,-.196,.117),(.39,.109,-.180,.108),(.27,.100,-.136,.088),(.16,.087,-.076,.060),(.08,.074,-.022,.034),(.03,.064,.022,.014),(-.035,.052,.046,.003)],16).astype(float);_u=np.linspace(0,1,len(B));VO=.70
def coque(u,v):                                                              # dehors : de la lèvre gauche à la droite par la charnière ; dedans : retour
    x,t,b,w=[np.interp(u,_u,B[:,i]) for i in range(4)];de=v>VO;q=np.where(de,1-2*(v-VO)/(1-VO),2*v/VO-1);s=np.abs(q);sg=np.where(q<0,1,-1);i=np.where(de,np.minimum(.010,.45*w)*ss(0,.10,1-s),0)
    y=np.where(s<.46,np.sqrt(np.clip(1-(1-s/.46)**2,0,1))**1.15,1-.52*(np.clip(s-.46,0,1)/.54)**2.1);return np.stack([x,sg*np.maximum(w*y-i,0),t-(t-b)*s-np.where(de,.010*ss(.35,0,s),0)],1)
def p_coque(u,v,P,n):
    x,z=P[:,0],P[:,2];t,b=np.interp(u,_u,B[:,1]),np.interp(u,_u,B[:,2]);de=v>VO;q=np.where(de,1-2*(v-VO)/(1-VO),2*v/VO-1);s=np.abs(q);H=t-b;rb=(1-s)*H;N1,N2,N3=fbm(P*7,4,2),fbm(P*24,3,4),fbm(P*80,2,5)
    c=mel(np.broadcast_to(AMBRE,(len(u),3)),MIEL,ss(.25,.95,s+.5*(N1-.5)));c=mel(c,BRUN,ss(.42,.02,s+.35*(N1-.5))*.80);c=mel(c,BRUN,ss(.50,.66,N1)*.55);se=np.sin(x*2*np.pi/.23+1.3+3*(N1-.5));c=mel(c,BRUN,ss(.1,.9,se)*ss(.75,.10,s)*.60);d,tt=centres(P*46,5,.9);c=mel(c,BRUN*.7,ss(.34,.18,d)*(tt<.30)*.55);c=mel(c,PALE,ss(.30,.12,d)*(tt>.90)*.45)
    c=mel(c,NUIT,ss(.70,.98,x)*.45);p2=.050*np.clip(H/.30,0,1)+.004;r1=np.exp(-((rb-.007)/.0052)**2);r2=np.exp(-((rb-p2)/.0050)**2)*ss(.05,.12,H);si=np.exp(-((rb-p2*.62)/.0060)**2)*ss(.05,.12,H);c=mel(c,PALE,np.maximum(r1*.55,r2*.50));c=mel(c,BRUN,si*.55)
    ch=np.exp(-(P[:,1]/.0042)**2)*(s<.3);c=mel(c,NUIT,ch*.6);cr=np.exp(-((np.abs(P[:,1])-.010)/.005)**2)*(s<.3);c=mel(c,MIEL,cr*.30);pc,_=centres(P*150,8,.85);po=ss(.62,.45,pc)
    c=np.where(de[:,None],mel(np.broadcast_to(CHAIR*.75,c.shape),BRUN,ss(.9,.3,s)*.8),c);return c*(.76+.48*N2)[:,None],np.where(de,0,.0050*r1+.0055*r2-.0035*si-.0040*ch+.0020*cr+.00016*po)
a.os('corps',(.05,0,.02),(.95,0,.05));a.os('pattes1',(.70,0,-.07),(.69,0,-.22),'corps');a.os('pattes2',(.50,0,-.07),(.49,0,-.24),'corps');a.os('pattes3',(.30,0,-.07),(.29,0,-.20),'corps')
a.piece(Nappe(coque,1.05,.78,(.5,.2,(0,1,0))),np.r_[0,.02,.05,.09,np.linspace(.14,.86,15),.91,.95,.98,1],np.r_[np.linspace(0,.70,23),.715,.76,.81,.85,.89,.94,.985,1],'corps',p_coque,dens=1.25)
def chair(P,k):N1,N2=fbm(P*15,4,k),fbm(P*70,3,k+1);c=mel(np.broadcast_to(AMBRE,(len(P),3)),BRUN,ss(.42,.66,N1)*.75);return mel(c,PALE,ss(.60,.75,fbm(P*32,3,k+3))*.35),N1,N2
# ---- thorax : huit anneaux courts, cachés sous le bouclier
def p_tho(u,v,P,n):c,N1,N2=chair(P,3);q=np.abs((P[:,0]/.066)%1-.5)*2;c=mel(c,PALE,.45+0*u);j=ss(.80,.98,q);return mel(c,NUIT,j*.5)*(.7+.6*N2)[:,None],-.005*j
a.piece(Tube([(.945,0,.010,.0,.0),(.93,0,.004,.022,.024),(.86,0,-.012,.048,.055),(.70,0,-.020,.076,.080),(.50,0,-.024,.080,.080),(.32,0,-.026,.070,.070),(.21,0,-.030,.055,.058),(.15,0,-.034,.03,.03),(.14,0,-.034,0,0)]),18,14,'corps',p_tho,dens=.55)
# ---- abdomen : axe qui descend doucement
AN=[4,7,10,14,18,22,26];LO=[.066]*6+[.128];pts=[A(.215,0,-.030)]
for d,l in zip(AN,LO):t=math.radians(d);pts.append(pts[-1]+l*A(-math.cos(t),0,-math.sin(t)))
RW=np.linspace(.058,.036,8);RH=np.linspace(.064,.039,8);wa=chaine([-.80,pts[7][0],pts[3][0],.17,.6],['telson','abd2','abd1','corps'])
def anneau_(i):
    p,q=pts[i],pts[i+1];d=(q-p)/np.linalg.norm(q-p);L=LO[i];w0,w1,h0,h1=RW[i],RW[i+1],RH[i],RH[i+1];S=[(-.016,0,0),(-.0155,.6,.6),(-.012,.86,.86),(.004,.93,.93),(L*.35,.99,.99),(L*.72,1.02,1.02),(L*.96,1.07,1.08),(L*1.02,1.04,1.05),(L*1.0,.9,.9),(L*.97,0,0)]
    f=lambda s:np.clip(s/L,0,1);st=[(*(p+d*s),(w0+(w1-w0)*f(s))*a_,(h0+(h1-h0)*f(s))*b_) for s,a_,b_ in S]
    def peau(u,v,P,n):
        s=((P-p)@d)/L;c,N1,N2=chair(P,20+i);dn=np.einsum('ij,j->i',n,A(-d[2]*-1,0,0)*0+A(0,0,1));c=mel(c,PALE,ss(.1,-.8,dn)*.55);c=mel(c,BRUN,ss(.3,1.,dn)*.45);c=mel(c,NUIT,ss(.20,.0,s)*.65);c=mel(c,MIEL,ss(.74,.92,s)*.75);c=mel(c,NUIT,ss(.965,1.0,s)*.70);g=np.exp(-((P[:,2]-(p+(P[:,0:1]-p[0])*d/d[0])[:,2]+.022)/.008)**2)*(np.abs(dn)<.8);c=mel(c,BRUN*.6,g*.45);return c*(.74+.52*N2)[:,None],.0030*ss(.70,.80,s)*ss(1.0,.95,s)-.0030*ss(.16,.08,s)+.0016*(N2-.5)
    a.piece(Tube(st),np.r_[0,.10,.20,.27,.42,.58,.74,.80,.86,1],14,lambda u,P:wa(P[:,0]),peau,dens=.95)
for i in range(7):anneau_(i)
E7=pts[7];d7=(pts[7]-pts[6])/np.linalg.norm(pts[7]-pts[6])
a.os('abd1',tuple(pts[0]+A(-.04,0,0)),tuple(pts[3]),'corps');a.os('abd2',tuple(pts[3]),tuple(E7),'abd1');a.os('telson',tuple(E7),tuple(E7+A(-.26,0,-.10)),'abd2');a.os('nage1',tuple(pts[1]-A(0,0,.05)),tuple(pts[1]-A(.05,0,.15)),'abd1');a.os('nage2',tuple(pts[4]-A(0,0,.04)),tuple(pts[4]-A(.05,0,.12)),'abd2')
def lame(ax,l,pk):
    def peau(u,v,P,n):c,N1,N2=chair(P,pk);w=np.cos(2*np.pi*(v-.25));si=np.exp(-(w/.16)**2);ar=np.exp(-((np.abs(w)-.40)/.16)**2);c=mel(c,BRUN,ss(.35,1,u)*.7);c=mel(c,NUIT,si*.55);c=mel(c,MIEL,ar*.5);so=ss(.6,.95,np.abs(w))*ss(.0,.06,u)*ss(.45,.3,u)*ss(.2,.6,np.sin(u*150));return mel(c,PALE,so*.5)*(.76+.48*N2)[:,None],.0028*ar-.0036*si
    return peau
def pt(s,y,h):t=math.radians(26-11*s/.27);return E7+A(-math.cos(t)*s,y,-math.sin(t)*s+h)
a.piece(Tube([(*pt(-.012,0,0),.0,.0),(*pt(-.008,0,0),.026,.026),(*pt(.02,0,0),.029,.026),(*pt(.07,0,0),.022,.019),(*pt(.14,0,0),.0145,.013),(*pt(.21,0,0),.008,.0075),(*pt(.262,0,0),.0032,.003),(*pt(.275,0,0),0,0)]),12,10,'telson',lame(0,.27,40),dens=1.1)
a.piece(Tube([(*pt(.0,.014,-.004),.0,.0),(*pt(.006,.018,-.004),.0125,.010),(*pt(.03,.030,-.005),.0120,.0085),(*pt(.062,.044,-.006),.0075,.0055),(*pt(.092,.054,-.007),.0020,.0018),(*pt(.097,.056,-.007),0,0)]),7,8,'telson',lame(0,.09,41),sym=True,dens=1.1)
# ---- pattes
def p_pat(u,v,P,n):c,N1,N2=chair(P,50);c=mel(c,PALE,.35+.35*u);j=ss(.80,.97,np.abs((u*5)%1-.5)*2)*ss(.62,.5,u);c=mel(c,NUIT,ss(.2,.8,np.sin(v*2*np.pi*9))*ss(.55,.8,u)*.6);return mel(c,BRUN,j*.6)*(.75+.5*N2)[:,None],-.0015*j
def patte(x,z0,y,L,w,os_,av,ec,k):                                           # patte double : rame large et rame fine
    r=[]
    for e,(l,ww,dx,dy) in enumerate(((1.,1.,0,0),(.78,.62,-.35,.5))):
        st=[(x,y,z0,w*.55*ww,w*.42*ww),(x-av*.10*L+dx*w,y+dy*w,z0-.28*l*L,w*ww,w*.36*ww),(x-av*.36*L+dx*w*1.3,y+dy*w+ec*.5,z0-.62*l*L,w*.85*ww,w*.26*ww),(x-av*.72*L+dx*w*1.6,y+dy*w+ec,z0-.92*l*L,w*.66*ww,w*.16*ww),(x-av*.86*L+dx*w*1.7,y+dy*w+ec,z0-1.*l*L,0,0)]
        r.append(a.piece(Tube(st,large=(1,0,0)),[0,.10,.42,.80,1],4,os_,p_pat,sym=True,dens=.55,ile=PAT[0] if PAT else None));PAT.append(r[-1]) if not PAT else None
PAT=[]
for i in range(9):x=.845-.074*i;zb=float(np.interp(-x,-B[:,0],B[:,2]));L=(-.055)-(zb-.062+.012*abs(i-4)/4);patte(x,-.055,.036,L,.0190,f'pattes{1+i//3}',.35,.004,i)
for i in range(6):p=(pts[i]*.45+pts[i+1]*.55);patte(float(p[0]),float(p[2]-RH[i]*.80),RW[i]*.50,.150-.016*i,.0165-.0014*i,'nage1' if i<3 else 'nage2',.75,.012,i)
# ---- oeil : petite tache ronde au bord avant du bouclier
a.piece(Tube([(.905,.004,.004,.011,.011),(.915,.016,-.001,.010,.010),(.922,.027,-.004,.0095,.0095),(.925,.031,-.005,0,0)],large=(0,0,1)),4,8,'corps',p_pat,sym=True,dens=.6);a.piece(boule((.925,.0325,-.0055),(.35,.90,-.10),.0140,.95),7,10,'corps',facettes(A(.050,.024,.014),A(.16,.09,.045),330),sym=True,dens=1.6,mat='oeil')
fabrique(a,OUT,TX,rough=.36,tn=1024 if TX>1024 else None)
# ---- le groupe : (x, y, z, cap, taille du bouclier en cm), comme l'ancien modèle
from mathutils import Matrix
o=bpy.data.objects['ceratiocaris'];ar=bpy.data.objects['squelette'];os.replace(f'{OUT}/ceratiocaris.glb',f'{OUT}/ceratiocaris-seul.glb');L=[]
for i,(x,y,z,c,e) in enumerate(((.3,-.9,.1,.1,1.),(-1.9,-.3,.75,-.25,.8),(1.7,.5,.85,.2,.7),(-.4,.9,1.25,-.1,.55),(2.1,-.8,-.05,.35,.45),(-1.7,-1.1,-.3,-.05,.5),(-2.6,.8,.1,.3,.35),(.9,1.1,-.1,-.3,.6),(-.1,-.2,.75,.25,.25))):
    b=ar.copy();b.data=ar.data.copy();m=o.copy();m.data=o.data.copy();[bpy.context.collection.objects.link(q) for q in(b,m)];m.parent=None;m.modifiers.clear();T_=Matrix.Translation((x,y,z))@Matrix.Rotation(c,4,'Z')@Matrix.Rotation(.12*math.sin(i*2.3),4,'Y')@Matrix.Scale(e,4);b.data.transform(T_);m.data.transform(T_)
    for h in b.data.bones:h.name=f'{h.name}_{i}'
    for h in m.vertex_groups:h.name=f'{h.name}_{i}' if not h.name.endswith(f'_{i}') else h.name
    L.append((b,m))
for h in(o,ar):bpy.data.objects.remove(h)
def joint(k):bpy.ops.object.select_all(action='DESELECT');[q[k].select_set(True) for q in L];bpy.context.view_layer.objects.active=L[0][k];bpy.ops.object.join();return L[0][k]
ar=joint(0);o=joint(1);o.parent=ar;o.modifiers.new('a','ARMATURE').object=ar;o.name='ceratiocaris';bpy.ops.object.select_all(action='DESELECT');o.select_set(True);ar.select_set(True)
bpy.ops.export_scene.gltf(filepath=f'{OUT}/ceratiocaris.glb',use_selection=True,export_format='GLB',export_image_format='WEBP',export_image_quality=80,export_animations=False,export_yup=True,export_skins=True);print('FAIT groupe',len(o.data.polygons),'quads',os.path.getsize(f'{OUT}/ceratiocaris.glb')//1024,'Ko',len(ar.data.bones),'os')
