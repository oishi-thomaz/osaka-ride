from hi import *
from PIL import Image,ImageDraw,ImageFont
import numpy as np,cv2
s=reset(); world(top=(.006,.020,.078),hor=(.24,.095,.085),low=(.07,.05,.07)); haze(7600,(.115,.052,.055),1.6); palN()
# 広島港の岸壁から、似島の島影と瀬戸内の海
T=Terra(34.3545,132.4600,204); land(T,9000,42,cy=5200,zoff=-2.2,sea=False,hole=300); poly_flat('umi',[(-9000,8.7),(9000,8.7),(9000,12000),(-9000,12000)],-1.4,water('umiD',.5,.05,(.005,.013,.022),.045)); led('hi1',(1,.2,.05),1); led('hi2',(1,.2,.05),1); R=random.Random(3)
L=[]
for i in range(9000): # 島と対岸の灯り
    x,y=R.uniform(-3400,3400),R.uniform(1500,8800); z=T.alt(x,y)
    if 1.<z<34 and T.alt(x,y-90)<8: L.append((x,y,z+3,R.choice([0,4,4,4,1]),1.6+y/2600))
print('shima',len(L)); vs=[];bulbs('sima',[q[:4] for q in L],bmats(1.8),3.4)
pv=ptex('pv','stone_pavers',2.2,wet=1,puddle=.46,tint=(.80,.76,.74)); poly_flat('path',[(-300,-70),(300,-70),(300,8.6),(-300,8.6)],.02,pv); B=MB(); B.box((0,8.9,-.9),(600,.7,2.1),ST); B.box((0,8.8,.22),(600,.5,.3),ST)
for z in(.62,1.05): B.box((0,8.8,z),(600,.05,.05),BK)
[B.box((-30+i*1.5,8.8,.7),(.06,.06,.8),BK) for i in range(41)]; [B.pole((-32+i*8,8.0,0),(-32+i*8,8.0,.55),.17,BK,.13,12) for i in range(9)]; B.done('gogan')
# 沖をゆくフェリーと桟橋の灯り
def ferry(x,y,rz,l=1.):
    B=MB(Matrix.Translation((x,y,-1.4))@Matrix.Rotation(rz,4,'Z')@Matrix.Scale(l,4)); wh=mat('few',(.80,.80,.80),.4,emit=(1,.9,.8),es=.12); g_=led('feg',(1,.70,.38),3.4); B.box((0,0,1.6),(42,10,3.2),mat('feb',(.05,.16,.30),.4)); B.box((-1,0,4.6),(36,9.4,2.8),wh); B.box((-1,0,7.2),(28,8,2.4),wh); B.box((7,0,9.3),(8,7,2.0),wh); [B.box((-1,u*4.75,4.8),(33,.1,1.1),g_) for u in(-1,1)]; [B.box((-1,u*4.05,7.3),(26,.1,1.1),g_) for u in(-1,1)]; B.box((-9,0,10),(3,3,3),mat('fee',(.55,.06,.03),.4)); B.pole((7,0,10),(7,0,15),.15,wh,None,6); B.done('ferry')
ferry(-52,255,.12); ferry(120,760,math.pi-.1,1.3); B=MB(); B.box((46,40,-.6),(7,64,1.0),hmat('sanb',(.36,.35,.33))); B.done(); bulbs('sanb',[(x,12+i*6,2.6,4) for i in range(11) for x in(43,49)],bmats(1.5),.16)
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
# 雄鹿（描き下ろし）。右を向いて立つ
K_=1.42; D_=lambda L:[(-6+x*K_,-62+y*K_) for x,y in L]; dd=lambda L,c=GLD,st=6.,sm=True:add(D_(L),c,st,sm)
dd([(97,70),(93,61),(80,57),(68,50),(61,36),(60,18),(58,2),(54,-14),(52,-24)]); dd([(52,-24),(53,-46),(51,-68),(53,-90),(53,-112),(43,-113),(43,-90),(40,-68),(37,-40),(32,-30)]); dd([(32,-30),(10,-27),(-12,-25),(-30,-28)]); dd([(-30,-28),(-36,-46),(-44,-64),(-38,-88),(-40,-112),(-50,-113),(-50,-88),(-58,-66),(-66,-44),(-72,-22),(-72,0),(-66,16)])
dd([(-66,16),(-77,16),(-85,4),(-80,-6),(-72,-2)],WHT,5.5); dd([(-66,16),(-48,23),(-20,21),(8,20),(26,25),(38,38),(46,56),(52,74),(60,84)]); dd([(52,78),(40,86),(34,98),(48,95),(58,86)]); dd([(60,84),(70,87),(80,81),(90,76),(97,70)])
dd([(34,-32),(28,-52),(27,-72),(23,-92),(24,-112),(16,-113)],ORG,6.5); dd([(-34,-44),(-26,-62),(-22,-76),(-26,-94),(-24,-112),(-32,-113)],ORG,6.5) # 奥の足
dd([(60,86),(52,104),(40,122),(36,146),(44,170)],WHT); dd([(50,108),(62,118),(66,132)],WHT); dd([(38,128),(24,138),(18,154)],WHT); dd([(67,88),(76,104),(92,118),(100,140),(96,164)],WHT); dd([(78,106),(92,106),(104,112)],WHT); dd([(97,128),(112,134),(120,148)],WHT) # 角
MK+=[(*D_([(76,74)])[0],WHT),(*D_([(96,69)])[0],RED),(*D_([(94,66)])[0],RED)]; MK+=[(*p,WHT) for p in D_([(-52,10),(-38,13),(-22,11),(-6,10),(10,10),(24,13),(-58,-4),(-44,-1),(-28,-2),(-12,-3),(4,-3),(20,0),(34,8),(-50,-16),(-34,-14),(-18,-14),(38,24)])]; dd([(56,40),(48,24),(46,6)],WHT,8)
# もみじ
def momi(cx,cy,r,rot,c=RED,st=6.,vein=True):
    P=[]; lb=[(-118,.50),(-76,.80),(-38,.97),(0,1.08),(38,.97),(76,.80),(118,.50)]
    for i,(a,l) in enumerate(lb):
        if i: m=(lb[i-1][0]+a)/2; P.append((m,.34))
        P+=[(a-10,l*.58),(a-5.5,l*.78),(a,l),(a+5.5,l*.78),(a+10,l*.58)]
    tr=lambda a,l:(cx+r*l*math.sin(math.radians(a+rot)),cy+r*l*math.cos(math.radians(a+rot))); P=[(180,.20)]+[(-150,.24)]+P+[(150,.24),(180,.20)]; add([tr(*p) for p in P],c,st,False)
    if vein and r>40: [add([tr(0,0),tr(a,l*.72)],ORG,st*1.35,False) for a,l in lb[1:-1]]
    add([tr(180,.20),tr(178,.50),tr(186,.80)],ORG if vein else c,st*1.05)
momi(-112,128,92,-22); momi(150,-58,46,28,RED,5.6); momi(-178,-66,40,-40,RED,5.6,False); momi(176,132,34,18,RED,5.4,False); momi(-196,34,24,35,ORG,5.,False); momi(26,196,26,-30,ORG,5.,False); momi(196,40,22,-20,ORG,5.,False)
add([(-210,-226),(-120,-233),(-20,-229),(90,-234),(210,-226)],BLU,8); add([(-170,-244),(-60,-249),(60,-246),(170,-250)],BLU,10)
MK=[(x*1.0,y*1.0+20,c) for x,y,c in MK]; ims=np.zeros((560,560,3),np.uint8); [cv2.circle(ims,(int(280+x),int(280-y)),3,[(40,40,255),(40,140,255),(255,140,60),(60,200,255),(255,255,255)][c],-1) for x,y,c in MK]; cv2.imwrite('/tmp/mk.png',ims)
im=Image.new('L',(1500,760),0); ImageDraw.Draw(im).text((750,380),'広島',font=ImageFont.truetype(SERIF,650,index=0),fill=255,anchor='mm'); A=np.array(im); KT=[]
def outl(img,st_,c,sc=.31,mn=60):
    for q in cv2.findContours(img,cv2.RETR_CCOMP,cv2.CHAIN_APPROX_NONE)[0]:
        q=q[:,0,:].astype(float); q=np.r_[q,q[:1]]; sl=np.r_[0,np.cumsum(np.hypot(*np.diff(q,axis=0).T))]
        if sl[-1]<mn: continue
        for u in np.arange(0,sl[-1]-st_*.4,st_): x,y=np.interp(u,sl,q[:,0]),np.interp(u,sl,q[:,1]); KT.append(((x-750)*sc,-(y-380)*sc,c if c!=9 else (RED if x<750 else GLD)))
outl((A>128).astype('uint8'),18,9); outl(cv2.erode((A>128).astype('uint8'),np.ones((25,25))),23,WHT); MK0=MK; MK=[]; DN=1.
for ex,ez,er,ro in((-196,132,36,-20),(196,134,38,22),(-204,-122,32,-50),(206,-118,34,40),(4,166,30,8),(0,-166,28,-12),(-100,160,18,30),(104,-162,18,-30),(108,160,17,-40),(-102,-160,17,20)): momi(ex,ez,er,ro,RED,5.8,False)
KT+=MK; MK=MK0; N=max(len(MK),len(KT)); rr=random.Random(1); print('drones',len(MK),len(KT))
pad=lambda L,sp:L+[(q_[0]+rr.uniform(-1.3,1.3),q_[1]+rr.uniform(-1.3,1.3),q_[2]) for q_ in rr.sample(L,N-len(L))]
def fit(L): # 足りない分は同じ場所に重ねず、空にちらす数をおさえる
    return pad(L,235)
KT=fit(KT); MK=fit(MK); MK.sort(key=lambda p:p[0]); KT.sort(key=lambda p:p[0])
D=640; CZ=350; dm=[led('d0',(1,.045,.02),19),led('d1',(1,.20,.02),17),led('d2',(.10,.42,1),17),led('d3',(1,.50,.07),18),led('d4',(1,.88,.76),17)]; use=KT if os.environ.get('DR')=='moji' else MK
SM=1.0; pos=lambda p:(p[0]*SM,D,CZ+p[1]*SM); o=bulbs('drones',[(*pos(p),p[2]) for p in use],dm,1.55); DRONE=dict(o=o,A=MK,B=KT,D=D,CZ=CZ,SM=SM)
a=area((0,150,150),(0,0,0),160,36000,(1,.50,.36)); a.visible_glossy=False
for u in(-1,1): leafy('kiD',(u*8.4,5.4,0),2.5,6.6,9000,(.036,.072,.024),5+u,.10); spot((u*6.4,3.6,.2),(u*8.4,5.4,5),520,(1,.76,.44),1.9); lamp((u*5.6,7.4,.03),4.2,0,0,150,style='ball')
andon([(x,7.8,.03) for x in[-15+i*1.5 for i in range(21)]],.42,.21,4.5,14)
people([('Female_Adult_14',(3.0,6.2,.03),math.pi/2,-5),('Female_Adult_12',(3.75,6.4,.03),math.pi/2+.1,-26),('Business_Male_01',(-4.4,6.6,.03),math.pi/2,-14)])
hero_ride((-1.35,.2,.03),math.pi/2,crank=1.2)
cam=(-.35,-6.4,1.6); camera(cam,(0,60,16.8),28); area((1.5,-4.4,3.6),(-1.35,.2,1.1),2,75,(1,.80,.70))
save('h_momiji',A1,A2)
