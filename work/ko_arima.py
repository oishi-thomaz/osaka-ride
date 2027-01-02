from ko import *
s=reset(); sky_k(.8); haze(420,(.085,.05,.055)); palN(); soko()
# 有馬温泉：赤い橋、谷川、木造の湯宿と湯けむり、うっすら雪
R=random.Random(5); SNm=mat('yukiA',(.62,.66,.76),.85); RD=mat('hasiA',(.52,.035,.018),.38,coat=.3); IG=mat('isiA',(.20,.19,.17),.85); B=MB()
poly_flat('kawa',[(-3.6,-30),(3.6,-30),(3.6,70),(-3.6,70)],-2.35,water('kawaA',1.5,.14,(.012,.022,.026),.08))
for u in(-1,1):
    for i in range(50):
        for j in range(4): B.box((u*(4.0+.05*j+R.uniform(-.05,.05)),-28+i*2+R.uniform(-.1,.1),-2.1+j*.62),(1.0,1.9,.58),IG,R.uniform(-.04,.04))
    poly_flat('kisi',[(u*4.3,-40),(u*40,-40),(u*40,90),(u*4.3,90)][::u],.12,ptex('pvA','stone_pavers',1.8,wet=1,puddle=.34,tint=(.70,.66,.62)))
    for i in range(40): y=-26+i*2.3; B.box((u*4.45,y,.62),(.12,.12,1.0),RD); [B.box((u*4.45,y+1.15,z),(.07,2.3,.07),RD) for z in(.62,1.05)]
    for i in range(34): y=-24+i*2.9+R.uniform(-.4,.4); B.grid(lambda a,b,y=y,l=R.uniform(.9,1.9):V((u*(4.05+.35*(b/2)),y+l*(a/4-.5)*2,.20+.10*math.sin(math.pi*a/4))),4,2,SNm,u<0)
# 落差工（小さな滝）と川の石
for y,h in((4,.0),(11,.28),(18,.56),(26,.84)): 
    if h: poly_flat('kawa2',[(-3.6,y),(3.6,y),(3.6,y+60),(-3.6,y+60)],-2.35+h,water('kawaA',1.5,.14,(.012,.022,.026),.08)); B.grid(lambda i,j,y=y,h=h:V((-3.6+7.2*i/24,y-.10*math.sin(j/4*1.57)-.03*math.sin(i*2.1),-2.35+h-(.30*j/4))),24,4,mat('takiA',(.50,.56,.62),.25,emit=(1,.82,.6),es=.16),True)
B.done('kawagisi'); 
import bmesh
from mathutils import noise as _nz
g=G('iwaA'); tc=g.n('ShaderNodeTexCoord'); no=g.n('ShaderNodeTexNoise'); no.inputs['Scale'].default_value=7.; no.inputs['Detail'].default_value=9; g.t.links.new(tc.outputs['Object'],no.inputs['Vector']); geo=g.n('ShaderNodeNewGeometry'); sp=g.n('ShaderNodeSeparateXYZ'); g.t.links.new(geo.outputs['Normal'],sp.inputs[0]); k=g.m2('GREATER_THAN',g.m2('ADD',sp.outputs[2],g.m2('MULTIPLY',g.m2('SUBTRACT',no.outputs[0],.5),.55)),.80); g.set('Base Color',g.mix(k,g.mix(no.outputs[0],(.045,.040,.034),(.20,.18,.15)),(.60,.64,.74))); g.set('Roughness',g.m2('ADD',.28,g.m2('MULTIPLY',k,.5))); bp=g.n('ShaderNodeBump'); bp.inputs['Distance'].default_value=.06; g.t.links.new(no.outputs[0],bp.inputs['Height']); g.t.links.new(bp.outputs[0],g.b.inputs['Normal']); IWA=finish(g)
for i in range(64):
    x,y,r=R.choice([-1,1])*R.uniform(.5,3.5)**1.0,R.uniform(-3,40),R.uniform(.22,.72); bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=4,radius=1.); o_=V((i*7.3,i*3.1,i*1.7)); sx,sy,sz=R.uniform(.9,1.5),R.uniform(.8,1.2),R.uniform(.55,.85)
    for v in bm.verts: d=1+.34*_nz.noise(v.co*1.1+o_)+.13*_nz.noise(v.co*3.1+o_)+.05*_nz.noise(v.co*8+o_); v.co=V((v.co.x*d*sx*r,v.co.y*d*sy*r,v.co.z*d*sz*r))
    me=bpy.data.meshes.new('iwa'); bm.to_mesh(me); bm.free(); me.materials.append(IWA); me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); o=bpy.data.objects.new('iwa',me); o.location=(x,y,-2.28+.28*sum(y>q for q in(11,18,26))); o.rotation_euler.z=R.uniform(0,6); bpy.context.scene.collection.objects.link(o)

# ねね橋ふうの赤い太鼓橋
B=MB(place(0,15.5,0)); f=lambda x:.35+1.25*(1-(x/5.4)**2); n=20; xs=[-5.4+10.8*i/n for i in range(n+1)]
for a,b in zip(xs,xs[1:]):
    B.beam((a,0,f(a)),(b,0,f(b)),3.2,.16,mat('itaA',(.16,.08,.05),.6)); B.beam((a,-.2,f(a)+.10),(b,-.2,f(b)+.10),1.8,.05,SNm) if False else None
    for v in(-1.6,1.6): B.beam((a,v,f(a)-.18),(b,v,f(b)-.18),.24,.42,RD); [B.beam((a,v,f(a)+z),(b,v,f(b)+z),.09,.10,RD) for z in(.45,.72)]; B.beam((a,v,f(a)+1.05),(b,v,f(b)+1.05),.14,.12,RD); B.beam((a,v,f(a)+1.13),(b,v,f(b)+1.13),.12,.05,SNm)
    B.box(((a+b)/2,-1.74,f((a+b)/2)-.40),(.5,.05,.05),led('hsA',(1,.62,.26),6))
for x in xs[::4]:
    for v in(-1.6,1.6): B.box((x,v,f(x)+.55),(.17,.17,1.25),RD); B.pole((x,v,f(x)+1.17),(x,v,f(x)+1.40),.10,GD,.02,10)
B.done('hasiA')
# 木造三階の湯宿
def yado(x,y,w,rz,fl,nm,sd):
    R=random.Random(sd); B=MB(place(x,y,.12,rz)); dk=woodmat('kwA',(.030,.016,.009),(.105,.052,.026),.55); wl=mat('kabeA',(.44,.37,.26),.85); g1=led('ydg',(1,.60,.24),1.9); g2=led('ydg2',(1,.70,.36),1.5); d=8; H=3.05
    for f_ in range(fl):
        z=f_*H; o=-.0 if f_ else -.25; B.box((w/2,d/2+.3,z+H/2),(w,d,H),wl if f_ else dk); k=max(3,int(w/1.15)); B.box((w/2,.12,z+1.45),(w*.94,.10,1.9),g1 if (f_+sd)%2 else g2)
        for i in range(k+1): B.box((w*.03+w*.94*i/k,.0,z+H/2),(.13,.16,H),dk)
        [B.box((w*.03+w*.94*(i+.5)/(k*5),.04,z+1.45),(.022,.05,1.9),dk) for i in range(k*5)]; [B.box((w/2,.03,z+q),(w*.94,.05,.035),dk) for q in(.9,1.4,1.9)]; B.box((w/2,.0,z+2.55),(w,.18,.22),dk); B.box((w/2,.0,z+.38),(w,.18,.5),dk)
        if f_: # 縁側の手すり
            B.box((w/2,-.55,z+.02),(w,1.1,.12),dk); B.box((w/2,-1.05,z+.92),(w,.08,.09),dk); [B.box((w*(i+.5)/(k*4),-1.05,z+.5),(.035,.04,.8),dk) for i in range(k*4)]
        ez=z+H-.18; e0=1.45 if f_ else 1.75; B.grid(lambda i,j:V((-.5+(w+1)*i/8,-e0+(e0+.3)*j/3,ez+.52*j/3)),8,3,TL); B.grid(lambda i,j:V((-.5+(w+1)*i/8,-e0+(e0+.3)*j/3,ez-.07+.52*j/3)),8,1,dk,True); [B.beam((-.5+i*.3,-e0-.02,ez+.06),(-.5+i*.3,.3,ez+.58),.10,.07,TLR) for i in range(int((w+1)/.3)+1)]; B.grid(lambda i,j:V((-.5+(w+1)*i/14,-e0+.12+(e0-.1)*j/3,ez+.13+.50*j/3+.03*math.sin(i*1.7+j))),14,3,SNm)
    for x_,s_ in((0,-1),(w,1)): # 妻側の柱と窓
        for f_ in range(fl):
            z=f_*H; [B.box((x_+s_*.04,.35+j*1.55,z+H/2),(.14,.15,H),dk) for j in range(6)]; [B.box((x_+s_*.04,d/2+.3,z+q),(.13,d,.15),dk) for q in(.30,H-.12)]; [(B.box((x_+s_*.03,yy,z+1.55),(.10,1.15,1.35),g1 if (f_+sd+j)%2 else g2),[B.box((x_+s_*.10,yy-.5+m*.2,z+1.55),(.05,.03,1.35),dk) for m in range(6)],B.box((x_+s_*.10,yy,z+1.55),(.06,1.2,.05),dk),B.box((x_+s_*.25,yy,z+2.38),(.62,1.5,.07),dk)) for j,yy in((0,1.9),(1,5.0))]
    z=fl*H; [B.add([(-.7,-1.2,z-.1),(w+.7,-1.2,z-.1),(w+.7,d/2+.3,z+2.6),(-.7,d/2+.3,z+2.6)],[(0,1,2,3)],SNm)]; B.add([(-.7,d+1.6,z-.1),(w+.7,d+1.6,z-.1),(w+.7,d/2+.3,z+2.6),(-.7,d/2+.3,z+2.6)],[(3,2,1,0)],TL); [B.add([(x_,-.1,z-.1),(x_,d+.7,z-.1),(x_,d/2+.3,z+2.4)],[(0,1,2) if x_>0 else (2,1,0)],wl) for x_ in(0,w)]
    B.box((w*.5,-.55,2.35),(w*.34,.04,.62),mat('noA',[(.05,.09,.22),(.36,.03,.02),(.10,.05,.03)][sd%3],.85,emit=[(.05,.09,.22),(.36,.03,.02),(.10,.05,.03)][sd%3],es=.5)); B.done('yado'); M_=place(x,y,.12,rz); text(nm,.42,M_@V((w*.5,-.585,2.36)),led('nA',(1,.94,.84),3),(math.pi/2,0,rz),.004,font=SERIF); [lantern(tuple(M_@V((w*q,-1.25,2.2))),1.15,'湯',red=False,e=3.2,light=26) for q in(.16,.84)]; area(tuple(M_@V((w/2,-1.0,2.6))),tuple(M_@V((w/2,-2.6,0))),3,240,(1,.62,.30))
NM=['湯本の宿','金泉の湯','銀泉の湯','谷川の宿','炭酸せんべい','有馬の里','湯けむり亭','坂の宿']
for k,(y,w,fl) in enumerate(((-6,8.4,3),(3.2,9,2),(13,8.6,3),(22.6,9.4,4),(33,9,3))): yado(8.3,y+w,w,-math.pi/2,fl,NM[k],k)
for k,(y,w,fl) in enumerate(((-8,8.6,3),(1.4,8.2,3),(20,9,3),(30,10,4))): yado(-8.3,y,w,math.pi/2,fl,NM[k+4],k+5)
yado(-6,46,12,0,4,'有馬',11)
# 山と裸木、灯り、湯けむり
mountain([(x,150+10*math.sin(x*.04),44+18*math.sin(x*.025+1)+5*math.sin(x*.09)) for x in range(-160,161,12)],forest('mtA',(.016,.020,.018),(.10,.11,.13),.16,6),back=60)
lighttree([(5.6,1.6,.12,.62),(-5.7,10.6,.12,.66),(5.7,19.5,.12,.68),(-5.6,27,.12,.7)],7.5,1900,r=.019); andon([(u*5.0,y,.12) for u in(-1,1) for y in[-3+i*2.9 for i in range(15)]],.44,.22,4.6,13)
for y,p in((3,900),(9,1100),(22,1100),(30,1000)): spot((-2.8 if y%2 else 2.8,y-2,-1.9),(0,y+3,-1.6),p*1.5,(1,.66,.32),1.6)
for u in(-1,1): spot((u*3.2,9.5,-1.6),(u*2.2,15.5,1.2),2400,(1,.46,.24),1.3)
g=G('yugeA'); tc=g.n('ShaderNodeTexCoord'); mp=g.n('ShaderNodeMapping'); mp.name='yuge'; g.t.links.new(tc.outputs['Object'],mp.inputs[0]); no=g.n('ShaderNodeTexNoise'); no.inputs['Scale'].default_value=.62; no.inputs['Detail'].default_value=6; no.inputs['Roughness'].default_value=.6; g.t.links.new(mp.outputs[0],no.inputs['Vector']); uv=g.n('ShaderNodeSeparateXYZ'); g.t.links.new(tc.outputs['Generated'],uv.inputs[0]); ed_=lambda q:g.m2('MULTIPLY',4,g.m2('MULTIPLY',q,g.m2('SUBTRACT',1,q))); fa=g.m2('MULTIPLY',ed_(uv.outputs[0]),g.m2('MULTIPLY',ed_(uv.outputs[2]),g.m2('SUBTRACT',1.1,uv.outputs[2]))); g.set('Base Color',(.9,.86,.80,1)); g.set('Roughness',1); g.set('Emission Color',(1,.72,.46,1)); g.set('Emission Strength',.16); g.put(g.b.inputs['Alpha'],g.m2('MULTIPLY',fa,g.m2('MAXIMUM',0.,g.m2('MULTIPLY',g.m2('SUBTRACT',no.outputs[0],.44),1.9)))); YU=finish(g); YUGE=mp
for x,y,w,h,z in((-1.5,6,6,5,-2.3),(1.8,11,7,6,-2.2),(-1,19.5,8,7,-2),(1,27,9,9,-1.8),(5.8,9,4,6,.2),(-5.9,17,4,6,.2),(0,38,12,12,0)): meshobj('yuge',[(x-w/2,y,z),(x+w/2,y,z),(x+w/2,y+.01,z+h),(x-w/2,y+.01,z+h)],[(0,1,2,3)],YU)
people([('Female_Adult_12',(-.6,15.1,f(-.6)),-1.57,9),('Male_Adult_17',(.15,15.3,f(.15)),-1.57,5),('Business_Male_01',(5.3,5.5,.12),1.57,14),('Female_Adult_14',(-5.3,4.2,.12),1.57,18)],'m_idle_neutral_01','f_idle_neutral_01')
R=random.Random(7); B=MB(); [(lambda r,x:B.pole((x,y,.40),(x,y,.40+r*.34),r,SNm,r*.45,11))(R.uniform(.22,.46),u*(4.0+R.uniform(-.2,.15))) for u in(-1,1) for y in[-24+i*1.1 for i in range(70)]]; B.done('yukidamari')
for y in range(-2,34,6): area((0,y,7),(0,y,-1),6,170,(1,.66,.40))
cam=(.7,-6.2,2.3); camera(cam,(-.1,17,3.4),22)
save('ko_arima',A1,A2)
