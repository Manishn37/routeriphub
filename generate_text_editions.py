"""Build Markdown representations directly from public, canonical HTML.

No device sniffing: normal requests keep the HTML. Vercel only negotiates a
Markdown variant for clients that explicitly request that representation.
"""
from dataclasses import dataclass, field
from html.parser import HTMLParser
import json
from pathlib import Path
import re
from urllib.parse import quote, urljoin, urlsplit
from xml.etree import ElementTree as ET

BASE = 'https://routeriphub.com'
SKIP = {'script', 'style', 'svg', 'template', 'noscript', 'iframe',
        'form', 'button', 'input', 'select', 'textarea', 'nav', 'footer', 'canvas'}
VOID = {'area','base','br','col','embed','hr','img','input','link','meta',
        'param','source','track','wbr'}
SWITCH = {'type': 'header', 'key': 'accept', 'value': r'^\s*text/markdown\s*$'}
TEXT_HEADER = {'key': 'Content-Type', 'value': 'text/markdown; charset=utf-8'}
DISCOVERY = ('## Text editions\n'
             '- [Public Markdown directory](' + BASE + '/text/index.md): '
             'Text copies of the same canonical pages. Supported page URLs also '
             'redirect to their Markdown edition when requested with `Accept: text/markdown`.\n')

@dataclass
class Node:
    tag: str
    attrs: dict = field(default_factory=dict)
    children: list = field(default_factory=list)

class Document(HTMLParser):
    def __init__(self, source):
        super().__init__(convert_charrefs=True)
        self.doc = Node('document')
        self.stack = [self.doc]
        self.feed(source)
        self.close()
    def handle_starttag(self, tag, attrs):
        n = Node(tag, dict(attrs))
        self.stack[-1].children.append(n)
        if tag not in VOID: self.stack.append(n)
    def handle_startendtag(self, tag, attrs):
        self.stack[-1].children.append(Node(tag, dict(attrs)))
    def handle_endtag(self, tag):
        for i in range(len(self.stack)-1, 0, -1):
            if self.stack[i].tag == tag:
                del self.stack[i:]
                return
    def handle_data(self, data):
        self.stack[-1].children.append(data)

def nodes(n, tag):
    if n.tag == tag: yield n
    for x in n.children:
        if isinstance(x, Node): yield from nodes(x, tag)

def raw(n):
    return ''.join(x if isinstance(x, str) else raw(x) for x in n.children)

def tidy(s):
    return re.sub(r'\s+', ' ', s).strip()

def destination(href, canonical):
    if not href or href == '#': return ''
    url = urljoin(canonical, href)
    if urlsplit(url).scheme not in ('http', 'https', 'mailto', 'tel'): return ''
    return quote(url, safe=":/?&=@%#.,+!~*';$[]_-")

def render(n, canonical):
    if isinstance(n, str): return re.sub(r'\s+', ' ', n).replace('\\','\\\\').replace('[',r'\[').replace(']',r'\]').replace('<','&lt;').replace('>','&gt;').replace('*',r'\*')
    tag = n.tag
    if tag in SKIP or 'hidden' in n.attrs or 'data-text-version' in n.attrs: return ''
    if tag == 'br': return '  \n'
    if tag == 'img':
        a = tidy(n.attrs.get('alt') or '')
        label = 'Imagen' if canonical.startswith(BASE+'/es/') else 'Image'
        return ' ['+label+': ' + a.replace('[','').replace(']','') + '] ' if a else ''
    if tag == 'pre': return '\n\n```\n' + raw(n).rstrip() + '\n```\n\n'
    if tag == 'code': return '`' + tidy(raw(n)).replace('`','’') + '`'
    if tag == 'table':
        rows = []
        has_heading = False
        for row in nodes(n, 'tr'):
            cells = [x for x in row.children if isinstance(x, Node) and x.tag in ('td','th')]
            if cells:
                if not rows: has_heading = any(x.tag == 'th' for x in cells)
                rows.append([tidy(render(x,canonical)).replace('|',r'\|') for x in cells])
        if not rows: return ''
        width = max(map(len,rows))
        if not has_heading:
            return '\n\n'+'\n'.join('- '+'; '.join(r) for r in rows)+'\n\n'
        def line(r): return '| ' + ' | '.join(r+['']*(width-len(r))) + ' |'
        return '\n\n'+'\n'.join([line(rows[0]),line(['---']*width),*(line(r) for r in rows[1:])])+'\n\n'
    if tag in ('ul','ol'):
        lines = []
        for item in [x for x in n.children if isinstance(x, Node) and x.tag=='li']:
            content = render(item,canonical).strip()
            if not content: continue
            mark = f'{len(lines)+1}. ' if tag=='ol' else '- '
            parts = content.splitlines()
            lines.append(mark+parts[0]+''.join('\n'+' '*len(mark)+p for p in parts[1:] if p.strip()))
        return '\n\n'+'\n'.join(lines)+'\n\n'
    content = ''.join(render(c, canonical) for c in n.children)
    s = content.strip()
    if tag in {'strong','b','em','i','a'}:
        if not s: return content
        before = ' ' if content[0].isspace() else ''
        after = ' ' if content[-1].isspace() else ''
        if tag == 'a':
            url = destination(n.attrs.get('href'), canonical)
            if n.attrs.get('data-topic') and url:
                name = next(nodes(n,'strong'),None)
                details = [tidy(raw(x)) for x in nodes(n,'span') if 'class' not in x.attrs and 'aria-hidden' not in x.attrs]
                if name and details:
                    return '\n- [' + tidy(raw(name)) + '](' + url + ') — ' + details[0] + '\n'
            label = tidy(s)
            return before + (f'[{label}]({url})' if url else label) + after
        m = '**' if tag in {'strong','b'} else '*'
        return before + m + s + m + after
    if re.fullmatch('h[1-6]',tag):
        return '\n\n'+('#'*int(tag[1]))+' '+tidy(s)+'\n\n' if s else ''
    if tag in {'p','section','div','article','aside','header','figure','figcaption','dl','dt','dd','details','summary','blockquote'}:
        return '\n\n'+s+'\n\n' if s else ''
    return content

def sitemap_paths(public):
    for loc in ET.parse(public/'sitemap.xml').findall('.//{*}loc'):
        child = urlsplit(loc.text or '')
        if child.netloc != 'routeriphub.com' or not re.fullmatch(r'/sitemaps/[a-z]+\.xml',child.path):
            continue
        for page in ET.parse(public/child.path.lstrip('/')).findall('.//{*}loc'):
            loc = urlsplit(page.text or '')
            if loc.scheme == 'https' and loc.netloc == 'routeriphub.com' and re.fullmatch(r'/(?:[a-z0-9-]+/)*',loc.path):
                yield loc.path

def edition(public, path):
    f = public/path.lstrip('/')/'index.html'
    if not f.is_file(): return None
    doc = Document(f.read_text(encoding='utf-8')).doc
    canonical = BASE+path
    if canonical not in [x.attrs.get('href') for x in nodes(doc,'link') if x.attrs.get('rel')=='canonical']:
        return None
    if any('noindex' in (x.attrs.get('content') or '').lower()
           for x in nodes(doc,'meta') if x.attrs.get('name','').lower() in ('robots','googlebot','bingbot')):
        return None
    main = next(nodes(doc,'main'),None)
    if not main: return None
    if path == '/':
        # Keep the visible homepage accordion question labels in the text edition.
        for question in list(nodes(main, 'button')):
            if 'faq-question' in question.attrs.get('class', '').split():
                question.tag = 'h3'
    title = tidy(raw(next(nodes(main,'h1'),next(nodes(doc,'title'),Node('title')))))
    if not title: return None
    body = re.sub(r'\n(?:[ \t]*\n){2,}', '\n\n',render(main,canonical)).strip()
    if len(body)<120: return None
    lines=[line.rstrip() for line in body.splitlines()]
    h1=next((i for i,line in enumerate(lines) if line.startswith('# ')),None)
    if h1 is None: lines=['# '+title,'',*lines]
    elif h1 != 0: lines=[lines[h1],'',*lines[:h1],*lines[h1+1:]]
    return title, lines[0]+'\n\nCanonical HTML: '+canonical+'\n\n'+'\n'.join(lines[1:]).strip()+'\n'

def text_path(path):
    return '/text/'+(path.strip('/') or 'home')+'.md'


TEXT_GUIDE = re.compile(r'/(?:howto|ip|routers|extenders|isp)/[a-z0-9-]+(?:/[a-z0-9-]+)*/')
TEXT_ALTERNATE = re.compile(r'(?m)^[ \t]*<link data-text-version rel="alternate" type="text/markdown" href="[^"]+" title="Text version">[ \t]*\n')
TEXT_LINK = re.compile(r'(?m)^[ \t]*<p data-text-version style="font-size:0\.875rem;margin:0\.35rem 0 1rem"><a href="[^"]+">Text version</a></p>[ \t]*\n')

def add_text_version_links(public, paths):
    """Expose existing Markdown copies on guide pages, without changing routing."""
    eligible = set(paths)
    changed = []
    for section in ('howto', 'ip', 'routers', 'extenders', 'isp'):
        for f in sorted((public/section).rglob('index.html')):
            path = '/' + f.parent.relative_to(public).as_posix() + '/'
            if path != '/ip/' and not TEXT_GUIDE.fullmatch(path):
                continue
            before = f.read_bytes()
            text = before.decode('utf-8').replace('\r\n','\n')
            clean = TEXT_LINK.sub('', TEXT_ALTERNATE.sub('', text))
            href = text_path(path)
            copy = public/href.lstrip('/')
            if path in eligible and copy.is_file():
                target = BASE + path
                md = copy.read_text(encoding='utf-8').splitlines()[:6]
                doc = Document(clean).doc
                canonical = {x.attrs.get('href') for x in nodes(doc,'link')
                             if x.attrs.get('rel') == 'canonical'}
                noindex = any('noindex' in (x.attrs.get('content') or '').lower()
                              for x in nodes(doc,'meta')
                              if x.attrs.get('name','').lower() in ('robots','googlebot','bingbot'))
                if canonical == {target} and not noindex and 'Canonical HTML: ' + target in md:
                    main = re.search(r'<main\b[^>]*>.*?</main\s*>',clean,re.I|re.S)
                    h1 = re.search(r'</h1\s*>[ \t]*(?:\n|(?=<))',main[0],re.I) if main else None
                    if not h1:
                        raise ValueError('No title found in eligible guide: '+path)
                    p = main.start() + h1.end()
                    marker = '<!-- rh-after-answer -->'
                    if marker in main[0]:
                        p = clean.index(marker, p, main.end()) + len(marker)
                        if clean[p:p+1] == '\n':
                            p += 1
                    clean = (clean[:p].rstrip(' \t') + ('' if clean[:p].endswith('\n') else '\n')
                             + f'        <p data-text-version style="font-size:0.875rem;margin:0.35rem 0 1rem"><a href="{href}">Text version</a></p>\n'
                             + clean[p:])
                    clean,n = re.subn(r'(?m)^([ \t]*)</head>',lambda m: f'  <link data-text-version rel="alternate" type="text/markdown" href="{href}" title="Text version">\n{m[1]}</head>',clean,count=1)
                    if n != 1:
                        raise ValueError('No document head found in eligible guide: '+path)
            after = (clean.replace('\n','\r\n') if b'\r\n' in before else clean).encode()
            if after != before:
                f.write_bytes(after)
                changed.append(path)
    return changed

def apply_router_config(config, paths):
    def ours(route):
        return (route.get('destination','').startswith('/text/')
                and SWITCH in route.get('has',[]))

    old_sources = {r['source'] for k in ('redirects','rewrites')
                   for r in config.get(k,[]) if ours(r)}
    rewrites = [r for r in config.get('rewrites',[]) if not ours(r)]
    if rewrites: config['rewrites'] = rewrites
    else: config.pop('rewrites',None)

    headers = [h for h in config.get('headers',[]) if not (
        (h.get('source') in old_sources and
         (h.get('has') == [SWITCH] or h.get('headers') == [{'key':'Vary','value':'Accept'}]))
        or (h.get('source','').startswith('/text/') and TEXT_HEADER in h.get('headers',[])))]
    # Vercel resolves existing static files before ordinary rewrites. Use a
    # temporary redirect only for the explicit Markdown request, never browsers.
    redirects = [{'source':path, 'has':[SWITCH], 'destination':text_path(path),
                  'permanent':False} for path in paths]
    config['redirects'] = redirects + [r for r in config.get('redirects',[]) if not ours(r)]
    for path in paths:
        headers.append({'source':path,'headers':[{'key':'Vary','value':'Accept'}]})
        headers.append({'source':text_path(path),'headers':[TEXT_HEADER,
                        {'key':'Link', 'value':'<' + BASE + path + '>; rel="canonical"'}]})
    headers.append({'source':'/text/index.md','headers':[TEXT_HEADER,
                    {'key':'X-Robots-Tag','value':'noindex, follow'}]})
    config['headers'] = headers
    return config

def generate(root):
    public = root/'public'
    editions={}
    for path in sorted(set(sitemap_paths(public))):
        if path.startswith('/tools/') and path != '/tools/': continue  # leave interactive apps on HTML
        content=edition(public,path)
        if content: editions[path]=content
    if not editions: raise RuntimeError('No eligible pages found')
    expected={public/text_path(path).lstrip('/') for path in editions}
    index=public/'text/index.md'
    for path,(title,body) in editions.items():
        target=public/text_path(path).lstrip('/')
        target.parent.mkdir(parents=True,exist_ok=True)
        target.write_text(body,encoding='utf-8')
    for old in (public/'text').rglob('*.md'):
        if old != index and old not in expected: old.unlink()
    lines=['# RouterIPHub text editions','','Public Markdown versions of the canonical RouterIPHub pages.',
           'Normal HTML pages remain available. Interactive tools are HTML-only.','']
    for path,(title,_) in editions.items():
        title=title.replace('[','').replace(']','')
        lines.append(f'- [{title}]({BASE+text_path(path)}) ([HTML]({BASE+path}))')
    index.write_text('\n'.join(lines)+'\n',encoding='utf-8')
    for f in [root/'vercel.json',public/'vercel.json']:
        config=apply_router_config(json.loads(f.read_text(encoding='utf-8')),editions)
        f.write_text(json.dumps(config,indent=2),encoding='utf-8')
    for f in [root/'llms.txt',public/'llms.txt']:
        s=f.read_text(encoding='utf-8')
        if DISCOVERY not in s:
            f.write_text(s.rstrip()+'\n\n'+DISCOVERY,encoding='utf-8')
    add_text_version_links(public, editions)
    print(f'Generated {len(editions)} public Markdown editions and their directory.')
    return editions

if __name__ == '__main__':
    generate(Path(__file__).resolve().parent)
