exec(open('/home/claude/kfs/comp.py').read().split('# --- white')[0])
sw=grade(Image.open('iso/fr/ds09.png').convert('RGB'),2.6,1.05,1.1); sp=Image.new('RGB',(620,508)); sp.paste(sw,(70,118)); sp=sp.rotate(11,resample=Image.BICUBIC,center=(310,254)).crop((62,50,558,456)).resize((W,H),Image.LANCZOS)
bg=grade(bl(crop(F('g2_movie202/0086'),.25,.5,1),3),.42,1.1,.8)
m=sp.convert('L').point(lambda v:min(255,v*5)).filter(ImageFilter.GaussianBlur(2)); 
im=Image.composite(ImageChops.screen(sp,bg.point(lambda v:v//4)),bg,m); finish(im,'Dark Slayer')
