import zipfile,io,re
from PIL import Image,ImageDraw,ImageFont
D={'W':((196,190,170),(120,112,92)),'U':((60,100,150),(18,34,66)),'B':((70,62,74),(18,14,20)),'R':((150,64,40),(56,16,12)),'G':((70,110,66),(18,40,24)),'M':((170,140,70),(70,50,20)),'A':((140,120,100),(56,44,36)),'L':((110,130,130),(40,56,56))}
def art(k):
    a,b=D[k]; im=Image.new('RGB',(1,750)); [im.putpixel((0,y),tuple(int(a[i]+(b[i]-a[i])*y/750) for i in range(3))) for y in range(750)]
    im=im.resize((1000,750)); d=ImageDraw.Draw(im)
    f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf',60)
    d.text((500,375),'art to come',font=f,fill=tuple(min(255,c+50) for c in a),anchor='mm'); return im
L='Reshuffle your library afterwards.'
C=[
('M', 'Wilfred Light', '1GW', 'Summon Human Merchant Legend', 'rare', 'When Wilfred Light comes into play, exile the top four cards of your library face up.\n{2}: Put one of the cards exiled by Wilfred Light into your hand. Use this ability only once each turn.', '1/3'),
('A', "Seath's Sword", '4', 'Ancient Artifact', 'rare', '{2}, {T}: All damage dealt to target creature by creatures this turn is reduced to 0.', ''),
('A', 'Dragon Sword', '3', 'Artifact', 'rare', '{1}, {T}: Target creature gets +1/+1 until end of turn.\n{4}, Sacrifice Dragon Sword: Search your library for Moonlight Sword and put it into your hand. Reshuffle your library afterwards.', ''),
('A', 'Crystal Flask', '2', 'Artifact', 'uncommon', 'Crystal Flask does not untap during your untap phase.\n{T}: Gain 3 life.\n{3}: Untap Crystal Flask. Use this ability only once each turn.', ''),
('A', 'Moon Gate', '2', 'Artifact', 'uncommon', "{2}, {T}: Return target creature you control to owner's hand.", ''),
('A', 'Earth Herb', '1', 'Artifact', 'common', '{1}, {T}, Sacrifice Earth Herb: Prevent up to 3 damage to any creature or player.', ''),
('A', 'Seed of Evil', '6', 'Summon Ancient Evil Legend', 'mythic rare', 'At the beginning of each turn, a basic land you control other than Wastes permanently becomes Wastes. (It adds only colorless mana.)\nWhenever a Dragon you control is put into the graveyard from play, you may return Seed of Evil from your graveyard to play.\n{6}, {T}: Bury target creature an opponent controls. Put a +1/+1 counter on Seed of Evil.', '4/4'),
]
FL={}
def sy(t): return re.sub(r'((?:\{\w\})+)',lambda m:'<sym>'+m[1].replace('{','').replace('}','')+'</sym>',t)
s=['mse version: 2.6.0','game: magic','game version: 2020-04-25','stylesheet: veryold','set info:',"\ttitle: King's Field",'\tset code: KFS','\tcopyright: ','\tautomatic reminder text: ','\tautomatic card numbers: no']
z=zipfile.ZipFile('kfs206.mse-set','w')
for i,(k,n,c,t,r,x,pt) in enumerate(C):
    s+=['card:','\thas styling: false','\tname: '+n,'\tcasting cost: '+c,'\timage: image%d'%i,'\tsuper type: <word-list-type>'+t+'</word-list-type>','\trarity: '+r,'\trule text:']+['\t\t'+sy(l) for l in x.split('\n')]
    if n in FL: s+=['\tflavor text: <i-flavor>'+FL[n]+'</i-flavor>']
    if pt: a,b=pt.split('/'); s+=['\tpower: '+a,'\ttoughness: '+b]
    b=io.BytesIO(); Image.open('/home/claude/kfs/art/'+n.replace("'",'')+'.png').save(b,'PNG'); z.writestr('image%d'%i,b.getvalue())
z.writestr('set','\n'.join(s)+'\n'); z.close()
