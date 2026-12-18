"""Render the approved MX4300 (LN1301) setup sheet on its existing route."""
import re, html, json
from pathlib import Path

TITLE='Linksys MX4300 (LN1301): Router Setup and Login'
DESCRIPTION='Set up the Linksys MX4300 (LN1301), sign in with the password on its label, and use the top light or Network Status to diagnose a failed connection.'
SLUG='linksys-velop-micro-6-mesh-ln1301'
ANCHORS=['hardware-configuration-and-specifications','hardware-architecture-and-deployment-notes','password-lookup-and-resolving-subnet-conflicts','how-to-factory-reset-linksys-velop-micro-6-mesh-ln1301','led-indicator-diagnostic-cheat-sheet','official-companion-app-and-documentation']
DATE='2026-12-18T20:36:00+00:00'
def inline(s):
    s=html.escape(s,quote=True)
    def link(m):
        url=m[2]
        if url.startswith('https://support.linksys.com/'):
            return '<a href="'+url+'" target="_blank" rel="nofollow noopener noreferrer">'+m[1]+'</a>'
        if url.startswith('/') and not url.startswith('//'):
            return '<a href="'+url+'">'+m[1]+'</a>'
        raise ValueError(url)
    s=re.sub(r'\[([^\]]+)\]\(([^ )]+)\)',link,s)
    s=re.sub(r'\*\*(.*?)\*\*',r'<strong>\1</strong>',s)
    return re.sub(r'\x60([^\x60]+)\x60',r'<code>\1</code>',s)

def body(markdown):
    out=[]
    heads=re.findall(r'^## (.+)$',markdown,re.M)
    assert len(heads)==len(ANCHORS)
    toc='<nav class="card" aria-label="On this page"><strong>On this page</strong><ul>'+''.join('<li><a href="#'+a+'">'+inline(h)+'</a></li>' for a,h in zip(ANCHORS,heads))+'</ul></nav>'
    h=0
    for block in re.split(r'\n\s*\n',markdown.strip()):
        if block.startswith('# '): out.append('<h1>'+inline(block[2:])+'</h1>')
        elif block.startswith('## '):
            out.append('<h2 id="'+ANCHORS[h]+'">'+inline(block[3:])+'</h2>');h+=1
        elif block.startswith('### '):out.append('<h3>'+inline(block[4:])+'</h3>')
        elif block.startswith('|'):
            rows=[[c.strip() for c in l.strip().strip('|').split('|')] for l in block.splitlines()]
            tag=lambda cells, k:'<tr>'+''.join('<'+k+(' scope="col"' if k=='th' else '')+'>'+inline(c)+'</'+k+'>' for c in cells)+'</tr>'
            out.append('<div class="table-wrap" style="overflow-x:auto"><table><thead>'+tag(rows[0],'th')+'</thead><tbody>'+''.join(tag(r,'td') for r in rows[2:])+'</tbody></table></div>')
        elif re.match(r'^(?:\d+\. |- )',block):
            kind='ol' if re.match(r'^\d+',block) else 'ul'
            out.append('<'+kind+'>'+''.join('<li>'+inline(re.sub(r'^(?:\d+\. |- )','',line))+'</li>' for line in block.splitlines())+'</'+kind+'>')
        elif block.startswith('**Quick answer:**'):
            out.append('<div class="card" style="margin:1rem 0">'+inline(block)+'</div>'+toc)
        elif block.startswith('**Site owner:**'):
            out.append('<aside class="card" aria-label="Editorial verification"><p>'+ '</p><p>'.join(inline(x.strip()) for x in block.splitlines())+'</p></aside>')
        else:out.append('<p>'+inline(block.replace('\n',' '))+'</p>')
    assert h==len(ANCHORS)
    return '<main class="container" style="padding:1.5rem 1rem 3rem"><article class="article-content" style="max-width:820px;margin:0 auto">'+ '\n'.join(out)+'</article></main>'

def render(page):
    markdown=(Path(__file__).parent/'router_updates'/'linksys-mx4300-ln1301.md').read_text(encoding='utf-8')
    page=re.sub(r'<title>[^<]*</title>',lambda m:'<title>'+html.escape(TITLE)+'</title>',page,count=1)
    labels={'description':DESCRIPTION,'og:description':DESCRIPTION,'twitter:description':DESCRIPTION,'og:title':TITLE,'twitter:title':TITLE}
    page=re.sub(r'(<meta (?:name|property)="([^"]+)" content=")([^"]*)(">)',lambda m:m[1]+(html.escape(labels[m[2]],quote=True) if m[2] in labels else m[3])+m[4],page)
    def schema(m):
        graph=json.loads(m[2]); graph['@graph']=[x for x in graph['@graph'] if x.get('@type')!='FAQPage']
        for x in graph['@graph']:
            if x.get('@type')=='TechArticle':
                x.update(headline=TITLE,description=DESCRIPTION,dateModified=DATE)
                x.pop('reviewedBy',None)
            elif x.get('@type')=='BreadcrumbList':
                for it in x.get('itemListElement',[]):
                    if SLUG in str(it.get('item','')):it['name']='Linksys MX4300 (LN1301)'
        return m[1]+'\n'+json.dumps(graph,ensure_ascii=False,indent=2)+'\n'+m[3]
    page,n=re.subn(r'(<script type="application/ld\+json">)(.*?)(</script>)',schema,page,count=1,flags=re.S); assert n==1
    page,n=re.subn(r'<main\b[^>]*>.*?</main>',lambda m:body(markdown),page,count=1,flags=re.S); assert n==1
    return page.replace('Velop Micro 6 Mesh (LN1301)', 'MX4300 (LN1301)')
