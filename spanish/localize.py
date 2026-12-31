"""Localized text nodes and accessibility attributes in the shared site markup."""
from html import unescape, escape
from pathlib import Path
import re

# Leave code, commands, diagram formatting, addresses and URL targets intact.
TOKEN = re.compile(r'<!--.*?-->|<(svg|style|script)\b.*?</\1\s*>|<(?:[^>"\']|"[^"]*"|\'[^\']*\')+>|[^<]+|<',re.I|re.S)
ATTR = re.compile(r'\b(aria-label|alt|title|placeholder|data-label)="([^"]+)"')
IP = re.compile(r'(?<![\w.])(?:\d{1,3}\.){3}\d{1,3}(?!\w|\.\d)')
SPLIT = re.compile(r'\s+')
ASSET = Path(__file__).with_name('es.json')


def transform(markup,translate):
    def fragment(s):
        value = SPLIT.sub(' ',unescape(s)).strip()
        if not re.search(r'[a-zA-Z]',value) or re.fullmatch(r'(?:https?://|www\.)[^ ]+', value):
            return s
        if '┌' in value:
            # Keep line breaks and cell widths in the original network diagram.
            for source,target in [('Public WAN / ISP','WAN pública/ISP'),('Cable / Fiber / 5G Modem','Módem cable/fibra/5G'),('WAN Interface','Interfaz WAN'),('DEFAULT GATEWAY ROUTER','ROUTER PRINCIPAL'),('Admin Portal (Port 80 HTTP) & DHCP Lease Server','Panel local (HTTP, puerto 80) y servidor DHCP'),('Wi-Fi Guest','Invitados'),('Phone / PC','Móvil / PC'),('Guest Phone','Invitado'),('Smart TV','Smart TV'),('Host LAN','Host LAN'),('Isolated','Aislado')]:
                s=s.replace(source,target.center(len(unescape(source))))
            return s
        addresses = IP.findall(value)
        key = IP.sub('{ip}',value)
        if not re.search('[a-zA-Z]',key.replace('{ip}','')):
            return s
        replacement = translate(key)
        if addresses:
            original = iter(addresses)
            if replacement.count('{ip}') != len(addresses):
                raise ValueError('IP count changed in '+key)
            replacement = re.sub(r'\{ip\}',lambda _:next(original),replacement)
        return s[:len(s)-len(s.lstrip())]+escape(replacement,quote=True)+s[len(s.rstrip()):]

    def token(m):
        s=m[0]
        if m[1] or s.startswith(('<!--','</')):
            return s
        if s.startswith('<'):
            return ATTR.sub(lambda a:a[1]+'="'+fragment(a[2])+'"',s)
        return fragment(s)
    result = TOKEN.sub(token,markup)
    # A translation can change a comma-led text node to a word-led one.
    result = re.sub(r'(</(?:a|strong|b|em|code|kbd)>)(?=[a-zA-ZáéíóúÁÉÍÓÚ¿])',r'\1 ',result)
    result = re.sub(r'(</(?:a|strong|b|em|code|kbd)>) +(?=[.,;)])',r'\1',result)
    return result


def frame(s):
    return s[s.index('<header class="site-header"'):s.index('</footer>')+9]


def validate_pair(english,spanish,path):
    """Fail the build if localized pages lose a section, navigation or linked step."""
    def structure(doc):
        tags = re.findall(r'<(h[1-6]|li|ol|ul|th|td|tr|table|section|nav|button)\b',doc)
        targets = re.findall(r'<a\b[^>]*?\bhref="([^"]+)"',re.sub(
            r'<details class="rh-lang">.*?</details>','',doc,flags=re.S))
        destinations = [u for u in targets if not u.startswith('/text/')]
        icons = re.findall(r'<link rel="(?:icon|shortcut icon|apple-touch-icon|manifest)"[^>]*>',doc)
        return tags,destinations,icons

    tags,links,icons = structure(english)
    translated = [u.replace('/ip/','/es/ip/',1) if u.startswith('/ip/') else u for u in links]
    if not icons or (tags,translated,icons) != structure(spanish):
        raise ValueError('Review Spanish headings, navigation, tables, links or icons for '+path)
    if f'href="/text/es{path.rstrip("/")}.md"' not in spanish:
        raise ValueError('Missing Spanish text edition for '+path)
