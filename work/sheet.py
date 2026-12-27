import sys; from PIL import Image
o,h,*f=sys.argv[1:]; I=[Image.open(x).convert('RGB') for x in f]; h=int(h); I=[i.resize((i.width*h//i.height,h)) for i in I]
S=Image.new('RGB',(sum(i.width for i in I),h)); x=0
for i in I: S.paste(i,(x,0)); x+=i.width
S.save(o,quality=92)
