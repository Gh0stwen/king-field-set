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
('A', 'Figure of Seath', '4', 'Ancient Artifact', 'rare', 'If damage would reduce your life total to 0 or less, exile Figure of Seath and your life total becomes 5 instead.', ''),
('A', "Ichrius' Key", '2', 'Ancient Artifact', 'rare', "{2}, {T}, Sacrifice Ichrius' Key: Search your library for a Legendary Land card and put that land into play. Reshuffle your library afterwards.", ''),
('A', "Seath's Plume", '3', 'Ancient Artifact', 'rare', "{T}, Sacrifice Seath's Plume: Your Ancient spells cost {2} less to play this turn.", ''),
('A', 'Lightning Helm', '4', 'Artifact', 'rare', 'Whenever a creature attacks you, Lightning Helm deals 1 damage to it.', ''),
('A', 'Triple Fang', '4', 'Artifact', 'rare', '{3}, {T}: Triple Fang deals 1 damage to each of up to three target creatures.', ''),
('A', 'Arbalest', '3', 'Artifact', 'uncommon', '{2}, {T}: Arbalest deals 1 damage to target creature. If you control any Elves, it deals 2 damage instead.', ''),
('A', "Harvine's Flute", '2', 'Artifact', 'common', '{2}, {T}: Target creature gains flying until end of turn.', ''),
('A', 'Dragon Cup', '1', 'Artifact', 'common', '{2}, {T}, Sacrifice Dragon Cup: Shuffle your graveyard into your library. Gain 3 life.', ''),
('A', "Seath's Armor", '2', 'Ancient Artifact', 'common', '{1}, {T}: Prevent up to 2 damage to any creature.', ''),
('A', 'Moon Stone', '2', 'Artifact', 'common', '{T}, Sacrifice Moon Stone: Add two colorless mana to your mana pool. Play this ability as an interrupt.', ''),
('A', 'Shadow Blade', '2', 'Artifact', 'common', '{1}, {T}: Target creature gets +3/-2 until end of turn.', ''),
('A', 'Ice Blade', '2', 'Artifact', 'common', 'You cannot cast Pyromancy spells.\n{2}, {T}: Target attacking or blocking creature gets -3/-0 until end of turn.', ''),
('A', 'Flame Sword', '3', 'Artifact', 'common', '{1}, {T}: Target creature gets +1/+0 and gains first strike until end of turn.', ''),
('A', 'Phantom Rod', '1', 'Artifact', 'common', '{1}, {T}, Sacrifice Phantom Rod: Search your library for a basic land card. Reveal that card to all players and put it into your hand. Reshuffle your library afterwards.', ''),
]
FL={}
def sy(t): return re.sub(r'((?:\{\w\})+)',lambda m:'<sym>'+m[1].replace('{','').replace('}','')+'</sym>',t)
s=['mse version: 2.6.0','game: magic','game version: 2020-04-25','stylesheet: veryold','set info:',"\ttitle: King's Field",'\tset code: KFS','\tcopyright: ','\tautomatic reminder text: ','\tautomatic card numbers: no']
z=zipfile.ZipFile('kfs200.mse-set','w')
for i,(k,n,c,t,r,x,pt) in enumerate(C):
    s+=['card:','\thas styling: false','\tname: '+n,'\tcasting cost: '+c,'\timage: image%d'%i,'\tsuper type: <word-list-type>'+t+'</word-list-type>','\trarity: '+r,'\trule text:']+['\t\t'+sy(l) for l in x.split('\n')]
    if n in FL: s+=['\tflavor text: <i-flavor>'+FL[n]+'</i-flavor>']
    if pt: a,b=pt.split('/'); s+=['\tpower: '+a,'\ttoughness: '+b]
    b=io.BytesIO(); Image.open('/home/claude/kfs/art/'+n.replace("'",'')+'.png').save(b,'PNG'); z.writestr('image%d'%i,b.getvalue())
z.writestr('set','\n'.join(s)+'\n'); z.close()
