import re,os,json,glob,uuid
from xml.sax.saxutils import escape
from PIL import Image,ImageDraw
REPO='/home/claude/king-field-set'; VER=3; NEWV={'Living Statue':4,'Lua Stone':4,'Phantom':4,'Mummy':4,'Stool':4,'Walwind':4,'Ghost Beast':4,'Villager':4,"Necron's Coliseum": 4, 'Seath': 4, 'Wind Cutter': 4, 'Utter Darkness': 4, "Guyra's Dimension": 4, 'Imperial Guard': 4, 'Houser Forester': 4, 'Alexander': 4, 'Jean Alfred Forester': 4, 'Vallad': 4, 'Lyle Forester': 4, 'David Silviera': 4, 'Juedds Kross': 4, 'Reinhardt III': 4, 'Evil Dark Magician': 4, 'Garnabus': 4, 'Necron': 4, 'King Alfred': 4, 'Watts Virgil': 4, 'Basque Crize': 4, 'Verdite Armored Infantry': 4, 'Poison the King': 4, 'Noel Forester': 4, 'Zul Arifin': 4, 'Bishop': 4, 'Earnest Clyde': 4, 'Nola Bagil': 4, 'Yvette Bince': 4, 'Sal Estrada': 4, 'Calmathar': 4, 'Meryl': 4, 'Reinhardt II': 4, "Reinhardt's Black Knight": 4, 'Gill Baccas': 5, 'Soldier of Necron': 4, 'Shaddam': 4, 'Heinz Ruhart': 4, 'Ungrund': 4, 'Orladin the Great Archmage': 4, 'King Harvine': 4, 'Rally Kelvim': 4, 'Priscilla Gomez': 4, 'Wilfred Light': 4} # raise a card's number when its picture changes
ns={'L':'Reshuffle your library afterwards.'}
def rows(f):
    return [eval(l.rstrip(','),ns) for l in open(f).read().split('\n') if l.startswith("('")]
parts=[(f,rows(f)) for f in ('mk25.py','mk50.py','mk91.py','mk147.py','mk176.py','mk186.py','mk200.py','mk206.py')]; cards=[c for _,p in parts for c in p]; FOLD={c[1]:'kfs'+f[2:-3] for f,p in parts for c in p}; src=open('mktok.py').read(); toks=eval(re.search(r'^C=(\[.*\])$',src,re.M)[1]); COL=eval(re.search(r'^COL=(\{.*\})$',src,re.M)[1])
slug=lambda n:re.sub(r'[^a-z0-9]+','-',n.lower().replace("'",'')).strip('-')
def pic(d,n,out):
    im=Image.open(f"{d}/{n.replace(chr(39),'')}.png").convert('RGB')
    for c in((0,0),(im.width-1,0),(0,im.height-1),(im.width-1,im.height-1)): ImageDraw.floodfill(im,c,(0,0,0),thresh=90)
    im.save(out,quality=93,subsampling=0)
os.makedirs(REPO+'/cards',exist_ok=True)
for f in glob.glob(REPO+'/cards/*.jpg'): os.remove(f)
O=lambda s:''.join(q for q in 'WUBRG' if q in s); D={'white':'W','blue':'U','black':'B','red':'R','green':'G'}
URL='https://raw.githubusercontent.com/Gh0stwen/king-field-set/main/cards/%s.jpg?v='+str(VER)
def mt(t): return 'Enchantment' if t.startswith('Enchant') else 'Creature' if 'Summon' in t or 'Creature' in t else 'Instant' if 'Interrupt' in t else next(q for q in('Land','Artifact','Enchantment','Instant','Sorcery') if q in t)
row={'Land':0,'Creature':2,'Instant':3,'Sorcery':3,'Artifact':1,'Enchantment':1}
x=['<?xml version="1.0" encoding="UTF-8"?>','<cockatrice_carddatabase version="4">',"<sets><set><name>KFS</name><longname>King's Field</longname><settype>Custom</settype><releasedate>2015-12-25</releasedate></set></sets>",'<cards>']
def add(n,cost,t,ra,tx,pt,num,s,col=None,extra=''):
    col=O(cost) if col is None else col; ident=O(col+''.join(re.findall(r'\{([WUBRG])\}',tx))); q=re.findall(r'\d+|[WUBRG]',cost); m=mt(t)
    p=f'<layout>normal</layout><side>front</side><type>{t}</type><maintype>{m}</maintype>'+(f'<manacost>{cost}</manacost>' if cost else '')+f'<cmc>{sum(int(a) if a.isdigit() else 1 for a in q)}</cmc>'+(f'<colors>{col}</colors>' if col else '')+(f'<coloridentity>{ident}</coloridentity>' if ident else '')+(f'<pt>{pt}</pt>' if pt else '')
    x.append(f'<card><name>{escape(n)}</name><text>{escape(tx)}</text><prop>{p}</prop><set rarity="{ra.split()[0]}" uuid="{uuid.uuid5(uuid.NAMESPACE_URL,"KFS"+n)}" num="{num}" picurl="{(URL%s).replace('?v=3','?v='+str(NEWV.get(n,3)))}">KFS</set>{extra}<tablerow>{row[m]}</tablerow></card>')
for i,(k,n,c,t,r,tx,pt) in enumerate(cards,1):
    pic(FOLD[n],n,f'{REPO}/cards/{slug(n)}.jpg'); add(n,c,t,r,tx,pt,i,slug(n))
BY={'Villager':[('David Silviera',2)],'Skeleton':[('Skull Master',0)],'Ghost Beast':[('Walwind',0)],'Black Flame Dragon':[("Thedek's Summoning",2)],'Termite':[('Queen Termite',0),("Termite's Nest",0)],'Two-Headed Dragon':[('Shudom',0)],'One-Eyed Giant':[('Shaddam',0)],'Golem':[('Ungrund',0)]}
for i,(k,n,_,t,r,tx,pt) in enumerate(toks,1):
    pic('kfstok',n,f'{REPO}/cards/token-{slug(n)}.jpg'); nm=n+' (KFS)' if n in('Skeleton','Two-Headed Dragon') else n
    add(nm,'',t,r,tx,pt,f'T{i}','token-'+slug(n),D[COL[n]],''.join('<reverse-related'+(f' count="{q}"' if q else '')+f'>{b}</reverse-related>' for b,q in BY[n])+'<token>1</token>')
x+=['</cards>','</cockatrice_carddatabase>']; open('/mnt/user-data/outputs/04.KingsField.xml','w',encoding='utf8').write('\n'.join(x))
json.dump([dict(name=n,cost=c,type=t,rarity=r,text=tx,pt=pt) for k,n,c,t,r,tx,pt in cards],open('/home/claude/kfs/cards.json','w'),indent=1,ensure_ascii=False)
import collections; print(len(cards),len({c[1] for c in cards}),collections.Counter(c[4] for c in cards),collections.Counter(O(c[2]) or 'none' for c in cards))
assert all(len({c[1]} & set(r[1] for r in cards)) for c in cards)
