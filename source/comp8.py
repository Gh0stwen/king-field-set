exec(open('/home/claude/kfs/comp7.py').read().split('# white\n')[0])
A={}
rg=lambda s:np.random.default_rng(s)
def bolt(d,p0,p1,r,j,w,col):
    p=[p0]; n=12
    for k in range(1,n): t=k/n; p.append((p0[0]+(p1[0]-p0[0])*t+r.normal(0,j),p0[1]+(p1[1]-p0[1])*t+r.normal(0,j)))
    d.line(p+[p1],fill=col,width=w)
def noise(seed,sizes,ws):
    a=sum(np.asarray(Image.fromarray(rg(seed+i).integers(0,255,s,dtype='uint8')).resize((W,H),Image.BICUBIC)).astype(float)*w for i,(s,w) in enumerate(zip(sizes,ws))); return a/sum(ws)
@art('Homing Flash')
def _():
    b=fig(grade(graves(),.7),'Kf3-crannel-render',.8,1.0,.72,(255,245,210),b=.75,flip=True); z=NEW(); d=ImageDraw.Draw(z); r=rg(3)
    for k,(x1,y1) in enumerate(((760,300),(840,420),(700,520),(880,620),(780,720))):
        P=[(-40,H*.5+(k-2)*50),(260,y1-420+k*210),(x1,y1)]; q=[((1-t)**2*P[0][0]+2*t*(1-t)*P[1][0]+t*t*P[2][0],(1-t)**2*P[0][1]+2*t*(1-t)*P[1][1]+t*t*P[2][1]) for t in np.linspace(0,1,60)]
        for i in range(59): d.line(q[i:i+2],fill=tuple(int(c*(i/59)**1.5) for c in (255,236,165)),width=3+i//9)
        d.ellipse((x1-26,y1-26,x1+26,y1+26),fill=(255,250,225))
        for a in range(8): d.line((x1,y1,x1+np.cos(a*.785)*70,y1+np.sin(a*.785)*70),fill=(255,240,180),width=4)
    return glowdraw(b,z,22,3,1.2)
@art('Healing')
def _():
    b=grade(crop(F('g2_movie210/0004'),.5,.55,.8),.72,1.2); z=NEW(); d=ImageDraw.Draw(z); r=rg(8)
    for i in range(150): x,y,k=HX+r.normal(0,120),r.uniform(60,880),r.uniform(1,6); d.ellipse((x-k,y-k,x+k,y+k),fill=(200,240,255))
    for y in(800,640,470): d.arc((HX-185,y-44,HX+185,y+44),15,165,fill=(150,225,250),width=5)
    q=Image.new('L',(W,H)); ImageDraw.Draw(q).polygon([(HX-70,0),(HX+70,0),(HX+200,H),(HX-200,H)],fill=95); return glowdraw(SC(b,ImageOps.colorize(q.filter(ImageFilter.GaussianBlur(45)),(0,0,0),(150,225,240))),z,16,3)
HX=690
@art('Light')
def _():
    b=grade(crop(F('g1_movie000/0277'),.5,.5,1),.85,1.3,.7); b=fig(b,'Kf1-phantom-render',.17,.95,.5,(80,90,160),b=.7,shadow=False); b=fig(b,'Kf1-phantom-render',.86,.98,.58,(80,90,160),b=.7,shadow=False,flip=True); z=NEW(); d=ImageDraw.Draw(z)
    for a in np.linspace(0,6.283,40)[:-1]: d.polygon([(540,410),(540+np.cos(a-.018)*620,410+np.sin(a-.018)*620),(540+np.cos(a+.018)*620,410+np.sin(a+.018)*620)],fill=(120,112,80))
    z=z.filter(ImageFilter.GaussianBlur(14)); return SC(SC(SC(b,z),radial(540,410,560,(255,240,190),2.4)),radial(540,410,130,(255,255,245),.8))
@art('Resist Fire')
def _():
    b=grade(red(),.9); b=fig(b,'Kf3-veyrac-render',.5,1.02,.94,(200,230,255),b=1.15,shadow=False); f=fire_l(fl2,760,1.5); m=Image.new('L',(W,H),255); ImageDraw.Draw(m).ellipse((270,10,830,1010),fill=0); b=SC(b,Image.composite(f,NEW(),m.filter(ImageFilter.GaussianBlur(26)))); z=NEW(); d=ImageDraw.Draw(z); d.ellipse((270,10,830,1010),outline=(120,205,255),width=9); d.arc((300,40,800,980),190,260,fill=(210,240,255),width=8); return SC(glowdraw(b,z,24,3,2),radial(550,500,430,(15,45,75),1))
@art('Dispoison')
def _():
    b=grade(crop(F('g1_movie011/0005'),.5,.6,.8),.75,1.2); b=fig(b,'Kf3-airon-green-render',.5,1.0,.86,(225,245,255),b=1.2,glow=(50,110,150)); z=NEW(); d=ImageDraw.Draw(z); r=rg(4)
    for i in range(150): x,y,k=r.uniform(180,930),r.uniform(10,880),r.uniform(2,8); q=(150,60,190) if abs(x-550)>250 else (170,235,255); d.ellipse((x-k,y-k,x+k,y+k),outline=q,width=2)
    n=noise(5,[(6,8),(22,28)],[.6,.4]); xx=np.abs(np.mgrid[0:H,0:W][1]-550); m=np.clip((n-95)*1.7,0,170)*np.clip((xx-190)/260,0,1); b=Image.composite(NEW((86,34,104)),b,Image.fromarray(m.astype('uint8'))); return glowdraw(b,z,10,2)
@art('Hovering Ice Storm')
def _():
    b=fig(grade(cliff(),.65),'Kf1-lizardman-render',.5,1.02,.86,(170,205,255),b=.85); n=noise(9,[(7,9),(26,34)],[.55,.45]); yy,xx=np.mgrid[0:H,0:W]; e=np.clip(1-np.hypot((xx-550)/520,(yy-430)/430),0,1)**.6; b=Image.composite(NEW((190,222,245)),b,Image.fromarray((np.clip((n-88)*2,0,190)*e).astype('uint8'))); z=NEW(); d=ImageDraw.Draw(z); r=rg(12)
    for i in range(70):
        a,q=r.uniform(0,6.283),r.uniform(150,480); x,y=550+np.cos(a)*q,430+np.sin(a)*q*.8; s=r.uniform(8,30); t=a+1.4; c=(np.cos(t)*s,np.sin(t)*s); d.polygon([(x-c[0],y-c[1]),(x-c[1]*.22,y+c[0]*.22),(x+c[0],y+c[1]),(x+c[1]*.22,y-c[0]*.22)],fill=(225,245,255))
    return glowdraw(b,z,9,2,.8)
@art('Falling Water')
def _():
    b=grade(crop(F('g2_movie202/0022'),.5,.5,1),.8,1.1); b=SC(b,Image.composite(fire_l(fl,560,1.4),NEW(),Image.linear_gradient('L').rotate(90).resize((W,H)).point(lambda v:max(0,min(255,int((150-v)*2.4)))))); z=NEW(); d=ImageDraw.Draw(z); r=rg(6)
    for i in range(520):
        t=r.uniform(0,1); s=r.normal(0,1); x0,y0=1120,60; x=x0-t*860; y=y0+t*t*640+s*(20+95*t); L=r.uniform(20,90); dx,dy=-860,1280*t; m=np.hypot(dx,dy); d.line((x,y,x+dx/m*L,y+dy/m*L),fill=(lambda q:(int(120*q),int(190*q),int(240*q)))(r.uniform(.25,.9)),width=int(r.integers(4,13)))
    for i in range(260): a,q=r.uniform(-3.1,.2),abs(r.normal(0,150)); x,y=250+np.cos(a)*q,745+np.sin(a)*q; k=r.uniform(1,7); d.ellipse((x-k,y-k,x+k,y+k),fill=(210,240,255))
    b=Image.composite(NEW((14,60,120)),b,z.convert('L').filter(ImageFilter.GaussianBlur(18)).point(lambda v:min(190,v*2))); n=radial(250,745,330,(190,210,225),1.5); return SC(glowdraw(b,z,12,1,3),n)
@art('Missile Shield')
def _():
    b=fig(grade(crop(F('g1_movie000/0025'),.5,.82,.36),.75,1.1),'Kf3-mccain-render',.4,1.02,.94,(225,240,255),b=1.1); z=NEW(); d=ImageDraw.Draw(z)
    for k in range(6): d.arc((40-k*5,-80+k*14,800+k*7,1000-k*14),-62,62,fill=tuple(int(c*(1-k*.14)) for c in (150,230,225)),width=8-k)
    b=glowdraw(b,z,20,2,2.5); d=ImageDraw.Draw(b); r=rg(2)
    for y,t,o in((160,.24,0),(330,-.12,1),(520,.1,0),(690,-.25,1),(800,.15,0)):
        x=845+o*55; c,s=np.cos(t),np.sin(t); d.line((x,y,x+230*c,y+230*s),fill=(74,52,34),width=8); d.polygon([(x-30*c,y-30*s),(x+6*c-10*s,y+6*s+10*c),(x+6*c+10*s,y+6*s-10*c)],fill=(200,205,215)); 
        for q in(185,200,215,230): d.line((x+q*c,y+q*s,x+q*c+18*c-16*s,y+q*s+18*s+16*c),fill=(205,200,190),width=3); d.line((x+q*c,y+q*s,x+q*c+18*c+16*s,y+q*s+18*s-16*c),fill=(205,200,190),width=3)
    return b
@art('Warped Tornado')
def _():
    b=np.asarray(grade(crop(F('g1_movie011/0005'),.5,.4,.9),.75,1.25)).copy(); yy,xx=np.mgrid[0:H,0:W].astype('float32'); cx=550+60*np.sin(yy/170); w=40+(1-yy/H)**1.4*400; u=(xx-cx)/w; inside=np.abs(u)<1; ph=np.arcsin(np.clip(u,-1,1)); T=noise(20,[(34,4),(100,7)],[.55,.45]).astype('float32'); s=cv2.remap(T,(550+ph*170).astype('float32'),(yy*.95+ph*62+20).astype('float32'),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT); L=np.clip((s-70)*1.9,0,255)*(.45+.55*np.sqrt(np.clip(1-u*u,0,1))); col=np.stack([L*.80,L*.92,L*1.0],-1).clip(0,255); a=np.clip((1-np.abs(u))*5,0,1)[...,None]*.88; b=(b*(1-a)+col*a).astype('uint8'); b=Image.fromarray(b); z=NEW(); d=ImageDraw.Draw(z); r=rg(7)
    b=fig(b,'Kf3-virulent-render',.84,.36,.2,(200,220,240),b=.8,shadow=False,rot=30); b=fig(b,'Kf1-skeleton-render',.17,.5,.3,(200,220,240),b=.8,shadow=False,rot=70); b=fig(b,'Kf3-stool-render',.76,.78,.2,(200,220,240),b=.8,shadow=False,rot=-40)
    for i in range(170): y=r.uniform(40,880); q=40+(1-y/H)**1.4*400; x=550+60*np.sin(y/170)+r.uniform(-1.5,1.5)*q; L=r.uniform(8,46); d.line((x,y,x+L,y-L*.12),fill=(190,210,225),width=2)
    return SC(b,z.filter(ImageFilter.GaussianBlur(1)))
@art('Paralysis')
def _():
    b=fig(tint(grade(graves(),.6),(40,20,70),.35),'Kf3-garan-lizard-render',.5,1.02,.96,(200,190,235),b=.95); z=NEW(); d=ImageDraw.Draw(z); r=rg(15)
    for k in range(5):
        y=190+k*150; rx=230-abs(k-2)*22
        for q in(0,1): 
            P=[(550+np.cos(t)*(rx+r.normal(0,9)),y+np.sin(t)*42+r.normal(0,8)) for t in np.linspace(0,np.pi,26)]; d.line(P,fill=(205,150,255) if q else (245,225,255),width=5-q*2)
    for k in range(7): bolt(d,(550+r.uniform(-180,180),r.uniform(130,400)),(550+r.uniform(-210,210),r.uniform(480,860)),r,16,3,(200,140,255))
    return glowdraw(b,z,16,3,1.2)
@art('Utter Darkness')
def _():
    b=fig(tint(grade(crop(F('g1_movie000/0277'),.5,.6,.9),.6,1.2),(30,0,30),.35),'Kf3-shreve-render',.5,.93,.66,(215,190,190),b=.95); z=NEW(); d=ImageDraw.Draw(z); r=rg(21); m=Image.new('L',(W,H)); dm=ImageDraw.Draw(m)
    dm.ellipse((160,690,940,960),fill=255)
    for x0,x1,y1 in((210,430,330),(330,500,560),(890,680,300),(770,610,520),(550,560,640),(260,380,480),(850,730,470)):
        P=[((1-t)**2*x0+2*t*(1-t)*(x0+(x0-x1)*.7)+t*t*x1,(1-t)**2*850+2*t*(1-t)*(y1+120)+t*t*y1) for t in np.linspace(0,1,34)]
        for i,(x,y) in enumerate(P): k=34*(1-i/38); dm.ellipse((x-k,y-k,x+k,y+k),fill=255)
        for f in(-.6,0,.6): dm.line((x1,y1,x1+(1 if x1<550 else -1)*34*np.cos(f),y1+34*np.sin(f)-14),fill=255,width=9)
    e=ImageChops.subtract(m.filter(ImageFilter.GaussianBlur(9)),m); b=Image.composite(NEW((6,2,8)),b,m.filter(ImageFilter.GaussianBlur(2.5))); b=SC(b,ImageOps.colorize(e.point(lambda v:min(255,v*2)),(0,0,0),(190,20,50))); return eye(eye(b,505,835,(255,30,30),13),600,835,(255,30,30),13)
@art('Thedeks Flame')
def _():
    b=grade(red(),.5); full=Image.new('L',(W,H)); d=ImageDraw.Draw(full)
    def feather(x0,y0,ang,L,w,bend,f=255):
        P=[];Q=[]
        for t in np.linspace(0,1,26):
            a=ang+bend*t; x=x0+np.cos(a)*L*t; y=y0+np.sin(a)*L*t; ww=w*np.sin(np.pi*min(1,t*.9+.1))**.7*(1-t*.35); P.append((x-np.sin(a)*ww,y+np.cos(a)*ww)); Q.append((x+np.sin(a)*ww,y-np.cos(a)*ww))
        d.polygon(P+Q[::-1],fill=f)
    for sg in(1,-1):
        for k in range(9):
            t=k/8; ax,ay=560+sg*(50+215*t),430-150*np.sin(t*2.2); a=(-1.15+t*.25+1.15*(1-t)) if 0 else (.95-1.75*t); a=a if sg>0 else np.pi-a; feather(ax,ay,a,270+130*np.sin(t*2.4),21,-.45*sg)
        feather(560,440,(-.62 if sg>0 else np.pi+.62),330,44,-.35*sg)
    for k in range(-3,4): feather(560,590,np.pi/2+k*.2,300-abs(k)*22,17,k*.16)
    d.ellipse((495,360,625,650),fill=255); d.polygon([(520,400),(600,400),(588,250),(548,238)],fill=255); d.ellipse((530,205,612,280),fill=255); d.polygon([(600,226),(672,250),(604,264)],fill=255)
    for k in range(3): feather(560,215,-2.0-k*.3,85,8,-.3)
    n=np.asarray(ImageOps.autocontrast(flames(fl2,900,1.8).convert('L'))).astype(float); g=np.asarray(full.filter(ImageFilter.GaussianBlur(4))).astype(float)/255; rim=np.asarray(ImageChops.subtract(full,full.filter(ImageFilter.GaussianBlur(16)))).astype(float); v=np.clip(g*(95+n*.45)+rim*.75,0,255).astype('uint8'); o=ImageOps.colorize(Image.fromarray(v),(0,0,0),(255,250,205),mid=(238,96,12),midpoint=122); lay=o
    for k in range(1,16): lay=ImageChops.lighter(lay,ImageChops.offset(o,0,13*k).point(lambda p,k=k:int(p*.4*(1-k/16))))
    z=NEW(); d2=ImageDraw.Draw(z); r=rg(31)
    for i in range(170): x,y,k=r.uniform(0,W),r.uniform(0,H),r.uniform(1,5); d2.ellipse((x-k,y-k,x+k,y+k),fill=(255,175,60))
    b=SC(SC(SC(b,lay.filter(ImageFilter.GaussianBlur(34))),lay.filter(ImageFilter.GaussianBlur(14))),o); b=eye(b,578,238,(255,255,255),5); return SC(glowdraw(b,z,14,3),fire_l(fl,260,1.3))
def rock(b,cx,cy,rad,seed,lit=(1.25,1.1,.95),dark=.35):
    yy,xx=np.mgrid[0:H,0:W].astype(float); dx,dy=(xx-cx)/rad,(yy-cy)/rad; th=np.arctan2(dy,dx); r=rg(seed); e=1+sum(r.normal(0,.075/k**.9)*np.cos(k*th+r.uniform(0,6)) for k in range(2,9)); q=np.hypot(dx,dy)/e; z=np.sqrt(np.clip(1-q*q,0,1)); N=noise(seed+50,[(9,11),(26,32),(110,134)],[.62,.3,.08]); gy,gx=np.gradient(N); L=np.clip(-dx*.5-dy*.65+z*.55+(-gx-gy)*.11,0,1.3)*(1-dark)+dark*.45; t=(N[...,None]/128*.45+.55)*np.array([118,104,86]); col=t*L[...,None]*np.array(lit); a=np.clip((1-q)*rad/3,0,1)[...,None]; return Image.fromarray((np.asarray(b)*(1-a)+col.clip(0,255)*a).astype('uint8'))
@art('Stone')
def _():
    b=fig(grade(cliff(),.95),'Kf3-guard-render',.17,1.0,.6,(230,235,205),b=.75,shadow=True); s=np.asarray(b); k=np.zeros((61,61),'float32'); cv2.line(k,(0,36),(60,24),1,3); b=Image.fromarray(cv2.filter2D(s,-1,k/k.sum())) if 0 else b; b=rock(b,640,430,285,5,(1.35,1.25,1.05)); z=NEW(); d=ImageDraw.Draw(z); r=rg(5)
    for i in range(38): y=r.uniform(190,670); x=900+r.uniform(0,60); d.line((x,y,x+r.uniform(60,230),y+r.uniform(-8,12)),fill=(110,110,95),width=int(r.integers(2,6)))
    for i in range(9): b=rock(b,r.uniform(780,1080),r.uniform(130,820),r.uniform(12,36),60+i,(1.3,1.2,1))
    return SC(b,z.filter(ImageFilter.GaussianBlur(3)))
@art('Earth Wave')
def _():
    b=grade(crop(F('g2_movie202/0003'),.5,.6,.75),1.7,1.1); s=np.asarray(b); yy,xx=np.mgrid[0:H,0:W].astype('float32'); cx,cy=550,600; dx,dy=xx-cx,(yy-cy)*2.6; r=np.hypot(dx,dy); g=np.clip((yy-430)/160,0,1); amp=38*np.sin(r/34)*np.exp(-np.abs(r-430)/260)*g; s=cv2.remap(s,xx,yy+amp,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT); sh=(np.cos(r/34)*np.exp(-np.abs(r-430)/260)*g*62)[...,None]; b=Image.fromarray((s+sh*np.array([1,.95,.7])).clip(0,255).astype('uint8')); q=rg(4)
    for i in range(26):
        a=q.uniform(0,6.283); R0=q.uniform(400,560); x,y=cx+np.cos(a)*R0,cy+np.sin(a)*R0/2.6-q.uniform(20,190)*(.5+.5*np.sin(a)+.3); b=rock(b,x,y,q.uniform(12,44),90+i,(1.35,1.2,.95))
    b=fig(b,'Kf3-clay-golem-render',.5,.76,.5,(235,230,190),b=1.15); return SC(b,radial(550,640,430,(60,56,26),1.6))
@art('Meteor')
def _():
    b=tint(grade(crop(F('g2_movie212/0026'),.5,.6,.9),.65,1.3),(110,30,10),.25); lay=NEW()
    for i,(x,y,r0) in enumerate(((430,470,150),(850,250,82),(180,180,62),(760,690,66),(980,560,44))):
        f=NEW(); d=ImageDraw.Draw(f); q=rg(i)
        for k in range(160): t=q.uniform(0,1)**1.3; o=q.normal(0,r0*.42*(1-t*.75)); L=r0*5.2*t; X,Y=x+L*.78+o*.62,y-L*.62+o*.78; w=r0*.3*(1-t)+3; c=(255,int(210-150*t),int(110*(1-t)**2)); c=tuple(int(v*(1-t*.75)) for v in c); d.ellipse((X-w,Y-w,X+w,Y+w),fill=c)
        d.ellipse((x-r0*1.12,y-r0*1.12,x+r0*1.12,y+r0*1.12),fill=(255,150,40)); f=f.filter(ImageFilter.GaussianBlur(r0*.13)); b=SC(SC(b,f.filter(ImageFilter.GaussianBlur(30))),f); b=rock(b,x,y,r0,130+i,(1.7,.85,.5),.3)
    return SC(b,fire_l(fl2,230,1.2))
@art('Seaths Cursed Waters')
def _():
    b=grade(crop(F('g2_movie210/0107'),.5,.36,.7),.95,1.15); im=WK('KF2-figure-of-seath') ; b=fig(b,'KF2-figure-of-seath',.5,.62,.6,(235,248,255),b=1.25,glow=(90,190,210),shadow=False); z=NEW(); d=ImageDraw.Draw(z); r=rg(17)
    for k,(x1,b1) in enumerate(((60,-240),(370,-70),(730,70),(1040,240))):
        for j in range(120):
            o=r.normal(0,1); t0=r.uniform(0,.9); P=lambda t:(550+(x1-550)*t+b1*np.sin(np.pi*t)*.5+o*(8+42*t),520+430*t**1.5-90*np.sin(np.pi*t)*(1 if k in(1,2) else 1.7)); a,c=P(t0),P(t0+r.uniform(.05,.16)); d.line((a,c),fill=(lambda q:(int(170*q),int(225*q),int(250*q)))(r.uniform(.3,.95)),width=int(r.integers(3,10)))
    return SC(glowdraw(b,z,12,1,2.4),radial(550,470,420,(60,90,95),1.7))

def shot(n,k,cx,cy,h,b=1.3,c=1.08,s=1.05): A[n]=lambda: grade(crop(WK(k).convert('RGB'),cx,cy,h),b,c,s)
shot('Quist','Kf3-thomas-inn',.55,.55,.9,1.35)
shot('Ralugo','Kf3-hansen-inn',.52,.55,.95,1.35)
shot('Valley of Garan','Kf3-garan-entrance',.5,.5,.98,1.2)
shot('Lake Noel','Kf3-lake-noel-waterfall',.52,.55,.86,1.45)
shot('Garrison Barracks','Kf1-basque-crize-barracks',.5,.5,.95,1.75)
shot("Necrons Coliseum",'Kf2-coliseum-interior-throne',.55,.45,.88,1.6)
shot('Tree of the Dragon King','Kf3-dragon-king-tree-dialogue',.52,.5,.98,1.45)
@art('Underworld Prison')
def _():
    b=grade(crop(WK('Kf2-coliseum-interior-throne').convert('RGB'),.2,.45,.6),1.25,1.1); b=fig(b,'Kf2-skeleton-render',.66,.97,.56,(255,215,170),b=.8); z=Image.new('RGBA',(W,H)); d=ImageDraw.Draw(z)
    for x in range(40,W,150): d.rectangle((x+8,0,x+34,H),fill=(0,0,0,105)); d.rectangle((x,0,x+24,H),fill=(30,28,30,255)); d.rectangle((x+3,0,x+7,H),fill=(128,112,96,255))
    for y in(150,610): d.rectangle((0,y,W,y+24),fill=(30,28,30,255)); d.rectangle((0,y+3,W,y+7),fill=(118,104,90,255))
    return SC(Image.alpha_composite(b.convert('RGBA'),z).convert('RGB'),radial(120,170,420,(120,60,18),1.6))
@art('Passage of Death')
def _():
    b=tint(grade(crop(WK('Kf1-randalf8-graveyard').convert('RGB'),.5,.5,.95),1.0,1.25),(70,10,10),.28); g=fig(b,'Kf3-wall-ghost-render',.2,.86,.6,(200,235,230),b=1.0,glow=(40,80,75),shadow=False); b=Image.blend(b,g,.6); g=fig(b,'Kf3-wall-ghost-render',.83,.8,.46,(200,235,230),b=1.0,glow=(40,80,75),shadow=False,flip=True); b=Image.blend(b,g,.5); return b
@art('Mages Lighthouse')
def _():
    b=grade(crop(F('g2_movie210/0096'),.8,.24,.46),.5,1.35,.8); b=tint(b,(18,26,64),.35); z=NEW(); d=ImageDraw.Draw(z); x,y=LH; d.polygon([(x,y),(-60,y-190),(-60,y+30)],fill=(150,92,34)); d.polygon([(x,y),(1160,y-60),(1160,y+110)],fill=(120,72,26)); b=SC(b,z.filter(ImageFilter.GaussianBlur(26))); f=flames(fl2,900,1.7).resize((190,230)); e=Image.new('L',(190,230)); ImageDraw.Draw(e).ellipse((30,30,160,225),fill=255); lay=NEW(); lay.paste(ImageChops.multiply(ImageOps.colorize(f.convert('L'),(60,10,0),(255,245,180),mid=(240,110,20),midpoint=90),Image.merge('RGB',(e.filter(ImageFilter.GaussianBlur(16)),)*3)),(x-95,y-165)); return SC(SC(b,lay),radial(x,y-30,380,(255,150,50),2.2))
LH=(560,300)
A['Verdite Castle']=lambda: grade(crop(F('g1_movie000/0038'),.86,.3,.6),1.0,1.25,1.15)
@art('Termites Nest')
def _():
    b=grade(crop(WK('Kf2-sandler-amgun-termites').convert('RGB'),.02,.5,.95),1.35,1.15); b=fig(b,'Kf2-termite-render',.47,.5,.24,(255,215,160),b=1.0,flip=True); b=fig(b,'Kf2-termite-render',.2,.66,.36,(255,215,160),b=1.15); return fig(b,'Kf2-termite-render',.62,.97,.52,(255,225,175),b=1.4,flip=True)
if __name__=='__main__':
    only=sys.argv[1:] or list(A)
    for n in only: finish(A[n]().convert('RGB'),n)
    S=Image.new('RGB',(5*384,-(-len(only)//5)*336)); D=ImageDraw.Draw(S)
    for i,n in enumerate(only): S.paste(Image.open(f'art/{n}.png').resize((380,311)),(i%5*384,i//5*336)); D.text((i%5*384+4,i//5*336+315),n,fill='white')
    S.save('iso/sheets/art8.jpg',quality=88); print(len(only))
