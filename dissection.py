"""Replay the two specific ASCII-word BPE cuts, not a general tokenizer emulator."""
import json
from pathlib import Path
from collections import defaultdict
p=Path(__file__).resolve().parent;j=json.loads((p/'flower-census.json').read_text());out={}
for name,mark in [('gpt-oss','Ġ'),('gemma3','▁')]:
    m=json.loads((Path.home()/'.cache/toks'/name/'tokenizer.json').read_text())['model']; assert m['type']=='BPE';print(name,'ignore_merges:',m['ignore_merges']); words=[mark+w for w in j['words']]; rank={tuple(x):i for i,x in enumerate(m['merges']) if any(''.join(x) in w for w in words)};out[name]=[]
    for index,w in enumerate(words):
        parts=list(w); trace=[];shortcut=bool(m['ignore_merges'] and w in m['vocab'])
        while len(parts)>1:
            candidates=[(rank[t],i,t) for i,t in enumerate(zip(parts,parts[1:])) if t in rank];
            if not candidates:break
            r,i,(a,b)=min(candidates);parts[i:i+2]=[a+b];trace.append({'merge_rank':r,'lhs':[a,b],'pieces':parts[:]})
        assert parts==j['assets'][name]['readings'][index]['tokens'];print(w,'whole-word shortcut' if shortcut else 'ranked merges',[(s['merge_rank'],'+'.join(s['lhs'])) for s in trace]);out[name].append({'input':w,'whole_word_shortcut':shortcut,'replay':trace})
(p/'dissection.json').write_text(json.dumps(out,ensure_ascii=False,indent=1)+'\n')
