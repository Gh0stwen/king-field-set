import zipfile,math,random,sys
from PIL import Image,ImageDraw,ImageFilter
W,H=1000,750
def sky(a,b):
    im=Image.new('RGB',(1,H)); [im.putpixel((0,y),tuple(int(a[i]+(b[i]-a[i])*y/H) for i in range(3))) for y in range(H)]
    return im.resize((W,H))
def moon():
    im=sky((8,12,40),(30,60,90)); g=Image.new('RGB',(W,H)); d=ImageDraw.Draw(g); d.ellipse((330,90,670,430),fill=(150,210,220)); g=g.filter(ImageFilter.GaussianBlur(40))
    from PIL import ImageChops
    im=ImageChops.screen(im,g); d=ImageDraw.Draw(im); d.ellipse((370,130,630,390),fill=(215,240,240))
    d.polygon([(500,60),(530,130),(526,520),(474,520),(470,130)],fill=(90,200,190)); d.polygon([(500,60),(500,520),(474,520),(470,130)],fill=(160,240,225))
    d.rectangle((380,520,620,548),fill=(190,170,90)); d.rectangle((486,548,514,680),fill=(80,60,40)); d.ellipse((478,672,522,716),fill=(190,170,90)); return im
def dragon():
    im=sky((40,6,10),(120,40,20)); d=ImageDraw.Draw(im)
    d.polygon([(500,330),(80,90),(160,330),(60,420),(240,440),(200,560),(430,480)],fill=(16,12,18)); d.polygon([(500,330),(920,90),(840,330),(940,420),(760,440),(800,560),(570,480)],fill=(16,12,18))
    d.polygon([(420,300),(580,300),(640,750),(360,750)],fill=(24,18,26)); d.polygon([(440,310),(400,150),(470,220),(500,180),(530,220),(600,150),(560,310),(500,390)],fill=(30,22,32))
    for x in(462,538): d.ellipse((x-13,248,x+13,266),fill=(255,190,40))
    return im
def plant():
    im=sky((20,40,30),(10,20,14)); d=ImageDraw.Draw(im)
    for i in range(9): x=140+i*90; d.line([(500,740),(x,420+abs(4-i)*30)],fill=(40,90+i*5,40),width=22)
    d.ellipse((330,150,670,470),fill=(150,40,60)); d.pieslice((360,190,640,450),-30,210,fill=(40,8,16))
    for i in range(8): x=375+i*34; d.polygon([(x,300),(x+24,300),(x+12,350)],fill=(240,230,200))
    return im
cards=[
 dict(name='The Moonlight Sword',cost='4',sup='Artifact',sub='',rar='rare',text='<sym>2T</sym>: Target creature gets +4/+4 until end of turn. Put a resurrection counter on The Moonlight Sword. If there are five or more resurrection counters on The Moonlight Sword, bury it, then search your library for Guyra and put it into play. Shuffle your library afterwards.',pt=None,art=moon),
 dict(name='Guyra',cost='5BB',sup='Summon Dragon Legend',sub='',rar='rare',text='Flying\nDuring your upkeep, target opponent chooses a creature he or she controls and buries it.',pt=('7','7'),art=dragon),
 dict(name='Mantrap',cost='1G',sup='Summon Plant',sub='',rar='common',text='Mantrap cannot attack.\nCreatures blocked by Mantrap do not untap during their controller\'s next untap phase.',pt=('1','4'),art=plant)]
def build(style,out):
    s=['mse version: 2.6.0','game: magic','game version: 2020-04-25','stylesheet: '+style,'set info:','\ttitle: King\'s Field','\tset code: KFS','\tcopyright: ','\tautomatic reminder text: ','\tautomatic card numbers: no']
    z=zipfile.ZipFile(out,'w')
    for i,c in enumerate(cards):
        s+=['card:','\thas styling: false','\tname: '+c['name'],'\tcasting cost: '+c['cost'],'\timage: image%d'%i,'\tsuper type: <word-list-type>'+c['sup']+'</word-list-type>','\trarity: '+c['rar'],'\trule text:']+['\t\t'+l for l in c['text'].split('\n')]
        if c['pt']: s+=['\tpower: '+c['pt'][0],'\ttoughness: '+c['pt'][1]]
        s+=['\tillustrator: placeholder']
        import io; b=io.BytesIO(); c['art']().save(b,'PNG'); z.writestr('image%d'%i,b.getvalue())
    z.writestr('set','\n'.join(s)+'\n'); z.close()
for st in('old','old-abu','veryold'): build(st,f'run/kfs-{st}.mse-set')
