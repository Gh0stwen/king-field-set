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
('W', 'David Silviera', '3W', 'Summon Human Soldier Legend', 'uncommon', 'When David Silviera comes into play, put two Villager tokens into play. Treat these tokens as 1/1 white creatures that count as Human Soldiers.', '2/3'),
('W', 'Juedds Kross', '1W', 'Summon Human Cleric Legend', 'uncommon', '{W}, {T}: Exile target card in any graveyard. Gain 1 life.', '1/2'),
('W', 'Light Needle', 'W', 'Instant', 'common', 'Light Needle deals 2 damage to target attacking or blocking creature. If that creature is black, Light Needle deals 4 damage instead.', ''),
('W', 'Breath', '1W', 'Instant', 'common', "Untap target creature. Gain 3 life.\nDraw a card at the beginning of the next turn's upkeep.", ''),
('U', 'Merrill Ur', '3UU', 'Summon Elf Legend', 'mythic rare', 'All other Elves you control get +1/+1.\n{2}{B}{B}: Return Merrill Ur to play. Use this ability only if he is in your graveyard. If he leaves play afterwards, exile him.', '3/4'),
('U', 'Kraken', '4UU', 'Summon Kraken', 'rare', 'Kraken cannot attack if defending player controls no islands.\n{2}{U}: Tap target creature without flying.', '6/6'),
('U', 'Tarn', '3U', 'Summon Ice Golem', 'common', "Any creature damaged by Tarn does not untap during its controller's next untap phase.", '2/4'),
('U', 'Walwind', '4UU', 'Ancient Sorcery', 'rare', "Return up to three target creatures to owners' hands. Put a Ghost Beast token into play. Treat this token as a 3/3 blue creature with flying that counts as a Spirit Beast.", ''),
('B', 'Reinhardt III', '2BB', 'Summon Human King Legend', 'mythic rare', 'Trample\nDuring your upkeep, sacrifice another creature or Reinhardt III deals 3 damage to you.\n{2}{B}: Regenerate', '5/5'),
('B', 'Galth Fee', '3B', 'Summon Ancient Demon Legend', 'uncommon', 'Whenever Galth Fee is blocked by any creature, he deals 2 damage to that creature.\nDuring your upkeep, Galth Fee deals 1 damage to you.', '3/3'),
('B', 'Scythe Skeleton', '3B', 'Summon Skeleton', 'uncommon', '{B}, {T}: Target creature gets -2/-0 until end of turn.', '3/2'),
('B', 'Death Fighter', '3B', 'Summon Soldier', 'common', 'When Death Fighter comes into play, you may return target Soldier or Skeleton card from your graveyard to your hand.', '2/2'),
('B', 'Evil Dark Magician', '3B', 'Summon Human Wizard', 'rare', '{3}{B}, {T}: Take target creature from any graveyard and put it into play under your control. If you lose control of Evil Dark Magician or he leaves play, bury that creature.', '1/3'),
('R', 'Garnabus', '2RR', 'Summon Human Wizard Legend', 'rare', 'All Elementals you control get +1/+1.\n{1}{R}, {T}: Garnabus deals 2 damage to target creature.', '2/3'),
('R', 'Fire Wall', '2R', 'Pyromancy Instant', 'uncommon', 'Fire Wall deals 2 damage to each attacking creature.', ''),
('R', 'Dragonewt', '2R', 'Summon Dragon Soldier', 'common', '{R}: +1/+0 until end of turn', '2/2'),
('G', 'Miria', '2G', 'Summon Faerie Legend', 'mythic rare', 'Flying\n{2}{G}, {T}: Search your library for an Ancient artifact card. Reveal that card to all players and put it into your hand. Reshuffle your library afterwards.', '1/2'),
('G', 'Shudom', '4GG', 'Ancient Sorcery', 'rare', 'Shudom deals 3 damage to each creature without flying. Then put a Two-Headed Dragon token into play. Treat this token as a 5/5 green creature.', ''),
('G', 'Log Stalker', '3G', 'Summon Plant', 'common', 'As long as Log Stalker is untapped, it cannot be the target of spells or effects controlled by any opponent.', '3/4'),
('G', 'Varde', '1GG', 'Summon Elf Legend', 'rare', 'All Plants you control get +1/+1 and can attack even if they normally cannot.', '2/2'),
('M', 'Necron', '2BR', 'Summon Human Champion Legend', 'mythic rare', '{1}{R}, {T}: Necron deals an amount of damage equal to his power to target creature. That creature deals an amount of damage equal to its power to Necron.', '4/4'),
('M', 'King Alfred', '3WB', 'Summon Human King Legend', 'rare', 'First strike\nWhen King Alfred is put into the graveyard from play, search your library for Moonlight Sword and put it into your hand. Reshuffle your library afterwards.', '5/4'),
('A', 'Excellector', '2', 'Ancient Artifact', 'mythic rare', '{1}, {T}: Target creature gets +1/+1 until end of turn for each Ancient card you control.', ''),
('A', 'Truth Mirror', '2', 'Artifact', 'uncommon', "{1}, {T}: Look at target player's hand.\n{2}, Sacrifice Truth Mirror: Draw a card.", ''),
('L', 'Royal Cemetery', '', 'Land', 'rare', 'Royal Cemetery comes into play tapped.\n{T}: Add {B} to your mana pool.\n{3}{B}, {T}: Return target Skeleton card from your graveyard to your hand.', ''),
]
FL={}
def sy(t): return re.sub(r'((?:\{\w\})+)',lambda m:'<sym>'+m[1].replace('{','').replace('}','')+'</sym>',t)
s=['mse version: 2.6.0','game: magic','game version: 2020-04-25','stylesheet: veryold','set info:',"\ttitle: King's Field",'\tset code: KFS','\tcopyright: ','\tautomatic reminder text: ','\tautomatic card numbers: no']
z=zipfile.ZipFile('kfs50.mse-set','w')
for i,(k,n,c,t,r,x,pt) in enumerate(C):
    s+=['card:','\thas styling: false','\tname: '+n,'\tcasting cost: '+c,'\timage: image%d'%i,'\tsuper type: <word-list-type>'+t+'</word-list-type>','\trarity: '+r,'\trule text:']+['\t\t'+sy(l) for l in x.split('\n')]
    if n in FL: s+=['\tflavor text: <i-flavor>'+FL[n]+'</i-flavor>']
    if pt: a,b=pt.split('/'); s+=['\tpower: '+a,'\ttoughness: '+b]
    b=io.BytesIO(); Image.open('/home/claude/kfs/art/'+n.replace("'",'')+'.png').save(b,'PNG'); z.writestr('image%d'%i,b.getvalue())
z.writestr('set','\n'.join(s)+'\n'); z.close()
