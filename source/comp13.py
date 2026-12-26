_s=open('/home/claude/kfs/comp12.py').read(); exec(_s.split("@art('Utter Darkness')")[0]); A={}
@art('Seed of Evil')
def _():
    # deep earth, darker toward the edges, with the seed's roots spreading down through it
    r=rg(19); yy,xx=np.mgrid[0:H,0:W].astype('float32'); cx,cy=550.,372.
    st=np.asarray(crop(WK('Kf3-creel-location').convert('RGB'),.2,.3,.55)).astype('float32')/255
    d=np.hypot(xx-cx,(yy-cy)*1.1); gl=np.exp(-(d/330)**1.6)
    b=st*(.16+.55*gl[...,None])*np.array([1.05,.62,.62],'float32')+gl[...,None]**2*np.array([.34,.03,.07],'float32')
    m=Image.new('L',(W,H)); q=ImageDraw.Draw(m)
    def root(x,y,a,w,n,dep=0):
        for i in range(n):
            a+=r.normal(0,.13)+(np.pi/2-a)*.012; nx,ny=x+np.cos(a)*13,y+np.sin(a)*13; w2=w*(1-i/n)**.75+1.2
            q.line((x,y,nx,ny),fill=255,width=int(max(2,w2*2))); q.ellipse((nx-w2,ny-w2,nx+w2,ny+w2),fill=255); x,y=nx,ny
            if dep<2 and r.random()<.05: root(x,y,a+r.choice([-1,1])*r.uniform(.45,.95),w2*.66,int((n-i)*.75)+4,dep+1)
    for a in np.linspace(-.15,np.pi+.15,9): root(cx+np.cos(a)*88,cy+np.sin(a)*112,a+r.normal(0,.08),r.uniform(13,22),int(r.uniform(34,54)))
    for a in(-2.3,-1.9,-1.2,-.8): root(cx+np.cos(a)*80,cy+np.sin(a)*110,a,8,int(r.uniform(12,20)),1)
    rm=np.asarray(m.filter(ImageFilter.GaussianBlur(1.3))).astype('float32')/255; h=np.asarray(m.filter(ImageFilter.GaussianBlur(6))).astype('float32')/255
    gy,gx=np.gradient(h); L=np.clip(.10+(-gx*np.sign(xx-cx)*-1-gy*-1)*4.2*0+np.clip((gx*(xx-cx)+gy*(yy-cy))/np.maximum(d,1)*-26,0,1),0,1)*gl**.55
    B=WK('Kf3-reaper-render').convert('RGB'); bw,bh=B.size; t=B.crop((int(bw*.475),int(bh*.68),int(bw*.60),int(bh*.80))).resize((370,300),Image.LANCZOS); t=np.asarray(t); t=np.concatenate([t,t[:,::-1]],1); t=np.concatenate([t,t[::-1]],0); tex=np.tile(t,(2,2,1))[:H,:W].astype('float32')/255
    rc=tex*(.26+.35*gl[...,None])*np.array([1.,.72,.72],'float32')+L[...,None]*np.array([.62,.13,.13],'float32')
    b=b*(1-rm[...,None])+rc*rm[...,None]
    # the seed: a black, faceted husk split by one glowing seam
    ang0=np.arctan2(yy-cy,xx-cx); wob=(1+.055*np.sin(ang0*3+.7)+.05*np.sin(ang0*5+2)+.035*np.sin(ang0*8+1)); nar=1-.24*np.clip((cy-yy)/150,-.6,1); ell=(((xx-cx)/(116*nar))**2+((yy-cy)/152)**2)/wob**2; pt=np.clip(1-ell,0,1); body=(ell<1).astype('float32'); body=np.asarray(Image.fromarray((body*255).astype('uint8')).filter(ImageFilter.GaussianBlur(1.5))).astype('float32')/255
    n=fbm(5,7,6); ang=np.arctan2(yy-cy,xx-cx); rid=np.clip(tex[...,0]*1.7*(.55+n),0,1); nz=np.sqrt(pt)
    lit=np.clip(.30-(xx-cx)/420-(yy-cy)/520,.08,1); sc=np.stack([rid*.62*lit+.02,rid*.40*lit+.012,rid*.44*lit+.02],2)*(.35+.65*nz[...,None])
    rim=np.exp(-((ell-.93)/.09)**2); sc+=rim[...,None]*np.array([.55,.07,.10],'float32')*np.clip(.35+(yy-cy)/300,0,1)[...,None]
    seam=cx+np.interp(yy,[cy-120,cy-80,cy-55,cy-15,cy+8,cy+50,cy+75,cy+120],[8,-6,10,-9,12,-4,9,-3]).astype('float32')+(n-.5)*14; w=13*np.clip(1-((yy-cy)/112)**2,0,1); s1=np.exp(-((xx-seam)/np.maximum(w*.55,.5))**2)*(w>.4); s2=np.exp(-((xx-seam)/np.maximum(w*3,1))**2)*(w>.4)
    sc+=s2[...,None]*np.array([.62,.05,.06],'float32')+s1[...,None]*np.array([1.,.62,.35],'float32')
    b=b*(1-body[...,None])+sc*body[...,None]
    # formless shadow leaking off it
    sm=fbm(31,4,5); up=np.clip((cy-40-yy)/330,0,1)*np.exp(-((xx-cx-np.sin(yy/60)*42)/(120+ (cy-yy).clip(0)*.45))**2); sh=np.clip(up*1.7*(sm*1.5-.18),0,.93)*(1-body)
    b=b*(1-sh[...,None])+np.array([.02,.008,.028],'float32')*sh[...,None]
    dust=NEW(); z=ImageDraw.Draw(dust)
    for i in range(45): a,k=r.uniform(0,6.28),abs(r.normal(0,190))+90; x,y=cx+np.cos(a)*k*1.2,cy+np.sin(a)*k; e=r.uniform(.6,2.4); z.ellipse((x-e,y-e,x+e,y+e),fill=(255,int(r.uniform(60,140)),60))
    o=Image.fromarray((b.clip(0,1)**.74*255).astype('uint8')); return SC(o,dust.filter(ImageFilter.GaussianBlur(1)))
if __name__=='__main__':
    for n in A: finish(A[n]().convert('RGB'),n)
