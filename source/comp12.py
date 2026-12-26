_s=open('/home/claude/kfs/comp9.py').read(); exec(_s.split("RR('Virulent'")[0]); A={}
def fbm(seed,sx,sy,oct=6):
    r=rg(seed); o=np.zeros((H,W),'float32')
    for k in range(oct):
        n=r.random((int(sy*2**k)+2,int(sx*2**k)+2)).astype('float32'); o+=cv2.resize(n,(W,H),interpolation=cv2.INTER_CUBIC)*.5**k
    return (o-o.min())/(o.max()-o.min())
@art('Utter Darkness')
def _():
    im=WK('Kf3-santos-dialogue').convert('RGB'); b=np.asarray(crop(im,.565,.5,.96)).astype('float32')/255
    g=b.max(2); cy,cx=CANDLE
    yy,xx=np.mgrid[0:H,0:W].astype('float32'); d=np.hypot((xx-cx)*1.0,(yy-cy)*.92)
    flick=.62*np.exp(-(d/250)**1.7)+.95*np.exp(-(d/520)**2)
    lit=b*flick[...,None]*np.array([1.5,1.12,.72],'float32')*1.55
    # smoke that curls inward from every side
    e_=np.hypot((xx-600)*.95,(yy-450)*1.0); a=np.arctan2(yy-cy,xx-cx); w=fbm(3,3,3); sw=a+d/430+w*1.6
    u=((np.cos(sw)*.5+.5)*(W-1)).astype('float32'); v=(((d/900)+w*.35)%1*(H-1)).astype('float32')
    sm=cv2.remap(fbm(11,5,4,6),u,v,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT); sm=sm*.6+fbm(17,4,3)*.4
    edge=np.clip((e_-250-(sm-.5)*330)/160,0,1); edge=edge*edge*(3-2*edge)
    col=np.stack([sm**2.4*.20+.006,sm**2.6*.10+.003,sm**2.2*.30+.012],2)*np.clip(1.25-d/1000,.25,1)[...,None]
    o=lit*(1-edge[...,None])+col*edge[...,None]
    rim=np.exp(-((edge-.45)/.2)**2)*np.exp(-d/420); o+=rim[...,None]*np.array([.17,.06,.13],'float32')
    o+=np.exp(-(d/60)**2)[...,None]*np.array([.42,.26,.08],'float32')
    return Image.fromarray((o.clip(0,1)**.92*255).astype('uint8'))
CANDLE=(560,800)
@art('Guyras Dimension')
def _():
    src=WK('Kf2-guyra-fight-front').convert('RGB'); b=np.asarray(src).astype('float32')
    # keep the walkways to the right of the dragon, then hang more of them in the void
    b=grade(crop(src,.95,.68,.6),1.75,1.05)
    r=rg(6); 
    d=ImageDraw.Draw(b)
    for i in range(150):
        x,y=r.uniform(0,W),r.uniform(0,380); c=int(r.uniform(60,190)); d.point((x,y),fill=(c,c,c)) if r.random()<.6 else d.ellipse((x-1,y-1,x+1,y+1),fill=(c,c,min(255,c+30)))
    def slab(cx,cy,wd,dp,th,k):
        T=[(cx-wd,cy),(cx-wd*.15,cy-dp),(cx+wd,cy-dp*.35),(cx+wd*.2,cy+dp)]; z=NEW(); q=ImageDraw.Draw(z); dn=lambda p:(p[0],p[1]+th)
        c=lambda f:tuple(int(v*f*k) for v in (20,160,165))
        q.polygon([T[0],T[3],dn(T[3]),dn(T[0])],fill=c(.42)); q.polygon([T[3],T[2],dn(T[2]),dn(T[3])],fill=c(.3)); q.polygon(T,fill=c(.62))
        L=lambda p,s,t:(p[0]+(s[0]-p[0])*t,p[1]+(s[1]-p[1])*t)
        for t in np.linspace(0,1,6): q.line((L(T[0],T[1],t),L(T[3],T[2],t)),fill=c(1.35),width=2)
        for t in np.linspace(0,1,4): q.line((L(T[0],T[3],t),L(T[1],T[2],t)),fill=c(1.35),width=2)
        for p in(T[0],T[3],T[2]): q.line((p,dn(p)),fill=c(1.35),width=2)
        q.line((dn(T[0]),dn(T[3]),dn(T[2])),fill=c(1.35),width=2); return z
    for s in((250,250,150,30,26,.62),(610,150,95,18,16,.42),(890,265,125,24,22,.55),(420,95,50,9,9,.28)):
        z=slab(*s); m=z.convert('L').point(lambda v:255 if v>4 else 0); b=Image.composite(z,b,m.point(lambda v:int(v*.9))); b=SC(b,z.filter(ImageFilter.GaussianBlur(16)).point(lambda v:int(v*.7)))
    return SC(b,radial(560,420,560,(10,45,60),1.5))
if __name__=='__main__':
    for n in A: finish(A[n]().convert('RGB'),n)
