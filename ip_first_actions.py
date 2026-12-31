"""Opening actions for the IP guides beyond the two original quick-action pages.

A local HTTP link is an explicit per-model editorial decision. All other primary
links lead to instructions. No device discovery or automatic connections.
"""
from dataclasses import dataclass
from html import escape
import re


@dataclass(frozen=True)
class Start:
    intro: str
    label: str
    destination: str
    links: tuple
    note: str = ''
    gateway: str = '/find-router-ip/'


# LOCAL is replaced with only the specified private IP, never a URL from input.
LOCAL = 'local-http'
FORGOT = ('Password rejected', '/howto/no-default-router-admin-password/')
OFFLINE = ('Page won’t open', '#troubleshooting')
CHANGED = ('Address changed', '/howto/router-ip-address-keeps-changing/')
AP = ('Access point mode', '/howto/access-router-in-access-point-mode/')
APP_HELP = ('Can’t find my network', '#if-you-cannot-connect')
DECISION = ('Check my setup', '#match-my-setup')
FIX = ('Page won’t open', '#access-help')
GUIDES = {
    '192.168.1.1': Start(
        'Connect to your router’s main Wi-Fi or a LAN port. If your gateway is 192.168.1.1, open it and check that the sign-in screen belongs to your router.',
        'Open 192.168.1.1', LOCAL,
        (('Page won’t open','/howto/why-is-192-168-1-1-not-working/'),
         ('Password rejected','/howto/192-168-1-1-admin-password-incorrect/'),
         ('Using a phone','/howto/open-192-168-1-1-on-phone/')),
        gateway='#check-gateway-ip'),
    '192.168.50.1': Start(
        'Join your ASUS router’s network. If its current LAN address is 192.168.50.1, open the router page and use the administrator password you set.',
        'Open ASUS router', LOCAL,
        (('Address changed','/howto/asus-router-ip-address-changed/'),
         ('ASUS app not working','/howto/asus-router-app-not-working/'), AP),
        gateway='#find-real-gateway'),
    '192.168.100.1': Start(
        'Checking cable signal levels or event logs? Connect to your home network and confirm that your modem lists 192.168.100.1 as its status address.',
        'Check modem status', LOCAL,
        (('Read signal levels','/howto/check-modem-signal-levels/'),
         ('Modem behind a router','/howto/access-cable-modem-behind-router/'),
         ('Huawei fiber settings','/howto/access-huawei-fiber-router-settings/')),
        'To change Wi-Fi settings, find your router’s gateway.'),
    '192.168.1.254': Start(
        'Check the provider name on your gateway. For AT&T, look for the Device Access Code. For a BT Smart Hub, use the Hub Manager admin password.',
        'AT&T gateway help', '/isp/att-fiber-gateway-login-admin-access/',
        (('Open 192.168.1.254',LOCAL),('AT&T code rejected','/howto/att-device-access-code-not-working/'),
         ('BT Hub won’t open','/howto/why-cant-i-access-my-bt-hub-manager/')),
        gateway='#check-gateway-ip'),
    '192.168.1.2': Start(
        'Find 192.168.1.2 in your main router’s connected-device list. Match its name or hardware address to a device you own before trying to sign in.',
        'Identify the device','/howto/see-who-is-connected-to-wifi/',
        (('Confirmed device','#logging-in'),AP,('Address changed',CHANGED[1])),
        'A phone or printer can have this address too. Only use a management page documented for your device.',
        '#check-real-gateway'),
    '192.168.1.250': Start(
        'Already paired your NETGEAR extender? Look up its current address in the main router’s device list. The setup address may have changed.',
        'Find my extender’s IP','#find-the-extender-in-your-routers-device-list',
        (('New extender setup','#new-extender-setup'),('Which entry is mine?','#what-if-two-netgear-entries-look-alike'),
         ('Extender missing','#what-if-the-extender-never-appears')),
        'For a new or reset extender, check the setup network and address printed in its instructions.'),
    '10.10.10.1': Start(
        'Check your device’s current gateway before trying 10.10.10.1. If you manage the router, compare that address with the login instructions for its model.',
        'Check my gateway','#find-real-gateway',
        (('Confirmed address','#how-to-login'),('Sign-in help','#default-credentials'),OFFLINE),
        'On a workplace, hotel or school network, ask the network administrator for help.'),
    '192.168.128.1': Start(
        'For a Sprint ZTE MF975S, join the hotspot’s Wi-Fi and open its Web UI. If you have a Meraki Go gateway, look up its current IP address in the app.',
        'Open ZTE hotspot',LOCAL,
        (('Meraki Go instructions','#meraki-go'),('ZTE password','#default-credentials'),OFFLINE)),
    '192.168.212.1': Start(
        'Check your Zyxel Multy model and operating mode. In Standard Mode, the address may be 192.168.212.1 or 192.168.212.5. In bridge mode, look up the assigned address.',
        'Check the Multy address','#what-is',
        (('Browser sign-in','#how-to-login'),('Bridge mode',AP[1]),OFFLINE),
        'Follow the web or app instructions for the exact model. A different gateway may be managing your network.'),
    # Product-specific leads are sourced from the existing IP editorial records.
    '192.168.2.1': Start('', 'Open 192.168.2.1', LOCAL,
        (('Bell modem password','#model-sign-in'),('Belkin login help','#match-my-setup'),FIX)),
    '192.168.8.1': Start('', 'Open 192.168.8.1', LOCAL,
        (('GL.iNet on hotel Wi-Fi','/howto/gl-inet-beryl-ax-192-168-8-1-hotel-wifi/'),
         ('Huawei hotspot','#model-sign-in'),FIX)),
    '192.168.10.1': Start('', 'Open TRENDnet router', LOCAL,
        (('Find the admin password','#model-sign-in'),DECISION,FIX)),
    '192.168.11.1': Start('', 'Open AirStation', LOCAL,
        (('Setup card help','#model-sign-in'),AP,FIX)),
    '192.168.12.1': Start('', 'Open gateway status', LOCAL,
        (('T-Mobile app help','/isp/t-mobile-5g-gateway-login-admin-access/'),
         ('Nokia 5G21 settings','#model-sign-in'),FIX),
        'The Nokia 5G21 supports this address. Other models may show status only.'),
    '192.168.31.1': Start('', 'Open Xiaomi router', LOCAL,
        (('AC1200 setup','#model-sign-in'),FORGOT,FIX)),
    '192.168.88.1': Start('', 'Open WebFig', LOCAL,
        (('Check the login method','#model-sign-in'),DECISION,FIX),
        'Use the port marked for local management in your model’s quick guide.'),
    '192.168.178.1': Start('', 'Open FRITZ!Box', LOCAL,
        (('Device password','#model-sign-in'),('IP client mode',AP[1]),FIX)),
    '10.0.0.138': Start('', 'Find my Telstra modem','/isp/telstra-smart-modem-login-admin-access/',
        (('Older modem address','#model-sign-in'),DECISION,FIX),
        'Use the address in your own modem’s instructions. Your Smart Modem may use a different local address.'),
    '192.168.3.1': Start('', 'Open Huawei router', LOCAL,
        (('First setup','#model-sign-in'),('Mobile hotspot','/ip/192-168-8-1/'),FIX)),
    '10.0.1.1': Start(
        'Open AirPort Utility on your Mac. Select the base station that matches the name and location of the unit you want to manage.',
        'AirPort Utility steps','#choose-the-right-tool',
        (('Check the base station','#second-task'),('Non-Apple router','#third-task'),APP_HELP),
        'Check the selected base station before editing wireless settings. Its password can differ from your Wi-Fi password.'),
    '192.168.4.1': Start(
        'Open the eero app and select your home network. To change the network name or password, start in Settings.',
        'Find settings in eero','#choose-the-right-tool',
        (('Device offline','#second-task'),APP_HELP,('Separate ISP router','#third-task')),
        'Seeing 192.168.4.1 as your gateway doesn’t mean you can change eero Wi-Fi settings in a browser.'),
    '192.168.86.1': Start(
        'Open Google Home and select the home that contains your Nest Wifi or Google Wifi network. Check the network name before editing Wi-Fi settings.',
        'Google Home steps','#choose-the-right-tool',
        (('Find a device','#second-task'),APP_HELP,('Other router','#third-task')),
        'After changing the password, reconnect a device to the same network with the new password.'),
    '192.168.68.1': Start(
        'Use the Deco app to set up your network or change Wi-Fi settings. For browser diagnostics, check the model and the current address first.',
        'Deco app settings','#choose-the-right-tool',
        (('Browser access','/howto/access-tp-link-deco-without-app/'),('Access point mode','#third-task'),
         ('Troubleshoot Deco','/howto/tp-link-deco-troubleshooting/')),
        'If another router assigns addresses, check its device list for the main Deco.'),
    '192.168.112.1': Start(
        'For Wi-Fi settings, open the AmpliFi app and select your router. For an advanced option, check whether your model provides it in the web interface.',
        'AmpliFi app steps','#choose-the-right-tool',
        (('Web interface','#second-task'),('Mesh point','#third-task'),APP_HELP),
        'Use the management address for the router you selected. A mesh point may have its own address.'),
}

APPS = {'10.0.1.1','192.168.4.1','192.168.86.1','192.168.68.1','192.168.112.1'}
PROVIDER = ('BT Smart Hub help','/isp/bt-smart-hub-manager-login-admin-access/')
HTTP_NOTE = ('Open this address only on your own network if your device supports local HTTP. '
             'Use HTTPS or the official app if required. Stop at an unexpected security warning.')


def link(ip, label, target, primary=False, event=None):
    attrs = ' class="rh-primary"' if primary else ''
    if target == LOCAL:
        target = 'http://'+ip+'/'
        event = 'open'
        attrs += ' target="_blank" rel="nofollow noopener noreferrer" aria-label="'+escape(label)+' (opens a new tab)"'
    if event:
        attrs += f' data-rh-event="{event}"'
    return f'<a href="{escape(target)}"{attrs}>{escape(label)}</a>'


def panel(ip):
    from task_first import REWRITES
    cfg = GUIDES[ip]
    lead = escape(cfg.intro)
    if not lead:
        lead = REWRITES[ip][3]
        # Keep the first mention of another IP linked, but avoid duplicate shortcuts.
        for _, href in (*cfg.links, ('',cfg.destination), ('',cfg.gateway)):
            if not href.startswith('/ip/'):
                lead = re.sub('<a href="'+re.escape(href)+'">(.*?)</a>',r'\1',lead)
    if ip in APPS:
        event = 'app'
    elif cfg.destination in ('#find-real-gateway','#find-the-extender-in-your-routers-device-list','/howto/see-who-is-connected-to-wifi/'):
        event = 'gateway'
    else:
        event = None
    primary = [link(ip,cfg.label,cfg.destination,True,event)]
    if ip=='192.168.1.254':
        primary.append(link(ip,*PROVIDER,primary=True))
    primary.append(f'<button type="button" class="copy-btn" hidden data-rh-event="copy" data-copy="{ip}" aria-label="Copy IP {ip}">Copy IP</button>')
    if ip!='10.10.10.1':
        primary.append(link(ip,'Find my gateway',cfg.gateway,event='gateway'))
    else:
        primary.append(link(ip,'Identify my model','/routers/'))
    links = [link(ip,label,target,event='app' if 'app help' in label.lower() or 'app not working' in label.lower() else None)
             for label,target in cfg.links]
    hint = cfg.note
    if cfg.destination==LOCAL or any(target==LOCAL for _,target in cfg.links):
        hint = (hint+' '+HTTP_NOTE).strip()
    return f'''<div class="rh-paths rh-access" data-rh-actions data-ip-quick-actions="{ip}" role="group" aria-label="Start here">
          <p>{lead}</p>
          <div class="rh-row">{' '.join(primary)}</div>
          <p class="rh-hint">{escape(hint)}</p>
          <div class="rh-row rh-next">{' '.join(links)}</div>
        </div>'''


def change(s, pattern, replacement):
    result, count = re.subn(pattern, replacement, s, count=1, flags=re.S)
    if count != 1:
        raise ValueError('Missing IP template anchor: ' + pattern)
    return result


def insert_local(s, ip, heading, message, label):
    # Keep the manual fallback beside the device identification or setup step.
    target = link(ip, label, LOCAL)
    return change(s, heading, lambda m:m[0]+f'\n<p style="margin:.65rem 0 1rem">{message} {target}. Stop at an unexpected security warning.</p>')


def prepare(ip, s, marker):
    """Replace the old top controls, preserving tables, images, sources and anchors."""
    block = panel(ip)
    if 'data-rh-actions' in s:
        # A repeat build may read the previously published HTML as its source.
        return change(s, r'<div class="rh-paths rh-access" data-rh-actions.*?</div>\s*(?='
                      +re.escape(marker)+')', lambda _:block+'\n        ')
    cfg = GUIDES[ip]
    # The Markdown publisher restores its link after the new action group.
    s = re.sub(r'(?m)^[ \t]*<p data-text-version[^>]*>.*?</p>[ \t]*\n','',s,count=1)
    s = s.replace(marker,'')
    s = re.sub(r'<div class="post-meta-top"[^>]*>.*?</div>\s*','',s,count=1,flags=re.S)
    s = re.sub(r'<div class="silo-badge silo-badge-ip">Technical (?:Reference|Guide)</div>\s*','',s,count=1)
    if 'data-ip-quick-actions=' in s:
        s = change(s,r'[ \t]*<div data-ip-quick-actions="[^"]+"[^>]*>.*?</div>\s*<p[^>]*>.*?</p>\s*</div>\n?', '')
    if '<header class="post-header">' in s:
        # Long biographies and source links remain available below the article.
        m = re.search(r'<div class="byline-meta-card".*?(?=\s*</header>)',s,re.S)
        if not m or '</article>' not in s:
            raise ValueError('Missing article profile: '+ip)
        profile = m[0]
        s = s[:m.start()]+s[m.end():]
        s = s.replace('</article>',profile+'\n      </article>',1)
    if ip in ('192.168.100.1','192.168.1.2','192.168.1.254'):
        s = change(s,r'<aside aria-label="Quick Summary".*?</aside>\s*','')
    if ip=='192.168.1.1':
        s = change(s,r'(<h2 id="quick-login-check">.*?</h2>)\s*<p>.*?</p>\s*',r'\1\n')
    if ip=='192.168.1.2':
        s = insert_local(s,ip,r'<section id="logging-in"[^>]*>\s*<h2[^>]*>.*?</h2>',
                         'If you have confirmed your own device uses 192.168.1.2 for HTTP management,',
                         'open the device page')
    if ip=='192.168.1.250':
        s = change(s,r'<p>By <a href="/authors/.*?</p>\s*','')
        start = '<p id="new-extender-setup"><strong>Setting up a new extender?</strong></p>'
        s = change(s,r'<h2 id="which-address-do-i-use">.*?</h2>',lambda m:m[0]+'\n'+start)
        s = insert_local(s,ip,re.escape(start),
                         'Join the setup network and follow the <a href="/extenders/mywifiext-net/">NETGEAR setup guide</a>. If your manual lists 192.168.1.250 for HTTP setup,',
                         'open the setup page')
    if ip in ('192.168.128.1','192.168.212.1'):
        s = change(s, r'(?<=</h1>)\s*<p[^>]*>.*?</p>(?=\s*</header>)','')
        if ip=='192.168.128.1':
            s = change(s,r'<p (?=style="[^"]*">\s*For Meraki Go, find)', '<p id="meraki-go" ')
        else:
            s = s.replace('</a>Use the address documented for your model', '</a> — Use the address documented for your model')
    if ip=='10.10.10.1':
        s = s.replace('Type <code>10.10.10.1</code> into the <strong>address bar</strong>, not the search bar.',
                      'Confirm the management address in your model’s guide. Only enter <code>10.10.10.1</code> if it matches.')
    if ip in APPS:
        s = change(s,r'<p>Updated <time [^>]*>.*?</time></p>\s*<div class="verdict-box">.*?</div>\s*','')
        tasks = iter(['first-task','second-task','third-task'])
        def anchors(m):
            section, n = re.subn('<h3>',lambda _:f'<h3 id="{next(tasks)}">',m[0],count=3)
            if n!=3:
                raise ValueError('Missing app choice for '+ip)
            return section
        s = change(s,r'<section id="choose-the-right-tool">.*?</section>',anchors)
        if ip=='192.168.68.1':
            s = s.replace('Browse all TP-Link Deco fixes by symptom','Get the Deco app for iOS or Android').replace(
                '<a href="/howto/tp-link-deco-troubleshooting/">Get the Deco app for iOS or Android',
                '<a href="/brands/tp-link/#deco-app">Get the Deco app for iOS or Android')
    if not cfg.intro:
        s = change(s,r'<p data-rh-decision[^>]*>.*?</p>','')
        if ip not in ('192.168.2.1','192.168.8.1'):
            s = change(s,r'[ \t]*<div class="action-btn-group">\s*<button[^>]*data-copy="'+re.escape(ip)+r'".*?</div>\n?','')
        s = change(s,r'<div class="verdict-box">','<div class="verdict-box" id="model-sign-in">')
        s = change(s,r'<h2 (?=[^>]*>\s*Decision Table)', '<h2 id="match-my-setup" ')
        s = change(s,r'<h2 (?=[^>]*>\s*Step-by-Step Troubleshooting)', '<h2 id="access-help" ')
        s = re.sub(r'[ \t]*<p [^>]*>\s*Confirm your model’s management address and scheme or official app before signing in\..*?</p>\n?','',s,count=1,flags=re.S)
    # Show a short credit only if the original guide named its author.
    credit = '' if ip in APPS else 'By <a href="/authors/vikas-behl/">Vikas Behl</a> · '
    line = f'<p style="font-size:.9rem;color:var(--text-secondary);margin:0 0 1rem">{credit}Updated <time datetime="2026-12-31">December 31, 2026</time></p>'
    s = change(s,r'</h1>\s*',lambda _:f'</h1>\n        {block}\n        {marker}\n        {line}\n        ')
    return s


def render(ip, html, public):
    from task_first import AFTER, assets, updated
    return assets(updated(prepare(ip,html,AFTER)), public)
