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
('W', 'Noel Forester', '2W', 'Summon Human Queen Legend', 'rare', '{T}: Target attacking creature deals no combat damage this turn.\nDuring your upkeep, gain 2 life if you control any Kings.', '1/3'),
('W', 'Zul Arifin', '2W', 'Summon Human Wizard Legend', 'rare', '{1}{W}, {T}: Target creature becomes unblockable until end of turn.\n{1}{W}, {T}: Regenerate target creature.', '1/3'),
('W', 'Bishop', '2W', 'Summon Human Cleric', 'uncommon', 'You may choose not to untap Bishop during your untap phase.\n{1}{W}, {T}: Target creature cannot attack or block as long as Bishop remains tapped.', '1/3'),
('W', 'Earnest Clyde', '3W', 'Summon Human Noble Legend', 'uncommon', 'When Earnest Clyde comes into play, look at the top five cards of your library. Put up to two Knight, Soldier, or King cards from among them into your hand and the rest on the bottom of your library.', '2/3'),
('W', 'Nola Bagil', '1W', 'Summon Human Townsfolk Legend', 'rare', '{1}, Sacrifice Nola Bagil: Target creature permanently loses all abilities and becomes white.', '1/2'),
('W', 'Yvette Bince', '1W', 'Summon Human Townsfolk Legend', 'uncommon', 'When Yvette Bince comes into play, search your library for Sal Estrada or a plains card. Reveal that card to all players and put it into your hand. Reshuffle your library afterwards.', '1/1'),
('W', 'Sal Estrada', '1W', 'Summon Human Knight Legend', 'uncommon', 'Sal Estrada cannot attack or block unless you control Yvette Bince.\n{2}: Ignore this effect until end of turn.', '3/4'),
('W', 'Gatekeeper', '3W', 'Summon Spirit', 'common', 'Gatekeeper can block any number of creatures.\nGatekeeper gets +0/+2 as long as you control any Ancient artifacts.', '2/5'),
('W', 'Living Statue', '2W', 'Summon Statue', 'common', '{1}{W}: Living Statue gets +3/+0 until end of turn. Use this ability only once each turn.', '0/4'),
('W', 'Lua Stone', '1W', 'Summon Statue', 'common', 'Lua Stone gets +1/+1 as long as you control any Ancient cards.', '1/3'),
('U', 'Ichrius', '3U', 'Summon Elf Legend', 'rare', 'Whenever you successfully cast an Ancient instant, interrupt, or sorcery, you may pay {2}{U}. If you do, copy that spell. You may choose new targets for the copy.', '2/4'),
('U', 'Calmathar', '2U', 'Summon Human Wizard Legend', 'rare', "{2}{U}, {T}: All creatures you control gain flying until end of turn.\n{U}: Return Calmathar to owner's hand.", '2/2'),
('U', 'Meryl', '1U', 'Summon Human Fortune-Teller Legend', 'uncommon', 'Play with the top card of your library face up.\n{U}, {T}: Put the top card of your library on the bottom of your library.', '1/2'),
('U', 'Karen Shore', '1U', 'Summon Elf Legend', 'uncommon', 'Sacrifice Karen Shore: Regenerate target creature you control and untap it.', '1/2'),
('U', 'Raymire', '3U', 'Summon Serpent', 'common', 'Raymire cannot be blocked by artifact creatures.\nAll damage dealt to Raymire by artifacts is reduced to 0.\n{U}: +1/-1 until end of turn', '2/4'),
('U', 'Polaris', '2UU', 'Summon Demon', 'uncommon', 'Flying\nPolaris comes into play tapped and does not untap during your untap phase.\n{2}{U}: Untap Polaris.', '4/4'),
('U', 'Crooked Demon', '2U', 'Summon Demon', 'uncommon', "Flying\nDuring your upkeep, flip a coin; target opponent calls heads or tails while coin is in the air. If the flip ends up in that player's favor, he or she gains control of Crooked Demon.", '3/3'),
('B', 'Reinhardt II', '3B', 'Summon Human King Legend', 'rare', 'When Reinhardt II comes into play, you may bury target other legend. If you do, lose 3 life.', '3/3'),
('B', "Reinhardt's Black Knight", '2BB', 'Summon Human Knight Legend', 'rare', "First strike\nWhen Reinhardt's Black Knight is put into the graveyard from play, destroy target nonblack creature.", '3/2'),
('B', 'Demon Lord', '4BB', 'Summon Demon', 'rare', 'Flying\n{2}{B}: Target creature gets -1/-1 until end of turn.', '5/5'),
('B', 'Blood Demon', '3BB', 'Summon Demon', 'rare', 'Blood Demon cannot be blocked except by black creatures and artifact creatures.\nBlood Demon has power and toughness each equal to the number of creature cards in all graveyards.', '*/*'),
('B', 'Death Knight', '3B', 'Summon Knight', 'uncommon', '{B}: First strike until end of turn\n{B}: Trample until end of turn\n{1}{B}: +1/+0 until end of turn', '3/3'),
('B', 'Gill Baccas', '2B', 'Summon Human Thief Legend', 'uncommon', 'If Gill Baccas attacks and is not blocked, gain control of target artifact defending player controls.\n{1}, Sacrifice an artifact: Gain 3 life.', '1/2'),
('B', 'Soldier of Necron', '1B', 'Summon Human Soldier', 'common', '{B}: All damage dealt to target legend you control this turn is dealt to Soldier of Necron instead.', '2/1'),
('B', 'Skull Demon', '2B', 'Summon Skeleton Demon', 'common', 'Whenever Skull Demon damages a player, that player chooses and discards a card.', '2/2'),
('B', 'Wall Ghost', '1B', 'Summon Wall', 'common', "Whenever Wall Ghost blocks a creature, that creature's controller loses 1 life and you gain 1 life.", '1/4'),
('B', 'Phantom', '2B', 'Summon Ghost', 'common', 'Swampwalk (If defending player controls any swamps, this creature is unblockable.)\n{B}{B}: Tap target land. Use this ability only once each turn.', '2/2'),
('R', 'Shaddam', '3RR', 'Summon Human Wizard Legend', 'rare', 'When Shaddam comes into play, put a One-Eyed Giant token into play. Treat this token as a 4/4 red creature.', '2/2'),
('R', 'Dragomaster', '3RR', 'Summon Dragon Soldier', 'rare', 'Rampage: 2\nWhen Dragomaster comes into play, you may search your library for a Dragonewt card and put that card into play. Reshuffle your library afterwards.', '4/4'),
('R', 'Skeleton of the Giant', '3R', 'Summon Ancient Skeleton Giant Legend', 'uncommon', 'When Skeleton of the Giant comes into play, you may destroy target artifact or Golem.', '3/3'),
('R', 'Jens Stensland', '2R', 'Summon Dwarf Legend', 'uncommon', '{T}, Tap an untapped artifact you control: Target creature gets +2/+2 until end of turn. If that artifact is Ancient, the creature gets +3/+3 instead.', '1/3'),
('R', 'Heinz Ruhart', '1R', 'Summon Human Minstrel Legend', 'uncommon', 'Heinz Ruhart cannot attack or block.\n{1}{R}, {T}: All attacking creatures get +1/+0 until end of turn.', '1/1'),
('R', 'Alchemine', '3R', 'Summon Spider', 'uncommon', 'If Alchemine attacks and is not blocked, you may choose to have it deal no combat damage this turn. If you do, Alchemine deals 4 damage to target creature.', '2/3'),
('R', 'Lizard Man', '2R', 'Summon Lizard', 'common', '{R}, Choose and discard a card: Lizard Man deals 1 damage to target creature or player.', '2/2'),
('R', 'Garan Lizard', '1R', 'Summon Lizard', 'common', 'Garan Lizard gets +2/+0 as long as any opponent controls any artifacts.', '2/1'),
('R', 'Garan Tess', '2R', 'Summon Dwarf', 'common', '{1}, Sacrifice a land: Garan Tess deals 2 damage to target creature without flying.', '3/2'),
('R', 'Reik', '3R', 'Summon Insect', 'common', 'Flying\nWhenever Reik is damaged by a source, reduce that damage by 1.', '2/2'),
('G', 'Ungrund', '3G', 'Summon Human Wizard Legend', 'rare', '{2}{G}, {T}: Put a Golem token into play. Treat this token as a 3/3 green creature.\nWhen you control three or more Golems, bury Ungrund.', '1/3'),
('G', 'John Creel', '2G', 'Summon Elf Guardian Legend', 'rare', 'No more than two creatures can attack you each turn.', '1/4'),
('G', 'Shell Dragon', '4G', 'Summon Dragon', 'uncommon', 'As long as Shell Dragon is untapped, all damage dealt to it is reduced to 0.', '4/3'),
('G', 'Hedge Spider', '3G', 'Summon Spider', 'uncommon', 'Can block creatures with flying.\nWhenever any artifact is put into the graveyard from play, you may draw a card.', '2/4'),
('G', 'Withered Reaper', '4G', 'Summon Plant', 'uncommon', 'Whenever a creature damaged by Withered Reaper this turn is put into the graveyard, draw a card and gain 2 life.', '4/4'),
('G', 'Snail Knight', '3G', 'Summon Snail', 'common', 'Sacrifice a permanent: Snail Knight gets +1/+1 until end of turn.', '2/4'),
('G', 'Red Eye', '2G', 'Summon Spider', 'common', 'Can block creatures with flying.\n{4}{G}: +4/+4 until end of turn', '1/4'),
('G', 'Hell Worm', '2G', 'Summon Worm', 'uncommon', 'When Hell Worm comes into play, sacrifice a land.\nWhen Hell Worm is put into the graveyard from play, search your library for up to two basic land cards and put them into play tapped. Reshuffle your library afterwards.', '4/4'),
('G', 'Scorpion', '2G', 'Summon Scorpion', 'uncommon', "Whenever Scorpion damages a creature or player, it deals 2 damage to that creature or player at the beginning of the next turn's upkeep.", '2/2'),
('G', 'Viper', '1G', 'Summon Snake', 'common', 'Forestwalk (If defending player controls any forests, this creature is unblockable.)\nViper gets +2/+2 as long as you control five or more lands.', '1/1'),
('M', 'Orladin the Great Archmage', 'WUBRG', 'Summon Ancient Human Wizard Legend', 'mythic rare', 'Orladin cannot be destroyed.\nDuring your upkeep, search your library for an Ancient card. Reveal that card to all players and put it into your hand. Reshuffle your library afterwards.', '5/5'),
('M', 'King Harvine', '3UR', 'Summon Human King Wizard Legend', 'mythic rare', "Flying\nWhen King Harvine comes into play, return all other creatures without flying to owners' hands.", '4/4'),
('M', 'Rally Kelvim', '1WU', 'Summon Human Wizard Legend', 'uncommon', 'Skip your discard phase.\n{1}{W}, {T}: Gain 1 life for each card in your hand.', '1/3'),
('A', 'Bitt', '3', 'Artifact Creature', 'rare', '{2}: Target spell that has a single target now targets Bitt instead, if Bitt is a legal target. Play this ability as an interrupt.\nWhenever Bitt is the target of a spell, gain 2 life.', '0/5'),
('A', 'Mecha-Demon Lord', '7', 'Artifact Creature', 'rare', 'Flying\n{4}, {T}: Mecha-Demon Lord deals 4 damage to target creature.', '5/5'),
('A', 'Copper Knight', '4', 'Artifact Creature', 'uncommon', 'As long as Copper Knight is untapped, other artifacts you control cannot be the target of spells or effects controlled by any opponent.', '3/3'),
('A', 'Promeus Golem', '4', 'Artifact Creature', 'uncommon', 'Counts as a Golem\nDuring your upkeep, pay {2} or tap Promeus Golem and it deals 2 damage to you.', '5/5'),
('A', 'Mecha-Reik', '4', 'Artifact Creature', 'common', 'Flying\n{3}: Regenerate', '2/2'),
('A', 'Mecha-Termite', '2', 'Artifact Creature', 'common', 'Counts as an Insect\n{2}, Sacrifice Mecha-Termite: Destroy target artifact.', '1/2'),
]
FL={}
def sy(t): return re.sub(r'((?:\{\w\})+)',lambda m:'<sym>'+m[1].replace('{','').replace('}','')+'</sym>',t)
s=['mse version: 2.6.0','game: magic','game version: 2020-04-25','stylesheet: veryold','set info:',"\ttitle: King's Field",'\tset code: KFS','\tcopyright: ','\tautomatic reminder text: ','\tautomatic card numbers: no']
z=zipfile.ZipFile('kfs147.mse-set','w')
for i,(k,n,c,t,r,x,pt) in enumerate(C):
    s+=['card:','\thas styling: false','\tname: '+n,'\tcasting cost: '+c,'\timage: image%d'%i,'\tsuper type: <word-list-type>'+t+'</word-list-type>','\trarity: '+r,'\trule text:']+['\t\t'+sy(l) for l in x.split('\n')]
    if n in FL: s+=['\tflavor text: <i-flavor>'+FL[n]+'</i-flavor>']
    if pt: a,b=pt.split('/'); s+=['\tpower: '+a,'\ttoughness: '+b]
    b=io.BytesIO(); Image.open('/home/claude/kfs/art/'+n.replace("'",'')+'.png').save(b,'PNG'); z.writestr('image%d'%i,b.getvalue())
z.writestr('set','\n'.join(s)+'\n'); z.close()
