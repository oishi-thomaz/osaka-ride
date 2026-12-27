from common import *
s=reset(); world(top=(.016,.030,.12),hor=(.19,.12,.25)); haze(3000,(.12,.085,.18))
la,lo=34.65250,135.50632
M=OSM('tsutenkaku',la,lo,0); N=OSM('harukas',la,lo,0); seen=set(); P=[]
for q in list(M.polys('building'))+list(N.polys('building')):
    if q[2] not in seen: seen.add(q[2]); P.append(q)
hx,hy=N.xy(34.64583,135.51394); print('harukas',hx,hy,len(P))
W=dict(lit=.6,power=1.8,warm=(1,.62,.28),coolf=.14)
F=[facade('f1',shop=1.1,cell=(2.0,3.2),pal=[(.36,.34,.31),(.45,.42,.38),(.25,.2,.17),(.5,.48,.45),(.3,.3,.31)],**W),facade('f2',cell=(3.0,3.4),glassy=.4,pal=[(.42,.41,.4),(.3,.3,.3),(.24,.24,.25),(.52,.5,.47)],shop=1.1,**W)]; RF=hmat('roof2',(.12,.115,.13))
hf=lambda t,p,i:height(t,p,i,lambda a:random.choice([6,7,8,9,11,14]) if a<160 else random.choice([14,20,26,32]) if a<900 else random.choice([18,28,36]))
sk=lambda t,p,i:any(math.hypot(x,y)<17 for x,y in p) or any(math.hypot(x-hx,y-hy)<48 for x,y in p) or t.get('building')=='roof'
buildings(P,F,RF,skip=sk,hfun=hf); rooftop(P,mat('rt',(.26,.26,.27),.7),hf,skip=sk,maxd=420)
random.seed(4); far=[]
for i in range(5200):
    a=random.uniform(math.radians(-100),math.radians(10)); r=random.uniform(950,1.)*0+950+4600*random.random()**1.3; x,y=r*math.cos(a),r*math.sin(a)
    if math.hypot(x-hx,y-hy)<120: continue
    w=random.uniform(9,28)*(1+r/5000); d=random.uniform(9,24)*(1+r/5000); far.append(({'height':str(random.choice([6,7,8,9,12,18,26,38]))},[(x,y),(x+w,y),(x+w,y+d),(x,y+d)],i*37+3))
buildings(far,F,RF)
gnd=hmat('gr',(.09,.085,.09)); poly_flat('gnd',[(-9000,-9000),(9000,-9000),(9000,9000),(-9000,9000)],-.05,gnd)
rl=G('road'); no=rl.n('ShaderNodeTexNoise'); no.inputs['Scale'].default_value=.09; tc=rl.n('ShaderNodeTexCoord'); rl.t.links.new(tc.outputs['Object'],no.inputs['Vector']); rl.set('Base Color',(.05,.05,.055,1)); rl.set('Roughness',.3); rl.set('Emission Color',(1,.60,.28,1)); rl.set('Emission Strength',rl.m2('MULTIPLY',rl.m2('POWER',no.outputs[0],2.6),3.0)); rm=finish(rl); seen=set(); L=[]
for O in(M,N):
    for t,g in O.roads(RW.keys()):
        k=(round(g[0][0]),round(g[0][1]),len(g)); 
        if k in seen or t.get('tunnel'): continue
        seen.add(k); L.append((g,RW[t['highway']],0))
ribbons('roads',L,.05,rm)
pts=[];R=random.Random(1)
for g,w,_ in L:
    for a,b in zip(g,g[1:]):
        d=math.dist(a,b); n=int(d/22+R.random())
        for i in range(n): t=R.random(); pts.append((a[0]+(b[0]-a[0])*t+R.uniform(-w,w)*.45,a[1]+(b[1]-a[1])*t+R.uniform(-w,w)*.45,R.uniform(3,6)))
for i in range(5000): a=R.uniform(-1.75,.2); r=950+4800*R.random()**1.2; pts.append((r*math.cos(a),r*math.sin(a),R.uniform(4,14)))
vs=[];fs=[];mi=[]
for p in pts:
    q=.32*(1+math.hypot(p[0],p[1])/700); n=len(vs); vs+=[(p[0]+a*q,p[1]+b*q,p[2]+c*q) for a,b,c in((1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1))]; fs+=[(n+4,n,n+2),(n+4,n+2,n+1),(n+4,n+1,n+3),(n+4,n+3,n),(n+5,n+2,n),(n+5,n+1,n+2),(n+5,n+3,n+1),(n+5,n,n+3)]; mi+=[R.choice([0,0,0,1,2])]*8
o=meshobj('sl',vs,fs,[led('s1',(1,.42,.10),14),led('s2',(1,.72,.42),14),led('s3',(.25,.5,1),12)]); o.data.polygons.foreach_set('material_index',mi)
PKM=hmat('park',(.05,.075,.04))
for t,p,i in list(M.polys('leisure','park'))+list(N.polys('leisure','park')):
    if abs(area2(p))>600: poly_flat('pk',p,.12,PKM)
    xs=[q[0] for q in p]; ys=[q[1] for q in p]
    if abs(area2(p))>20000:
        for k in range(420):
            x,y=R.uniform(min(xs),max(xs)),R.uniform(min(ys),max(ys))
            c=False; j=len(p)-1
            for q in range(len(p)):
                if (p[q][1]>y)!=(p[j][1]>y) and x<(p[j][0]-p[q][0])*(y-p[q][1])/(p[j][1]-p[q][1])+p[q][0]: c=not c
                j=q
            if c: leafy('lf',(x,y,0),R.uniform(3,5),R.uniform(4,7),170,(.10,.15,.07),k,.75,False)
# あべのハルカス（3段のガラスの塔・300m）
gh=facade('har',pal=[(.12,.17,.24),(.11,.16,.23)],lit=.72,cell=(2.6,4.2),win=(.04,.08,.94),glassy=-1,power=1.2,warm=(1,.72,.42),cool=(.65,.82,1),coolf=.2)
for x0,x1,y0,y1,z0,z1 in((-38,38,-36,36,0,78),(-38,38,-36,22,78,196),(-38,38,-36,-6,196,300)): buildings([({'min_height':z0},[(hx+x0,hy+y0),(hx+x1,hy+y0),(hx+x1,hy+y1),(hx+x0,hy+y1)],3)],[gh],RF,hfun=lambda *a,z=z1:z)
box('ht',(hx,hy-21,299),(76,30,1.2),led('hart',(.6,.8,1),9)); box('ht2',(hx,hy-7,196.6),(76,58,.8),led('hart',(.6,.8,1),9))
exec(open('tsu.py').read())
# 新世界の通り：店の並びと看板、電飾
BMX=bmats(1.6); LX=[]
def shoprow(a,b,w):
    a,b=V(a),V(b); d=(b-a).normalized(); n=V((-d.y,d.x))*w; wall('sin',tuple(a+n),tuple(b+n),7.6,19.5,2.6,u0=.2); wall('sin',tuple(b-n),tuple(a-n),7.6,19.5,2.6,u0=.6); L=(b-a).length
    for i in range(int(L/7)):
        q=a+d*(i*7+3); LX.extend(swag((*(q+n),8.2),(*(q-n),8.2),1.1,.55,[0,4,0,1,2,4]))
        s_=1 if i%2 else -1; p=q+n*s_*.92; panel(f's{i%6+1}',(p.x,p.y,10.6),5.4,math.atan2(d.y,d.x)+(math.pi/2 if i%2 else math.pi/2)+.25*s_,1.5,two=True)
    for i in range(int(L/22)+1): q=a+d*(i*22+6); area((q.x,q.y,13),(q.x,q.y,0),9,1700,(1,.52,.24))
for a,b in(((-48,-150),(-19,-53)),((-18,24),(-60,178)),((-22,-51),(-92,-31)),((-14,-51),(52,-70)),((3,24),(31,122)),((52,-73),(25,-168)),((-34,-101),(-104,-77))): shoprow(a,b,5.0)
bulbs('sx',LX,BMX,.2)
_d=V((hx,hy,0)).normalized(); _n=V((-_d.y,_d.x,0)); _c=-_d*168+_n*34; NM=['tako','kushi','kanpai','okono','kusuri','night','s1','s2','s3','s4','s6','kani','gekijo','soda']; Rk=random.Random(12); cnt=0; done=[]
for t,p,i in sorted(P,key=lambda q:-abs(area2(q[1]))): # 屋上看板
    x,y=sum(q[0] for q in p)/len(p),sum(q[1] for q in p)/len(p); h=hf(t,p,i); r=math.hypot(x-_c.x,y-_c.y)
    if cnt<46 and 95<r<430 and h<46 and not sk(t,p,i) and (V((x,y,0))-_c).normalized().dot(_d)>.75 and all(math.hypot(x-a,y-b)>24 for a,b in done):
        w=min(13,math.sqrt(abs(area2(p)))*.6)*(1+r/900); rt=math.atan2(y-_c.y,x-_c.x)-math.pi/2+Rk.uniform(-.35,.35); nm=NM[(cnt*5)%len(NM)]; im=bpy.data.images.load(SG+nm+'.png',check_existing=True); hh=w*im.size[1]/im.size[0]; panel(nm,(x,y,h+1.2+hh/2),w,rt,1.5); done.append((x,y)); cnt+=1
print('roof signs',cnt)
d=V((hx,hy,0)).normalized(); n=V((-d.y,d.x,0)); cam=-d*168+n*34+V((0,0,104)); camera(tuple(cam),tuple(d*40+n*4+V((0,0,72))),29)
save('g_tsutenkaku',A1,A2)
