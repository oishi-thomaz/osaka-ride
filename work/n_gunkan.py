from wa import *
import nw,lib,numpy as np
from shapely.geometry import Polygon
s=reset(); world(top=(.010,.030,.115),hor=(.52,.19,.10),low=(.10,.06,.08)); haze(7000,(.30,.12,.085),1.7); pal()
_D=np.load(ROOT+'/osm/na_hashima.npz'); A=_D['a'].astype(float); X0,Y0=int(_D['x0']),int(_D['y0']); LA,LO=32.6277,129.7385; KX=111320*math.cos(math.radians(LA)); RT=math.radians(26)
def xy(la,lo): E,N=(lo-LO)*KX,(la-LA)*110950; c,q=math.cos(RT),math.sin(RT); return E*c-N*q,E*q+N*c
def alt(x,y):
    c,q=math.cos(RT),math.sin(RT); E,N=x*c+y*q,-x*q+y*c; la,lo=LA+N/110950,LO+E/KX; px=(lo+180)/360*2**15*256-X0-.5; t=math.radians(la); py=(1-math.log(math.tan(t)+1/math.cos(t))/math.pi)/2*2**15*256-Y0-.5; i,j=int(px),int(py); u,v=px-i,py-j; a=np.maximum(A[j:j+2,i:i+2],0); return (a[0,0]*(1-u)+a[0,1]*u)*(1-v)+(a[1,0]*(1-u)+a[1,1]*u)*v
El=json.load(open(ROOT+'/osm/na_hashima.json'))['elements']; cs=[e for e in El if 'natural' in e['tags']]; cs.sort(key=lambda e:-len(e['geometry'])); isl=[xy(p['lat'],p['lon']) for p in cs[0]['geometry']]; print('isl',len(isl),[round(min(q[k] for q in isl)) for k in(0,1)],[round(max(q[k] for q in isl)) for k in(0,1)])
if math.dist(isl[0],isl[-1])<2: isl=isl[:-1]
PG=Polygon(isl).buffer(0); CX,CY=PG.centroid.x,PG.centroid.y; R=random.Random(4)
def grime(name,c1,c2,sc=.12,win=False,lit=0.):
    g=G(name); tc=g.n('ShaderNodeTexCoord'); n=g.n('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=sc; n.inputs['Detail'].default_value=9; n.inputs['Roughness'].default_value=.68; g.t.links.new(tc.outputs['Object'],n.inputs['Vector']); col=g.mix(g.m2('MULTIPLY',g.m2('SUBTRACT',n.outputs[0],.28),2.),c1,c2); g.set('Roughness',.9)
    if win:
        uv=g.n('ShaderNodeUVMap',uv_map='UV'); sp=g.n('ShaderNodeSeparateXYZ'); g.t.links.new(uv.outputs[0],sp.inputs[0]); a,b=g.m2('DIVIDE',sp.outputs[0],2.7),g.m2('DIVIDE',sp.outputs[1],3.0); fu,fv=g.m2('FRACT',a),g.m2('FRACT',b); W=g.m2('MULTIPLY',g.m2('MULTIPLY',g.m2('GREATER_THAN',fu,.17),g.m2('LESS_THAN',fu,.83)),g.m2('MULTIPLY',g.m2('GREATER_THAN',fv,.22),g.m2('LESS_THAN',fv,.84))); col=g.mix(W,col,(.008,.008,.010)); bp=g.n('ShaderNodeBump'); bp.inputs['Distance'].default_value=.7; g.put(bp.inputs['Height'],g.m2('SUBTRACT',1,W)); g.t.links.new(bp.outputs[0],g.b.inputs['Normal'])
        r=g.wn(g.m2('FLOOR',a),g.m2('FLOOR',b),3.); g.set('Emission Color',(1,.42,.12,1)); g.set('Emission Strength',g.m2('MULTIPLY',g.m2('MULTIPLY',W,g.m2('LESS_THAN',r,lit)),1.6))
    g.set('Base Color',col); return finish(g)
CN=[grime('conc1',(.10,.095,.085),(.34,.32,.285),.16,True,.02),grime('conc2',(.075,.07,.062),(.26,.24,.21),.2,True,.02)]; CR=grime('concr',(.085,.08,.07),(.27,.255,.225),.22); GK=grime('gogan',(.07,.066,.06),(.36,.345,.31),.09); 
# 護岸
n=len(isl); ccw=sum(isl[i][0]*isl[(i+1)%n][1]-isl[(i+1)%n][0]*isl[i][1] for i in range(n))>0; isl=isl if ccw else isl[::-1]; H=8.6; O=PG.buffer(2.4); I=PG.buffer(-2.2); B=MB()
def ring(P,z): return [(x,y,z) for x,y in P]
B.add([(CX+(x-CX)*1.018,CY+(y-CY)*1.012,-3) for x,y in isl]+ring(isl,H),[(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)],GK); IP=[]
for x,y in isl: d=V((CX-x,CY-y,0)).normalized(); IP.append((x+d.x*2.4,y+d.y*2.4))
B.add(ring(isl,H)+ring(IP,H)+ring(IP,4),[(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)]+[(i+n,(i+1)%n+n,(i+1)%n+2*n,i+2*n) for i in range(n)],GK); B.done('gogan')
# 島の地面
bx=PG.bounds; st=3.; nx,ny=int((bx[2]-bx[0])/st)+1,int((bx[3]-bx[1])/st)+1; from shapely import contains_xy; vs=[];ix={};fs=[]
for j in range(ny):
    for i in range(nx):
        x,y=bx[0]+i*st,bx[1]+j*st
        if contains_xy(PG,x,y): ix[i,j]=len(vs); vs.append((x,y,max(4.6,alt(x,y))+.4*math.sin(x*.7)*math.sin(y*.9)))
for (i,j) in ix:
    if all(k in ix for k in((i+1,j),(i,j+1),(i+1,j+1))): fs.append((ix[i,j],ix[i+1,j],ix[i+1,j+1],ix[i,j+1]))
g=G('sima'); ge=g.n('ShaderNodeNewGeometry'); sp=g.n('ShaderNodeSeparateXYZ'); g.t.links.new(ge.outputs['Normal'],sp.inputs[0]); tc=g.n('ShaderNodeTexCoord'); no=g.n('ShaderNodeTexNoise'); no.inputs['Scale'].default_value=.10; no.inputs['Detail'].default_value=8; g.t.links.new(tc.outputs['Object'],no.inputs['Vector']); po=g.n('ShaderNodeSeparateXYZ'); g.t.links.new(ge.outputs['Position'],po.inputs[0]); hi=g.m2('MULTIPLY',g.m2('GREATER_THAN',po.outputs[2],7.5),g.m2('GREATER_THAN',no.outputs[0],.40)); g.set('Base Color',g.mix(hi,g.mix(no.outputs[0],(.10,.09,.075),(.33,.30,.25)),g.mix(no.outputs[0],(.035,.060,.018),(.10,.13,.045)))); g.set('Roughness',.95); b2=g.n('ShaderNodeBump'); b2.inputs['Distance'].default_value=1.2; g.put(b2.inputs['Height'],no.outputs[0]); g.t.links.new(b2.outputs[0],g.b.inputs['Normal']); meshobj('sima',vs,fs,finish(g),smooth=True)
# 廃墟の建物：崩れた屋上、抜けた床
bl=[]; TP=[]
for e in El:
    if 'building' not in e['tags']: continue
    p=[xy(q['lat'],q['lon']) for q in e['geometry']][:-1]
    if len(p)<3 or not PG.contains(Polygon(p).centroid): continue
    x,y=Polygon(p).centroid.coords[0]; z=max(4.6,alt(x,y)); h=e['tags'].get('height'); h=float(h) if h else (12 if Polygon(p).area>250 else 7); 
    if Polygon(p).area<14: h=5
    bl.append(({'height':str(z+h),'min_height':str(z-3)},p,e['id'])); TP.append((p,z+h,h))
import city; buildings(bl,CN,CR,name='haikyo'); rubb=grime('gareki',(.06,.055,.05),(.22,.20,.17),.5); B=MB()
for p,z,h in TP:
    P=Polygon(p); q=P.bounds
    for a,b in zip(p,p[1:]+p[:1]):
        L=math.dist(a,b); k=int(L/2.7)
        for i in range(k):
            t=(i+.5)/max(1,k); an=math.atan2(b[1]-a[1],b[0]-a[0])
            if R.random()<.72: B.box((a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t,z+R.uniform(.2,.9)),(2.7,.35,R.uniform(.6,2.0)),CR,an)
        if h>12 and L>9:
            nx_,ny_=(b[1]-a[1])/L,-(b[0]-a[0])/L
            for f in range(1,int(h/3)):
                if R.random()<.8: t0,t1=sorted((R.uniform(0,.35),R.uniform(.6,1))); m=(t0+t1)/2; B.box((a[0]+(b[0]-a[0])*m+nx_*.5,a[1]+(b[1]-a[1])*m+ny_*.5,z-h+f*3),(L*(t1-t0),1.1,.22),CR,math.atan2(b[1]-a[1],b[0]-a[0]))
    for _ in range(int(P.area/22)):
        x,y=R.uniform(q[0],q[2]),R.uniform(q[1],q[3])
        if contains_xy(P,x,y): B.box((x,y,z+.4),(R.uniform(.8,3.4),R.uniform(.6,2.4),R.uniform(.5,2.4)),R.choice([CR,rubb]),R.uniform(0,3))
for _ in range(900):
    x,y=R.uniform(bx[0],bx[2]),R.uniform(bx[1],bx[3])
    if contains_xy(PG.buffer(-5),x,y): z=max(4.6,alt(x,y)); B.box((x,y,z+.3),(R.uniform(.6,3),R.uniform(.5,2),R.uniform(.4,1.4)),rubb,R.uniform(0,3),0,R.uniform(-.2,.2))
# 貯炭場のベルトコンベアの柱列と、丘の上の灯台
for i in range(9): x,y=CX+(-8+i*0)*1,CY-150+i*13; 
top=max(vs,key=lambda v:v[2]); B.pole((top[0],top[1],top[2]-1),(top[0],top[1],top[2]+12),1.3,mat('todai',(.75,.74,.72),.5),1.0,16); B.pole((top[0],top[1],top[2]+12),(top[0],top[1],top[2]+14),1.0,led('todail',(1,.86,.6),30),.8,12); B.done('gare')
vv=[];ff=[] # 草木
for _ in range(1100):
    x,y=R.uniform(bx[0],bx[2]),R.uniform(bx[1],bx[3])
    if contains_xy(PG.buffer(-6),x,y) and alt(x,y)>7:
        z=alt(x,y); r=R.uniform(1.2,3.2)
        for _ in range(34): a,b_=R.uniform(0,6.28),R.uniform(0,1.4); c=(x+r*math.cos(a)*math.cos(b_),y+r*math.sin(a)*math.cos(b_),z+r*.9*math.sin(b_)); m=len(vv); t=R.uniform(0,3); w=R.uniform(.35,.8); vv+=[(c[0]+w*math.cos(t+j*2.09),c[1]+w*math.sin(t+j*2.09),c[2]+R.uniform(-.3,.4)) for j in range(3)]; ff.append((m,m+1,m+2))
meshobj('kusa',vv,ff,mat('kusa',(.05,.085,.025),.8))
# 夕暮れの海と白波
wt=water('umiG',.05,1.0,(.006,.022,.036),.13); poly_flat('umi',[(-40000,-40000),(40000,-40000),(40000,40000),(-40000,40000)],0,wt); vf=[];fw=[]
for i in range(n):
    a,b=isl[i],isl[(i+1)%n]; L=math.dist(a,b)
    for _ in range(int(L*5)):
        t=R.random(); x,y=a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t; d=V((x-CX,y-CY,0)).normalized(); k=R.expovariate(.28)+3; x+=d.x*k; y+=d.y*k; r=R.uniform(.25,1.5)*math.exp(-k/18); an=R.uniform(0,3); m=len(vf); vf+=[(x+r*1.8*math.cos(an+j*1.257)*(1 if j%2 else .5),y+r*math.sin(an+j*1.257),.35+R.random()*.1) for j in range(5)]; fw.append(tuple(range(m,m+5)))
meshobj('shiranami',vf,fw,mat('awa',(.62,.66,.70),.8))
from terra import _A,Terra,land
T=Terra(LA,LO,26); land(T,9000,70,cy=6000,sea=False,hole=900)
# 夕日の残りと、見学路の灯り
sun=bpy.data.lights.new('sun','SUN'); sun.energy=1.15; sun.color=(1,.46,.22); sun.angle=.12; so=bpy.data.objects.new('sun',sun); lib.link(so); so.rotation_euler=(V((.62,-.45,-.30))).to_track_quat('-Z','Y').to_euler(); s2=bpy.data.lights.new('sora','SUN'); s2.energy=.35; s2.color=(.42,.58,1); s2.angle=1.; sb=bpy.data.objects.new('sora',s2); lib.link(sb); sb.rotation_euler=(V((-.3,.5,-.8))).to_track_quat('-Z','Y').to_euler()
for p,z,h in TP:
    if h>17: 
        x,y=Polygon(p).centroid.coords[0]; d=V((x-CX,y-CY,0)).normalized() if (x-CX or y-CY) else V((1,0,0)); q=point((x-d.x*16,y-d.y*16,z-h+3),5200,(1,.52,.20),1.); q.visible_glossy=False
B=MB(place(CX+150,CY-210,0,2.0)); B.box((0,0,1.6),(17,5,3),mat('fune',(.7,.7,.72),.4)); B.box((-1,0,4),(9,4,2.2),led('funl',(1,.74,.42),3)); B.done('fune')
cam=(CX-150,CY-430,205); camera(cam,(CX+4,CY+18,8),30); lib.CAMS[-1]['o'].data.clip_end=60000
save('n_gunkan',A1,A2)
