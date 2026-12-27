from city import *
import bike,human
def hero_ride(loc,rot,crank=.5,tilt=0,pitch=0,steer=0,phone=False,**k):
    B=bike.build(phone=phone); B['root'].rotation_mode='ZYX'; B['root'].location=loc; B['root'].rotation_euler=(tilt,-pitch,rot); B['steer'].rotation_euler.z=steer; B['stand'].rotation_euler.y=1.45
    H=human.Human('Male_Adult_10',hero=True); bpy.context.view_layer.update(); human.ride(H,B,crank=crank,**k)
    # ヘッドライトの照り
    l=bpy.data.lights.new('hl','SPOT'); l.energy=130; l.color=(1,.97,.9); l.spot_size=.9; l.spot_blend=.9; l.shadow_soft_size=.03; o=link(bpy.data.objects.new('hl',l),B['steer']); o.location=V(bike.P3(340,222))-V(bike.P3(372,690)); o.rotation_euler=V((1,0,-.28)).to_track_quat('-Z','Y').to_euler(); o.visible_glossy=False
    HERO.update(B=B,H=H,loc=V(loc),rot=rot,crank=crank,tilt=tilt,pitch=pitch,steer=steer,k=k,l=o)
    return B,H
HERO={}
def fill(H,cam,p=60,col=(.75,.82,1)):
    "主役だけ少し持ち上げる補助光"
    c=H.root.matrix_world.translation; d=(V(cam)-c); d.z=0; d.normalize(); n=V((-d.y,d.x,0)); area(c+d*3.2+n*2+V((0,0,3.4)),c+V((0,0,1.1)),2.2,p,col)
def parked(loc,rot,n=4,gap=.62,skip=()):
    B0=bike.build('pk'); B0['root'].location=(0,0,0); objs=[]
    def rec(o): objs.append(o); [rec(c) for c in o.children]
    B0['root'].rotation_euler=(0,0,0); B0['steer'].rotation_euler.z=.25; B0['crank'].rotation_euler.y=.9; rec(B0['root']); col=bpy.data.collections.new('pkc')
    for o in objs:
        for c in list(o.users_collection): c.objects.unlink(o)
        col.objects.link(o)
    R=[]
    for i in range(n):
        if i in skip: continue
        e=empty('pi',V(loc)+V((-math.sin(rot),math.cos(rot),0))*gap*i); e.instance_type='COLLECTION'; e.instance_collection=col; e.rotation_euler=(-.05,0,rot+random.Random(i).uniform(-.05,.05)); R.append(e)
    return R
TAPE=(.0,.55,.46)
def bikeicon(loc,s,m,rot=0,flat=True,parent=None):
    r=empty('ic',loc,parent); r.rotation_euler=(0,0,rot) if flat else (math.pi/2,0,rot); r.scale=(s,)*3
    for x in(-.55,.55): tube('w',[(x+.36*math.cos(a),.36*math.sin(a)-.2,0) for a in[2*math.pi*i/40 for i in range(40)]],.055,m,r,False,cyc=True)
    for p in([(-.55,-.2,0),(-.2,.33,0),(.38,.33,0),(-.02,-.2,0),(-.55,-.2,0)],[(-.02,-.2,0),(-.25,.5,0)],[(-.4,.5,0),(-.12,.5,0)],[(.55,-.2,0),(.33,.6,0),(.52,.62,0)]): tube('f',p,.055,m,r,False)
    return r
def port(x0,x1,y0,y1,z,signloc=None,signrot=0):
    t=mat('tape',TAPE,.45,emit=TAPE,es=.12); w=.06; rects('tape',[((x0+x1)/2,y0,x1-x0,w,0),((x0+x1)/2,y1,x1-x0,w,0),(x0,(y0+y1)/2,w,y1-y0,0),(x1,(y0+y1)/2,w,y1-y0,0)],z,t)
    if signloc:
        r=empty('ps',signloc); r.rotation_euler.z=signrot; k=mat('psk',(.02,.02,.022),.4); tl=mat('pst',TEAL2,.4,emit=TEAL2,es=.35); wh=mat('psw',(.9,.9,.9),.4,emit=(1,1,1),es=.55)
        for s in(-1,1): box('b',(0,s*.18,.72),(.62,.03,1.46),k,r,.01,(s*.12,0,0))
        q=empty('qq',(0,-.2,.72),r); q.rotation_euler.x=-.12; box('c',(0,-.0,0),(.54,.02,1.3),tl,q,.01); box('w',(0,-.015,.2),(.46,.012,.78),wh,q,.02); bikeicon((0,-.03,.38),.15,mat('psi',TEAL2,.4),flat=False,parent=q); dk=mat('psd',(.05,.05,.06),.5)
        text('シェアサイクル',.052,(0,-.03,.17),dk,parent=q,depth=.001); text('ポート',.085,(0,-.03,.07),dk,parent=q,depth=.001)
        for i in range(3): box('l',(0,-.03,-.05-i*.045),(.34-.06*(i==2),.004,.012),dk,q)
        text('返却は枠の中へ',.05,(0,-.02,-.32),wh,parent=q,depth=.001); text('写真を撮って完了',.05,(0,-.02,-.4),wh,parent=q,depth=.001)
        bikeicon((0,-.02,-.53),.08,wh,flat=False,parent=q)
    return t
TEAL2=(.0,.5,.43)
def tactile(x0,x1,y,z,rot=0,w=.3):
    m=mat('tac',(.62,.36,.03),.55); L=[];n=int((x1-x0)/.3)
    vs=[];fs=[]
    b=box('tb',((x0+x1)/2,y,z),(x1-x0,w,.008),m)
    for i in range(n):
        for k in range(4):
            cx,cy=x0+.15+i*.3,y+(-.105+k*.07); a=len(vs)
            for zz,q in((z+.004,1),(z+.010,.7)): vs+=[(cx+sx*.125*(.96 if zz>z+.006 else 1),cy+sy*.017*q,zz) for sx,sy in((-1,-1),(1,-1),(1,1),(-1,1))]
            fs+=[(a+4,a+5,a+6,a+7)]+[(a+j,a+(j+1)%4,a+4+(j+1)%4,a+4+j) for j in range(4)]
    L=[(x0+.3*i,y,.006,w,0) for i in range(n)]; rects('tj',L,z+.0045,mat('tacj',(.2,.13,.03),.8)); return meshobj('tac',vs,fs,m)
def save(name,smp=48,pct=100):
    if os.environ.get('F0'):
        import anim; anim.run(name,smp,pct); return
    render(f'out/{name}.png',smp,pct); glow(f'out/{name}.png',f'out/{name}.jpg')

def wheelie(rear,rot,deg,**k):
    "後輪の接地点 rear を中心に前を上げる"
    a=math.radians(deg); r=V((bike.RW[0],0,0)); R=Matrix.Rotation(rot,3,'Z')@Matrix.Rotation(-a,3,'Y'); c=V((bike.RW[0],0,bike.R)); loc=V(rear)+V((0,0,bike.R))-R@c
    B,H=hero_ride(tuple(loc),rot,pitch=a,**k); return B,H
def leafy(name,loc,r=2.2,h=5,n=5000,col=(.035,.07,.03),seed=0,leaf=.16,trunk=True,leds=None):
    R=random.Random(seed); vs=[];fs=[]; bl=[(V((R.gauss(0,.45)*r,R.gauss(0,.45)*r,h+R.uniform(-.35,.45)*r)),R.uniform(.45,.75)*r) for _ in range(9)]
    for i in range(n):
        c,q=R.choice(bl); d=V((R.gauss(0,1),R.gauss(0,1),R.gauss(0,1))).normalized()*q*R.uniform(.75,1.02); p=c+d; a=V((R.gauss(0,1),R.gauss(0,1),R.gauss(0,1))).normalized()*leaf; b=a.cross(d).normalized()*leaf*.6; k=len(vs); vs+=[tuple(p+a),tuple(p+b),tuple(p-a),tuple(p-b)]; fs.append((k,k+1,k+2,k+3))
    o=meshobj(name,vs,fs,mat(f'leaf{col}',col,.6)); o.location=loc
    if trunk: cyl('tr',loc,(loc[0],loc[1],loc[2]+h),.05*r+.05,mat('bark',(.09,.07,.055),.85))
    return o
def collect(objs,name):
    c=bpy.data.collections.new(name)
    for o in objs:
        for k in list(o.users_collection): k.objects.unlink(o)
        c.objects.link(o)
    return c
def inst(col,loc,rot=0,s=1):
    e=empty('i',loc); e.instance_type='COLLECTION'; e.instance_collection=col; e.rotation_euler.z=rot; e.scale=(s,s,s); return e
SG=ROOT+'/work/tex/sg/'
def imgmat(n,e=1.,rough=.12,rep=False,sat=1.15,vary=0):
    k=f'img{n}{e}{vary}{rep}'
    if k in _IM: return _IM[k]
    g=G(k); t=g.n('ShaderNodeTexImage'); t.image=bpy.data.images.load(SG+n+'.png',check_existing=True); t.extension='REPEAT' if rep else 'EXTEND'; uv=g.n('ShaderNodeUVMap',uv_map='UV'); g.t.links.new(uv.outputs[0],t.inputs[0]); h=g.n('ShaderNodeHueSaturation'); h.inputs['Saturation'].default_value=sat; g.t.links.new(t.outputs[0],h.inputs['Color'])
    g.set('Base Color',g.mix(.35,(.0,.0,.0),h.outputs[0])); g.set('Emission Color',h.outputs[0]); g.set('Emission Strength',e); g.set('Roughness',rough); g.set('Coat Weight',0. if rep else .6); g.set('Roughness',.65 if rep else rough); g.set('Specular IOR Level',.15 if rep else .5); _IM[k]=finish(g); return _IM[k]
_IM={}
def imgplane(n,w,h,e=1.,parent=None,loc=(0,0,0),rep=1.,u0=0.,two=False):
    "XZ面・-Y向き。uv の横は rep 回くり返し"
    o=meshobj('im'+n,[(-w/2,0,-h/2),(w/2,0,-h/2),(w/2,0,h/2),(-w/2,0,h/2)],[(0,1,2,3)],imgmat(n,e,rep=rep!=1),parent); u=o.data.uv_layers.new(name='UV'); u.data.foreach_set('uv',[u0,0,u0+rep,0,u0+rep,1,u0,1]); o.location=loc; return o
def billboard(n,x,y,z,w,side,e=1.,asp=None,lights=True,led=False):
    "鉄骨枠つきの大看板。side0=北向き(南岸) 1=南向き(北岸)"
    im=bpy.data.images.load(SG+n+'.png',check_existing=True); h=w*im.size[1]/im.size[0]; r=empty('bb',(x,y,z)); r.rotation_euler.z=math.pi if side==0 else 0
    st=mat('bbs',(.10,.105,.11),.45,.7); dk=mat('bbd',(.03,.032,.035),.6); box('back',(0,.32,0),(w+.1,.5,h+.1),dk,r); imgplane(n,w,h,e,r,(0,.02,0))
    f=.16
    for sx in(-1,1): box('fr',(sx*(w/2+f/2),0,0),(f,.34,h+2*f),st,r,.02)
    for sz in(-1,1): box('fr',(0,0,sz*(h/2+f/2)),(w,.34,f),st,r,.02)
    if not led: # アクリル板の継ぎ目
        k=max(2,round(w/2.6)); [box('jt',(-w/2+w*i/k,.012,0),(.02,.02,h),mat('jt',(.12,.12,.12),.5),r) for i in range(1,k)]
    if lights: # 上のスポットライト
        k=max(2,round(w/2.4)); lm=led_('bbl',(1,.93,.8),20)
        for i in range(k):
            a=-w/2+w*(i+.5)/k; tube('ar',[(a,.05,h/2+.2),(a,-.75,h/2+.55)],.03,st,r,False,res=2); box('hd',(a,-.85,h/2+.5),(.34,.2,.12),dk,r,.02,(.5,0,0)); box('hl',(a,-.86,h/2+.42),(.28,.14,.03),lm,r,0,(.5,0,0))
        box('cat',(0,-.45,-h/2-.25),(w+.3,.7,.05),dk,r); [tube('rl',[(-w/2,-.78,-h/2-.25+q),(w/2,-.78,-h/2-.25+q)],.018,st,r,False,res=1) for q in(.4,.75)]
    return h
led_=led
def blade(n,x,y,z,w,e=1.):
    "通りに突き出す縦の袖看板（両面）"
    im=bpy.data.images.load(SG+n+'.png',check_existing=True); h=w*im.size[1]/im.size[0]; r=empty('bl',(x,y,z)); r.rotation_euler.z=-math.pi/2; st=mat('bbs2',(.32,.33,.34),.35,.8)
    box('c',(0,0,0),(w+.12,.32,h+.12),st,r,.02); imgplane(n,w,h,e,r,(0,-.17,0)); q=empty('b2',(0,0,0),r); q.rotation_euler.z=math.pi; imgplane(n,w,h,e,q,(0,-.17,0)); return h
def bulbs(name,L,mats,r):
    vs=[];fs=[];mi=[]
    for x,y,z,m in L:
        n=len(vs); vs+=[(x+a*r,y+b*r,z+c*r) for a,b,c in((1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1))]; fs+=[(n+4,n,n+2),(n+4,n+2,n+1),(n+4,n+1,n+3),(n+4,n+3,n),(n+5,n+2,n),(n+5,n+1,n+2),(n+5,n+3,n+1),(n+5,n,n+3)]; mi+=[m]*8
    o=meshobj(name,vs,fs,mats); o.data.polygons.foreach_set('material_index',mi); return o
def bmats(k=1.): return [led(f'b0{k}',(1,.33,.05),10*k),led(f'b1{k}',(1,.04,.20),8*k),led(f'b2{k}',(.03,.20,1),11*k),led(f'b3{k}',(.03,.70,.38),6*k),led(f'b4{k}',(1,.62,.28),10*k),led(f'b5{k}',(.34,.04,1),10*k)]
def along(P,step,m,cyc=False):
    "折れ線に沿って電球の位置を並べる。mは番号か番号の並び"
    o=[]; P=[V(p) for p in P]; P=P+[P[0]] if cyc else P; k=0
    for a,b in zip(P,P[1:]):
        n=max(1,int((b-a).length/step))
        for i in range(n): q=a.lerp(b,i/n); o.append((q.x,q.y,q.z,m if isinstance(m,int) else m[k%len(m)])); k+=1
    return o
def swag(a,b,sag,step,m): a,b=V(a),V(b); return along([a.lerp(b,i/14)-V((0,0,sag*4*(i/14)*(1-i/14))) for i in range(15)],step,m)
def wall(n,p0,p1,h,tile,e=1.6,z=0,u0=0.):
    "p0→p1 の右手側に向く壁に写真質感を貼る。tile=画像1枚ぶんの横幅(m)"
    (x0,y0),(x1,y1)=p0,p1; L=math.dist(p0,p1); o=meshobj('wl'+n,[(x0,y0,z),(x1,y1,z),(x1,y1,z+h),(x0,y0,z+h)],[(0,1,2,3)],imgmat(n,e,rep=True)); u=o.data.uv_layers.new(name='UV'); u.data.foreach_set('uv',[u0,0,u0+L/tile,0,u0+L/tile,1,u0,1]); return o
def panel(n,loc,w,rot,e=1.,two=False,d=.4):
    "向きを自由に決める看板"
    im=bpy.data.images.load(SG+n+'.png',check_existing=True); h=w*im.size[1]/im.size[0]; r=empty('pn',loc); r.rotation_euler.z=rot; box('c',(0,d/2+.02,0),(w+.1,d,h+.1),mat('bbs',(.10,.105,.11),.45,.7),r,.02); imgplane(n,w,h,e,r)
    if two: q=empty('p2',(0,d+.04,0),r); q.rotation_euler.z=math.pi; imgplane(n,w,h,e,q)
    return h
def chochin(L,r=.2,e=3.6):
    m=led('chochin2',(1,.10,.015),e); k=mat('chk',(.01,.01,.01),.5); bpy.ops.mesh.primitive_uv_sphere_add(radius=r,segments=16,ring_count=10); o=bpy.context.object; o.scale=(1,1,1.28); o.data.materials.append(m); o.data.shade_smooth(); c1=cyl('ck',(0,0,r*1.15),(0,0,r*1.42),r*.5,k); c2=cyl('ck',(0,0,-r*1.42),(0,0,-r*1.15),r*.5,k); C=collect([o,c1,c2],'chc'+str(r))
    for p in L: inst(C,p)
import sys
A1=int(sys.argv[1]) if len(sys.argv)>1 else 24; A2=int(sys.argv[2]) if len(sys.argv)>2 else 60
