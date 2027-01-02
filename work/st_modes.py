import anim
from anim import ss,lerp
if 'WH' in globals(): import anim_su; anim_su.hook(globals())
MARK=(.35,Y-3.0)
def marker():
    mk=mat('mkg',(0,.62,.5),.4,emit=(0,.75,.6),es=1.3); mw=mat('mkw',(1,1,1),.4,emit=(1,1,1),es=1.5); c=(*MARK,0)
    lathe('mk1',[(.001,Z+.004),(.62,Z+.004)],mk,axis='Z',seg=64,center=c,closed=False); lathe('mk2',[(.62,Z+.004),(.70,Z+.004)],mw,axis='Z',seg=64,center=c,closed=False); bikeicon((*MARK,Z+.012),.38,mw)
KY='LENS' in globals()
if not KY: CA=(.2,Y-7.0,2.6); TA=(.25,Y+6,2.15); LENS=29; HZ=(16500,(.172,.132,.222))
PX_=globals().get('PFX','ky_') if KY else ''; NA='PFX' in globals(); WM_=globals().get('WIDE','wide_ky' if KY else 'wide'); OFF={'walk':2.15,'unlock':.95,'go':.73}.get(MODE,0) if KY else 0
def stand(x,y,rot,an='m_idle_neutral_01',fr=8):
    H=human.Human('Male_Adult_10',hero=True); H.root.location=(x,y,.135); H.root.rotation_euler.z=rot; H.up(); H.pose_from(an,fr); return H
def phonescr():
    "撮影前の画面と、返却完了の画面"
    from PIL import Image,ImageDraw,ImageFont
    fj=lambda z:ImageFont.truetype(FONT,z,index=0); sh=Image.open(f'tex/{PX_}shot.png').convert('RGB').point(lambda v:min(255,int(v*1.55))).resize((390,693)); tl=(24,184,166)
    A=Image.new('RGB',(390,844),(8,9,10)); A.paste(sh.crop((0,20,390,660)),(0,92)); d=ImageDraw.Draw(A); d.text((195,52),'枠に入れて撮影',font=fj(26),fill='white',anchor='mm')
    for x,y,a,b in((34,140,1,1),(356,140,-1,1),(34,680,1,-1),(356,680,-1,-1)): d.line((x,y,x+44*a,y),fill=tl,width=8); d.line((x,y,x,y+44*b),fill=tl,width=8)
    d.ellipse((157,748,233,824),outline='white',width=6); d.ellipse((167,758,223,814),fill='white'); A.save(f'tex/{PX_}ph_a.png')
    S=Image.new('RGB',(390,844),(246,248,248)); S.paste(sh.crop((0,60,390,560)),(0,96)); d=ImageDraw.Draw(S); d.text((195,58),'返却の写真',font=fj(28),fill=(30,34,36),anchor='mm'); d.rounded_rectangle((14,110,376,582),18,outline=tl,width=7); d.rounded_rectangle((22,614,368,822),26,fill='white',outline=(222,228,228),width=2); d.ellipse((50,664,140,754),fill=tl); d.line((72,710,90,730,120,690),fill='white',width=11,joint='curve'); d.text((160,688),'返却完了',font=fj(46),fill=(24,28,30),anchor='lm'); d.text((160,738),'ありがとうございました',font=fj(17),fill=(110,118,120),anchor='lm'); S.save(f'tex/{PX_}ph_b.png')
    U=Image.new('RGB',(390,844),(246,248,248)); d=ImageDraw.Draw(U); d.text((195,120),'ライドを始める',font=fj(36),fill=(30,34,36),anchor='mm'); d.rounded_rectangle((70,220,320,470),26,outline=tl,width=10); rr=random.Random(5)
    for i in range(9):
        for j in range(9):
            if rr.random()<.52: d.rectangle((102+i*21,252+j*21,119+i*21,269+j*21),fill=(30,34,36))
    d.rounded_rectangle((40,640,350,740),50,fill=tl); d.text((195,690),'ロック解除',font=fj(36),fill='white',anchor='mm'); U.save(f'tex/{PX_}ph_u.png')
def phone(tex):
    P=empty('ph'); box('pb',(0,0,-.006),(.082,.172,.009),mat('phb',(.015,.015,.017),.3,coat=.5),P,.004); S=[]
    for k in tex:
        m=bpy.data.materials.new('phs'+k); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']; t=m.node_tree.nodes.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(os.path.abspath(f'tex/{k}.png')); m.node_tree.links.new(t.outputs[0],b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value=.95; b.inputs['Base Color'].default_value=(0,0,0,1); b.inputs['Roughness'].default_value=.12
        o=meshobj('scr'+k,[(-.0385,-.0833,0),(.0385,-.0833,0),(.0385,.0833,0),(-.0385,.0833,0)],[(0,1,2,3)],m,P); u=o.data.uv_layers.new(name='UV'); u.data.foreach_set('uv',[0,0,1,0,1,1,0,1]); S.append((o,b))
    return P,S
from clips import NF
CN=os.environ.get('CLIP',''); KN=NF.get(CN) if KY else None
def go(nf,f): anim.run('a_station',int(sys.argv[1]),int(sys.argv[2]),(lambda t:f(t+OFF)),KN or nf)
RB_=dict(loc=(.95,Y+.1,.13),rot=math.pi/2+.55)
def retbike():
    B=bike.build('rb'); B['root'].location=RB_['loc']; B['root'].rotation_euler=(-.05,0,RB_['rot']); B['steer'].rotation_euler.z=.25; return B
def flypath(nf,rev=False,hold=.25):
    "上空と地上を指数的に行き来するカメラ。全コマにキーを打ってブレを付ける"
    c=lib.CAMS[-1]['o']; c.rotation_mode='QUATERNION'; H0=globals().get('FLY0',7600.); Pf=V(CA); q0=None; s_=bpy.context.scene
    for f in range(-1,nf+2):
        t=f/30; T=nf/30
        if rev: e=ss(.35,T+1.6,t)*1.12
        else: e=1-ss(-.55,T-hold,t)
        z=CA[2]*(H0/CA[2])**e; h=max(0,(z-CA[2])/(H0-CA[2])); D=1.12*(z-CA[2]); az=math.radians((38 if not rev else -34)*min(1,h*2.2)**.8)
        p=Pf+V((-D*math.sin(az),-D*math.cos(az),z-CA[2])); fw=V((math.sin(az),math.cos(az),0)); g=V((MARK[0]*0+Pf.x,Pf.y+9,0)); tg=V(TA).lerp(g+fw*(z*(.62+1.05*h**.5)),min(1,(z-CA[2])/26)); q=(tg-p).to_track_quat('-Z','Y')
        if q0 and q.dot(q0)<0: q=-q
        q0=q; c.location=p; c.rotation_quaternion=q; c.keyframe_insert('location',frame=f); c.keyframe_insert('rotation_quaternion',frame=f)
    s_.render.use_motion_blur=True; s_.render.motion_blur_shutter=.42; c.data.clip_start=.3; c.data.clip_end=200000
import lib
if MODE=='open':
    build_wide=__import__(WM_).build_wide
    haze(HZ[0],HZ[1],1.9); marker(); H=stand(*MARK,math.pi/2+.06); camera(CA,TA,LENS); fill(H,CA,70); point((0,Y-1,4.6),240,(1,.9,.78),.4); build_wide(M); b=anim.Base(); nf=KN or 165; flypath(nf)
    def f(t): b.drive(t,nf/30,7.5); bpy.context.scene.frame_set(int(round(t*30)))
    go(nf,f)
elif MODE=='walk':
    marker(); H=stand(*MARK,math.pi/2+.06); camera(CA,TA,LENS); fill(H,CA,70); point((0,Y-1,4.6),240,(1,.9,.78),.4); b=anim.Base(); nf=105; a=math.pi/2+.06; d=V((math.cos(a),math.sin(a),0))
    def f(t):
        u=t-.75; b.people(t,nf/30); b.drive(t+5.5,nf/30,7.5)
        for r,l,an in b.cars: r.location=l+V((math.cos(an),math.sin(an),0))*7.5*(t+2.75)
        if u<=0: s=0; H.root.location=(*MARK,.135); H.up(); H.pose_from('m_idle_neutral_01',8+t*8)
        elif u<29/30: s=.86*(u/.967)**1.7; H.root.location=V((*MARK,.135))+d*s; H.up(); H.pose_from('m_walk_start',u*30)
        else: s=.86+(u-.967)*1.32; H.root.location=V((*MARK,.135))+d*s; H.up(); H.pose_from('m_walk_neutral',(u-.967)*30)
        b.camera(V((0,s*.62,-.25*ss(0,3,t))),V(TA)+V((0,s*.3,-.35*ss(.5,3.2,t))),t=t,shake=.008)
    go(nf,f)
elif MODE=='unlock':
    if not os.path.exists('tex/ph_u.png'): phonescr()
    B=bike.build('ub'); bx,by=.66,Y+.05; B['root'].location=(bx,by,.13); br_=math.pi/2+.10; H=stand(.02,Y-.10,-.12); P,S=phone(['ph_u'])
    camera((-1.55,Y-2.15,1.62),(.42,Y+.12,.98),31); area((-1.8,Y-1.6,3.4),(.2,Y,1.1),2,70,(.9,.93,1)); point((.2,Y-1.6,3.8),130,(1,.88,.72),.4); b=anim.Base(); nf=90
    rm=mat('ping',(0,.8,.66),.4,emit=(0,.85,.68),es=3); ring=tube('ping',[(math.cos(2*math.pi*i/60),math.sin(2*math.pi*i/60),0) for i in range(60)],.02,rm,None,False,cyc=True); ring.location=(bx,by,Z+.02); tl=mat('bk_red'); tb=tl.node_tree.nodes['Principled BSDF'].inputs['Emission Strength']; hl=mat('bk_head').node_tree.nodes['Principled BSDF'].inputs['Emission Strength']
    def f(t):
        b.people(t,nf/30); b.drive(t,nf/30); up=ss(0,.55,t)*(1-ss(1.75,2.35,t)); gr=ss(1.95,2.6,t)
        H.reset(); H.pose_from('m_idle_neutral_01',30+t*10); H.lean('Spine1',7); H.lean('Neck',8+4*up); H.lean('Head',12*(1-.5*gr)); fw=H.ax((1,0,0)); rt=H.ax((0,-1,0))
        B['root'].rotation_euler=(-.05*(1-gr),0,br_); B['steer'].rotation_euler.z=.25*(1-gr); B['stand'].rotation_euler.y=1.45*ss(2.3,2.8,t); bpy.context.view_layer.update()
        gp=lambda sg:B['steer'].matrix_world@(V(bike.P3(451,150,sg*.225))-V(bike.P3(372,690)))
        g=gp(1); hf=V((.75,.1,-.45)).normalized(); w=g-hf*.09+V((0,0,.03)); H.ik('L UpperArm','L Forearm','L Hand',w,H.ax((-.2,.8,-.6))); H.hand('L',hf,(0,1,0) if False else V((0,-1,0)))
        lo=V(H.root.location)+fw*.16+rt*.30+V((0,0,.86)); hi=V((.36,Y-.42,1.13)); ph=lo.lerp(hi,up); w=ph+V((0,0,-.12))+fw*.05
        if gr>0: sd=V((.40,Y-.27,.80)); w=w.lerp(sd,gr) # サドルに手を添える
        H.ik('R UpperArm','R Forearm','R Hand',w,H.ax((-.3,-.6,-1))); H.hand('R',(V((0,0,1))*(1-gr)+fw*.45).normalized(),rt,curl=16,thumb=26)
        P.location=ph-fw*.02; P.rotation_euler=(math.pi/2-.55,0,-math.pi/2-.12); P.scale=(1 if t<2.1 else .001,)*3
        k=(t-1.15)/.75; ring.scale=(.25+.95*max(0,min(1,k)),)*3; ring.hide_render=not 0<k<1; rm.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=3.2*(1-max(0,min(1,k)))
        on=0 if t<1.15 else (1 if (t-1.15)%.26<.13 or t>1.95 else .1); tb.default_value=9*on; hl.default_value=14*on; b.camera(V((.10,.12,-.03))*(t/3),t=t,shake=.008)
    go(nf,f)
elif MODE in('go','arrive'):
    arr=MODE=='arrive'; nf=(KN if KY and arr else 81) if arr else 84; x0=-1.4 if arr else .4; hero_ride((x0,-23.45,0),math.pi,crank=.6)
    X=range(3,76,9) if arr else range(-11,-92,-9)
    for i,x in enumerate(X):
        if WIDE=='wide_ko': (lighttree([(q,-27.2,.13,.92) for q in X],8.2,3000,r=.024) if i==0 else None,spot((x+1.4,-25.9,.4),(x,-27,5.4),300,(1,.66,.32),1.7)); continue
        if 'KAWA' in globals(): leafy('yana',(x,-27.2,.13),2.0,5.6,6500 if i<4 else 2600,(.040,.085,.028),i,.10 if i<4 else .16); spot((x+1.4,-25.9,.4),(x,-27,5.4),420,(1,.76,.42),1.7); continue
        if 'SAKURA' in globals(): sakuras([(x,-27.1,.13,7.4),(x+4,-11.5,.0,6.6)],15000 if i<4 else 6000,.06 if i<4 else .10,3); spot((x+1.2,-25.9,.4),(x,-26.8,5.4),700,(1,.74,.78),1.9); spot((x+3,-12.6,.3),(x+4,-11.5,5),620,(1,.74,.78),1.9); continue
        if KY and not NA: maple((x,-27.0,.13),7.6,i+3,(0,1,0,2)[i%4],9000 if i<4 else 5000,.10 if i<4 else .17,light=(0,1.6,700) if i<6 else None,glow_=.12); maple((x+4,-11.5,.18),6.4,i+31,(1,0,3)[i%3],6000,.12 if i<4 else .18,light=(0,-1.7,520) if i<6 else None,glow_=.12); continue
        tree((x,-26.9,.13),8.6,i+3,leds=warm,ledm=1,ledn=5200 if i<4 else 2600,leds_r=.014 if i<4 else .03,trunkled=1)
        tree((x+4,-11.5,.18),7.6,i+31,leds=warm,ledm=1,ledn=3200,leds_r=.02 if i<4 else .035,trunkled=1)
    for i,x in enumerate(X):
        if i%2: lamp((x+(4.5),-25.9,.13),7.5,1.6,math.pi/2,330)
    if 'KAWA' in globals(): pass
    elif arr: car((31,-16.7,0),math.pi,(.55,.56,.58),'sedan')
    else: car((-13,-19.8,0),math.pi,(.5,.51,.53),'sedan'); car((-27,-16.6,0),math.pi,(.02,.02,.022),'taxi'); car((-42,-19.8,0),math.pi,(.3,.02,.02)); bus((-24,3.2,0),0,dest=globals()['BUSD'] if 'BUSD' in globals() else '稲佐山' if NA else '清水寺' if KY else '難波')
    if arr: camera((-5.0,-24.55,1.38),(0,-23.5,1.05),36); area((-5.2,-26.4,3.2),(x0,-23.45,1.2),2,120,(1,.92,.84))
    else: camera((4.6,-25.75,1.62),(-3.5,-23.2,1.35),28); area((3.4,-26,3.6),(x0,-23.45,1.1),2,90,(.95,.93,1))
    point((x0,-24.6,4.6),160,(1,.86,.68),.4); b=anim.Base(); T=nf/30
    def f(t):
        if arr: r=max(0,T-.35-t); s=-(3.1*max(0,r-.0) if r>1.1 else 3.1*1.1*(r/1.1)**2*.5+0) if r<=1.1 else -(3.1*1.1*.5+3.1*(r-1.1))
        else: s=.35*t+.5*1.7*t*t if t<1.8 else .63+.5*1.7*3.24+3.4*(t-1.8)
        anim.ride_pose(s,t,lean=16 if arr else 19); b.people(t,T); b.drive(t,T,7.); d=V((-1,0,0)); off=d*s*(.0 if arr else .72)
        if arr: off=V((-.0,0,0))
        b.camera(off,(V((-2.2,-23.5,1.05))+V((-s*.0,0,0))).lerp(V((x0+.2,-23.5,1.05)),.5)+V((-s*.18,0,0)) if arr else b.cam['target']+off,t=t)
        for o,l in b.fol: o.location=l+d*s
    go(nf,f)
elif MODE in('shot','photo','up'):
    B=retbike(); T_=[] 
    if MODE=='shot': camera((.75,Y-2.3,1.5),(.95,Y+.1,.62),32); render(f'tex/{PX_}shot.png',40,60); phonescr(); sys.exit()
    if not os.path.exists(f'tex/{PX_}ph_b.png'): phonescr()
    hx,hy=.18,Y-2.25; rz=math.pi/2-.12; H=stand(hx,hy,rz)
    if MODE=='photo':
        P,S=phone([PX_+'ph_a',PX_+'ph_b']); ph0=V((hx+.25,hy+.36,1.52)); cam=ph0+V((.07,-.50,.12)); camera(cam,(ph0.x+.20,ph0.y+1.2,1.0),27,dof=.62,f=16); area(tuple(cam+V((-1.6,.2,1.6))),(hx,hy,1.4),1.6,26,(.85,.9,1)); fl=point(tuple(ph0+V((0,.1,.05))),0,(1,1,1),.05); fl.visible_glossy=False; point((.75,Y-1.2,3.6),150,(1,.93,.82),.4); b=anim.Base(); nf=150
        def f(t):
            b.people(t,4); b.drive(t,4,6.5); up=ss(-.15,.7,t); H.reset(); H.pose_from('m_idle_neutral_01',8+t*8); H.lean('Neck',5); H.lean('Head',9); fw=H.ax((1,0,0)); rt=H.ax((0,-1,0))
            tap=.012*math.exp(-((t-1.5)/.09)**2); ph=ph0+V((0,0,-.34*(1-up)))+fw*(-.10*(1-up)+tap)+V((.003*math.sin(t*2.1),0,.004*math.sin(t*1.6)))
            w=ph+V((0,0,-.175))+fw*.085; H.ik('R UpperArm','R Forearm','R Hand',w,H.ax((.25,-.15,-1))); H.hand('R',V((0,0,1))+fw*.05-rt*.12,rt,curl=14,thumb=30)
            P.location=ph-fw*.02; P.rotation_euler=(math.pi/2-.36,0,.12); done=t>=1.72; S[0][0].hide_render=done; S[1][0].hide_render=not done
            k=1 if t<1.5 else 1+14*math.exp(-(t-1.5)/.05); S[0][1].inputs['Emission Strength'].default_value=.95*min(k,9); S[1][1].inputs['Emission Strength'].default_value=.95+1.2*math.exp(-(t-1.72)/.12) if done else .95; fl.data.energy=90*math.exp(-((t-1.5)/.05)**2); z=ss(1.75,3.1,t); b.camera(V((.03,.05,-.01))*(t/4)+V((-.05,.14,-.045))*z,b.cam['target']+V((-.25,0,.12))*z,t=t,shake=.004)
        go(nf,f)
    else:
        build_wide=__import__(WM_).build_wide
        haze(HZ[0],HZ[1],1.9); camera(CA,TA,LENS); fill(H,CA,70); point((0,Y-1,4.6),240,(1,.9,.78),.4); build_wide(M); b=anim.Base(); nf=KN or 180; flypath(nf,True)
        def f(t): b.drive(t,6,7.5); bpy.context.scene.frame_set(int(round(t*30)))
        go(nf,f)
