from wa import *
s=reset(); sky_dusk(.35); haze(140,(.05,.010,.004)); pal(); soko()
VR2=mat('shu2',(.56,.060,.014),.34,coat=.5); f=lambda y:1.5*math.sin(max(0,y-14)*.055)**2*2.2; zf=lambda y:max(0,y-3)*.05
PZ=zf; R=random.Random(2); vs=[];ys=[-9+i*.5 for i in range(150)]; pv=ptex('pv','rectangular_paving',1.5,wet=1,puddle=.36,tint=(.62,.56,.50))
meshobj('rd',[(f(y)+x,y,zf(y)) for y in ys for x in(-1.6,1.6)],[(2*i,2*i+1,2*i+3,2*i+2) for i in range(len(ys)-1)],pv)
y=-1.6; k=0
def side(y): return
while y<62:
    d=(f(y+.4)-f(y-.4))/.8; B=MB(place(f(y),y,zf(y),-math.atan(d))); h=2.72+R.uniform(-.05,.09); torii(B,2.42,h,.105+R.uniform(-.006,.012),VR2,VR2); B.done('tr',smooth=False)
    if k%1==0 and 0<k<34: # 柱の奉納文字（架空の筆文字：吉祥の言葉だけ）
        w=['奉納','心願成就','家内安全','商売繁昌','五穀豊穣','千客万来'][k%6]
        for sd in(-1,1): 
            if y<16: [text(c,.105,(f(y)+sd*1.21,y-.118,zf(y)+1.95-i*.125),BK,(math.pi/2,0,0),.002,font=SERIF) for i,c in enumerate(w)]
    y+=.40 if y>1 else .46; k+=1
L=[(f(y)+sd*(.98),y+(.0 if sd>0 else 1.0),zf(y)) for y in[ -1.2+i*2.1 for i in range(26)] for sd in(-1,1)]; andon(L,.40,.21,4,15)
# 鳥居の外の森
fm=forest('mori',(.006,.010,.004),(.035,.035,.012),1.2,.4)
for sd in(-1,1): meshobj('hill',[(f(y)+sd*(1.75+q*q*.35),y,zf(y)+q*.55) for y in ys for q in range(9)],[((9*i+j,9*i+j+1,9*i+10+j,9*i+9+j) if sd>0 else (9*i+j,9*i+9+j,9*i+10+j,9*i+j+1)) for i in range(len(ys)-1) for j in range(8)],fm)
for i in range(14):
    sd=R.choice([-1,1]); y=R.uniform(-3,40); maple((f(y)+sd*R.uniform(2.6,4.4),y,zf(y)+.6),R.uniform(4.5,6.5),30+i,i%4,5000,.10)
for y in(2,8,14,21,28,36,44): 
    q=lantern((f(y),y+.2,zf(y)+2.32),.62,None,e=4.2,light=16) # 吊り灯籠
for y in range(0,46,5): spot((f(y)-.9,y,zf(y)+.3),(f(y)+1.0,y+2.4,zf(y)+2.7),15,(1,.62,.32),2.0); spot((f(y)+.9,y+2,zf(y)+.3),(f(y)-1.0,y+4.4,zf(y)+2.7),15,(1,.62,.32),2.0)
spot((-2.6,-4.6,2.8),(0,-1.2,2.2),50,(1,.80,.6),1.2)
people([('Female_Adult_12',(f(17)-.35,17,zf(17)),1.57,9),('Female_Adult_14',(f(17.4)+.35,17.4,zf(17.4)),1.57,24)])
H=human.Human('Male_Adult_10',hero=True); H.root.location=(-.12,1.3,zf(1.3)); H.root.rotation_euler.z=math.pi/2; H.up(); H.pose_from('m_walk_neutral',9)
WALK=dict(H=H,x=f,z=zf,y0=1.3)
cam=(.30,-3.3,1.30); camera(cam,(-.05,9,1.75),27); area((1.3,-2.4,2.3),(-.1,1.3,1.2),1.2,26,(1,.80,.62))
save('y_fushimi',A1,A2)
