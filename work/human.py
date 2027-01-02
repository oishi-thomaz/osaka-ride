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
# 主人公：顔(HERO_HEAD) と 服(HERO_WEAR) の組み合わせ。骨格は全員共通なので頭だけ載せかえられる
HEADS={'white':('Male_Adult_16',(.80,.56,.47)),'brown':('Male_Adult_06',(.78,.54,.45)),'black':('Male_Adult_12',(.27,.145,.095))}
HEAD=os.environ.get('HERO_HEAD','white'); WEAR=os.environ.get('HERO_WEAR','back')
WEARS={'line':('Male_Adult_10',(.80,.80,.80),None),'allblack':('Male_Adult_10',(.075,.075,.08),.16),'teal':('Male_Adult_10',(.02,.62,.56),None),'back':('Male_Adult_10',(.86,.86,.86),None),'hoodie':('Male_Adult_20',None,.16)}
def sporty(im):
    "上下黒のスポーツウェアに染めかえる。手の色は顔に合わせる"
    line,shoe=WEARS[WEAR][1:]; tone=np.array(HEADS[HEAD][1]); h,w,_=im.shape; r,g,b=im[...,0],im[...,1],im[...,2]; mx,mn=im.max(-1),im.min(-1); sat=(mx-mn)/(mx+1e-4); yy,xx=np.mgrid[0:h,0:w]; u,v=xx/w,yy/h
    hand=(v>.80)&((u<.252)|(u>.748))&(r>g)&(g>b)&(sat>.14)&(mx>.30)&(g>r*.52); foot=(v>.80)&~hand&(((u>.20)&(u<.40))|((u>.60)&(u<.80))); wh=(mx>.42)&(sat<.22)&~foot&~hand
    lum=(r*.3+g*.55+b*.15); det=lum/(np.clip(__import__('cv2').GaussianBlur(lum.astype(np.float32),(0,0),w/40),.02,1)); out=(.030*np.clip(det,.3,2.4))[...,None]*np.array([1,1,1.06]); out=out**1.0
    out=np.clip(out/.030*.105,0,1) # 画像はガンマ済みの値なので黒はこのくらい
    if line is not None: out=np.where(wh[...,None],np.array(line)**(1/2.2)*np.clip(mx,.6,1)[...,None],out)
    if WEAR=='back': # 背中の反射ライン。袖の2本線は元絵がガタガタなので、中心線をなめらかにして引き直す
        for c0 in(.15,.85):
            z=(np.abs(u-c0)<.05)&(v>.43)&(v<.785); q=z&(r<g*1.35)&(mx>.2); cx=[float(u[y][q[y]].mean()) if q[y].sum()>8 else np.nan for y in range(int(.43*h),int(.785*h))]; cx=np.array(cx); ys=np.arange(len(cx)); ok=~np.isnan(cx); cx=np.interp(ys,ys[ok],cx[ok]); K=np.exp(-.5*(np.arange(-60,61)/22.)**2); cx=np.convolve(np.pad(cx,60,mode='edge'),K/K.sum(),'valid'); cc=cx[np.clip(yy-int(.43*h),0,len(cx)-1)]
            sl=(np.abs(u-c0)<.13)&(v>.43)&(v<.80)&~hand; d=np.abs(u-cc); k=np.clip((.0042-np.abs(d-.0095))*w/1.5+.5,0,1)*(v<.785); base=np.where(wh[...,None],.105,out); out=np.where(sl[...,None],base*(1-k[...,None])+.88*k[...,None],out)
        bl=(u>.325)&(u<.675)&(((v>.300)&(v<.322))|((v>.338)&(v<.346))|((v>.060)&(v<.068))); leg=((np.abs(u-.10)<.006)|(np.abs(u-.90)<.006))&(v<.40)&(v>.02); out=np.where(bl[...,None],.93,out)
    sk=im/np.array([.86,.66,.55])*(tone**(1/2.2) if HEAD!='black' else tone**(1/2.2)*1.0); out=np.where(hand[...,None],np.clip(sk,0,1),out)
    red=(r>g*1.9)&(sat>.45); foot=foot&~red
    fo=im if shoe is None else np.clip(lum[...,None]*np.array([1,1,1.])*shoe+.03,0,1); return np.where(foot[...,None],fo,out)
# まわりの人は日本人の顔にする。服は元のまま、頭だけ載せかえる
JP={'Business_Male_01':'Business_Male_02','Male_Adult_17':'Male_Adult_10','Male_Adult_02':'Male_Adult_09','Male_Adult_05':'Business_Male_02','Male_Adult_07':'Male_Adult_09','Business_Male_03':'Male_Adult_10',
    'Female_Adult_14':'Business_Female_03','Female_Adult_12':'Female_Adult_03','Female_Adult_05':'Female_Adult_03','Female_Adult_15':'Female_Adult_11','Business_Female_01':'Business_Female_03','Business_Female_02':'Female_Adult_11'}
SKIN={'Business_Female_01':((1.20,1.42,1.80),'top'),'Male_Adult_17':((1.14,1.18,1.20),'bottom')}
def skinfix(name):
    k,w=SKIN[name]
    def fn(im):
        h,wd,_=im.shape; yy,xx=np.mgrid[0:h,0:wd]; u,v=xx/wd,yy/h; r,g,b=im[...,0],im[...,1],im[...,2]; m=((v<.28) if w=='top' else (v>.80))&((u<.31)|(u>.69) if w=='top' else (u<.235)|(u>.765))&(r>g*1.08)&(g>b*1.05)&(r>.25); 
        if w=='top': m=((v<.28)&((u<.31)|(u>.69))&(r>.22)&(r>b*1.12)); l=im@np.array([.3,.55,.15]); q=l/max(.05,float(l[m].mean())); return np.where(m[...,None],np.clip(.35+.65*q,0,1.25)[...,None]*np.array([.90,.70,.58]),im)
        return np.where(m[...,None],im*np.array(k),im)
    return fn
def sleeve_n(im):
    "袖の白線まわりの凹凸をならす（アップでギザギザに見えるため）"
    import cv2
    h,w,_=im.shape; yy,xx=np.mgrid[0:h,0:w]; u,v=xx/w,yy/h; b=cv2.GaussianBlur(im.astype(np.float32),(0,0),w/90); k=np.clip((.045-np.minimum(np.abs(u-.15),np.abs(u-.85)))/.012,0,1)*((v>.43)&(v<.80)); return im*(1-k[...,None])+b*k[...,None]
def drop(o,keep):
    import bmesh
    k={i for i,m in enumerate(o.data.materials) if keep(m.name)}; bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.delete(bm,geom=[f for f in bm.faces if f.material_index not in k],context='FACES'); bm.to_mesh(o.data); bm.free()
def ang(a,b): return a.normalized().rotation_difference(b.normalized())
class Human:
    def __init__(s,name,hero=False,tint=None,head=None):
        if hero: name=WEARS[WEAR][0]; head=HEADS[HEAD][0]
        elif head is None: head=JP.get(name)
        d=find(name); before=set(bpy.data.objects); mb=set(bpy.data.materials)
        import contextlib,io
        bpy.ops.wm.fbx_import(filepath=f'{d}/Export/{name}.fbx')
        new=[o for o in bpy.data.objects if o not in before]
        s.arm=[o for o in new if o.type=='ARMATURE'][0]; s.mesh=[o for o in new if o.type=='MESH']
        for o in new:
            if o.type=='EMPTY': bpy.data.objects.remove(o)
        if head:
            b1=set(bpy.data.objects); d2=find(head); bpy.ops.wm.fbx_import(filepath=f'{d2}/Export/{head}.fbx'); n2=[o for o in bpy.data.objects if o not in b1]
            for o in s.mesh: drop(o,lambda n:'body' in n)
            for o in [o for o in n2 if o.type=='MESH']:
                drop(o,lambda n:'body' not in n); mw=o.matrix_world.copy(); o.parent=s.arm; o.matrix_world=mw
                for m in o.modifiers:
                    if m.type=='ARMATURE': m.object=s.arm
                s.mesh.append(o)
            for o in n2:
                if o.type!='MESH': bpy.data.objects.remove(o)
        s.arm.animation_data_clear()
        for pb in s.arm.pose.bones: pb.matrix_basis=Matrix.Identity(4)
        s.root=empty(name+'_root'); s.arm.parent=s.root; s.arm.rotation_mode='XYZ'
        s.arm.matrix_world=Matrix.Rotation(math.pi/2,4,'Z')@s.arm.matrix_world  # +X を向く
        for m in set(bpy.data.materials)-mb:
            nt=m.node_tree; b=[n for n in nt.nodes if n.type=='BSDF_PRINCIPLED'][0]
            for n in list(nt.nodes):
                if n.type=='TEX_IMAGE' and n.image:
                    f=os.path.basename(n.image.filepath); dd=d if glob.glob(f'{d}/Textures/{f[:-4]}*') or not head else d2; p=f'{dd}/Textures/{f[:-4]}'+('.png' if 'opacity' in f else '.jpg')
                    if hero and dd==d and f.endswith('body_color.tga'): p=recolor(p,f'{TEXC}/hero_{HEAD}_{WEAR}.png',sporty)
                    if hero and dd==d and f.endswith('body_normal.tga') and WEAR=='back': p=recolor(p,f'{TEXC}/hero_normal.png',sleeve_n)
                    if not hero and dd==d and name in SKIN and f.endswith('body_color.tga'): p=recolor(p,f'{TEXC}/jp_{name}.png',skinfix(name))
                    if not hero and head=='Male_Adult_10' and dd!=d and f.endswith('head_color.tga'): p=recolor(p,f'{TEXC}/jp_head10.png',lambda im:im*np.array([1.0,1.05,1.22]))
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
