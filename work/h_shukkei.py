from hi import *
s=reset(); sky_s(.9); haze(420,HZS); palN()
# 縮景園：濯纓池と跨虹橋（高く反った石のアーチ橋）
g=G('isiK'); tc=g.n('ShaderNodeTexCoord'); v=g.n('ShaderNodeTexVoronoi',feature='DISTANCE_TO_EDGE'); w=g.n('ShaderNodeTexVoronoi')
for n in(v,w): n.inputs['Scale'].default_value=2.3; g.t.links.new(tc.outputs['Object'],n.inputs['Vector'])
sp=g.n('ShaderNodeSeparateColor'); g.t.links.new(w.outputs['Color'],sp.inputs[0]); g.set('Base Color',g.mix(g.m2('LESS_THAN',v.outputs[0],.022),g.mix(sp.outputs[0],(.27,.255,.225),(.50,.475,.42)),(.025,.025,.02))); g.set('Roughness',.88); bp=g.n('ShaderNodeBump'); bp.inputs['Distance'].default_value=.07; g.put(bp.inputs['Height'],g.m2('MINIMUM',v.outputs[0],.10)); bp.inputs['Strength'].default_value=1; g.t.links.new(bp.outputs[0],g.b.inputs['Normal']); IS=finish(g)
B=MB(); W=1.5; hx=6.2; zt=lambda x:1.1+3.1*math.cos(min(1,abs(x)/hx)*math.pi/2)**.9; r=2.35; n=60; xs=[-hx+2*hx*i/n for i in range(n+1)]; zu=lambda x:(.15+math.sqrt(max(0,r*r-x*x))*1.22) if abs(x)<r else -1.
for sd in(-1,1): B.add([(x,sd*W,z) for x in xs for z in(zu(x),zt(x))],[((2*i,2*i+2,2*i+3,2*i+1) if sd<0 else (2*i+1,2*i+3,2*i+2,2*i)) for i in range(n)],IS)
B.add([(x,y,zt(x)) for x in xs for y in(-W,W)],[(2*i,2*i+2,2*i+3,2*i+1) for i in range(n)],ST); B.add([(x,y,zu(x)) for x in xs if abs(x)<=r for y in(-W,W)],[(2*i,2*i+1,2*i+3,2*i+2) for i in range(len([x for x in xs if abs(x)<=r])-1)],IS)
for i in range(17): a=math.pi*(i+.5)/17; [B.box(((r+.22)*math.cos(a),sd*(W+.03),.15+(r+.22)*1.22*math.sin(a)),(.46,.10,.44),mat('wa_i',(.50,.48,.43),.85),0,0,-a) for sd in(-1,1)]
for sd in(-1,1):
    for i in range(n): B.beam((xs[i],sd*W,zt(xs[i])+.16),(xs[i+1],sd*W,zt(xs[i+1])+.16),.26,.34,ST)
B.done('kokou'); poly_flat('ike',[(-60,-30),(60,-30),(60,60),(-60,60)],0,water('ike_k',1.0,.014,(.008,.018,.014),.025))
gr=forest('sibaf',(.014,.026,.008),(.055,.095,.024),5,.05); R=random.Random(7)
def sima(cx,cy,rx,ry,h,sd):
    r_=random.Random(sd); K=[]; N=34
    for i in range(N): a=i*2*math.pi/N; q=1+.16*math.sin(3*a+sd)+.08*math.sin(7*a); K.append((cx+rx*q*math.cos(a),cy+ry*q*math.sin(a)))
    vs=[(x,y,-.2) for x,y in K]+[(cx+(x-cx)*.96,cy+(y-cy)*.96,.35) for x,y in K]+[(cx+(x-cx)*.6,cy+(y-cy)*.6,h) for x,y in K]+[(cx,cy,h*1.12)]; fs=[(k*N+i,k*N+(i+1)%N,(k+1)*N+(i+1)%N,(k+1)*N+i) for k in(0,1) for i in range(N)]+[(2*N+i,2*N+(i+1)%N,3*N) for i in range(N)]; meshobj('sima',vs,fs,gr,smooth=True); rocks([(x+r_.uniform(-.2,.2),y+r_.uniform(-.2,.2),.05,r_.uniform(.25,.75)) for x,y in K],sd); return K
sima(-9.6,1.0,4.4,3.6,1.0,1); sima(9.8,1.2,4.6,3.8,1.1,2); sima(-4.0,15,7,3.4,1.3,3); sima(9,17,7,3.6,1.5,4); sima(0,40,46,12,2.2,5); sima(-24,8,8,7,1.6,6); sima(25,9,8,7,1.6,7)
ms=[mat('tama',(.05,.10,.025),.7),mat('tama2',(.065,.12,.03),.7)]
def tama(x,y,z,r,i): leafy('tama',(x,y,z),r,r*.45,2200,(.045,.090,.024),i,.055,trunk=False)
for i,(x,y,r) in enumerate(((-7.2,-1.2,.7),(-8.4,-1.8,.9),(-10.2,-1.6,.8),(7.4,-1.0,.75),(8.9,-1.8,.95),(11,-1.5,.8),(-3,12.6,.9),(-5.5,12.9,1.1),(6.5,14.2,1.),(9,14.,1.2),(-1,13.4,.8))): tama(x,y,.7,r,i)
def turou(x,y,z,k=1.):
    B=MB(place(x,y,z)); B.pole((0,0,0),(0,0,.14*k),.34*k,IS,.30*k,6); B.pole((0,0,.14*k),(0,0,.95*k),.12*k,IS,None,10); B.pole((0,0,.95*k),(0,0,1.10*k),.18*k,IS,.34*k,6); B.pole((0,0,1.10*k),(0,0,1.44*k),.22*k,led('turo',(1,.56,.20),5),None,6); [B.pole((.22*k*math.cos(a),.22*k*math.sin(a),1.1*k),(.22*k*math.cos(a),.22*k*math.sin(a),1.44*k),.035*k,IS,None,5) for a in[i*1.0472 for i in range(6)]]; B.pole((0,0,1.44*k),(0,0,1.66*k),.50*k,IS,.10*k,6); B.pole((0,0,1.66*k),(0,0,1.86*k),.09*k,IS,.02,8); B.done('turou'); q=point((x,y-.35,z+1.3*k),26,(1,.60,.26),.1); q.visible_glossy=False
turou(-6.6,-.6,.55,1.1); turou(8.1,.2,.9,1.25); turou(-2.2,12.9,.9); turou(10.6,14.6,1.3); turou(-20,2,.8); turou(20,3,.8)
import importlib
src=open('h_castle.py').read(); i=src.index("def matu("); j=src.index("for i,(x,y,h) in enumerate(((-17,57"); exec(src[i:j])
for i,(x,y,z,h) in enumerate(((-9.4,2.4,1.0,5.0),(10.6,2.6,1.1,5.6),(-6.5,16,1.3,6),(12,18,1.5,6.5),(3.4,18.6,1.,5))): matu(x,y,z,h,i+20); spot((x+1.2,y-2.6,z+.2),(x,y,z+h*.8),420,(1,.80,.44),1.7)
for i in range(44): x=-44+i*2.05; leafy('moriK',(x,34+R.uniform(-5,7),1),R.uniform(2.2,3.6),R.uniform(4.5,8.5),2600,R.choice([(.030,.062,.018),(.045,.085,.022),(.035,.075,.030)]),i,.20)
for x in range(-36,40,7): spot((x,27.5,1.2),(x+1,34,7),1500,[(1,.76,.36),(.70,1,.46),(1,.60,.30)][(x//7)%3],1.8)
for i,(x,y) in enumerate(((-15,3),(-18,7),(-25,6),(16,4),(19,8),(26,7),(-21,13),(22,14))): leafy('moriL',(x,y,1),2.6,5+.3*(i%3),4200,(.036,.074,.020),i+60,.13); spot((x*.86,y-3,1.2),(x,y,6),620,(1,.78,.40),1.8)
# 清風館：茅ぶきの数寄屋
B=MB(place(-3.5,30,1.8)); B.box((0,3,1.5),(13,6,3),WP); [B.box((-5.6+i*1.6,-.05,1.35),(1.45,.06,2.1),mat('shojiH',(.8,.74,.62),.8,emit=(1,.66,.34),es=1.8)) for i in range(8)]; [B.box((-6.4+i*.8,-.10,1.35),(.06,.06,2.2),WD) for i in range(17)]; B.box((0,-1,.3),(13.4,1.8,.14),WL); B.T=place(-3.5,33,1.8); irimoya(B,8.2,4.6,2.9,4.6,2.0,4.4,6.4,.2,True,.3,WP,WD,None,.6,.1,.5); B.done('seifu')
people([('Female_Adult_14',(-1.1,.3,zt(-1.1)),0,-5),('Male_Adult_17',(-.2,.5,zt(-.2)),0,-26)])
bulbs('hotaru',[(R.uniform(-9,9),R.uniform(-3,14),R.uniform(.5,3.4),0) for _ in range(46)],[led('hotaru',(.72,1,.18),14)],.022)
area((0,-7,4.5),(0,0,2),4,140,(1,.80,.50)); spot((-4,-4.5,.3),(-1,0,2.6),380,(1,.80,.50),1.5); spot((4,-4.5,.3),(1,0,2.6),380,(1,.80,.50),1.5)
B2=[(R.uniform(-90,90),R.uniform(90,190)) for _ in range(26)]; buildings([({'height':str(R.choice([24,32,40,48]))},[(x,y),(x+15,y),(x+15,y+12),(x,y+12)],i*37+5) for i,(x,y) in enumerate(B2)],[facade('n1',lit=.55,power=1.3,shop=.3)],mat('roof',(.12,.12,.125),.8))
cam=(1.6,-22.5,2.9); camera(cam,(0,0,4.0),26)
save('h_shukkei',A1,A2)
