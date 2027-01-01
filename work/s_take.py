from su import *
s=reset(); sky_h(.8); haze(75,(.035,.040,.018)); palN()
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
        x=f(y)+u*1.86; h=.50+R.uniform(-.04,.05); B.beam((x+R.uniform(-.03,.03),y,.02),(x+u*.10+R.uniform(-.05,.05),y+R.uniform(-.05,.05),h),.022,.022,hz); y+=.022 if y<10 else .05
    for z in(.14,.40):
        K=[(f(q)+u*1.80,q,z) for q in[-9+i*1.2 for i in range(46)]]; [B.pole(p,q,.032,BM_,None,7,False) for p,q in zip(K,K[1:])]
B.done('kaki'); andon([(f(y)+u*1.38,y+(.9 if u>0 else 0),0) for u in(-1,1) for y in[-6.4+i*1.9 for i in range(26)][::3]],.36,.17,4.2,13)
# 竹あかり：切った竹の筒にろうそく。斜面いっぱいに並べる
tk=mat('tutu',(.30,.36,.12),.45,emit=(1,.50,.12),es=.22); hi=led('hono',(1,.50,.12),16); B=MB(); B2=MB(); n=0
for i in range(620):
    y=R.uniform(-5,48); u=R.choice([-1,1]); d=2.25+abs(R.gauss(0,1))*3.6; x=f(y)+u*d; z=.10+max(0,(d-2.1)/1.9*.25) if d<4 else .35+(d-4)/26*1.05; h=R.choice([.22,.30,.42,.56])
    B.pole((x,y,z-.05),(x,y,z+h),.055,tk,None,10,False); B2.pole((x,y,z+h-.06),(x,y,z+h+.035),.024,hi,.004,6)
    if i%14==0: q=point((x,y,z+h+.25),16,(1,.52,.18),.06); q.visible_glossy=False
B.done('tutu'); B2.done('hono')
for k in range(5): # 竹に穴を開けた大きな竹灯り
    for u in(-1,1):
        y=3+k*7.5+(2 if u>0 else 0); x=f(y)+u*2.05; B=MB(); h=1.5+.3*(k%2); B.pole((x,y,0),(x,y,h),.085,mat('tutu2',(.34,.38,.14),.4,emit=(1,.55,.16),es=.10),None,14); [B.pole((x+.082*math.cos(a),y+.082*math.sin(a),z),(x+.092*math.cos(a),y+.092*math.sin(a),z),r_,hi,None,8) for z,a,r_ in[(.25+i*.075,i*.72,.010+.008*(i%3==0)) for i in range(int((h-.35)/.075))]]; B.done('ana'); q=point((x-u*.3,y-.3,h*.6),20,(1,.58,.24),.1); q.visible_glossy=False
for i,y in enumerate(range(-4,56,4)):
    for u in(-1,1): spot((f(y)+u*2.7,y,.35),(f(y)+u*4.2,y+2.5,9),300,((.70,1,.36),(1,.74,.36))[(i+(u>0))%2],1.5)
people([('Female_Adult_12',(f(12)+.5,12,0),1.57,5),('Female_Adult_14',(f(12.4)-.2,12.4,0),1.57,20),('Male_Adult_17',(f(21)-.6,21,0),-1.57,14)])
H=human.Human('Male_Adult_10',hero=True); H.root.location=(-.12,1.2,0); H.root.rotation_euler.z=math.pi/2; H.up(); H.pose_from('m_walk_neutral',9)
WALK=dict(H=H,x=f,z=lambda y:0,y0=1.2)
cam=(.35,-4.2,1.25); camera(cam,(.15,14,4.2),23); area((1.3,-2.6,3.0),(-.1,1.2,1.2),1.2,32,(1,.86,.68))
save('s_take',A1,A2)
