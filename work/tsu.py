# 通天閣
stl=mat('ts',(.62,.66,.70),.35,.4); pn=mat('tp',(.66,.68,.70),.45,.1); gl=mat('tg',(.05,.07,.09),.08,emit=(1,.80,.5),es=1.0); gl.cycles.emission_sampling='NONE'
CY=led('tc',(.05,.42,1),13); PKK=led('tk',(1,.05,.30),12); GD=led('ty',(1,.52,.08),12); WH=led('tw',(1,.93,.82),11)
def sqp(z,half,k): return V((half*(1 if k in(0,3) else -1),half*(1 if k<2 else -1),z))
prof=[(0,12.5),(8,10.2),(16,8.1),(24,6.5),(32,5.5),(40,5.0),(52,4.6),(64,4.4),(76,4.4),(82,4.6)]
for k in range(4): tube('leg',[tuple(sqp(z,h,k)) for z,h in prof],.62,stl,None,True); tube('lg2',[tuple(sqp(z,h+.75,k)) for z,h in prof[2:]],.17,CY if k%2 else PKK,None,True)
import bisect
def half(z): 
    i=min(len(prof)-2,max(0,bisect.bisect([q[0] for q in prof],z)-1)); a,b=prof[i],prof[i+1]; return a[1]+(b[1]-a[1])*(z-a[0])/(b[0]-a[0])
z=24.
while z<80:
    z2=z+4.
    for k in range(4):
        A,B_,C,D=sqp(z,half(z),k),sqp(z,half(z),(k+1)%4),sqp(z2,half(z2),k),sqp(z2,half(z2),(k+1)%4)
        for a,b,r in((A,D,.15),(B_,C,.15),(A,B_,.2)): tube('x',[tuple(a),tuple(b)],r,stl,None,False,res=2)
    z=z2
for k in range(4): # 足元の大アーチ
    a=sqp(6,half(6),k); b=sqp(6,half(6),(k+1)%4); tube('ar',[tuple(a.lerp(b,i/16)+V((0,0,13*math.sin(math.pi*i/16)))) for i in range(17)],.38,stl); tube('arl',[tuple((a.lerp(b,i/16)+V((0,0,13*math.sin(math.pi*i/16)))) *1.0+(a+b).normalized()*.5*0) for i in range(17)],.42,GD if k%2 else GD)
buildings([({},[(-9.5,-9.5),(9.5,-9.5),(9.5,9.5),(-9.5,9.5)],3)],[facade('tb',lit=.9,cell=(2.4,3.6),pal=[(.5,.5,.5),(.5,.5,.5)],glassy=2,shop=1.6)],RF,hfun=lambda *a:7.5); box('tb2',(0,0,24),(14.6,14.6,3.4),gl,None,.2); box('tb3',(0,0,26),(15.6,15.6,.6),pn); box('tb4',(0,0,22),(15.6,15.6,.6),pn); box('sh',(0,0,53),(5.4,5.4,54),pn)
TB=bmats(1.)
for k in range(4): # 塔の四面：光のグラデーションと縦の文字
    a=k*math.pi/2; r=empty('pf',(0,0,0)); r.rotation_euler.z=a; gp=G(f'tsp{k}'); tc=gp.n('ShaderNodeTexCoord'); sp=gp.n('ShaderNodeSeparateXYZ'); gp.t.links.new(tc.outputs['Generated'],sp.inputs[0]); rp=gp.n('ShaderNodeValToRGB'); gp.t.links.new(sp.outputs[2],rp.inputs[0]); E=rp.color_ramp.elements; E[0].color=(.75,.02,.16,1); E[1].color=(.02,.12,.85,1); E.new(.5).color=(.30,.03,.75,1); gp.set('Emission Color',rp.outputs[0]); gp.set('Emission Strength',.95); gp.set('Base Color',(.02,.02,.03,1)); box('pa',(0,-4.95,53),(6.0,.35,42),finish(gp),r)
    text('通天閣',5.0,(0,-5.25,53),WH,depth=.2,vertical=True,parent=r)
    for x in(-3.15,3.15): box('pl',(x,-5.15,53),(.22,.22,42),CY if k%2 else GD,r)
TL_=[]
for k in range(4): TL_+=along([sqp(z,h+.9,k) for z,h in prof],.9,[0,4])
bulbs('tsb',TL_,TB,.16)
def octo(r0,z0,r1,z1,m): return cyl('oc',(0,0,z0),(0,0,z1),r0,m,None,8,r2=r1)
octo(4.8,80,9.0,85,stl); octo(9.2,85,9.6,88.5,gl); octo(9.9,88.5,9.9,89.2,pn); octo(9.4,89.2,9.0,92.6,gl); octo(9.6,92.6,9.6,93.4,pn); octo(7,93.4,6.2,97,gl); octo(6.8,97,6.8,97.7,pn); octo(4.2,97.7,3.2,101,WH); octo(3.6,101,2.4,102.5,pn); octo(1.0,102.5,.25,112,stl)
for z,r,m in((85.1,9.55,PKK),(88.9,10.15,CY),(93.0,9.9,GD),(97.4,7.05,CY),(83,7.6,GD),(81.4,6.3,GD)): 
    o=[(r*math.cos(math.pi/4*i),r*math.sin(math.pi/4*i),z) for i in range(8)]; tube('ol',o,.2,m,None,False,cyc=True)
bpy.ops.mesh.primitive_uv_sphere_add(radius=1.0,location=(0,0,112.4)); bpy.context.object.data.materials.append(WH)
for k in range(4): 
    a=k*math.pi/2+math.pi/4; q=V((math.cos(a),math.sin(a),0)); tube('out',[tuple(q*6.6+V((0,0,78))),tuple(q*15+V((0,0,75.5)))],.2,stl,None,False); tube('out',[tuple(q*6+V((0,0,68))),tuple(q*15+V((0,0,75.5)))],.2,stl,None,False)
for a in range(4): area((30*math.cos(a*1.57+.78),30*math.sin(a*1.57+.78),18),(0,0,60),5,16000,(.85,.9,1))
