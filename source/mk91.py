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
('W', 'Watts Virgil', '1W', 'Summon Human Soldier Legend', 'uncommon', '{T}: Prevent up to 2 damage to any Soldier.', '2/2'),
('W', 'Basque Crize', 'W', 'Summon Human Soldier Legend', 'uncommon', '{2}{W}, Sacrifice Basque Crize: Search your library for a Soldier card. Reveal that card to all players and put it into your hand. Reshuffle your library afterwards.', '1/1'),
('W', 'Verdite Armored Infantry', '3W', 'Summon Human Soldier', 'common', 'As long as you control any other Soldiers, Verdite Armored Infantry gets +2/+0.', '2/4'),
('W', 'Lightning Volt', '1W', 'Instant', 'common', 'Lightning Volt deals 3 damage to target tapped creature.', ''),
('W', 'Tower of Prayer', '1W', 'Enchantment', 'uncommon', 'Each turn, each black creature cannot attack you unless its controller pays an additional {2} for that creature.', ''),
('W', 'Day of the Seal', '2W', 'Instant', 'uncommon', 'Exile target artifact, enchantment, or Ancient creature.', ''),
('U', 'Freeze', '2U', 'Enchant Creature', 'common', "When Freeze comes into play, tap enchanted creature.\nEnchanted creature does not untap during its controller's untap phase.", ''),
('M', 'Wind Cutter', 'WU', 'Instant', 'common', "Target creature gets -3/-0 until end of turn.\nDraw a card at the beginning of the next turn's upkeep.", ''),
('U', 'Olfe', '2U', 'Summon Elf Spirit Legend', 'uncommon', 'Flying\nWhenever you successfully cast an Ancient instant, interrupt, or sorcery, draw a card.', '1/2'),
('U', 'Sigill', '1U', 'Summon Fish', 'common', 'Sigill gets +1/+1 for each other Sigill you control.', '1/1'),
('U', 'Kald', '2U', 'Summon Eel', 'common', 'You may choose to play Kald whenever you could play an instant.', '2/2'),
('U', 'Ivil Napaja', '2U', 'Summon Elf Legend', 'uncommon', '{T}: Add {U}{U} to your mana pool. This mana may only be used to cast Ancient spells. Play this ability as an interrupt.', '1/3'),
('U', 'Lyn Reinhardt', '1U', 'Summon Elf Legend', 'uncommon', 'When Lyn Reinhardt is put into the graveyard from play, you may return target Ancient instant, interrupt, or sorcery card from your graveyard to your hand.', '2/1'),
('U', 'Elrus', '3U', 'Summon Elf Legend', 'uncommon', 'Whenever you successfully cast an Ancient spell, you may tap target creature.', '2/3'),
('U', 'High-Elf Artisan', '1U', 'Summon Elf', 'common', 'Whenever you successfully cast an Ancient spell, High-Elf Artisan gets +2/+2 until end of turn.', '1/3'),
('U', 'Bortecth', '3U', 'Ancient Instant', 'uncommon', "Put target creature on top of owner's library.", ''),
('U', 'Haze', '2U', 'Ancient Sorcery', 'common', "Tap up to two target creatures. Those creatures do not untap during their controller's next untap phase.", ''),
('U', 'Gift of Ichrius', '3U', 'Ancient Sorcery', 'uncommon', 'Draw two cards. If you control any Elves, draw three cards instead.', ''),
('B', 'Skull Soldier', '2B', 'Summon Skeleton', 'common', 'Whenever Skull Soldier blocks or is blocked by any creature, destroy that creature at end of combat.', '2/2'),
('B', 'Undead Tunneller', 'B', 'Summon Skeleton', 'common', '{B}, Sacrifice Undead Tunneller: Target creature cannot block this turn.', '1/1'),
('B', 'Mummy', '2B', 'Summon Ancient Zombie', 'common', 'Mummy cannot attack unless a creature attacked you during the last turn.', '3/3'),
('B', 'Curse', '1B', 'Enchant Creature', 'common', 'Enchanted creature gets -2/-1.', ''),
('B', 'Poison the King', '2B', 'Instant', 'uncommon', "Bury target legend. That legend's controller loses 2 life.", ''),
('R', 'Ball of Fire', '1R', 'Pyromancy Sorcery', 'common', 'Ball of Fire deals 3 damage to target creature. If you control any Ancient cards, Ball of Fire deals 5 damage instead.', ''),
('R', 'Billent', '2R', 'Summon Elemental', 'common', 'Billent cannot attack.\n{R}: Billent deals 1 damage to target attacking creature. Use this ability only once each turn.', '1/4'),
('R', 'Gable', 'R', 'Summon Elemental', 'common', 'If Gable is the target of a spell or effect, bury Gable.', '2/2'),
('R', 'Red Demon', '3R', 'Summon Demon', 'common', 'When Red Demon comes into play, it deals 1 damage to target creature or player. If you control any Ancient cards, it deals 2 damage instead.', '3/2'),
('R', 'Randalf VIII', '2R', 'Summon King Spirit Legend', 'rare', '{2}{R}, {T}: Return target Pyromancy card from your graveyard to your hand.', '2/2'),
('G', 'Grave Pot', '2G', 'Summon Plant', 'uncommon', 'Grave Pot cannot attack.\n{1}{G}, {T}: Grave Pot deals 1 damage to each non-Plant creature.', '0/4'),
('G', 'Stool', 'G', 'Summon Plant Fungus', 'common', 'Stool cannot attack.\nAt the end of combat, destroy all creatures blocked by Stool.', '1/1'),
('G', 'Earth Heal', '1G', 'Instant', 'common', 'Regenerate target creature.\nGain 2 life.', ''),
('G', 'Baltail', '2G', 'Summon Insect', 'common', 'Flying\nBaltail cannot block.', '2/2'),
('G', 'Mogle', '4G', 'Summon Mogle', 'common', 'Trample', '5/4'),
('G', 'Dragon Tree Leaf', '1G', 'Ancient Instant', 'common', 'Destroy target enchantment.\nGain 3 life.', ''),
('A', 'Blood Stone', '1', 'Artifact', 'common', '{1}, {T}, Sacrifice Blood Stone and a creature: Destroy target enchantment.', ''),
('A', 'Light Crystal', '3', 'Ancient Artifact', 'uncommon', '{T}: Add {W} to your mana pool. Play this ability as an interrupt.\n{3}, {T}, Sacrifice Light Crystal: Draw a card.', ''),
('A', 'Water Crystal', '3', 'Ancient Artifact', 'uncommon', '{T}: Add {U} to your mana pool. Play this ability as an interrupt.\n{3}, {T}, Sacrifice Water Crystal: Draw a card.', ''),
('A', 'Fire Crystal', '3', 'Ancient Artifact', 'uncommon', '{T}: Add {R} to your mana pool. Play this ability as an interrupt.\n{3}, {T}, Sacrifice Fire Crystal: Draw a card.', ''),
('A', 'Earth Crystal', '3', 'Ancient Artifact', 'uncommon', '{T}: Add {G} to your mana pool. Play this ability as an interrupt.\n{3}, {T}, Sacrifice Earth Crystal: Draw a card.', ''),
('A', 'Wind Crystal', '3', 'Ancient Artifact', 'uncommon', 'Wind Crystal comes into play tapped.\n{T}: Add two colorless mana to your mana pool. Play this ability as an interrupt.\n{3}, {T}, Sacrifice Wind Crystal: Draw a card.', ''),
('A', 'Dark Crystal', '3', 'Ancient Artifact', 'uncommon', '{T}: Add {B} to your mana pool. Play this ability as an interrupt.\n{3}, {T}, Sacrifice Dark Crystal: Draw a card.', ''),
('A', 'Dragon Crystal', '3', 'Ancient Artifact', 'uncommon', '{T}: Add one mana of any color to your mana pool. This mana may only be used to cast Dragon or Ancient spells. Play this ability as an interrupt.\n{T}, Sacrifice Dragon Crystal: Gain 5 life.', ''),
]
FL={}
def sy(t): return re.sub(r'((?:\{\w\})+)',lambda m:'<sym>'+m[1].replace('{','').replace('}','')+'</sym>',t)
s=['mse version: 2.6.0','game: magic','game version: 2020-04-25','stylesheet: veryold','set info:',"\ttitle: King's Field",'\tset code: KFS','\tcopyright: ','\tautomatic reminder text: ','\tautomatic card numbers: no']
z=zipfile.ZipFile('kfs91.mse-set','w')
for i,(k,n,c,t,r,x,pt) in enumerate(C):
    s+=['card:','\thas styling: false','\tname: '+n,'\tcasting cost: '+c,'\timage: image%d'%i,'\tsuper type: <word-list-type>'+t+'</word-list-type>','\trarity: '+r,'\trule text:']+['\t\t'+sy(l) for l in x.split('\n')]
    if n in FL: s+=['\tflavor text: <i-flavor>'+FL[n]+'</i-flavor>']
    if pt: a,b=pt.split('/'); s+=['\tpower: '+a,'\ttoughness: '+b]
    b=io.BytesIO(); Image.open('/home/claude/kfs/art/'+n.replace("'",'')+'.png').save(b,'PNG'); z.writestr('image%d'%i,b.getvalue())
z.writestr('set','\n'.join(s)+'\n'); z.close()
