from terra import *
import nw
s=reset(); nw.sky_n(); haze(11000,(.085,.052,.095),1.6); pal()
T=Terra(32.7196,129.8502,57); land(T,9000,44,cy=3400); town(T,52000,cam=(0,0,0),near=250,pt=1.5,power=1.6,lit=.62,rmax=9500); M_=megami(T,0,1.35)
# 橋の下を抜けて出る客船
def ship(x,y,rz,L=230):
    root=empty('ship',(x,y,0)); root.rotation_euler.z=rz; B=MB(); wh=mat('shw',(.72,.73,.75),.4); g1=led('sh1',(1,.72,.40),3.2); g2=led('sh2',(.70,.85,1),3); W=30
    P=lambda z,k:[(-L/2+k,-W/2+k*.2,z),(L*.30,-W/2+k*.2,z),(L*.44,-W*.28,z),(L/2-k*2,0,z),(L*.44,W*.28,z),(L*.30,W/2-k*.2,z),(-L/2+k,W/2-k*.2,z)]
    a,b=P(-1,5),P(17,0); B.add(a+b,[(i,(i+1)%7,(i+1)%7+7,i+7) for i in range(7)]+[tuple(range(7,14))],wh)
    for k in range(8):
        z=17+k*3.1; l0,l1=-L/2+6+k*1.2,L*.33-k*2.4; B.box(((l0+l1)/2,0,z+1.55),(l1-l0,W-1.5,3.1),wh); 
        for u in(-1,1): [B.box((l0+2+i*3.1,u*(W/2-.7),z+1.6),(2.3,.2,1.7),g1 if (i*7+k*3)%5 else g2) for i in range(int((l1-l0)/3.1)-1)]
        B.box((l1+.1,0,z+1.7),(.2,W-6,1.5),g1)
    B.box((-L*.18,0,47),(16,10,13),mat('shf',(.05,.09,.30),.4,emit=(.05,.12,.6),es=.8)); B.box((0,0,42.6),(L*.5,16,.6),led('shp',(.15,.65,1),2.2)); [B.box((-L*.3+i*9,u*13,43.6),(.7,.7,.7),led('shd',(1,.85,.6),10)) for i in range(17) for u in(-1,1)]; B.done('ship',parent=root); return root
SHIP=ship(-95,120,math.radians(238)); 
for i,(x,y) in enumerate(((160,420),(-60,620),(330,760),(90,980))): B=MB(place(x,y,0,i*1.3)); B.box((0,0,2),(26,7,4),mat('bt',(.4,.4,.42),.5)); B.box((-4,0,6),(9,5,4),led('btl',(1,.75,.42),3)); B.pole((0,0,8),(0,0,14),.3,BK,None,6); B.box((0,0,14.4),(1.4,1.4,1.4),led('btr',(1,.05,.02),20)); B.done()
cam=(-215,-560,175); camera(cam,(18,150,92),22); lib.CAMS[-1]['o'].data.clip_end=60000
save('n_megami',A1,A2)
