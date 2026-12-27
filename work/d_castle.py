from common import *
s=reset(); world(top=(.014,.036,.14),hor=(.20,.15,.27)); haze(1600)
M=OSM('castle',34.68731,135.52582,0) # 天守が原点、南から北を見る
F=[facade('f1',lit=.75,power=2.2),facade('f2',lit=.75,power=2.2,cell=(3.2,3.8),glassy=.6,pal=[(.12,.13,.15),(.3,.3,.3),(.2,.21,.23),(.45,.44,.42)])]; RF=mat('roof',(.12,.12,.125),.8)
P=list(M.polys('building')); buildings(P,F,RF,skip=lambda t,p,i:any(math.hypot(x,y)<330 for x,y in p))
# 遠くのOBP・京橋のビル群（OSMの外側を補う）
random.seed(8); far=[]
for i in range(90):
    x=random.uniform(-900,900); y=random.uniform(450,1100); w=random.uniform(12,34); d=random.uniform(12,30); far.append(({'height':str(random.choice([20,30,38,55,80,110]) if y>600 else random.choice([18,26,40]))},[(x,y),(x+w,y),(x+w,y+d),(x,y+d)],i*37))
buildings(far,F,RF)
wh=mat('cw',(.80,.77,.70),.65); cu=mat('ccu',(.12,.34,.27),.5); cud=mat('ccu2',(.075,.23,.18),.55); gd=mat('cg',(.80,.50,.12),.28,1,emit=(1,.6,.15),es=.12); bk=mat('cbk',(.018,.017,.016),.35); wd=mat('cwin',(.03,.02,.015),.5,emit=(1,.6,.25),es=.35)
def stonewall():
    g=G('stone'); tc=g.n('ShaderNodeTexCoord'); mp=g.n('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(.42,.42,.62); g.t.links.new(tc.outputs['Object'],mp.inputs[0]); a=g.n('ShaderNodeTexVoronoi',feature='DISTANCE_TO_EDGE'); b=g.n('ShaderNodeTexVoronoi',feature='F1')
    for v in(a,b): v.inputs['Randomness'].default_value=.72; g.t.links.new(mp.outputs[0],v.inputs['Vector'])
    no=g.n('ShaderNodeTexNoise'); no.inputs['Scale'].default_value=5; no.inputs['Detail'].default_value=6; g.t.links.new(tc.outputs['Object'],no.inputs['Vector']); sp=g.n('ShaderNodeSeparateColor'); g.t.links.new(b.outputs['Color'],sp.inputs[0]); e=g.m2('MINIMUM',g.m2('MULTIPLY',a.outputs[0],9),1)
    c=g.mix(sp.outputs[0],(.20,.175,.14),(.40,.36,.30)); c=g.mix(g.m2('MULTIPLY',no.outputs[0],.5),c,(.12,.11,.09)); g.set('Base Color',g.mix(e,(.02,.02,.018),c)); g.set('Roughness',.8); bp=g.n('ShaderNodeBump'); bp.inputs['Distance'].default_value=.25; g.put(bp.inputs['Height'],g.m2('ADD',e,g.m2('MULTIPLY',no.outputs[0],.35))); g.t.links.new(bp.outputs[0],g.b.inputs['Normal']); return finish(g)
st=stonewall()
def frust(a0,b0,z0,a1,b1,z1,m,n=8,curve=.0,c=(0,0)):
    vs=[];fs=[]
    for i in range(n+1):
        t=i/n; k=t+curve*t*(1-t); a=a0+(a1-a0)*k; b=b0+(b1-b0)*k; z=z0+(z1-z0)*t; vs+=[(c[0]+x*a,c[1]+y*b,z) for x,y in((-1,-1),(1,-1),(1,1),(-1,1))]
    for i in range(n): fs+=[(4*i+j,4*i+(j+1)%4,4*i+4+(j+1)%4,4*i+4+j) for j in range(4)]
    fs.append((4*n,4*n+1,4*n+2,4*n+3)); return meshobj('fr',vs,fs,m)
def roof(a0,b0,z0,a1,b1,z1,up=.7,pitch=.42):
    "四方の瓦屋根。隅が反り上がり、瓦の筋を盛る"
    vs=[];fs=[];rv=[];rf=[]
    def P(side,u,t): # u:-1..1, t:0軒→1上
        k=t+.35*t*(1-t)*-1; h0=a0 if side%2==0 else b0; d0=b0 if side%2==0 else a0; h1=a1 if side%2==0 else b1; d1=b1 if side%2==0 else a1
        h=h0+(h1-h0)*t; d=d0+(d1-d0)*t; z=z0+(z1-z0)*k+up*abs(u)**3.2*(1-t)**1.5; x,y=u*h,-d; a=side*math.pi/2; return V((x*math.cos(a)-y*math.sin(a),x*math.sin(a)+y*math.cos(a),z))
    nu,nt=28,7
    for sd in range(4):
        b=len(vs)
        for j in range(nt+1):
            for i in range(nu+1): vs.append(tuple(P(sd,-1+2*i/nu,j/nt)))
        for j in range(nt):
            for i in range(nu): fs.append((b+j*(nu+1)+i,b+j*(nu+1)+i+1,b+(j+1)*(nu+1)+i+1,b+(j+1)*(nu+1)+i))
        h0=a0 if sd%2==0 else b0; h1=a1 if sd%2==0 else b1; n=int(2*h0/pitch); a=sd*math.pi/2; ux=V((math.cos(a),math.sin(a),0))
        for i in range(n+1):
            x=-h0+i*2*h0/n; tm=1 if abs(x)<h1 else (h0-abs(x))/(h0-h1+1e-6); 
            if tm<.06: continue
            K=[]
            for j in range(6):
                t=tm*j/5; hh=h0+(h1-h0)*t; p=P(sd,max(-1,min(1,x/hh)),t); K.append(p)
            c=len(rv); w=.075
            for p in K: rv+=[tuple(p-ux*w),tuple(p+V((0,0,.12))-ux*w*.5),tuple(p+V((0,0,.12))+ux*w*.5),tuple(p+ux*w)]
            for j in range(5): rf+=[(c+4*j+q,c+4*j+q+1,c+4*j+5+q,c+4*j+4+q) for q in range(3)]
            rf.append((c,c+1,c+2,c+3))
        # 隅棟
        tube('sm',[tuple(P(sd,1,t/6)+V((0,0,.14))) for t in range(7)],.2,cud); q=P(sd,1,0); box('on',tuple(q+V((0,0,.22))),(.4,.4,.45),gd,None,.05,(0,0,a+math.pi/4))
        tube('ek',[tuple(P(sd,-1+2*i/20,0)+V((0,0,-.12))) for i in range(21)],.13,gd,res=3); tube('ek2',[tuple(P(sd,-1+2*i/20,.05)+V((0,0,-.33))) for i in range(21)],.16,wh,res=3)
    o=meshobj('rf',vs,fs,cud); o.modifiers.new('s','SOLIDIFY').thickness=-.12; meshobj('rb',rv,rf,cu)
    # 軒裏
    fv=[];ff=[]
    for sd in range(4):
        b=len(fv); a=sd*math.pi/2
        for i in range(nu+1): p=P(sd,-1+2*i/nu,.02); fv.append((p.x,p.y,p.z-.3)); u=-1+2*i/nu; h=(a1 if sd%2==0 else b1); d=(b1 if sd%2==0 else a1); x,y=u*h,-d; fv.append((x*math.cos(a)-y*math.sin(a),x*math.sin(a)+y*math.cos(a),z0-.15))
        ff+=[(b+2*i,b+2*i+1,b+2*i+3,b+2*i+2) for i in range(nu)]
    meshobj('sof',fv,ff,wh)
def gable(cx,yf,z0,hw,h,depth,side=0,gold=True):
    "千鳥破風：三角の妻壁＋切妻屋根"
    e=empty('gb'); e.rotation_euler.z=side*math.pi/2; n=10; prof=[(hw*(1-t),h*(t+.28*t*(1-t)*-1)) for t in[i/n for i in range(n+1)]]
    pl=[(cx-x,z0+z) for x,z in prof]+[(cx+x,z0+z) for x,z in prof[::-1][1:]]
    plate('gw',[(cx+(x-cx)*.86,z0+(z-z0)*.88) for x,z in pl],-yf+.55,-yf+.9,wh,e,0)
    for sg in(-1,1):
        vs=[];fs=[]
        for x,z in prof: vs+=[(cx+sg*x,-yf-.35,z0+z+.12),(cx+sg*x,-yf+depth,z0+z+.12)]
        for i in range(n): fs.append((2*i,2*i+1,2*i+3,2*i+2))
        o=meshobj('gr',vs,fs,cud,e); o.modifiers.new('s','SOLIDIFY').thickness=.16
        for k in range(int(depth/.42)):
            tube('gt',[(cx+sg*x,-yf-.2+k*.42,z0+z+.2) for x,z in prof],.075,cu,e,False,res=2)
        tube('hf',[(cx+sg*x*.985,-yf-.4,z0+z-.1) for x,z in prof],.17,gd,e,res=3); tube('hf2',[(cx+sg*x*.93,-yf-.2,z0+z*.95-.28) for x,z in prof],.16,wh,e,res=3)
    cyl('gm',(cx,-yf-.45,z0+h+.3),(cx,-yf+depth,z0+h+.3),.24,cud,e); box('go',(cx,-yf-.5,z0+h+.5),(.7,.3,.9),gd,e,.08); box('gg',(cx,-yf-.3,z0+h-.75),(.9,.15,.8),gd,e,.1)
    if hw>4:
        for k in range(-3,4): box('gl',(cx+k*.72,-yf+.45,z0+h*.30),(.42,.15,1.15),wd if k%2 else bk,e)
        box('glb',(cx,-yf+.42,z0+h*.30-.75),(5.6,.2,.16),bk,e); box('gor',(cx,-yf+.42,z0+h*.55),(1.6,.12,.5),gd,e,.05)
def wall(a,b,z0,z1,m=wh,wn=6,wz=.52,wh_=1.35):
    frust(a,b,z0,a,b,z1,m,1)
    for sd in range(4):
        h=a if sd%2==0 else b; d=b if sd%2==0 else a; an=sd*math.pi/2; R=lambda x,y,z:(x*math.cos(an)-y*math.sin(an),x*math.sin(an)+y*math.cos(an),z)
        for i in range(wn):
            x=-h*.82+i*(1.64*h/(wn-1)); z=z0+(z1-z0)*wz
            for k in(-.42,.42): 
                box('w',R(x+k,-d-.02,z),(.62,.14,wh_),wd if (i*7+sd)%3 else bk,None,0,(0,0,an))
                for q in(-.16,0,.16): box('wb',R(x+k+q,-d-.12,z),(.05,.05,wh_),wh,None,0,(0,0,an))
        box('ln',R(0,-d-.03,z0+.45),(2*h,.12,.55),bk if m is wh else gd,None,0,(0,0,an)); 
# 石垣の台
frust(24,26,0,17.6,19.2,14,st,10,.55); 
wall(15.6,17,14,20.2,wn=7); roof(18.4,19.8,20.2,13.2,14.4,23.6,.9); gable(0,19.0,20.7,7.6,6.0,7.5,0); gable(0,17.6,20.7,6.6,5.2,7,1); gable(0,17.6,20.7,6.6,5.2,7,3)
wall(13,14.2,22.8,27.2,wn=6); roof(15.5,16.7,27.2,10.8,11.8,30.2,.8); gable(-6.2,15.9,27.5,3.4,2.9,5,0); gable(6.2,15.9,27.5,3.4,2.9,5,0)
wall(10.6,11.6,29.4,33.4,wn=5); roof(13,14,33.4,8.6,9.4,36.2,.8); gable(0,13.4,33.8,5.6,4.6,6,0); gable(0,12.4,33.8,5,4.2,5,1); gable(0,12.4,33.8,5,4.2,5,3)
wall(8.4,9.2,35.6,39.2,wn=4); roof(10.6,11.4,39.2,7.2,7.8,41.4,.75)
wall(6.8,7.4,41,46.2,bk,wn=4,wz=.66,wh_=1.7)
for sd in range(4):
    an=sd*math.pi/2; h,d=(6.8,7.4) if sd%2==0 else (7.4,6.8); R=lambda x,y,z:(x*math.cos(an)-y*math.sin(an),x*math.sin(an)+y*math.cos(an),z)
    for x in(-3.6,3.6): box('tg',R(x,-d-.06,42.4),(2.6,.12,1.0),gd,None,.12,(0,0,an)) # 金の浮き彫り（虎の代わりに無地の金板）
    for i in range(15): box('rl',R(-h-.6+i*(2*h+1.2)/14,-d-.75,43.7),(.1,.1,1.0),gd,None,0,(0,0,an))
    for z in(43.3,44.2): box('rl',R(0,-d-.75,z),(2*h+1.6,.13,.13),gd,None,0,(0,0,an))
    box('bl',R(0,-d-.45,43.15),(2*h+1.4,.9,.16),bk,None,0,(0,0,an))
roof(9.6,10.2,46.2,5.0,5.8,49.0,.95); gable(0,7.6,48.4,5.2,4.6,15.2,0); 
for y in(-7.6,7.6):
    tube('sh',[(0,y,53.3),(0,y*1.0,54.1),(0,y*.93,54.7),(0,y*.80,55.4)],.32,gd,radii=[1.2,1.3,.8,.25])
# 小天守台と周囲
frust(16,9,0,13.5,7,9,st,8,.5,(0,-31)); frust(150,2,0,149,1,4.2,st,4,.3,(-190,-52)); frust(150,2,0,149,1,4.2,st,4,.3,(196,-52))
for i in range(26):
    R=random.Random(i); x=R.choice([-1,1])*R.uniform(24,130); leafy('lf',(x,-44+R.uniform(-3,14),1 if abs(x)<44 else 3),R.uniform(2.2,4),R.uniform(4,7),2600,(.05,.085,.03),i,.22)
# ライトアップ
for x,y,t,p in((-26,-46,(0,-15,24),30000),(26,-46,(0,-15,24),30000),(0,-52,(0,-12,36),30000),(-44,-20,(-14,0,28),22000),(44,-20,(14,0,28),22000)): 
    l=bpy.data.lights.new('s','SPOT'); l.energy=p*1.7; l.spot_size=1.5; l.spot_blend=1; l.color=(1,.86,.64); l.shadow_soft_size=.6; o=link(bpy.data.objects.new('s',l)); o.location=(x,y,1.5); o.rotation_euler=(V(t)-V((x,y,1.5))).to_track_quat('-Z','Y').to_euler(); o.visible_glossy=False
# 本丸広場
pl=ptex('pl','concrete_pavement',2.6,wet=1,puddle=.44,tint=(.95,.88,.78)); poly_flat('gnd',[(-1500,-600),(1500,-600),(1500,1500),(-1500,1500)],0,pl)
Yr=-92
for x in(-21,-8.5,9.5,22): 
    lamp((x,Yr+17,0),5,style='post',power=700,col=(1,.8,.55),globe=.24)
LT=[]; tn=led('torog',(1,.40,.08),5); kk=mat('torob',(.03,.02,.015),.7)
for sx in(-1,1):
    for i in range(15): x=sx*(.9+i*1.75); y=Yr+15.5; box('tr',(x,y,.42),(.34,.34,.55),tn,None,.03); box('tr2',(x,y,.74),(.46,.46,.07),kk); box('tr3',(x,y,.08),(.4,.4,.14),kk)
    for i in range(6): area((sx*(2+i*4),Yr+14.8,1.3),(sx*(2+i*4),Yr+12,0),2.5,110,(1,.55,.22))
PK=[led('sk1',(1,.16,.36),9),led('sk2',(1,.42,.55),9),led('sk3',(1,.70,.62),9)]
for i,(x,y,h) in enumerate(((-12.6,Yr+21,8.8),(13.4,Yr+21,8.8),(-20,Yr+29,9.5),(20.5,Yr+29,9.5),(-27,Yr+38,10),(27,Yr+38,10),(-11.8,Yr+34,7.5),(12.2,Yr+34,7.5))): tree((x,y,0),h,140+i,leds=PK,ledn=7500,leds_r=.026,spread=.66,trunkled=0); area((x,y-3,.4),(x,y,6),1.5,900,(1,.36,.5))
CB_=[]
for a0,b0,z in((18.4,19.8,20.2),(15.5,16.7,27.2),(13,14,33.4),(10.6,11.4,39.2),(9.6,10.2,46.2)):
    pt=[(-a0+2*a0*i/24,-b0-.12,z-.1+.85*abs(-1+2*i/24)**3.2) for i in range(25)]; CB_+=along(pt,.55,[4,0])
bulbs('cb',CB_,bmats(.8),.085)
people([('Female_Adult_14',(-5.2,Yr+13,0),0,6),('Business_Male_01',(-4.3,Yr+13.3,0),0,18),('Female_Adult_12',(4.8,Yr+11,0),math.pi,10),('Male_Adult_17',(5.6,Yr+11.4,0),math.pi,22),('Female_Adult_05',(8.6,Yr+18,0),1.6,-10)])
B,H=wheelie((-.55,Yr,0),0,38,crank=1.15,lean=4,head=30)
cam=(.15,Yr-5.4,1.15); camera(cam,(.1,Yr,2.25),32); area((-2,Yr-4,4.2),(0,Yr,1.2),2.4,170,(1,.93,.85)); area((3,Yr+2.5,3.5),(0,Yr,1.3),1.2,130,(1,.8,.55))
save('d_castle',A1,A2)
