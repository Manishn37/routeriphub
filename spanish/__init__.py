"""Rebuild Spanish pages from the English page structure and reviewed strings.

es.json maps normalized English text nodes to Spanish. The {ip} markers
refer to addresses in source order. Keep all URLs, IDs and controls in the
shared HTML. Run python3 -m spanish to refresh the localized editions.
"""
from hashlib import sha256
from html import escape as e, unescape
import json
from pathlib import Path
import re
from .localize import ASSET, frame, transform, validate_pair
from .interfaz import client

BASE = 'https://routeriphub.com'
DATE = '2026-12-31'
INDEX = '/es/ip/'


def write(f,html):
    f.parent.mkdir(exist_ok=True,parents=True)
    if not f.is_file() or f.read_text(encoding='utf-8')!=html:
        f.write_text(html,encoding='utf-8')


def asset(public, name):
    return '/'+name+'?v='+sha256((public/name).read_bytes()).hexdigest()[:10]


def alternates(path):
    return '\n'.join(f'  <link rel="alternate" hreflang="{lang}" href="{BASE}{prefix}{path}">'
                     for lang,prefix in (('en',''),('es','/es'),('x-default','')))


def menu(path, spanish=False):
    home = path=='/'
    target = INDEX if home else '/es'+path
    current,short,language,other,href,other_label,aria = (
        ('Español','ES','es','en',path,'English','Cambiar idioma') if spanish else
        ('English','EN','en','es',target,'Guías IP en español' if home else 'Español','Change language'))
    return f'''<details class="rh-lang">
          <summary aria-label="{aria} ({current})" title="{aria}">
            <svg width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" aria-hidden="true"><circle cx="12" cy="12" r="10"/><ellipse cx="12" cy="12" rx="4" ry="10"/><path d="M2 12h20"/></svg>
            <span class="rh-full">{current}</span><span class="rh-short">{short}</span>
          </summary>
          <nav aria-label="{aria}"><span lang="{language}" aria-current="page">{current}</span><a href="{href}" hreflang="{other}" lang="{other}">{other_label}</a></nav>
        </details>'''


def english(source,path,assets):
    # Header may have been rebuilt independently of the head.
    s = re.sub(r'(?s)<!-- rh-locale:head -->.*?<!-- /rh-locale:head -->\n?', '', source)
    s = re.sub(r'(?s)<!-- rh-locale:menu -->.*?<!-- /rh-locale:menu -->', '', s)
    head = '' if path=='/' else alternates(path)+'\n'
    if s.count('<div class="header-actions">')!=1 or s.count('</head>')!=1:
        raise ValueError('Unrecognized page shell: '+path)
    s = s.replace('</head>', '<!-- rh-locale:head -->\n'+head+assets+'\n<!-- /rh-locale:head -->\n</head>')
    return s.replace('<div class="header-actions">','<div class="header-actions"><!-- rh-locale:menu -->\n        '+menu(path)+'<!-- /rh-locale:menu -->')


def localized_visual(public, ip, slot='primary'):
    manifest = Path(__file__).with_name('imagenes.json')
    if not manifest.is_file():
        return ''
    record = json.loads(manifest.read_text(encoding='utf-8')).get(ip, {}).get(slot)
    if not record:
        return ''
    filename = record['filename']
    if not re.fullmatch(r'[a-z0-9-]+\.webp', filename) or not filename.startswith(ip.replace('.', '-')+'-'):
        raise ValueError('Invalid Spanish image filename: '+filename)
    src = '/images/es/ip/'+filename
    if not (public/src.lstrip('/')).is_file():
        raise ValueError('Missing Spanish image: '+src)
    alt = record['alt'].strip()
    caption = record['caption'].strip()
    if not alt or not caption:
        raise ValueError('Missing Spanish visual metadata: '+ip)
    return (f'<figure style="margin:1.5rem 0 1.25rem">'
            f'<img width="1600" height="900" loading="lazy" decoding="async" src="{e(src)}" alt="{e(alt)}">'
            f'<figcaption class="es-small">{e(caption)}</figcaption></figure>')


def localize_body(public,source,path,ip,translations):
    body = transform(frame(source),translations.__getitem__)
    body = body.replace('href="/ip/','href="/es/ip/').replace('href="/text/ip','href="/text/es/ip')
    body = re.sub(r'(?s)<!-- rh-locale:menu -->.*?<!-- /rh-locale:menu -->',menu(path,True),body)
    body = re.sub(r'<a href="/"(?![^>]*class="brand-logo")', '<a href="/" hreflang="en"',body)
    # The full site build adds English Markdown links after this step.
    # Keep the localized link in both the full and incremental builds.
    if '<p data-text-version' not in body:
        anchor = '<!-- rh-after-answer -->' if '<!-- rh-after-answer -->' in body else '</h1>'
        md = '/text/es'+path.rstrip('/')+'.md'
        body = body.replace(anchor,anchor+'\n        <p data-text-version style="font-size:0.875rem;margin:0.35rem 0 1rem">'
                            +f'<a href="{md}">Versión en texto</a></p>',1)
    if ip:
        hero = localized_visual(public,ip)
        second = localized_visual(public,ip,'secondary')
        first = re.search(r'<figure\b[^>]*>\s*<img\b.*?</figure>',body,re.S)
        if hero and first:
            body = body[:first.start()]+hero+body[first.end():]
        elif hero:
            # These templates have no hero. Keep the quick answer above the photo.
            body = body.replace('<h2',hero+'\n<h2',1)
        if second:
            start=body.find(hero)+len(hero)
            after=body.find('<h2',body.find('<h2',start)+3)
            if after<0:
                after=start
            body=body[:after]+second+'\n'+body[after:]
    else:
        search = ('<label class="es-field" hidden>Buscar por IP o marca'
                  '<input id="buscar-ip" type="search" autocomplete="off" placeholder="192.168.1.1, Xfinity, Deco..."></label>'
                  '<p id="coincidencias" role="status"></p>')
        body = body.replace('<h2 style="margin:2rem',search+'\n<h2 style="margin:2rem',1)
    return "\n".join(line.rstrip() for line in body.splitlines())


def page(public,template,assets,path,title,desc,content,ip=None):
    url = BASE+'/es'+path
    icons = re.search(r'<!-- Favicon Suite -->.*?(?=\s*<meta name="theme-color")',template,re.S)[0]
    app = re.search(r'<script src="/js/app\.js[^"]*".*?</script>',template)[0]
    app = re.sub(r'/js/app\.js[^"]*',asset(public,'js/app-es.js'),app)
    analytics = re.search(r'<!-- Production Analytics Gatekeeper -->.*?(?=\s*<link rel="stylesheet" href="/css/task-first\.css)',template,re.S)[0]
    noscript = re.search(r'<!-- Google Tag Manager \(noscript\) -->.*?<!-- End Google Tag Manager \(noscript\) -->',template,re.S)[0]
    theme = re.search(r'<!-- Instant Theme Initializer.*?</script>',template,re.S)[0]
    shared = re.search(r'<link rel="stylesheet" href="/css/style\.css[^"]*">',template)[0]
    tw = asset(public,'css/task-first.css')
    js = asset(public,'js/task-first.js')
    text = '/text/es'+path.rstrip('/')+'.md'
    crumbs = [{'@type':'ListItem','position':1,'name':'Guías IP','item':BASE+INDEX}]
    if ip:
        crumbs.append({'@type':'ListItem','position':2,'name':ip,'item':url})
    graph = [{'@type':'BreadcrumbList','itemListElement':crumbs}] if ip else []
    obj = {'@type':'TechArticle' if ip else 'CollectionPage','url':url,
           'name':title,'description':desc,'inLanguage':'es',
           'publisher':{'@type':'Organization','name':'RouterIPHub','url':BASE+'/'},
           'dateModified':DATE}
    if ip:
        obj.update(headline=title,datePublished=DATE,author={'@type':'Person','name':'Vikas Behl','url':BASE+'/authors/vikas-behl/'})
    social = ''
    picture = re.search(r'<img [^>]*src="([^"]+)"',content)
    if picture:
        obj['image'] = BASE+picture[1]
        social = f'<meta property="og:image" content="{e(obj["image"])}">'
        localized = re.search(r'<img [^>]*src="/images/es/ip/[^"]+" alt="([^"]+)"',content)
        if localized:
            social += f'\n  <meta property="og:image:alt" content="{localized[1]}">'
    graph.append(obj)
    schema = json.dumps({'@context':'https://schema.org','@graph':graph},ensure_ascii=False)
    kind = 'article' if ip else 'website'
    return f'''<!doctype html>
<html lang="es">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{e(title)}</title>
  <meta name="description" content="{e(desc)}">
  <link rel="canonical" href="{url}">
{alternates(path)}
  <link rel="alternate" type="text/markdown" href="{text}" title="Versión en texto">
  {icons}
  <meta name="theme-color" content="#0284c7">
  <meta property="og:type" content="{kind}">
  <meta property="og:site_name" content="RouterIPHub">
  <meta property="og:url" content="{url}">
  <meta property="og:title" content="{e(title)}">
  <meta property="og:description" content="{e(desc)}">
{social}
  {theme}
  {shared}
  <link rel="stylesheet" href="{tw}">
{assets}
  {app}
  <script defer src="{js}"></script>
  <script type="application/ld+json">{schema}</script>
  {analytics}
</head>
<body>
  {noscript}
  {content}
</body>
</html>
'''


def generate(public):
    public = Path(public)
    metadata = json.loads(Path(__file__).with_name('metadata.json').read_text(encoding='utf-8'))
    translations = json.loads(ASSET.read_text(encoding='utf-8'))
    shell = (public/'ip/192-168-1-1/index.html').read_text(encoding='utf-8')
    assets = ('  <link rel="stylesheet" href="'+asset(public,'css/idioma.css')+'">\n'
              '  <script defer src="'+asset(public,'js/idioma.js')+'"></script>')
    spanish_assets = ('  <link rel="stylesheet" href="'+asset(public,'css/idioma.css')+'">\n'
                      '  <link rel="stylesheet" href="'+asset(public,'css/ip-es.css')+'">')
    pairs = {'/ip/':None,**{'/ip/'+ip.replace('.','-')+'/':ip for ip in metadata if ip!='index'}}
    files = {}
    localized = {}
    for path,ip in pairs.items():
        f = public/path.strip('/')/'index.html'
        original = f.read_text(encoding='utf-8')
        if f'rel="canonical" href="{BASE}{path}"' not in original:
            raise ValueError('Check canonical: '+path)
        files[f] = english(original,path,assets)
        body = localize_body(public,files[f],path,ip,translations)
        heading = re.search(r'<h1\b[^>]*>(.*?)</h1>',body,re.S)[1]
        title = ' '.join(unescape(re.sub('<[^>]*>','',heading)).split())
        localized[path] = (title,metadata[ip or 'index'],body,ip)
    search = {p:[v[0],v[1]] for p,v in localized.items()}
    write(public/'js/app-es.js',client(public,search))
    for path,(title,desc,body,ip) in localized.items():
        translated = page(public,shell,spanish_assets,path,title,desc,body,ip)
        validate_pair(files[public/path.strip('/')/'index.html'],translated,path)
        files[public/'es'/path.strip('/')/'index.html'] = translated
    home = public/'index.html'
    files[home] = english(home.read_text(encoding='utf-8'),'/',assets)
    loc = BASE+'/sitemaps/es.xml'
    lines = ['<?xml version="1.0" encoding="UTF-8"?>','<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    lines.extend(f'  <url>\n    <loc>{BASE}/es{p}</loc>\n    <lastmod>{DATE}</lastmod>\n  </url>' for p in pairs)
    files[public/'sitemaps/es.xml'] = '\n'.join(lines+['</urlset>'])
    f = public/'sitemap.xml'
    index = f.read_text(encoding='utf-8')
    entry = f'  <sitemap>\n    <loc>{loc}</loc>\n    <lastmod>{DATE}</lastmod>\n  </sitemap>\n'
    index = re.sub(r'  <sitemap>\s*<loc>'+re.escape(loc)+r'</loc>.*?</sitemap>\n?', '', index, flags=re.S)
    files[f] = index.replace('</sitemapindex>',entry+'</sitemapindex>')
    for f,html in files.items():
        write(f,html)
