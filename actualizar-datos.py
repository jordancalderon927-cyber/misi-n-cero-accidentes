from pathlib import Path
import json
p=Path(__file__).parent/'data'
d=json.loads((p/'retos_sst.json').read_text(encoding='utf-8'))
(p/'retos-local.js').write_text('window.RETOS_SST = '+json.dumps(d,ensure_ascii=False)+';\n',encoding='utf-8')
