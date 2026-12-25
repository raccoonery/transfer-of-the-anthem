"""Who holds the anthem? No model inference, just the tokenizer assets on this laptop."""
import json, hashlib,gc
from pathlib import Path
from tokenizers import Tokenizer, __version__
root=Path(__file__).resolve().parent
specimens=['chrysanthemum','chrysanthemums']
rows={};skip={}
for f in sorted((Path.home()/'.cache/toks').glob('*/tokenizer.json')):
    try:
        t=Tokenizer.from_file(str(f)); results=[]
        for word in specimens:
            e=t.encode(' '+word,add_special_tokens=False)
            results.append({'ids':e.ids,'tokens':e.tokens,'offsets':e.offsets})
        rows[f.parent.name]={'sha256':hashlib.sha256(f.read_bytes()).hexdigest(),'readings':results}
        del t; gc.collect()
    except Exception as exc:skip[f.parent.name]=str(exc)
j={'tokenizers_version':__version__,'prefix':' ','add_special_tokens':False,'words':specimens,'assets':rows,'skipped':skip}
(root/'flower-census.json').write_text(json.dumps(j,indent=1)+'\n'); print(len(rows),'read,',len(skip),'skipped')
from collections import defaultdict
g=defaultdict(list)
for name,row in rows.items():
 key=tuple(tuple(t.lstrip('Ġ▁') for t in reading['tokens']) for reading in row['readings']);g[key].append(name)
for k,v in sorted(g.items(),key=lambda kv:-len(kv[1])):print(' / '.join('·'.join(r) for r in k),len(v),', '.join(v))
