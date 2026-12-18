import datetime as dt, html,json,re,sys
from pathlib import Path
BASE='https://routeriphub.com'
M=re.compile(r'<main\b[^>]*>.*?</main>',re.S)
J=re.compile(r'(<script type="application/ld\+json">)(.*?)(</script>)',re.S)
def apply(html_text,p):
    esc=lambda s:html.escape(s,quote=True)
    def meta(m):
        label, before, value, end=m.groups()
        if label in ('description','og:description','twitter:description'): value=esc(p['description'])
        elif label in ('og:title','twitter:title'):value=esc(p['title'])
        elif label in ('og:image','og:image:secure_url','twitter:image'):value=esc(BASE+p['image'])
        elif label in ('og:image:alt','twitter:image:alt'):value=esc(p['image_alt'])
        elif label=='og:image:type':value='image/png' if p['image'].endswith('.png') else 'image/webp'
        elif label in ('og:image:width','og:image:height'):value=str(p['image_dimensions'][label.rsplit(':',1)[-1]=='height'])
        return before+value+end
    html_text=re.sub(r'<title>[^<]*</title>',lambda _:f"<title>{esc(p['title'])}</title>",html_text,count=1)
    html_text=re.sub(r'(?=(?:<meta (?:name|property)="([^"]+)"))(<meta (?:name|property)="[^"]+" content=")([^"]*)(">)',meta,html_text)
    def schema(m):
        g=json.loads(m[2])
        nodes=[]
        for o in g['@graph']:
            typ=o.get('@type')
            if typ in ('HowTo','SoftwareApplication'): continue
            if typ=='FAQPage':
                if not p['faq']:continue
                o['mainEntity']=[{'@type':'Question','name':q,'acceptedAnswer':{'@type':'Answer','text':a}} for q,a in p['faq']]
            if typ in ('TechArticle','Article','WebPage','CollectionPage'):
                for k in ('name','headline','description'):
                    if k in o:o[k]=p['description' if k=='description' else 'title']
                o['dateModified']=p['date']
                o.pop('reviewedBy',None)
                if 'image' in o or typ in ('Article','TechArticle'):
                    if p['image'].startswith('/images/extenders/'):o['image']=BASE+p['image']
                    else:o.pop('image',None)
            nodes.append(o)
        g['@graph']=nodes
        return m[1]+'\n'+json.dumps(g,ensure_ascii=False,indent=2).replace('</','<\\/')+'\n'+m[3]
    html_text,n=J.subn(schema,html_text,count=1)
    if n!=1:raise ValueError("No release schema")
    html_text,n=M.subn(lambda _:p['main'],html_text,count=1)
    if n!=1:raise ValueError("No extender main")
    return html_text
def apply_releases(public):
    directory=Path(__file__).parent/'extender_updates'
    for data in sorted(directory.glob('*.json')):
        p=json.loads(data.read_text(encoding='utf-8'))
        target=Path(public)/'extenders'/(data.stem if data.stem!='extenders-hub' else '')/'index.html'
        target.write_text(apply(target.read_text(encoding='utf-8'),p),encoding='utf-8',newline='\n')
