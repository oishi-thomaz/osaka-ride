from hi import *
s=reset(); sky_s(1.); haze(5200,HZS,1.5); palN()
LA,LO,RT=34.3920,132.4845,70; T=Terra(LA,LO,RT); Z0=-T.alt(0,0)-.4; M=OSM('hi_stadium',LA,LO,RT); R=random.Random(5); CY=52. # 本塁が原点、外野が +Y
land(T,6800,42,cy=2600,sea=False,zoff=Z0,hole=420); town(T,42000,near=400,zoff=Z0,pt=1.35,power=1.6,rmax=7000,skip=lambda x,y:y<250 and abs(x)<380)
poly_flat('gnd',[(-430,-420),(430,-420),(430,430),(-430,430)],-.1,ptex('gnd','stone_pavers',9,wet=1,puddle=.02,tint=(.46,.47,.52)))
F=[facade('f1',lit=.55,power=1.5,shop=1.2,warm=(1,.60,.28)),facade('f2',lit=.5,power=1.5,cell=(3.2,3.8),glassy=.4,shop=1.2,pal=[(.30,.29,.28),(.42,.40,.38),(.24,.24,.26)])]; P=[]
for t,p,i in M.polys('building'): t=dict(t); t['height']=str(min(45,height(t,p,i))); t['min_height']='0'; P.append((t,p,i))
buildings(P,F,mat('roof',(.16,.16,.175),.8),skip=lambda t,p,i:any(math.hypot(x,y-CY)<148 for x,y in p),hfun=lambda t,p,i:float(t['height']))
# グラウンドの輪郭（左101m・中堅122m・右100m、左右非対称）
N=120
def inner(a): # a=本塁から見た角度（0=センター、+が左）。スタンドの内側までの距離を中心(0,CY)から返す
    d=V((-math.sin(a),math.cos(a))); r=0
    for k in range(1,1400):
        r=k*.1; x,y=d.x*r,CY+d.y*r; f=math.degrees(math.atan2(-x,y)); D=math.hypot(x,y)
        if y>0 and abs(f)<=45:
            if D>(122-21*(f/45)**1.3 if f>=0 else 122-22*(-f/45)**1.8)*(.985 if 8<f<30 else 1): break
        else: # ファウルグラウンド
            e=(abs(x)-y)/1.41421
            if e>lerp(4,16,min(1,max(0,(75-max(0,y))/60))) or D>18 and y<0 and math.hypot(x,y)>18: break
    return r
lerp=lambda a,b,t:a+(b-a)*t
AG=[2*math.pi*i/N for i in range(N)]; RI=[inner(a) for a in AG]; RI=[sum(RI[(i+k)%N]*w for k,w in((-2,1),(-1,2),(0,3),(1,2),(2,1)))/9 for i in range(N)]
def sm(a,b,x): x=min(1,max(0,(x-a)/(b-a))); return x*x*(3-2*x)
def prof(a): # 段の奥行きと高さ：内野は2層で高く、左中間は低くひらく
    f=abs(math.degrees((a+math.pi)%(2*math.pi)-math.pi)); s_=(a+math.pi)%(2*math.pi)-math.pi; k=sm(52,95,f); lf=1-.45*sm(10,30,math.degrees(s_))*(1-sm(60,80,f)); return 22*lf+8*k,9.5*lf+4*k,k
def ringp(off,z): return [(-math.sin(a)*(RI[i]+(off(i) if callable(off) else off)),CY+math.cos(a)*(RI[i]+(off(i) if callable(off) else off)),z(i) if callable(z) else z) for i,a in enumerate(AG)]
def ring(p,q,m,flip=False,ok=None): k=len(p); B.add(list(p)+list(q),[((i,(i+1)%k,(i+1)%k+k,i+k) if not flip else (i+k,(i+1)%k+k,(i+1)%k,i)) for i in range(k) if ok is None or ok(i)],m)
def crowd():
    g=G('kyakuH'); tc=g.n('ShaderNodeTexCoord'); v=g.n('ShaderNodeTexVoronoi'); v.inputs['Scale'].default_value=1.5; g.t.links.new(tc.outputs['Object'],v.inputs['Vector']); sp=g.n('ShaderNodeSeparateColor'); g.t.links.new(v.outputs['Color'],sp.inputs[0]); r=g.n('ShaderNodeValToRGB'); r.color_ramp.interpolation='CONSTANT'; el=r.color_ramp.elements; cs=[(.50,.018,.016),(.62,.03,.022),(.36,.012,.012),(.60,.56,.52),(.56,.022,.018),(.38,.24,.18),(.44,.015,.014),(.07,.05,.05)]; el[0].color=(*cs[0],1); el[1].position=1/8; el[1].color=(*cs[1],1); [setattr(el.new(i/8),'color',(*cs[i],1)) for i in range(2,8)]; g.t.links.new(sp.outputs[0],r.inputs[0]); g.t.links.new(r.outputs[0],g.b.inputs['Base Color']); g.t.links.new(r.outputs[0],g.b.inputs['Emission Color']); g.set('Emission Strength',.26); g.set('Roughness',.8); return finish(g)
CR=crowd(); CN=hmat('concH',(.44,.42,.40)); WL=mat('feH',(.012,.05,.035),.6); B=MB(); PR=[prof(a) for a in AG]; d1=lambda i:PR[i][0]; h1=lambda i:PR[i][1]
ring(ringp(0,.5),ringp(0,2.6),WL,True); ring(ringp(0,2.6),ringp(d1,h1),CR); ring(ringp(d1,h1),ringp(lambda i:d1(i)+5,h1),CN); up=lambda i:PR[i][2]>.05 and PR[(i+1)%N][2]>.05
ring(ringp(lambda i:d1(i)+1.5,lambda i:h1(i)+4.2*PR[i][2]),ringp(lambda i:d1(i)+1.5+18*PR[i][2],lambda i:h1(i)+(4.2+11.5)*PR[i][2]),CR,ok=up); ring(ringp(lambda i:d1(i)+1.5,lambda i:h1(i)+4.2*PR[i][2]-.1),ringp(lambda i:d1(i)+1.4,lambda i:h1(i)+(4.2+1.3)*PR[i][2]),led('ribH',(1,.12,.05),1.5),True,ok=up)
ring(ringp(lambda i:d1(i)+4.9,0),ringp(lambda i:d1(i)+4.9,h1),led('conH',(1,.60,.28),1.1)); ring(ringp(lambda i:d1(i)+5+14.5*PR[i][2],-.1),ringp(lambda i:d1(i)+5+14.5*PR[i][2],lambda i:h1(i)+15*PR[i][2]),led('conH2',(1,.66,.34),.75),ok=up)
for i in range(0,N):
    a=AG[i]; k=PR[i][2]; o=d1(i)+5.4+14.5*k; x,y=-math.sin(a)*(RI[i]+o),CY+math.cos(a)*(RI[i]+o); H=h1(i)+15.5*k; B.box((x,y,H/2),(1.0,.8,H),CN,a); 
    for j in range(1,int(H/5)+1): B.box((x,y,j*5),(7.4,1.0,.8),CN,a)
# 屋根（内野の上だけ）
RF=mat('yaneH',(.13,.13,.135),.7,emit=(1,.9,.78),es=.03); ro=lambda i:PR[i][2]>.55 and PR[(i+1)%N][2]>.55; A_,B_=ringp(lambda i:d1(i)+6,lambda i:h1(i)+22*PR[i][2]),ringp(lambda i:d1(i)+21,lambda i:h1(i)+19.5*PR[i][2]); ring(A_,B_,RF,ok=ro); ring([(x,y,z-.5) for x,y,z in A_],[(x,y,z-.5) for x,y,z in B_],mat('nokiH',(.6,.58,.55),.6,emit=(1,.85,.65),es=.4),True,ok=ro); ring([(x,y,z-.6) for x,y,z in A_],[(x,y,z+.2) for x,y,z in A_],led('fuH',(1,.30,.16),1.6),True,ok=ro)
# 段のあいだの通路と階段
for i in range(0,N,3): a=AG[i]; p,q=ringp(.3,2.9)[i],ringp(d1,lambda j:h1(j)+.25)[i]; B.beam(p,q,1.1,.12,CN)
# 照明塔
LT=led('shoH',(1,.98,.92),46); TW=[]
for dg,o,h in((26,6,40),(-26,6,40),(72,26,46),(-72,26,46),(128,28,46),(-128,28,46)):
    a=math.radians(dg); i=round(dg/360*N)%N; r=RI[i]+PR[i][0]+o; x,y=-math.sin(a)*r,CY+math.cos(a)*r; an=a; n_=V((math.sin(a),-math.cos(a),0)); t_=V((math.cos(a),math.sin(a),0)); [B.beam((x+t_.x*u*3.2,y+t_.y*u*3.2,0),(x+t_.x*u*5,y+t_.y*u*5,h),.7,.7,CN) for u in(-1,1)]
    for c in range(-6,7):
        for l in range(4): p=V((x,y,h+1.6*l))+t_*c*1.5*(1-.03*l)+n_*(.02*c*c+.6); B.box(tuple(p),(1.15,.35,1.05),LT,an)
    B.box((x,y,h+2.4),(20,.5,7.4),mat('dkH',(.10,.10,.11),.6),an); TW.append((x,y,h)); area((x+n_.x*3,y+n_.y*3,h),(x*.25,CY*.7+y*.2,0),16,26000,(1,.98,.92))
# スコアボード（右中間）
a=math.radians(-14); i=round(-14/360*N)%N; r=RI[i]+PR[i][0]+6; sx,sy=-math.sin(a)*r,CY+math.cos(a)*r; B.box((sx,sy,22),(44,2.4,17),mat('sbH',(.01,.01,.012),.4),a); B.box((sx+6*math.cos(a),sy+6*math.sin(a)-1.4,23),(26,.3,13),led('sbv',(.10,.26,.16),1.3),a); [B.beam((sx+u*math.cos(a),sy+u*math.sin(a),0),(sx+u*math.cos(a),sy+u*math.sin(a),15),1.2,1.2,CN) for u in(-16,0,16)]; B.done('kyujo')
am=led('sbt',(1,.62,.14),6); wm=led('sbw',(1,.96,.9),5); pt=lambda u,z,d=1.9:(sx+u*math.cos(a)+d*math.sin(a),sy+u*math.sin(a)-d*math.cos(a),z); text('広島  0 2 0 1 0 3',3.0,pt(6,25.5,2.1),am,(math.pi/2,0,a),.02); text('ビジター  0 0 1 0 0 0',2.4,pt(6,20.5,2.1),wm,(math.pi/2,0,a),.02); text('7 回裏',3.0,pt(-15,26,1.6),wm,(math.pi/2,0,a),.02); text('B ●●\nS ●●\nO ●',2.2,pt(-15,20.5,1.6),led('sbg',(.2,1,.3),5),(math.pi/2,0,a),.02)
# 天然芝と土
g=G('sibaH'); tc=g.n('ShaderNodeTexCoord'); sp=g.n('ShaderNodeSeparateXYZ'); g.t.links.new(tc.outputs['Object'],sp.inputs[0]); st=g.m2('GREATER_THAN',g.m2('FRACT',g.m2('DIVIDE',g.m2('ADD',sp.outputs[0],sp.outputs[1]),14.)),.5); s2=g.m2('GREATER_THAN',g.m2('FRACT',g.m2('DIVIDE',g.m2('SUBTRACT',sp.outputs[0],sp.outputs[1]),14.)),.5); c=g.mix(g.m2('MULTIPLY',g.m2('ADD',st,s2),.5),(.045,.20,.030),(.090,.33,.050)); g.set('Base Color',c); g.set('Emission Color',c); g.set('Emission Strength',.5); g.set('Roughness',.85); GS=finish(g)
SD=mat('tuti',(.30,.145,.070),.95,emit=(.5,.24,.11),es=.30); w=mat('lnH',(.9,.9,.9),.6,emit=(1,1,1),es=.7); poly_flat('tuti0',[p[:2] for p in ringp(.3,0)],.5,SD); poly_flat('siba0',[p[:2] for p in ringp(-4.6,0)],.56,GS)
q=math.pi/4; bs=27.43; circ=lambda x,y,r,n=40:[(x+r*math.cos(2*math.pi*i/n),y+r*math.sin(2*math.pi*i/n)) for i in range(n)]
BS=[(bs*math.sin(q),bs*math.cos(q)),(0,bs*1.41421),(-bs*math.sin(q),bs*math.cos(q))]; poly_flat('dirt1',[(29*math.cos(t),18.4+29*math.sin(t)) for t in [math.radians(-28+ (236)*i/50) for i in range(51)]]+[(-3.5,-2.5),(3.5,-2.5)],.60,SD); k_=bs-3.0; c0=bs*.7071; sq=[(0,4.0),(c0-3.6,c0),(0,2*c0-4.2),(-c0+3.6,c0)]; poly_flat('infield',sq,.64,GS); poly_flat('mound',circ(0,18.44,2.75),.68,SD); poly_flat('homed',circ(0,0,4.),.63,SD)
rects('lnH',[(u*36.2,36.2,102.4,.22,math.pi/2-u*q) for u in(-1,1)],.70,w); B=MB(); [B.box((x,y,.80),(.9,.9,.2),w,q) for x,y in BS]; B.box((0,0,.72),(.8,.8,.1),w); B.box((0,18.44,.8),(.7,.2,.2),w)
for x,y,c_ in((0,18.2,0),(0,-1.6,0),(20,22,0),(9,38,0),(-10,38,0),(-21,23,0),(-38,80,0),(0,98,0),(37,82,0),(1.1,.4,1),(-14,15,1),(-.3,-3,2)): cc=[mat('uw',(.9,.9,.88),.7,emit=(1,1,1),es=.5),mat('ug',(.16,.17,.22),.7,emit=(.3,.3,.4),es=.3),mat('uk',(.03,.03,.04),.7)][c_]; B.box((x,y,1.7),(.75,.55,1.9),cc)
B.done('field')
# 線路と新幹線。球場の北側（左）をかすめる
rl=[]; bl=mat('bal',(.10,.085,.075),.95); d=json.load(open(ROOT+'/osm/hi_stadium.json'))['elements']; SH=[]
for e in d:
    if e['tags'].get('railway')=='rail': p=[T.xy(q_['lat'],q_['lon']) for q_ in e['geometry']]; (SH if '新幹線' in e['tags'].get('name','') else rl).append(p)
ribbons('bal',[(p,4.2,0) for p in rl],.05,bl); ribbons('rl',[(p,.16,o) for p in rl for o in(-.55,.55)],.16,mat('rl',(.5,.5,.52),.25,.9)); SH.sort(key=lambda p:-sum(math.dist(a,b) for a,b in zip(p,p[1:]))); print('sink',[(len(p),p[0],p[-1]) for p in SH[:3]])
K=[V((*q_,0)) for q_ in SH[0]]; u=(K[-1]-K[0]).normalized(); K=[K[0]-u*300]+K+[K[-1]+u*500]; VZ=9.; B=MB()
for a,b in zip(K,K[1:]): B.beam(a+V((0,0,VZ-1)),b+V((0,0,VZ-1)),11.5,1.8,hmat('kok',(.46,.45,.43))); nn=(b-a).normalized().cross(V((0,0,1))); [B.beam(a+nn*s_*5.8+V((0,0,VZ+.6)),b+nn*s_*5.8+V((0,0,VZ+.6)),.3,1.6,hmat('kok',(.46,.45,.43))) for s_ in(-1,1)]
L_=[0]; [L_.append(L_[-1]+(b-a).length) for a,b in zip(K,K[1:])]
def rail_at(s_):
    s_=max(0,min(L_[-1]-.01,s_)); i=next(i for i in range(len(L_)-1) if L_[i+1]>s_); return K[i].lerp(K[i+1],(s_-L_[i])/(L_[i+1]-L_[i])),K[i+1]-K[i]
[B.box((*rail_at(i*22.)[0][:2],(VZ-2)/2),(2.6,7.5,VZ-2),hmat('kok',(.46,.45,.43)),math.atan2(*reversed(rail_at(i*22.)[1][:2]))) for i in range(int(L_[-1]/22))]; B.done('kokasen')
TRN=[]; wb=mat('sk1',(.84,.85,.86),.2,emit=(1,1,1),es=.12); bb=mat('sk2',(.02,.07,.40),.3); wi=led('skw',(1,.90,.70),5)
for c in range(12):
    o=empty('sk',(0,0,0)); B=MB(); e0=c in(0,11); B.box((0,0,2.1),(24.4 if not e0 else 20,3.3,2.9),wb); B.box((0,0,3.65),(24 if not e0 else 18,2.7,.4),wb); [B.box((0,s_*1.68,2.5),(21 if not e0 else 15,.05,.75),wi) for s_ in(-1,1)]; [B.box((0,s_*1.68,1.7),(24.4 if not e0 else 20,.05,.25),bb) for s_ in(-1,1)]
    if e0: f=1 if c==0 else -1; B.add([(f*10,y,z) for y,z in((-1.65,.65),(1.65,.65),(1.65,3.5),(-1.65,3.5))]+[(f*17,y,z) for y,z in((-.9,.65),(.9,.65),(.9,1.3),(-.9,1.3))],[(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7),(4,5,6,7)],wb); B.box((f*16.6,0,1.15),(.9,1.4,.3),led('hdl',(1,.93,.78),26))
    B.done('sk',parent=o); TRN.append((o,c*25.))
def train(t,v=52.,s0=None):
    for o,d_ in TRN: p,u_=rail_at((s0 if s0 is not None else TS0)+v*t-d_); nn=u_.normalized().cross(V((0,0,1))); o.location=(p.x-nn.x*2.2,p.y-nn.y*2.2,VZ); o.rotation_euler.z=math.atan2(u_.y,u_.x)
ix=min(range(int(L_[-1])),key=lambda s_:(rail_at(s_)[0]-V((70,CY+330,0))).length); TS0=ix+30.; train(0); print('rail near',rail_at(ix)[0])
bulbs('senro',[(*rail_at(i*30.)[0][:2],VZ+5,4) for i in range(int(L_[-1]/30))],bmats(1.5),.6)
RO=[(g_,{'primary':16,'secondary':14,'trunk':18}.get(t['highway'],7.5),0) for t,g_ in M.roads({'trunk','primary','secondary','tertiary','residential','unclassified'}) if all(math.hypot(x,y-CY)>128 for x,y in g_)]; ribbons('miti',RO,.03,ptex('asp','clean_asphalt',4.2,wet=1,puddle=.30,tint=(.55,.57,.64))); ribbons('mitil',[(g_,.25,o) for g_,w_,_ in RO if w_>9 for o in(-w_/2+.6,0,w_/2-.6)],.06,mat('line',(.62,.63,.62),.5)); CB=MB(); hd=led('hdl',(1,.93,.78),26); tl=led('tll',(1,.03,.01),16)
for g_,w_,_ in RO:
    for a,b in zip(g_,g_[1:]):
        l=math.dist(a,b)
        for _k in range(int(l/(18 if w_>9 else 60)+R.random())):
            u_=R.random(); s_=R.choice([-1,1]); nx,ny=-(b[1]-a[1])/l,(b[0]-a[0])/l; x,y=a[0]+(b[0]-a[0])*u_+nx*w_*.25*s_,a[1]+(b[1]-a[1])*u_+ny*w_*.25*s_; an=math.atan2(b[1]-a[1],b[0]-a[0])+(0 if s_<0 else math.pi); CB.box((x,y,.8),(4.4,1.8,1.3),mat('hcar',(.12,.12,.14),.3,coat=.5),an); [CB.box((x+q_*2.25*math.cos(an)-v_*.65*math.sin(an),y+q_*2.25*math.sin(an)+v_*.65*math.cos(an),.8),(.2,.4,.3),hd if q_>0 else tl,an) for q_ in(-1,1) for v_ in(-1,1)]
CB.done('kuruma')
for a_ in range(64): a=a_*.0982; r_=140+6*(a_%2); x,y=math.sin(a)*r_,CY-math.cos(a)*r_; (leafy('namiki',(x,y,0),3.4,8,1500,(.030,.062,.022),a_,.42),spot((x*1.02,y-3,.4),(x,y,6),900,(1,.72,.38),1.8)) if not(y>120 and x<60) else None
for i in range(330):
    x,y=R.uniform(-400,400),R.uniform(-400,300); D_=math.hypot(x,y-CY)
    if 138<D_<330: leafy('mori',(x,y,0),R.uniform(3,5),R.uniform(6,10),420,(.018,.036,.014),i,.9,trunk=False) if i%3==0 else None
Q=[]; 
for t,g_ in M.roads({'trunk','primary','secondary','tertiary','residential','unclassified','service'}):
    for a,b in zip(g_,g_[1:]):
        for _ in range(int(math.dist(a,b)/17+R.random())): u_=R.random(); x,y=a[0]+(b[0]-a[0])*u_+R.uniform(-4,4),a[1]+(b[1]-a[1])*u_+R.uniform(-4,4); (Q.append((x,y,6,R.choice([4,4,0,1]))) if math.hypot(x,y-CY)>126 else None)
bulbs('machi',Q,bmats(1.6),.75); [spot((math.sin(a)*158,CY-math.cos(a)*150,1),(math.sin(a)*118,CY-math.cos(a)*112,16),14000,(1,.52,.38),1.5) for a in [i*.45-1.6 for i in range(8)]]
lp=[]; [lp.append((math.sin(a)*r_+R.uniform(-3,3),CY-math.cos(a)*r_,7,4)) for r_ in(134,158,186,220) for a in [i*6.283/(r_/4.2) for i in range(int(r_/4.2))]]; bulbs('hiroba',[q_ for q_ in lp if not(q_[1]>150 and q_[0]<40)],bmats(1.5),.55)
for i in range(15): a=i*.42; q_=area((math.sin(a)*150,CY-math.cos(a)*150,16),(math.sin(a)*150,CY-math.cos(a)*150,0),34,6500,(1,.76,.54)); q_.visible_glossy=False
bulbs('soushajo',[(x+R.uniform(-8,8),CY+118+x*.45+k*26+R.uniform(-6,6),9,R.choice([4,4,1,0])) for x in range(-260,200,17) for k in range(4)],bmats(1.5),.6)
cam=(66,-178,150); camera(cam,(-6,92,2),28); lib.CAMS[-1]['o'].data.clip_end=60000
save('h_mazda',A1,A2)
