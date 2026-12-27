"""Give the old-style sets type lines Cockatrice can search. The card pictures keep their 1990s wording."""
import re,sys,xml.etree.ElementTree as E
from xml.sax.saxutils import unescape
TOK={'Skeleton (KFS)':'Skeleton','Skeleton (DBG)':'Skeleton','Ghost Beast':'Ghost Beast','Black Flame Dragon':'Dragon','Two-Headed Dragon (KFS)':'Dragon','One-Eyed Giant':'Giant','Golem':'Golem'}
def modern(t,name,text):
    if ' — ' in t: return t
    w=t.split(); leg='Legendary ' if ('Legend' in w or 'Legendary' in w) else ''; w=[x for x in w if x not in('Legend','Legendary')]
    m=re.match(r'Counts as an? ([A-Z][\w\- ]*)',text); m=m[1].strip().split() if m else []
    if t=='Enchant World': return 'World Enchantment'
    if t=='Enchant Creature': return 'Enchantment — Aura'
    if w[0]=='Summon': b,s='Creature',w[1:]
    elif t=='Token Creature': b,s='Token Creature',m or TOK.get(name,'').split()
    elif t=='Artifact Creature': b,s=t,m
    elif t=='Basic Land': return t
    elif w[-1]=='Interrupt': b,s='Instant',w[:-1]+['Interrupt']
    else: b,s=w[-1],w[:-1]
    return leg+b+(' — '+' '.join(s) if s else '')
def fix(s):
    log=[]
    def one(m):
        c=m[0]; n=unescape(re.search('<name>(.*?)</name>',c)[1]); x=unescape(re.search('<text>(.*?)</text>',c,re.S)[1]); t=re.search('<type>(.*?)</type>',c)[1]; u=modern(t,n,x)
        if u!=t: log.append((n,t,u))
        return c.replace(f'<type>{t}</type>',f'<type>{u}</type>',1)
    return re.sub(r'<card>.*?</card>',one,s,flags=re.S),log
if __name__=='__main__':
    for p in sys.argv[1:]:
        s,l=fix(open(p,encoding='utf8').read()); E.fromstring(s.encode()); open(p,'w',encoding='utf8').write(s); print(p,len(l),'type lines updated')
