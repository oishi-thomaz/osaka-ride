from wa import *
s=reset(); sky_dusk(); haze(1500,(.15,.085,.13)); pal()
KW=woodmat('kw',(.060,.036,.020),(.24,.155,.088)); B=MB()
# 本堂：舞台の床を z=13 とする。正面は -Y
F=13.; B.box((0,9,F-.25),(38,27,.5),KW); B.box((0,-8.2,F-.25),(19,9.,.5),KW)
for u in(-1,1): B.box((u*13.6,-6.6,F-.25),(8.6,7.0,.5),KW)
# 懸造り：柱と貫
def kake(x0,x1,y0,y1,nx,ny):
    for i in range(nx+1):
        for j in range(ny+1):
            x=x0+(x1-x0)*i/nx; y=y0+(y1-y0)*j/ny; b=max(0,(y+13)*.36); B.pole((x,y,b-.5),(x,y,F-.5),.38,KW,None,12)
    for k in range(6):
        z=F-1.3-k*2.0
        for j in range(ny+1): 
            y=y0+(y1-y0)*j/ny
            if z>(y+13)*.36: B.box(((x0+x1)/2,y,z),(x1-x0+1.4,.26,.52),KW)
        for i in range(nx+1):
            x=x0+(x1-x0)*i/nx; e=min(y1,z/.36-13); 
            if e>y0: B.box((x,(y0+e)/2,z-.3),(.26,e-y0+1.2,.52),KW)
kake(-8.9,8.9,-12.2,-4.6,6,3); kake(-17.4,-10,-9.6,-4,3,2); kake(10,17.4,-9.6,-4,3,2); kake(-18,18,-3.4,1.5,12,1)
def hrail(P): 
    for p,q in zip(P,P[1:]):
        p,q=V(p),V(q); 
        for h in(.28,.68,1.15): B.beam(p+V((0,0,h)),q+V((0,0,h)),.13,.12,KW)
        n=max(1,round((q-p).length/1.5)); [B.box(p.lerp(q,i/n)+V((0,0,.6)),(.15,.15,1.2),KW) for i in range(n+1)]
hrail([(-17.8,-4,F),(-17.8,-10,F),(-9.4,-10,F),(-9.4,-12.6,F),(9.4,-12.6,F),(9.4,-10,F),(17.8,-10,F),(17.8,-4,F)])
# 本堂の柱列・障子・大屋根（桧皮の寄棟）と両翼の入母屋
for i in range(10): x=-15.8+31.6*i/9; B.pole((x,-2.6,F),(x,-2.6,F+7),.40,KW,None,14); B.pole((x,1.0,F),(x,1,F+7),.38,KW,None,12)
B.box((0,12,F+3.6),(31,20,7.2),KW); B.box((0,-2.6,F+6.4),(33,.5,.7),KW); B.box((0,-2.6,F+5.2),(33,.3,.4),KW)
for i in range(9): x=-14.05+31.6*i/9*.99; B.box((x,1.7,F+2.5),(2.9,.1,4.6),GLOWS if i in(1,2,3,4,5,6,7) else WD); [B.box((x-1.45+q*.36,1.6,F+2.5),(.06,.06,4.6),KW) for q in range(9)]; [B.box((x,1.6,F+.6+q*.6),(2.9,.05,.05),KW) for q in range(8)]
for i in range(8): lantern((-14.05+31.6*(i+.5)/9,-1.6,F+5.0),2.2,None,e=2.6,light=60)
B.T=place(0,9,0); P=eave(B,20.6,15.8,F+8.2,7.2,.5,F+19.2,1.5,HI,HI,bark=True,th=.75,sag=.42,nt=9); rafters(B,P,20.6,15.8,16.2,11.4,F+7.6,KW,.55,.16,.2,soff=KW,dz=-.85); bracket(B,15.9,11.2,F+6.6,1.3,1.4,KW,KW,3,3.4); B.box((0,0,F+19.6),(15.4,.9,1.1),TLR); [B.box((u*7.7,0,F+20.1),(.5,1.3,2.0),TLR) for u in(-1,1)]
for u in(-1,1): # 翼廊：妻を正面に向ける
    B.T=place(u*13.6,-3.4,0,math.pi/2); irimoya(B,7.4,5.3,F+6.6,5.6,2.6,F+8.3,F+10.6,.75,True,pitch=.4,raft=(5.2,3.4,F+6.3),over=1.1,gold=True,ridgeh=.6,th=.45); [B.pole((x,y,F),(x,y,F+6.4),.30,KW,None,12) for x in(-5.6,-1.4) for y in(-3.2,3.2)]
B.T=Matrix(); B.done('kiyomizu')
# 斜面と紅葉の海
fm=forest('mori',(.030,.012,.006),(.15,.045,.012),.35,1.2); Zg=lambda x,y:max(-9,(y+13)*.36)+2.2*math.sin(x*.05+1)*math.sin(y*.06)+max(0,(abs(x)-22)*.14)
xs=[-120+i*4 for i in range(61)]; yy=[-80+i*4 for i in range(56)]; W=61; meshobj('shamen',[(x,y,Zg(x,y)-.4) for y in yy for x in xs],[(j*W+i,j*W+i+1,(j+1)*W+i+1,(j+1)*W+i) for j in range(55) for i in range(60)],fm,smooth=True)
R=random.Random(12); src=[]
for k in range(8):
    n0=len(bpy.data.objects); a=maple((0,0,0),8,500+k,[0,1,0,2,3,1,0,2][k],15000,.17,glow_=.16); ob=[o for o in bpy.data.objects if o.name.startswith(('mpl','tree')) and o not in sum([list(c.objects) for c in src],[])]; src.append(collect(ob,f'mp{k}'))
T=[]
for i in range(2600):
    x,y=R.uniform(-64,64),R.uniform(-58,64)
    if abs(x)<21.5 and y>-15.5: continue
    if any((x-a)**2+(y-b)**2<(2.75 if y<0 else 4.6)**2 for a,b in T): continue
    if math.hypot(x-34,y+50)<9: continue
    T.append((x,y)); z=Zg(x,y); g_=R.uniform(.72,1.12) if y<0 else R.uniform(1,1.5); inst(src[R.randrange(8)],(x,y,z),R.uniform(0,6),g_)
print('trees',len(T))
for x,y,p in((-30,-22,6000),(-14,-24,6000),(2,-26,6000),(18,-24,6000),(33,-18,6000),(-24,-38,6000),(-4,-42,5000),(14,-40,5000),(-40,2,5000),(40,6,5000)): z=Zg(x,y); spot((x,y-5,z+.4),(x,y+4,z+7),p*1.5,(1,.66,.34),2.2,1,.6)
for x in(-16,-8,0,8,16): spot((x*1.1,-20,Zg(x,-20)+1),(x,-9,F-5),26000,(1,.70,.38),1.5); spot((x*1.15,-16.6,3.6),(x,-9,8.5),4200,(1,.70,.38),2.3); spot((x,-11.5,F+.5),(x*.8,3,F+9.5),3400,(1,.74,.44),1.7)
spot((-36,-12,14),(-8,2,F+13),20000,(1,.76,.5),.8); spot((36,-14,14),(8,2,F+13),20000,(1,.76,.5),.8)
# 観音の慈悲を表す青い光の帯
bm_=G('hikari'); e_=bm_.n('ShaderNodeEmission'); e_.inputs[0].default_value=(.08,.24,1,1); tc=bm_.n('ShaderNodeTexCoord'); sp=bm_.n('ShaderNodeSeparateXYZ'); bm_.t.links.new(tc.outputs['Generated'],sp.inputs[0]); lw=bm_.n('ShaderNodeLayerWeight'); lw.inputs[0].default_value=.5; fa=bm_.m2('POWER',bm_.m2('SUBTRACT',1,lw.outputs[1]),2.2); bm_.put(e_.inputs[1],bm_.m2('MULTIPLY',fa,bm_.m2('MULTIPLY',bm_.m2('SUBTRACT',1,bm_.m2('MULTIPLY',sp.outputs[2],.92)),1.35))); t_=bm_.n('ShaderNodeBsdfTransparent'); ad=bm_.n('ShaderNodeAddShader'); bm_.t.links.new(e_.outputs[0],ad.inputs[0]); bm_.t.links.new(t_.outputs[0],ad.inputs[1]); ot=[n for n in bm_.t.nodes if n.type=='OUTPUT_MATERIAL'][0]; bm_.t.links.new(ad.outputs[0],ot.inputs[0]); bm_.m.cycles.emission_sampling='NONE'
bo=cyl('beam',(0,0,0),(0,0,420),1.2,bm_.m,None,40,8.5); bo.location=(6,34,26); bo.rotation_euler=(V((-.93,.20,.30))).to_track_quat('Z','Y').to_euler(); bo.visible_shadow=False
# 遠くの街の灯と山
pts=[(R.uniform(-900,300),R.uniform(500,1500),R.uniform(-20,14),R.choice([0,0,4,4,2])) for _ in range(2600)]; bulbs('machi',pts,bmats(1.),1.1)
mountain([(x,1900+60*math.sin(x*.006),150+60*math.sin(x*.004+1)+18*math.sin(x*.017)) for x in range(-1900,1901,90)],forest('mt',(.03,.03,.04),(.10,.06,.05),.03,12),back=300)
people([('Female_Adult_14',(-4.5,-11.4,F),-1.57,-5),('Male_Adult_17',(-3.6,-11.5,F),-1.57,-20),('Female_Adult_12',(3.6,-11.4,F),-1.57,-12),('Business_Male_01',(6.2,-11.2,F),-1.57,-24),('Female_Adult_05',(-7.4,-11.3,F),-1.4,-9)])
cam=(35,-56,13.5); camera(cam,(-1.5,-2,17.4),35)
save('y_kiyomizu',A1,A2)
