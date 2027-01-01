from hi import *
s=reset(); sky_s(.95); haze(900,HZS); palN(); soko()
pv=ptex('pv','stone_pavers',2.4,wet=1,puddle=.42,tint=(.84,.80,.75)); poly_flat('hiroba',[(-60,-40),(60,-40),(60,21),(-60,21)],0,pv); gr=forest('sibaf',(.012,.022,.008),(.045,.080,.022),3,.05); [poly_flat('siba',[(u*13,-40),(u*90,-40),(u*90,260),(u*13,260)][::u],.03,gr) for u in(-1,1)]; poly_flat('oku',[(-13,112),(13,112),(13,260),(-13,260)],0,pv)
# 慰霊碑：はにわの家の形の大きなアーチ。両端が反り上がる
CC=hmat('hi_c',(.46,.44,.40),.72); B=MB(place(0,15,0)); n=26; D=6.2
def sec(y): k=(y/(D/2))**2; h=3.45+.95*k; w=2.55+.55*k; return h,w
def arc_(y,t,o): h,w=sec(y); a=math.pi*t; c=math.cos(a); q=max(0.,math.sin(a)); return V(((w+o)*(abs(c)**.82)*(1 if c>0 else -1),y,(h+o)*(q**.72)))
for o,fl in((.42,False),(0,True)): B.grid(lambda i,j,o=o:arc_(-D/2+D*j/8,i/n,o),n,8,CC,fl)
for y in(-D/2,D/2): B.add([arc_(y,i/n,o) for o in(0,.42) for i in range(n+1)],[((i,i+1,n+2+i,n+1+i) if y<0 else (n+1+i,n+2+i,i+1,i)) for i in range(n)],CC)
B.box((0,0,.16),(7.6,7.4,.32),ST); B.box((0,0,.40),(5.0,5.2,.18),ST); SGm=mat('sekihi',(.11,.115,.12),.22,coat=.4); B.box((0,-.2,1.02),(2.5,1.0,1.10),SGm); B.box((0,-.2,1.60),(2.7,1.15,.08),SGm); B.done('ireihi')
# 献花
R=random.Random(3); vs={i:([],[]) for i in range(4)}; cs=[(.85,.82,.74),(.85,.55,.06),(.80,.20,.32),(.62,.35,.70)]
for i in range(900):
    x=R.uniform(-3.1,3.1); y=11.2+R.uniform(-.5,.5); z=.34+.30*R.random()+.25*(1-abs(x)/3.2); k=R.choice([0,0,1,2,3]); v,f=vs[k]; m=len(v); t=R.uniform(0,1.5); r=R.uniform(.035,.065); v+=[(x+r*math.cos(t+j*1.2566),y-.03*j%.05,z+r*math.sin(t+j*1.2566)) for j in range(5)]; f.append(tuple(range(m,m+5)))
[meshobj('hanaK',v,f,mat(f'hanaK{k}',cs[k],.6,emit=cs[k],es=.05)) for k,(v,f) in vs.items()]; B=MB(); [B.box((x,11.5,.30),(.9,.9,.34),mat('hako',(.06,.09,.04),.8)) for x in(-2.7,-1.6,-.5,.6,1.7,2.8)]; B.done()
# 平和の池と灯
poly_flat('ike',[(-8.6,21),(8.6,21),(8.6,110),(-8.6,110)],-.10,water('ike_h',1.1,.012,(.006,.010,.014),.02)); B=MB(); [B.box((u*9.4,65,.10),(1.6,90,.44),ST) for u in(-1,1)]; [B.box((0,y,.10),(20,1.2,.44),ST) for y in(20.6,110.4)]
B.box((0,84,.9),(2.6,2.6,1.9),CC); [B.add([(u*1.3,82.6,1.7),(u*6.2,82.9,3.9),(u*6.2,85.1,3.9),(u*1.3,85.4,1.7),(u*1.3,82.6,1.2),(u*6.2,82.9,3.6),(u*6.2,85.1,3.6),(u*1.3,85.4,1.2)],[(0,1,2,3),(7,6,5,4),(0,4,5,1),(3,2,6,7),(1,5,6,2)][::1],CC) for u in(-1,1)]; B.done('tomosibi')
fm=[led('hono1',(1,.34,.05),16),led('hono2',(1,.62,.16),22)]; FLM=[]
for i in range(9): o=MB(); o.pole((0,0,0),(0,0,1.0+.5*(i%3)),.34-.02*i,fm[i%2],.02,8); q=o.done('hono'); q.location=(R.uniform(-.5,.5),84+R.uniform(-.4,.4),1.8); FLM.append((q,R.random()*6))
point((0,83,3.2),1500,(1,.52,.18),.4)
dome(place(0,300,1,0),True,False,7.); [leafy('kiD',(x,288+R.uniform(-4,4),0),5,9,1500,(.028,.054,.020),i,.5) for i,x in enumerate((-36,-28,28,37,46,-46))]
for u in(-1,1):
    for i in range(13): x,y=u*(15+R.uniform(0,3)+(i%2)*6),4+i*13+R.uniform(-2,2); leafy('kiP',(x,y,0),3.4,6.6,4200 if i<5 else 1700,(.030,.060,.022),i*2+u,.18 if i<5 else .34); spot((x-u*3,y-3.4,.3),(x,y,7),640,(1,.74,.38),1.7)
    for i in range(7): lamp((u*11.4,2+i*16,0),4.2,0,0,360,style='ball')
for x in(-3.6,3.6): spot((x,8.8,.3),(x*.5,15,3.6),900,(1,.78,.46),1.6)
q=point((0,15,2.6),260,(1,.70,.38),.3); q.visible_glossy=False; area((0,7,5),(0,11.4,.5),3,70,(1,.84,.62))
T=Terra(34.3925,132.4525,12); land(T,7000,45,cy=3400,zoff=-3,sea=False,hole=420); town(T,26000,near=400,zoff=-3,pt=1.3,power=1.6,rmax=6000,skip=lambda x,y:y<380 or abs(x)<34)
M=OSM('hi_dome',34.3925,132.4525,12); F=[facade('f1',lit=.6,power=1.7,shop=.8),facade('f2',lit=.56,power=1.7,cell=(3.2,3.8),glassy=.5,shop=.8,pal=[(.20,.20,.21),(.36,.34,.32),(.28,.27,.27)])]; buildings(M.polys('building'),F,mat('roof',(.16,.16,.175),.8),skip=lambda t,p,i:t.get('building')=='roof' or any(y<120 or abs(x)<30 and y<330 or math.hypot(x,y)<150 for x,y in p))
people([('Female_Adult_14',(-2.0,7.6,0),math.pi/2,-5),('Male_Adult_17',(-2.8,7.9,0),math.pi/2,-26),('Female_Adult_05',(3.2,8.0,0),math.pi/2,-12),('Business_Male_01',(7.4,14,0),-1.57,14)])
H=human.Human('Male_Adult_10',hero=True); H.root.location=(-1.0,-.4,0); H.root.rotation_euler.z=math.pi/2; H.up(); H.pose_from('m_walk_neutral',9); WALK=dict(H=H,x=lambda y:-.88,z=lambda y:0,y0=-.4)
cam=(.15,-5.6,1.5); camera(cam,(.05,15,3.1),25); area((1.3,-3.8,3.2),(-1.0,-.4,1.2),1.2,40,(1,.84,.66))
save('h_peace',A1,A2)
