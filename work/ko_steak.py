from ko import *
s=reset(); world(top=(.008,.020,.085),hor=(.26,.10,.11),low=(.05,.035,.035)); haze(4200,(.11,.055,.06),1.5); palN()
# 高層階の鉄板焼きの店。窓の外は神戸の街と港
H0=88.; T=Terra(34.6975,135.1975,186); land(T,6500,40,cy=3000,zoff=-H0,hole=40); town(T,30000,near=130,zoff=-H0,pt=1.15,power=1.6,rmax=5200); tx,ty=T.xy(34.68260,135.18672); porttower(place(tx,ty,-H0),False); print('tower',tx,ty)
wd=woodmat('kwS',(.030,.014,.008),(.12,.055,.028),.35); wl=woodmat('kwS2',(.07,.032,.016),(.20,.10,.05),.45); st=mat('teppanS',(.16,.155,.15),.17,.92); ss=mat('sus',(.50,.50,.50),.22,.9); bk=mat('kokS',(.016,.014,.013),.12,coat=.5); gs=mat('sume',(.05,.05,.055),.07,coat=1.)
B=MB(); B.box((0,3,-.05),(14,14,.1),wd); B.box((0,9.3,.35),(14,.3,.7),wl); B.box((0,9.3,4.1),(14,.4,.9),wd); [B.box((x,9.3,2.2),(.10,.18,3.2),bk) for x in(-4.6,-2.3,0.05,2.3,4.6)]; [B.box((u*6.0,3,2.3),(.2,13,4.6),wl) for u in(-1,1)]; B.box((0,3,4.5),(14,14,.1),wd)
# カウンターと鉄板
B.box((0,.10,.90),(7,.85,.10),gs); B.box((0,-.28,.84),(7,.05,.22),wl); B.box((0,1.35,.88),(5.2,1.65,.12),ss); B.box((0,1.35,.945),(5.0,1.5,.02),st); B.box((0,.0,.42),(7,.7,.84),wd); B.box((0,2.35,.86),(6.2,.32,.1),ss)
R=random.Random(3)
def steak(x,y,a,l=.30,w=.17,h=.045,top=0):
    n=26; P=[(l*(.5+.07*math.sin(3*t+x)+.05*math.sin(5*t))*math.cos(t),w*(.5+.06*math.sin(2*t+1)+.05*math.sin(4*t+y))*math.sin(t)) for t in[i*6.283/n for i in range(n)]]; M_=B.T; B.T=Matrix.Translation((x,y,.957))@Matrix.Rotation(a,4,'Z'); ch=mat('yaki',(.085,.032,.013),.25,coat=.45); md=mat('aka',(.42,.055,.030),.38,coat=.5,emit=(.6,.05,.02),es=.10); ft=mat('sibo',(.62,.44,.24),.35,coat=.4)
    for z0,z1,m,q0,q1 in((0,.012,ch,.97,1.0),(.012,h-.012,md if top else ch,1.0,1.0),(h-.012,h,ch,1.0,.95)): B.add([(p*q0,q*q0,z0) for p,q in P]+[(p*q1,q*q1,z1) for p,q in P],[(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)],m)
    B.add([(p*.95,q*.95,h) for p,q in P],[tuple(range(n))],ch); [B.beam((-l*.36+i*l*.18,-w*.38,h+.001),(-l*.24+i*l*.18,w*.38,h+.001),.012,.004,mat('kogeS',(.030,.012,.006),.35)) for i in range(5)]; B.add([(p*1.05,q*1.05,z) for z in(.004,h*.85) for p,q in P[14:24]],[(i,i+1,i+11,i+10) for i in range(9)],ft); B.T=M_
steak(-.42,1.02,.25); steak(.06,1.12,-.12,.33,.19,.05); steak(.02,1.50,.4,.27,.16)
def kirimi(x,y,a,w=.125,tl=-52,z=.958):
    "切り口を手前に向けて重ねた一切れ。外は香ばしく、中は桜色"
    M_=B.T; B.T=Matrix.Translation((x,y,z))@Matrix.Rotation(a,4,'Z')@Matrix.Rotation(math.radians(tl),4,'X'); n=18; P=[(w*.5*(abs(math.cos(t))**.55)*(1 if math.cos(t)>0 else -1)*(1+.05*math.sin(3*t+x*9)),.028+.027*(abs(math.sin(t))**.6)*(1 if math.sin(t)>0 else -1)) for t in[i*6.283/n for i in range(n)]]
    ou,mi,nk=mat('yaki',(.085,.032,.013),.25,coat=.45),mat('mid_',(.30,.105,.060),.35,coat=.5),mat('aka3',(.52,.105,.075),.30,coat=.7,emit=(.7,.10,.06),es=.07)
    B.add([(p,-.009,q) for p,q in P]+[(p,.009,q) for p,q in P],[(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)][::1]+[tuple(range(n))[::-1],tuple(range(n,2*n))],ou)
    for k,(f,m) in enumerate(((.90,mi),(.74,nk))): B.add([(p*f,-.0095-.0006*k,.028+(q-.028)*f) for p,q in P],[tuple(range(n))[::-1]],m)
    B.T=M_
[kirimi(.50+i*.052,1.10-i*.030,-.35,.14) for i in range(6)]
for _ in range(34): x,y=R.uniform(-.95,-.62),R.uniform(.95,1.35); B.pole((x,y,.957),(x,y,.961),R.uniform(.014,.022),mat('nin',(.72,.48,.16),.5,emit=(1,.6,.2),es=.08),None,9)
for i in range(4): x,y=-.78+i*.11,1.62; B.pole((x,y,.957),(x,y,.985),.045,mat('tama',(.74,.60,.34),.4,coat=.3),.043,16); B.pole((x,y,.985),(x,y,.987),.030,mat('koge2',(.34,.16,.05),.4),None,16)
for i in range(5): x=.72+i*.05; B.pole((x,1.48,.968),(x+.04,1.72,.970),.011,mat('asp_',(.08,.24,.03),.45,emit=(.1,.3,.04),es=.1),.008,8)
for i in range(3): x=.48+i*.09; B.pole((x,1.62,.957),(x,1.62,.975),.038,mat('pap',[(.65,.05,.02),(.75,.42,.03),(.65,.05,.02)][i],.35,coat=.4),None,14)
# 手前の皿とグラス
cx=.07; B.pole((cx,.24,.952),(cx,.24,.964),.16,mat('sara',(.62,.60,.57),.15,coat=.8),.185,48); B.pole((cx,.24,.965),(cx,.24,.967),.125,mat('sara2',(.70,.68,.64),.2,coat=.6),None,48)
[kirimi(cx-.055+i*.030,.285-i*.026,-.30,.135,-56,.969) for i in range(5)]
for i in range(3): B.pole((cx-.05+i*.03,.335,.976),(cx+.05+i*.02,.352,.977),.008,mat('asp_',(.08,.24,.03),.45),.006,8)
[B.pole((cx+.10,.22+i*.035,.968),(cx+.10,.22+i*.035,.984),.016,mat('pap',(.65,.05,.02),.35,coat=.4),None,12) for i in range(2)]; [B.beam((x0,.10,.955),(x0,.36,.957),.013,.006,ss) for x0 in(cx-.24,cx+.24,cx+.27)]
for x0 in(-.52,.66): B.box((x0,.26,.96),(.16,.12,.012),mat('kozara',(.05,.05,.055),.2,coat=.6)); [B.pole((x0-.04+q*.04,.26,.966),(x0-.04+q*.04,.26,.976),.014,mat(f'tare{q}',[(.55,.30,.08),(.72,.70,.66),(.12,.03,.01)][q],.3,coat=.4),None,12) for q in range(3)]
B.done('teppan'); spot((.3,-.3,3.2),(cx,.25,.96),150,(1,.82,.58),.5)
# シェフと炎
wd2_=mat('eS',(.04,.02,.012),.4)
def chef(x,y,rz,nm,fr):
    _MB=set(bpy.data.materials); h=human.Human(nm); h.root.location=(x,y,0); h.root.rotation_euler.z=rz; h.up(); h.pose_from('m_idle_neutral_01',fr)
    for m in set(bpy.data.materials):
        if m not in _MB and m.use_nodes and not any(k in m.name.lower() for k in('head','hair','opacity','eye')):
            bs=next((n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED'),None)
            if bs and bs.inputs['Base Color'].links: l=bs.inputs['Base Color'].links[0].from_socket; mx=m.node_tree.nodes.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.inputs[0].default_value=.88; m.node_tree.links.new(l,mx.inputs[6]); mx.inputs[7].default_value=(.70,.69,.66,1); m.node_tree.links.new(mx.outputs[2],bs.inputs['Base Color'])
    HT=[]
    for sd,dx in(('R',-.14),('L',.16)): t=V((x+dx,y-.52,1.06)); h.ik(f'{sd} UpperArm',f'{sd} Forearm',f'{sd} Hand',t,V((-1 if dx<0 else 1,.3,-.6))); HT.append(t)
    B=MB(place(x,y,0,rz)); wh=mat('sirog',(.74,.73,.70),.8); B.pole((.03,0,1.76),(.03,0,1.80),.108,wh,.108,24); B.pole((.03,0,1.80),(.03,0,2.06),.105,wh,.125,24); B.pole((.03,0,2.06),(.03,0,2.08),.125,wh,.06,24); B.T=Matrix(); [(B.beam(t+V((0,-.02,-.01)),(t.x*.8+.03,t.y-.34,.965),.018,.012,wd2_),B.box((t.x*.8+.03,t.y-.38,.962),(.10,.11,.004),ss)) for t in HT]; B.done('bousi'); return h
CH=chef(.30,2.66,-math.pi/2,'Business_Male_01',12); chef(-2.3,2.9,-math.pi/2+.2,'Business_Male_03',33)
g=G('honoo'); tc=g.n('ShaderNodeTexCoord'); uv=g.n('ShaderNodeSeparateXYZ'); g.t.links.new(tc.outputs['Generated'],uv.inputs[0]); oi=g.n('ShaderNodeObjectInfo'); mp=g.n('ShaderNodeMapping'); mp.name='fl'; g.t.links.new(tc.outputs['Object'],mp.inputs[0]); mp.inputs['Scale'].default_value=(1.,1.,.55); ad=g.n('ShaderNodeVectorMath'); g.t.links.new(mp.outputs[0],ad.inputs[0]); cx_=g.n('ShaderNodeCombineXYZ'); g.put(cx_.inputs[1],g.m2('MULTIPLY',oi.outputs['Random'],37.)); g.t.links.new(cx_.outputs[0],ad.inputs[1])
def noi(sc,dt): n_=g.n('ShaderNodeTexNoise'); n_.inputs['Scale'].default_value=sc; n_.inputs['Detail'].default_value=dt; g.t.links.new(ad.outputs[0],n_.inputs['Vector']); return n_.outputs[0]
M2=lambda o,a,b:g.m2(o,a,b); v=uv.outputs[2]; n1,n2=noi(5.5,2),noi(13.,4); u=M2('ABSOLUTE',M2('ADD',M2('MULTIPLY',M2('SUBTRACT',uv.outputs[0],.5),2.),M2('MULTIPLY',M2('SUBTRACT',n1,.5),M2('MULTIPLY',v,2.6))),0.); wd_=M2('MULTIPLY',M2('POWER',M2('MAXIMUM',0.,M2('SUBTRACT',1.,v)),.75),M2('ADD',.45,M2('MULTIPLY',M2('MINIMUM',v,.22),1.6))); q=M2('ADD',M2('SUBTRACT',wd_,u),M2('MULTIPLY',M2('SUBTRACT',n2,.5),M2('ADD',.25,v))); al=M2('MINIMUM',1.,M2('MAXIMUM',0.,M2('MULTIPLY',q,3.4))); rp=g.n('ShaderNodeValToRGB'); el=rp.color_ramp.elements; el[0].color=(1,.045,.004,1); el[1].color=(1,.62,.20,1); el[0].position=.05; el[1].position=.85; el.new(.42).color=(1,.22,.02,1); g.t.links.new(al,rp.inputs[0]); g.t.links.new(rp.outputs[0],g.b.inputs['Emission Color']); g.set('Base Color',(0,0,0,1)); g.set('Specular IOR Level',0.); g.set('Emission Strength',M2('ADD',.8,M2('MULTIPLY',al,2.6))); g.put(g.b.inputs['Alpha'],M2('MULTIPLY',al,.62)); FM=finish(g); FM.cycles.emission_sampling='NONE'
HN=[]
for i,(x,y,w,h) in enumerate(((.05,1.16,.34,.40),(-.04,1.10,.26,.30),(.14,1.10,.26,.33),(.05,1.05,.36,.24),(.09,1.20,.24,.46),(.00,1.22,.28,.36))): o=meshobj('hn',[(-w/2,0,0),(w/2,0,0),(w/2,0,h),(-w/2,0,h)],[(0,1,2,3)],FM); o.location=(x,y,.985); HN.append((o,R.uniform(0,6.28)))
FL=point((.06,1.28,1.30),62,(1,.42,.10),.12); FL.visible_glossy=False
for x,y,p in((-.5,1.1,120),(.55,1.1,120),(-.9,1.6,90),(1.5,1.3,60),(0,.0,60)): spot((x*1.1,y-.1,3.6),(x,y,.95),p*3.2,(1,.76,.46),.5)
for x in(-3.2,-1.4,1.9,3.6): area((x,5.5,4.3),(x,5.5,0),1,26,(1,.66,.36))
spot((.9,-.4,3.4),(.32,2.75,1.5),170,(1,.80,.58),.6)
B=MB(); [B.pole((x,1.0,2.9),(x,1.0,3.12),.14,bk,.05,20) or B.pole((x,1.0,3.12),(x,1.0,4.4),.008,bk,None,5) or B.pole((x,1.0,2.895),(x,1.0,2.9),.11,led('pend',(1,.74,.42),10),None,20) for x in(-1.25,-.2,.95)]; B.done('pend')
cam=(-.06,-.42,1.66); camera(cam,(.10,2.0,1.12),25)
save('ko_steak',A1,A2)
