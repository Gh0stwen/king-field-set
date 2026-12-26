src=open('/home/claude/kfs/comp6.py').read(); exec(src.split('# white')[0].replace("import sys","import sys"))
def bgf(f,cx,cy,h,blur=3,b=1,c=1.1,s=1,t=None,ta=.25):
    def g():
        x=crop(fr(f,88,150) if f=='g2_movie203/0081' else F(f),cx,cy,h) if '/' in f else crop(WK(f).convert('RGB'),cx,cy,h)
        x=grade(bl(x,blur),b,c,s); return tint(x,t,ta) if t else x
    return g
def RR(n,bg,r,cx=.5,by=1.02,h=.98,light=(240,240,235),b=1.2,c=1.1,**k): A[n]=lambda: fig(bg(),r,cx,by,h,light,b=b,c=c,**k)
def recolor(r,out,lo,mid,hi,mp=110):
    im=WK(r).convert('RGBA'); a=im.getchannel('A'); L=ImageOps.autocontrast(im.convert('L'),mask=a.point(lambda v:255 if v>128 else 0)); g=ImageOps.colorize(L,lo,hi,mid=mid,midpoint=mp); g.putalpha(a); g.save(f'wiki/{out}.png'); return out
def mask_dark(name,out,thr=22):
    m0=WK(name).convert('RGB'); L=m0.convert('L').point(lambda v:0 if v<thr else 255).filter(ImageFilter.MedianFilter(5)); im=m0.convert('RGBA'); im.putalpha(L); im.save(f'wiki/{out}.png'); return out
church=bgf('g2_movie212/0004',.4,.45,.95,4,.85); pillar=bgf('g2_movie210/0004',.2,.5,.95,3,.8); hall=bgf('g1_movie000/0117',.5,.33,.68,4,.75); cave=bgf('g1_movie000/0277',.5,.5,1,3,1.4); graves=bgf('g1_movie010/0084',.35,.5,1,3,.7,1.1,.8); red=bgf('g2_movie203/0081',.5,.5,1,5,1.05); wood=bgf('g2_movie000/0226',.3,.8,.6,4,.95); cliff=bgf('g2_movie211/0047',.45,.4,.75,3,1.05); field=bgf('g2_movie000/0081',.35,.55,.9,2,.95); ruin=bgf('g2_movie202/0003',.5,.5,1,2,1.8); mist=bgf('g1_movie011/0005',.5,.5,.95,2,.85); dusk=bgf('g2_movie212/0026',.5,.5,1,3,.85); stonew=lambda:grade(bl(stone,3),1.0); teal=bgf('g2_movie210/0107',.5,.35,.75,4,.8)
# white
@art('Noel Forester')
def _():
    b=grade(crop(WK('Kf3-lake-noel-waterfall').convert('RGB'),.45,.5,.9),1.3,1.05); b=fig(bl(b,2),'Kf3-toni-gomez-render',.5,1.02,.97,(255,245,235),b=1.25,glow=(120,130,150)); return b
RR('Zul Arifin',lambda:grade(bl(crop(WK('Kf3-lake-noel-bridge-switch').convert('RGB'),.6,.55,.9),2),1.25),'Kf3-zul-arifin-render',light=(225,240,255),b=1.35,glow=(50,100,150))
RR('Bishop',church,'Kf2-fai-fadlin-render',light=(255,245,220),glow=(110,95,50))
@art('Rally Kelvim')
def _(): return fig(cave(),mask_dark('King_s_Field_manual_-_Rally_Kelvim_render','_rally'),.5,1.04,1.0,(235,240,255),b=1.05,glow=(80,90,130))
RR('Earnest Clyde',field,'Kf2-clyde-render',.5,1.0,.95,(250,240,220),b=1.3)
RR('Nola Bagil',ruin,'Kf2-nola-bagil-render',light=(255,235,220),b=1.3)
RR('Yvette Bince',church,'Kf3-bince-render',light=(255,250,235),b=.95,glow=(100,90,60))
@art('Sal Estrada')
def _():
    b=fig(grade(bl(stone,2),.75),'Kf3-estrada-render',.5,1.0,.88,(235,235,245),b=1.25); z=Image.new('RGBA',(W,H)); d=ImageDraw.Draw(z)
    for x in range(60,W,175): d.rectangle((x+9,0,x+38,H),fill=(0,0,0,110)); d.rectangle((x,0,x+27,H),fill=(34,32,34,255)); d.rectangle((x+3,0,x+8,H),fill=(120,116,112,255))
    d.rectangle((0,120,W,146),fill=(34,32,34,255)); d.rectangle((0,122,W,128),fill=(110,106,102,255)); return Image.alpha_composite(b.convert('RGBA'),z)
RR('Gatekeeper',hall,'Kf3-gatekeeper-render',light=(225,235,255),b=1.35,glow=(60,80,130))
RR('Living Statue',pillar,'Kf1-living-statue-render',light=(230,240,255),b=1.3)
RR('Lua Stone',ruin,'Kf3-lua-stone-render',light=(255,240,215),b=1.25)
# blue
@art('Ichrius')
def _(): b=fig(teal(),'Kf3-ichrius-key-render',.5,.72,.7,(230,245,255),b=1.1,glow=(80,170,190),shadow=False); b=Image.blend(b,bl(b,4),.6); return fig(b,'Kf3-johnson-render',.5,1.03,.98,(225,240,255),b=1.25,glow=(30,70,90))
RR('Calmathar',bgf('g1_movie000/0025',.5,.8,.4,3,.9),'Kf3-steppenbach-render',light=(225,240,255),b=1.5,glow=(60,100,130))
RR('Meryl',lambda:grade(bl(crop(WK('Kf2-meryl-termite-nest').convert('RGB'),.6,.5,.9),3),1.2),'Kf2-meryl-render',light=(225,225,255),b=1.35,glow=(70,50,130),box=(0,0,1,.72))
RR('Karen Shore',lambda:tint(wood(),(40,70,110),.25),'Kf2-karen-shore-render',.5,1.0,.97,(245,240,235),b=1.25)
@art('Raymire')
def _():
    im=WK('Kf3-raymire-render').convert('RGBA'); bb=im.getchannel('A').getbbox(); a=im.getchannel('A'); w,h=bb[2]-bb[0],bb[3]-bb[1]; m=Image.new('L',im.size); ImageDraw.Draw(m).polygon([(bb[0]+int(w*x),bb[1]+int(h*y)) for x,y in((.18,.36),(.27,.33),(.38,.35),(.41,.42),(.36,.53),(.34,.6),(.19,.6),(.19,.5))],fill=255)
    sc=im.crop((bb[0]+int(w*.42),bb[1]+int(h*.72),bb[0]+int(w*.60),bb[1]+int(h*.84))).convert('RGB').resize((int(w*.3),int(h*.3)),Image.LANCZOS); lay=Image.new('RGB',im.size,(40,70,60)); lay.paste(grade(sc,.95),(bb[0]+int(w*.15),bb[1]+int(h*.32))); rgb=Image.composite(lay,im.convert('RGB'),m.filter(ImageFilter.GaussianBlur(1.2))); rgb.putalpha(a); rgb.save('wiki/_raymire.png')
    return fig(tint(cave(),(20,70,110),.35),'_raymire',.5,1.0,.96,(200,235,255),b=1.35,glow=(20,60,90))
RR('Polaris',lambda:grade(bl(crop(WK('Kf3-ice-field-forest').convert('RGB'),.6,.55,.95),2),1.15),'Kf3-polaris-render',light=(210,235,255),b=1.35,glow=(50,100,150))
RR('Crooked Demon',lambda:tint(cave(),(20,90,90),.3),'Kf3-crooked-demon-render',light=(215,250,245),b=1.15)
# black
A['Reinhardt II']=lambda: grade(crop(WK('Kf1-reinhardt2').convert('RGB'),.52,.6,.72),1.25,1.1)
@art("Reinhardts Black Knight")
def _(): return eye(eye(fig(tint(grade(graves(),.75),(40,20,50),.3),recolor('Kf3-death-knight-render','_bk',(4,4,8),(38,36,48),(165,165,190)),.5,1.03,1.0,(200,200,235),b=1.0,glow=(70,30,60)),0,-90,(0,0,0)),0,-90,(0,0,0))
@art('Demon Lord')
def _():
    b=tint(grade(crop(F('g1_movie000/0018'),.5,.5,.95),.45,1.3,.6),(30,5,40),.35); z=NEW(); d=ImageDraw.Draw(z); r=np.random.default_rng(3)
    for x0 in(170,930):
        x,y=x0,0; p=[(x,y)]
        while y<560: x+=int(r.integers(-50,50)); y+=int(r.integers(25,70)); p.append((x,y))
        d.line(p,fill=(200,190,255),width=5)
    return fig(glowdraw(b,z,18,2),'Kf2-demon-lord-render',.5,1.02,1.02,(225,210,245),b=1.45,glow=(70,40,100))
@art('Blood Demon')
def _():
    b=tint(grade(bl(crop(F('g1_movie000/0117'),.5,.33,.68),5),.35,1.2,.5),(50,0,0),.4); b=fig(b,'Kf3-blood-demon-body-render',.5,1.0,.52,(255,200,190),b=.95,shadow=False,glow=(120,0,0)); return fig(b,'Kf3-blood-demon-head-render',.5,.76,.66,(255,215,205),b=1.0,shadow=False,glow=(150,10,10))
RR('Death Knight',lambda:tint(hall(),(40,40,70),.3),'Kf3-death-knight-render',light=(230,235,255),b=1.15,flip=True)
@art('Gill Baccas')
def _(): return fig(tint(cave(),(60,40,20),.2),mask_dark('King_s_Field_manual_-_Gill_Baccas_render','_gill',26),.5,1.02,.92,(255,235,205),b=1.15)
A['Soldier of Necron']=lambda: tint(grade(crop(F('g1_movie000/0135'),.18,.42,.8),1.0,1.25,.55),(90,10,60),.2)
RR('Skull Demon',lambda:tint(graves(),(70,30,50),.3),'Kf1-skull-demon-render',.5,1.0,.95,(240,230,215),b=1.25)
@art('Wall Ghost')
def _(): w=grade(crop(WK('Kf3-sal-estrada-location').convert('RGB'),.15,.5,.8),1.0,1.1,.7); f=fig(w,'Kf3-wall-ghost-render',.5,1.0,.95,(220,245,240),b=1.15,glow=(50,110,100),shadow=False); return Image.blend(w,f,.82)
@art('Phantom')
def _(): b=grade(crop(F('g1_movie010/0084'),.35,.5,1),.5,1.2,.7); return Image.blend(b,fig(b,'Kf1-phantom-render',.5,.97,.88,(190,205,255),b=1.8,glow=(50,50,190),shadow=False),.72)
# red
A['Shaddam']=lambda: grade(crop(F('g2_movie212/0054'),.64,.24,.47),1.25,1.12,1.15)
RR('DragoMaster',lambda:fig(fig(red(),'Kf3-dragonewt-render',.17,.95,.66,(255,190,150),b=.8),'Kf3-dragonewt-render',.84,.95,.66,(255,190,150),b=.8,flip=True),recolor('Kf3-dragonewt-render','_dm',(24,6,4),(170,50,20),(255,225,130)),.5,1.03,1.0,(255,225,190),b=1.1,glow=(140,50,10))
RR('Skeleton of the Giant',lambda:grade(crop(F('g1_movie000/0277'),.32,.5,1),1.25,1.1),recolor('Kf3-skeleton-render','_gs',(16,12,12),(92,78,70),(225,205,180)),.62,1.42,1.45,(255,225,190),b=1.0,shadow=False,glow=(70,40,20))
RR('Jens Stensland',red,'Kf3-stensland-render',.5,1.03,1.0,(255,220,180),b=1.2,box=(0,0,1,.8))
RR('Heinz Ruhart',lambda:grade(bl(crop(WK('Kf1-heinz-ruhart-dialogue').convert('RGB'),.2,.5,.9),2),1.4),'Kf2-heinz-ruhart',.5,1.03,.98,(245,240,235),b=1.0,shadow=False)
RR('Alchemine',red,'Kf3-alchemine-render',.5,1.0,.95,(255,225,190),b=1.2)
RR('Lizard Man',cave,'Kf1-lizardman-render',light=(255,235,205),b=1.25)
RR('Garan Lizard',cliff,'Kf3-garan-lizard-render',light=(255,235,210),b=1.35)
A['Garan Tess']=lambda: grade(crop(WK('Kf3-garan-tess-attacks').convert('RGB'),.42,.5,.95),1.25,1.08)
RR('Reik',dusk,'Kf3-reik-render',.5,.98,.95,(255,230,200),b=1.3,shadow=False)
# green
RR('Ungrund',lambda:fig(stonew(),'Kf3-clay-golem-render',.8,.98,.85,(220,225,190),b=.75),'Kf3-licht-render',.4,1.03,.95,(245,245,225),b=1.15)
RR('John Creel',lambda:grade(bl(crop(WK('Kf3-wind-palace-entrance').convert('RGB'),.55,.5,.95),1.5),1.2),'Kf3-creel-render',.3,1.0,.92,(245,245,225),b=1.3)
RR('Shell Dragon',cliff,'Kf3-shell-dragon-render',.5,.98,.86,(240,245,220),b=1.25)
RR('Hedge Spider',lambda:tint(cave(),(70,90,40),.2),'Kf1-hedgespider-render',.5,.97,.88,(240,245,205),b=1.6)
RR('Withered Reaper',graves,'Kf1-reaper-render',.5,1.0,.96,(245,240,215),b=1.15)
RR('S-Knight',stonew,'Kf2-snail-render',.5,.97,.82,(245,245,220),b=1.35)
RR('Red Eye',lambda:grade(wood(),.7),'Kf3-redeye-render',.5,.97,.92,(230,235,240),b=1.35)
RR('Hell Worm',cliff,'Kf3-hell-worm-render',.5,.9,.72,(255,235,215),b=1.25)
RR('Scorpion',field,'Kf1-scorpion-render',.5,.98,.95,(255,240,215),b=1.2)
RR('Viper',lambda:tint(wood(),(80,100,30),.12),'Kf1-viper-render',.52,.92,.62,(245,250,215),b=1.25)
# gold
A['Orladin the Great Archmage']=lambda: SC(fig(tint(grade(bl(crop(WK('Kf3-orladin-dialogue').convert('RGB'),.15,.4,.7),3),1.0),(60,40,90),.25),'Kf3-orladin-render',.5,1.02,1.0,(255,245,235),b=1.2,glow=(120,100,150)),radial(550,170,480,(70,60,95),1.8))
@art('King Harvine')
def _():
    b=tint(grade(crop(F('g1_movie000/0086'),.5,.42,.85),1.0,1.25,.8),(40,120,150),.26); z=NEW(); d=ImageDraw.Draw(z)
    for k in range(7): y=520+k*62; d.arc((90-k*22,y-150,1010+k*22,y+110),200,350-k*4,fill=(120,190,205),width=9)
    return SC(b,z.filter(ImageFilter.GaussianBlur(9)))
# artifacts
@art('Bitt')
def _():
    b=grade(crop(F('g2_movie210/0107'),.5,.35,.75),.55,1.2); s=np.asarray(b); yy,xx=np.mgrid[0:H,0:W].astype('float32'); dx,dy=xx-W*.5,(yy-H*.48); r=np.hypot(dx,dy); th=np.arctan2(dy,dx)+2.4*np.exp(-r/300); b=Image.fromarray(cv2.remap(s,(W*.5+r*np.cos(th)).astype('float32'),(H*.48+r*np.sin(th)).astype('float32'),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT))
    return fig(b,recolor('Kf3-virulent-render','_bitt',(10,10,18),(80,80,105),(225,230,250)),.5,.86,.72,(215,225,255),b=1.05,glow=(90,120,200),shadow=False)
STEEL=((8,10,14),(92,104,118),(240,246,255))
@art('Mecha-Demon Lord')
def _(): return fig(tint(grade(crop(WK('Kf1-guyra-floor-5').convert('RGB'),.5,.4,.8),1.1),(40,30,60),.2),recolor('Kf2-demon-lord-render','_mdl',*STEEL),.5,1.02,1.02,(225,235,255),b=1.0,glow=(150,40,40))
@art('Mecha-Reik')
def _(): return fig(mist(),recolor('Kf3-reik-render','_mr',*STEEL),.5,.98,.95,(225,235,255),b=1.0,shadow=False,glow=(60,80,120))
@art('Mecha-Termite')
def _(): return fig(cave(),recolor('Kf2-termite-render','_mt',*STEEL),.5,.94,.74,(230,235,250),b=1.05,glow=(60,70,100))
RR('Copper Knight',hall,'Kf2-copper-knight-render',light=(255,215,170),b=1.3,glow=(110,60,20))
RR('Promeus Golem',cave,'Kf3-promeus-golem-render',light=(225,235,255),b=2.0,c=1.25,glow=(50,60,90))
# tokens
RR('Golem',stonew,'Kf3-clay-golem-render',light=(245,240,210),b=1.35)
@art('One-Eyed Giant')
def _(): return eye(beast(red(),'cyclops',860,120,30,(30,12,8),(235,140,70),tex=stone,texa=.4,rimw=16),550,-90,(0,0,0))

@art("Reinhardts Black Knight")
def _():
    f=fig(tint(grade(graves(),.9),(70,15,30),.35),recolor('Kf3-death-knight-render','_bk',(2,2,4),(14,13,19),(118,112,138)),.5,1.03,1.02,(190,175,215),b=1.0,glow=(170,30,40),amt=.3); return eye(eye(f,604,92,(255,40,30),6),628,94,(255,40,30),6)
@art('Soldier of Necron')
def _():
    b=tint(grade(hall(),.8),(60,10,60),.3); z=NEW(); d=ImageDraw.Draw(z)
    for x0,x1,y1 in((470,395,250),(505,480,120),(560,560,110),(600,640,170),(640,690,330)): d.line((x0,0,x1,y1),fill=(210,60,220),width=4)
    return fig(glowdraw(b,z,14,2),recolor('Kf3-imperial-guard-render','_son',(10,6,14),(72,58,84),(215,205,230)),.5,1.02,.98,(235,215,250),b=1.1,glow=(80,20,90))
RR('Heinz Ruhart',cave,'Kf2-heinz-ruhart',.5,1.03,.98,(245,240,235),b=1.0,shadow=False)
A['Orladin the Great Archmage']=lambda: SC(fig(tint(cave(),(70,40,110),.4),'Kf3-orladin-render',.5,1.02,1.0,(255,245,235),b=1.25,glow=(120,100,160)),radial(560,150,480,(75,65,100),1.8))
RR('Hell Worm',cliff,'Kf3-hell-worm-render',.5,.86,.6,(255,235,215),b=1.25)
RR('Yvette Bince',lambda:grade(church(),.55),'Kf3-bince-render',light=(255,250,240),b=1.0,glow=(120,110,80))
RR('Polaris',lambda:grade(bl(crop(WK('Kf3-ice-field-forest').convert('RGB'),.6,.55,.95),3),.6),'Kf3-polaris-render',light=(210,240,255),b=1.75,c=1.2,glow=(60,140,210))
RR('One-Eyed Giant',lambda:grade(red(),.8),'Kf3-garan-tess-render',.5,1.45,1.42,(255,205,170),b=1.1,shadow=False,glow=(130,50,15))

@art('Skull Master')
def _():
    b=tint(grade(graves(),.6),(40,10,80),.38)
    for x,y,h,f in((.12,.95,.5,False),(.88,.95,.5,True),(.29,.86,.36,False),(.72,.86,.36,True)): b=fig(b,'Kf3-skeleton-render',x,y,h,(150,130,210),b=.6,flip=f)
    pf=ImageOps.colorize(flames(fl2,760,1.5).convert('L'),(0,0,0),(225,190,255),mid=(95,25,170),midpoint=100); b=SC(b,pf)
    im=WK('Kf2-skeleton-render').convert('RGBA'); a=im.getchannel('A'); g=ImageOps.colorize(ImageOps.autocontrast(im.convert('L'),mask=a.point(lambda v:255 if v>128 else 0)),(18,10,28),(255,244,220),mid=(140,112,130),midpoint=105); g.putalpha(a); g.save('wiki/_smaster.png')
    b=fig(b,'_smaster',.5,1.04,.98,(235,215,255),b=1.05,glow=(110,30,190),shadow=False,box=(0,0,1,.5)); return SC(b,ImageOps.colorize(ImageOps.mirror(flames(fl,300,1.4)).convert('L'),(0,0,0),(225,190,255),mid=(95,25,170),midpoint=105))
RR('Garan Tess',cliff,'Kf3-risty-render',.5,1.03,1.0,(255,235,210),b=1.2)
A['Dragomaster']=A['DragoMaster']; A['Snail Knight']=A['S-Knight']
if __name__=='__main__':
    only=sys.argv[1:] or list(A)
    for n in only: finish(A[n]().convert('RGB'),n)
    for p in range(0,len(only),30):
        q=only[p:p+30]; S=Image.new('RGB',(6*320,-(-len(q)//6)*284)); D=ImageDraw.Draw(S)
        for i,n in enumerate(q): S.paste(Image.open(f'art/{n}.png').resize((316,258)),(i%6*320,i//6*284)); D.text((i%6*320+4,i//6*284+262),n,fill='white')
        S.save(f'iso/sheets/art7_{p//30}.jpg',quality=88)
    print(len(only))
