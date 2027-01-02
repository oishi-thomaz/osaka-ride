from ko import *
from PIL import Image,ImageDraw,ImageFont
import numpy as np,cv2
s=reset(); world(top=(.006,.020,.080),hor=(.25,.095,.095),low=(.07,.05,.08)); haze(7600,(.10,.050,.060),1.6); palN()
# ポートアイランドの北のはしから、港と街と六甲の山なみ
T=Terra(34.6735,135.1990,-28); ZO=-2.3; land(T,8000,42,cy=3400,zoff=ZO,sea=False,hole=300); town(T,42000,near=420,zoff=ZO,pt=1.5,power=1.5,rmax=7600,skip=lambda x,y:y<380); poly_flat('umi',[(-3000,8.7),(3000,8.7),(3000,1500),(-3000,1500)],-1.9,water('umiD',.5,.05,(.005,.013,.022),.045)); led('hi1',(1,.2,.05),1); led('hi2',(1,.2,.05),1); R=random.Random(3); tx,ty=T.xy(34.68260,135.18672); print('tower',tx,ty); porttower(place(tx,ty,0),True)
pv=ptex('pv','stone_pavers',2.2,wet=1,puddle=.46,tint=(.80,.76,.74)); poly_flat('path',[(-300,-70),(300,-70),(300,8.6),(-300,8.6)],.02,pv); B=MB(); B.box((0,8.9,-.9),(600,.7,2.1),ST); B.box((0,8.8,.22),(600,.5,.3),ST)
for z in(.62,1.05): B.box((0,8.8,z),(600,.05,.05),BK)
[B.box((-30+i*1.5,8.8,.7),(.06,.06,.8),BK) for i in range(41)]; [B.pole((-32+i*8,8.0,0),(-32+i*8,8.0,.55),.17,BK,.13,12) for i in range(9)]; B.done('gogan')
# 沖をゆくフェリーと桟橋の灯り
def ferry(x,y,rz,l=1.):
    B=MB(Matrix.Translation((x,y,-1.4))@Matrix.Rotation(rz,4,'Z')@Matrix.Scale(l,4)); wh=mat('few',(.80,.80,.80),.4,emit=(1,.9,.8),es=.12); g_=led('feg',(1,.70,.38),3.4); B.box((0,0,1.6),(42,10,3.2),mat('feb',(.05,.16,.30),.4)); B.box((-1,0,4.6),(36,9.4,2.8),wh); B.box((-1,0,7.2),(28,8,2.4),wh); B.box((7,0,9.3),(8,7,2.0),wh); [B.box((-1,u*4.75,4.8),(33,.1,1.1),g_) for u in(-1,1)]; [B.box((-1,u*4.05,7.3),(26,.1,1.1),g_) for u in(-1,1)]; B.box((-9,0,10),(3,3,3),mat('fee',(.55,.06,.03),.4)); B.pole((7,0,10),(7,0,15),.15,wh,None,6); B.done('ferry')
ferry(-62,300,.12); B=MB(); B.box((46,40,-.6),(7,64,1.0),hmat('sanb',(.36,.35,.33))); B.done(); bulbs('sanb',[(x,12+i*6,2.6,4) for i in range(11) for x in(43,49)],bmats(1.5),.16)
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
def even(P,step): # 等間隔に置きなおす
    P=np.array(P,float); s_=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))]; n=max(1,round(s_[-1]/step)); return [(float(np.interp(s_[-1]*i/n,s_,P[:,0])),float(np.interp(s_[-1]*i/n,s_,P[:,1]))) for i in range(n+1)]
RED,ORG,BLU,GLD,WHT=0,1,2,3,4; MK=[]; DN=.72
def add(P,c,step=6.,sm=True): MK.extend([(x,y,c) for x,y in even(smooth(P) if sm else P,step*DN)])
# 三本マストの帆船といかり（描き下ろし）
def ell(cx,cy,rx,ry,c,st=6.,a0=0,a1=360): add([(cx+rx*math.cos(math.radians(a)),cy+ry*math.sin(math.radians(a))) for a in range(a0,a1+1,10)],c,st,False)
add([(-150,-58),(-128,-62),(-100,-66),(0,-70),(90,-66),(128,-54),(164,-34)],WHT); add([(-150,-58),(-146,-84),(-128,-106),(-90,-116),(0,-118),(70,-114),(108,-98),(136,-70),(164,-34)],WHT); add([(-132,-82),(-60,-90),(40,-90),(112,-78)],RED,7.); add([(164,-34),(214,-8)],WHT,6.,False) # 船体と船首
for x,top in((-92,118),(-4,152),(78,124)): add([(x,-64),(x,top)],GLD,7.5,False); add([(x,top),(x-26,top+9),(x-2,top+15)],RED,5.5,False)
def sail(cx,z0,z1,w0,w1,c): # 風をはらんだ四角い帆
    add([(cx-w0/2,z0),(cx,z0-5),(cx+w0/2,z0)],c,6.2); add([(cx-w1/2,z1),(cx,z1+2),(cx+w1/2,z1)],c,6.2); add([(cx-w0/2,z0),(cx-w0/2-3,(z0+z1)/2),(cx-w1/2,z1)],c,6.2); add([(cx+w0/2,z0),(cx+w0/2+9,(z0+z1)/2),(cx+w1/2,z1)],c,6.2)
for cx,q in((-92,((-44,6,72,62),(14,58,60,48),(66,98,46,34))),(-4,((-44,16,82,70),(24,76,68,54),(84,130,52,36))),(78,((-42,6,70,60),(14,62,58,46),(70,104,44,32)))):
    for z0,z1,w0,w1 in q: sail(cx,z0,z1,w0,w1,WHT)
add([(214,-8),(118,118)],GLD,8.,False); add([(206,-12),(122,62),(118,-26),(206,-12)],WHT,7.,False); add([(166,-30),(120,36)],GLD,9.,False); add([(-96,112),(-148,-50)],GLD,9.,False)
for k,(y,c) in enumerate(((-134,BLU),(-152,BLU),(-170,BLU))): add([(x,y+7*math.sin(x*.045+k*1.3)) for x in range(-215+k*22,216-k*22,8)],c,8.) # 波
def ikari(cx,cy,q,c):
    ell(cx,cy+34*q,8*q,8*q,c,5.); add([(cx,cy+26*q),(cx,cy-34*q)],c,5.5,False); add([(cx-20*q,cy+15*q),(cx+20*q,cy+15*q)],c,5.5,False); add([(cx-34*q,cy-10*q),(cx-28*q,cy-26*q),(cx,cy-36*q),(cx+28*q,cy-26*q),(cx+34*q,cy-10*q)],c,5.5); [add([(cx+u*42*q,cy-16*q),(cx+u*34*q,cy-6*q),(cx+u*26*q,cy-18*q)],c,5.,False) for u in(-1,1)]
ikari(-182,92,1.15,RED); ikari(186,128,.95,RED)
MK=[(x*1.0,y*1.0+20,c) for x,y,c in MK]; ims=np.zeros((560,560,3),np.uint8); [cv2.circle(ims,(int(280+x),int(280-y)),3,[(40,40,255),(40,140,255),(255,140,60),(60,200,255),(255,255,255)][c],-1) for x,y,c in MK]; cv2.imwrite('/tmp/mk.png',ims)
im=Image.new('L',(1500,760),0); ImageDraw.Draw(im).text((750,380),'神戸',font=ImageFont.truetype(SERIF,650,index=0),fill=255,anchor='mm'); A=np.array(im); KT=[]
def outl(img,st_,c,sc=.31,mn=60):
    for q in cv2.findContours(img,cv2.RETR_CCOMP,cv2.CHAIN_APPROX_NONE)[0]:
        q=q[:,0,:].astype(float); q=np.r_[q,q[:1]]; sl=np.r_[0,np.cumsum(np.hypot(*np.diff(q,axis=0).T))]
        if sl[-1]<mn: continue
        for u in np.arange(0,sl[-1]-st_*.4,st_): x,y=np.interp(u,sl,q[:,0]),np.interp(u,sl,q[:,1]); KT.append(((x-750)*sc,-(y-380)*sc,c if c!=9 else (RED if x<750 else GLD)))
outl((A>128).astype('uint8'),18,9); outl(cv2.erode((A>128).astype('uint8'),np.ones((25,25))),23,WHT); MK0=MK; MK=[]; DN=1.
[ikari(x,y,q,RED) for x,y,q in((-196,140,.8),(196,140,.8),(-206,-128,.8),(206,-128,.8))]; [add([(x,y+6*math.sin(x*.05+y)) for x in range(-150,151,8)],BLU,8.) for y in(-166,-182)]
KT+=MK; MK=MK0; N=max(len(MK),len(KT)); rr=random.Random(1); print('drones',len(MK),len(KT))
pad=lambda L,sp:L+[(q_[0]+rr.uniform(-1.3,1.3),q_[1]+rr.uniform(-1.3,1.3),q_[2]) for q_ in rr.sample(L,N-len(L))]
def fit(L): # 足りない分は同じ場所に重ねず、空にちらす数をおさえる
    return pad(L,235)
KT=fit(KT); MK=fit(MK); MK.sort(key=lambda p:p[0]); KT.sort(key=lambda p:p[0])
D=640; CZ=350; dm=[led('d0',(1,.045,.02),19),led('d1',(1,.20,.02),17),led('d2',(.10,.42,1),17),led('d3',(1,.50,.07),18),led('d4',(1,.88,.76),17)]; use=KT if os.environ.get('DR')=='moji' else MK
SM=1.0; pos=lambda p:(p[0]*SM,D,CZ+p[1]*SM); o=bulbs('drones',[(*pos(p),p[2]) for p in use],dm,1.55); DRONE=dict(o=o,A=MK,B=KT,D=D,CZ=CZ,SM=SM)
a=area((0,150,150),(0,0,0),160,36000,(1,.50,.36)); a.visible_glossy=False
lighttree([(-8.2,5.2,0,.86),(8.4,5.4,0,.9)],7.5,2800,r=.022); [lamp((u*5.6,7.4,.03),4.2,0,0,150,style='ball') for u in(-1,1)]
andon([(x,7.8,.03) for x in[-15+i*1.5 for i in range(21)]],.42,.21,4.5,14)
people([('Female_Adult_14',(3.0,6.2,.03),math.pi/2,-5),('Female_Adult_12',(3.75,6.4,.03),math.pi/2+.1,-26),('Business_Male_01',(-4.4,6.6,.03),math.pi/2,-14)])
hero_ride((-1.35,.2,.03),math.pi/2,crank=1.2)
cam=(-.35,-6.4,1.6); camera(cam,(0,60,16.8),28); area((1.5,-4.4,3.6),(-1.35,.2,1.1),2,75,(1,.80,.70))
save('ko_ship',A1,A2)
