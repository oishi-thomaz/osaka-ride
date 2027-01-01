from su import *
s=reset(); sky_h(.95); haze(330,(.105,.050,.085)); palN(); soko()
pv=ptex('pv','clean_asphalt',2.8,wet=1,puddle=.42,tint=(.70,.62,.64)); poly_flat('rd',[(-5.4,-40),(5.4,-40),(5.4,170),(-5.4,170)],0,pv); gr=forest('sibaf',(.012,.020,.008),(.045,.065,.022),4,.04); poly_flat('siba',[(-120,-40),(120,-40),(120,200),(-120,200)],-.03,gr); B=MB(); [B.box((u*5.5,65,.06),(.2,210,.16),ST) for u in(-1,1)]; B.done()
L=[]; R=random.Random(2)
for i in range(15):
    y=-7+i*7.6
    for u in(-1,1): L.append((u*(6.9+R.uniform(-.3,.5)),y+R.uniform(-.8,.8)+(2 if u>0 else 0),0,R.uniform(8.2,9.6)))
sakuras(L,17000,.062,4); sakuras([(u*R.uniform(14,34),R.uniform(-4,110),0,R.uniform(7,10)) for u in(-1,1) for _ in range(20)],6000,.10,3)
for i,(x,y,z,h) in enumerate(L[:24]):
    u=1 if x>0 else -1; c=[(1,.86,.84),(1,.42,.62)][(i//2)%2]; spot((x-u*2.0,y-1.6,.2),(x-u*1.2,y+1,h*.8),900,c,1.9); spot((x+u*1.5,y+1.6,.2),(x,y,h*.8),520,c,1.9)
    if i<8: spot((x-u*3.2,y-3.4,.2),(x-u*2.5,y+.5,h*.72),420,(1,.82,.82),1.9)
W=wheel((-6,235,-22),.10,e=5.0); WH=[W]
S=[(4.55,3.2,'たこ焼',(.62,.03,.02)),(4.6,7.6,'焼そば',(.05,.09,.42)),(4.6,12.2,'りんご飴',(.60,.05,.16)),(4.6,17,'からあげ',(.62,.26,.02)),(4.6,22,'綿あめ',(.55,.12,.40)),(4.6,27.5,'甘酒',(.10,.30,.16))]; K=[yatai(x,y,-math.pi/2,t,c,i) for i,(x,y,t,c) in enumerate(S)]
RD=led('rcho',(1,.10,.05),2.0); PK=led('pcho',(1,.42,.50),2.4); Q=[]
for u in(-1,1):
    for k in range(9): a=(u*5.5,-6+k*8,4.1); b=(u*5.5,2+k*8,4.1); Q+=strings(a,b,9,.5,None,.19)
lamps(Q[::2],PK,.20,False); lamps(Q[1::2],RD,.20,False); B=MB(); [B.pole((u*5.55,-6+k*8,0),(u*5.55,-6+k*8,4.2),.045,BK,None,8) for u in(-1,1) for k in range(10)]; B.done()
[area((0,y,4.6),(0,y,0),5,120,(1,.52,.50)) for y in range(-4,60,8)]
petals_ground(-5.3,5.3,-6,46,0,15000,3); petals_ground(-12,12,-6,40,-.02,9000,4,.026)
P=[('Business_Male_01',K[0]),('Male_Adult_05',K[1]),('Female_Adult_15',K[2])]
people([(n,(p.x,p.y,0),math.pi,8) for n,p in P]+[('Female_Adult_14',(-1.7,7.5,0),-1.57,5),('Female_Adult_12',(-2.4,7.8,0),-1.57,20),('Male_Adult_17',(1.3,10.5,0),1.57,14),('Female_Adult_05',(2.0,10.7,0),1.57,3),('Business_Female_01',(-1.0,17,0),-1.57,24),('Male_Adult_02',(.6,22,0),1.57,12),('Business_Male_03',(-2.2,27,0),-1.57,8)])
H=human.Human('Male_Adult_10',hero=True); H.root.location=(-.45,.6,0); H.root.rotation_euler.z=math.pi/2; H.up(); H.pose_from('m_walk_neutral',9); WALK=dict(H=H,x=lambda y:-.33,z=lambda y:0,y0=.6)
cam=(.35,-4.6,1.4); camera(cam,(-.1,14,4.6),22); area((1.1,-2.9,3.1),(-.45,.6,1.2),1.2,40,(1,.84,.76))
save('s_sakura',A1,A2)
