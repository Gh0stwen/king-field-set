import zipfile,io,re
from PIL import Image,ImageDraw,ImageFont
D={'W':((196,190,170),(120,112,92)),'U':((60,100,150),(18,34,66)),'B':((70,62,74),(18,14,20)),'R':((150,64,40),(56,16,12)),'G':((70,110,66),(18,40,24)),'M':((170,140,70),(70,50,20)),'A':((140,120,100),(56,44,36)),'L':((110,130,130),(40,56,56))}
def art(k):
    a,b=D[k]; im=Image.new('RGB',(1,750)); [im.putpixel((0,y),tuple(int(a[i]+(b[i]-a[i])*y/750) for i in range(3))) for y in range(750)]
    im=im.resize((1000,750)); d=ImageDraw.Draw(im)
    f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf',60)
    d.text((500,375),'art to come',font=f,fill=tuple(min(255,c+50) for c in a),anchor='mm'); return im
L='Reshuffle your library afterwards.'
C=[('W', 'Villager', '', 'Token Creature', 'common', 'Counts as a Human Soldier', '1/1'), ('B', 'Skeleton', '', 'Token Creature', 'common', '', '1/1'), ('U', 'Ghost Beast', '', 'Token Creature', 'common', 'Flying\nCounts as a Spirit Beast', '3/3'), ('R', 'Black Flame Dragon', '', 'Token Creature', 'common', 'Flying\nCan attack the turn it comes into play. Exile it at end of turn.', '4/4'), ('G', 'Termite', '', 'Token Creature', 'common', 'Counts as an Insect', '1/1'), ('G', 'Two-Headed Dragon', '', 'Token Creature', 'common', '', '5/5'), ('R', 'One-Eyed Giant', '', 'Token Creature', 'common', '', '4/4'), ('G', 'Golem', '', 'Token Creature', 'common', '', '3/3')]
COL={'Villager': 'white', 'Skeleton': 'black', 'Ghost Beast': 'blue', 'Black Flame Dragon': 'red', 'Termite': 'green', 'Two-Headed Dragon': 'green', 'One-Eyed Giant': 'red', 'Golem': 'green'}
FL={}
def sy(t): return re.sub(r'((?:\{\w\})+)',lambda m:'<sym>'+m[1].replace('{','').replace('}','')+'</sym>',t)
s=['mse version: 2.6.0','game: magic','game version: 2020-04-25','stylesheet: veryold','set info:',"\ttitle: King's Field",'\tset code: KFS','\tcopyright: ','\tautomatic reminder text: ','\tautomatic card numbers: no']
z=zipfile.ZipFile('kfstok.mse-set','w')
for i,(k,n,c,t,r,x,pt) in enumerate(C):
    s+=['card:','\thas styling: false','\tname: '+n,'\tcasting cost: ','\tcard color: '+COL[n],'\timage: image%d'%i,'\tsuper type: <word-list-type>'+t+'</word-list-type>','\trarity: '+r,'\trule text:']+['\t\t'+sy(l) for l in x.split('\n')]
    if n in FL: s+=['\tflavor text: <i-flavor>'+FL[n]+'</i-flavor>']
    if pt: a,b=pt.split('/'); s+=['\tpower: '+a,'\ttoughness: '+b]
    b=io.BytesIO(); Image.open('/home/claude/kfs/art/'+n.replace("'",'')+'.png').save(b,'PNG'); z.writestr('image%d'%i,b.getvalue())
z.writestr('set','\n'.join(s)+'\n'); z.close()
