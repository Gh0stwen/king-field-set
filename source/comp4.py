exec(open('/home/claude/kfs/comp3.py').read().split('# Thedek:')[0])
import json,io,cairosvg
IC=json.load(open('icons/package/icons.json'))['icons']
def icon(k,size):
    svg=f'<svg xmlns="http://www.w3.org/2000/svg" width="{size}" height="{size}" viewBox="0 0 512 512">{IC[k]["body"].replace("currentColor","#fff")}</svg>'
    return Image.open(io.BytesIO(cairosvg.svg2png(bytestring=svg.encode()))).getchannel('A')
def beast(bg,k,size,x,y,dark,rim,tex=None,flip=False,rot=0,rimw=9,texa=.5):
    m=icon(k,size); 
    if flip: m=ImageOps.mirror(m)
    if rot: m=m.rotate(rot,expand=True,resample=Image.BICUBIC)
    # roughen the clean edge so it sits in the painting
    n=np.asarray(Image.fromarray(rng.integers(0,255,(m.height//9+1,m.width//9+1),dtype='uint8')).resize(m.size,Image.BICUBIC)).astype(float)
    a=np.asarray(m.filter(ImageFilter.GaussianBlur(4))).astype(float); a=np.clip((a+(n-128)*.42-105)*6,0,255).astype('uint8'); m=Image.fromarray(a).filter(ImageFilter.GaussianBlur(1.2))
    h=np.asarray(m.filter(ImageFilter.GaussianBlur(rimw*2))).astype(float); gy,gx=np.gradient(h); L=np.clip(-(gy*.9)-(gx*.35),-6,6); L=(L-L.min())/(L.max()-L.min())
    d,r=np.array(dark,float),np.array(rim,float); t=np.clip((L-.52)*2.3,0,1)[...,None]; col=d+(r-d)*t
    if tex is not None: tx=np.asarray(tex.resize(m.size)).astype(float)/128; col=col*((1-texa)+texa*tx)
    lay=Image.new('RGB',(W,H)); lay.paste(Image.fromarray(col.clip(0,255).astype('uint8')),(x,y)); full=Image.new('L',(W,H)); full.paste(m,(x,y)); return Image.composite(lay,bg,full)
def fire_l(src,h,b,hi=(255,220,130),mid=(200,60,5),mp=95): return ImageOps.colorize(flames(src,h,b).convert('L'),(0,0,0),hi,mid=mid,midpoint=mp)
stone=crop(F('g2_movie211/0047'),.8,.4,.7)
def eye(im,x,y,c,r=7):
    e=Image.new('RGB',(W,H)); ImageDraw.Draw(e).ellipse((x-r,y-r*.7,x+r,y+r*.7),fill=c); return ImageChops.screen(ImageChops.screen(im,e.filter(ImageFilter.GaussianBlur(14)).point(lambda v:min(255,v*3))),e.filter(ImageFilter.GaussianBlur(1.5)))
if __name__=='__main__':
    # Thedek
    b=grade(bl(crop(fr('g2_movie203/0081',88,150),.55,.5,1),6),1.2,1.15,1.2); b=ImageChops.screen(b,fire_l(fl2,760,1.3)); 
    b=beast(b,'wyvern',430,640,40,(8,4,6),(190,70,20),flip=True); b=beast(b,'wyvern',760,40,110,(6,3,5),(255,120,40),rimw=12)
    b=ImageChops.screen(b,fire_l(ImageOps.mirror(fl),420,1.5)); finish(b,'Thedeks Summoning')
    # white
    finish(grade(crop(WK('Kf3-silviera-closeup').convert('RGB'),.5,.45,.98),1.9,1.05,.95),'David Silviera')
    j=WK('Juedds_Kross_manual').convert('RGB'); b=grade(bl(crop(F('g1_movie000/0277'),.25,.5,.8),6),1.3); jj=j.crop((0,0,319,300)).resize((int(319*3.05),int(300*3.05)),Image.LANCZOS); m=jj.convert('L').point(lambda v:0 if v<14 else 255).filter(ImageFilter.MedianFilter(7)).filter(ImageFilter.GaussianBlur(2)); lay=b.copy(); lay.paste(jj,(70,0),m); finish(lay,'Juedds Kross')
    b=grade(bl(crop(F('g1_movie010/0084'),.35,.5,1),3),.5,1.1,.6); b=fig(b,'Kf2-skeleton-render',.76,1.0,.8,(255,240,200),b=.9,flip=True)
    n=Image.new('RGB',(W,H)); d=ImageDraw.Draw(n)
    for x0,y0,x1,y1 in((-60,70,800,430),(-60,300,780,520),(-60,560,770,620),(60,-60,820,330),(-60,800,790,700)): d.line((x0,y0,x1,y1),fill=(255,246,205),width=7); d.polygon([(x1+34,y1+(y1-y0)*.04),(x1-20,y1-11),(x1-20,y1+11)],fill=(255,255,240))
    b=ImageChops.screen(b,n.filter(ImageFilter.GaussianBlur(24)).point(lambda v:min(255,v*4))); finish(ImageChops.screen(b,n.filter(ImageFilter.GaussianBlur(1.5))),'Light Needle')
    finish(grade(crop(F('g1_movie010/0006'),.5,.55,.9),.98,1.15,1.15),'Breath')
    # blue
    finish(fig(grade(bl(crop(F('g2_movie210/0004'),.2,.5,1),3),.85),'Kf3-merlin-render',.5,1.02,1.0,(215,240,255),b=1.35,c=1.2,glow=(60,120,150)),'Merrill Ur')
    b=tint(grade(crop(F('g1_movie000/0277'),.35,.5,1),1.6,1.05),(10,60,110),.42); finish(fig(b,'Kf2-kraken-render',.52,1.04,.98,(170,220,255),b=1.2,c=1.15),'Kraken')
    b=grade(bl(crop(F('g1_movie011/0005'),.5,.5,1),2),.85,1.2,1.3); finish(fig(b,'Kf2-tarn-render',.5,1.02,.92,(205,225,255),b=1.0,c=1.3,glow=(70,100,160)),'Tarn')
    s=np.asarray(crop(F('g1_movie000/0204'),.5,.25,.5)).copy(); yy,xx=np.mgrid[0:H,0:W].astype('float32'); dx,dy=xx-W*.5,(yy-H*.46)*1.25; r=np.hypot(dx,dy); th=np.arctan2(dy,dx)+2.9*np.exp(-r/330); 
    s=cv2.remap(s,(W*.5+r*np.cos(th)).astype('float32'),(H*.46+r*np.sin(th)/1.25).astype('float32'),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT); s=grade(Image.fromarray(s),1.05,1.35,.9)
    s=beast(s,'dragon-spiral',10,0,0,(0,0,0),(0,0,0)) if 0 else s; finish(s,'Walwind')
    # black
    b=grade(bl(crop(F('g1_movie000/0117'),.5,.3,.62),4),.7,1.1,.6); b=tint(b,(60,5,10),.22); finish(fig(b,'Kf1-reinhardt3',.5,.86,.60,(255,215,205),b=1.6,c=1.15,glow=(130,25,30),shadow=False),'Reinhardt III')
    b=grade(tint(crop(F('g1_movie000/0086'),.5,.45,1),(40,20,70),.35),.62,1.45,.8); z=Image.new('RGB',(W,H)); d=ImageDraw.Draw(z)
    for q in range(4):
        x,y=560,95; p=[(x,y)]
        while x>-20 and x<W+20 and y<H: x+=int(rng.integers(20,90))*(-1 if q%2 else 1); y+=int(rng.integers(-15,75)); p.append((x,y))
        d.line(p,fill=(190,200,255),width=6-q)
    b=ImageChops.screen(b,z.filter(ImageFilter.GaussianBlur(18)).point(lambda v:min(255,v*3))); finish(ImageChops.screen(b,z.filter(ImageFilter.GaussianBlur(1))),'Galth Fee')
    finish(fig(grade(bl(crop(F('g2_movie202/0003'),.4,.5,1),2),1.7,1.1),'Kf2-psythe-render',.5,1.02,1.0,(225,215,235),b=1.1),'Scythe')
    finish(fig(grade(bl(crop(F('g1_movie000/0139'),.75,.5,1),3),.8),'Kf1-death-fighter-render',.52,1.02,.99,(210,225,255),b=1.25),'Death Fighter')
    finish(eye(eye(tint(grade(crop(F('g2_movie000/0202'),.33,.4,.72),.8,1.25,.7),(50,10,80),.28),0,-90,(0,0,0)),0,-90,(0,0,0)),'Evil Dark Magician')
    # red
    b=grade(bl(crop(fr('g2_movie203/0081',88,150),.4,.5,1),5),1.0,1.1,.9); finish(fig(b,'Kf2-dias-bagil-render',.48,1.02,1.0,(255,215,180),b=1.2,c=1.1),'Necron')
    finish(grade(crop(WK('Kf3-garnabus-fireball-cutscene').convert('RGB').filter(ImageFilter.MedianFilter(5)),.5,.38,.62),1.1,1.1,1.1),'Garnabus')
    b=grade(bl(crop(F('g2_movie202/0022'),.5,.5,1),2),1.5); src=F('g2_movie202/0042').crop((196,128,300,268)); src=ImageOps.autocontrast(src.convert('L'),cutoff=(12,1)); lay=Image.new('RGB',(W,H))
    for i,(cx,hh) in enumerate(((.1,640),(.3,720),(.5,800),(.7,720),(.9,640))):
        p=(ImageOps.mirror(src) if i%2 else src).resize((300,hh),Image.LANCZOS); e=Image.new('L',p.size); ImageDraw.Draw(e).ellipse((45,20,255,hh+160),fill=255); p=ImageChops.multiply(p,e.filter(ImageFilter.GaussianBlur(26))); q=Image.new('RGB',(W,H)); q.paste(ImageOps.colorize(p,(0,0,0),(255,240,170),mid=(225,80,8),midpoint=105),(int(cx*W-150),H-hh+30)); lay=ImageChops.lighter(lay,q)
    b=ImageChops.screen(b,lay.filter(ImageFilter.GaussianBlur(45))); finish(ImageChops.screen(b,lay),'Fire Wall')
    finish(fig(grade(bl(crop(F('g2_movie212/0026'),.5,.5,1),3),.8,1.1),'Kf3-dragonewt-render',.5,1.02,.98,(255,220,170),b=1.55),'DragoNewt')
    # green
    finish(fig(grade(bl(crop(F('g2_movie000/0226'),.3,.8,.6),4),1.0,1.05),'Kf1-miria-render',.5,1.0,.9,(245,255,235),b=1.1,glow=(90,140,90)),'Miria')
    b=grade(bl(tint(stone,(120,125,60),.25),2),1.35,1.15); b=beast(b,'double-dragon',820,-10,95,(62,66,34),(235,235,160),tex=stone,texa=.55,rimw=20); b=eye(eye(b,int(-10+820*.625),int(95+820*.155),(200,255,120)),int(-10+820*.675),int(95+820*.633),(200,255,120)); finish(b,'Shudom')
    finish(fig(grade(bl(crop(F('g2_movie000/0081'),.35,.6,.85),2),.85,1.05,.9),'Kf3-log-stalker-render',.55,1.02,1.0,(240,235,205),b=1.05),'Log Stalker')
    finish(fig(grade(bl(crop(F('g2_movie000/0226'),.3,.75,.65),4),.95,1.05),'Kf3-varde-render',.52,1.02,.96,(245,250,225),b=1.2),'Varde')
    # rest
    finish(fig(grade(bl(crop(F('g1_movie000/0117'),.5,.3,.62),3),.85),'Kf3-alfred-render',.5,1.02,1.0,(255,225,170),b=1.35,c=1.1,glow=(120,80,20)),'King Alfred')
    finish(fig(grade(bl(crop(F('g2_movie210/0107'),.52,.3,.72),4),.75),'KF3-excellector-level3-render',.5,.97,.92,(230,245,255),b=1.15,c=1.15,glow=(90,170,190),shadow=False),'Excellector')
    finish(fig(grade(bl(crop(F('g2_movie202/0003'),.5,.5,1),3),1.9,1.1),'Kf3-truth-mirror-render',.5,.95,.88,(255,245,215),b=1.1,glow=(120,110,70),shadow=False),'Truth Mirror')
    finish(crop(F('g1_movie010/0084'),.66,.5,1),'Royal Cemetery')
    N='Thedek|David Silviera|Juedds Kross|Light Needle|Breath|Merrill Ur|Kraken|Tarn|Walwind|Reinhardt III|Galth Fee|Scythe|Death Fighter|Evil Dark Magician|Necron|Garnabus|Fire Wall|DragoNewt|Miria|Shudom|Log Stalker|Varde|King Alfred|Excellector|Truth Mirror|Royal Cemetery'.split('|')
    S=Image.new('RGB',(5*380,6*330)); D=ImageDraw.Draw(S)
    for i,n in enumerate(N): S.paste(Image.open(f'art/{n}.png').resize((376,308)),(i%5*380,i//5*330)); D.text((i%5*380+4,i//5*330+311),n,fill='white')
    S.save('iso/sheets/art2.jpg',quality=88)
