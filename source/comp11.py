_s=open('/home/claude/kfs/comp9.py').read(); exec(_s.split("RR('Virulent'")[0]); A={}
@art('Wilfred Light')
def _():
    im=Image.open('/home/claude/kfs/wiki/shot-wilfred.jpg').convert('RGB'); sx=1195/im.width if im.width<1195 else 1
    b=im.crop((236,232,980,841)).resize((W,H),Image.LANCZOS); b=grade(b,1.55,1.08,1.05); b=SC(b,radial(550,330,520,(70,48,16),1.6))
    for n,x,y,h,rot in(('KF1-knight-shield',.13,.665,.33,0),('KF1-knight-helm',.27,.70,.22,0),('KF1-short-sword',.90,.72,.50,8),('KF1-recovery-medicine',.745,.70,.17,0),('KF1-dragon-tree-fruit',.625,.70,.15,0),('KF1-medicinal-herb',.385,.715,.13,0)):
        b=fig(b,n,x,y,h,(255,235,205),b=1.25,rot=rot)
    return b

def IT(n,bg,r,glow,h=.74,rot=0,light=(255,250,240),cx=.5,by=None,fx=None,**k):
    def f():
        b=fig(bg(),r,cx,by or .5+h/2,h,light,glow=glow,shadow=False,rot=rot,**({'b':1.25,'c':1.1}|k)); return fx(b) if fx else b
    A[n]=f
IT('Crystal Flask',lambda:grade(bl(crop(WK('Kf3-elven-ruins-fountain').convert('RGB'),.5,.55,.8),4),1.2),'KF2-crystal-flask',(90,170,200),.78)
def swl(b):
    z=NEW(); d=ImageDraw.Draw(z)
    for k in range(3): d.arc((150-k*40,60-k*30,950+k*40,850+k*30),200+k*10,520-k*14,fill=(150-k*30,215-k*30,255-k*20),width=7-k)
    return SC(SC(b,z.filter(ImageFilter.GaussianBlur(14))),z.filter(ImageFilter.GaussianBlur(3)))
IT('Seaths Sword',lambda:grade(bl(crop(WK('Kf3-ice-field-fountain').convert('RGB'),.5,.5,.9),4),.75),'KF2-seath_s-sword',(130,180,230),.94,light=(235,245,255),fx=swl)
IT('Dragon Sword',lambda:tint(grade(graves(),.8),(60,20,8),.25),'KF1-dragon-sword',(190,80,30),.94)
def gate(b): return SC(b,radial(550,450,520,(50,60,130),1.7))
IT('Moon Gate',lambda:gate(grade(bl(crop(WK('Kf3-fountain-teleport').convert('RGB'),.5,.5,.9),3),1.0)),'KF2-moon-gate',(150,170,240),.74,light=(240,245,255))
IT('Earth Herb',lambda:grade(bl(crop(F('g2_movie000/0226'),.6,.85,.5),4),1.2),'KF2-earth-herb',(110,150,70),.72)
if __name__=='__main__':
    import sys
    only=sys.argv[1:] or [n for n in A if n!='Wilfred Light']
    for n in only: finish(A[n]().convert('RGB'),n)
