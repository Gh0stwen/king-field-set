exec(open('/home/claude/kfs/comp.py').read().split('# --- white')[0])
import cv2
def fr(k,y0,y1):
    im=np.array(F(k)); m=np.zeros(im.shape[:2],'uint8'); m[y0:y1,60:430]=255
    return Image.fromarray(cv2.inpaint(im[:,:,::-1].copy(),m,7,cv2.INPAINT_TELEA)[:,:,::-1])
fl=F('g2_movie202/0062').crop((0,112,480,272)); fl2=F('g2_movie202/0050').crop((0,112,480,272))
def flames(src,h,b=1.5):
    x=grade(src.resize((int(W*1.15),h),Image.LANCZOS),b,1.7,1.7); m=Image.linear_gradient('L').resize(x.size).point(lambda v:min(255,int(v*1.6)))
    lay=Image.new('RGB',(W,H)); lay.paste(Image.composite(x,Image.new('RGB',x.size),m),(-60,H-h)); return lay
# Thedek: two black flame dragons from the official painting
g=WK('Kf2-website-background').convert('RGB'); hd=g.crop((150,0,455,372))
l=ImageOps.autocontrast(crop(g,.38,.0,.51).convert('L'),cutoff=1)
c=ImageOps.colorize(l,(3,1,3),(255,205,120),mid=(105,24,6),midpoint=135)
hot=flames(fl,620,1.5); hot2=ImageOps.mirror(flames(fl2,430,1.4))
c=ImageChops.screen(ImageChops.screen(c,ImageOps.colorize(hot.convert('L'),(0,0,0),(255,220,130),mid=(200,60,5),midpoint=95)),ImageOps.colorize(hot2.convert('L'),(0,0,0),(255,200,110),mid=(150,35,0),midpoint=110))
finish(c,'Thedeks Summoning')
# Salamander: closer, in the red vault, breathing fire
bg=grade(bl(crop(fr('g2_movie203/0081',88,150),.62,.5,.95),5),1.05,1.1,1.1)
im=fig(bg,'Kf3-salamander-render',.62,1.1,1.12,(255,190,120),b=1.45,glow=(150,40,5),shadow=False,c=1.2,s=1.1)
tex=fl2.resize((900,620),Image.LANCZOS).rotate(90,expand=True).resize((700,560)); tl=ImageOps.autocontrast(tex.convert('L'),cutoff=(8,2))
tx=ImageOps.colorize(tl,(110,20,0),(255,250,200),mid=(255,125,15),midpoint=110)
cone=Image.new('L',(W,H)); ImageDraw.Draw(cone).polygon([(505,432),(515,478),(330,640),(60,760),(-80,700),(-80,330),(110,300),(320,370)],fill=235); cone=cone.filter(ImageFilter.GaussianBlur(30))
noise=Image.new('L',(W,H),0); noise.paste(tl.point(lambda v:min(255,int(v*1.7)+30)),(-120,250)); cone=ImageChops.multiply(cone,noise.filter(ImageFilter.GaussianBlur(4)))
core=Image.new('L',(W,H)); ImageDraw.Draw(core).polygon([(515,445),(515,470),(250,590),(120,560),(230,470)],fill=200); 
fx=Image.new('RGB',(W,H)); fx.paste(tx,(-120,250)); fx=Image.composite(fx,Image.new('RGB',(W,H)),cone)
im=ImageChops.screen(im,fx.filter(ImageFilter.GaussianBlur(50))); im=ImageChops.screen(im,fx); im=ImageChops.screen(im,Image.composite(Image.new('RGB',(W,H),(255,190,90)),Image.new('RGB',(W,H)),core.filter(ImageFilter.GaussianBlur(28))))
finish(im,'Salamander')
S=Image.new('RGB',(W*2,H)); S.paste(Image.open('art/Thedek.png'),(0,0)); S.paste(Image.open('art/Salamander.png'),(W,0)); S.resize((1500,614)).save('iso/sheets/new.jpg',quality=90)
