"神戸の部品：山と港の地形・ポートタワー・灯りの並木・洋館・連絡橋・つり橋"
from hi import *
import hi as _hi,su as _su,nw as _nw,lib,sys,numpy as np
_s=open(ROOT+'/work/terra.py').read().replace('na_dem','ko_dem').replace('na_wide_road','ko_wide_road')
_a=_s.index("AN=["); _b=_s.index("\n",_a)
_s=_s[:_a]+'''AN=[(34.694,135.195,600,2.0,52),(34.689,135.188,500,1.6,42),(34.679,135.180,500,1.5,46),(34.681,135.174,500,1.3,30),(34.705,135.197,350,1.0,38),(34.668,135.210,900,.9,26),(34.672,135.166,700,1.1,20),(34.657,135.148,900,1.1,16),(34.648,135.125,900,.9,12),(34.706,135.220,700,1.1,22),(34.714,135.238,700,1.1,26),(34.719,135.260,800,1.,16),(34.730,135.290,900,.9,14),(34.688,135.268,700,.8,26),(34.630,135.055,800,.9,14),(34.637,135.035,700,.9,16),(34.648,134.995,900,.9,14),(34.698,135.213,450,1.1,34),(34.700,135.189,350,.9,12),(34.688,135.178,600,1.1,18),(34.738,135.320,1000,.9,16),(34.665,135.135,800,.9,12)]'''+_s[_b:]
exec(_s)
def coast(T,cam=(0,0),near=0,rmax=8000,zoff=0,pt=1.,st=26,seed=2): # 岸壁の灯り（標高タイルの海ぎわから）
    R=random.Random(seed); g=np.arange(-rmax,rmax,30.); X,Y=np.meshgrid(g,g); Z=T.alts(X,Y); land_=Z>.3; sea=Z<-1; e=land_&(np.roll(sea,1,0)|np.roll(sea,-1,0)|np.roll(sea,1,1)|np.roll(sea,-1,1)); L=[]
    for x,y in zip(X[e],Y[e]):
        D=math.hypot(x-cam[0],y-cam[1])
        if near<D<rmax and R.random()<.8: L.append((float(x)+R.uniform(-9,9),float(y)+R.uniform(-9,9),zoff+9,R.choice([0,0,4,4,2]),pt*(.7+D/2900)))
    return L
globals()['coast']=coast
_P='WD WL WP TL TLR BK GD SG_ VR HI GLOWW GLOWS ST BM_'.split()
def palN():
    _hi.palN(); m=sys.modules['__main__']; [globals().__setitem__(k,getattr(m,k)) for k in _P if hasattr(m,k)]
def sky_k(k=1.): world(top=(.008*k,.026*k,.115*k),hor=(.34*k,.125*k,.125*k),low=(.08,.05,.08)) # 冬の夕暮れ
HZK=(.135,.066,.078)
def brick(name='rengaK',c1=(.30,.075,.035),c2=(.42,.13,.06),mo=(.30,.27,.23),w=.22,h=.075,ms=.006):
    br=G(name); tc=br.n('ShaderNodeTexCoord'); sx=br.n('ShaderNodeSeparateXYZ'); br.t.links.new(tc.outputs['Object'],sx.inputs[0]); cx=br.n('ShaderNodeCombineXYZ'); br.put(cx.inputs[0],br.m2('ADD',sx.outputs[0],sx.outputs[1])); br.put(cx.inputs[1],sx.outputs[2]); b=br.n('ShaderNodeTexBrick'); I=b.inputs; I['Scale'].default_value=1; I['Brick Width'].default_value=w; I['Row Height'].default_value=h; I['Mortar Size'].default_value=ms; I['Color1'].default_value=(*c1,1); I['Color2'].default_value=(*c2,1); I['Mortar'].default_value=(*mo,1); br.t.links.new(cx.outputs[0],I['Vector']); br.t.links.new(b.outputs[0],br.b.inputs['Base Color']); br.set('Roughness',.8); return finish(br)
def goldled(): return [led('gled0',(1,.42,.085),7),led('gled1',(1,.54,.15),5.5)]
def lighttree(L,h=8.,n=2600,leds=None,r=.026,kinds=3,name='hikari'):
    "電球を巻いた冬の並木。同じ木を使いまわして軽くする"
    C=[]; leds=leds or goldled()
    for k in range(min(kinds,len(L))):
        o=tree((0,0,0),h,40+k,leds=leds,ledn=n,leds_r=r,trunkled=1,trunk=.13,spread=.50); C.append(collect(o,f'{name}{k}'))
    for i,(x,y,z,s) in enumerate(L): inst(C[i%len(C)],(x,y,z),i*1.7,s)
def porttower(T=None,light=True,det=1.):
    "ポートタワー：高さ108mの鼓の形。赤い管の格子と中のエレベーター筒、上の5層"
    T=T or Matrix(); B=MB(T); rd=mat('ptred',(.62,.035,.022),.38,coat=.3,emit=(1,.045,.02),es=.26); wh=mat('ptwh',(.62,.60,.58),.5); gl=led('ptgl',(1,.66,.34),2.0); gr=mat('ptg',(.05,.06,.08),.15); dk=mat('ptdk',(.10,.10,.11),.6)
    n=32; H0,H1=6.,90.; R0,R1=12.2,8.8; tw=math.radians(112); wst=lambda a,z:(R0 if 0 else 0)
    P=lambda i,s:( (R0*math.cos(2*math.pi*i/n),R0*math.sin(2*math.pi*i/n),H0),(R1*math.cos(2*math.pi*i/n+s*tw),R1*math.sin(2*math.pi*i/n+s*tw),H1))
    for i in range(n):
        for s in(-1,1): a,b=P(i,s); B.pole(a,b,.20,rd,.18,8)
    rad=lambda z:(lambda t:math.hypot(R0*(1-t)+R1*t*math.cos(tw),R1*t*math.sin(tw)))((z-H0)/(H1-H0))
    for k in range(1,25): z=H0+k*(H1-H0)/25; r=rad(z)+.05; B.pipe([(r*math.cos(j*.19635),r*math.sin(j*.19635),z) for j in range(33)],.085,rd,5)
    B.pole((0,0,0),(0,0,92),3.3,mat('ptcore',(.30,.14,.12),.5,emit=(1,.20,.10),es=.10),None,24)
    for k in range(14): B.pipe([(3.36*math.cos(j*.3927),3.36*math.sin(j*.3927),10+k*6) for j in range(17)],.10,led('ptc2',(1,.42,.18),2.2),5)
    B.pole((0,0,0),(0,0,5.6),15.5,wh,None,40); B.pole((0,0,.8),(0,0,4.8),15.62,gl,None,40); B.pole((0,0,5.6),(0,0,6.1),16.4,wh,None,40)
    for z0,z1,r in((79,82.4,8.0),(82.9,86.3,8.9),(86.8,90.2,9.6),(90.7,94.1,10.0),(94.6,97.6,9.4)): B.pole((0,0,z0),(0,0,z1),r,gr,r+.15,40); B.pole((0,0,z0+.7),(0,0,z1-.7),r+.10,gl,r+.18,40); B.pole((0,0,z1),(0,0,z1+.5),r+.75,rd,None,40); [B.box(((r+.25)*math.cos(j*.2618),(r+.25)*math.sin(j*.2618),(z0+z1)/2),(.16,.16,z1-z0),rd,j*.2618) for j in range(24)]
    B.pipe([(9.9*math.cos(j*.157),9.9*math.sin(j*.157),98.9) for j in range(41)],.10,rd,5); [B.pole((9.9*math.cos(j*.2618),9.9*math.sin(j*.2618),97.9),(9.9*math.cos(j*.2618),9.9*math.sin(j*.2618),98.9),.07,rd,None,5) for j in range(24)]
    B.pole((0,0,97.6),(0,0,101),4,wh,3.6,20); B.pole((0,0,101),(0,0,108),.35,rd,.1,8); B.done('porttower')
    if light:
        for a in range(6): q=a*1.047; spot(T@V((26*math.cos(q),26*math.sin(q),1)),T@V((3*math.cos(q),3*math.sin(q),62)),15000,(1,.10,.05),.9)
        for z in(20,45,70): q=point(T@V((0,0,z)),2600,(1,.16,.07),3); q.visible_glossy=False
def spaceframe(T,light=True):
    "海洋博物館：帆と波をかたどった白い立体トラスの大屋根"
    B=MB(T); w=mat('sfw',(.74,.74,.76),.4,emit=(.80,.86,1),es=.34); nu,nv=22,7
    def S(i,j,o=0.): # i:長手 j:短手
        u=i/nu*2-1; v=j/nv*2-1; h=14+22*abs(u)**1.9*(1. if u<0 else 1.28)+3.5*v*u; return V((u*54,v*(11+6*abs(u)),h-o*2.6))
    for i in range(nu+1):
        for j in range(nv+1):
            a=S(i,j)
            if i<nu: B.beam(a,S(i+1,j),.20,.20,w)
            if j<nv: B.beam(a,S(i,j+1),.20,.20,w)
            if i<nu and j<nv:
                c=(S(i,j)+S(i+1,j)+S(i,j+1)+S(i+1,j+1))/4-V((0,0,2.6)); [B.beam(c,q,.13,.13,w) for q in(S(i,j),S(i+1,j),S(i,j+1),S(i+1,j+1))]
                if i<nu-1: c2=(S(i+1,j)+S(i+2,j)+S(i+1,j+1)+S(i+2,j+1))/4-V((0,0,2.6)); B.beam(c,c2,.15,.15,w)
                if j<nv-1: c2=(S(i,j+1)+S(i+1,j+1)+S(i,j+2)+S(i+1,j+2))/4-V((0,0,2.6)); B.beam(c,c2,.15,.15,w)
    for x in(-34,-14,14,34): [B.beam((x,y,0),(x*1.12,y*1.3,12+14*abs(x/54)**1.9),.5,.5,w) for y in(-7,7)]
    B.box((0,0,4.6),(76,26,9.2),mat('kbb',(.36,.34,.33),.6)); B.box((0,-13.1,4.2),(72,.2,5.6),led('kbg',(1,.70,.40),1.6)); [B.box((-36+i*3,-13.25,4.2),(.25,.2,6),BK) for i in range(25)]; B.done('spaceframe')
    if light: [spot(T@V((x,-24,1)),T@V((x*.9,0,24)),22000,c,1.2) for x,c in((-40,(.45,.62,1)),(-14,(.7,.8,1)),(14,(.7,.8,1)),(40,(.45,.62,1)))]
def yofu(B,w,h,fl,wall,stone,glass,bays=5,y=0,arch=True,cor=.9,d=10,lite=.75,seed=0,order=False):
    "石造りの洋風ビルの正面（局所 x:0..w, 正面は -Y）"
    R=random.Random(seed); B.box((w/2,d/2,h/2),(w,d,h),wall); bw=w/bays; g0=mat('ydk',(.03,.035,.05),.15)
    B.box((w/2,-.12,.45),(w+.3,.5,.9),stone); B.box((w/2,-.35,h),(w+.9,cor*2,.5),stone); B.box((w/2,-.2,h+.5),(w+.3,.6,.6),stone); [B.box((w*(i+.5)/int(w/.6),-.55,h-.42),(.26,.5,.32),stone) for i in range(int(w/.6))]
    f0=5.0; fh=(h-f0-1.0)/max(1,fl-1)
    for i in range(bays):
        x=(i+.5)*bw; ww=bw*.56
        B.box((x,-.02,2.2),(ww+.3,.06,3.4),glass); [B.box((x+u*(ww/2+.22),-.14,2.3),(.3,.34,4.0),stone) for u in(-1,1)]; B.box((x,-.08,2.0),(.06,.08,3.2),BK); B.box((x,-.08,3.05),(ww,.08,.07),BK)
        if arch:
            n=10; r=ww/2+.15; [B.add([(x,-.03,3.85)]+[(x+r*math.cos(math.pi*k/n),-.03,3.85+r*.8*math.sin(math.pi*k/n)) for k in(j,j+1)],[(0,1,2)],glass) for j in range(n)]; [B.beam((x+(r+.16)*math.cos(math.pi*j/n),-.16,3.85+(r*.8+.16)*math.sin(math.pi*j/n)),(x+(r+.16)*math.cos(math.pi*(j+1)/n),-.16,3.85+(r*.8+.16)*math.sin(math.pi*(j+1)/n)),.34,.32,stone) for j in range(n)]
        for f in range(fl-1):
            z=f0+.5+f*fh+fh*.48; hh=fh*.62; B.box((x,-.02,z),(ww*.8,.06,hh),glass if R.random()<lite else g0); B.box((x,-.07,z),(.05,.06,hh),stone); B.box((x,-.07,z+hh*.15),(ww*.8,.06,.05),stone); [B.box((x+u*ww*.45,-.09,z),(.16,.22,hh+.2),stone) for u in(-1,1)]; B.box((x,-.13,z-hh/2-.12),(ww*.8+.5,.34,.18),stone); B.box((x,-.13,z+hh/2+.14),(ww*.8+.4,.30,.22),stone)
    for i in range(bays+1): x=min(w-.35,max(.35,i*bw)); (B.pole((x,-.45,5.4),(x,-.45,h-1.1),.34,stone,.29,14),B.box((x,-.45,5.2),(.9,.9,.4),stone),B.box((x,-.45,h-.95),(.9,.9,.35),stone)) if order else B.box((x,-.12,h/2+2.3),(.55,.3,h-5.4),stone)
    B.box((w/2,-.22,f0),(w+.2,.5,.34),stone)

def yokan(x,y,z,w,d,h,rz,wall,shut,seed=0,rf=None,ch=None,bal=False):
    "下見板と よろい戸の異人館"
    g=led('yog',(1,.66,.32),2.2); T0=place(x,y,z,rz); B=MB(T0); B.box((0,d/2,h/2),(w,d,h),wall); fr=mat('waku',(.74,.72,.66),.5); cp=rf or mat('kasa',(.075,.08,.09),.45); [B.box((0,-.02,.18+i*.21),(w+.02,.05,.02),mat('kage',(.20,.19,.18),.8)) for i in range(int(h/.21))]; [B.box((u*w/2,-.03,h/2),(.2,.14,h),fr) for u in(-1,1)]; n=max(2,int(w/2.3)); R=random.Random(seed)
    for f in range(int(h/3)): [shutter(B,-w/2+(i+.5)*w/n,-.02,1.75+f*3.05,.85,1.55,shut,g if R.random()<.85 else BK,fr) for i in range(n)]
    if bal: # ベランダ
        B.box((0,-1.1,3.15),(w,2.2,.22),fr); B.box((0,-1.1,h-.1),(w+.3,2.4,.2),fr); [B.pole((-w/2+.15+i*(w-.3)/n,-2.1,0),(-w/2+.15+i*(w-.3)/n,-2.1,h),.10,fr,None,10) for i in range(n+1)]; B.box((0,-2.1,4.15),(w,.07,.07),fr); [B.box((-w/2+.1+i*.18,-2.1,3.7),(.03,.03,.9),fr) for i in range(int(w/.18))]
    B.T=T0@Matrix.Translation((0,d/2,0)); hip(B,w,d,h,2.0,cp,.7,rm=mat('kasa2',(.12,.125,.14),.4)); B.box((w*.2,.6,h+2.1),(.7,.7,1.7),ch or wall); B.box((w*.2,.6,h+3.0),(.9,.9,.14),ST); B.done('yokan')
def kazami(T,RG):
    "風見鶏の館：れんがの壁、木組みの2階、とがった塔"
    B=MB(T); g=led('kzg',(1,.64,.30),2.4); wd=mat('kzw',(.13,.055,.028),.55); cr=mat('kzc',(.56,.46,.31),.75); sl=mat('kzs',(.10,.060,.050),.55); cu=mat('kzt',(.20,.085,.045),.45); fr=mat('waku',(.74,.72,.66),.5)
    B.box((0,5,1.0),(14.4,10.4,2.0),ST); B.box((0,5,4.0),(14,10,4.2),RG); B.box((0,5,7.6),(14.3,10.3,3.2),cr)
    for x in[-7.1+i*1.183 for i in range(13)]: B.box((x,-.20,7.6),(.20,.14,3.2),wd)
    for z in(6.1,7.0,9.1): B.box((0,-.20,z),(14.4,.16,.24),wd)
    for x in(-2.2,.6,3.4,5.9): B.box((x,-.06,4.1),(1.3,.10,2.2),fr); B.box((x,-.12,4.1),(1.05,.10,1.95),g); B.box((x,-.18,4.1),(.05,.05,1.95),fr); B.box((x,-.18,4.4),(1.05,.05,.05),fr); B.box((x,-.20,8.05),(1.25,.14,1.7),fr); B.box((x,-.28,8.05),(1.0,.08,1.5),g); B.box((x,-.33,8.05),(.05,.05,1.5),fr)
    B.T=T@Matrix.Translation((0,5,0)); hip(B,14.6,10.6,9.2,5.4,sl,.9,rm=sl); B.box((4,1,13.6),(1.0,1.0,4.2),RG); B.box((4,1,15.8),(1.3,1.3,.25),ST)
    B.T=T@Matrix.Translation((.8,-.3,0)); hip(B,3.4,3.0,9.2,3.4,sl,.4,rm=sl); B.box((0,-1.2,10.0),(1.6,.3,1.3),fr); B.box((0,-1.37,10.0),(1.3,.1,1.05),g)
    B.T=T@Matrix.Translation((-5.3,-.4,0)); B.pole((0,0,0),(0,0,2),2.5,ST,None,8); B.pole((0,0,2),(0,0,6.1),2.35,RG,None,8); B.pole((0,0,6.1),(0,0,10.6),2.4,cr,None,8)
    for k in range(8):
        a=k*math.pi/4+math.pi/8; B.box((2.42*math.cos(a),2.42*math.sin(a),8.35),(.22,.22,4.5),wd,a); q=k*math.pi/4; [(B.box((2.22*math.cos(q),2.22*math.sin(q),z),(.12,1.0,1.6),fr,q),B.box((2.29*math.cos(q),2.29*math.sin(q),z),(.10,.78,1.4),g,q)) for z in(4.1,8.2)]
    for z in(6.2,7.1,10.5): B.pole((0,0,z),(0,0,z+.2),2.55,wd,None,8)
    for z0,z1,r0,r1 in((10.7,11.9,3.0,1.9),(11.9,17.5,1.9,.06)): B.pole((0,0,z0),(0,0,z1),r0,cu,r1,8)
    B.pole((0,0,17.4),(0,0,19.0),.05,BK,None,6); gd=mat('kzk',(.75,.48,.14),.35,.6,emit=(1,.62,.2),es=.5); B.add([(x*.9-.35,-.02,z*.9+18.7) for x,z in((0,.3),(.15,.62),(.35,.45),(.55,.5),(.78,.9),(1.02,.72),(.90,.45),(.72,.18),(.45,.05),(.2,.08))],[tuple(range(10))],gd); B.add([(x*.9-.35,.02,z*.9+18.7) for x,z in((0,.3),(.15,.62),(.35,.45),(.55,.5),(.78,.9),(1.02,.72),(.90,.45),(.72,.18),(.45,.05),(.2,.08))],[tuple(range(10))[::-1]],gd); B.T=T; B.done('kazami')
    for x in(-9,-3,3,8): spot(T@V((x,-9,.3)),T@V((x*.7,0,7)),1500,(1,.72,.38),1.3)
    spot(T@V((-9,-8,3)),T@V((-5.3,0,15)),2600,(1,.72,.38),.8)
