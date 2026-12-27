from lib import *
import numpy as np
TEXC=ROOT+'/work/tex'; os.makedirs(TEXC,exist_ok=True)
def find(n): return glob.glob(f'{RB}/Avatars/*/{n}')[0]
def recolor(src,dst,fn):
    if not os.path.exists(dst):
        from PIL import Image
        im=np.asarray(Image.open(src).convert('RGB')).astype(np.float32)/255; Image.fromarray((np.clip(fn(im),0,1)*255).astype('uint8')).save(dst)
    return dst
def hero_jacket(im):
    r,g,b=im[...,0],im[...,1],im[...,2]; mx=im.max(-1); mn=im.min(-1); sat=(mx-mn)/(mx+1e-4)
    m=np.clip((sat-.55)/.15,0,1)*np.clip((r-g)*8,0,1)*(np.abs(g-b)<.12)
    v=(r/.55)[...,None]; tgt=np.array([.86,.55,.13])*v
    return im*(1-m[...,None])+tgt*m[...,None]
def ang(a,b): return a.normalized().rotation_difference(b.normalized())
class Human:
    def __init__(s,name,hero=False,tint=None):
        d=find(name); before=set(bpy.data.objects); mb=set(bpy.data.materials)
        import contextlib,io
        bpy.ops.wm.fbx_import(filepath=f'{d}/Export/{name}.fbx')
        new=[o for o in bpy.data.objects if o not in before]
        s.arm=[o for o in new if o.type=='ARMATURE'][0]; s.mesh=[o for o in new if o.type=='MESH']
        for o in new:
            if o.type=='EMPTY': bpy.data.objects.remove(o)
        s.arm.animation_data_clear()
        for pb in s.arm.pose.bones: pb.matrix_basis=Matrix.Identity(4)
        s.root=empty(name+'_root'); s.arm.parent=s.root; s.arm.rotation_mode='XYZ'
        s.arm.matrix_world=Matrix.Rotation(math.pi/2,4,'Z')@s.arm.matrix_world  # +X を向く
        for m in set(bpy.data.materials)-mb:
            nt=m.node_tree; b=[n for n in nt.nodes if n.type=='BSDF_PRINCIPLED'][0]
            for n in list(nt.nodes):
                if n.type=='TEX_IMAGE' and n.image:
                    f=os.path.basename(n.image.filepath); p=f'{d}/Textures/{f[:-4]}'+('.png' if 'opacity' in f else '.jpg')
                    if hero and f.endswith('body_color.tga'): p=recolor(p,TEXC+'/hero_body.png',hero_jacket)
                    if '_specular' in f: nt.nodes.remove(n); continue
                    n.image=bpy.data.images.load(p,check_existing=True)
                    if 'normal' in f: n.image.colorspace_settings.name='Non-Color'
            b.inputs['Roughness'].default_value=.62 if 'body' in m.name else .55
            b.inputs['Specular IOR Level'].default_value=.35
            if 'head' in m.name: b.inputs['Subsurface Weight'].default_value=.08; b.inputs['Subsurface Radius'].default_value=(.01,.004,.002)
        bpy.context.view_layer.update()
        s.W0={pb.name.replace('Bip01 ',''):(s.arm.matrix_world@pb.matrix).copy() for pb in s.arm.pose.bones}
        for o in s.mesh: o.data.shade_smooth()
    def pb(s,n): return s.arm.pose.bones['Bip01 '+n]
    def up(s): bpy.context.view_layer.update()
    def W(s,n): return s.arm.matrix_world@s.pb(n).matrix
    def h(s,n): return s.W(n).translation
    def setW(s,n,M): s.pb(n).matrix=s.arm.matrix_world.inverted()@M; s.up()
    def rot(s,n,q):
        M=s.W(n); t=M.translation.copy(); s.setW(n,Matrix.Translation(t)@q.to_matrix().to_4x4()@Matrix.Translation(-t)@M)
    def reset(s):
        for p in s.arm.pose.bones: p.matrix_basis=Matrix.Identity(4)
        s.up()
    def ax(s,a): return (s.root.matrix_world.to_3x3()@V(a)).normalized()
    def lean(s,n,deg,axis=(0,1,0)): s.rot(n,Quaternion(s.ax(axis),math.radians(deg)))
    def ik(s,a,b,c,target,pole):
        "a-b-c の2骨IK。pole は膝・肘を向ける方向"
        A=s.h(a);L1=(s.h(b)-A).length;L2=(s.h(c)-s.h(b)).length
        T=V(target); d=T-A; D=min(d.length,(L1+L2)*.998); u=d.normalized(); T=A+u*D
        x=(L1*L1-L2*L2+D*D)/(2*D); hh=math.sqrt(max(0,L1*L1-x*x)); p=V(pole); p=(p-u*p.dot(u)).normalized(); K=A+u*x+p*hh
        s.rot(a,ang(s.h(b)-A,K-A)); s.rot(b,ang(s.h(c)-s.h(b),T-s.h(b)))
    def orient(s,n,q=Quaternion()):
        "静止姿勢の向き×qにそろえる（位置はそのまま）"
        R=s.root.matrix_world.to_quaternion()@q@s.W0[n].to_quaternion(); M=s.W(n); s.setW(n,Matrix.LocRotScale(M.translation,R,M.to_scale()))
    def hand(s,sd,fwd,idx,curl=62,thumb=35):
        H=s.W0[f'{sd} Hand'].translation; f=(s.W0[f'{sd} Finger2'].translation-H).normalized(); i=(s.W0[f'{sd} Finger1'].translation-s.W0[f'{sd} Finger4'].translation); i=(i-f*i.dot(f)).normalized()
        fr=lambda f,i:Matrix((f,i,f.cross(i))).transposed()
        f2=V(fwd).normalized(); i2=V(idx); i2=(i2-f2*i2.dot(f2)).normalized()
        R=fr(f2,i2)@fr(f,i).inverted(); M=s.W(f'{sd} Hand'); q=R.to_quaternion()@s.W0[f'{sd} Hand'].to_quaternion(); s.setW(f'{sd} Hand',Matrix.LocRotScale(M.translation,q,M.to_scale()))
        sg=1 if sd=='L' else -1
        for k,c in ((1,.9),(2,1),(3,1),(4,1)):
            for j,w in (('',.8),('1',1.15),('2',.8)): s.rot(f'{sd} Finger{k}{j}',Quaternion(i2*sg,math.radians(-curl*c*w)))
        s.rot(f'{sd} Finger0',Quaternion(f2*sg,math.radians(thumb*.4))); 
    def pose_from(s,anim,frame):
        "Rocketboxの動きデータから1コマ分の姿勢を写す"
        key=anim
        if key not in _A:
            before=set(bpy.data.objects); p=glob.glob(f'{RB}/Animations/*/{anim}.max.fbx')[0]; bpy.ops.wm.fbx_import(filepath=p)
            new=[o for o in bpy.data.objects if o not in before]; a=[o for o in new if o.type=='ARMATURE'][0]
            for o in new:
                if o is not a: bpy.data.objects.remove(o)
            a.hide_render=True; _A[key]=a
        a=_A[key]; _r=a.animation_data.action.frame_range; _L=max(1,_r[1]-_r[0]); frame=_r[0]+(frame%_L); bpy.context.scene.frame_set(int(frame),subframe=frame-int(frame)); s.up()
        done={}
        for p in s.arm.pose.bones: # 親から順に、骨の向きだけを写す
            rl=p.bone.matrix_local; par=p.parent
            base=(done[par.name]@par.bone.matrix_local.inverted()@rl) if par else rl
            src=a.pose.bones.get(p.name)
            if src is None: done[p.name]=base; p.matrix_basis=Matrix.Identity(4); continue
            D=Matrix.LocRotScale(base.translation if par else src.matrix.translation,src.matrix.to_quaternion(),V((1,1,1)))
            p.matrix_basis=base.inverted()@D; done[p.name]=D
        q=s.arm.pose.bones['Bip01 Pelvis']; s.up()
        # 水平移動は消す
        M=s.W('Pelvis'); r=s.root.matrix_world.translation; M.translation.x=r.x; M.translation.y=r.y; s.setW('Pelvis',M)
_A={}
def ride(H,B,crank=0.,lean=16,sway=0,head=6,look=0):
    "自転車Bに乗せる。Bのrootの位置・向き・傾きに追従"
    H.reset(); b=B['root']; B['crank'].rotation_euler.y=crank
    for p in B['peds']: p.rotation_euler.y=-crank
    H.up(); W=b.matrix_world; H.root.matrix_world=W; H.up()
    from bike import P3,P,CR
    ax=lambda v:(W.to_3x3()@V(v)).normalized()
    M=H.W('Pelvis'); M.translation=W@V((-.215,0,.865)); H.setW('Pelvis',M)
    H.lean('Pelvis',lean*.55); H.lean('Spine1',lean*.45); H.lean('Spine2',lean*.5); H.lean('Neck',-lean*.5); H.lean('Head',-lean*.55+head)
    if look: H.lean('Head',look,(0,0,1))
    M=H.W('Pelvis')
    for sd,p,sg in(('L',B['peds'][0],1),('R',B['peds'][1],-1)):
        c=p.matrix_world.translation; a=c+W.to_3x3()@V((-.105,-sg*.03,.112)); H.ik(f'{sd} Thigh',f'{sd} Calf',f'{sd} Foot',a,ax((1,sg*.22,.25)))
        zr=(W.inverted()@c).z-CR[2]; H.orient(f'{sd} Foot',Quaternion((0,1,0),math.radians(4+zr*60)))
        g=B['steer'].matrix_world@(V(P3(451,150,sg*.225))-V(P3(372,690)))
        f=ax((.80,-sg*.10,-.50)); H.lean(f'{sd} Clavicle',0)
        w=g-f*.088+ax((0,0,1))*.026; H.ik(f'{sd} UpperArm',f'{sd} Forearm',f'{sd} Hand',w,ax((-.35,sg*.75,-.55))); H.hand(sd,f,ax((0,-sg,0)))
