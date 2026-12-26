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
('R', 'Cable', '1R', 'Summon Elemental', 'common', 'When Cable is put into the graveyard from play, it deals 2 damage to target creature.', '1/2'),
('R', 'Virulent', '2R', 'Summon Elemental', 'common', 'Virulent gets +1/+1 as long as you control any Wizards.\nIf Virulent is damaged by an artifact source, bury Virulent.', '2/3'),
('R', "Thedek's Fire Spirit", '2R', 'Summon Elemental', 'common', "Thedek's Fire Spirit cannot attack.\nDuring your upkeep, Thedek's Fire Spirit deals 1 damage to target opponent.", '0/4'),
('R', 'Wind Candlestick', '1R', 'Summon Elemental', 'uncommon', 'Wind Candlestick cannot attack or block unless any Pyromancy cards are in your graveyard.', '4/4'),
('R', "Harvine's Sacred Flame", '2R', 'Enchantment', 'rare', "Whenever you successfully cast a Pyromancy spell, Harvine's Sacred Flame deals 2 damage to target creature or player.\nAll Elementals you control can attack and block even if they normally cannot.", ''),
('M', 'Raffy Foss', 'UB', 'Summon Elf Legend', 'uncommon', '{1}, {T}: Reveal the top two cards of your library to all players. Target opponent chooses one of them. Put that card into your hand and the other into your graveyard.', '1/2'),
('M', 'Priscilla Gomez', 'GW', 'Summon Human Townsfolk Legend', 'uncommon', 'Priscilla Gomez cannot attack.\n{T}: Target creature gets +1/+1 until end of turn. If that creature is a Plant, it gets +3/+3 instead.', '1/3'),
('L', 'Maze Temple of Orladin', '', 'Legendary Land', 'rare', '{T}: Add one colorless mana to your mana pool.\n{T}: Add one mana of any color to your mana pool. Use it only to cast Ancient spells.\n{3}, {T}: Untap target attacking creature. It neither deals nor receives combat damage this turn.', ''),
('L', "Guyra's Dimension", '', 'Legendary Land', 'rare', "Guyra's Dimension comes into play tapped.\n{T}: Add {B} to your mana pool.\n{2}{B}, {T}: Exile target creature you control. Return that creature to play at end of turn.", ''),
('L', 'Palace of the Wind', '', 'Legendary Land', 'rare', 'Palace of the Wind comes into play tapped.\n{T}: Add {U} or {R} to your mana pool.\nAs long as Palace of the Wind is untapped, creatures without flying that attack you get -1/-0.', ''),
]
FL={}
def sy(t): return re.sub(r'((?:\{\w\})+)',lambda m:'<sym>'+m[1].replace('{','').replace('}','')+'</sym>',t)
s=['mse version: 2.6.0','game: magic','game version: 2020-04-25','stylesheet: veryold','set info:',"\ttitle: King's Field",'\tset code: KFS','\tcopyright: ','\tautomatic reminder text: ','\tautomatic card numbers: no']
z=zipfile.ZipFile('kfs186.mse-set','w')
for i,(k,n,c,t,r,x,pt) in enumerate(C):
    s+=['card:','\thas styling: false','\tname: '+n,'\tcasting cost: '+c,'\timage: image%d'%i,'\tsuper type: <word-list-type>'+t+'</word-list-type>','\trarity: '+r,'\trule text:']+['\t\t'+sy(l) for l in x.split('\n')]
    if n in FL: s+=['\tflavor text: <i-flavor>'+FL[n]+'</i-flavor>']
    if pt: a,b=pt.split('/'); s+=['\tpower: '+a,'\ttoughness: '+b]
    b=io.BytesIO(); Image.open('/home/claude/kfs/art/'+n.replace("'",'')+'.png').save(b,'PNG'); z.writestr('image%d'%i,b.getvalue())
z.writestr('set','\n'.join(s)+'\n'); z.close()
