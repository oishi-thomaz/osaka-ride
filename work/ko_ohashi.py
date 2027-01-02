from ko import *
s=reset(); sky_k(1.); haze(6500,HZK,1.6); palN()
# 神戸大橋：ポートアイランド側から。赤い二層の中路アーチ、支間217m
T=Terra(34.6735,135.1990,-22); ZO=-2.4; land(T,7600,42,cy=3200,zoff=ZO,sea=False,hole=200); town(T,40000,near=420,zoff=ZO,pt=1.5,power=1.6,rmax=7000,skip=lambda x,y:y<330)
poly_flat('umi',[(-3000,12),(3000,12),(3000,1300),(-3000,1300)],-1.9,water('umiO',.42,.07,(.005,.012,.022),.04))
RD=mat('hred',(.56,.030,.020),.42,coat=.25,emit=(1,.04,.02),es=.16); DK=mat('hdk',(.20,.035,.03),.6); C=hmat('hcon',(.42,.40,.38)); W=7.4; L=108.5; Z1,Z2=17.,24.5
# 橋の軸は左手前から右奥へ。局所 x が橋の長さ方向
M_=place(14,205,0,math.radians(40)); B=MB(M_); up=lambda x:Z1-6+50*(1-(x/L)**2); lo=lambda x:up(x)-(3.4+2.4*(x/L)**2)
n=36; xs=[-L+2*L*i/n for i in range(n+1)]
for v in(-W,W):
    for i,(a,b) in enumerate(zip(xs,xs[1:])):
        B.beam((a,v,up(a)),(b,v,up(b)),1.0,1.1,RD); B.beam((a,v,lo(a)),(b,v,lo(b)),.9,.9,RD); B.beam((a,v,up(a)),(a,v,lo(a)),.5,.5,RD); B.beam((a,v,lo(a)),(b,v,up(b)) if i%2 else (b,v,lo(b)),.5,.5,RD) if i%2 else B.beam((a,v,up(a)),(b,v,lo(b)),.5,.5,RD)
        if lo(a)>Z2: B.pole((a,v,Z2),(a,v,lo(a)),.16,RD,None,8)
for i,a in enumerate(xs):
    if up(a)>Z2+6.5: B.beam((a,-W,up(a)),(a,W,up(a)),.5,.5,RD); (B.beam((a,-W,up(a)),(xs[i+1],W,up(xs[i+1])),.3,.3,RD),B.beam((a,W,up(a)),(xs[i+1],-W,up(xs[i+1])),.3,.3,RD)) if i<n and up(xs[i+1])>Z2+6.5 else None
for z in(Z1,Z2):
    for v in(-W,W): B.box((0,v,z),(2*L+240,.7,1.3),RD); B.box((0,v*1.02,z+1.3),(2*L+240,.12,.10),RD)
    B.box((0,0,z+.25),(2*L+240,2*W,.4),DK); B.box((0,-W-.42,z-.1),(2*L+240,.08,.16),led('hln',(1,.72,.42),6))
for i in range(-30,31): x=i*7.6; [B.beam((x,v,Z1),(x+3.8*(1 if i%2 else -1),v,Z2),.4,.4,RD) for v in(-W,W)]; [B.beam((x,v,Z1),(x,v,Z2),.34,.34,RD) for v in(-W,W)]
for x in(-L-4,L+4): [B.box((x,v,5.5),(7,5.5,15),C) for v in(-W,W)]; B.box((x,0,13.6),(8,22,2.6),C)
for x in(-L-60,-L-112,L+60,L+112): B.box((x,0,7),(4,14,17),C)
B.done('ohashi'); [bulbs(f'hl{z}',[tuple(M_@V((i*13.,v,z+4.6))) for i in range(-16,17) for v in(-W*.9,)] and [(*(M_@V((i*13.,-W*.9,z+4.0))),4) for i in range(-16,17)],bmats(1.5),.34) for z in(Z1,Z2)]
CRS=[]
for i in range(16): z=Z2 if i%2 else Z1; o=empty('kr',(0,0,0)); b=MB(); b.box((0,0,1.0),(4.6,1.9,1.5),mat('hcar',(.12,.12,.14),.3,coat=.5)); [b.box((2.32,v,.8),(.05,.4,.3),led('hdl',(1,.93,.78),26)) for v in(-.6,.6)]; [b.box((-2.32,v,.9),(.05,.4,.3),led('tll',(1,.03,.01),16)) for v in(-.6,.6)]; b.done('kr',parent=o); CRS.append((o,-150+i*19.,-4.4 if i%4<2 else 3.,z+.5,1 if i%4<2 else -1))
def cars_at(t,v=17.):
    for o,x0,y0,z,d in CRS: x=(x0+150+d*v*t)%300-150; o.location=M_@V((x,y0,z)); o.rotation_euler.z=math.radians(40)+(0 if d>0 else math.pi)
cars_at(0)
for x in(-95,-62,-30,0,30,62,95):
    for v in(-1,1): spot(M_@V((x,v*19,0)),M_@V((x*.9,v*7.4,up(x)*.8)),26000,(1,.16,.09),1.1)
for x in(-L-3,L+3): # 空へのびる光の柱
    for v in(-1,1):
        g=G('beamK'); tc=g.n('ShaderNodeTexCoord'); sp=g.n('ShaderNodeSeparateXYZ'); g.t.links.new(tc.outputs['Object'],sp.inputs[0]); g.set('Base Color',(0,0,0,1)); g.set('Emission Color',(.30,.52,1,1)); g.set('Emission Strength',.9); lw=g.n('ShaderNodeLayerWeight'); lw.inputs[0].default_value=.3; g.put(g.b.inputs['Alpha'],g.m2('MULTIPLY',g.m2('SUBTRACT',1,lw.outputs['Facing']),g.m2('MULTIPLY',.16,g.m2('MAXIMUM',0.,g.m2('SUBTRACT',1,g.m2('DIVIDE',sp.outputs[2],330.)))))); m=finish(g); m.cycles.emission_sampling='NONE'; B=MB(); p=M_@V((x,v*9,14)); B.pole(tuple(p),(p.x+v*12,p.y,340),1.0,m,7.,14); o=B.done('beam')
# 手前：北公園の芝と手すり、並んだベンチ
pv=ptex('pv','stone_pavers',2.2,wet=1,puddle=.42,tint=(.78,.74,.72)); poly_flat('path',[(-200,-60),(200,-60),(200,11.6),(-200,11.6)],.02,pv); B=MB(); B.box((0,11.9,-.9),(400,.7,2.0),ST); B.box((0,11.8,.2),(400,.5,.3),ST); [B.box((0,11.8,z),(400,.05,.05),BK) for z in(.62,1.05)]; [B.box((-45+i*1.5,11.8,.7),(.06,.06,.8),BK) for i in range(61)]; B.done('gogan')
for x in(-9,9.5): lamp((x,9.6,.03),4.3,0,0,260,style='ball')
andon([(x,10.9,.03) for x in[-15+i*1.5 for i in range(21)]],.42,.21,4.5,12)
SHIP=empty('fune',(-30,62,-1.9)); SHIP.rotation_euler.z=.15; B=MB(); wh=mat('few',(.78,.78,.78),.4,emit=(1,.9,.8),es=.14); g_=led('feg',(1,.70,.38),3.0); B.box((0,0,1.2),(26,6.4,2.4),wh); B.add([(13,-3.2,0),(13,3.2,0),(13,3.2,2.4),(13,-3.2,2.4),(18,0,3)],[(0,1,4),(1,2,4),(2,3,4),(3,0,4)],wh); B.box((-1,0,3.6),(21,6,2.4),wh); B.box((2,0,5.8),(12,5,2),wh); [B.box((-1,u*3.05,3.7),(19,.1,1.0),g_) for u in(-1,1)]; B.done('fune',parent=SHIP)
people([('Female_Adult_14',(3.4,9.9,.03),math.pi/2,-5),('Male_Adult_17',(4.05,10.0,.03),math.pi/2+.1,-26)])
hero_ride((-1.5,1.0,.03),math.pi/2-.02,crank=1.2)
cam=(-.5,-6.6,1.5); camera(cam,(0,70,15.5),25); area((1.,-3.6,3.6),(-1.5,1.0,1.1),2,70,(1,.80,.70)); lib.CAMS[-1]['o'].data.clip_end=60000
save('ko_ohashi',A1,A2)
