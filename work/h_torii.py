from hi import *
import numpy as np
s=reset(); world(top=(.014,.045,.170),hor=(.62,.22,.085),low=(.14,.07,.07)); haze(6800,(.28,.115,.072),1.7); palN()
import hi as _h; _g=vars(_h); _D=np.load(ROOT+'/osm/hi_miya.npz'); _g['_A']=_D['a'].astype(np.float32); _g['_X0']=int(_D['x0'])*256; _g['_Y0']=int(_D['y0'])*256; _g['_Z']=int(_D['z'])
T=Terra(34.29732,132.31813,133); land(T,5200,30,cy=3000,zoff=-1.6,sea=False,mats=forest('yamaM',(.012,.022,.011),(.050,.062,.028),.028,16))
poly_flat('umi',[(-9000,-4000),(9000,-4000),(9000,9000),(-9000,9000)],-1.2,water('umiM',.42,.11,(.006,.018,.026),.05))
SU=mat('syu',(.60,.070,.016),.46,coat=.25); SD_=hmat('syu2',(.50,.075,.022),.7); HK=mat('hiwada',(.060,.040,.028),.9); R=random.Random(4)
# 大鳥居：楠の丸太の主柱と、前後に4本の袖柱（高さ16.6m・棟24m）
B=MB(); H_=12.6; W=10.9
for u in(-1,1):
    P=[(u*(W/2+.55*(1-z/H_)+.10*math.sin(z*.9+u)),.08*math.cos(z*.7),z) for z in [-2+i*.9 for i in range(18)]]; [B.pole(P[i],P[i+1],1.06-.022*i+.10*math.sin(i*1.9+u),SU,1.06-.022*(i+1)+.10*math.sin((i+1)*1.9+u),22) for i in range(17)]; B.pole((u*(W/2+.6),0,-2),(u*(W/2+.55),0,.9),1.26,mat('kokeM',(.055,.060,.030),.95),1.16,20)
    for v in(-1,1):
        x,y=u*(W/2+.45),v*4.6; B.pole((x,y,-2),(x,y*.985,7.4),.50,SU,.46,16); B.pole((x,y,-2),(x,y,.8),.60,mat('kokeM',(.055,.060,.030),.95),.56,16); [B.beam((x,y*1.12,z),(x,0,z),.34,.62,SU) for z in(2.6,5.9)]; B.box((x,y*.985,7.55),(1.7,1.5,.22),SU) # 袖柱の小屋根
        for q in(-1,1): B.add([(x-1.1,y*.985-1.05,7.72),(x+1.1,y*.985-1.05,7.72),(x+1.1,y*.985+1.05,7.72),(x-1.1,y*.985+1.05,7.72),(x-.0,y*.985-1.05,8.5),(x,y*.985+1.05,8.5)],[(0,1,4),(1,2,5,4),(2,3,5),(3,0,4,5)],HK) if q==1 else None
B.box((0,0,9.5),(W+5.2,.72,1.15),SU); [B.box((u*(W/2+1.5),0,9.5),(.34,1.0,1.5),SU) for u in(-1,1)]; n=24; hw=12.1; f=lambda x:H_+.25+abs(x/hw)**2.3*1.35
for i in range(n):
    x0,x1=-hw+2*hw*i/n,-hw+2*hw*(i+1)/n; k0,k1=.94,.97; B.beam((x0*.93,0,f(x0)),(x1*.93,0,f(x1)),1.35,1.05,SU); B.beam((x0*.97,0,f(x0)+1.0),(x1*.97,0,f(x1)+1.0),1.75,.95,SU)
    for v in(-1,1): B.add([(x0,v*1.55,f(x0)+1.45),(x1,v*1.55,f(x1)+1.45),(x1,0,f(x1)+2.75),(x0,0,f(x0)+2.75)],[(0,1,2,3) if v<0 else (3,2,1,0)],HK); B.add([(x0,v*1.55,f(x0)+1.45),(x1,v*1.55,f(x1)+1.45),(x1,0,f(x1)+1.5),(x0,0,f(x0)+1.5)],[(3,2,1,0) if v<0 else (0,1,2,3)],SU)
    B.beam((x0,0,f(x0)+2.85),(x1,0,f(x1)+2.85),.62,.34,HK)
for u in(-1,1): B.add([(u*hw,-1.55,f(hw)+1.45),(u*hw,1.55,f(hw)+1.45),(u*hw,0,f(hw)+2.75)],[(0,1,2) if u>0 else (2,1,0)],SU)
B.box((0,-.42,11.1),(1.5,.24,2.3),mat('gakuM',(.05,.035,.02),.4)); B.box((0,-.56,11.1),(1.1,.06,1.85),GD); B.done('otorii')
# 厳島の社殿：海の上に低く長く続く回廊（おおよその形）
B=MB(place(0,212,0,0)); dk=mat('yukaM',(.20,.10,.05),.7)
def kairo(x0,y0,x1,y1,w=4.2,h=3.4):
    a,b=V((x0,y0,0)),V((x1,y1,0)); L=(b-a).length; d=(b-a)/L; nn=V((-d.y,d.x,0)); k=int(L/2.5); B.beam(a+V((0,0,.25)),b+V((0,0,.25)),w,.3,dk)
    for i in range(k+1):
        p=a+d*L*i/k; [B.box(tuple(p+nn*s_*w*.44+V((0,0,1.1))),(.30,.30,h+2.2),SU) for s_ in(-1,1)]
    for s_ in(-1,1): B.beam(a+nn*s_*w*.44+V((0,0,h-.3)),b+nn*s_*w*.44+V((0,0,h-.3)),.22,.36,SU); B.add([tuple(a+nn*s_*(w*.5+1.0)+V((0,0,h-.15))),tuple(b+nn*s_*(w*.5+1.0)+V((0,0,h-.15))),tuple(b+V((0,0,h+1.55))),tuple(a+V((0,0,h+1.55)))],[(0,1,2,3) if s_<0 else (3,2,1,0)],HK); B.beam(a+nn*s_*w*.46+V((0,0,.95)),b+nn*s_*w*.46+V((0,0,.95)),.10,.12,SU)
    return [tuple(V((0,212,0))+a+d*L*(i+.5)/k+V((0,0,h-1.0))) for i in range(k)]
LN=[]
for q in((-74,10,-26,10),(-26,10,-26,-4),(-26,-4,26,-4),(26,-4,26,14),(26,14,78,14),(-74,10,-74,34),(78,14,78,40)): LN+=kairo(*q)
B.box((0,-14,.2),(15,20,.35),dk) # 高舞台と平舞台
for x,y,a_,d_,h in((0,8,15,9,6.2),(0,26,17,11,8.2),(-44,22,10,7,5.6),(48,26,11,8,5.8)):
    M_=place(x,212+y,0); C=MB(M_); [C.box((u*(a_*.82),v*(d_*.72),h/2-.5),(.5,.5,h+1),SU) for u in(-1,-.5,0,.5,1) for v in(-1,1)]; C.box((0,d_*.70,h/2),(a_*1.6,.2,h-1),WP); C.box((0,-d_*.60,h/2),(a_*1.5,.1,h-1.4),led('simi',(1,.55,.22),1.0)); irimoya(C,a_+2,d_+2,h,a_*.62,d_*.5,h+2.6,h+5.2,bark=True,raft=None,wood=SU); C.done('syaden')
B.done('kairo'); lamps(LN,led('turi',(1,.60,.24),9),.55,False); [area((x,212-3,2.6),(x,212-12,0),12,2600,(1,.55,.25)) for x in(-62,-44,-26,-9,9,26,44,62)]
# 五重塔と町家、山すそ
px,py=T.xy(34.29683,132.32065); pz=max(4,T.alt(px,py))-1.6; print('pagoda',px,py,pz); pagoda((px*.80,py+18,pz),.2,w=5.2,e=5.0,fin=9.,m=SU); [spot((px*.80+u*13,py+4,pz+1),(px*.80,py+18,pz+15),9000,(1,.66,.32),1.1) for u in(-1,1)]
bl=[]; PT=[]
for i in range(900):
    x,y=R.uniform(-330,330),R.uniform(250,560); z=T.alt(x,y)
    if z>1.5 and z<26 and R.random()<.55: bl.append((x,y,R.uniform(8,14),R.uniform(7,11),R.uniform(-.3,.3),z-1.6,R.choice([5,6,7]),i*37+3)); PT.append((x+R.uniform(-6,6),y-7,z+R.uniform(2,5),R.choice([0,4,4])))
houses(bl,[facade('tfM',lit=.6,power=1.5,shop=.5,warm=(1,.52,.20),coolf=0,cell=(2.8,3.0),pal=[(.34,.27,.20),(.46,.40,.33),(.22,.16,.12)])],hmat('trfM',(.06,.058,.062))); bulbs('machiM',PT,bmats(1.5),.55); [leafy('mori',(R.uniform(-340,340),R.uniform(246,620),-1),R.uniform(5,8),R.uniform(9,14),700,(.016,.032,.013),i,.8,trunk=False) for i in range(170)]; B=MB(); B.box((0,252,-.2),(900,3,3.4),ST); B.done(); andon([(x,249,1.6) for x in range(-200,201,8)],.9,.5,4.,0)
# 鳥居の灯り、屋形船、海に浮かぶ灯り
for u in(-1,1): spot((u*13,-22,1),(u*3.5,0,8.5),7000,(1,.60,.34),1.15); spot((u*4,-26,.6),(0,0,13),5200,(1,.66,.40),1.1); spot((u*10,16,1),(u*4,0,9),3600,(1,.52,.28),1.2)
SHIP=empty('fune',(-15.5,26,-1.0)); SHIP.rotation_euler.z=.12; B=MB(); hb=mat('fuM',(.16,.08,.04),.5,coat=.4); B.box((0,0,.5),(12,2.8,1.0),hb); B.add([(6,-1.4,0),(6,1.4,0),(6,1.4,1),(6,-1.4,1),(8.6,0,1.5)],[(0,1,4),(1,2,4),(2,3,4),(3,0,4)],hb); B.box((-.3,0,2.9),(9.6,3.0,.16),hb); B.box((-.3,0,3.05),(8.8,2.4,.16),hb); [B.box((-4.9+i*1.55,v*1.25,1.9),(.09,.09,2.0),hb) for i in range(7) for v in(-1,1)]; B.box((-.3,0,1.2),(9,2.3,.1),led('fuk',(1,.60,.26),1.8)); B.done('fune',parent=SHIP); o=lamps([(-4.8+i*.95,v*1.48,2.45) for i in range(11) for v in(-1,1)],led('fuch',(1,.20,.04),2.6),.24,False)
for o in[o for o in bpy.data.objects if o.name.startswith(('lamps','chochin','tyo')) and o.parent is None and False]: o.parent=SHIP
q=point((0,0,2.3),260,(1,.60,.30),.4); q.parent=SHIP
cam=(9.5,-37.5,3.0); camera(cam,(-1.2,10,8.6),27); lib.CAMS[-1]['o'].data.clip_end=60000
save('h_torii',A1,A2)
