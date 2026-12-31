from wa import *
s=reset(); sky_dusk(); haze(1100,(.15,.085,.13)); pal(); soko()
VT=mat('shu3',(.66,.058,.016),.36,coat=.4); B=MB()
# 大鳥居：高さ24.4m、笠木33.9m、柱の直径3.63m
for u in(-1,1):
    x=u*8.6; B.pole((x,0,0),(x,0,.5),2.25,ST,2.25,28); B.pole((x,0,.5),(x,0,21.4),1.82,VT,1.62,32,False); B.pole((x,0,16.05),(x,0,16.35),1.75,GD,1.75,28,False)
    for y in(-1.9,1.9): B.box((x+u*1.75,y*0,17.2),(.5,1.5,1.3),VT)
B.box((0,0,17.2),(24.6,1.15,1.55),VT); [B.box((u*12.35,0,17.2),(.12,1.35,1.75),GD) for u in(-1,1)]; B.box((0,0,19.5),(1.4,.9,3.0),VT); [B.box((0,q,19.5),(1.15,.06,1.9),GD) for q in(-.48,.48)]
n=20; W=16.95
for i in range(n):
    x0,x1=-W+2*W*i/n,-W+2*W*(i+1)/n; f=lambda x:abs(x/W)**2.6*.85; B.beam((x0*.965,0,21.9+f(x0)),(x1*.965,0,21.9+f(x1)),2.0,1.05,VT); B.beam((x0,0,22.95+f(x0)),(x1,0,22.95+f(x1)),2.5,1.05,VT); B.beam((x0*1.005,0,23.62+f(x0)),(x1*1.005,0,23.62+f(x1)),2.9,.30,TL)
[B.box((u*W,0,23.8),(.14,2.7,1.45),GD) for u in(-1,1)]; [B.box((u*W*.965,0,22.75),(.14,2.2,1.2),GD) for u in(-1,1)]; B.done('ootorii',smooth=False)
# 応天門（奥の朱塗りの楼門）
GRT=mat('midori',(.045,.20,.13),.35,coat=.3); C=MB(place(0,250,0)); C.box((0,0,.5),(28,12,1),WP)
for z,h,w in((1,6,24),(9.4,4.4,24)):
    C.box((0,1.4,z+h/2),(w,6,h),WP); [C.pole((-w/2+w*i/6,-2.6,z),(-w/2+w*i/6,-2.6,z+h),.36,VR) for i in range(7)]; [C.box((0,-2.6,z+q),(w+.8,.4,.42),VR) for q in(.3,h*.72,h-.2)]
    for i in(1,2,3,4): C.box((-w/2+w*(i+.5)/6,-1.6,z+h*.36),(3.2,.2,h*.68),mat('mon_l',(.2,.05,.02),.6,emit=(1,.52,.2),es=.9))
import wa; TL0,TR0=wa.TL,wa.TLR; wa.TL=GRT; wa.TLR=mat('midori2',(.07,.27,.18),.35)
C.T=place(0,250,0); P=eave(C,15.5,7.6,7.6,12.6,4.2,9.3,.8,pitch=.6); rail(C,12.8,4.4,9.4,1.1,VR,2); irimoya(C,16.6,8.2,14.2,12.4,3.4,17.0,19.6,.9,pitch=.6,wood=VR); wa.TL,wa.TLR=TL0,TR0
for u in(-1,1): C.box((u*32,1,2.4),(36,1.2,4.8),WP); [C.box((u*(16+i*4),.3,2.4),(.5,.3,4.8),VR) for i in range(9)]; C.box((u*32,1,5.1),(37,3.4,.5),GRT)
C.done('otenmon')
for x in(-12,-4,4,12): spot((x,236,.6),(x*.8,250,11),16000,(1,.72,.42),1.4)
for u in(-1,1):
    for y in(-1,1): spot((u*4.6,y*7,.4),(u*8.4,0,12),5200,(1,.74,.48),1.35); spot((u*14.5,y*7,.4),(u*9,0,13),4200,(1,.74,.48),1.35)
    spot((u*3,-15,.5),(u*7,0,22.4),17000,(1,.74,.48),.9)
# 神宮道：車道・歩道・並木
as_=ptex('as','asphalt_02',4,wet=1,puddle=.46,tint=(.62,.62,.66)); poly_flat('rd',[(-6.4,-120),(6.4,-120),(6.4,232),(-6.4,232)],0,as_); sw=ptex('sw','rectangular_paving',2.4,wet=1,puddle=.3,tint=(.8,.76,.72)); ln=mat('hakusen',(.62,.62,.60),.6)
for u in(-1,1): poly_flat('sw',[(u*6.4,-120),(u*30,-120),(u*30,232),(u*6.4,232)],.0,sw,.15); rects('kb',[(u*6.5,56,.2,352,0)],.156,ST); rects('ln',[(u*6.05,56,.14,352,0)],.006,ln)
poly_flat('far',[(-500,-300),(500,-300),(500,900),(-500,900)],-.03,sw); rects('cl',[(0,-60+i*9,.14,5,0) for i in range(32)],.006,ln); rects('zb',[(-5.4+i*.9,-9.5,.45,3.4,0) for i in range(13)],.007,ln)
R=random.Random(4)
for u in(-1,1):
    for i,y in enumerate(range(12,220,11)): 
        if i%2 or y<20: maple((u*(12.5+R.uniform(-1,1.5)),y,.15),R.uniform(7,9),70+i+u,R.choice([0,0,1,3,2]),8000 if y<80 else 3000,.15 if y<80 else .26,light=(-u*2.4,-2.4,900) if y<130 else None)
        else: leafy('matsu',(u*13,y,.15),2.8,6.5,2600,(.022,.05,.018),i,.2)
    for y in(-22,-12): leafy('matsu',(u*(17+(y>-15)*1.5),y,.15),2.8,6,3200,(.022,.05,.018),y+99,.17); 
    maple((u*13.2,-7,.15),7.4,300+u,0,13000,.12,light=(-u*2.2,-2.4,900)); maple((u*20,3,.15),9,310+u,1,12000,.13,light=(-u*2.4,-2.6,1000))
    for y in range(-14,200,17): lamp((u*7.4,y,.15),5,style='post',power=420,col=(1,.72,.42),globe=.24)
    for i,y in enumerate(range(-10,160,24)): B=MB(place(u*26,y+6,.15)); B.box((0,0,3.6),(10,20,7.2),WD if i%2 else SG_); [B.box((-u*5.05,-8.5+q*2.1,h),(.1,1.5,1.5),GLOWS if (q+i)%3 else BK) for q in range(9) for h in(1.6,5)]; B.box((0,0,7.4),(11.4,21,.4),TL); B.done('hk')
mountain([(x,1500+60*math.sin(x*.008),190+70*math.sin(x*.004+1)+22*math.sin(x*.017)) for x in range(-1300,1301,70)],forest('mt',(.03,.03,.04),(.12,.06,.04),.03,12),back=420)
car((2.8,30,0),math.pi/2,(.5,.51,.53)); car((-2.9,46,0),-math.pi/2,(.02,.02,.022),'taxi'); car((3,64,0),math.pi/2,(.3,.02,.02)); car((-3,90,0),-math.pi/2,(.45,.45,.47)); 
people([('Female_Adult_14',(8.2,-9,.15),1.57,5),('Female_Adult_12',(8.9,-8.6,.15),1.57,20),('Male_Adult_17',(-8.4,-3,.15),-1.57,14),('Business_Male_01',(9.3,6,.15),-1.57,8),('Female_Adult_05',(-9.2,12,.15),1.57,18)])
leaves_ground(-6,6,-32,-20,.004,200,5)
hero_ride((-3.05,-29,0),math.pi/2,crank=1.1,tilt=.02)
cam=(-1.9,-35.3,1.35); camera(cam,(-.1,0,14.2),23); area((-1.2,-33.5,3.7),(-3.05,-29,1.1),1.8,80,(1,.88,.76))
save('y_heian',A1,A2)
