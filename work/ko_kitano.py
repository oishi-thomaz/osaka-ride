from ko import *
s=reset(); sky_k(1.); haze(1500,HZK); palN(); soko()
SL=.105; zs=lambda y:SL*max(-14,min(30,y)); RG=brick('rengaK'); IG=brick('ishiK',(.30,.28,.24),(.42,.39,.33),(.08,.08,.075),.62,.30,.014)
pv=ptex('pvO','stone_pavers',1.7,wet=1,puddle=.34,tint=(.78,.72,.68)); vs=[(x,y,zs(y)) for y in range(-16,60,2) for x in(-4.4,4.4)]; meshobj('saka',vs,[(2*i,2*i+1,2*i+3,2*i+2) for i in range(37)],pv); B=MB()
def wl(x,w,y0,y1,h,m): B.add([(x+a*w/2,y,zs(y)+q) for y in(y0,y1) for a,q in((-1,-1),(1,-1),(1,h),(-1,h))],[(0,1,2,3),(7,6,5,4),(3,2,6,7),(1,5,6,2),(4,0,3,7)],m)
for y in range(-14,46,4): wl(4.9,.8,y,y+4,1.9,IG); wl(4.9,.95,y,y+4,2.05,ST) if False else None; wl(-4.9,.6,y,y+4,1.3,RG)
for i in range(30):
    for u in(-1,1): wl(u*4.25,.18,-14+i*2,-12+i*2,.15,ST)
for i in range(150): y=-14+i*.4; B.pole((-4.9,y,zs(y)+1.3),(-4.9,y,zs(y)+2.3),.022,BK,None,5); B.pole((4.9,y,zs(y)+1.9),(4.9,y,zs(y)+2.7),.022,BK,None,5)
for y in range(-14,46,4): [B.beam((u*4.9,y,zs(y)+h),(u*4.9,y+4,zs(y+4)+h),.05,.05,BK) for u,h in((-1,2.3),(1,2.7))]
# 正面の石段と風見鶏の館
for k in range(12): B.box((0,30.5+k*.42,zs(30)+.18*k),(13,.44,.36),ST)
B.box((0,46.5,zs(30)+.9),(44,22,2.2),IG); B.done('hei'); kazami(place(1.2,38.5,zs(30)+2.0)@Matrix.Scale(1.12,4),RG)
wA=mat('w1',(.62,.60,.54),.65); wB=mat('w2',(.36,.50,.38),.65); wC=mat('w3',(.62,.52,.34),.65); sA=mat('s1',(.05,.17,.13),.5); sB=mat('s2',(.08,.13,.20),.5); sC=mat('s3',(.20,.07,.04),.5); rf=mat('kasaR',(.24,.085,.05),.55)
yokan(6.6,2.5,zs(2)+1.7,8.5,8,6.2,-math.pi/2,wA,sA,1,bal=True); yokan(6.6,13.5,zs(13)+1.7,9,8,6.2,-math.pi/2,wB,wA,2,rf=rf); yokan(6.6,25.,zs(24)+1.7,8.5,8,6.2,-math.pi/2,wC,sC,3,bal=True)
yokan(-6.8,4.5,zs(4)+.9,9,8,6.2,math.pi/2,RG,wA,5,rf=rf); yokan(-6.8,16,zs(16)+.9,9,8,6.2,math.pi/2,wA,sC,6,bal=True); yokan(-6.8,27.5,zs(27)+.9,9,8,6.2,math.pi/2,wB,sB,7)
L=[(u*3.75,y,zs(y),.78) for u in(-1,1) for y in(-1.,8.5,18,27)]; lighttree(L,6.8,2600,r=.022)
for x,y in((3.5,2.2),(-3.5,10.6),(3.5,19),(-3.5,27.5),(3.5,29)): lamp((x,y,zs(y)),4.1,0,0,420,style='ball')
for y in(-3,5,13,21,29): area((0,y,zs(y)+6),(0,y,zs(y)),4.5,110,(1,.60,.26))
T=Terra(34.70105,135.19040,10); land(T,5200,50,cy=2400,zoff=-58,sea=False,hole=100); town(T,9000,near=110,zoff=-58,pt=1.,power=1.5,rmax=1500,skip=lambda x,y:y<90 or abs(x)<20 and y<130)
people([('Female_Adult_14',(1.6,9.5,zs(9.5)),-1.57,5),('Female_Adult_12',(2.2,9.8,zs(9.8)),-1.57,20),('Business_Male_01',(-1.9,18,zs(18)),1.57,14),('Female_Adult_15',(1.1,25,zs(25)),-1.57,9)])
hero_ride((-.75,.2,zs(.2)),math.pi/2,crank=1.2,pitch=math.atan(SL)); RIDE=dict(z=zs,sl=math.atan(SL))
cam=(.5,-5.4,1.1); camera(cam,(.1,16,5.9),23); area((1.4,-2.6,3.4),(-.75,.2,1.2),1.6,60,(1,.84,.66))
save('ko_kitano',A1,A2)
