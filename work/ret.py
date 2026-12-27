# 返却：枠の中に停めた自転車をスマホで撮って完了
from PIL import Image,ImageDraw,ImageFont,ImageFilter
fj=lambda z,i=0:ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc',z,index=i)
B=bike.build('rb'); B['root'].location=(.95,Y+.1,.13); B['root'].rotation_euler=(-.05,0,math.pi/2+.55); B['steer'].rotation_euler.z=.25
if not os.path.exists('out/shot.png'): # スマホに写る絵は、このシーンを実際に撮ったもの
    camera((.75,Y-2.3,1.5),(.95,Y+.1,.62),32); render('out/shot.png',24,60)
sh=Image.open('out/shot.png').convert('RGB').point(lambda v:min(255,int(v*1.55))).resize((390,693)).crop((0,60,390,560)); S=Image.new('RGB',(390,844),(246,248,248)); S.paste(sh,(0,96)); d=ImageDraw.Draw(S); tl=(24,184,166)
d.text((195,62),'返却の写真',font=fj(28),fill=(30,34,36),anchor='mm'); d.rounded_rectangle((14,110,376,582),18,outline=tl,width=7)
d.rounded_rectangle((22,614,368,822),26,fill=(255,255,255),outline=(222,228,228),width=2); d.ellipse((50,664,140,754),fill=tl); d.line((72,710,90,730,120,690),fill='white',width=11,joint='curve'); d.text((160,688),'返却完了',font=fj(46),fill=(24,28,30),anchor='lm'); d.text((160,738),'ありがとうございました',font=fj(17),fill=(110,118,120),anchor='lm')
S.save('tex/phone.png')
H=human.Human('Male_Adult_10',hero=True); hx,hy=.18,Y-2.25; H.root.location=(hx,hy,.135); H.root.rotation_euler.z=math.pi/2-.12; H.up(); H.pose_from('m_idle_neutral_01',8)
ph=V((hx+.25,hy+.36,1.52)); fw=H.ax((1,0,0)); rt=H.ax((0,-1,0)); 
H.lean('Head',9); H.lean('Neck',5)
w=ph+V((0,0,-.175))+fw*.085+rt*.0; H.ik('R UpperArm','R Forearm','R Hand',w,H.ax((.25,-.15,-1))); H.hand('R',V((0,0,1))+fw*.05-rt*.12,rt,curl=14,thumb=30)
P=empty('ph',ph-fw*.02); P.rotation_euler=(math.pi/2-.36,0,.12); box('pb',(0,0,-.006),(.082,.172,.009),mat('phb',(.015,.015,.017),.3,coat=.5),P,.004)
m=bpy.data.materials.new('phs'); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']; t=m.node_tree.nodes.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(os.path.abspath('tex/phone.png')); m.node_tree.links.new(t.outputs[0],b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value=.95; b.inputs['Base Color'].default_value=(0,0,0,1); b.inputs['Roughness'].default_value=.12
o=meshobj('scr',[(-.0385,-.0833,0),(.0385,-.0833,0),(.0385,.0833,0),(-.0385,.0833,0)],[(0,1,2,3)],m,P); u=o.data.uv_layers.new(name='UV'); u.data.foreach_set('uv',[0,0,1,0,1,1,0,1])
cam=ph+V((.07,-.50,.12)); c=camera(cam,(ph.x+.20,ph.y+1.2,1.0),27,dof=.8,f=13); area(tuple(cam+V((-1.6,.2,1.6))),(hx,hy,1.4),1.6,26,(.85,.9,1)); point((.75,Y-1.2,3.6),150,(1,.93,.82),.4)
save('i_return',A1,A2)
