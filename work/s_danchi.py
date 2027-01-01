from su import *
s=reset(); sky_h(.95); haze(520,(.105,.056,.085)); palN(); soko()
pv=ptex('pv','clean_asphalt',2.8,wet=1,puddle=.42,tint=(.72,.66,.66)); poly_flat('rd',[(-2.6,-40),(2.6,-40),(2.6,170),(-2.6,170)],0,pv); gr=forest('sibaf',(.012,.020,.008),(.050,.070,.024),4,.04); poly_flat('siba',[(-150,-40),(150,-40),(150,200),(-150,200)],-.03,gr); B=MB(); [B.box((u*2.7,65,.05),(.16,210,.18),ST) for u in(-1,1)]; B.done()
CW=hmat('danw',(.55,.51,.44),.8); CW2=hmat('danw2',(.44,.42,.38),.8); RL=mat('dant',(.38,.40,.42),.5,.3)
def danchi(x,y,rz,num,w=42,fl=5,seed=0):
    "5階建ての団地。ベランダ、物干し、階段室の灯り、妻面の棟番号"
    R=random.Random(seed); T0=place(x,y,0,rz); B=MB(T0); D=9.; H=fl*2.75+.8; g=[led('dg1',(1,.66,.34),2.6),led('dg2',(1,.80,.54),1.8),led('dg3',(.92,.95,1),1.5),led('dg4',(1,.50,.20),1.5)]; dk=mat('dk',(.02,.022,.03),.25); cl=[mat(f'fut{i}',c,.9) for i,c in enumerate(((.6,.6,.62),(.45,.12,.14),(.12,.2,.42),(.6,.5,.2)))]
    B.box((0,D/2,H/2),(w,D,H),CW); B.box((0,D/2,H+.15),(w+.5,D+.5,.3),CW2); n=int(w/6)
    for f in range(fl):
        z=.5+f*2.75; B.box((0,-.75,z),(w-.2,1.5,.16),CW2); B.box((0,-1.47,z+.55),(w-.2,.07,.95),CW2 if f%1 else CW)
        for i in range(n):
            cx=-w/2+(i+.5)*w/n; B.box((cx-w/n/2+.05,-.72,z+1.35),(.12,1.4,2.6),CW2); on=R.random()<.86; m=R.choice(g) if on else dk
            B.box((cx-.2,-.03,z+1.15),(3.3,.06,2.05),m); [B.box((cx-.2+q,-.07,z+1.15),(.07,.05,2.05),RL) for q in(-1.65,-.55,.55,1.65)]
            if on: [B.box((cx-.2+R.choice([-1.1,0,1.1]),-.075,z+1.15),(R.uniform(.4,1.0),.02,2.0),mat('cur',(.7,.6,.45),.9,emit=(1,.62,.32),es=.8)) for _ in range(2)]
            B.box((cx,-1.2,z+2.05),(3.8,.04,.04),RL)
            if R.random()<.4: [B.box((cx-1.3+j*.55,-1.2,z+1.7),(.42,.03,R.uniform(.5,.8)),R.choice(cl)) for j in range(R.randint(2,5))]
            if R.random()<.5: B.box((cx+1.9,-1.1,z+.45),(.8,.35,.6),mat('kuk',(.6,.6,.6),.5))
    B.box((w/2+.04,D/2,H/2),(.08,D,H),CW); B.box((-w/2-.04,D/2,H/2),(.08,D,H),CW); B.done('danchi')
    for u in(-1,1): p=T0@V((u*(w/2+.12),D/2,H-3.0)); text(num,2.6,p,led('dnum',(1,.84,.60),1.6),(math.pi/2,0,rz+u*math.pi/2),.03); q=T0@V((u*(w/2+4),D/2-1,.4)); spot(q,T0@V((u*w/2,D/2,H-3)),900,(1,.80,.56),1.3)
    [area(T0@V((-w/2+(i+.5)*w/n,-.8,2.95)),T0@V((-w/2+(i+.5)*w/n,-1.4,0)),2.4,26,(1,.76,.46)) for i in range(n)]
for i,(x,y,rz) in enumerate(((15,15,-.45),(-16,17,.45),(18,46,-.35),(-20,54,.35),(20,80,-.3),(-22,90,.3))): danchi(x,y,rz,f'C{12+i}',30,5,i)
B=MB(); [B.box((x,150,h/2),(22,16,h),CW) for x,h in((-40,38),(-10,40),(24,38),(55,40))]; B.done(); buildings([({'height':str(h)},[(x-11,141),(x+11,141),(x+11,158),(x-11,158)],int(x)*37+111) for x,h in((-40,40),(-8,42),(26,40),(58,42))],[facade('kosou',lit=.72,power=1.7,shop=.3,cell=(3.0,2.9),pal=[(.50,.47,.42),(.44,.42,.39)])],CW2)
L=[]; R=random.Random(7)
for i in range(15):
    for u in(-1,1): L.append((u*(4.0+R.uniform(-.2,.3)),-6+i*7+(3 if u>0 else 0)+R.uniform(-.6,.6),0,R.uniform(5.4,6.2)))
sakuras(L,17000,.058,4)
for i,(x,y,z,h) in enumerate(L[:22]): u=1 if x>0 else -1; spot((x-u*1.0,y-1.6,.2),(x-u*.8,y+.8,h*.8),560,(1,.76,.78),1.9); spot((x+u*1.4,y+1.4,.2),(x,y,h*.7),330,(1,.70,.52),1.9)
for i in range(9): u=-1 if i%2 else 1; lamp((u*2.95,2+i*9,0),4.2,0,0,420,style='ball')
# すべり台とブランコのある小さな公園
B=MB(); c1=mat('yugu1',(.70,.10,.05),.4); c2=mat('yugu2',(.05,.25,.60),.4); c3=mat('yugu3',(.80,.55,.04),.4)
for x in(-7.6,-6.4): B.pole((x,10,0),(x+.6,10,2.3),.05,c2); B.pole((x+1.2,10,0),(x+.6,10,2.3),.05,c2)
B.box((7.6,9.6,1.5),(1.2,1.2,.1),c3); [B.pole((7.6+a*.55,9.6+b*.55,0),(7.6+a*.55,9.6+b*.55,2.3),.04,c1) for a in(-1,1) for b in(-1,1)]; B.beam((7.6,9.0,1.5),(7.6,6.2,.25),.7,.06,mat('sube',(.6,.62,.64),.25,.8)); [B.beam((7.6+a*.36,9.0,1.62),(7.6+a*.36,6.2,.37),.04,.22,c1) for a in(-1,1)]; B.done('yugu')
petals_ground(-2.6,2.6,-6,40,0,11000,3); petals_ground(-9,9,-6,36,-.02,9000,4,.026)
people([('Female_Adult_14',(1.2,8,0),-1.57,5),('Female_Adult_12',(1.75,8.3,0),-1.57,20),('Business_Male_01',(-1.5,15,0),-1.57,14),('Male_Adult_17',(.8,22,0),1.57,18)])
hero_ride((-.75,.4,0),math.pi/2,crank=1.2)
cam=(.55,-5.3,1.4); camera(cam,(.2,15,4.3),23); area((1.3,-3.1,3.6),(-.75,.4,1.2),1.7,64,(1,.84,.76))
save('s_danchi',A1,A2)
