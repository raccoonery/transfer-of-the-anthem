from pathlib import Path
import json,base64
p=Path(__file__).resolve().parent;j=json.loads((p/'flower-census.json').read_text());d={name:[r['tokens'] for r in v['readings']] for name,v in j['assets'].items()};a=['data:audio/wav;base64,'+base64.b64encode((p/(w+'.wav')).read_bytes()).decode() for w in j['words']];s=(p/'handbill.html').read_text().replace('__DATA__',json.dumps(d)).replace('__PLATE__',(p/'plate.svg').read_text()).replace('__AUDIO__',json.dumps(a));(p/'index.html').write_text(s)
