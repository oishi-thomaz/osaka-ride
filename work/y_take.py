from wa import *
s=reset(); sky_dusk(.55); haze(75,(.035,.040,.018)); pal()
f=lambda y:1.9*math.sin(y*.052)*min(1,max(0,y)/14); ys=[-14+i*.8 for i in range(110)]
pv=ptex('pv','clean_asphalt',2.4,wet=1,puddle=.42,tint=(.62,.56,.50)); meshobj('rd',[(f(y)+x,y,0) for y in ys for x in(-1.55,1.55)],[(2*i,2*i+1,2*i+3,2*i+2) for i in range(len(ys)-1)],pv)
fg=forest('ochiba',(.030,.020,.010),(.10,.065,.025),5,.05)
for u in(-1,1): meshobj('gr',[(f(y)+u*x,y,z) for y in ys for x,z in((1.5,.0),(2.1,.10),(4,.35),(30,1.4))],[((4*i+j,4*i+j+1,4*i+5+j,4*i+4+j) if u>0 else (4*i+j,4*i+4+j,4*i+5+j,4*i+j+1)) for i in range(len(ys)-1) for j in range(3)],fg)
R=random.Random(7); L=[]
for i in range(620):
    y=R.uniform(-9,62); u=R.choice([-1,1]); d=2.35+abs(R.gauss(0,1))*4.5; L.append((f(y)+u*d,y))
bamboo(L,3,(12,18),150)
# 竹穂垣：細い穂を束ねた垣
B=MB(); hz=woodmat('hogaki',(.045,.026,.014),(.17,.105,.05),.8)
for u in(-1,1):
    y=-9.
    while y<46:
        x=f(y)+u*1.86; h=1.22+R.uniform(-.05,.09); B.beam((x+R.uniform(-.03,.03),y,.02),(x+u*.10+R.uniform(-.05,.05),y+R.uniform(-.05,.05),h),.022,.022,hz); y+=.022 if y<10 else .05
    for z in(.38,.92):
        K=[(f(q)+u*1.80,q,z) for q in[-9+i*1.2 for i in range(46)]]; [B.pole(p,q,.032,BM_,None,7,False) for p,q in zip(K,K[1:])]
B.done('kaki'); andon([(f(y)+u*1.38,y+(.9 if u>0 else 0),0) for u in(-1,1) for y in[-6.4+i*1.9 for i in range(26)]],.36,.17,4.2,13)
# 竹で編んだ光の球
gm=led('tama_g',(1,.70,.30),1.6); bs=mat('takeami',(.62,.44,.18),.5,emit=(1,.62,.22),es=.35); base=[]
c=MB(); 
for k in range(10):
    ax=V((R.gauss(0,1),R.gauss(0,1),R.gauss(0,1))).normalized(); a_=ax.orthogonal().normalized(); b_=ax.cross(a_); K=[a_*math.cos(i*.2618)+b_*math.sin(i*.2618) for i in range(25)]; [c.pole(p,q,.022,bs,None,5,False) for p,q in zip(K,K[1:])]
o=c.done('ball'); bpy.ops.mesh.primitive_uv_sphere_add(radius=.13,segments=12,ring_count=8); o2=bpy.context.object; o2.data.materials.append(led('tama_c',(1,.72,.36),12)); C=collect([o,o2],'balls')
for i in range(64):
    y=R.uniform(3.5,40); x=f(y)+R.gauss(0,1.9); z=R.uniform(4.4,9.5)+y*.03; inst(C,(x,y,z),R.uniform(0,6),R.uniform(.22,.58)); 
    if i%4==0: q=point((x,y,z),50,(1,.70,.34),.3); q.visible_glossy=False
for i,y in enumerate(range(-4,56,4)):
    for u in(-1,1): spot((f(y)+u*2.7,y,.35),(f(y)+u*4.2,y+2.5,9),520,((.62,1,.34),(1,.82,.40))[(i+(u>0))%2],1.5)
people([('Female_Adult_12',(f(12)+.5,12,0),1.57,5),('Female_Adult_14',(f(12.4)-.2,12.4,0),1.57,20),('Male_Adult_17',(f(21)-.6,21,0),-1.57,14)])
H=human.Human('Male_Adult_10',hero=True); H.root.location=(-.12,1.2,0); H.root.rotation_euler.z=math.pi/2; H.up(); H.pose_from('m_walk_neutral',9)
WALK=dict(H=H,x=f,z=lambda y:0,y0=1.2)
cam=(.35,-4.2,1.25); camera(cam,(.15,14,5.4),23); area((1.3,-2.6,3.0),(-.1,1.2,1.2),1.2,32,(1,.86,.68))
save('y_take',A1,A2)
