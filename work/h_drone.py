from common import *
from PIL import Image,ImageDraw,ImageFont
import numpy as np
s=reset(); world(top=(.004,.022,.055),hor=(.075,.115,.155),low=(.05,.08,.1)); haze(3200,(.06,.09,.125))
# 淀川の右岸（十三側）から南の梅田を見る。+Y が梅田（南）
M=OSM('osakasta',34.7120,135.4945,180); N=OSM('skybldg',34.7120,135.4945,180)
F=[facade('f1',lit=.6,power=3.2),facade('f2',lit=.65,cell=(3.2,3.8),glassy=.6,pal=[(.12,.13,.15),(.3,.3,.3),(.2,.21,.23),(.45,.44,.42)],power=2.4)]; RF=mat('roof',(.12,.12,.125),.8)
seen=set(); P=[]
for q in list(M.polys('building'))+list(N.polys('building')):
    if q[2] not in seen: seen.add(q[2]); P.append(q)
OFF=0
buildings(P,F,RF,skip=lambda t,p,i:min(y for x,y in p)<540)
random.seed(2); far=[]
for i in range(420):
    x=random.uniform(-2600,2600); y=random.uniform(560,1900); w=random.uniform(14,40); d=random.uniform(12,30); c=math.exp(-(x/600)**2); far.append(({'height':str(random.uniform(10,26)+c*random.choice([0,10,30,60]))},[(x,y),(x+w,y),(x+w,y+d),(x,y+d)],i*37+5))
buildings(far,F,RF)
# 川
g=G('water'); tc=g.n('ShaderNodeTexCoord'); mp=g.n('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(.16,.55,1); g.t.links.new(tc.outputs['Object'],mp.inputs[0]); n1=g.n('ShaderNodeTexNoise'); n1.inputs['Scale'].default_value=1.; n1.inputs['Detail'].default_value=4; g.t.links.new(mp.outputs[0],n1.inputs['Vector']); bp=g.n('ShaderNodeBump'); bp.inputs['Distance'].default_value=.22; bp.inputs['Strength'].default_value=.5; g.t.links.new(n1.outputs[0],bp.inputs['Height']); g.t.links.new(bp.outputs[0],g.b.inputs['Normal']); g.set('Base Color',(.006,.014,.018,1)); g.set('Roughness',.06); 
poly_flat('w',[(-4000,17),(4000,17),(4000,530),(-4000,530)],-.9,finish(g)); poly_flat('fb',[(-4000,530),(4000,530),(4000,4000),(-4000,4000)],-.5,mat('bank',(.03,.035,.03),.9),1.5)
for i in range(90): box('bl',(-900+i*20,533,3),(1.2,.4,.6),led('bankl',(1,.66,.34),40))
# 新十三大橋っぽい橋の灯り（左奥）
bm=mat('brd',(.12,.13,.14),.6); box('bdg',(-300,300,11),(14,560,2.4),bm).rotation_euler.z=.35
for i in range(28): 
    t=-1+2*i/27; x=-300-math.sin(.35)*280*t; y=300+math.cos(.35)*280*t; box('bdl',(x,y,17),(.9,.9,.9),led('bankl',(1,.66,.34),40)); 
    if i%5==0: box('pier',(x,y,5),(4,4,11),bm)
# 河川敷
gr=ptex('gr','clean_asphalt',3.0,wet=1,puddle=.42,tint=(.62,.68,.74)); poly_flat('path',[(-400,-2.2),(400,-2.2),(400,3.4),(-400,3.4)],.02,gr)
dirt=mat('dirt',(.035,.040,.022),.95); poly_flat('gnd',[(-4000,-900),(4000,-900),(4000,17.2),(-4000,17.2)],0,dirt); wl=mat('line',(.62,.63,.62),.5); rects('l',[(0,.6,800,.12,0)],.028,wl)
R=random.Random(1); vs=[];fs=[]
def blades(n,x0,x1,y0,y1,h,skip=None):
    for i in range(n):
        x,y=R.uniform(x0,x1),R.uniform(y0,y1); 
        if -2.3<y<3.5: continue
        hh=h*R.uniform(.5,1.3); a=R.uniform(0,6.28); w=.012+.006*h; lx,ly=R.gauss(0,.25)*hh,R.gauss(0,.25)*hh; k=len(vs); vs.extend([(x-w*math.cos(a),y-w*math.sin(a),0),(x+w*math.cos(a),y+w*math.sin(a),0),(x+lx*.5,y+ly*.5,hh*.6),(x+lx,y+ly,hh)]); fs.extend([(k,k+1,k+2),(k,k+2,k+3)])
blades(60000,-14,14,-9,16.8,.16); blades(16000,-40,40,13,17,.75)
meshobj('grass',vs,fs,mat('grass',(.16,.145,.065),.8))
# ドローン（大阪の文字の輪郭に並べる）
im=Image.new('L',(1500,700),0); d=ImageDraw.Draw(im); d.text((750,350),'大阪',font=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc',620,index=0),fill=255,anchor='mm')
import cv2
A=np.array(im); cn,_=cv2.findContours((A>128).astype('uint8'),cv2.RETR_CCOMP,cv2.CHAIN_APPROX_NONE); pts=[]
for c in cn:
    c=c[:,0,:].astype(float); q=np.r_[c,c[:1]]; sl=np.r_[0,np.cumsum(np.hypot(*np.diff(q,axis=0).T))]; n=max(6,int(sl[-1]/19)); pts+=[(np.interp(u,sl,q[:,0]),np.interp(u,sl,q[:,1])) for u in np.arange(n)*sl[-1]/n]
print('drones',len(pts))
D=700; S=.29; cx,cz=0,282; col=[led('dr1',(1,.10,.42),30),led('dr2',(.5,.14,1),30),led('dr3',(.05,.36,1),30),led('dr4',(1,.62,.25),22)]
vs=[];fs=[];mi=[]
def dot(p,r,m):
    n=len(vs); vs.extend([(p[0]+a*r,p[1]+b*r,p[2]+c*r) for a,b,c in((1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1))]); fs.extend([(n+4,n,n+2),(n+4,n+2,n+1),(n+4,n+1,n+3),(n+4,n+3,n),(n+5,n+2,n),(n+5,n+1,n+2),(n+5,n+3,n+1),(n+5,n,n+3)]); mi.extend([m]*8)
for x,y in pts: dot((cx+(x-750)*S,D+(x-750)*.05,cz-(y-350)*S),1.05,0 if x<750 else 1)
im2=cv2.erode((A>128).astype('uint8'),np.ones((27,27))); cn2,_=cv2.findContours(im2,cv2.RETR_CCOMP,cv2.CHAIN_APPROX_NONE)
for c in cn2:
    c=c[:,0,:].astype(float); q=np.r_[c,c[:1]]; sl=np.r_[0,np.cumsum(np.hypot(*np.diff(q,axis=0).T))]
    if sl[-1]<60: continue
    for u in np.arange(0,sl[-1],24): x,y=np.interp(u,sl,q[:,0]),np.interp(u,sl,q[:,1]); dot((cx+(x-750)*S,D+(x-750)*.05,cz-(y-350)*S),.8,3)
Rz=random.Random(7)
for ex,ez,er,m in((-205,395,26,2),(212,385,30,0),(-228,250,17,3),(232,262,18,1),(0,420,20,3)): # 雪の結晶
    for k in range(6):
        a=k*math.pi/3
        for j in range(1,8): dot((cx+ex+er*j/7*math.cos(a),D,ez+er*j/7*math.sin(a)),.72,m)
        for sg in(-1,1):
            for j in(1,2): bx,bz=er*.62*math.cos(a),er*.62*math.sin(a); dot((cx+ex+bx+er*.16*j*math.cos(a+sg*.9),D,ez+bz+er*.16*j*math.sin(a+sg*.9)),.72,m)
for i in range(120): a=Rz.uniform(0,6.283); r=Rz.uniform(150,290); dot((cx+r*math.cos(a),D+Rz.uniform(-20,20),300+r*.55*math.sin(a)),.5,Rz.choice([2,3,1]))
for k in(0,1,2):
    for i in range(90): t=-1+2*i/89; dot((cx+t*235,D,cz-112-k*17+9*math.sin(t*7+k*.8)),.95,2)
o=meshobj('drones',vs,fs,col); o.data.polygons.foreach_set('material_index',mi)
a=area((0,150,150),(0,0,0),160,52000,(.85,.40,.95)); a.visible_glossy=False
for x in(-26,30): lamp((x,5.5,0),5.2,1.0,-math.pi/2,150,(1,.78,.5))
hero_ride((-1.35,.2,.03),math.pi/2-.0,crank=1.2,tilt=.0); 
B=bpy.data.objects['bike']; 
cam=(-.35,-6.0,1.55); camera(cam,(0,60,15.6),29); area((1.5,-4,3.6),(-1.35,.2,1.1),2,75,(.95,.7,.95))
save('h_drone',A1,A2)
