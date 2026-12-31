from wa import *
s=reset(); sky_dusk(.8); haze(260,(.09,.045,.05)); pal(); soko()
pv=ptex('pv','stone_pavers',1.7,wet=1,puddle=.44,tint=(.74,.69,.65)); poly_flat('rd',[(-1.7,-20),(1.7,-20),(1.7,120),(-1.7,120)],0,pv)
row(-9,70,-1.62,-1,41,4.0,5.6,dark=True,hv=.8,lit=True,ed2=.72,ed1=.55,signs=['おでん','串','地酒','鍋','先斗町']); row(-9,70,1.62,1,57,4.0,5.6,dark=True,hv=.8,lit=True,ed2=.72,ed1=.55,signs=['京野菜','湯葉','鴨','すし','お茶'])
row(-17,-9.2,-1.62,-1,81,4,5.4,dark=True,hv=.8,lit=True,ed2=.72,ed1=.55,signs=['串','鍋']); row(-17,-9.2,1.62,1,83,4,5.4,dark=True,hv=.8,lit=True,ed2=.72,ed1=.55,signs=['お茶','鴨'])
R=random.Random(3); T=['おでん','鳥','京の味','地酒','湯どうふ','かも','季節料理','葛','すし','月','花']
for i in range(26): # 軒下の提灯をにぎやかに
    u=R.choice([-1,1]); y=-3.2+i*1.35; red=R.random()<.55; lantern((u*R.uniform(.95,1.25),y,R.uniform(2.25,3.0)),R.uniform(.75,1.35),None if red and R.random()<.5 else T[i%len(T)],red=red,e=2.8,light=20 if i%2==0 else 0)
gl=led('kanban',(1,.80,.55),1.9); gr=led('kanban2',(.95,.10,.03),2.2); wt=mat('sumi_t',(.015,.012,.012),.6)
for i in range(18): # 突き出しの行灯看板
    u=-1 if i%2 else 1; y=-1.0+i*1.9; z=R.uniform(3.1,4.1); w,h=.42,R.uniform(.9,1.25); B=MB(place(u*.86,y,z)); B.box((0,0,0),(w,.16,h),gl if i%3 else gr); 
    for a_ in(-1,1): B.box((a_*w/2,0,0),(.03,.19,h+.04),WD); B.box((0,0,a_*h/2),(w+.05,.19,.03),WD)
    B.box((u*.45,0,h*.3),(.6,.03,.03),BK); B.done(); t=T[(i*5+2)%len(T)][:4]; text(t,min(.27,h/(len(t)+.6)),(u*.86,y-.085,z),wt if i%3 else led('ltw',(1,.9,.8),4),depth=.002,vertical=True,font=SERIF)
andon([(u*1.42,y,0) for u in(-1,1) for y in range(-3,44,4)],.42,.20,light=12)
for y in range(-5,44,6): area((0,y,5.4),(0,y,0),1.8,40,(1,.60,.32))
for i in range(5): B=MB(); B.pipe([(-1.7+3.4*k/8,2+i*8+.3*math.sin(k),5.6-.35*4*(k/8)*(1-k/8)) for k in range(9)],.012,BK,4); B.done('wire')
people([('Female_Adult_14',(.45,5.6,0),1.57,5),('Female_Adult_12',(-.2,10,0),-1.57,14),('Business_Male_01',(.55,14.5,0),-1.57,20),('Male_Adult_02',(-.5,18,0),1.57,8),('Female_Adult_05',(.2,24,0),1.57,18)])
H=human.Human('Male_Adult_10',hero=True); H.root.location=(-.28,.4,0); H.root.rotation_euler.z=math.pi/2; H.up(); H.pose_from('m_walk_neutral',9)
WALK=dict(H=H,x=lambda y:0,z=lambda y:0,y0=.4)
cam=(.28,-3.9,1.42); camera(cam,(.0,14,3.35),25); area((.9,-2.9,3.0),(-.28,.4,1.2),1.2,30,(1,.86,.72))
save('y_ponto',A1,A2)
