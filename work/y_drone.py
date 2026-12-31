from wa import *
from PIL import Image,ImageDraw,ImageFont
import numpy as np,cv2
s=reset(); world(top=(.004,.014,.055),hor=(.13,.075,.13),low=(.06,.05,.08)); haze(5200,(.075,.050,.085)); pal()
# 鴨川の西岸から東の大文字山を見る（+Y が東）
M=OSM('ky_kamo',35.0215,135.7702,90); P=list(M.polys('building')); F=[facade('f1',lit=.62,power=2.4,warm=(1,.66,.32)),facade('f2',lit=.6,power=2.2,cell=(3.2,3.6),warm=(1,.66,.32),pal=[(.30,.27,.23),(.2,.19,.18),(.36,.33,.28)])]; RF=mat('kawara_y',(.05,.052,.06),.5)
R=random.Random(3); buildings(P,F,RF,skip=lambda t,p,i:min(y for x,y in p)<96,hfun=lambda t,p,i:min(17,height(t,p,i))); bl=[]
for i in range(1500):
    x=R.uniform(-900,900); y=R.uniform(100,900); w,d=R.uniform(7,18),R.uniform(7,16); h=R.choice([6,7,7,8,9,12,16]); bl.append(({'height':str(h)},[(x,y),(x+w,y),(x+w,y+d),(x,y+d)],i*37+3))
buildings(bl,F,RF)
wt=water('mizu',.35,.05,(.006,.012,.020),.05); poly_flat('kawa',[(-900,9),(900,9),(900,78),(-900,78)],-1.4,wt); 
E1=mat('tuti',(.05,.042,.026),.95); poly_flat('gnd',[(-900,-60),(900,-60),(900,9.4),(-900,9.4)],-.02,E1); poly_flat('far',[(-3000,78),(3000,78),(3000,3000),(-3000,3000)],-.6,mat('far',(.03,.03,.028),.9),1.0)
pv=ptex('pv','stone_pavers',2.2,wet=1,puddle=.46,tint=(.82,.76,.70)); poly_flat('path',[(-200,-2.6),(200,-2.6),(200,4.6),(-200,4.6)],.02,pv); rocks([(x,8.6+R.uniform(-.5,.7),-.7,R.uniform(.5,1.0)) for x in[-40+i*.62 for i in range(130)]],5); 
# 飛び石
# 対岸：石積みの護岸・並木・灯り・床の灯り
B=MB(); B.box((0,79.5,.4),(1800,3,3.4),ST)
for i in range(60): x=-300+i*10; B.box((x,84,3.8),(.12,.12,5),BK); B.box((x,84,6.4),(.5,.5,.6),led('dor',(1,.66,.32),14))
for i in range(26):
    x=-170+i*13.5+R.uniform(-2,2); B.T=place(x,92,1.4); w=R.uniform(9,12); B.box((0,3,3),(w,7,6),SG_ if i%2 else WD); [B.box((-w/2+(q+.5)*w/6,-.55,h),(w/6-.3,.1,1.5),GLOWW) for q in range(6) for h in(1.7,4.4)]; irimoya(B,w/2+1.2,5,6,w/2-1.5,2.3,7.2,8.8,.35,pitch=.8); B.T=Matrix()
B.done('tai'); src=[]
for k in range(6):
    pre=set(bpy.data.objects); maple((0,0,0),8,900+k,[0,1,2,0,3,1][k],6000,.24,glow_=.16); src.append(collect([o for o in bpy.data.objects if o not in pre],f'd{k}'))
for i in range(70): x=-330+i*9.5+R.uniform(-3,3); inst(src[R.randrange(6)],(x,87+R.uniform(-2,2),1.3),R.uniform(0,6),R.uniform(.7,1.1)); 
for i in range(18): x=-160+i*19; spot((x,81.5,2.2),(x+2,88,7),2600,(1,.66,.34),2.2)
bulbs('kt',[(R.uniform(-900,900),R.uniform(100,1100),R.uniform(3,14),R.choice([0,0,4,4,2])) for _ in range(1500)],bmats(1.2),.55)
# 大文字山と東山
ft=forest('yama',(.012,.014,.012),(.050,.032,.020),.035,10); zz=lambda x:215+165*math.exp(-((x-95)/330)**2)+40*math.sin(x*.006+.8)+14*math.sin(x*.021); mountain([(x,1650,zz(x)) for x in range(-2200,2201,40)],ft,back=520,rough=1.6)
bpy.context.view_layer.update(); dg=bpy.context.view_layer.depsgraph; sc_=bpy.context.scene; cx,cz=112,232; FI=[led('hi1',(1,.15,.012),17),led('hi2',(1,.26,.03),19)]; L=[]
def hit(x,z):
    o=V((-.35,-6.4,1.6)); d=(V((x,1500,z))-o).normalized(); h=sc_.ray_cast(dg,o+d*1005,d); return h[1]-d*6 if h[0] else V((x,1500,z))
S=1.05; ST_=[[(-52,14),(50,22)],[(4,58),(0,20),(-18,-14),(-62,-46)],[(0,20),(22,-12),(70,-44)]]
for K in ST_:
    for (a,b),(c,d) in zip(K,K[1:]):
        n=max(2,int(math.hypot(c-a,d-b)/4.6))
        for i in range(n+1): p=hit(cx+S*(a+(c-a)*i/n),cz+S*(b+(d-b)*i/n)); L.append((p.x,p.y,p.z,R.randrange(2))); L.append((p.x+R.uniform(-1.5,1.5),p.y,p.z+R.uniform(1,3.4),R.randrange(2)))
bulbs('daimonji',L,FI,1.75); q=point((cx,1395,cz+20),2.6e6,(1,.33,.07),14); q.visible_glossy=False
# ドローン：舞妓さん（俺の描き下ろしの線）→ 京都
def poly(P,step=8.5): 
    o=[]
    for a,b in zip(P,P[1:]):
        n=max(1,round(math.dist(a,b)/step)); o+=[(a[0]+(b[0]-a[0])*i/n,a[1]+(b[1]-a[1])*i/n) for i in range(n)]
    return o+[P[-1]]
def smooth(P,n=10):
    Q=[P[0]]+list(P)+[P[-1]]; o=[]
    for i in range(1,len(Q)-2):
        p0,p1,p2,p3=[np.array(q,float) for q in Q[i-1:i+3]]
        for k in range(n): t=k/n; o.append(tuple(.5*((2*p1)+(p2-p0)*t+(2*p0-5*p1+4*p2-p3)*t*t+(3*p1-p0-3*p2+p3)*t**3)))
    return o+[tuple(P[-1])]
arc=lambda x,y,rx,ry,a,b,n=40:[(x+rx*math.cos(math.radians(a+(b-a)*i/n)),y+ry*math.sin(math.radians(a+(b-a)*i/n))) for i in range(n+1)]
RED,PUR,BLU,GLD,WHT=0,1,2,3,4; MK=[]
def add(P,c,step=8.5,sm=False): MK.extend([(x,y,c) for x,y in poly(smooth(P) if sm else P,step)])
# 傘（後ろの大きな蛇の目）
add(arc(28,50,205,205,-28,208,90),RED,9); add(arc(28,50,150,150,-14,194,70),RED,10); add(arc(28,50,132,132,-10,190,64),GLD,11)
for a in range(-20,201,20): c,s_=math.cos(math.radians(a)),math.sin(math.radians(a)); add([(28+156*c,50+156*s_),(28+200*c,50+200*s_)],RED,11)
# 日本髪
add([(-49,34),(-80,40),(-100,66),(-94,100),(-66,120),(-46,134),(-34,160),(-10,180),(16,180),(42,162),(54,136),(74,120),(102,100),(108,66),(88,40),(55,34)],PUR,7.5,True)
add([(-47,60),(-40,92),(-20,112),(4,118),(28,112),(47,92),(53,60)],PUR,7.5,True); add([(-38,94),(-54,110),(-66,119)],PUR,8,True); add([(45,94),(62,110),(74,119)],PUR,8,True); add([(-22,136),(-6,146),(14,146),(30,136)],RED,7,True); add([(-18,130),(-4,138),(12,138),(26,130)],RED,7,True)
add([(-49,34),(-62,56),(-64,84)],PUR,9,True); add([(55,34),(69,56),(71,84)],PUR,9,True)
# 顔・目・口
add([(-46,60),(-46,28),(-34,-2),(-12,-22),(4,-26),(22,-20),(44,0),(52,28),(52,58)],WHT,7.5,True); add(arc(-19,34,11,6,200,340,8),BLU,6); add(arc(27,34,11,6,200,340,8),BLU,6); add(arc(-19,52,13,6,30,150,6),PUR,7); add(arc(27,52,13,6,30,150,6),PUR,7); add([(4,18),(1,8),(6,7)],WHT,6); add([(-5,-6),(0,-3.4),(4,-4.6),(8,-3.4),(13,-6),(8,-10),(4,-11),(0,-10),(-5,-6)],RED,3.4)
# かんざし：花と下がり
for (x,y,r) in((-88,118,15),(-66,140,12),(-108,92,12)): 
    for k in range(5): add(arc(x+r*.62*math.cos(k*1.2566),y+r*.62*math.sin(k*1.2566),r*.42,r*.42,0,300,6),RED if r>10 else GLD,5)
for k in range(4): add([(-116+k*9,78-k*3),(-118+k*9,22-k*5)],GLD,8)
add([(92,118),(118,136)],GLD,7); add(arc(125,141,8,8,0,360,9),GLD,6)
# 首・襟・着物
add([(-14,-24),(-18,-52),(-44,-72)],WHT,8,True); add([(24,-22),(30,-50),(54,-70)],WHT,8,True); add([(-46,-70),(-10,-104),(10,-136)],RED,8); add([(58,-68),(22,-100),(-12,-140)],RED,8); add([(-58,-74),(-22,-112),(-2,-142)],GLD,8); add([(70,-72),(34,-108),(12,-142)],GLD,8)
add([(-58,-72),(-104,-92),(-132,-130),(-146,-190),(-150,-232)],BLU,8,True); add([(70,-70),(116,-90),(142,-130),(154,-190),(158,-232)],BLU,8,True); add([(-78,-150),(-84,-190),(-92,-232)],BLU,9); add([(88,-150),(94,-190),(100,-232)],BLU,9)
for z in(-158,-200): add([(-74,z),(4,z-7),(84,z)],GLD,8.5,True)
add([(-76,-179),(4,-186),(86,-179)],RED,9,True)
for (x,y,r,c) in((-116,-150,15,RED),(-122,-204,13,GLD),(122,-146,14,GLD),(130,-200,15,RED),(-104,-112,9,WHT),(106,-110,9,WHT)):
    for k in range(5): add(arc(x+r*.6*math.cos(k*1.2566+.3),y+r*.6*math.sin(k*1.2566+.3),r*.42,r*.42,0,300,6),c,5.5)
MK=[(x*.98,y*.98+6,c) for x,y,c in MK]
# 文字の「京都」
im=Image.new('L',(1500,760),0); ImageDraw.Draw(im).text((750,380),'京都',font=ImageFont.truetype(SERIF,650,index=0),fill=255,anchor='mm'); A=np.array(im); KT=[]
def outl(img,st_,c,sc=.31,mn=60):
    for q in cv2.findContours(img,cv2.RETR_CCOMP,cv2.CHAIN_APPROX_NONE)[0]:
        q=q[:,0,:].astype(float); q=np.r_[q,q[:1]]; sl=np.r_[0,np.cumsum(np.hypot(*np.diff(q,axis=0).T))]
        if sl[-1]<mn: continue
        for u in np.arange(0,sl[-1]-st_*.4,st_): x,y=np.interp(u,sl,q[:,0]),np.interp(u,sl,q[:,1]); KT.append(((x-750)*sc,-(y-380)*sc,c if c!=9 else (RED if x<750 else GLD)))
outl((A>128).astype('uint8'),19,9); outl(cv2.erode((A>128).astype('uint8'),np.ones((25,25))),24,WHT)
for ex,ez,er,c in((-205,118,24,RED),(214,112,26,GLD),(-218,-92,18,GLD),(226,-86,20,RED),(6,152,20,RED)): # 紅葉
    P=[(ex+er*(1. if i%2==0 else .42)*math.cos(math.radians(90+i*25.7)),ez+er*(1. if i%2==0 else .42)*math.sin(math.radians(90+i*25.7))) for i in range(-5,6)]; KT+=[(x,y,c) for x,y in poly(P+[(ex,ez-er*.9)],5.5)]
N=max(len(MK),len(KT)); rr=random.Random(1); 
def pad(L,sp): return L+[(sp*rr.uniform(-1.35,1.35),sp*rr.uniform(-.9,.95),rr.choice([RED,GLD,WHT])) for _ in range(N-len(L))]
KT=pad(KT,205); MK=pad(MK,235); MK.sort(key=lambda p:p[0]); KT.sort(key=lambda p:p[0]); print('drones',N)
D=640; CZ=352; dm=[led('d0',(1,.03,.05),19),led('d1',(.40,.10,1),20),led('d2',(.03,.26,1),21),led('d3',(1,.42,.05),17),led('d4',(1,.80,.70),17)]; use=KT if os.environ.get('DR')=='kyoto' else MK
SM=1.0; pos=lambda p:(p[0]*SM,D,CZ+p[1]*SM); o=bulbs('drones',[(*pos(p),p[2]) for p in use],dm,1.55); DRONE=dict(o=o,A=MK,B=KT,D=D,CZ=CZ,SM=SM)
a=area((0,150,150),(0,0,0),160,42000,(1,.50,.42)); a.visible_glossy=False
for x in(-24,-12,11,24): B=MB(place(x,5.2,0)); B.pole((0,0,0),(0,0,2.9),.05,BK); B.box((0,0,3.1),(.30,.30,.46),led('gt_l',(1,.66,.32),7)); B.box((0,0,3.36),(.46,.46,.06),BK); B.done(); q=point((x,4.6,2.7),120,(1,.66,.34),.15); q.visible_glossy=False
andon([(x,4.9,.03) for x in[-15+i*1.5 for i in range(21)]],.42,.21,4.5,14); leaves_ground(-6,6,-6,4,.03,330,5); maple((5.4,6.6,-.2),7.4,951,0,13000,.085,light=(-1.4,-2.4,420)); 
people([('Female_Adult_14',(3.2,3.6,.03),math.pi/2,-5),('Female_Adult_12',(3.95,3.7,.03),math.pi/2+.1,-26)])
hero_ride((-1.35,.2,.03),math.pi/2,crank=1.2)
cam=(-.35,-6.4,1.6); camera(cam,(0,60,16.8),28); area((1.5,-4.4,3.6),(-1.35,.2,1.1),2,75,(1,.80,.74))
save('y_drone',A1,A2)
