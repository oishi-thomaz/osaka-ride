from hi import *
s=reset(); sky_s(.6); haze(260,(.12,.085,.07)); palN(); soko()
# 本通：丸いアーケードと光る床
g=G('yukaH'); tc=g.n('ShaderNodeTexCoord'); sx=g.n('ShaderNodeSeparateXYZ'); g.t.links.new(tc.outputs['Object'],sx.inputs[0]); fx,fy=g.m2('FRACT',g.m2('DIVIDE',sx.outputs[0],.6)),g.m2('FRACT',g.m2('DIVIDE',sx.outputs[1],.6)); jo=g.m2('MAXIMUM',g.m2('LESS_THAN',fx,.012),g.m2('LESS_THAN',fy,.012)); r=g.wn(g.m2('FLOOR',g.m2('DIVIDE',sx.outputs[0],.6)),g.m2('FLOOR',g.m2('DIVIDE',sx.outputs[1],.6)),2.); bd=g.m2('LESS_THAN',g.m2('ABSOLUTE',g.m2('SUBTRACT',g.m2('ABSOLUTE',sx.outputs[0]),3.0)),.3); c=g.mix(bd,g.mix(r,(.15,.135,.12),(.24,.215,.19)),(.24,.12,.08)); g.set('Base Color',g.mix(jo,c,(.20,.18,.16))); g.set('Roughness',.14); g.set('Specular IOR Level',.6); poly_flat('yuka',[(-6,-40),(6,-40),(6,170),(-6,170)],0,finish(g))
B=MB(); wh=mat('akw',(.72,.71,.69),.45); R0=5.6; ZB=9.2; gl=mat('akg',(.20,.26,.34),.2,emit=(.40,.20,.62),es=.07); wl=led('akl',(1,.90,.74),4.2); cl=led('akl2',(.62,.20,1),3.0)
n=18; P=lambda i,y,o=0:(-(R0+o)*math.cos(math.pi*i/n),y,ZB+(R0+o)*.80*math.sin(math.pi*i/n))
B.add([P(i,y,.15) for y in(-40,170) for i in range(n+1)],[(i,i+1,n+2+i,n+1+i) for i in range(n)],gl)
for k in range(44):
    y=-30+k*4.6; B.pipe([P(i,y) for i in range(n+1)],.13,wh,6); B.pipe([P(i,y-.16,-.10) for i in range(n+1)],.045,wl if k%2==0 else cl,5)
    [B.beam((u*R0,y,ZB-3.4),(u*R0,y,ZB),.3,.3,wh) for u in(-1,1)]
for i in(3,6,9,12,15): B.pipe([P(i,-40),P(i,170)],.05,wh,5)
for u in(-1,1): B.box((u*(R0-.1),65,ZB-.1),(.25,210,.5),wh); B.box((u*(R0-.28),65,ZB-.42),(.10,210,.08),wl)
for k in range(13): # 中央に下がる丸い照明
    y=2+k*9.2; B.pipe([(math.cos(a*.349)*1.15,y+math.sin(a*.349)*1.15,10.6) for a in range(19)],.06,wl,6); [B.pole((math.cos(a)*1.15,y+math.sin(a)*1.15,10.6),(0,y,13.2),.012,BK,None,4) for a in(0,2.1,4.2)]; area((0,y,10.3),(0,y,0),4,150,(1,.80,.56))
B.done('arcade'); F=[facade('n1',lit=.75,power=1.5,shop=.3,cell=(2.6,3.0)),facade('n2',lit=.7,power=1.5,cell=(3.2,3.2),glassy=.7,shop=.3,pal=[(.50,.47,.43),(.36,.34,.32),(.24,.24,.25)])]; cityrow(-30,160,7.1,7,(14,18,22),F=F,signs=False,dep=12)
NM=['もみじ菓子','靴と鞄','時計','文具','珈琲','書店','眼鏡','雑貨','洋服','薬局','パン','楽器','花','帽子','食器','和菓子']; k=0
def mise(u,y,w,nm,sd):
    R=random.Random(sd); a=-math.pi/2 if u>0 else math.pi/2; B=MB(place(u*5.95,y+w if u>0 else y,0,a)); c=R.choice([(.46,.03,.03),(.03,.14,.10),(.03,.06,.24),(.62,.58,.50),(.30,.13,.04),(.04,.04,.045),(.42,.10,.20)]); bd=mat(f'hb{c}',c,.4,emit=c,es=.45); g1=mat('hg1',(.34,.25,.16),.8,emit=(1,.66,.34),es=.34); g2=mat('hg2',(.24,.15,.09),.8,emit=(1,.50,.22),es=.30); g3=mat('hg3',(.20,.24,.28),.8,emit=(.62,.78,1),es=.26); gT=led('hgT',(1,.84,.60),5); G_=R.choice([g1,g1,g2,g3]); md=mat('hm',(.45,.45,.46),.3,.8); wd=woodmat('kwd',(.10,.05,.025),(.28,.16,.08),.6)
    B.box((w/2,.5,1.7),(w,.06,3.4),G_); B.box((w/2,.3,3.35),(w,.7,.1),wd); [B.box((w*(.1+.2*i),.0,3.28),(.5,.14,.05),gT) for i in range(5)]; B.box((w*.75,.44,2.75),(w*.40,.05,.62),bd)
    for z in(.5,1.05,1.6,2.15): 
        if R.random()<.95: B.box((w*.24,.3,z),(w*.42,.35,.04),wd); [B.box((w*.05+i*.24,.28,z+.13),(R.uniform(.10,.20),.16,R.uniform(.20,.42)),mat(f'sina{j}',q,.5,emit=q,es=.15)) for i in range(int(w*.40/.24)) for j,q in[R.choice(list(enumerate([(.7,.1,.06),(.1,.25,.55),(.8,.62,.2),(.75,.72,.66),(.1,.35,.2),(.5,.2,.45)])))]]
    for i in range(3): x=w*(.56+.15*i); B.pole((x,.25,.0),(x,.25,.9),.03,md,None,6); B.box((x,.25,1.25),(.36,.2,.62),mat(f'fk{(i+sd)%4}',[(.6,.1,.08),(.08,.16,.36),(.72,.66,.54),(.12,.28,.18)][(i+sd)%4],.85)); B.pole((x,.25,1.6),(x,.25,1.84),.09,mat('hadaM',(.7,.6,.5),.6),None,10)
    for x in(.05,w*.5,w-.05): B.box((x,-.02,1.7),(.10,.14,3.4),md)
    B.box((w/2,-.10,3.95),(w*.98,.24,.95),bd); [B.box((w/2,-.24,3.95+q*.47),(w*.98,.04,.04),md) for q in(-1,1)]
    if R.random()<.7: x=w*R.uniform(.55,.85); B.box((x,-.75,.55),(.5,.40,1.05),mat('kbw',(.85,.80,.68),.5,emit=(1,.86,.6),es=.8)); [B.box((x,-.96,.28+q*.14),(.34,.01,.035),BK) for q in range(5)]
    if R.random()<.55: B.box((w*.88,-.75,5.5),(.10,1.1,2.1),bd); B.box((w*.88,-.75,5.5),(.14,.95,1.9),mat('sdw',(.82,.80,.74),.5,emit=(1,.9,.74),es=1.2))
    B.done('mise'); lt=sum(c)>1; text(nm,min(.60,w*.72/len(nm)),(u*(5.95-.24),y+w/2,3.95),mat('hkd',(.05,.04,.04),.5) if lt else led('hkt',(1,.96,.88),5),(math.pi/2,0,a),.015,font=SERIF if sd%2 else FONT); area((u*4.9,y+w/2,3.0),(u*3,y+w/2,0),2.2,40,(1,.72,.42))
for u in(-1,1):
    y=-9
    while y<92: w=random.Random(k).uniform(4.6,6.6); mise(u,y,w,NM[(k*5+2)%len(NM)],k); y+=w+.08; k+=1
# 頭上の飾り旗（無地の彩り）
B=MB(); cs=[mat(f'hk{i}',c,.8,emit=c,es=.35) for i,c in enumerate(((.55,.04,.05),(.72,.66,.56),(.03,.20,.30)))]
for i in range(20): y=6+i*4.6; [B.box((u*3.6,y,7.1),(.72,.02,1.5),cs[(i+(u>0))%3]) for u in(-1,1)]; [B.box((u*3.6,y,7.9),(.95,.03,.03),BK) for u in(-1,1)]
B.done('hata')
people([('Female_Adult_14',(1.1,6.2,0),-1.57,5),('Female_Adult_12',(1.75,6.5,0),-1.57,20),('Male_Adult_17',(-1.7,9.5,0),1.57,14),('Male_Adult_02',(-2.4,10.0,0),1.57,3),('Business_Female_01',(2.9,11,0),-1.57,18),('Male_Adult_05',(.6,15,0),1.57,12),('Female_Adult_15',(-3.3,16,0),-1.57,24),('Business_Male_03',(-.6,20,0),-1.57,9),('Female_Adult_05',(2.2,24,0),1.57,2),('Business_Male_01',(-1.9,29,0),-1.57,20),('Male_Adult_17',(1.3,34,0),1.57,6),('Female_Adult_12',(-.2,40,0),-1.57,10)])
H=human.Human('Male_Adult_10',hero=True); H.root.location=(-.4,.6,0); H.root.rotation_euler.z=math.pi/2; H.up(); H.pose_from('m_walk_neutral',9); WALK=dict(H=H,x=lambda y:-.28,z=lambda y:0,y0=.6)
cam=(.4,-4.8,1.5); camera(cam,(0,15,5.0),20); area((1.1,-2.9,3.1),(-.4,.6,1.2),1.2,36,(1,.90,.78))
save('h_hondori',A1,A2)
