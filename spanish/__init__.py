"""Static Spanish IP guides and paired links. Run before generate_text_editions.

guias.txt contains one blank-line-separated block per localized article.
Header fields: IP, group, device, title, action, related IPs. The next two
lines are the meta description and introduction. # heading, - numbered step,
| symptom and fix, ? question and answer. Everything else is a paragraph.
Only explicitly translated records are linked from the English pages.
"""
from dataclasses import dataclass
from hashlib import sha256
from html import escape as e, unescape
from ipaddress import IPv4Address
import json
from pathlib import Path
import re
from urllib.parse import urlsplit

BASE = 'https://routeriphub.com'
DATE = '2026-12-31'
INDEX = '/es/ip/'
GROUP = {'router':'Routers domésticos y de viaje', 'isp':'Módems y equipos del proveedor',
         'app':'Redes que se administran con una aplicación', 'equipo':'Repetidores y otros equipos de red'}
FIND = 'Cómo consultar tu puerta de enlace'
# Only promise local HTTP access for devices with an equivalent English shortcut.
LOCAL = set('192.168.0.1 192.168.1.1 10.0.0.1 192.168.100.1 192.168.50.1 192.168.2.1 192.168.8.1 192.168.3.1 192.168.31.1 192.168.10.1 192.168.11.1 192.168.12.1 192.168.128.1 192.168.178.1 192.168.88.1'.split())
ALTS = {
    '192.168.0.1':'Router doméstico conectado por cable a una computadora para abrir el panel local',
    '192.168.1.1':'Computadora portátil conectada por Ethernet a un router doméstico',
    '192.168.1.2':'Segundo router conectado a la red principal como punto de acceso',
    '192.168.1.250':'Consulta de la dirección actual de un repetidor NETGEAR',
    '192.168.1.254':'Gateway de AT&T conectado por cable a una computadora',
    '10.0.0.1':'Gateway doméstico y computadora conectada a la red local',
    '192.168.100.1':'Conexión del módem de cable para consultar los datos de la línea',
    '192.168.50.1':'Router ASUS y computadora para acceder a la configuración de red',
    '192.168.128.1':'Punto de acceso portátil ZTE y computadora para administrar la conexión',
    '192.168.212.1':'Equipo Zyxel y computadora para configurar la red doméstica',
    '10.10.10.1':'Router y equipo conectado a la red local por Ethernet',
}


@dataclass
class Guide:
    ip: str
    group: str
    device: str
    headline: str
    action: str
    related: list
    desc: str
    intro: str
    body: list
    errors: list
    faq: list

    @property
    def path(self):
        return '/ip/'+self.ip.replace('.', '-')+'/'

    @property
    def title(self):
        return self.ip+' – '+self.headline


def read_guides():
    guides = {}
    text = Path(__file__).with_name('guias.txt').read_text(encoding='utf-8')
    for block in re.split(r'\n\s*\n',text.strip()):
        header, desc, intro, *lines = block.splitlines()
        ip, group, name, title, label, related = header[1:].split('|')
        if not (header.startswith('@') and IPv4Address(ip).is_private and group in GROUP and ip not in guides):
            raise ValueError(header)
        data = Guide(ip,group,name,title,label,related.split(),desc,intro,[],[],[])
        for line in lines:
            if line.startswith(('|','?')):
                label,answer = line[1:].split('|')
                (data.errors if line.startswith('|') else data.faq).append((label,answer))
            else:
                data.body.append(line)
        if not (150<=len(desc)<=160 and len(data.errors)>=3 and len(data.faq)>=2 and data.body[0].startswith('#')):
            raise ValueError('Incomplete Spanish content for '+ip)
        guides[ip] = data
    for g in guides.values():
        if not set(g.related)<=guides.keys() or g.ip in g.related:
            raise ValueError('Invalid related IP for '+g.ip)
    return guides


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


def table(head,rows,format_text=e):
    out = ['<div class="es-table"><table><thead><tr>',
           ''.join(f'<th scope="col">{e(x)}</th>' for x in head),'</tr></thead><tbody>']
    for a,b in rows:
        out.append(f'<tr><th scope="row">{format_text(a)}</th><td>{format_text(b)}</td></tr>')
    return ''.join(out)+'</tbody></table></div>'


def gateway():
    rows = [
        ('Windows','Abre el Símbolo del sistema y escribe ipconfig. En el adaptador activo, busca Puerta de enlace predeterminada.'),
        ('iPhone o iPad','En Ajustes, abre Wi-Fi y toca la información de tu red. Lee el campo Router en la sección IPv4.'),
        ('Android','Abre los detalles de tu red Wi-Fi y busca Puerta de enlace en las opciones avanzadas. Algunos teléfonos no muestran este dato.'),
        ('Mac','En Ajustes del Sistema, abre Red y elige la conexión activa. En Detalles, entra en TCP/IP y busca Router.')]
    return f'''<section id="puerta"><h2>{FIND}</h2>
<p>Consulta la conexión que usas en este momento. En una red doméstica, la dirección IP identifica tu dispositivo y la puerta de enlace suele identificar el router principal.</p>
{table(('Dispositivo','Dónde mirar'),rows)}
<p>Si buscas un repetidor o un punto de acceso, revisa la lista de dispositivos conectados del router principal. Cada unidad puede tener su propia IP de administración.</p></section>'''


def cards(items):
    return '<ul class="es-links">'+''.join(
        f'<li><a href="/es{g.path}"><strong>{g.ip}</strong> <span>{e(g.device)}</span></a></li>'
        for g in items)+'</ul>'


def directory(guides):
    body = f'''<p>Busca la dirección que aparece en tu red o el nombre de tu equipo. Si no sabes cuál usar, comprueba primero la puerta de enlace de tu celular o computadora.</p>
<label class="es-field" hidden>Buscar por IP o marca<input id="buscar-ip" type="search" autocomplete="off" placeholder="Por ejemplo, 192.168.1.1, Xfinity o Deco"></label>
<p id="coincidencias" role="status" class="es-small">{len(guides)} guías</p>
<nav class="es-tools" aria-label="Atajos"><a href="#puerta">Encontrar mi IP de acceso</a><a href="#elegir">¿Qué dirección debo usar?</a></nav>'''
    for k,title in GROUP.items():
        subset = [g for g in guides.values() if g.group==k]
        body += f'<section data-grupo><h2>{title}</h2>{cards(subset)}</section>'
    return body+'''<section id="elegir"><h2>¿Qué dirección debo usar?</h2>
<p><strong>Quiero cambiar el Wi-Fi.</strong> Comprueba qué router o sistema de malla emite el nombre de la red que usas. Si tienes un módem y un router por separado, revisa cuál de los dos gestiona la red inalámbrica.</p>
<p><strong>Quiero ver la señal del módem.</strong> Algunos modelos tienen una dirección de diagnóstico independiente. Revisa el modelo antes de abrir <a href="/es/ip/192-168-100-1/">192.168.100.1</a>.</p>
<p><strong>Veo una solicitud de contraseña.</strong> Comprueba si pide la clave del administrador, la de la red Wi-Fi o la cuenta de la aplicación. No introduzcas datos si aparece otra marca o una alerta de seguridad inesperada.</p></section>'''+gateway()


def actions(g,source,format_text):
    if g.ip in LOCAL:
        address = f'http://{g.ip}/'
        if f'href="{address}"' not in source:
            raise ValueError('Review local link: '+g.ip)
        first = f'<a class="rh-primary" href="{address}" target="_blank" rel="nofollow noopener noreferrer" aria-label="{e(g.action)} (se abre en otra pestaña)" data-rh-event="open">{e(g.action)}</a>'
        note = 'Usa este enlace solo en tu propia red si el modelo admite HTTP local. Si requiere HTTPS o una aplicación, sigue las instrucciones del fabricante. Detente si aparece un aviso de seguridad inesperado.'
    else:
        event = 'app' if g.group=='app' else 'gateway'
        first = f'<a class="rh-primary" href="#pasos" data-rh-event="{event}">{e(g.action)}</a>'
        note = ('Comprueba la cuenta y la red seleccionadas antes de guardar cambios en la aplicación.'
                if g.group=='app' else 'Confirma el nombre y el modelo del equipo antes de introducir una contraseña. Utiliza solo redes que tengas permiso para administrar.')
    return f'''<div class="rh-paths rh-access" data-rh-actions data-ip-quick-actions="{g.ip}" role="group" aria-label="Acceso rápido">
<p>{format_text(g.intro)}</p>
<div class="rh-row">{first} <button type="button" data-copy="{g.ip}" data-rh-event="copy" hidden>Copiar IP</button> <a href="#puerta" data-rh-event="gateway">Ver mi puerta de enlace</a></div>
<p class="rh-hint">{note}</p>
<div class="rh-row rh-next"><a href="#problemas">Resolver problemas</a> <a href="#preguntas">Preguntas frecuentes</a> <a href="{INDEX}">Buscar otra IP</a></div>
</div>'''


def paragraphs(lines,format_text):
    result = []
    steps = False
    for line in lines:
        if steps and not line.startswith('-'):
            result.append('</ol>')
            steps = False
        if line.startswith('-'):
            if not steps:
                result.append('<ol>')
                steps = True
            result.append('<li>'+format_text(line[1:])+'</li>')
        elif line.startswith('#'):
            result.append('<h2>'+e(line[1:])+'</h2>')
        else:
            result.append('<p>'+format_text(line)+'</p>')
    if steps:
        result.append('</ol>')
    return '\n'.join(result)


# Match stable parts of the linked documents so a change in their order
# cannot assign instructions from a different product to a resource.
DOCUMENTS = {
    'admin-tool-access':'Acceso a la herramienta de administración de Xfinity',
    'gateway-enable-disable':'Cómo activar o desactivar el modo puente en Xfinity',
    'access-modem-settings':'Acceso a los ajustes del módem Telstra',
    'TG585':'Manual de A1 para el TG585 (PDF)',
    'aputility/':'Configuración con la Utilidad AirPort de Apple',
    'Archer-A6':'Acceso al router TP-Link Archer A6 y C6 V2',
    'Archer%20C6':'Manual del Archer C6 V4 de TP-Link (PDF)',
    'windows-commands/ipconfig':'Cómo usar ipconfig en Windows',
    '/faq/87/':'Acceso a la interfaz web de TP-Link',
    'NWA90AX_PRO':'Administración del punto de acceso Zyxel NWA90AX Pro',
    '/faq/1384/':'Configuración de TP-Link como punto de acceso',
    'EXS27_UM':'Manual de NETGEAR para EXS18, EXS25 y EXS27 (PDF)',
    '000044735':'Acceso al repetidor de malla NETGEAR',
    'KM1322413':'Cómo reiniciar el equipo de AT&T',
    'digital-voice':'Configuración de BT Digital Voice',
    'KM1010361':'Restablecimiento del equipo de AT&T',
    'reset-my-bt-hub':'Restablecimiento de fábrica del BT Hub',
    'TEW-827DRU':'Manual del TRENDnet TEW-827DRU (PDF)',
    'TEW-829DRU':'Manual del TRENDnet TEW-829DRU (PDF)',
    'SB8200-Ethernet':'Puertos Ethernet del ARRIS SB8200',
    'Log-In-to-the-Cable':'Acceso al módem NETGEAR a través del router',
    'kA5Qi0000003S0SKAU':'Ayuda para el ARRIS SB8200',
    'S33-Troubleshooting':'Diagnóstico de conexión del ARRIS S33',
    'mb8600':'Preguntas frecuentes sobre el Motorola MB8600',
    'log-in-to-my-NETGEAR':'Inicio de sesión en el módem de cable NETGEAR',
    '124144460':'Guía de configuración de Buffalo (124144460)',
    '124146906':'Guía de configuración de Buffalo (124146906)',
    '220773308':'Cambio de nombre y contraseña del Wi-Fi en AmpliFi',
    '220978907':'Interfaz web de AmpliFi',
    'nokia-gateway':'Configuración del equipo Nokia de T-Mobile',
    'arcadyan-gateway':'Configuración del equipo Arcadyan de T-Mobile',
    'Sagemcom%205G':'Manual del equipo Sagemcom 5G de T-Mobile (PDF)',
    'ztemf975s':'Manual del ZTE MF975S (PDF)',
    'Meraki_Go':'Página de estado local de Cisco Meraki Go',
    'Forgot-password':'Recuperación de la contraseña de FRITZ!Box',
    'how_to_use_modem_gui':'Interfaz del módem Bell',
    'f5d7632uk4':'Manual del Belkin F5D7632uk4 (PDF)',
    'MultyWiFiSeries':'Problemas de acceso a Zyxel Multy',
    'en-us15806375':'Instrucciones de configuración de Huawei',
    'KA-226613':'Configuración del router Xiaomi',
    'prod.eero.com':'Opciones de la aplicación eero',
    '1050844':'Cómo localizar un router con ASUS Device Discovery',
    '1005263':'Inicio de sesión en la interfaz web de ASUS',
    '1034294':'Acceso por HTTPS en routers ASUS',
    '1044663':'Configuración inicial del router ASUS',
    '1044653':'Recuperación del acceso al router ASUS',
    '1000925':'Restablecimiento del router ASUS',
    '/faq/2641/':'Acceso a la interfaz web de TP-Link Deco',
    '/faq/1593/':'Configuración con la aplicación Deco',
    'gl-mt3000':'Manual del GL.iNet Beryl AX',
    'gl-axt1800':'Configuración inicial del GL.iNet Slate AX',
    'en-us00761328':'Acceso al panel de Huawei',
    'googlehome/answer/':'Ayuda de Google Home para redes Wi-Fi',
    'hAP%2Bax':'Manual del MikroTik hAP ax³',
    'default-configuration-passwords':'Contraseñas de fábrica de MikroTik',
}


def references(source,ip):
    main = re.search(r'<main\b.*?</main>',source,re.S)[0]
    links = list(dict.fromkeys(unescape(x) for x in re.findall(r'href="(https://[^"]+)"',main)))
    if ip=='10.0.0.138':
        links.insert(0,'https://www.telstra.com.au/support/internet-and-home-phone/access-modem-settings')
    if not links:
        return ''
    items = []
    for url in links:
        domain = urlsplit(url).hostname.removeprefix('www.')
        label = next((name for key,name in DOCUMENTS.items() if key in url),
                     f'Documento {len(items)+1} de {domain}')
        items.append(f'<li><a href="{e(url)}" rel="nofollow noopener noreferrer">{e(label)}</a></li>')
    return '<section><h2>Documentación de referencia</h2><ul>'+''.join(items)+'</ul></section>'


def details(g):
    if g.group=='app':
        return '''<h2>Cómo comprobar el cambio de Wi-Fi</h2>
<p>Después de guardar, abre los ajustes de Wi-Fi de tu teléfono y selecciona el nombre actualizado. Comprueba la conexión con los datos móviles apagados un momento y vuelve a activarlos. Si el teléfono ya navega y solo falla un dispositivo, actualiza en ese dispositivo la red que tenía guardada.</p>'''
    if g.group=='equipo' or g.ip=='192.168.100.1':
        return '''<h2>Antes de restablecer el equipo</h2>
<p>Anota el modelo, la IP que responde y el mensaje que aparece. Reiniciar el equipo interrumpe la conexión unos minutos. Restablecer los valores de fábrica puede borrar los ajustes de red. Si solo cambió la dirección, actualiza el marcador del navegador y conserva la configuración.</p>'''
    return '''<h2>Cómo cambiar el Wi-Fi sin perder el acceso</h2>
<ol><li>Comprueba que el panel controla la red que quieres editar. Busca Wi-Fi o Wireless y verifica el nombre de red (SSID). Si compartes el equipo, avisa a quienes estén conectados.</li>
<li>Guarda la nueva clave en un lugar privado. Si el equipo lo permite, elige WPA3 o WPA2 con AES según la compatibilidad de tus dispositivos.</li>
<li>Aplica el cambio y vuelve a conectar primero un teléfono. Si funciona, actualiza las computadoras, impresoras y demás dispositivos. Mantén la contraseña de administración separada de la del Wi-Fi.</li></ol>
<p class="es-nota">Si olvidaste el acceso al panel, revisa la recuperación del fabricante. Un restablecimiento de fábrica puede borrar los datos del proveedor. Antes de hacerlo, confirma cómo volver a configurar el servicio.</p>'''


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


def article(g,guides,source,public):
    linked = {g.ip}

    def format_text(text):
        def link(m):
            ip = m[0]
            if ip in linked or ip not in guides:
                return ip
            linked.add(ip)
            return f'<a href="/es{guides[ip].path}">{ip}</a>'
        return re.sub(r'(?<!/)\b(?:\d+\.){3}\d+\b',link,e(text))

    hero = localized_visual(public,g.ip)
    supplementary = localized_visual(public,g.ip,'secondary')
    if not hero and g.ip in ALTS:
        img = re.search(r'<main\b.*?<img [^>]*src="(/images/[^"]+)"',source,re.S)
        if img:
            hero = f'<img loading="lazy" decoding="async" src="{e(img[1])}" alt="{e(ALTS[g.ip])}">'
    quick = actions(g,source,format_text)
    body = paragraphs(g.body,format_text)
    problems = table(('Qué ocurre','Qué puedes hacer'),g.errors,format_text)
    faq = ''.join(f'<h3>{format_text(q)}</h3><p>{format_text(a)}</p>' for q,a in g.faq)
    return f'''{quick}
<p class="es-small">Guía en español · 31 de diciembre de 2026</p>
<section id="pasos">{body}</section>
{hero}
<section id="problemas"><h2>Si tienes problemas con {g.ip}</h2>{problems}</section>
{gateway()}{chr(10)+supplementary if supplementary else ""}
{details(g)}
<section id="preguntas"><h2>Preguntas frecuentes</h2>{faq}</section>
<h2>Otras guías en español</h2>{cards(guides[ip] for ip in g.related)}
{references(source,g.ip)}'''


def page(public,template,assets,path,title,desc,content,guide=None):
    url = BASE+'/es'+path
    logo = re.search(r'<a href="/" class="brand-logo".*?</a>',template,re.S)[0]
    logo = logo.replace('href="/"','href="/es/ip/"').replace('RouterIPHub Home','RouterIPHub en español')
    analytics = re.search(r'<!-- Production Analytics Gatekeeper -->.*?(?=\s*<link rel="stylesheet" href="/css/task-first\.css)',template,re.S)[0]
    noscript = re.search(r'<!-- Google Tag Manager \(noscript\) -->.*?<!-- End Google Tag Manager \(noscript\) -->',template,re.S)[0]
    theme = re.search(r'<!-- Instant Theme Initializer.*?</script>',template,re.S)[0]
    shared = re.search(r'<link rel="stylesheet" href="/css/style\.css[^"]*">',template)[0]
    tw = asset(public,'css/task-first.css')
    js = asset(public,'js/task-first.js')
    text = '/text/es'+path.rstrip('/')+'.md'
    crumbs = [{'@type':'ListItem','position':1,'name':'Guías IP','item':BASE+INDEX}]
    breadcrumb = ''
    if guide:
        crumbs.append({'@type':'ListItem','position':2,'name':guide.ip,'item':url})
        breadcrumb = f'<nav class="es-crumb" aria-label="Ruta de navegación"><a href="{INDEX}">Guías IP</a> › {guide.ip}</nav>'
    graph = [{'@type':'BreadcrumbList','itemListElement':crumbs}] if guide else []
    obj = {'@type':'TechArticle' if guide else 'CollectionPage','url':url,
           'name':title,'description':desc,'inLanguage':'es',
           'publisher':{'@type':'Organization','name':'RouterIPHub','url':BASE+'/'},
           'dateModified':DATE}
    if guide:
        obj.update(headline=title,datePublished=DATE,author={'@type':'Organization','name':'RouterIPHub','url':BASE+'/about/'})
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
    kind = 'article' if guide else 'website'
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
  <link rel="icon" type="image/svg+xml" href="/favicon.svg">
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
  <script defer src="{js}"></script>
  <script type="application/ld+json">{schema}</script>
  {analytics}
</head>
<body>
  {noscript}
  <header class="site-header"><div class="container nav-wrap">
    {logo}
    <nav class="es-nav" aria-label="Navegación principal"><a href="{INDEX}">Guías IP</a><a href="#puerta">Encontrar mi router</a></nav>
    <div class="header-actions">{menu(path,True)}
      <button class="es-theme" type="button" hidden aria-label="Cambiar tema claro u oscuro" title="Cambiar tema">
        <svg width="20" height="20" viewBox="0 0 24 24" stroke="currentColor" stroke-width="2" fill="none" aria-hidden="true"><path d="M21 13A9 9 0 0 1 11 3a9 9 0 1 0 10 10Z"/></svg>
      </button>
    </div>
  </div></header>
  <main class="es-main">
{breadcrumb}
    <article><h1>{e(title)}</h1>
    {content}
    <p class="es-small"><a href="{text}">Versión en texto</a> · <a href="{path}" hreflang="en">Leer en inglés</a></p></article>
  </main>
  <footer class="es-foot"><strong>RouterIPHub.com</strong> · <a href="{INDEX}">Todas las guías IP</a>
  <p>Guías independientes para tu red doméstica. No te pedimos contraseñas.</p>
  <p>En inglés · <a href="/about/" hreflang="en">Quiénes somos</a> · <a href="/contact/" hreflang="en">Contacto</a> · <a href="/privacy/" hreflang="en">Privacidad</a> · <a href="/terms/" hreflang="en">Condiciones</a></p></footer>
</body>
</html>
'''


def generate(public):
    public = Path(public)
    guides = read_guides()
    shell = (public/'ip/192-168-1-1/index.html').read_text(encoding='utf-8')
    assets = ('  <link rel="stylesheet" href="'+asset(public,'css/idioma.css')+'">\n'
              '  <script defer src="'+asset(public,'js/idioma.js')+'"></script>')
    pairs = {'/ip/':None,**{g.path:g for g in guides.values()}}
    files = {}
    for path,guide in pairs.items():
        f = public/path.strip('/')/'index.html'
        original = f.read_text(encoding='utf-8')
        if f'rel="canonical" href="{BASE}{path}"' not in original:
            raise ValueError('Check canonical: '+path)
        files[f] = english(original,path,assets)
        if guide:
            title,desc = guide.title,guide.desc
            main = article(guide,guides,original,public)
        else:
            title = 'Direcciones IP para entrar al router y configurar el Wi-Fi'
            desc = 'Busca la dirección IP de tu router por marca o modelo, comprueba la puerta de enlace y sigue las instrucciones en español para entrar y configurar tu red Wi-Fi.'
            main = directory(guides)
        files[public/'es'/path.strip('/')/'index.html'] = page(public,shell,assets,path,title,desc,main,guide)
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
