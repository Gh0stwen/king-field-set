import numpy as np, os
from PIL import Image,ImageFilter,ImageEnhance,ImageOps,ImageDraw,ImageChops
os.chdir('/home/claude/kfs'); os.makedirs('art',exist_ok=True)
W,H=1100,900; R=W/H
F=lambda p:Image.open(f'iso/fr/{p}.png').convert('RGB')
WK=lambda n:Image.open(f'wiki/{n}.png')
rng=np.random.default_rng(7)
_g=Image.fromarray((128+rng.normal(0,26,(H//2,W//2))).clip(0,255).astype('uint8')).resize((W,H)).filter(ImageFilter.GaussianBlur(.8))
def crop(im,cx,cy,h):
    "centre as fractions, h as fraction of height"
    iw,ih=im.size; ch=min(ih*h,iw/R); cw=ch*R; x=min(max(cx*iw-cw/2,0),iw-cw); y=min(max(cy*ih-ch/2,0),ih-ch)
    return im.crop((round(x),round(y),round(x+cw),round(y+ch))).resize((W,H),Image.LANCZOS)
def grade(im,b=1,c=1,s=1): return ImageEnhance.Color(ImageEnhance.Contrast(ImageEnhance.Brightness(im).enhance(b)).enhance(c)).enhance(s)
def tint(im,col,a): return Image.blend(im,Image.new('RGB',im.size,col),a)
def finish(im,n,grain=.10,sharp=60):
    im=im.filter(ImageFilter.UnsharpMask(2.2,sharp,2)); o=ImageChops.overlay(im,Image.merge('RGB',(_g,)*3)); im=Image.blend(im,o,grain*3)
    im.save(f'art/{n}.png')
def fig(bg,name,cx,by,h,light=(255,255,255),amt=.18,flip=False,b=1,glow=None,shadow=True,box=None,s=1,c=1.05,rot=0):
    m=WK(name).convert('RGBA'); m=m.crop(m.getchannel('A').getbbox())
    if box: iw,ih=m.size; m=m.crop((int(box[0]*iw),int(box[1]*ih),int(box[2]*iw),int(box[3]*ih)))
    if flip: m=ImageOps.mirror(m)
    if rot: m=m.rotate(rot,expand=True,resample=Image.BICUBIC)
    hh=int(H*h); ww=round(m.width*hh/m.height); m=m.resize((ww,hh),Image.LANCZOS); a=m.getchannel('A'); rgb=grade(m.convert('RGB'),b,c,s)
    # colour the model with the scene light, brighter at the top
    grad=Image.linear_gradient('L').resize((ww,hh)); lit=ImageChops.multiply(rgb,Image.new('RGB',rgb.size,light)); rgb=Image.blend(rgb,lit,.65)
    dark=ImageEnhance.Brightness(rgb).enhance(.55); rgb=Image.composite(dark,rgb,grad.point(lambda v:int(v*.75)))
    e=ImageChops.subtract(a,ImageChops.offset(a,int(W*.006),int(W*.006))).filter(ImageFilter.GaussianBlur(3)); rgb=Image.composite(Image.new('RGB',rgb.size,light),rgb,e.point(lambda v:int(v*amt*3) if amt*3<1 else v))
    x=int(cx*W-ww/2); y=int(by*H-hh); full=Image.new('L',(W,H)); full.paste(a,(x,y))
    if glow: g=full.filter(ImageFilter.GaussianBlur(45)).point(lambda v:min(255,int(v*.9))); bg=ImageChops.screen(bg,Image.composite(Image.new('RGB',(W,H),glow),Image.new('RGB',(W,H)),g))
    if shadow:
        sh=Image.new('L',(W,H)); d=ImageDraw.Draw(sh); d.ellipse((cx*W-ww*.5,by*H-26,cx*W+ww*.5,by*H+22),fill=190); bg=Image.composite(Image.new('RGB',(W,H),(6,6,8)),bg,sh.filter(ImageFilter.GaussianBlur(16)))
    lay=Image.new('RGB',(W,H)); lay.paste(rgb,(x,y)); return Image.composite(lay,bg,full.filter(ImageFilter.GaussianBlur(1.1)))
bl=lambda im,r=5:im.filter(ImageFilter.GaussianBlur(r))
# --- white
finish(fig(bl(crop(F('g1_movie000/0140'),.6,.5,1),4) if 0 else bl(grade(crop(F('g1_movie000/0139'),.72,.5,1),1.05),3),'Kf3-imperial-guard-render2',.45,1.0,.95,(255,214,170),b=1.15),'Imperial Guard')
finish(crop(F('g1_movie000/0170'),.27,.5,1),'Houser Forester')
finish(grade(crop(F('g1_movie010/0120'),.5,.5,1),1,1.1,1.6),'Orladins Judgement')
finish(fig(grade(bl(crop(F('g1_movie000/0025'),.5,.2,.6) if 0 else crop(F('g1_movie000/0018'),.5,.5,1),3),.95,1.1,.9),'Kf3-seath-render',.5,1.03,1.0,(235,240,255),b=1.35,glow=(150,170,230),shadow=False,c=1.35),'Seath')
# --- blue
finish(fig(grade(bl(crop(F('g1_movie010/0057'),.42,.6,1),3),.75,1.1),'Kf2-refma-render',.5,.86,.7,(205,235,255),glow=(60,130,170),shadow=False,c=1.2),'Refma')
finish(bl(grade(crop(WK('Kf3-excellector-intro').convert('RGB').filter(ImageFilter.MedianFilter(5)),.5,.47,.55),1.3,1.12),1.5),'Leon Shore')
finish(grade(crop(F('g2_movie210/0107'),.52,.3,.72),1.05,1.1),'Refusal')
finish(crop(WK('Kf2-website-background').convert('RGB'),.42,.70,.46),'Alexander')
# --- black
b=grade(bl(crop(F('g1_movie010/0084'),.3,.5,1),3),.7,1.1,.7)
b=fig(b,'Kf2-skeleton-render',.2,.9,.62,(190,205,190),b=.75); b=fig(b,'Kf2-skeleton-render',.8,.92,.66,(190,205,190),b=.8,flip=True)
finish(fig(b,'Kf2-skeleton-render',.5,1.02,.97,(225,230,205),b=1.15),"Necrons Restless Bones")
b=grade(bl(tint(crop(F('g2_movie202/0003'),.5,.5,1),(50,15,80),.22),3),1.0,1.15)
for x,h in((.14,.5),(.34,.42),(.68,.42),(.87,.5)): b=fig(b,'Kf3-skeleton-render',x,.93,h,(190,150,230),b=.6,flip=x<.5)
finish(fig(b,'Kf1-skull-demon-render',.5,.99,.94,(225,195,255),b=1.0,glow=(80,20,125)),'Skull Master')
finish(fig(grade(crop(F('g1_movie000/0277'),.35,.55,1),1.9,1.05),'Kf1-skeleton-render',.62,1.0,.92,(215,230,220),b=.95,s=.55),'Old Hand')
finish(crop(WK('Kf2-website-background').convert('RGB'),.40,.0,.5),'Guyra')
# --- red
def fire(k,k_y=112):
    a=F('g2_movie202/'+k); t=F('g2_movie202/0040').resize(a.size); m=Image.new('L',a.size,255); d=ImageDraw.Draw(m); d.rectangle((0,0,480,k_y),fill=0); return Image.composite(a,t,m.filter(ImageFilter.GaussianBlur(9)))
finish(grade(crop(fire('0042',76),.5,.5,1),1.45,1.2,1.35),'Fire Storm')
finish(fig(grade(bl(crop(fire('0050'),.75,.62,.75),3),1.3,1.2,1.4),'Kf3-salamander-render',.45,1.02,.95,(255,205,150),b=1.35,glow=(170,60,10),shadow=False),'Salamander')
b=grade(bl(crop(fire('0062'),.45,.65,.7),3),1.3,1.25,1.5)
b=fig(b,'Kf2-guyra-render',.72,.62,.55,(255,140,60),b=.35,glow=(200,70,10),shadow=False,flip=True,amt=.5)
finish(fig(b,'Kf2-guyra-render',.34,.99,.8,(255,150,70),b=.4,glow=(200,70,10),shadow=False,amt=.5),'Thedeks Summoning')
j=Image.open('iso/g2/PSP_GAME/PIC1.PNG').convert('RGB').filter(ImageFilter.MedianFilter(3)); finish(grade(crop(j,.5,.62,.76),1.05,1.1),'Jean Alfred Forester',sharp=30)
# --- green
g=F('g1_movie010/0084')
finish(fig(grade(bl(crop(g,.55,.45,1),3),.95),'Kf3-mantrap-render',.48,1.0,.86,(235,245,215),b=1.05),'Mantrap')
finish(fig(grade(bl(crop(F('g2_movie000/0081'),.5,.6,.8),3),.75,1.05,.8),'Kf2-head-eater-render',.5,1.0,.97,(240,245,215),b=1.2),'Head Eater')
b=tint(grade(bl(crop(F('g1_movie000/0277'),.6,.5,1),3),1.6),(90,70,30),.2)
for x,y,h,f in((.16,.55,.2,0),(.85,.5,.18,1),(.62,.42,.13,0),(.35,.4,.12,1),(.88,.95,.3,0),(.12,.97,.28,1)): b=fig(b,'Kf2-termite-render',x,y,h,(230,205,160),b=1.2,flip=bool(f))
finish(fig(b,'Kf2-termite-render',.5,.93,.66,(255,230,185),b=1.6),'Queen Termite')
finish(fig(grade(bl(tint(crop(F('g2_movie212/0004'),.4,.5,1),(60,140,60),.22),2),.95,1.1),'Kf3-dragon-king-tree-render',.5,1.06,1.0,(235,255,215),glow=(110,170,70),shadow=False,c=1.15),'Vallad')
# --- rest
finish(grade(crop(F('g2_movie210/0004'),.47,.5,1),1.02,1.05),'Lyle Forester')
finish(grade(crop(F('g1_movie011/0108'),.47,.5,1),1.05,1.05),'Moonlight Sword')
finish(fig(grade(bl(crop(F('g1_movie000/0140'),.7,.5,1),6),.9),'Kf3-skeleton-render',.5,1.0,.93,(200,195,180),b=.75,s=.3) if 0 else fig(grade(bl(crop(F('g1_movie000/0139'),.62,.5,1),3),.62,1.1,.7),'Kf3-skeleton-render',.5,1.0,.93,(205,195,175),b=.8,s=.2),'Skull Trap')
finish(grade(crop(WK('Kf3-garan-fountain').convert('RGB'),.58,.6,.8),1.35,1.1),'Seaths Fountain')
