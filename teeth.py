"""Cut only after the letter settles. Tokenizer assets stay in ~/.cache/toks."""
from pathlib import Path
import json, re, itertools, collections
from tokenizers import Tokenizer
HERE=Path(__file__).resolve().parent
names='gpt-oss llama3 gemma3 qwen3 granite4'.split()
words=set(re.findall(r'(?m)^[a-z]{2,18}$',Path('/usr/share/dict/american-english').read_text()))
pairs=sorted((w[:-1],w) for w in words if w[:-1] in words)
wlist=sorted(set(itertools.chain.from_iterable(pairs)))
bites={w:[] for w in wlist}
for name in names:
    t=Tokenizer.from_file(str(Path.home()/'.cache/toks'/name/'tokenizer.json'))
    for i in range(0,len(wlist),2000):
        sl=wlist[i:i+2000]
        for w,e in zip(sl,t.encode_batch([' '+w for w in sl],add_special_tokens=False)):
            bites[w].append(e.tokens)
rows=[]
for a,b in pairs:
    ds=[len(x)-len(y) for x,y in zip(bites[a],bites[b])]
    if max(ds)>0:rows.append((a,b,ds))
print(len(pairs),'dictionary pairs;',len(rows),'give change in at least one mouth')
for heading,key in [('all',lambda d:sum(i>0 for i in d)),('split',lambda d:max(d)-min(d)),('huge',lambda d:max(d))]:
    sort=sorted(rows,key=lambda r:-key(r[2]));from random import Random
    top=[r for r in sort if key(r[2])==key(sort[0][2])];print(heading,len(top),Random(42).sample(top,min(len(top),20)))
for a,b,ds in rows:
    if b in 'sardine salt butter olives bacon waffle spinach chowder sauerkraut lobsters onion oranges jams grits innards haggis pork yeast cheese wine pickle crisps limes flounder donuts liquor quinces tarts pheasant treats steaks dessert cream peas bratwurst skulls teeth spleens tongue thumbs radishes'.split(): print('SPECIAL',a,b,ds)
(HERE/'larder.json').write_text(json.dumps({'jaws':names,'tested':len(pairs),'rows':[[a,b,bites[a],bites[b]] for a,b,ds in rows]},separators=(',',':')))
