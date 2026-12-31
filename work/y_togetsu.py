from wa import *
import lib
s=reset(); sky_dusk(); haze(1700,(.15,.085,.13)); pal()
B=MB(); KW=woodmat('kw2',(.13,.085,.05),(.42,.30,.18)); CN=mat('conc',(.36,.33,.29),.8); D=4.6; L=78
# 橋は x 方向。長さ155m・幅11m
B.box((0,0,D-.25),(2*L,11,.5),CN); [B.box((0,u*5.3,D-.55),(2*L,.45,.75),KW) for u in(-1,1)]; [B.box((0,q,D-.75),(2*L,.4,.6),CN) for q in(-2.6,0,2.6)]
for i in range(18):
    x=-L+4+i*(2*L-8)/17; [B.pole((x,y,-1.5),(x,y,D-1.0),.36,CN,None,12) for y in(-4.6,-1.5,1.5,4.6)]; B.box((x,0,D-1.15),(.75,11.4,.6),CN); B.box((x,0,D-2.6),(.4,10.4,.4),CN)
for u in(-1,1):
    n=int(2*L/2.0)
    for i in range(n+1): x=-L+i*2.; B.box((x,u*5.35,D+.62),(.22,.22,1.24),KW); B.box((x,u*5.35,D+1.27),(.27,.27,.07),BK)
    [B.box((0,u*5.35,D+h),(2*L,.10,.15),KW) for h in(.38,.72,1.06)]
B.done('togetsukyo'); as_=ptex('as','asphalt_02',3.5,wet=1,puddle=.45,tint=(.62,.62,.66)); rects('as',[(0,0,2*L,10.4,0)],D+.004,as_); rects('ln',[(0,u*3.1,2*L,.12,0) for u in(-1,1)],D+.008,mat('hakusen',(.62,.62,.60),.6))
wt=water('kawa',.38,.075,(.006,.014,.020),.05); poly_flat('kawa',[(-900,-900),(900,-900),(900,170),(-900,170)],0,wt)
# 橋の明かり：橋脚を下から照らす
for i in range(17):
    x=-L+8.3+i*(2*L-8)/17; spot((x,-9.5,.35),(x,-3,D-1.),1500,(1,.74,.42),2.4); 
    if i%2==0: spot((x,-7.5,.4),(x+2,-2,D),900,((.35,.45,1),(1,.72,.4))[i%4//2],2.4)
FL=led('ashi',(1,.70,.36),3.4); C=MB(); [C.box((-L+1+i*2.,-5.52,D+.18),(.10,.05,.16),FL) for i in range(int(L)-1)]; [C.box((-L+1+i*2.,5.22,D+.18),(.10,.05,.16),FL) for i in range(int(L)-1)]; C.done('fl')
for i in range(0,L,6): 
    for u in(-1,1): q=point((-L+3+i*2,u*4.7,D+.7),26,(1,.72,.40),.1); q.visible_glossy=False
# 嵐山：ライトアップされた山肌
fa=forest('arashi',(.020,.024,.012),(.13,.050,.014),.12,5); P=[(x,430+30*math.sin(x*.012),175+55*math.sin(x*.0052+1.35)+18*math.sin(x*.021)+7*math.sin(x*.05)) for x in range(-760,1361,30)]; mountain(P,fa,back=270,rough=1.3)
R=random.Random(9); src=[]
for k in range(9):
    pre=set(bpy.data.objects); maple((0,0,0),9,700+k,[0,1,2,0,3,1,2,0,1][k],7000,.30,glow_=.13) if k<7 else leafy('sg',(0,0,0),3.2,6,2600,(.05,.085,.03),k,.32); src.append(collect([o for o in bpy.data.objects if o not in pre],f's{k}'))
def zm(x,y): # 山の面の高さを拾う
    h=bpy.context.scene.ray_cast(bpy.context.view_layer.depsgraph,V((x,y,600)),V((0,0,-1))); return h[1].z if h[0] else 0
bpy.context.view_layer.update(); c=0
for i in range(4600):
    x=R.uniform(-240,620); y=168+R.random()**1.2*230; inst(src[R.randrange(9)],(x,y,zm(x,y)-.5),R.uniform(0,6),R.uniform(1.5,2.5)); c+=1
for x,y,t,p,col in((-70,150,(-95,250,75),260000,(1,.62,.30)),(-20,150,(-20,255,80),260000,(1,.70,.40)),(40,150,(50,255,80),250000,(.30,.42,1)),(95,150,(115,250,72),240000,(.55,.35,1)),(-135,150,(-160,250,70),220000,(.35,.75,.5)),(150,150,(175,250,65),200000,(1,.6,.3)),(10,150,(10,215,30),90000,(1,.62,.32)),(-90,150,(-90,215,30),90000,(1,.62,.32)),(90,150,(90,215,30),90000,(.5,.5,1))): spot((x+90,y,2),(t[0]+90,t[1],t[2]),p*4.2,col,1.15,1,2)
# 対岸の並木と旅館の灯り
for i in range(80): x=-230+i*10+R.uniform(-3,3); inst(src[R.choice([0,1,3,5,7])],(x,160+R.uniform(-4,5),1.2),R.uniform(0,6),R.uniform(.7,1.05))
C=MB()
for i in range(26):
    x=-190+i*27+R.uniform(-5,5); C.T=place(x,164,1); w=R.uniform(9,15); C.box((0,3,3.2),(w,7,6.4),SG_); [C.box((-w/2+(q+.5)*w/6,-.55,h),(w/6-.35,.1,1.5),GLOWW) for q in range(6) for h in(1.8,4.8)]; irimoya(C,w/2+1.3,5.2,6.4,w/2-1.5,2.4,7.6,9.4,.4,pitch=.8)
C.done('ryokan'); B2=MB(); B2.box((0,160,.4),(900,9,2.2),mat('gogan',(.12,.11,.10),.9)); B2.done()
bulbs('ta',[(-230+i*3.4,155.4,2.4,[0,4][i%2]) for i in range(230)],bmats(1.3),.30)
# 堰の白い波
rocks([(R.uniform(-40,40),-46+R.uniform(-6,3),-.1,R.uniform(.3,.9)) for _ in range(120)],4)
people([('Female_Adult_14',(-9,-4.2,D),0,5),('Female_Adult_12',(-9.6,-4.6,D),0,20),('Male_Adult_17',(16,-4.3,D),math.pi,10),('Business_Male_01',(21,-4.5,D),0,18),('Female_Adult_05',(34,-4.4,D),math.pi,8)]); car((26,1.4,D),math.pi,(.02,.02,.022),'taxi'); car((-34,-1.4,D),0,(.5,.51,.53))
hero_ride((-4.4,-3.75,D),0,crank=1.1,tilt=.01); lib.FOLLOW.append(spot((-9,-11,D+4.5),(-4.4,-3.75,D+1),2600,(1,.86,.66),.5)); lib.FOLLOW.append(spot((-1,-10,D+4),(-4.4,-3.75,D+1),1500,(1,.80,.6),.5))

cam=(-13.2,-12.4,8.15); camera(cam,(9,11.5,10.9),24)
save('y_togetsu',A1,A2)
