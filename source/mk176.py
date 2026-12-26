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
('W', 'Homing Flash', '3W', 'Instant', 'uncommon', 'Homing Flash deals 5 damage divided any way you choose among any number of target attacking or blocking creatures.', ''),
('W', 'Healing', 'W', 'Instant', 'common', 'Gain 4 life. If you control any Wizards, gain 7 life instead.', ''),
('W', 'Light', '1W', 'Instant', 'common', "All black creatures get -1/-1 until end of turn.\nDraw a card at the beginning of the next turn's upkeep.", ''),
('W', 'Resist Fire', 'W', 'Instant', 'common', 'Target creature gets +0/+3 until end of turn. All damage dealt to that creature by red sources this turn is reduced to 0.', ''),
('U', 'Dispoison', 'U', 'Instant', 'common', "Untap target creature and destroy all enchantments on it.\nDraw a card at the beginning of the next turn's upkeep.", ''),
('U', 'Hovering Ice Storm', '1U', 'Enchant Creature', 'common', "Enchanted creature gets -2/-0.\nDuring the upkeep of enchanted creature's controller, Hovering Ice Storm deals 1 damage to that creature.", ''),
('U', 'Falling Water', '1U', 'Interrupt', 'common', 'Counter target red or artifact spell.', ''),
('U', 'Missile Shield', '1U', 'Enchantment', 'uncommon', 'Whenever you are damaged by a source other than an attacking creature, reduce that damage by 2.', ''),
('U', 'Warped Tornado', '2UU', 'Sorcery', 'uncommon', "Return target creature and all other creatures with the same power to owners' hands.", ''),
('B', 'Paralysis', '1B', 'Instant', 'common', "Target creature cannot attack, block, or use any abilities this turn.\nDraw a card at the beginning of the next turn's upkeep.", ''),
('B', 'Utter Darkness', '2B', 'Instant', 'common', 'Bury target creature with power no greater than 3. If you control any Ancient cards, bury target creature with power no greater than 5 instead.', ''),
('R', "Thedek's Flame", '3R', 'Pyromancy Sorcery', 'rare', "Thedek's Flame deals 4 damage to target creature or player.\nDuring your upkeep, if Thedek's Flame is in your graveyard, you may pay {3}{R}{R} to put Thedek's Flame into your hand.", ''),
('G', 'Stone', '1G', 'Sorcery', 'common', 'Stone deals 4 damage to target creature unless its controller pays {2}.', ''),
('G', 'Earth Wave', '2G', 'Sorcery', 'common', 'Creatures without flying cannot block this turn.', ''),
('M', 'Meteor', '3RG', 'Pyromancy Sorcery', 'rare', 'Meteor deals 6 damage to target creature and 2 damage to each other creature without flying.', ''),
('M', "Seath's Cursed Waters", '3WU', 'Ancient Sorcery', 'rare', "Seath's Cursed Waters deals 2 damage to each creature target opponent controls. Gain 4 life.", ''),
('L', 'Quist', '', 'Land', 'common', 'Quist comes into play tapped.\nWhen Quist comes into play, gain 1 life.\n{T}: Add {W} or {U} to your mana pool.', ''),
('L', 'Underworld Prison', '', 'Land', 'common', 'Underworld Prison comes into play tapped.\nWhen Underworld Prison comes into play, gain 1 life.\n{T}: Add {U} or {B} to your mana pool.', ''),
('L', 'Passage of Death', '', 'Land', 'common', 'Passage of Death comes into play tapped.\nWhen Passage of Death comes into play, gain 1 life.\n{T}: Add {B} or {R} to your mana pool.', ''),
('L', 'Valley of Garan', '', 'Land', 'common', 'Valley of Garan comes into play tapped.\nWhen Valley of Garan comes into play, gain 1 life.\n{T}: Add {R} or {G} to your mana pool.', ''),
('L', 'Ralugo', '', 'Land', 'common', 'Ralugo comes into play tapped.\nWhen Ralugo comes into play, gain 1 life.\n{T}: Add {G} or {W} to your mana pool.', ''),
('L', 'Garrison Barracks', '', 'Land', 'uncommon', 'Garrison Barracks comes into play tapped.\n{T}: Add {W} to your mana pool.\n{1}{W}, {T}: Target Soldier gets +1/+2 until end of turn.', ''),
('L', 'Lake Noel', '', 'Land', 'uncommon', 'Lake Noel comes into play tapped.\n{T}: Add {U} to your mana pool.\n{1}{U}, {T}: Target creature becomes unblockable until end of turn.', ''),
('L', "Mage's Lighthouse", '', 'Land', 'uncommon', '{T}: Add one colorless mana to your mana pool.\n{T}: Add {R}{R} to your mana pool. This mana may only be used to cast Pyromancy spells.', ''),
('L', "Termite's Nest", '', 'Land', 'uncommon', "Termite's Nest comes into play tapped.\n{T}: Add {G} to your mana pool.\n{4}{G}, {T}: Put a Termite token into play. Treat this token as a 1/1 green Insect creature.", ''),
('L', "Necron's Coliseum", '', 'Legendary Land', 'rare', '{T}: Add one colorless mana to your mana pool.\n{3}, {T}: Choose target creature you control and target creature an opponent controls. Each deals damage equal to its power to the other.', ''),
('L', 'Verdite Castle', '', 'Legendary Land', 'rare', 'Verdite Castle comes into play tapped unless you pay 2 life.\n{T}: Add {W} or {B} to your mana pool. If you control any Kings, add {W}{B} to your mana pool instead.', ''),
('L', 'Tree of the Dragon King', '', 'Legendary Land', 'rare', 'Tree of the Dragon King comes into play tapped.\n{T}: Add {G} to your mana pool.\n{3}, {T}: Draw a card. Use this ability only if you control any Ancient cards.', ''),
]
FL={}
def sy(t): return re.sub(r'((?:\{\w\})+)',lambda m:'<sym>'+m[1].replace('{','').replace('}','')+'</sym>',t)
s=['mse version: 2.6.0','game: magic','game version: 2020-04-25','stylesheet: veryold','set info:',"\ttitle: King's Field",'\tset code: KFS','\tcopyright: ','\tautomatic reminder text: ','\tautomatic card numbers: no']
z=zipfile.ZipFile('kfs176.mse-set','w')
for i,(k,n,c,t,r,x,pt) in enumerate(C):
    s+=['card:','\thas styling: false','\tname: '+n,'\tcasting cost: '+c,'\timage: image%d'%i,'\tsuper type: <word-list-type>'+t+'</word-list-type>','\trarity: '+r,'\trule text:']+['\t\t'+sy(l) for l in x.split('\n')]
    if n in FL: s+=['\tflavor text: <i-flavor>'+FL[n]+'</i-flavor>']
    if pt: a,b=pt.split('/'); s+=['\tpower: '+a,'\ttoughness: '+b]
    b=io.BytesIO(); Image.open('/home/claude/kfs/art/'+n.replace("'",'')+'.png').save(b,'PNG'); z.writestr('image%d'%i,b.getvalue())
z.writestr('set','\n'.join(s)+'\n'); z.close()
