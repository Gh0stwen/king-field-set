exec(open('/home/claude/kfs/comp4.py').read().split("if __name__=='__main__':")[0])
import sys
SC=ImageChops.screen; NEW=lambda c=(0,0,0):Image.new('RGB',(W,H),c)
def glowdraw(b,z,r=22,k=3,crisp=1.2): return SC(SC(b,z.filter(ImageFilter.GaussianBlur(r)).point(lambda v:min(255,v*k))),z.filter(ImageFilter.GaussianBlur(crisp)))
def radial(cx,cy,r,col,p=2):
    yy,xx=np.mgrid[0:H,0:W]; d=np.clip(1-np.hypot(xx-cx,yy-cy)/r,0,1)**p; return Image.fromarray((d[...,None]*np.array(col)).clip(0,255).astype('uint8'))
A={}
def art(n):
    def w(f): A[n]=f; return f
    return w
def rend(n,bg,r,cx,by,h,light,**k): A[n]=lambda: fig(bg(),r,cx,by,h,light,**k)
def item(n,frame,c,r,glow,light=(255,250,240),h=.66,**k): A[n]=lambda: fig(grade(bl(crop(F(frame),*c),7),.62,1.1),r,.5,.86,h,light,glow=glow,shadow=False,**({'b':1.1,'c':1.1}|k))
# white
@art('Watts Virgil')
def _(): return fig(grade(bl(crop(F('g1_movie000/0170'),.62,.5,1),2),1.05,1.1),'Kf1-watts-virgil-render',.52,.93,.72,(255,225,190),b=1.05,rot=-8)
@art('Basque Crize')
def _(): return grade(crop(WK('Kf1-basque-crize-dialogue').convert('RGB'),.5,.48,.8),1.25,1.05)
@art('Verdite Armored Infantry')
def _(): return grade(crop(F('g1_movie000/0170'),.16,.42,.62),1.35,1.12,1.1)
@art('Lightning Volt')
def _():
    b=grade(crop(F('g1_movie011/0005'),.4,.4,.9),.6,1.2,.8); z=NEW(); d=ImageDraw.Draw(z); r=np.random.default_rng(4); cx,cy=560,430
    for q in range(26):
        a=q/26*6.283+r.normal(0,.12); L=r.uniform(170,520 if q%3==0 else 300); p=[(cx,cy)]
        for s in range(1,9): t=s/8*L; p.append((cx+np.cos(a)*t+r.normal(0,17),cy+np.sin(a)*t+r.normal(0,17)))
        d.line(p,fill=(255,240,170),width=5 if q%3==0 else 3)
    d.ellipse((cx-105,cy-105,cx+105,cy+105),fill=(255,250,215)); return SC(glowdraw(b,z,20,2,1.4),radial(cx,cy,430,(255,225,130),1.6))
@art('Tower of Prayer')
def _():
    b=grade(crop(F('g2_movie212/0004'),.42,.45,.95),.95,1.1); tx=grade(tint(stone,(190,165,110),.35),1.15,1.35); m=Image.new('L',(W,H)); d=ImageDraw.Draw(m)
    d.polygon([(455,900),(485,235),(695,235),(735,900)],fill=255); d.polygon([(465,240),(465,165),(715,165),(715,240)],fill=255)
    for i in range(5): d.rectangle((465+i*55,125,495+i*55,170),fill=255)
    d.rectangle((410,790,780,900),fill=255); m=m.filter(ImageFilter.GaussianBlur(1.6)); g=Image.linear_gradient('L').rotate(90).resize((330,H)); sh=Image.new('L',(W,H),255); sh.paste(g.point(lambda v:255-int(v*.72)),(440,0)); tw=ImageChops.multiply(tx,Image.merge('RGB',(sh,)*3)); d=ImageDraw.Draw(tw)
    for y in range(250,900,44): d.line((400,y,790,y+4),fill=(52,42,26),width=3)
    b=Image.composite(tw,b,m); z=NEW(); d=ImageDraw.Draw(z)
    for y in(300,470,640): d.rounded_rectangle((568,y,604,y+78),18,fill=(255,225,140))
    return SC(glowdraw(b,z,22,2),radial(585,120,520,(150,125,70),2))
# blue
@art('Freeze')
def _():
    b=grade(crop(F('g1_movie011/0005'),.55,.5,.95),.8,1.15); b=fig(b,'Kf3-death-knight-render',.5,.93,.8,(190,220,255),b=.95)
    m=Image.new('L',(W,H)); pts=[(300,850),(262,420),(330,120),(470,30),(660,48),(800,170),(842,520),(806,860)]; ImageDraw.Draw(m).polygon(pts,fill=255)
    ice=ImageOps.colorize(crop(WK('Kf2-sigill').convert('RGB'),.5,.42,.36).convert('L'),(20,60,120),(225,245,255),mid=(90,160,215)); q=Image.blend(b,ice.filter(ImageFilter.GaussianBlur(1)),.46); b=Image.composite(q,b,m.filter(ImageFilter.GaussianBlur(2))); z=NEW(); d=ImageDraw.Draw(z); d.line(pts+pts[:1],fill=(170,215,255),width=4)
    for a,c in(((470,30),(520,300)),((520,300),(262,420)),((520,300),(842,520)),((520,300),(470,860)),((800,170),(520,300))): d.line((a,c),fill=(70,120,160),width=3)
    return glowdraw(b,z,14,2)
@art('Wind Cutter')
def _():
    b=grade(crop(F('g1_movie000/0018'),.5,.5,.95),.62,1.2,.8); m=Image.new('L',(W,H)); d=ImageDraw.Draw(m); d.ellipse((60,-20,1000,920),fill=255); d.ellipse((-70,-90,890,870),fill=0); z=ImageOps.colorize(m,(0,0,0),(225,248,255)); 
    for k in range(3):
        m2=Image.new('L',(W,H)); d=ImageDraw.Draw(m2); o=-95*(k+1); d.arc((60+o,-20+o*.7,1000+o,920+o*.7),-35,100,fill=120-30*k,width=7); z=ImageChops.lighter(z,ImageOps.colorize(m2.filter(ImageFilter.GaussianBlur(3)),(0,0,0),(150,205,245)))
    return glowdraw(b,z,26,1.4 and 2,2)
@art('Olfe')
def _(): return grade(crop(WK('Kf2-olfe-grave').convert('RGB'),.545,.45,.78),1.35,1.1,1.1)
@art('Sigill')
def _(): return grade(crop(WK('Kf2-sigill').convert('RGB'),.5,.5,.72),1.5,1.05,1.2)
A['Kald']=lambda: fig(grade(bl(crop(F('g1_movie000/0277'),.5,.5,1),2),1.35,1.1),'Kf2-kald-render',.55,.98,.86,(190,220,255),b=1.35)
@art('Ivil Napaja')
def _(): return fig(grade(bl(crop(F('g2_movie210/0107'),.5,.35,.75),4),.8),"KF2-seath_s-sword",.5,.97,.94,(225,245,255),glow=(60,140,170),shadow=False,b=1.2)
@art('High-Elf Artisan')
def _(): return fig(grade(bl(crop(F('g2_movie210/0004'),.2,.55,.9),4),.72),"KF2-seath_s-helm",.5,.93,.82,(225,245,255),glow=(70,130,160),shadow=False,b=1.2)
@art('Lyn Reinhardt')
def _(): return fig(grade(bl(crop(F('g2_movie210/0004'),.15,.4,.6),5),.85),'Kf3-lynn-standing',.5,1.02,1.0,(230,242,255),b=1.1,glow=(50,90,120),shadow=False,box=(0,0,1,.235))
@art('Elrus')
def _(): return beast(grade(crop(F('g2_movie211/0047'),.45,.35,.7),1.2,1.1),'archer',640,200,270,(12,18,28),(170,205,235),rimw=7)
@art('Bortecth')
def _():
    b=grade(bl(crop(F('g1_movie000/0277'),.5,.5,1),2),1.1,1.1); b=fig(b,'Kf3-clay-golem-render',.5,.93,.66,(200,230,255),b=1.7,shadow=False)
    t=crop(F('g1_movie010/0006'),.5,.72,.5).convert('L').resize((90,500)).resize((520,1500),Image.BICUBIC).crop((0,300,520,1200)); r=np.asarray(Image.fromarray(np.random.default_rng(2).integers(0,255,(5,64),dtype='uint8')).resize((520,900),Image.BICUBIC)).astype(float); x=np.linspace(-1,1,520); e=np.clip(1-np.abs(x)**5,0,1)*(.45+.75*np.abs(x)**2); c=((np.asarray(t)*.3+r*.5)*e*.85).clip(0,255).astype('uint8')
    z=NEW(); z.paste(ImageOps.colorize(Image.fromarray(c),(0,0,0),(225,250,255),mid=(20,110,190)),(290,0)); s=NEW(); d=ImageDraw.Draw(s); q=np.random.default_rng(5)
    for i in range(260): a,L=q.uniform(-3.1,0),q.uniform(120,470); u,v=550+np.cos(a)*L*1.05,850+np.sin(a)*L*.38; k=q.uniform(1,6); d.ellipse((u-k,v-k,u+k,v+k),fill=(170,215,240))
    return SC(glowdraw(SC(b,z),s,12,2),radial(550,860,520,(80,140,175),1.8))
@art('Haze')
def _():
    b=grade(tint(crop(F('g1_movie011/0005'),.45,.55,.9),(70,130,120),.4),.8,1.3); b=beast(b,'shambling-zombie',430,120,430,(20,42,44),(90,140,130),rimw=6); b=beast(b,'shambling-zombie',400,600,470,(22,46,48),(90,140,130),flip=True,rimw=6)
    n=Image.fromarray(np.random.default_rng(3).integers(0,255,(8,7),dtype='uint8')).resize((W,H),Image.BICUBIC); n2=Image.fromarray(np.random.default_rng(8).integers(0,255,(26,12),dtype='uint8')).resize((W,H),Image.BICUBIC); m=Image.blend(n,n2,.4).point(lambda v:int(min(235,max(0,(v-70)*1.5)))); return Image.composite(NEW((165,205,185)),b,m)
@art('Gift of Ichrius')
def _(): return grade(crop(WK('Kf3-throne-of-ichrius-location').convert('RGB'),.42,.48,.92),1.35,1.08,1.05)
# black
@art('Skull Soldier')
def _():
    b=grade(bl(crop(F('g1_movie000/0117'),.5,.35,.75),4),.6,1.15,.5); b=fig(b,'Kf1-skeleton-render',.2,.93,.72,(170,170,190),b=.6); b=fig(b,'Kf1-skeleton-render',.8,.93,.72,(170,170,190),b=.6); return fig(b,'Kf1-skeleton-render',.5,1.03,.98,(240,235,215),b=1.05)
@art('Undead Tunneller')
def _(): return beast(grade(crop(F('g1_movie010/0084'),.3,.45,.9),.5,1.2,.7),'raise-zombie',640,240,270,(38,44,34),(170,185,130),tex=stone,texa=.5,rimw=12)
A['Mummy']=lambda: fig(grade(bl(crop(F('g2_movie202/0003'),.5,.5,1),3),1.7,1.05),'Kf3-mummy-render',.52,1.02,1.0,(245,230,200),b=1.0,c=1.2)
@art('Curse')
def _(): return tint(grade(crop(F('g1_movie011/0108'),.42,.5,1),1.05,1.25,.5),(80,20,110),.26)
@art('Poison the King')
def _(): return grade(tint(crop(Image.open('iso/g1/PSP_GAME/PIC1.PNG').convert('RGB').filter(ImageFilter.MedianFilter(3)),.5,.68,.7),(40,110,30),.16),1.9,1.1,1.1)
# red
def rays(col=(255,190,70)):
    z=NEW(); d=ImageDraw.Draw(z); r=np.random.default_rng(6)
    for q in range(150): a=r.uniform(0,6.283); L=r.uniform(180,400); u,v=560+np.cos(a)*L,440+np.sin(a)*L; k=r.uniform(1,5); d.ellipse((u-k,v-k,u+k,v+k),fill=col)
    return z
@art('Ball of Fire')
def _():
    b=grade(bl(crop(F('g2_movie202/0022'),.5,.5,1),3),.9); s=np.asarray(fl2.resize((900,420)).convert('L')); yy,xx=np.mgrid[0:H,0:W].astype('float32'); dx,dy=xx-560,yy-440; rr=np.hypot(dx,dy); th=np.arctan2(dy,dx)
    f=cv2.remap(s,((np.abs(th)/3.1416)*860+20).astype('float32'),(400-rr*1.02+30*np.sin(th*7)).astype('float32'),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT).astype(float); f=f/np.percentile(f,97); w=np.clip(1.25-rr/330,0,1); v=(255*(f*.75+.45)*w).clip(0,255).astype('uint8')
    o=ImageOps.colorize(Image.fromarray(v),(0,0,0),(255,250,200),mid=(235,90,8),midpoint=115); return glowdraw(SC(SC(b,o),radial(560,440,620,(200,80,15),1.7)),rays(),9,2)
@art('Billent')
def _():
    m=WK('Billent').convert('RGB'); b=grade(crop(m,.5,.5,.72),1.25,1.12); return SC(tint(b,(120,45,10),.14),radial(560,560,420,(190,60,10),1.6))
@art('Gable')
def _(): b=grade(crop(WK('Fire_Spirit').convert('RGB'),.5,.47,.85),1.35,1.15); return SC(tint(b,(140,50,15),.2),flames(fl,300,1.5))
@art('Red Demon')
def _():
    b=grade(bl(crop(fr('g2_movie203/0081',88,150),.5,.5,1),5),1.05,1.1); im=WK('Kf2-demon-lord-render').convert('RGBA'); a=im.getchannel('A'); g=ImageOps.colorize(ImageOps.autocontrast(im.convert('L')),(38,2,2),(255,150,110),mid=(190,28,16)); g.putalpha(a); g.save('wiki/_reddemon.png'); return SC(fig(b,'_reddemon',.5,1.02,1.0,(255,200,160),b=1.25,flip=True),fire_l(fl,300,1.2))
@art('Randalf VIII')
def _():
    b=grade(bl(crop(F('g1_movie000/0117'),.5,.35,.75),4),.75,1.1,.9); m0=WK('King_s_Field_manual_-_Randalf_VIII_render').convert('RGB'); L=m0.convert('L').point(lambda v:0 if v<22 else 255).filter(ImageFilter.MedianFilter(5)); im=m0.convert('RGBA'); im.putalpha(L); im.save('wiki/_randalf.png'); f=fig(b,'_randalf',.5,1.03,1.0,(255,215,170),b=1.0,glow=(170,70,20),shadow=False); f=Image.blend(b,f,.86); return SC(f,fire_l(fl2,330,1.2))
# green
A['Grave Pot']=lambda: fig(tint(grade(bl(crop(F('g1_movie010/0084'),.35,.5,1),3),.8),(110,140,30),.15),'Kf3-twoheaded-gravepot-render',.5,1.0,.95,(245,250,200),b=1.05)
A['Stool']=lambda: fig(grade(bl(crop(F('g2_movie000/0226'),.3,.8,.6),4),.9,1.05),'Kf3-stool-render',.5,.98,.9,(250,250,225),b=1.0)
@art('Earth Heal')
def _():
    b=grade(crop(F('g2_movie000/0226'),.32,.78,.5),1.0,1.1); r=np.random.default_rng(9); z=NEW(); d=ImageDraw.Draw(z)
    for i in range(170): u,v,k=r.normal(550,210),r.uniform(80,880),r.uniform(1,5); d.ellipse((u-k,v-k,u+k,v+k),fill=(190,255,140))
    x=Image.new('L',(W,H)); ImageDraw.Draw(x).polygon([(380,900),(440,0),(680,0),(760,900)],fill=130); return glowdraw(SC(b,ImageOps.colorize(x.filter(ImageFilter.GaussianBlur(50)),(0,0,0),(120,230,80))),z,10,2)
A['Baltail']=lambda: fig(grade(bl(crop(F('g2_movie000/0081'),.35,.5,.9),2),1.1),'Kf2-baltail-render',.5,.93,.86,(245,250,220),b=1.45,shadow=False)
A['Mogle']=lambda: fig(grade(bl(crop(F('g2_movie202/0003'),.55,.55,.9),2),1.9),'Kf2-mogle-render',.5,1.0,.9,(225,250,215),b=1.35)
# focus
@art('Day of the Seal')
def _(): return grade(crop(F('g1_movie010/0057'),.5,.55,.9),1.15,1.15,1.1)
item('Dragon Tree Leaf','g2_movie000/0226',(.3,.8,.6),'KF1-dragon-tree-leaf',(90,150,40),h=.74,b=1.0)
item('Blood Stone','g1_movie000/0229',(.5,.2,.4),'Kf3-item-blood-stone',(170,25,25),(255,225,215),b=1.5)
item('Light Crystal','g1_movie010/0120',(.5,.45,.9),'KF2-light-crystal',(190,180,130),h=.74)
item('Water Crystal','g1_movie000/0025',(.5,.8,.4),'KF2-water-crystal',(30,110,190),(225,245,255))
item('Wind Crystal','g1_movie000/0018',(.5,.5,.8),'KF2-wind-crystal',(40,140,100),(225,255,240),h=.6,b=1.25)
item('Dark Crystal','g1_movie011/0005',(.4,.5,1),'KF2-dark-crystal',(110,60,160),(225,215,255),h=.78,b=1.7)
item('Fire Crystal','g2_movie202/0022',(.5,.5,1),'KF2-fire-crystal',(200,80,15),h=.7)
item('Earth Crystal','g2_movie211/0047',(.5,.4,.8),'KF2-earth-crystal',(150,110,30),h=.76,b=1.2)
@art('Dragon Crystal')
def _():
    b=grade(bl(crop(F('g2_movie212/0026'),.5,.5,1),5),.6); z=fig(b,'KF2-dragon-crystal',.5,.9,.76,(255,250,235),b=1.15,glow=(170,140,70),shadow=False); return SC(z,radial(550,450,330,(110,100,40),1.4))

@art('Watts Virgil')
def _():
    b=grade(crop(F('g1_movie000/0170'),.75,.62,.75),1.15,1.1); b=fig(b,'Kf1-watts-virgil-render',.47,.99,.62,(255,215,180),b=1.0,rot=22); return SC(b,radial(60,120,620,(120,60,20),1.6))
@art('Wind Cutter')
def _():
    b=grade(crop(F('g2_movie000/0081'),.4,.45,.85),.62,1.2,.6); b=tint(b,(40,80,120),.28); z=NEW()
    for (cx,cy,r,a,th,v) in((250,1130,820,-70,34,255),(180,1180,700,-66,20,150),(120,1230,590,-62,12,90)):
        m=Image.new('L',(W,H)); d=ImageDraw.Draw(m); n=60; o=[];i=[]
        for k in range(n+1): t=np.radians(a-42+84*k/n); q=np.sin(np.pi*k/n)**.8; o.append((cx+np.cos(t)*(r+th*q),cy+np.sin(t)*(r+th*q))); i.append((cx+np.cos(t)*(r-th*q*.5),cy+np.sin(t)*(r-th*q*.5)))
        d.polygon(o+i[::-1],fill=v); trail=NEW()
        for s_ in range(1,26): trail=ImageChops.lighter(trail,ImageOps.colorize(ImageChops.offset(m,-9*s_,int(6.5*s_)).point(lambda p,s_=s_:int(p*.42*(1-s_/26))),(0,0,0),(140,200,235)))
        z=ImageChops.lighter(z,ImageChops.lighter(trail.filter(ImageFilter.GaussianBlur(4)),ImageOps.colorize(m,(0,0,0),(235,252,255))))
    return glowdraw(b,z,20,1,1.4)
@art('Elrus')
def _(): return grade(crop(WK('Kf3-elrus-location').convert('RGB'),.72,.76,.42),1.35,1.1)
@art('Haze')
def _():
    b=grade(tint(crop(F('g1_movie011/0005'),.45,.55,.9),(70,130,120),.4),.75,1.3); b=fig(b,'Kf3-death-fighter-render',.28,1.0,.74,(150,210,190),b=.8); b=fig(b,'Kf3-crannel-render',.72,1.0,.7,(150,210,190),b=.8,flip=True)
    n=Image.fromarray(np.random.default_rng(3).integers(0,255,(8,7),dtype='uint8')).resize((W,H),Image.BICUBIC); n2=Image.fromarray(np.random.default_rng(8).integers(0,255,(26,16),dtype='uint8')).resize((W,H),Image.BICUBIC); m=Image.blend(n,n2,.45).point(lambda v:int(min(205,max(0,(v-85)*1.7)))); return Image.composite(NEW((160,205,180)),b,m)
@art('Undead Tunneller')
def _():
    b=grade(crop(F('g1_movie010/0084'),.3,.45,.9),.62,1.2,.8); b=SC(b,radial(560,640,420,(70,30,110),1.5)); f=fig(b,'Kf3-skeleton-render',.52,1.5,1.28,(215,205,240),b=.95,shadow=False); g=grade(crop(F('g1_movie010/0084'),.3,.45,.9),.42,1.2,.8); m=Image.new('L',(W,H)); d=ImageDraw.Draw(m); p=[(0,H)]; r=np.random.default_rng(3)
    for x in range(0,W+1,22): p.append((x,775-95*np.exp(-((x-570)/210)**2)+r.integers(-9,9)))
    d.polygon(p+[(W,H)],fill=255); return Image.composite(g,f,m.filter(ImageFilter.GaussianBlur(4)))
@art('Curse')
def _():
    b=grade(crop(F('g1_movie011/0075'),.565,.5,.55),.85,1.6,.4); b=tint(b,(80,20,110),.2); r=np.random.default_rng(12); z=NEW(); d=ImageDraw.Draw(z)
    for q in range(16):
        x,y,ph=r.uniform(300,820),r.uniform(760,900),r.uniform(0,6); L=r.uniform(260,640); d.line([(x+(560-x)*t*.45+np.sin(ph+t*9)*34*t,y-L*t) for t in np.linspace(0,1,40)],fill=(95,35,130),width=int(r.integers(3,8)))
    return SC(SC(b,z.filter(ImageFilter.GaussianBlur(16)).point(lambda v:min(255,v*2))),z.filter(ImageFilter.GaussianBlur(5)))

@art('Ivil Napaja')
def _():
    b=grade(bl(crop(F('g2_movie210/0107'),.5,.35,.75),4),.8); b=fig(b,"KF2-seath_s-sword",.76,.93,.86,(225,245,255),glow=(60,140,170),shadow=False,b=1.2,flip=True); return fig(b,'Kf2-cellfy-foss-render',.36,1.03,1.0,(220,240,250),b=1.25,glow=(40,80,95),shadow=False,box=(0,0,1,.62))
@art('High-Elf Artisan')
def _():
    b=grade(bl(crop(F('g2_movie210/0004'),.2,.55,.9),4),.75); b=fig(b,'Kf3-leon-shore-render',.6,1.02,1.0,(235,240,250),b=1.1,glow=(60,100,125),shadow=False,box=(0,0,1,.55)); return fig(b,"KF2-seath_s-helm",.24,.95,.42,(225,245,255),b=1.25,glow=(70,130,160),shadow=False)
if __name__=='__main__':
    only=sys.argv[1:] or list(A)
    for n in only: finish(A[n]().convert('RGB'),n)
    S=Image.new('RGB',(6*320,-(-len(only)//6)*284)); D=ImageDraw.Draw(S)
    for i,n in enumerate(only): S.paste(Image.open(f'art/{n}.png').resize((316,258)),(i%6*320,i//6*284)); D.text((i%6*320+4,i//6*284+262),n,fill='white')
    S.save('iso/sheets/art3.jpg',quality=88); print(len(only))
