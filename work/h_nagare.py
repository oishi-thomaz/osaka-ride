from hi import *
s=reset(); sky_s(.8); haze(330,(.12,.055,.075)); palN(); soko()
asp=ptex('asp','clean_asphalt',3.0,wet=1,puddle=.50,tint=(.74,.72,.78)); pv=ptex('pv','rectangular_paving',1.8,wet=1,puddle=.4,tint=(.80,.70,.64)); poly_flat('rd',[(-4.2,-40),(4.2,-40),(4.2,170),(-4.2,170)],0,asp); [poly_flat('hodo',[(u*4.2,-40),(u*8,-40),(u*8,170),(u*4.2,170)][::u],0,pv,.12) for u in(-1,1)]
F=[facade('n1',lit=.5,power=1.0,shop=1.0,warm=(1,.64,.32),pal=[(.26,.22,.20),(.34,.30,.28),(.18,.12,.11)]),facade('n2',lit=.46,power=1.0,cell=(3.0,3.5),glassy=.5,shop=1.0,pal=[(.24,.23,.24),(.34,.31,.29),(.26,.12,.10)])]; cityrow(-30,130,7.2,13,(14,18,22,26,30),F=F,signs=False,dep=14)
NEO=[((1,.06,.05),'r'),((1,.10,.45),'p'),((.08,.30,1),'b'),((1,.55,.06),'o'),((.05,.85,.45),'g'),((.95,.90,.80),'w'),((.45,.12,1),'v')]; NL={k:led(f'neo{k}',c,9) for c,k in NEO}; NB={k:mat(f'neob{k}',tuple(x*.5 for x in c),.4,emit=tuple(x**1.5 for x in c),es=.62) for c,k in NEO}; R=random.Random(6); dk=mat('kbd',(.015,.013,.016),.4)
# 通りをまたぐネオンのだ円看板
def neonarch(y,k,z,t=None,kk='r',kc='w'):
    B=MB(); X=3.9; 
    for o in(0,.22): B.pipe([((X-.6-o)*math.cos(a*math.pi/24),y-.16,z+(1.05-o*.9)*math.sin(a*math.pi/24)) for a in range(49)],.045,NL[kk] if o==0 else NL[kc],6)
    B.add([((X-.7)*math.cos(a*math.pi/16),y,z+.95*math.sin(a*math.pi/16)) for a in range(32)],[tuple(range(32))[::-1]],dk)
    for u in(-1,1): B.pipe([(u*4.9,y,.1),(u*4.9,y,z-.9),(u*4.6,y,z-.15),(u*3.3,y,z)],.07,BK,8); B.pipe([(u*4.75,y-.1,2.2),(u*4.75,y-.1,z-.9),(u*4.45,y-.1,z-.05)],.03,NL[kc],5)
    for a in range(0,48,2): q=a*math.pi/24; B.box(((X-.38)*math.cos(q),y-.14,z+1.22*math.sin(q)),(.07,.07,.07),NL['o'])
    B.done('neon'); 
    if t: text(t,.72 if len(t)<4 else .50,(0,y-.14,z-.02),NL[kc if kk!=kc else 'w'],(math.pi/2,0,0),.03,font=SERIF)
    l=area((0,y-.4,z-.5),(0,y-1,0),3.4,230,[c for c,q in NEO if q==kk][0])
for i,(y,t,a,b) in enumerate(((9,'流川','r','w'),(21,'薬研堀','b','o'),(33,'流川','p','w'),(45,'薬研堀','o','r'),(57,None,'g','w'),(70,None,'r','o'),(84,None,'b','w'),(98,None,'p','o'))): neonarch(y,i,5.3,t,a,b)
# 袖看板の群れ
NM=['酒場','焼鳥','小料理','瀬戸の魚','牡蠣','BAR','歌声','寿司','鉄板焼','居酒屋','ラーメン','おでん','珈琲','串かつ','地酒','つけ麺','スナック','割烹','ひろしま','ワイン']; k=0
for u in(-1,1):
    for y in [-6+i*3.1 for i in range(34)]:
        y+=R.uniform(-.5,.5); z0=4.2; 
        for _ in range(R.choice([1,2,3,3])):
            t=NM[k%len(NM)]; k+=1; q=R.choice('rpbogwvro'); h=.5+.62*len(t); w=.82; x=u*(7.2-.62); m=NB[q]; B=MB(); B.box((x,y,z0+h/2),(w,.24,h),m); B.box((x,y+.01,z0+h/2),(w+.10,.20,h+.10),dk); B.pipe([(x-w/2-.03,y-.13,z0),(x+w/2+.03,y-.13,z0),(x+w/2+.03,y-.13,z0+h),(x-w/2-.03,y-.13,z0+h),(x-w/2-.03,y-.13,z0)],.018,NL[R.choice('wrob')],4); B.done('sode')
            if y<66: text(t,.52,(x,y-.14,z0+h/2),led('kbt',(1,.97,.9),5) if q!='w' else mat('kbtd',(.05,.03,.04),.5),(math.pi/2,0,0),.006,vertical=True,font=SERIF if k%2 else FONT)
            z0+=h+.35
    for y in range(-8,110,5): # 店の入口
        a=-math.pi/2 if u>0 else math.pi/2; B=MB(place(u*7.16,y+4.6 if u>0 else y,0,a)); q=R.choice('rpbovo'); gl=led('ngl',(1,.66,.36),1.6); B.box((2.3,-.02,1.5),(4.5,.06,2.9),dk); B.box((1.3,-.07,1.35),(1.1,.06,2.4),gl); B.box((3.3,-.07,1.5),(1.9,.05,1.5),R.choice([gl,NB[q],led('ngl2',(1,.45,.30),1.3)])); [B.box((2.4+j*.3,-.11,1.5),(.03,.03,1.5),dk) for j in range(7)]; B.box((2.3,-.32,3.25),(4.4,.5,.62),NB[q]); B.pipe([(.1,-.60,2.95),(4.5,-.60,2.95),(4.5,-.60,3.55),(.1,-.60,3.55),(.1,-.60,2.95)],.02,NL[R.choice('wob')],4); B.done('iriguchi')
        if y<60: t=NM[(k*3+y)%len(NM)]; text(t,.44,(u*(7.16-.60),y+2.3,3.25),led('kbt',(1,.97,.9),5),(math.pi/2,0,a),.006,font=FONT); area((u*6.2,y+2.3,2.9),(u*4.5,y+2.3,0),2.2,48,(1,.66,.44))
        if y<60 and R.random()<.6: lantern((u*6.35,y+.5,2.2),1.0,'酒',red=True,e=2.6,light=14)
for y in range(-4,110,16): [lamp((u*4.7,y,.12),5.0,0,0,230,style='ball') for u in(-1,1)]
car((2.1,20,0),-math.pi/2,(.02,.02,.022),'taxi'); car((2.1,42,0),-math.pi/2,(.45,.46,.47)); car((-2.2,30,0),math.pi/2,(.02,.02,.022),'taxi')
people([('Female_Adult_14',(5.4,7,.12),-1.57,5),('Business_Male_01',(-5.7,9,.12),1.57,14),('Business_Male_03',(-5.1,9.4,.12),1.57,4),('Female_Adult_12',(5.9,14,.12),-1.57,20),('Male_Adult_17',(5.2,18,.12),1.57,18),('Business_Female_01',(-5.5,17,.12),-1.57,9),('Male_Adult_02',(-5.2,25,.12),1.57,9),('Female_Adult_05',(5.5,27,.12),-1.57,9)])
hero_ride((-1.5,.4,0),math.pi/2,crank=1.2)
cam=(-.1,-5.3,1.45); camera(cam,(.1,15,4.7),22); area((.4,-3.1,3.6),(-1.5,.4,1.2),1.7,60,(1,.80,.72))
save('h_nagare',A1,A2)
