from hi import *
s=reset(); sky_s(.9); haze(260,(.15,.07,.05)); palN(); soko()
pv=ptex('pv','stone_pavers',1.9,wet=1,puddle=.44,tint=(.78,.70,.64)); poly_flat('rd',[(-40,-40),(40,-40),(40,120),(-40,120)],0,pv); F=[facade('n1',lit=.6,power=1.5,shop=.3,warm=(1,.62,.30),pal=[(.30,.24,.19),(.36,.31,.27),(.20,.12,.09)]),facade('n2',lit=.55,power=1.5,cell=(3.0,3.3),shop=.3,pal=[(.38,.34,.30),(.26,.13,.09),(.24,.23,.23)])]; cityrow(-26,80,4.9,23,(7,9,10,13),F=F,signs=False,dep=9)
wd=woodmat('kwd',(.055,.028,.015),(.20,.11,.055),.55); wd2=woodmat('kwd2',(.14,.075,.035),(.36,.22,.11),.5); ir=mat('teppan',(.035,.033,.032),.16,.9); SM=[]
def okono(u,y,w,nm,sd):
    "鉄板のカウンターが見えるお好み焼き屋。のれん・提灯・湯気"
    R=random.Random(sd); a=-math.pi/2 if u>0 else math.pi/2; B=MB(place(u*3.55,y+w if u>0 else y,0,a)); c=R.choice([(.55,.025,.018),(.06,.05,.05),(.55,.20,.02),(.03,.07,.22),(.55,.025,.018)]); nc=mat(f'ok{c}',c,.85,emit=c,es=.35); gl=led('okg',(1,.60,.26),1.8); inn=mat('okw',(.20,.115,.060),.75,emit=(1,.50,.20),es=.12)
    B.box((w/2,1.25,1.7),(w,.06,3.4),inn); B.box((w/2,.65,.03),(w,1.3,.06),wd); [B.box((x,.62,1.7),(.08,1.3,3.4),wd2) for x in(.04,w-.04)]; B.box((w/2,.62,3.0),(w,1.3,.08),wd)
    B.box((w*.5,.42,.50),(w*.86,.14,1.0),wd2); B.box((w*.5,.36,1.02),(w*.90,.40,.07),wd2); B.box((w*.5,.78,1.0),(w*.82,.44,.06),ir)
    for i in range(int(w*.8/.62)): # 鉄板の上のお好み焼き
        x=w*.14+i*.62; B.pole((x,.78,1.03),(x,.78,1.085),.18,mat('kiji',(.50,.27,.09),.7),.17,16); B.pole((x,.78,1.085),(x,.78,1.11),.165,mat('sauce',(.11,.028,.010),.18,coat=.7),.15,16); [B.box((x+R.uniform(-.1,.1),.78+R.uniform(-.1,.1),1.115),(.03,.02,.008),mat(f'negi{q}',cc,.6,emit=cc,es=.2),R.uniform(0,3)) for q,cc in((0,(.15,.45,.06)),(1,(.15,.45,.06)),(0,(.15,.45,.06)),(2,(.85,.78,.5)),(0,(.15,.45,.06)))]
        if i%2==0: M=B.T@V((x,.74,1.2)); SM.append(M)
        if R.random()<.7: B.pole((x+.2,.16,0),(x+.2,.16,.62),.03,BK,None,6); B.pole((x+.2,.16,.62),(x+.2,.16,.70),.17,mat('isu',(.35,.03,.02),.5),None,14)
    [B.box((w*.10+i*.30,1.20,2.28+.0*i),(.20,.02,.52),mat('tanz',(.80,.72,.54),.7,emit=(1,.8,.5),es=.4)) for i in range(int(w*.8/.30))]; [B.box((w*.10+i*.30,1.18,2.30),(.03,.01,.36),BK) for i in range(int(w*.8/.30))]
    for x in(.06,w-.06): B.box((x,-.02,1.55),(.13,.16,3.1),wd)
    B.box((w/2,-.02,2.60),(w,.18,.16),wd); n=int(w*.9/.52)
    for i in range(n): B.box((w*.05+(i+.5)*w*.9/n,-.10,2.22),(w*.9/n-.03,.014,.60),nc)
    B.grid(lambda i,j:V((-.05+(w+.1)*i,-1.05+1.05*j,2.95+.42*j)),1,1,TL); [B.beam((w*i/int(w/.24),-1.06,3.0),(w*i/int(w/.24),0,3.42),.09,.07,TLR) for i in range(int(w/.24)+1)]; B.box((w/2,-1.05,2.92),(w+.1,.06,.12),wd); B.box((w/2,-.20,3.92),(w*.92,.18,.90),wd2 if sd%2 else nc); [B.box((w/2,-.30,3.92+q*.45),(w*.92,.05,.05),wd) for q in(-1,1)]; [B.box((w/2,1.10,z),(w*.94,.22,.05),wd2) for z in(1.45,1.95)]; [B.pole((w*.06+i*.17,1.08,z),(w*.06+i*.17,1.08,z+R.uniform(.24,.36)),.05,mat(f'bin{q}',c_,.25,emit=c_,es=.22),.03,8) for z in(1.48,1.98) for i in range(int(w*.88/.17)) for q,c_ in[R.choice(list(enumerate([(.30,.12,.03),(.06,.20,.07),(.70,.60,.42),(.45,.04,.03),(.55,.30,.06)])))]]; B.done('okono')
    if y<24:
        for fx in((.3,.72) if y<8 else (.5,)): h=human.Human(['Male_Adult_05','Female_Adult_15','Male_Adult_17','Female_Adult_05'][(k+int(fx*9))%4]); p=B.T@V((w*fx,.98,.02)); h.root.location=p; h.root.rotation_euler.z=a-math.pi/2; h.up(); h.pose_from('m_idle_neutral_01' if 'Female' not in ['Male_Adult_05','Female_Adult_15','Male_Adult_17','Female_Adult_05'][(k+int(fx*9))%4] else 'f_idle_neutral_01',(k*13)%40)
    M=place(u*3.55,y+w if u>0 else y,0,a); ch='お好み焼き'
    for i in range(min(n,5)): text(ch[i],.34,M@V((w*.05+(i+.5)*w*.9/n,-.115,2.20)),led('nrt',(1,.95,.86),1.6),(math.pi/2,0,a),.002,font=SERIF)
    text(nm,min(.62,w*.8/len(nm)),M@V((w/2,-.31,3.92)),led('okt',(1,.90,.72),4.5),(math.pi/2,0,a),.015,font=SERIF)
    L=[M@V((.35+i*(w-.7)/5,-1.12,2.52)) for i in range(6)]; lamps([tuple(p) for p in L],led('chA',(1,.085,.02),2.2) if sd%3 else led('chS',(1,.62,.26),1.7),.20,False)
    lantern(tuple(M@V((w-.35,-.75,1.9))),1.5,'お好',red=sd%2==0,e=2.8,light=26); p=M@V((w/2,.5,2.7)); area(tuple(p),tuple(M@V((w/2,.5,0))),1.6,42,(1,.64,.32)); area(tuple(M@V((w/2,-.9,2.8))),tuple(M@V((w/2,-1.6,0))),2.,46,(1,.58,.28))
NM=['みっちゃ亭','鉄板や','てっぱん横丁','ひろしま屋','牡蠣と鉄板','八昌庵','もみじ亭','川べり','千田町','お好み村上']; NM=['鉄板 もみじ','広島の味','お好み たぬき','ひろしま亭','牡蠣と鉄板','川べり食堂','そば肉玉','元安亭','鉄板 こい茶屋','よりみち']; k=0
for u in(-1,1):
    y=-8.5
    while y<54: w=random.Random(k+50).uniform(4.4,5.4); okono(u,y,w,NM[k%len(NM)],k); y+=w+.1; k+=1
SMOKE=[] # 湯気
g=G('yuge'); lw=g.n('ShaderNodeLayerWeight'); lw.inputs[0].default_value=.35; g.set('Base Color',(.9,.86,.8,1)); g.set('Emission Color',(1,.78,.55,1)); g.set('Emission Strength',.22); g.put(g.b.inputs['Alpha'],g.m2('MULTIPLY',g.m2('SUBTRACT',1,lw.outputs['Facing']),.055)); yg=finish(g); R=random.Random(2)
for p in SM[:26]:
    for j in range(3): o=ball('yuge',tuple(p+V((0,0,.25*j))),.16+.07*j,yg) if 'ball' in globals() else None; SMOKE.append((o,V(p),R.random())) if o else None
RD=led('rred',(1,.05,.014),2.2); YL=led('ryel',(1,.47,.05),2.2); Q=[]
for i,y in enumerate((3,9.5,16,22.5,29,36,43)): Q+=strings((-3.5,y,5.0),(3.5,y+.8,5.0),8,.45,None,.20)
lamps(Q[::2],RD,.20,False); lamps(Q[1::2],YL,.20,False)
people([('Female_Adult_14',(.95,6.8,0),-1.57,5),('Female_Adult_12',(1.55,7.1,0),-1.57,20),('Male_Adult_17',(-1.5,11,0),1.57,14),('Male_Adult_02',(-2.0,11.5,0),1.57,3),('Business_Male_03',(.4,17,0),-1.57,9),('Business_Female_01',(1.3,22,0),-1.57,2),('Male_Adult_05',(-1.2,28,0),1.57,20)])
H=human.Human('Male_Adult_10',hero=True); H.root.location=(-.4,.6,0); H.root.rotation_euler.z=math.pi/2; H.up(); H.pose_from('m_walk_neutral',9); WALK=dict(H=H,x=lambda y:-.28,z=lambda y:0,y0=.6)
cam=(.4,-4.3,1.5); camera(cam,(0,13,3.2),23); area((1.1,-2.9,3.1),(-.4,.6,1.2),1.2,34,(1,.80,.58))
save('h_okonomi',A1,A2)
