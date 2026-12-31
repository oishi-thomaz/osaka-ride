from nw import *
s=reset(); sky_n(); haze(600,(.095,.058,.075)); palN()
# 中島川：Y 方向に流れ、眼鏡橋は x 方向に架かる。長さ22m・高さ5.5m
IS=G('ishi_m'); tc=IS.n('ShaderNodeTexCoord'); v=IS.n('ShaderNodeTexBrick'); v.inputs['Scale'].default_value=1; v.squash=.72; v.squash_frequency=3; v.inputs['Mortar Size'].default_value=.018; v.inputs['Brick Width'].default_value=.62; v.inputs['Row Height'].default_value=.34; v.offset=.46; cx=IS.n('ShaderNodeCombineXYZ'); sx=IS.n('ShaderNodeSeparateXYZ'); IS.t.links.new(tc.outputs['Object'],sx.inputs[0]); IS.put(cx.inputs[0],IS.m2('ADD',sx.outputs[0],sx.outputs[1])); IS.put(cx.inputs[1],sx.outputs[2]); nw_=IS.n('ShaderNodeTexNoise'); nw_.inputs['Scale'].default_value=1.7; IS.t.links.new(tc.outputs['Object'],nw_.inputs['Vector']); sv=IS.n('ShaderNodeVectorMath',operation='SCALE'); sv.inputs[3].default_value=.17; IS.t.links.new(nw_.outputs[1],sv.inputs[0]); av=IS.n('ShaderNodeVectorMath',operation='ADD'); IS.t.links.new(cx.outputs[0],av.inputs[0]); IS.t.links.new(sv.outputs[0],av.inputs[1]); IS.t.links.new(av.outputs[0],v.inputs['Vector']); v.inputs['Color1'].default_value=(.34,.31,.27,1); v.inputs['Color2'].default_value=(.52,.48,.42,1); v.inputs['Mortar'].default_value=(.03,.027,.024,1); no=IS.n('ShaderNodeTexNoise'); no.inputs['Scale'].default_value=3; no.inputs['Detail'].default_value=6; IS.t.links.new(tc.outputs['Object'],no.inputs['Vector']); IS.set('Base Color',IS.mix(IS.m2('MULTIPLY',no.outputs[0],.6),v.outputs[0],(.12,.115,.10))); IS.set('Roughness',.85); bp=IS.n('ShaderNodeBump'); bp.inputs['Distance'].default_value=.05; IS.put(bp.inputs['Height'],IS.m2('ADD',IS.m2('SUBTRACT',1,v.outputs[1]),IS.m2('MULTIPLY',no.outputs[0],.5))); IS.t.links.new(bp.outputs[0],IS.b.inputs['Normal']); IS=finish(IS)
B=MB(); r=4.35; W=1.85; cxs=(-4.75,4.75); top=lambda x:5.05+.55*(1-(x/11)**2); n=72; xs=[-11+22*i/n for i in range(n+1)]
def under(x):
    for c in cxs:
        if abs(x-c)<r: return math.sqrt(r*r-(x-c)**2)
    return 0
for sd in(-1,1): B.add([(x,sd*W,z) for x in xs for z in(max(-.6,under(x)-.0) if under(x)>0 else -.6,top(x))],[((2*i,2*i+2,2*i+3,2*i+1) if sd<0 else (2*i+1,2*i+3,2*i+2,2*i)) for i in range(n)],IS)
for c in cxs: # 輪石と裏側
    K=[(c+r*math.cos(math.pi*i/28),r*math.sin(math.pi*i/28)) for i in range(29)]; B.grid(lambda i,j:V((K[round(i)][0],-W+2*W*j,K[round(i)][1])),28,1,IS) if False else B.add([(x,y,z) for x,z in K for y in(-W,W)],[(2*i,2*i+1,2*i+3,2*i+2) for i in range(28)],IS)
    for i in range(23): a=math.pi*(i+.5)/23; [B.box((c+(r+.26)*math.cos(a),sd*(W+.03),(r+.26)*math.sin(a)),(.52,.10,.56),mat('waishi',(.44,.41,.36),.85),0,0,-a) for sd in(-1,1)]
B.add([(x,y,top(x)) for x in xs for y in(-W,W)],[(2*i,2*i+2,2*i+3,2*i+1) for i in range(n)],ST)
for sd in(-1,1):
    for i in range(n): B.beam((xs[i],sd*W,top(xs[i])+.72),(xs[i+1],sd*W,top(xs[i+1])+.72),.26,.17,ST); B.beam((xs[i],sd*W,top(xs[i])+.10),(xs[i+1],sd*W,top(xs[i+1])+.10),.26,.2,ST)
    for i in range(0,n+1,4): B.box((xs[i],sd*W,top(xs[i])+.52),(.24,.28,1.05),ST); B.pole((xs[i],sd*W,top(xs[i])+1.04),(xs[i],sd*W,top(xs[i])+1.22),.13,ST,.04,8)
    for i in range(n*2): x=-11+22*(i+.5)/(2*n); B.box((x,sd*W,top(x)+.42),(.07,.10,.55),ST)
B.box((0,-W-.5,.6),(1.4,1.2,1.9),IS); 
# 石垣の護岸と両岸の道
for u in(-1,1):
    B.add([(u*10.6,-40,-.6),(u*10.6,90,-.6),(u*11.2,90,4.7),(u*11.2,-40,4.7)],[(0,1,2,3) if u<0 else (3,2,1,0)],IS); B.box((u*11.4,25,4.95),(.4,130,.5),ST); B.box((u*9.6,25,-.1),(2.2,130,.6),ST)
    for z in(5.35,5.75): B.box((u*11.4,25,z+.1),(.07,130,.07),WD); [B.box((u*11.4,-39+i*2,5.55),(.12,.12,.9),WD) for i in range(65)] if z<5.5 else None
B.done('megane'); poly_flat('kw',[(-10.6,-60),(10.6,-60),(10.6,90),(-10.6,90)],0,water('kawa',.8,.016,(.006,.012,.012),.03)); pv=ptex('pv','stone_pavers',2.,wet=1,puddle=.3,tint=(.7,.66,.62)); [poly_flat('pv',[(u*11.2,-60),(u*40,-60),(u*40,90),(u*11.2,90)],4.7,pv) for u in(-1,1)]
rocks([(random.Random(i).uniform(-9,9),7+random.Random(i+9).uniform(0,14),-.05,random.Random(i+5).uniform(.2,.5)) for i in range(50)],3); [box('tobi',(-7.5+i*1.15,-9.2,.02),(.72,.72,.5),ST,None,.05) for i in range(14)]
# 黄色いランタン：川を渡して何十本も
YL=led('ryel',(1,.47,.028),2.7); L=[]; Lb=[]
for k in range(22):
    y=-7.4+k*2.3 if k<5 else 4+ (k-5)*2.6; L+=strings((-11,y,9.9+.3*math.sin(k)),(11,y,9.4+.3*math.cos(k)),14,1.15,None,.42)
lamps(L,YL,.46); fl=mat('hata',(.60,.05,.02),.7,emit=(1,.09,.02),es=.45); B=MB()
for i,p in enumerate(L):
    if i%2==0: B.add([(p[0]+.55,p[1],p[2]+.45),(p[0]+1.05,p[1],p[2]+.42),(p[0]+.8,p[1]+.02,p[2]-.35)],[(0,1,2),(2,1,0)],fl)
B.done('hata')
for u in(-1,1): lamps([(u*11.6,-9+i*1.25,7.3) for i in range(60)],YL,.32); B=MB(); [B.pole((u*11.7,-9+i*7.5,4.7),(u*11.7,-9+i*7.5,9.6),.07,BK) for i in range(11)]; B.done()
for y in(-6,-1,4,12,22,34): area((0,y,8),(0,y,0),9,420,(1,.60,.16))
for u in(-1,1): spot((u*4.7,-5.2,.35),(u*4.7,-1.5,4),520,(1,.76,.46),1.9); spot((u*4.7,0,.3),(u*4.7,.2,4.3),260,(1,.70,.36),2.4); spot((u*9,-6,.6),(u*8,-1.6,4),360,(1,.74,.42),1.5)
# 両岸の家と柳
K=cityrow(-30,80,17,23,(8,10,12,15,18),names=['カステラ','喫茶','長崎','宿','べっ甲']) if False else None
F=[facade('m1',lit=.7,power=2.0,shop=1.3,warm=(1,.68,.36)),facade('m2',lit=.62,power=1.9,cell=(3.2,3.6),shop=1.3,pal=[(.36,.33,.30),(.24,.22,.21),(.44,.41,.36)])]; bl=[]; R=random.Random(5)
for u in(-1,1):
    y=-16
    while y<84: w=R.uniform(7,12); h=R.choice([6,8,10,13]); x=sorted((u*18,u*30)); bl.append(({'height':str(4.7+h),'min_height':'4.7'},[(x[0],y),(x[1],y),(x[1],y+w),(x[0],y+w)],int(y*9)*37+u)); y+=w+.3
buildings(bl,F,mat('roof',(.12,.12,.125),.8))
for u in(-1,1):
    for i,y in enumerate((5,16,28,41)): leafy('yanagi',(u*13.6,y,4.7),2.3,6.2,3600,(.045,.075,.02),i+u,.12); spot((u*13,y-1.6,5),(u*13.6,y,9.5),300,(1,.78,.42),1.6)
from terra import Terra,land,town
T=Terra(32.7472,129.8800,48); land(T,6000,60,cy=3300,zoff=-4,sea=False,hole=260); town(T,9000,near=300,zoff=-4,pt=1.1,power=3,rmax=3600,road=False,skip=lambda x,y:y<120)
people([('Female_Adult_14',(-2.2,.9,top(-2.2)),0,-5),('Male_Adult_17',(-1.5,1.1,top(-1.5)),0,-26),('Female_Adult_12',(4.2,.2,top(4.2)),math.pi,-14),('Business_Male_01',(6.6,-.4,top(6.6)),0,-10)])
cam=(.9,-19.5,2.3); camera(cam,(0,0,6.1),24)
save('n_megane',A1,A2)
