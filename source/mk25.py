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
('W', 'Imperial Guard', '2W', 'Summon Human Soldier', 'common', 'Attacking does not cause Imperial Guard to tap.', '3/2'),
('W', 'Houser Forester', '1WW', 'Summon Human Soldier Legend', 'rare', 'First strike\nAll other Soldiers you control get +1/+1.', '2/2'),
('W', "Orladin's Judgement", '4WW', 'Ancient Sorcery', 'rare', "Orladin's Judgement deals 7 damage divided any way you choose among any number of target creatures. Gain 7 life.", ''),
('W', 'Seath', '4WW', 'Summon Ancient Dragon Legend', 'mythic rare', 'Flying\nGain 1 life for every 1 damage Seath deals.\nWhen Seath comes into play, gain control of target creature as long as you control Seath.', '4/4'),
('U', 'Refma', '1U', 'Summon Elf Spirit', 'common', "Flying\nWhenever Refma damages a player, tap target land that player controls. That land does not untap during its controller's next untap phase.", '1/2'),
('U', 'Leon Shore', '2U', 'Summon Elf Legend', 'rare', '{3}{U}, {T}, Sacrifice an artifact: Search your library for an Ancient artifact card and put it into play. Reshuffle your library afterwards.', '1/3'),
('U', 'Refusal', '1UU', 'Ancient Interrupt', 'rare', 'Counter target spell. Prevent all damage dealt to you this turn.', ''),
('U', 'Alexander', '2UU', 'Summon Human Champion Legend', 'mythic rare', 'When Alexander comes into play, search your library or graveyard for an Ancient artifact card. Reveal that card to all players and put it into your hand. Reshuffle your library afterwards.\n{3}{U}, Sacrifice Alexander: Exile target nonland permanent.', '3/3'),
('B', 'Restless Bones of Melanat', '1B', 'Summon Skeleton', 'common', 'Restless Bones of Melanat attacks each turn if able.\n{B}: Regenerate', '2/2'),
('B', 'Skull Master', '2BB', 'Summon Skeleton', 'rare', 'All other Skeletons you control get +1/+1.\n{1}{B}, {T}: Put a Skeleton token into play. Treat this token as a 1/1 black creature.\nIf Skull Master is damaged by a red source, bury Skull Master.', '2/2'),
('B', 'Old Hand', '2B', 'Summon Skeleton Pirate Legend', 'uncommon', 'When Old Hand is put into the graveyard from play, you may search your library for an artifact card. Reveal that card to all players and put it into your hand. Reshuffle your library afterwards.', '2/2'),
('B', 'Guyra', '5BB', 'Summon Ancient Dragon Legend', 'mythic rare', 'Flying\nDuring your upkeep, target opponent buries a creature he or she controls.\nIf Moonlight Sword is in play, you may pay {3}{B}{B} during your upkeep to return Guyra from your graveyard to play.', '6/6'),
('R', 'Salamander', '1R', 'Summon Elemental', 'uncommon', 'Salamander cannot attack.\n{R}, {T}: Salamander deals 1 damage to target creature or player.', '1/3'),
('R', 'Fire Storm', '3R', 'Pyromancy Sorcery', 'uncommon', 'Fire Storm deals 3 damage to target creature and 1 damage to each other creature its controller controls.', ''),
('R', "Thedek's Summoning", '4RR', 'Ancient Pyromancy Sorcery', 'rare', 'Put two Black Flame Dragon tokens into play. Treat these tokens as 4/4 red creatures with flying that can attack the turn they come into play. Exile them at end of turn.', ''),
('R', 'Jean Alfred Forester', '1RR', 'Summon Human Champion Legend', 'mythic rare', 'First strike\nJean can attack the turn he comes into play.', '4/3'),
('G', 'Mantrap', '1G', 'Summon Plant', 'common', "Mantrap cannot attack.\nCreatures blocked by Mantrap do not untap during their controller's next untap phase.", '1/5'),
('G', 'Head Eater', '3G', 'Summon Plant', 'uncommon', "When Head Eater comes into play, exile target creature an opponent controls with power no greater than 3. When Head Eater leaves play, return that creature to play under its owner's control.", '3/3'),
('G', 'Queen Termite', '3GG', 'Summon Insect', 'rare', 'Queen Termite cannot attack.\nDuring your upkeep, put a Termite token into play. Treat this token as a 1/1 green Insect creature.', '3/6'),
('G', 'Vallad', '4GG', 'Summon Ancient Dragon Legend', 'mythic rare', 'Draw one extra card during your draw phase.\nWhen Vallad is put into the graveyard from play, search your library for Seath or Guyra. Reveal that card to all players and put it into your hand. Reshuffle your library afterwards.', '0/8'),
('M', 'Lyle Forester', '1WUR', 'Summon Human Champion Legend', 'mythic rare', 'First strike\nYour Ancient spells cost {1} less to play.\nLyle gets +1/+1 for each Ancient card you control.', '3/3'),
('A', 'Moonlight Sword', '3', 'Ancient Artifact', 'mythic rare', '{1}, {T}: Target creature gets +3/+3 and gains first strike until end of turn.\n{1}, {T}: Bury target white Dragon.', ''),
('A', 'Dark Slayer', '3', 'Ancient Artifact', 'mythic rare', '{1}, {T}: Target creature gets +2/+2 and gains protection from the color of your choice other than white until end of turn.\n{1}, {T}: Bury target black Dragon.', ''),
('A', 'Skull Trap', '2', 'Artifact Creature', 'common', 'Counts as a Skeleton\n{1}, Sacrifice Skull Trap: Remove target attacking creature from combat.', '1/3'),
('L', "Seath's Fountain", '', 'Land', 'uncommon', '{T}: Add one colorless mana to your mana pool.\n{2}, {T}: Gain 2 life.', ''),
]
FL={"Restless Bones of Melanat":'"They can be revived until they are completely destroyed."'}
def sy(t): return re.sub(r'((?:\{\w\})+)',lambda m:'<sym>'+m[1].replace('{','').replace('}','')+'</sym>',t)
s=['mse version: 2.6.0','game: magic','game version: 2020-04-25','stylesheet: veryold','set info:',"\ttitle: King's Field",'\tset code: KFS','\tcopyright: ','\tautomatic reminder text: ','\tautomatic card numbers: no']
z=zipfile.ZipFile('kfs25.mse-set','w')
for i,(k,n,c,t,r,x,pt) in enumerate(C):
    s+=['card:','\thas styling: false','\tname: '+n,'\tcasting cost: '+c,'\timage: image%d'%i,'\tsuper type: <word-list-type>'+t+'</word-list-type>','\trarity: '+r,'\trule text:']+['\t\t'+sy(l) for l in x.split('\n')]
    if n in FL: s+=['\tflavor text: <i-flavor>'+FL[n]+'</i-flavor>']
    if pt: a,b=pt.split('/'); s+=['\tpower: '+a,'\ttoughness: '+b]
    b=io.BytesIO(); Image.open('/home/claude/kfs/art/'+n.replace("'",'')+'.png').save(b,'PNG'); z.writestr('image%d'%i,b.getvalue())
z.writestr('set','\n'.join(s)+'\n'); z.close()
