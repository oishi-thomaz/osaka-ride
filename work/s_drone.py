from su import *
from PIL import Image,ImageDraw,ImageFont
import numpy as np,cv2
s=reset(); world(top=(.005,.016,.062),hor=(.17,.080,.130),low=(.06,.05,.08)); haze(5200,(.085,.048,.078),1.5); palN()
# 千里南公園の池ごしに、団地の灯りと夜桜
T=Terra(34.7826,135.5072,350); Z0=-T.alt(0,0)-1.; land(T,6500,42,cy=2700,sea=False,zoff=Z0,hole=420); town(T,42000,near=430,zoff=Z0,pt=1.4,power=1.6,rmax=7000,skip=lambda x,y:y<390); led('hi1',(1,.2,.05),1); led('hi2',(1,.2,.05),1); R=random.Random(3)
poly_flat('ike',[(-420,8.6),(420,8.6),(420,196),(-420,196)],-1.1,water('ike',.9,.018,(.006,.012,.016),.04)); poly_flat('muko',[(-500,190),(500,190),(500,460),(-500,460)],-.3,forest('sibaf',(.010,.016,.008),(.035,.050,.020),1.2,.1))
sakuras([(-190+i*8.4+R.uniform(-2,2),199+R.uniform(-2,9)+6*math.sin(i*.4),-.3,R.uniform(8,11)) for i in range(46)],7000,.13,3); [spot((x,191,.2),(x+3,202,7),4200,(1,.62,.74),1.9) for x in range(-190,196,14)]
for i in range(70): leafy('mori',(R.uniform(-260,260),R.uniform(216,260),0),R.uniform(4,6.5),R.uniform(8,13),420,(.016,.030,.014),i,.9,trunk=False)
fc=[facade('kosou',lit=.72,power=1.6,shop=.3,cell=(3.0,2.9),warm=(1,.62,.30),pal=[(.50,.47,.42),(.44,.42,.39)])]; buildings([({'height':str(h)},[(x-w/2,y),(x+w/2,y),(x+w/2,y+11),(x-w/2,y+11)],int(x)*37+7411) for x,y,w,h in((-150,270,52,15),(-88,285,46,15),(-34,300,24,40),(12,292,24,43),(58,275,50,15),(112,288,46,15),(160,300,26,38),(-205,300,28,36))],fc,mat('roof',(.16,.16,.175),.8))
bulbs('kishi',[(-300+i*7+R.uniform(-2,2),192+R.uniform(-2,3),R.uniform(1.5,4),R.choice([4,4,0,1])) for i in range(86)],bmats(1.6),.42)
pv=ptex('pv','stone_pavers',2.2,wet=1,puddle=.46,tint=(.82,.74,.72)); poly_flat('path',[(-300,-70),(300,-70),(300,8.6),(-300,8.6)],.02,pv); B=MB(); B.box((0,8.9,-.9),(600,.7,2.1),ST); B.box((0,8.8,.22),(600,.5,.3),ST)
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
# 乾杯のビールジョッキ（描き下ろし）
def mug(cx,cy,rot,sx):
    c_,q_=math.cos(rot),math.sin(rot); tr=lambda x,y:(cx+(x*sx)*c_-y*q_,cy+(x*sx)*q_+y*c_); ad=lambda L,c,st=7.,sm=False:add([tr(x,y) for x,y in(smooth(L) if sm else L)],c,st)
    ad([(-44,52),(-42,-66),(-34,-76),(34,-76),(42,-66),(44,52)],BLU,6.2); ad([(-36,-68),(36,-68)],BLU,7)
    ad([(-44,34),(-66,36),(-80,20),(-80,-26),(-66,-44),(-43,-42)],BLU,6.4,True); ad([(-44,20),(-58,20),(-66,10),(-66,-18),(-58,-28),(-43,-28)],BLU,6.8,True)
    for i in range(7): # ビールの泡立つ縦の筋
        x=-32+i*10.7; ad([(x,38),(x,-60)],GLD,8.6)
    R_=random.Random(int(cx)); [MK.append((*tr(R_.uniform(-32,32),R_.uniform(-56,34)),WHT)) for _ in range(20)]
    for x,y,r in((-38,56,15),(-20,66,17),(2,70,19),(24,66,17),(40,56,14)): ad(arc(x,y,r,r*.92,-20,200,16),WHT,5.4)
    ad([(-48,48),(-40,42),(-30,47),(-18,40),(-6,46),(6,38),(18,46),(30,40),(46,48)],WHT,5.6,True); ad([(-42,42),(-43,20),(-38,14),(-34,22),(-34,40)],WHT,6,True)
    for x,y in((-24,56),(-8,58),(10,60),(26,56),(0,50),(-16,48),(18,50)): MK.append((*tr(x,y),WHT))
mug(-64,-4,math.radians(-13),1); mug(64,-4,math.radians(13),-1)
for a,l0,l1,c in((90,26,58,GLD),(68,24,46,WHT),(112,24,46,WHT),(46,30,56,RED),(134,30,56,RED),(24,60,78,GLD),(156,60,78,GLD)): r_=math.radians(a); add([(l0*math.cos(r_),86+l0*math.sin(r_)),(l1*math.cos(r_),86+l1*math.sin(r_))],c,7.5) # 乾杯の火花
for x,y in((-20,112),(22,116),(-46,128),(50,124),(0,158),(-74,112),(78,110)): add(arc(x,y,4.4,5.6,0,300,5),WHT,4.6)
for u in(-1,1): # 麦の穂
    P=smooth([(u*14,-196),(u*52,-172),(u*92,-134),(u*122,-92)],14); add(P,GRN,7.5)
    for i in range(16,len(P)-1,3): p=np.array(P[i]); d=np.array(P[i+1])-p; d/=np.linalg.norm(d)+1e-9; n_=np.array([-d[1],d[0]]); [add([tuple(p+n_*s_*3),tuple(p+n_*s_*9+d*6),tuple(p+n_*s_*8+d*15)],GLD,5.2) for s_ in(-1,1)]
def hana(x,y,r,c,c2=GLD):
    L=[]
    for i in range(5):
        a=math.radians(90+72*i); 
        for q,k in((-26,.62),(-19,.95),(-6,1.0),(0,.84),(6,1.0),(19,.95),(26,.62)): L.append((x+r*k*math.cos(a+math.radians(q)),y+r*k*math.sin(a+math.radians(q)),c))
        L.append((x+r*.32*math.cos(a),y+r*.32*math.sin(a),c2))
    return L
for x,y,r in((0,-214,19),(-150,96,17),(152,90,18),(-148,-150,15),(150,-156,16)): MK+=hana(x,y,r,RED)
MK=[(x*1.06,y*1.0+16,c) for x,y,c in MK]
im=Image.new('L',(1500,760),0); ImageDraw.Draw(im).text((750,380),'吹田',font=ImageFont.truetype(SERIF,650,index=0),fill=255,anchor='mm'); A=np.array(im); KT=[]
def outl(img,st_,c,sc=.31,mn=60):
    for q in cv2.findContours(img,cv2.RETR_CCOMP,cv2.CHAIN_APPROX_NONE)[0]:
        q=q[:,0,:].astype(float); q=np.r_[q,q[:1]]; sl=np.r_[0,np.cumsum(np.hypot(*np.diff(q,axis=0).T))]
        if sl[-1]<mn: continue
        for u in np.arange(0,sl[-1]-st_*.4,st_): x,y=np.interp(u,sl,q[:,0]),np.interp(u,sl,q[:,1]); KT.append(((x-750)*sc,-(y-380)*sc,c if c!=9 else (RED if x<750 else GLD)))
outl((A>128).astype('uint8'),19,9); outl(cv2.erode((A>128).astype('uint8'),np.ones((25,25))),24,WHT)
for ex,ez,er in((-205,120,27),(208,124,29),(-212,-104,24),(214,-100,26),(6,158,25),(2,-156,23),(-110,150,14),(112,-150,14),(120,152,13),(-108,-146,13)): KT+=hana(ex,ez,er,RED)
N=max(len(MK),len(KT)); rr=random.Random(1); 
def pad(L,sp): return L+[(sp*rr.uniform(-1.35,1.35),sp*rr.uniform(-.9,.95),rr.choice([RED,GLD,WHT])) for _ in range(N-len(L))]
KT=pad(KT,205); MK=pad(MK,235); MK.sort(key=lambda p:p[0]); KT.sort(key=lambda p:p[0]); print('drones',N)
D=640; CZ=350; dm=[led('d0',(1,.10,.30),19),led('d1',(.05,.75,.20),14),led('d2',(.16,.50,1),20),led('d3',(1,.40,.04),18),led('d4',(1,.82,.74),17)]; use=KT if os.environ.get('DR')=='moji' else MK
SM=1.0; pos=lambda p:(p[0]*SM,D,CZ+p[1]*SM); o=bulbs('drones',[(*pos(p),p[2]) for p in use],dm,1.55); DRONE=dict(o=o,A=MK,B=KT,D=D,CZ=CZ,SM=SM)
a=area((0,150,150),(0,0,0),160,36000,(1,.52,.46)); a.visible_glossy=False
sakuras([(-8.2,5.6,0,6.6),(8.6,5.2,0,7.0),(-15,4.4,0,7),(16,4.8,0,7)],17000,.058,4); [spot((u*6.4,3.6,.2),(u*8.4,5.4,4.8),620,(1,.72,.78),1.9) for u in(-1,1)]; petals_ground(-9,9,-6,8.4,.03,6000,5)
andon([(x,7.8,.03) for x in[-15+i*1.5 for i in range(21)]],.42,.21,4.5,14)
people([('Female_Adult_14',(3.0,6.2,.03),math.pi/2,-5),('Female_Adult_12',(3.75,6.4,.03),math.pi/2+.1,-26),('Business_Male_01',(-4.4,6.6,.03),math.pi/2,-14)])
hero_ride((-1.35,.2,.03),math.pi/2,crank=1.2)
cam=(-.35,-6.4,1.6); camera(cam,(0,60,16.8),28); area((1.5,-4.4,3.6),(-1.35,.2,1.1),2,75,(1,.80,.74))
save('s_drone',A1,A2)
