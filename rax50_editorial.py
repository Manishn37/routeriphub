"""Apply the approved revision to the RAX50 setup sheet only."""
from pathlib import Path
import json
import re
from extender_editorial_updates import apply, BASE

def render(existing):
    path=Path(__file__).parent/'router_updates'/'netgear-nighthawk-rax50.json'
    payload=json.loads(path.read_text(encoding='utf-8'))
    revised=apply(existing,payload)
    def schema(m):
        graph=json.loads(m[2])
        tech=next(x for x in graph['@graph'] if x.get('@type')=='TechArticle')
        tech['image']=BASE+payload['image']
        return m[1]+'\n'+json.dumps(graph,ensure_ascii=False,indent=2)+'\n'+m[3]
    return re.sub(r'(<script type="application/ld\+json">)(.*?)(</script>)',schema,revised,count=1,flags=re.S)
