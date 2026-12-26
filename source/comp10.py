_s=open('/home/claude/kfs/comp9.py').read(); exec(_s.split("RR('Virulent'")[0]); exec(_s[_s.index("def hallway"):_s.index("@art('Wind Candlestick')")]); A={}
def IT(n,bg,r,glow,h=.74,rot=0,light=(255,250,240),cx=.5,by=None,fx=None,**k):
    def f():
        b=bg() if callable(bg) else bg; b=fig(b,r,cx,by or .5+h/2,h,light,glow=glow,shadow=False,rot=rot,**({'b':1.15,'c':1.1}|k)); return fx(b) if fx else b
    A[n]=f
def zfx(draw,r=16,k=2,crisp=1.3):
    def f(b): z=NEW(); draw(ImageDraw.Draw(z)); return glowdraw(b,z,r,k,crisp)
    return f
IT('Figure of Seath',lambda:grade(bl(crop(WK('Kf2-olfe-grave').convert('RGB'),.3,.5,.9),3),1.0),'KF2-figure-of-seath',(120,170,190),.86,light=(230,245,255),b=1.35)
IT('Ichrius Key',lambda:grade(bl(crop(WK('Kf3-throne-of-ichrius-location').convert('RGB'),.3,.5,.9),3),1.15),'Kf3-ichrius-key-render',(200,170,70),.8,b=1.3)
def plume(d):
    r=rg(4)
    for i in range(130): a,q=r.uniform(0,6.283),r.uniform(120,470); x,y=550+np.cos(a)*q*.9,450+np.sin(a)*q*.85; k=r.uniform(1,5); d.ellipse((x-k,y-k,x+k,y+k),fill=(210,235,255))
IT('Seaths Plume',lambda:grade(bl(crop(F('g1_movie000/0025'),.5,.82,.36),3),.75,1.1),'KF2-seath_s-plume',(140,190,230),.9,rot=-24,light=(240,248,255),b=1.35,fx=zfx(plume))
def helmbolts(d):
    r=rg(8)
    for x1,y1 in((40,120),(20,470),(110,840),(420,880)): bolt(d,(440,420),(x1,y1),r,24,6,(255,245,190)); bolt(d,(440,420),(x1+60,y1+30),r,30,3,(255,225,140))
IT('Lightning Helm',lambda:grade(crop(F('g1_movie000/0018'),.5,.5,.95),.5,1.2,.6),'KF2-lightning-helm',(150,130,70),.74,cx=.62,b=1.2,fx=zfx(helmbolts,18,3))
def fang(d):
    for (x,y) in((190,140),(420,70),(110,390)):
        d.ellipse((x-24,y-24,x+24,y+24),fill=(255,252,225)); [d.line((x,y,x+np.cos(a)*66,y+np.sin(a)*66),fill=(255,240,180),width=4) for a in np.linspace(0,6.283,9)[:-1]]
        for t in np.linspace(0,1,30): X=x+(560-x)*t; Y=y+(420-y)*t+np.sin(t*3.14)*40; k=7*(1-t); d.ellipse((X-k,Y-k,X+k,Y+k),fill=tuple(int(c*(1-t)) for c in (255,240,180)))
IT('Triple Fang',graves,'KF1-triple-fang',(140,130,90),.82,cx=.6,b=1.1,fx=zfx(fang,20,3))
IT('Arbalest',lambda:fig(grade(wood(),.85),"KF2-elf_s-bolt",.17,.96,.55,(245,245,225),b=1.2,shadow=False,rot=20),'KF2-arbalest',(110,120,70),.56,cx=.53,by=.74,b=1.35)
def notes(d):
    for k in range(9): d.arc((-120+k*24,520-k*52,1220-k*24,900-k*52),198,342,fill=tuple(int(c*(.45+.05*k)) for c in (150,235,220)),width=7)
IT('Harvines Flute',lambda:hallway(0,1.0),'KF2-harvine_s-flute',(60,150,130),.42,by=.62,b=1.4,fx=zfx(notes,16,1,3))
def cupw(d):
    r=rg(6)
    for i in range(200): t=r.uniform(0,1); s=r.choice([-1,1]); x=550+s*(150+t*210*r.uniform(.4,1)); y=205+t*t*640+r.uniform(-20,20); L=r.uniform(12,50); d.line((x,y,x+s*8,y+L),fill=(lambda q:(int(150*q),int(215*q),int(245*q)))(r.uniform(.35,1)),width=int(r.integers(2,6)))
IT('Dragon Cup',lambda:grade(bl(crop(WK('Kf3-garan-fountain').convert('RGB'),.55,.6,.8),5),.85),'KF1-dragon-cup',(170,150,50),.76,b=1.35,fx=zfx(cupw,10,1,1.8))
IT('Seaths Armor',teal,'KF2-seath_s-armor',(70,140,160),.84,light=(225,242,255),b=1.35)
IT('Moon Stone',lambda:SC(grade(bl(crop(WK('Kf3-lake-noel-entrance').convert('RGB'),.7,.4,.7),3),1.2),radial(550,430,430,(70,85,120),1.5)),'KF2-moon-stone',(170,185,230),.7,rot=-18,light=(240,245,255),b=1.2)
def shade(b):
    z=NEW(); d=ImageDraw.Draw(z); r=rg(2)
    for i in range(16): x=r.uniform(160,940); d.line([(x+np.sin(t*7+i)*30*t,890-t*r.uniform(300,640)) for t in np.linspace(0,1,30)],fill=(80,30,120),width=int(r.integers(4,12)))
    return SC(b,z.filter(ImageFilter.GaussianBlur(9)))
IT('Shadow Blade',lambda:shade(tint(grade(hall(),.45),(20,6,40),.4)),'KF1-shadow-blade',(110,30,70),.92,b=1.25)
def frost(d):
    r=rg(3)
    for i in range(60):
        x,y=r.uniform(20,1080),r.uniform(20,880); s=r.uniform(4,17); [d.line((x-np.cos(a)*s,y-np.sin(a)*s,x+np.cos(a)*s,y+np.sin(a)*s),fill=(215,240,255),width=2) for a in(0,1.047,2.094)]
IT('Ice Blade',lambda:grade(bl(crop(WK('Kf3-ice-field-forest').convert('RGB'),.6,.55,.95),4),.8),'KF2-ice-blade',(110,170,220),.92,light=(225,242,255),b=1.35,fx=zfx(frost,8,2))
IT('Flame Sword',lambda:SC(grade(red(),.7),fire_l(fl2,420,1.3)),'KF2-flame-sword',(230,90,20),.92,b=1.25)
IT('Phantom Rod',lambda:grade(bl(crop(WK('Kf3-elven-ruins-teleport').convert('RGB'),.5,.5,.95),2),1.1),'KF2-phantom-rod',(170,50,190),.9,b=1.25,fx=lambda b:SC(b,radial(430,120,300,(150,50,180),1.8)))
if __name__=='__main__':
    only=sys.argv[1:] or list(A)
    for n in only: finish(A[n]().convert('RGB'),n)
    S=Image.new('RGB',(5*384,-(-len(only)//5)*336)); D=ImageDraw.Draw(S)
    for i,n in enumerate(only): S.paste(Image.open(f'art/{n}.png').resize((380,311)),(i%5*384,i//5*336)); D.text((i%5*384+4,i//5*336+315),n,fill='white')
    S.save('iso/sheets/art10.jpg',quality=88); print(len(only))
