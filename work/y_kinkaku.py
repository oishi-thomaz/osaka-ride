from wa import *
s=reset(); sky_dusk(); haze(700,(.15,.085,.13)); pal(); soko()
AU=G('kinpaku'); no=AU.n('ShaderNodeTexNoise'); no.inputs['Scale'].default_value=1.8; no.inputs['Detail'].default_value=5; tc=AU.n('ShaderNodeTexCoord'); AU.t.links.new(tc.outputs['Object'],no.inputs['Vector']); AU.set('Base Color',AU.mix(no.outputs[0],(.95,.46,.035),(1,.64,.10))); AU.set('Metallic',.45); AU.set('Roughness',AU.m2('ADD',.24,AU.m2('MULTIPLY',no.outputs[0],.22))); AU=finish(AU)
A,D=5.9,4.3; B=MB(place(0,0,.35))
# 石の土台
B.box((0,0,-.1),(2*A+3.6,2*D+3.6,.7),ST)
# 1層：白壁と素木、広縁
B.box((0,.6,1.75),(2*A-1.6,2*D-1.8,2.9),WP); B.box((0,0,.42),(2*A+1.6,2*D+1.6,.16),WD)
def cols(a,d,z,h,m,nx,ny,r=.13):
    for i in range(nx+1):
        for y in(-d,d): B.box((-a+2*a*i/nx,y,z+h/2),(r*2,r*2,h),m)
    for i in range(1,ny):
        for x in(-a,a): B.box((x,-d+2*d*i/ny,z+h/2),(r*2,r*2,h),m)
cols(A,D,.5,2.9,WD,5,4); B.box((0,0,3.32),(2*A+.3,2*D+.3,.22),WD)
for i in range(5): # 蔀戸・障子（前面の奥）
    x=-A+1+(2*A-2)*(i+.5)/5; B.box((x,-D+1.45,1.7),((2*A-2)/5-.2,.06,2.3),mat('shoji_k',(.6,.5,.35),.7,emit=(1,.62,.28),es=.55) if i in(1,3) else WP); [B.box((x+q*.25,-D+1.40,1.7),(.03,.03,2.3),WD) for q in range(-3,4)]; [B.box((x,-D+1.40,.9+q*.42),((2*A-2)/5-.2,.03,.03),WD) for q in range(5)]
rail(B,A+.7,D+.7,.5,.62,WD,1.0)
for a in(-1,1): # 2層の縁の持ち送り
    pass
# 2層：金
z=3.45; B.box((0,0,z+.05),(2*A+2.6,2*D+2.6,.16),AU); bracket(B,A,D,z-.45,.4,.9,WD,WD,2,1.2); B.box((0,0,z+1.65),(2*A-.3,2*D-.3,3.0),AU); cols(A,D,z+.1,3.0,AU,5,4,.12); rail(B,A+1.15,D+1.15,z+.13,.72,AU,.95)
for i in range(5):
    x=-A+2*A*(i+.5)/5; B.box((x,-D+.10,z+1.5),(2*A/5-.35,.06,2.1),AU); [B.box((x+q*(2*A/5-.35)/6,-D+.05,z+1.5),(.035,.05,2.1),AU) for q in range(-3,4)]; [B.box((x,-D+.05,z+.6+q*.6),(2*A/5-.35,.05,.035),AU) for q in range(4)]
for s_ in(-1,1):
    for i in range(4): y=-D+2*D*(i+.5)/4; [B.box((s_*(A-.10),y+q*.28,z+1.5),(.05,.035,2.1),AU) for q in range(-3,4)]
bracket(B,A,D,z+2.95,.5,.7,AU,AU,2,1.2); P=eave(B,A+2.5,D+2.5,z+3.75,3.5,3.5,z+5.35,.75,HI,HI,bark=True,th=.24); rafters(B,P,A+2.5,D+2.5,A+.6,D+.6,z+3.55,AU,.36,.09,.12,soff=AU)
# 3層：金・花頭窓
z=8.75; a=2.95; B.box((0,0,z-.02),(2*a+2.3,2*a+2.3,.16),AU); B.box((0,0,z+1.45),(2*a-.2,2*a-.2,2.6),AU); cols(a,a,z,2.6,AU,3,3,.11); rail(B,a+.95,a+.95,z+.06,.70,AU,.8)
for sd in range(4):
    an=sd*math.pi/2; Q=lambda x,y,q:(x*math.cos(an)-y*math.sin(an),x*math.sin(an)+y*math.cos(an),q)
    B.box(Q(0,-a-.02,z+1.2),(1.5,.08,2.2),AU,an); [B.box(Q(q*.18,-a-.07,z+1.2),(.03,.04,2.1),WD,an) for q in range(-4,5)]
    for u in(-1,1): # 花頭窓
        k=[(-.42,.55),(-.40,1.35),(-.30,1.72),(-.13,1.86),(0,2.05),(.13,1.86),(.30,1.72),(.40,1.35),(.42,.55)]; B.add([Q(u*2*a/3+x,-a-.03,z+h) for x,h in k],[tuple(range(8,-1,-1))],GLOWW)
        for x,h in zip(k,k[1:]): B.beam(Q(u*2*a/3+x[0],-a-.05,z+x[1]),Q(u*2*a/3+h[0],-a-.05,z+h[1]),.07,.08,BK)
bracket(B,a,a,z+2.55,.5,.7,AU,AU,2,1.0); P=eave(B,a+2.35,a+2.35,z+3.35,.35,.35,z+5.75,.85,HI,HI,bark=True,th=.24,sag=.5); rafters(B,P,a+2.35,a+2.35,a+.6,a+.6,z+3.15,AU,.34,.09,.12,soff=AU)
B.box((0,0,z+5.85),(.9,.9,.45),AU); B.pole((0,0,z+6.05),(0,0,z+6.6),.10,AU)
# 鳳凰（簡略な独自の形）
for u in(-1,1): B.add([(0,u*.05,z+7.1),(u*.75,.15,z+7.85),(u*.95,.35,z+7.45),(u*.55,.30,z+7.0),(u*.2,.1,z+6.8)],[(0,1,2,3,4) if u>0 else (4,3,2,1,0)],AU); B.pole((u*.08,0,z+6.55),(u*.08,0,z+6.95),.025,AU)
B.pole((0,-.25,z+6.9),(0,.30,z+7.15),.17,AU,.07); B.pole((0,-.22,z+6.95),(0,-.42,z+7.55),.075,AU,.05); B.box((0,-.50,z+7.58),(.09,.24,.10),AU); [B.add([(q*.06,.25,z+7.1),(q*.25,.95,z+7.9),(q*.32,1.0,z+7.55),(q*.10,.3,z+6.95)],[(0,1,2,3),(3,2,1,0)],AU) for q in(-1.5,-.5,.5,1.5)]
# 漱清（池に張り出す釣殿）
B.T=place(-A-3.0,-.5,.35); B.box((0,0,.42),(3.2,3.2,.16),WD); [B.box((x,y,1.5),(.2,.2,2.4),WD) for x in(-1.4,1.4) for y in(-1.4,1.4)]; irimoya(B,2.4,2.5,2.75,1.6,1.1,3.35,4.1,.25,True,gw=WD); rail(B,1.55,1.55,.5,.55,WD,.8)
B.done('kinkaku')
# 池と島、森
wt=water('mizu',.55,.022,(.004,.010,.012),.025); poly_flat('pond',[(-60,-62),(60,-62),(60,-5.0),(-60,-5.0)],-.12,wt); 
fg=forest('koke',(.012,.022,.006),(.05,.055,.016),1.5,.2); poly_flat('land',[(-160,-5.0),(160,-5.0),(160,200),(-160,200)],-.02,fg)
R=random.Random(5); rk=[]
for i in range(120): x=R.uniform(-42,42); rk.append((x,-5.2+R.uniform(-.7,.8),-.05,R.uniform(.25,.8)))
for cx,cy,r in((-13,-21,3.2),(11.5,-25,2.6),(3.5,-14.5,1.1),(-20,-13,2.4)):
    for i in range(int(16*r/2)): a_=R.uniform(0,6.28); rk.append((cx+r*math.cos(a_),cy+r*.55*math.sin(a_),-.1,R.uniform(.3,.7)))
    if r>2: poly_flat('isl',[(cx+r*.97*math.cos(k*.5236),cy+r*.53*math.sin(k*.5236)) for k in range(12)],.18,fg)
rocks(rk,3)
def pine(loc,h,seed):
    R=random.Random(seed); B=MB(); p=V(loc); P=[p]; 
    for i in range(6): p=p+V((R.gauss(0,.10)*h,R.gauss(0,.08)*h,h/6)); P.append(p)
    for i in range(6): B.pole(P[i],P[i+1],.05*h*(1-i*.13)*.55,WD,.05*h*(1-(i+1)*.13)*.55,8,False)
    vs=[];fs=[]
    for i in range(9):
        t=.42+.58*i/8; q=P[min(5,int(t*6))].lerp(P[min(6,int(t*6)+1)],t*6-int(t*6)) if t<1 else P[6]; an=R.uniform(0,6.28); L=h*(.42-.28*(t-.4)); c=q+V((math.cos(an)*L*.6,math.sin(an)*L*.6,h*.03)) if t<.97 else q; B.pole(q,c,.02*h*.6,WD,.01*h,6,False)
        for k in range(900):
            u=V((R.gauss(0,.42)*L*.62,R.gauss(0,.42)*L*.62,0)); w=c+u+V((0,0,h*.05*(1-min(1,u.length/(L*.7))**2)+R.uniform(-.02,.02)*h)); d=V((R.gauss(0,.7),R.gauss(0,.7),R.uniform(.3,1))).normalized()*.17; s_=d.orthogonal().normalized()*.016; n=len(vs); vs+=[tuple(w-s_),tuple(w+s_),tuple(w+d)]; fs.append((n,n+1,n+2))
    B.done('pine',smooth=True); meshobj('pl',vs,fs,mat('matsuba',(.035,.075,.022),.6))
for i,(x,y,h) in enumerate(((-13,-21,3.6),(12,-25,3.2),(-19.5,-13,3.4),(9.6,-2.2,5.2),(13.5,-1.0,6.2),(-13.5,-1.5,5.4))): pine((x,y,.1),h,i+3)
for i,(x,y,h,c) in enumerate(((17,1,7,0),(-18,1,8,0),(22,4,9,2),(-24,4,9,1),(11,9,9,0),(-12,10,10,3),(28,0,8,3),(-30,1,8,2),(4,14,11,1),(-4,15,11,2),(20,13,12,0),(-20,13,12,1))): maple((x,y,0),h,60+i,c,15000,.13,light=(0,-3.6,900) if i<9 else None)
for i in range(46): 
    x,y=R.uniform(-60,60),R.uniform(18,52); leafy('bk',(x,y,0),R.uniform(2.6,4),R.uniform(7,13),1500,R.choice([(.018,.035,.012),(.05,.035,.010),(.10,.035,.008)]),i,.30)
mountain([(x,170+20*math.sin(x*.03),24+13*math.sin(x*.018+.6)+4*math.sin(x*.07)) for x in range(-340,341,20)],forest('mt',(.012,.016,.010),(.07,.034,.016),.22,2.2),back=110)
# ライトアップ：池の縁から金閣へ
for x,y,p in((-11,-6.2,3600),(11,-6.2,3600),(0,-9,3000)): spot((x,y,.6),(0,-2,8.5),p*6.2,(1,.76,.42),1.3)
spot((-15,-8,1),(0,0,13),9000,(1,.80,.5),.8); spot((15,-8,1),(0,0,13),9000,(1,.80,.5),.8); point((0,-2.2,3.0),90,(1,.7,.38),.3)
fr=maple((6.0,-41.5,-1.2),7.4,91,0,15000,.062,spread=.8,light=(-2.2,-3.4,2600)) # 手前の額縁の紅葉
cam=(1.6,-47,2.1); camera(cam,(0,0,6.4),36)
save('y_kinkaku',A1,A2)
