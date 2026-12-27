"上空から見える大阪の広がり（道路と川はOSM、遠くの建物は密度から補完）"
from common import *
from PIL import Image,ImageDraw
def build_wide(M0,k=1.):
    def O(f): 
        o=OSM.__new__(OSM); o.__dict__=dict(M0.__dict__); o.d=json.load(open(f'{ROOT}/osm/{f}.json'))['elements']; return o
    R=random.Random(11); L_=17000; PX=14.; N=int(2*L_/PX); mk=Image.new('L',(N,N),0); dr=ImageDraw.Draw(mk); px=lambda p:((p[0]+L_)/PX,(p[1]+L_)/PX)
    sea=[M0.xy(a,b) for a,b in((34.50,135.18),(34.555,135.41),(34.600,135.432),(34.622,135.432),(34.632,135.415),(34.640,135.405),(34.650,135.412),(34.655,135.427),(34.6585,135.428),(34.662,135.412),(34.668,135.398),(34.672,135.392),(34.683,135.402),(34.688,135.398),(34.692,135.375),(34.700,135.352),(34.712,135.33),(34.725,135.24),(34.70,135.15))]
    g=G('watersea'); tc=g.n('ShaderNodeTexCoord'); n1=g.n('ShaderNodeTexNoise'); n1.inputs['Scale'].default_value=.05; n1.inputs['Detail'].default_value=4; g.t.links.new(tc.outputs['Object'],n1.inputs['Vector']); bp=g.n('ShaderNodeBump'); bp.inputs['Distance'].default_value=1.2; bp.inputs['Strength'].default_value=.35; g.t.links.new(n1.outputs[0],bp.inputs['Height']); g.t.links.new(bp.outputs[0],g.b.inputs['Normal']); g.set('Base Color',(.006,.013,.026,1)); g.set('Roughness',.12); wm=finish(g)
    WP=[sea]; bpl=lambda L,w:([M0.xy(*q) for q in L],w)
    # 川筋は橋の中心（OSM）をつないだもの
    RV=[bpl([(34.676,135.398),(34.6845,135.4265),(34.6926,135.4473),(34.7022,135.4663),(34.7124,135.4833),(34.7168,135.4978),(34.7211,135.5101),(34.7326,135.5362),(34.7415,135.5525),(34.7560,135.5665),(34.7720,135.5850),(34.7950,135.6150),(34.83,135.655)],690),
        bpl([(34.7205,135.5150),(34.7120,135.5195),(34.7050,135.5215),(34.6977,135.5230),(34.6928,135.5185),(34.6932,135.5090),(34.6935,135.4980),(34.6915,135.4880),(34.6865,135.4800)],120),
        bpl([(34.6865,135.4800),(34.6790,135.4660),(34.6700,135.4530),(34.6610,135.4330)],210),bpl([(34.6865,135.4800),(34.6700,135.4815),(34.6520,135.4780),(34.6324,135.4761),(34.6210,135.4560)],190),
        bpl([(34.7600,135.5600),(34.7472,135.5119),(34.7440,135.4950),(34.7407,135.4810),(34.7321,135.4583),(34.7331,135.4470),(34.7138,135.4497),(34.7000,135.4330),(34.6860,135.4050)],210)]
    from mathutils import geometry as mg
    for L,w in RV:
        P=[V((*p,0)) for p in L]; P=[P[0]*2-P[1]]+P+[P[-1]*2-P[-2]]; c=[]
        for i in range(1,len(P)-2):
            for k in range(8):
                t=k/8; p0,p1,p2,p3=P[i-1:i+3]; c.append(.5*((2*p1)+(p2-p0)*t+(2*p0-5*p1+4*p2-p3)*t*t+(3*p1-p0-3*p2+p3)*t**3))
        c.append(P[-2]); lf=[];rg=[]
        for i,p in enumerate(c):
            d=(c[min(i+1,len(c)-1)]-c[max(i-1,0)]).normalized(); n=V((-d.y,d.x,0)); lf.append(p+n*w/2); rg.append(p-n*w/2)
        vs=[(q.x,q.y,.14) for q in lf+rg]; k=len(c); meshobj('riv',vs,[(i+k,i+k+1,i+1,i) for i in range(k-1)],wm)
        for i in range(k-1): dr.polygon([px((q.x,q.y)) for q in(lf[i],lf[i+1],rg[i+1],rg[i])],fill=255)
    for p in WP:
        try: poly_flat('ww',p,-.0+.12,wm)
        except Exception: pass
        dr.polygon([px(q) for q in p],fill=255)
    print('water',len(WP))
    rl=G('wroad'); no=rl.n('ShaderNodeTexNoise'); no.inputs['Scale'].default_value=.02; tc=rl.n('ShaderNodeTexCoord'); rl.t.links.new(tc.outputs['Object'],no.inputs['Vector']); rl.set('Base Color',(.05,.045,.045,1)); rl.set('Emission Color',(1,.66,.33,1)); cd=rl.n('ShaderNodeCameraData'); far=rl.m2('SUBTRACT',1,rl.m2('EXPONENT',rl.m2('MULTIPLY',rl.m2('POWER',rl.m2('DIVIDE',cd.outputs[2],4600.),1.6),-1))); rl.set('Emission Strength',rl.m2('MULTIPLY',rl.m2('ADD',.05,rl.m2('MULTIPLY',far,1.25)),rl.m2('ADD',.55,rl.m2('MULTIPLY',rl.m2('POWER',no.outputs[0],2.2),3.4)))); rm=finish(rl); RD=[]
    for t,gm in O('wide_road').roads():
        if len(gm)<2: continue
        w={'motorway':26,'trunk':26,'primary':22,'secondary':15}[t['highway']]; z=9 if t.get('bridge') or t['highway']=='motorway' else .3
        if min(math.hypot(*q) for q in gm)<170: continue
        RD.append((gm,w*(1+min(1.3,math.hypot(*gm[0])/7000)),0)); dr.line([px(q) for q in gm],fill=max(1,60),width=max(1,int(w*1.4/PX)))
    if RD: ribbons('wroads',RD,.35,rm)
    print('roads',len(RD)); m=np.asarray(mk) if False else mk.load()
    C=[(0,0,900,1.),(300,-900,700,.55),(-350,-1100,900,.6),(250,-2700,900,.45),(100,-3900,900,.5),(1900,-1300,800,.55),(900,-6300,700,.5)]
    a0=math.radians(30.8); rot=lambda x,y:(x*math.cos(a0)+y*math.sin(a0),-x*math.sin(a0)+y*math.cos(a0)) # 北向き座標→駅の座標
    C=[(*rot(x,y),r,w) for x,y,r,w in C]; bl=[]; pts=[]
    for i in range(64000):
        r=880+R.random()**.70*(15500-880); a=R.uniform(0,6.283); x,y=r*math.cos(a),r*math.sin(a); u,v=px((x,y))
        if not(0<=u<N and 0<=v<N) or m[int(u),int(v)]: continue
        den=sum(w*math.exp(-((x-cx)**2+(y-cy)**2)/(2*rr*rr)) for cx,cy,rr,w in C); s=R.uniform(9,26)*(1+r/9000); h=R.choice([7,8,9,11,14,20,30])*(1+den*1.4)+(den*R.random()**3*130); an=R.uniform(0,1.57)*.12+a0; c,q=math.cos(an)*s/2,math.sin(an)*s/2; d=R.uniform(.6,1.4)
        bl.append(({'height':str(h)},[(x-c+q*d,y-q-c*d),(x+c+q*d,y+q-c*d),(x+c-q*d,y+q+c*d),(x-c-q*d,y-q+c*d)],i*37+3))
        if R.random()<.42: pts.append((x+R.uniform(-20,20),y+R.uniform(-20,20),R.uniform(4,h*.6+4),R.choice([0,0,0,4,4,2]),1.5+r/3800))
    vk={'motorway','trunk','primary','secondary','tertiary','residential','unclassified','service'} # 駅まわりの街灯と車の灯り
    for t,gm in M0.roads(vk):
        big=t['highway'] in('motorway','trunk','primary','secondary'); st=17 if big else 26; sw=9 if big else 4
        for p,q in zip(gm,gm[1:]):
            dd=math.dist(p,q)
            if dd<1 or min(math.hypot(*p),math.hypot(*q))<95 or (abs(p[1])<45 and abs(p[0])<330): continue
            nx,ny=-(q[1]-p[1])/dd,(q[0]-p[0])/dd
            for _i in range(int(dd/st+R.random())):
                t_=R.random(); sd=R.choice([-1,1]); x,y=p[0]+(q[0]-p[0])*t_+nx*sd*sw,p[1]+(q[1]-p[1])*t_+ny*sd*sw; pts.append((x,y,7,R.choice([0,4,4]),1.15))
                if big: sd=R.choice([-1,1]); u=R.uniform(1.5,5.5)*sd; pts.append((x+nx*(u-sw*sd),y+ny*(u-sw*sd),1.1,1 if sd<0 else 4,.8))
    for gm,w,_ in RD:
        for p,q in zip(gm,gm[1:]):
            dd=math.dist(p,q)
            for _i in range(int(dd/62+R.random())): t=R.random(); x,y=p[0]+(q[0]-p[0])*t,p[1]+(q[1]-p[1])*t; pts.append((x+R.uniform(-w,w)*.4,y+R.uniform(-w,w)*.4,10,R.choice([0,0,4]),1.6+math.hypot(x,y)/3600))
    fc=facade('wf',lit=.6,power=2.1,warm=(1,.62,.28),coolf=.2,cell=(3.2,3.8),pal=[(.36,.34,.33),(.25,.24,.25),(.45,.42,.39),(.2,.2,.22)]); buildings(bl,[fc],hmat('wrf',(.13,.12,.135)))
    BM=bmats(1.5); vs=[];fs=[];mi=[]
    for x,y,z,mm,r in pts:
        n=len(vs); vs+=[(x+a*r,y+b*r,z+c*r) for a,b,c in((1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1))]; fs+=[(n+4,n,n+2),(n+4,n+2,n+1),(n+4,n+1,n+3),(n+4,n+3,n),(n+5,n+2,n),(n+5,n+1,n+2),(n+5,n+3,n+1),(n+5,n,n+3)]; mi+=[mm]*8
    o=meshobj('wl',vs,fs,BM); o.data.polygons.foreach_set('material_index',mi); print('bld',len(bl),'pts',len(pts))
    g=G('wland'); tc=g.n('ShaderNodeTexCoord'); e=0
    for sc,wd,st in((1/520,.018,1.1),(1/170,.030,.42)):
        v=g.n('ShaderNodeTexVoronoi'); v.feature='DISTANCE_TO_EDGE'; v.inputs['Scale'].default_value=sc; v.inputs['Randomness'].default_value=.62; g.t.links.new(tc.outputs['Object'],v.inputs['Vector']); e=g.m2('ADD',e,g.m2('MULTIPLY',g.m2('LESS_THAN',v.outputs[0],wd),st))
    no=g.n('ShaderNodeTexNoise'); no.inputs['Scale'].default_value=1/1500; g.t.links.new(tc.outputs['Object'],no.inputs['Vector']); g.set('Base Color',(.10,.098,.115,1)); g.set('Emission Color',(1,.70,.40,1)); cd=g.n('ShaderNodeCameraData'); e=g.m2('MULTIPLY',e,g.m2('SUBTRACT',1,g.m2('EXPONENT',g.m2('MULTIPLY',g.m2('POWER',g.m2('DIVIDE',cd.outputs[2],4200.),2.),-1)))); g.set('Emission Strength',g.m2('MULTIPLY',e,g.m2('MULTIPLY',g.m2('POWER',no.outputs[0],1.6),1.5)))
    poly_flat('wland',[(-90000,-90000),(90000,-90000),(90000,90000),(-90000,90000)],-.3,finish(g))
    # 北と東の山並み（生駒・北摂）
    vs=[];fs=[]; n=150
    for i in range(n+1):
        a=math.radians(-40+230*i/n); r=21000; h=330+420*abs(math.sin(i*.21))*(.6+.4*math.sin(i*.63+1))+90*math.sin(i*1.7); vs+=[(r*math.cos(a),r*math.sin(a),-5),(r*1.06*math.cos(a),r*1.06*math.sin(a),h)]
    for i in range(n): fs.append((2*i,2*i+2,2*i+3,2*i+1))
    meshobj('mt',vs,fs,hmat('mt',(.02,.025,.04)))
