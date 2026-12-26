exec(open('/home/claude/kfs/comp8.py').read().split("@art('Homing Flash')")[0]); A={}
hallfire=lambda:SC(tint(grade(bl(crop(WK('Kf3-crooked-demon-attack').convert('RGB'),.99,.45,.36),3),1.0),(70,20,5),.3),radial(550,900,700,(110,40,8),1.5))
RR('Virulent',red,'Kf3-virulent-render',.5,.95,.9,(255,205,165),b=1.2,shadow=False,glow=(140,45,10))
@art('Thedeks Flame Spirit')
def _(): b=grade(crop(WK('Fire_Spirit').convert('RGB'),.5,.47,.85),1.45,1.15); b=tint(b,(130,60,15),.12); r=rg(5); z=NEW(); d=ImageDraw.Draw(z); [d.ellipse((x-k,y-k,x+k,y+k),fill=(255,int(120+90*q),40)) for x,y,k,q in ((560+r.normal(0,46)*(1+t*3),640+t*330,46*(1-t*.45)*r.uniform(.4,1),r.uniform(0,1)) for t in np.linspace(0,1,26))]; return SC(SC(b,z.filter(ImageFilter.GaussianBlur(34))),z.filter(ImageFilter.GaussianBlur(9)))
RR('Gable',hallfire,'Kf3-graine-render',.5,.96,.9,(255,215,175),b=1.05,shadow=False,glow=(110,40,10))
@art('Cable')
def _():
    b=grade(crop(WK('Kf2-coliseum-monster-statue4').convert('RGB'),.8,.38,.72),1.35,1.12); b=tint(b,(150,60,15),.24); return SC(SC(b,fire_l(fl2,230,1.2)),radial(640,430,480,(60,22,4),1.7))
def hallway(seed=0,dark=1.0):
    im=np.asarray(WK('Kf3-crooked-demon-attack').convert('RGB')); h,w=im.shape[:2]; T=im[int(h*.1):int(h*.6),int(w*.81):int(w*.99)].copy(); T=np.concatenate([T,T[:,::-1]],1); T=np.concatenate([T,T[::-1]],0); th,tw=T.shape[:2]
    yy,xx=np.mgrid[0:H,0:W].astype('float32'); dx,dy=(xx-550)/620,(yy-400)/620; a=np.where(np.abs(dx)<1e-4,1e-4,dx); tx=1.25/np.abs(a); ty=np.where(dy>0,.95,1.35)/np.maximum(np.abs(dy),1e-4); z=np.minimum(tx,ty); wall=tx<ty; u=np.where(wall,z*.55,dx*z*.55+3); v=np.where(wall,dy*z*.55+3,z*.55); S_=cv2.remap(T,((u*tw*.55)%(tw-1)).astype('float32'),((v*th*.55)%(th-1)).astype('float32'),cv2.INTER_LINEAR).astype(float); fog=np.exp(-z*.17)*1.25*dark; S_*=(fog*np.where(wall,1,np.where(dy>0,.8,.6)))[...,None]; return Image.fromarray(S_.clip(0,255).astype('uint8'))
def flame_at(z,x,y,k):
    d=ImageDraw.Draw(z); d.polygon([(x,y-190*k),(x+34*k,y-75*k),(x+24*k,y),(x-24*k,y),(x-34*k,y-75*k)],fill=(255,150,40)); d.polygon([(x,y-120*k),(x+17*k,y-50*k),(x,y-3),(x-17*k,y-50*k)],fill=(255,250,200))
@art('Wind Candlestick')
def _():
    b=hallway(1,.8); tx=grade(tint(stone,(150,120,80),.4),1.3,1.4); prof=[(262,96),(280,120),(300,60),(340,34),(420,26),(470,44),(500,58),(530,44),(580,24),(700,24),(745,46),(770,62),(795,46),(830,60),(868,150),(900,190)]
    yy,xx=np.mgrid[0:H,0:W].astype(float); w=np.interp(np.arange(H),[p[0] for p in prof],[p[1] for p in prof],left=0)[:,None]; q=(xx-550)/np.maximum(w,1); m=(np.abs(q)<1)&(yy>=262); L=np.clip(.28+1.0*np.sqrt(np.clip(1-q*q,0,1))*np.clip(.65-q*.55,0,1.3),0,1.5); col=(np.asarray(tx).astype(float)*L[...,None]).clip(0,255); a=np.asarray(Image.fromarray((m*255).astype('uint8')).filter(ImageFilter.GaussianBlur(1.4))).astype(float)[...,None]/255; b=Image.fromarray((np.asarray(b)*(1-a)+col*a).astype('uint8')); z=NEW(); d=ImageDraw.Draw(z)
    d.polygon([(550,8),(592,96),(628,170),(616,236),(580,268),(520,268),(484,236),(472,170),(516,110)],fill=(255,140,30)); d.polygon([(552,80),(580,150),(588,215),(550,262),(512,215),(522,150)],fill=(255,240,170)); z=z.filter(ImageFilter.GaussianBlur(9)); b=SC(SC(b,z.filter(ImageFilter.GaussianBlur(70)).point(lambda v:min(255,v*4))),z); d=ImageDraw.Draw(b)
    for sg in(-1,1): d.polygon([(550+sg*10,196),(550+sg*40,176),(550+sg*36,204),(550+sg*16,212)],fill=(110,20,4))
    ws=NEW(); d=ImageDraw.Draw(ws)
    for k in range(6): d.arc((60-k*30,300+k*66,1040+k*30,470+k*66),185+k*4,352-k*5,fill=(95,150,150),width=5)
    return SC(b,ws.filter(ImageFilter.GaussianBlur(5)))
@art('Harvines Sacred Flame')
def _():
    b=grade(bl(crop(WK('Kf3-crooked-demon-attack').convert('RGB'),.99,.45,.36),2),.8); im=WK('Kf2-coliseum-interior-throne').convert('RGB'); iw,ih=im.size; t=im.crop((int(iw*.255),int(ih*.0),int(iw*.345),int(ih*.285))); t=t.resize((int(t.width*900/t.height*1.0),900),Image.LANCZOS); a=np.asarray(t).astype(int); q=((a[...,0]>120)&(a[...,0]>a[...,2]+50)); lay=NEW(); lay.paste(Image.fromarray((a*q[...,None]).astype('uint8')),((W-t.width)//2,0)); full=b
    f=fire_l(fl2,900,1.9); m=Image.new('L',(W,H)); d=ImageDraw.Draw(m); d.polygon([(550,20),(640,170),(740,330),(760,520),(690,690),(410,690),(340,520),(370,320),(470,180)],fill=255); m=m.filter(ImageFilter.GaussianBlur(26)); fl0=Image.composite(f,NEW(),m); core=Image.new('L',(W,H)); d=ImageDraw.Draw(core); d.polygon([(550,130),(625,320),(660,500),(610,670),(490,670),(440,500),(480,320)],fill=230); cr=ImageOps.colorize(core.filter(ImageFilter.GaussianBlur(24)),(0,0,0),(255,246,190),mid=(240,120,20),midpoint=120); b=SC(SC(SC(b,fl0.filter(ImageFilter.GaussianBlur(50)).point(lambda v:min(255,v*2))),fl0),cr)
    m=Image.new('L',(W,H)); d=ImageDraw.Draw(m); d.polygon([(330,660),(770,660),(690,800),(410,800)],fill=255); d.ellipse((330,630,770,700),fill=255); d.polygon([(500,795),(600,795),(660,900),(440,900)],fill=255); tx=grade(tint(stone,(120,90,60),.4),.9,1.4); mm=m.filter(ImageFilter.GaussianBlur(1.5)); h=np.asarray(m.filter(ImageFilter.GaussianBlur(16))).astype(float); gy,gx=np.gradient(h); L=np.clip(.6+(gy*.10)+gx*.03,.12,1.7); b=Image.composite(Image.fromarray((np.asarray(tx)*L[...,None]).clip(0,255).astype('uint8')),b,mm); e=Image.new('L',(W,H)); ImageDraw.Draw(e).ellipse((370,640,730,690),fill=255); return SC(b,ImageOps.colorize(e.filter(ImageFilter.GaussianBlur(9)),(0,0,0),(255,215,120)))
@art('Raffy Foss')
def _(): return fig(grade(bl(crop(WK('Kf1-basque-crize-barracks').convert('RGB'),.35,.5,.8),4),1.1),'Kf2-raffy-foss-render',.5,1.03,1.0,(255,235,205),b=1.3,box=(0,0,1,.92))
@art('Priscilla Gomez')
def _():
    b=grade(bl(crop(F('g2_movie000/0226'),.3,.8,.6),4),1.15,1.05); b=fig(b,'Kf3-mantrap-render',.87,.88,.46,(245,250,220),b=.95); b=fig(b,'Kf3-log-stalker-render',.1,.86,.6,(225,235,205),b=.8); b=fig(b,'Kf3-priscilla-gomez-render',.52,.98,.86,(255,250,235),b=1.15); r=rg(9); d=ImageDraw.Draw(b)
    for i in range(60):
        x,y=r.uniform(0,W),r.uniform(800,893); c=[(235,90,90),(245,215,90),(235,235,245),(170,110,220)][int(r.integers(0,4))]; d.line((x,y,x+r.uniform(-4,4),y+30),fill=(50,95,40),width=3); [d.ellipse((x+np.cos(a)*7-5,y+np.sin(a)*7-5,x+np.cos(a)*7+5,y+np.sin(a)*7+5),fill=c) for a in np.linspace(0,5,5)]; d.ellipse((x-4,y-4,x+4,y+4),fill=(250,230,120))
    return b
A['Maze Temple of Orladin']=lambda: grade(crop(WK('Kf3-dragon-king-tree-location').convert('RGB'),.55,.5,1),1.6,1.08,1.05)
@art('Guyras Dimension')
def _():
    b=grade(crop(WK('Kf2-guyra-fight-front').convert('RGB'),.9,.62,.72),1.7,1.05); z=NEW(); d=ImageDraw.Draw(z); x,y,s=330,430,120; P=[(x,y-s),(x+s,y-s*.55),(x+s,y+s*.55),(x,y+s),(x-s,y+s*.55),(x-s,y-s*.55)]; d.polygon(P,fill=(70,20,120)); d.polygon([P[0],P[1],(x,y-s*.1),P[5]],fill=(150,70,220)); d.polygon([P[5],(x,y-s*.1),P[3],P[4]],fill=(95,35,160)); 
    for a,c in((P[5],(x,y-s*.1)),(P[1],(x,y-s*.1)),(P[3],(x,y-s*.1))): d.line((a,c),fill=(225,170,255),width=4)
    d.line(P+P[:1],fill=(225,170,255),width=4); m=z.convert('L').point(lambda v:255 if v>8 else 0); b=Image.composite(z,b,m.point(lambda v:int(v*.88))); return SC(b,SC(z.filter(ImageFilter.GaussianBlur(38)).point(lambda v:min(255,v*2)),radial(330,430,330,(70,25,110),1.7)))
@art('Palace of the Wind')
def _():
    b=hallway(0,1.15); z=NEW(); d=ImageDraw.Draw(b)
    for zz in(1.35,2.1,3.4,5.6):
        k=1/zz
        for sg in(-1,1):
            x=550+sg*.92*620*k; y0=400+.95*620*k; y1=400-.12*620*k; w=30*k
            d.polygon([(x-w*2.4,y0),(x+w*2.4,y0),(x+w*.6,y0-w*2.5),(x+w*.6,y1+w*2),(x+w*2,y1),(x-w*2,y1),(x-w*.6,y1+w*2),(x-w*.6,y0-w*2.5)],fill=tuple(int(c*min(1,k+.25)) for c in (104,84,58))); flame_at(z,x,y1+2,k*.85)
    z=z.filter(ImageFilter.GaussianBlur(3)); b=SC(SC(b,z.filter(ImageFilter.GaussianBlur(44)).point(lambda v:min(255,v*3))),z); w=NEW(); d=ImageDraw.Draw(w); r=rg(11)
    for i in range(46): a,R0=r.uniform(0,360),r.uniform(90,620); d.arc((550-R0,400-R0*.72,550+R0,400+R0*.72),a,a+r.uniform(16,60),fill=(120,190,185),width=int(r.integers(2,6)))
    b=SC(b,w.filter(ImageFilter.GaussianBlur(3)).point(lambda v:int(v*.55))); return SC(b,radial(550,400,170,(130,210,200),1.4))
@art('Bitt')
def _():
    im=WK('Kf2-guyra-fight-front').convert('RGB'); b=grade(crop(im,.35,.5,1),.95,1.1); iw,ih=im.size; cx,cy=BX; q=im.crop((int(cx*iw-BR),int(cy*ih-BR),int(cx*iw+BR),int(cy*ih+BR))).resize((640,640),Image.LANCZOS); m=q.convert('L').point(lambda v:0 if v<BT else 255).filter(ImageFilter.MedianFilter(9)).filter(ImageFilter.GaussianBlur(3)); q=grade(q,1.7,1.15,1.1); b=bl(b,4); g=NEW(); g.paste(ImageOps.colorize(m,(0,0,0),(120,85,20)),(230,130)); b=SC(b,g.filter(ImageFilter.GaussianBlur(50))); z=NEW(); d=ImageDraw.Draw(z); r=rg(6)
    for k in range(12):
        a0=k*.5236; P=[(550+np.cos(a0+t*1.5)*(330+430*t),450+np.sin(a0+t*1.5)*(300+390*t)) for t in np.linspace(0,1,40)]
        for i in range(39): d.line(P[i:i+2],fill=tuple(int(c*(1-i/42)) for c in ((120,190,255),(220,130,255),(255,190,110))[k%3]),width=max(1,9-i//5))
    b=glowdraw(b,z,14,2,2); lay=b.copy(); lay.paste(q,(230,130)); full=Image.new('L',(W,H)); full.paste(m,(230,130)); return Image.composite(lay,b,full)
BX=(.724,.145); BR=48; BT=26
if __name__=='__main__':
    only=sys.argv[1:] or list(A)
    for n in only: finish(A[n]().convert('RGB'),n)
    S=Image.new('RGB',(5*384,-(-len(only)//5)*336)); D=ImageDraw.Draw(S)
    for i,n in enumerate(only): S.paste(Image.open(f'art/{n}.png').resize((380,311)),(i%5*384,i//5*336)); D.text((i%5*384+4,i//5*336+315),n,fill='white')
    S.save('iso/sheets/art9.jpg',quality=88); print(len(only))
