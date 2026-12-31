from nw import *
from terra import *
from PIL import Image,ImageDraw,ImageFont
import numpy as np,cv2
s=reset(); world(top=(.004,.014,.055),hor=(.13,.070,.115),low=(.06,.05,.08)); haze(7000,(.072,.046,.080),1.5); palN()
# 水辺の森公園から、港ごしに稲佐山を見る
T=Terra(32.7398,129.8688,304); land(T,7600,42,cy=3300,zoff=-2.6,hole=130); town(T,42000,near=330,zoff=-2.6,pt=1.45,power=1.6,rmax=7600,skip=lambda x,y:y<300)
c=T.xy(32.7534,129.8497); zt=T.alt(*c)-3; B=MB()
for q,h in((-70,62),(0,46),(62,70)): B.pole((c[0]+q,c[1],zt-8),(c[0]+q,c[1],zt+h),3.4,mat('denpa',(.5,.16,.10),.6,emit=(1,.16,.05),es=.5),.8,6,False); [B.box((c[0]+q,c[1],zt+h*k),(5,5,3.4),led('dn',(1,.04,.015),16)) for k in(.35,.7,1)]
B.box((c[0]+18,c[1]-10,zt+6),(34,20,9),led('tenbo',(.62,.78,1),3)); B.done('inasa'); led('hi1',(1,.2,.05),1); led('hi2',(1,.2,.05),1); R=random.Random(3)
bulbs('kishi',[(-1500+i*21+R.uniform(-6,6),R.uniform(690,760),R.uniform(3,9),R.choice([0,4,4,0,2])) for i in range(150)],bmats(1.6),2.0)
# 停泊中の船
for x,y,l in((-150,300,46),(120,380,60)): B=MB(place(x,y,-2.5,.15)); B.box((0,0,2.2),(l,9,5),mat('fnw',(.62,.63,.65),.4)); B.box((-l*.1,0,6.6),(l*.5,7,4),led('fnl',(1,.72,.40),2.4)); B.pole((0,0,8),(0,0,17),.25,BK,None,6); [B.box((-l*.45+i*l*.09,0,13-abs(i-5)*.9),(.6,.6,.6),led('fnd',(1,.80,.5),12)) for i in range(11)]; B.done()
pv=ptex('pv','stone_pavers',2.2,wet=1,puddle=.46,tint=(.82,.76,.70)); poly_flat('path',[(-300,-70),(300,-70),(300,8.6),(-300,8.6)],.02,pv); B=MB(); B.box((0,8.9,-.9),(600,.7,2.1),ST); B.box((0,8.8,.22),(600,.5,.3),ST)
for z in(.62,1.05): B.box((0,8.8,z),(600,.05,.05),BK)
[B.box((-30+i*1.5,8.8,.7),(.06,.06,.8),BK) for i in range(41)]; B.done('gogan')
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
MK=[]
RED,GRN,BLU,GLD,WHT=0,1,2,3,4
def fr(P): 
    P=np.array(P); d=np.gradient(P,axis=0); d/=np.linalg.norm(d,axis=1,keepdims=True)+1e-9; return P,d,np.c_[-d[:,1],d[:,0]]
# 龍の胴（俺の描き下ろし）。しっぽから頭へ
C=smooth([(-22,-236),(40,-226),(98,-184),(70,-130),(-20,-118),(-96,-76),(-78,-8),(6,4),(84,34),(74,92),(6,98),(-58,112),(-60,164),(-14,182)],22); P_,d_,n_=fr(C); s_=np.r_[0,np.cumsum(np.hypot(*np.diff(P_,axis=0).T))]; Ls=s_[-1]; at=lambda s:(np.array([np.interp(s,s_,P_[:,k]) for k in(0,1)]),np.array([np.interp(s,s_,n_[:,k]) for k in(0,1)]),np.array([np.interp(s,s_,d_[:,k]) for k in(0,1)])); wd=lambda s:3+17*min(1,(s/Ls)*2.6)**.8*(1-.22*max(0,(s/Ls-.8)/.2))
for sd,c in((1,GRN),(-1,GLD)):
    for s in np.arange(0,Ls,6.4): p,q,_=at(s); w=wd(s); MK.append((p[0]+q[0]*w*sd,p[1]+q[1]*w*sd,c))
for s in np.arange(26,Ls-4,11.5): # うろこ（背側）と腹の筋
    p,q,t=at(s); w=wd(s)
    for k in(-.5,-.05,.45): o=k; MK.append((p[0]+q[0]*w*o+t[0]*(5 if k==-.05 else 0),p[1]+q[1]*w*o+t[1]*(5 if k==-.05 else 0),GRN if k>-.4 else GLD))
for s in np.arange(18,Ls-10,17): # 背びれ
    p,q,t=at(s); w=wd(s); a=p+q*w; b=p+q*(w+10)-t*7; MK+=[(a[0]+q[0]*4-t[0]*1,a[1]+q[1]*4-t[1]*1,RED),(b[0],b[1],RED)]
for k in range(5): a=math.radians(150+k*26); add([(-22+8*math.cos(a),-236+8*math.sin(a)),(-22+34*math.cos(a+.2),-236+22*math.sin(a+.2))],RED,8)
def claw(x,y,a,f=1):
    c_,q_=math.cos(a),math.sin(a); r=lambda u,v:(x+u*c_-v*q_*f,y+u*q_+v*c_*f); add([r(0,0),r(16,-4),r(28,6)],GRN,6.5,True); [add([r(28,6),r(40,6+v),r(46,2+v*1.5)],GLD,6,True) for v in(-12,-2,9)]
claw(-92,-52,math.radians(205)); claw(94,58,math.radians(-28)); claw(96,-160,math.radians(20)); claw(-34,-134,math.radians(250))
# 頭（右向き）
HS=1.22; hh=lambda L:[(-20+x*HS,170+y*HS) for x,y in L]; ad=lambda L,c,st=6.2,sm=True:add(hh(L),c,st,sm)
ad([(-2,20),(12,31),(26,30),(36,22),(50,19),(62,25),(74,20),(77,9),(70,2)],GRN); ad([(70,2),(54,1),(38,-2),(24,-6),(18,-13)],GRN); ad([(18,-13),(34,-22),(52,-24),(66,-17),(64,-11),(48,-14),(30,-12)],GRN); ad([(66,-19),(52,-33),(30,-34),(10,-27),(-2,-16)],GRN)
for x in(30,42,54,65): ad([(x,0-(.06*(65-x))),(x+2.5,-7)],WHT,5,False)
ad([(26,-11),(44,-9),(58,-6),(70,-9),(80,-4)],RED,5.5); add(arc(-20+30*HS,170+18*HS,6.4,6.4,0,340,8),WHT,4.6); MK.append((-20+31*HS,170+18*HS,RED)); ad([(20,25),(30,27),(40,21)],RED,5)
ad([(8,30),(0,46),(-14,58),(-34,64)],GLD,6); ad([(-4,51),(-6,66),(-16,76)],GLD,6); ad([(18,32),(16,48),(4,64),(-12,82)],GLD,6)
for (x,y,a,l) in((-4,24,150,34),(-8,14,168,40),(-10,3,186,40),(-8,-9,204,38),(0,-20,222,34)): r_=math.radians(a); ad([(x,y),(x+l*.5*math.cos(r_),y+l*.5*math.sin(r_)+5),(x+l*math.cos(r_+.15),y+l*math.sin(r_+.15))],RED,6)
ad([(74,18),(92,30),(104,18),(110,-4),(122,-14)],WHT,6.4); ad([(66,22),(74,42),(92,52),(112,46),(120,56)],WHT,6.4); [ad([(x,-33),(x-3,-46),(x-9,-56)],WHT,6) for x in(20,34,48)]
# 龍が追う玉
add(arc(104,112,17,17,0,345,17),GLD,5.6); add(arc(104,112,8,8,0,320,7),WHT,5)
for a in range(0,360,40): r_=math.radians(a+15); add([(104+22*math.cos(r_),112+22*math.sin(r_)),(104+33*math.cos(r_+.22),112+33*math.sin(r_+.22))],RED,8)
MK=[(x*1.0,y*.93+12,c) for x,y,c in MK]
# 文字の「京都」
im=Image.new('L',(1500,760),0); ImageDraw.Draw(im).text((750,380),'長崎',font=ImageFont.truetype(SERIF,650,index=0),fill=255,anchor='mm'); A=np.array(im); KT=[]
def outl(img,st_,c,sc=.31,mn=60):
    for q in cv2.findContours(img,cv2.RETR_CCOMP,cv2.CHAIN_APPROX_NONE)[0]:
        q=q[:,0,:].astype(float); q=np.r_[q,q[:1]]; sl=np.r_[0,np.cumsum(np.hypot(*np.diff(q,axis=0).T))]
        if sl[-1]<mn: continue
        for u in np.arange(0,sl[-1]-st_*.4,st_): x,y=np.interp(u,sl,q[:,0]),np.interp(u,sl,q[:,1]); KT.append(((x-750)*sc,-(y-380)*sc,c if c!=9 else (RED if x<750 else GLD)))
outl((A>128).astype('uint8'),19,9); outl(cv2.erode((A>128).astype('uint8'),np.ones((25,25))),24,WHT)
for ex,ez,er,c in((-205,126,24,RED),(212,122,26,GLD),(-216,-104,20,GLD),(222,-100,21,RED),(6,158,21,RED),(4,-150,19,GLD)): # ランタン
    KT+=[(x,y,c) for x,y in arc(ex,ez,er,er*.84,0,345,int(er*.95))]+[(ex+q,ez+er*.98*u,GLD) for q in(-6,0,6) for u in(-1,1)]+[(ex,ez-er*(1.2+.24*u),c) for u in range(3)]+[(ex+q*er*.5,ez+er*.5*u,c) for q in(-1,1) for u in(-1,0,1)]
N=max(len(MK),len(KT)); rr=random.Random(1); 
def pad(L,sp): return L+[(sp*rr.uniform(-1.35,1.35),sp*rr.uniform(-.9,.95),rr.choice([RED,GLD,WHT])) for _ in range(N-len(L))]
KT=pad(KT,205); MK=pad(MK,235); MK.sort(key=lambda p:p[0]); KT.sort(key=lambda p:p[0]); print('drones',N)
D=640; CZ=356; dm=[led('d0',(1,.03,.04),19),led('d1',(.03,.75,.22),14),led('d2',(.03,.26,1),21),led('d3',(1,.42,.05),17),led('d4',(1,.80,.70),17)]; use=KT if os.environ.get('DR')=='moji' else MK
SM=1.0; pos=lambda p:(p[0]*SM,D,CZ+p[1]*SM); o=bulbs('drones',[(*pos(p),p[2]) for p in use],dm,1.55); DRONE=dict(o=o,A=MK,B=KT,D=D,CZ=CZ,SM=SM)
a=area((0,150,150),(0,0,0),160,36000,(1,.55,.42)); a.visible_glossy=False
YL=led('ryel',(1,.47,.028),2.8); RD=led('rred',(1,.05,.014),2.8); Q=[]; B=MB()
for x in(-18,-9,9,18): B.pole((x,6.8,0),(x,6.8,4.4),.05,BK,None,8)
for x0,x1 in((-18,-9),(9,18)): Q+=strings((x0,6.8,4.3),(x1,6.8,4.3),11,.5,None,.24)
B.done(); lamps(Q[::2],YL,.24); lamps(Q[1::2],RD,.24); [area((x,6.6,3.6),(x,5,0),3,70,(1,.55,.22)) for x in(-13,13)]
andon([(x,7.8,.03) for x in[-15+i*1.5 for i in range(21)]],.42,.21,4.5,14)
people([('Female_Adult_14',(3.2,6.2,.03),math.pi/2,-5),('Female_Adult_12',(3.95,6.4,.03),math.pi/2+.1,-26),('Business_Male_01',(-4.6,6.6,.03),math.pi/2,-14)])
hero_ride((-1.35,.2,.03),math.pi/2,crank=1.2)
cam=(-.35,-6.4,1.6); camera(cam,(0,60,16.8),28); area((1.5,-4.4,3.6),(-1.35,.2,1.1),2,75,(1,.80,.74))
save('n_drone',A1,A2)
