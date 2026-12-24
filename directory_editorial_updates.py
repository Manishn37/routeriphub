"""Apply the reviewed directory copy without replacing the generated inventory."""
from pathlib import Path
import html, re, json
from urllib.parse import urlsplit

ROOT=Path(__file__).parent/'directory_editorial'
BASE='https://routeriphub.com'

def inline(s):
    s=html.escape(s,quote=False)
    s=re.sub(r'\[([^\]]+)\]\((https://routeriphub\.com/[^)]+)\)',lambda m:'<a href="'+html.escape(m[2].removeprefix(BASE),quote=True)+'">'+m[1]+'</a>',s)
    return re.sub(r'`([^`]+)`',r'<code>\1</code>',re.sub(r'\*\*(.+?)\*\*',r'<strong>\1</strong>',s))

def parse(k):
    _,front,body=(ROOT/f'{k}-draft.md').read_text().split('---',2)
    return dict(l.split(': ',1) for l in front.strip().splitlines()),body.strip()

def table(lines):
    cells=[l.strip().strip('|').split('|') for l in lines]
    row=lambda cols,tag:'<tr>'+''.join(f'<{tag}>'+inline(c.strip())+f'</{tag}>' for c in cols)+'</tr>'
    return '<div class="table-container" style="overflow-x:auto"><table class="table"><thead>'+row(cells[0],'th')+'</thead><tbody>'+''.join(row(c,'td') for c in cells[2:])+'</tbody></table></div>'

def render(body):
    out=[]; buf=[]
    def flush():
        if buf: out.append(table(buf));buf.clear()
    for l in body.splitlines():
        if l.startswith('|'): buf.append(l);continue
        flush()
        if l.startswith('#'):
            h,t=l.split(' ',1); n=len(h);out.append(f'<h{n} style="margin:1.35rem 0 .65rem">{inline(t)}</h{n}>')
        elif l.strip(): out.append('<p style="margin:.7rem 0;line-height:1.65">'+inline(l)+'</p>')
    flush()
    return '\n'.join(out)

def attribution():
    return '<p class="directory-review-credit" style="margin:2rem 0 1rem;color:var(--text-secondary)">Site owner <a href="/authors/vikas-behl/">Vikas Behl</a> · Content updated December 24, 2026 · <a href="/editorial-policy/">Editorial policy</a> · <a href="/contact/">Report a correction</a></p>'

def replace_title(s,meta):
    for key in ('title','description'):
        v=html.escape(meta[key],quote=True)
        if key=='title': s=re.sub(r'<title>[^<]*</title>',lambda _:f'<title>{v}</title>',s,count=1)
        s=re.sub(r'(<meta (?:name|property)="(?:og:|twitter:)?'+key+r'" content=")[^"]*(")',lambda m:m[1]+v+m[2],s)
    def schema(m):
        g=json.loads(m[2]); nodes=g.get('@graph',[])
        g['@graph']=[o for o in nodes if o.get('@type')!='FAQPage']
        for o in g['@graph']:
            if o.get('@type') in ('CollectionPage','WebPage','Article','TechArticle'):
                for n in ('name','headline','description'):
                    if n in o:o[n]=meta['description' if n=='description' else 'title']
                if 'dateModified' in o:o['dateModified']='2026-12-24'
        return m[1]+json.dumps(g,ensure_ascii=False,indent=2)+m[3]
    return re.sub(r'(<script type="application/ld\+json">)(.*?)(</script>)',schema,s,count=1,flags=re.S)

def apply_one(s,k):
    meta,body=parse(k)
    if k=='howto':
        pre, rest=body.split('## Find a guide',1)
        intro=render(pre)
        grouped=render('## Find a guide'+rest)
        old=re.search(r'(<div class="silo-badge silo-badge-ip".*?</div>).*?(?=<div class="guides-filter-bar">)',s,re.S)
        assert old
        s=s[:old.start()]+old[1]+intro+'\n'+s[old.end():]
        # Keep full original search, filters and card feed. The detailed guide index is a collapsible shortcut.
        s=s.replace('<div id="guide-posts-feed"', '<details style="margin:1rem 0 1.5rem"><summary style="font-weight:700;cursor:pointer">Browse guides by troubleshooting topic</summary>'+grouped+'</details>\n<div id="guide-posts-feed"',1)
        s=s.replace('Search guides (e.g. settings, factory reset, Wi-Fi 7, DNS, fiber ONT)...',meta['search_placeholder'])
        s=s.replace('</main>',attribution()+'</div></main>',1) if False else re.sub(r'(</div>\s*</main>)',lambda m:attribution()+m[1],s,count=1)
    elif k=='isp':
        start,rest=body.split('## Find your provider',1)
        providers,tail=rest.split('## Why did the address open a different router?',1)
        guides={}
        for l in providers.splitlines():
            if l.startswith('| ['):
                a,b=l.strip('|').split('|',1);url=re.search(r'\((https://routeriphub.com/isp/[^)]+)\)',a)[1];guides[url.removeprefix(BASE)]=inline(b.strip())
        def tile(m):
            card=m[0];url=re.search(r'<h2 class="isp-tile-title">\s*<a href="([^"]+)"',card)[1]
            assert url in guides,url
            card=re.sub(r'<div class="isp-tile-tagline">.*?</div>.*?(?=</div>\s*<div class="isp-tile-footer">)',lambda _: '<div class="isp-tile-tagline" style="line-height:1.65;margin:.7rem 0">'+guides[url]+'</div>',card,flags=re.S)
            return card
        s=re.sub(r'<article class="isp-tile".*?</article>',tile,s,flags=re.S)
        intro=re.search(r'<h1 class="isp-hero-title">.*?</p>',s,re.S);assert intro
        headline,paragraph=start.split('\n\n',1)
        s=s[:intro.start()]+f'<h1 class="isp-hero-title">{html.escape(meta["title"])}</h1><p class="isp-hero-subtitle">{inline(paragraph.strip())}</p>'+s[intro.end():]
        s=s.replace('<!-- Region Filter Tabs -->','<h2>Find your provider</h2><p>The provider names below open RouterIPHub guides. Enter passwords only on your own gateway’s settings page or in the provider’s official app.</p><!-- Region Filter Tabs -->',1)
        a=s.index('<section class="isp-table-section"'); b=s.index('<!-- Cross-Silo Related Links -->',a)
        s=s[:a]+render('## Why did the address open a different router?'+tail)+attribution()+s[b:]
    else:
        m=re.search(r'<main\b[^>]*>.*?</main>',s,re.S);assert m
        figure=re.search(r'<figure class="guide-figure".*?</figure>',m[0],re.S)
        oldcredit=re.search(r'<div class="byline-meta-card">.*?</div>\s*</div>\s*</div>',m[0],re.S)
        first,rest=body.split('## Has this extender worked here before?',1)
        article=render(first)+(figure[0] if figure else '')+render('## Has this extender worked here before?'+rest)+attribution()
        s=s[:m.start()]+'<main class="container" style="padding-top:1.5rem;padding-bottom:4rem"><article class="article-content">'+article+'</article></main>'+s[m.end():]
    return replace_title(s,meta)

def apply_releases(public):
    for k in ('howto','isp','extenders'):
        p=Path(public)/k/'index.html';p.write_text(apply_one(p.read_text(encoding='utf-8'),k),encoding='utf-8')
