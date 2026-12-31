"""Task-specific editorial overrides shared by full builds and targeted releases."""
from html import escape, unescape
from hashlib import sha256
import json
from pathlib import Path
import re

BASE = 'https://routeriphub.com'
DATE = '2026-12-31'
HUB = '/howto/tp-link-deco-troubleshooting/'
TITLE = 'TP-Link Deco Troubleshooting by Symptom'
DESC = ('Find the right TP-Link Deco guide for a red light, Wi-Fi drops, slow speeds, '
        'app access or a device that won’t connect. Check which Deco is affected first.')
AFTER = '<!-- rh-after-answer -->'
TOPICS = {'power':'Light or power', 'drops':'Drops or low speeds', 'app':'App or browser',
          'device':'One device', 'mode':'Existing router'}
# Each entry supplies a starting observation, not just another article title.
GUIDES = [
    ('power','tp-link-deco-red-light','A Deco light is red',
     'Check which unit is red and whether the light pulses or stays solid. The meaning varies by model.',
     'blinking flashing pulsing solid led satellite offline main modem internet'),
    ('power','tp-link-deco-keeps-restarting','A unit keeps restarting',
     'Watch the light sequence on that unit. A full startup cycle points to a different problem than a brief Wi-Fi drop.',
     'reboot power supply loop resets'),
    ('drops','tp-link-deco-keeps-disconnecting','Wi-Fi keeps disconnecting',
     'Try the same device beside the main Deco and again near the satellite. Note where the connection drops.',
     'drops offline intermittent disconnects unstable roaming'),
    ('drops','tp-link-deco-slow-speed','Speeds drop in another room',
     'Compare the same speed test on one device at both units before moving a satellite.',
     'slow speed internet throughput wireless'),
    ('drops','tp-link-deco-ethernet-backhaul','A wired Deco still uses Wi-Fi',
     'Check the satellite’s connection type in the app, then trace the Ethernet cable through any switch.',
     'wired backhaul ethernet switch cable'),
    ('app','tp-link-deco-app-not-working','The app can’t find my network',
     'Confirm the TP-Link ID and selected network before you try setting up the system again.',
     'login app missing sign in no network owner unavailable'),
    ('app','access-tp-link-deco-without-app','I need access from a browser',
     'Find the current address and check which maintenance options your model supports on the web.',
     'without app 192.168.68.1 tplinkdeco.net web login password'),
    ('device','one-device-wont-connect-deco-wifi','Only one device won’t connect',
     'Check another device on the same network in the same room. If it works, start with the affected device.',
     'phone laptop computer one device cant connect'),
    ('device','connect-2-4-ghz-smart-devices-tp-link-deco','A smart device won’t pair',
     'Check the device’s 2.4 GHz requirement and choose a pairing method supported by your Deco.',
     '2.4ghz iot plug camera bulb 2g pairing smart home'),
    ('device','tp-link-deco-wifi-7-mlo-not-working','Wi-Fi 7 MLO isn’t working',
     'Check support on both the connected Deco and the phone or computer using it.',
     'mlo multi link wifi 7 6 ghz'),
    ('mode','tp-link-deco-access-point-mode','I already have a router',
     'Identify which device assigns addresses before deciding whether to switch Deco to access point mode.',
     'double nat existing router gateway isp ap mode dhcp'),
]


def url(slug):
    return '/howto/' + slug + '/'


def once(s, pattern, value):
    result, n = re.subn(pattern, lambda _: value, s, count=1, flags=re.S)
    if not n:
        raise ValueError('Template changed: ' + pattern)
    return result


def assets(s, public, script=True):
    for path, tag in [('css/task-first.css','<link rel="stylesheet" href="{}">'),
                      ('js/task-first.js','<script defer src="{}"></script>')][:2 if script else 1]:
        key = sha256((public/path).read_bytes()).hexdigest()[:10]
        if path in s:
            s = re.sub(re.escape(path) + r'\?v=\w+', path + '?v=' + key, s)
        else:
            s = s.replace('</head>', '  ' + tag.format('/' + path + '?v=' + key) + '\n</head>', 1)
    return s


def directory(header, footer):
    schema = {'@type':'CollectionPage', 'name':TITLE, 'url':BASE+HUB, 'description':DESC,
              'mainEntity':{'@type':'ItemList','numberOfItems':len(GUIDES), 'itemListElement':[]}}
    cards = []
    for i,(topic, slug, name, intro, terms) in enumerate(GUIDES,1):
        schema['mainEntity']['itemListElement'].append({
            '@type':'ListItem', 'position':i, 'name':name, 'url':BASE+url(slug)})
        cards.append(f'''      <a class="rh-card" href="{url(slug)}" data-topic="{topic}" data-terms="{terms}">
        <span class="rh-kicker">{TOPICS[topic]}</span>
        <strong>{escape(name)}</strong><span>{escape(intro)}</span>
        <span class="rh-go">Read the guide <span aria-hidden="true">→</span></span>
      </a>''')
    filters = '\n'.join(f'        <button type="button" data-filter="{key}">{name}</button>'
                        for key,name in [('all','All guides'), *TOPICS.items()])
    head = header(TITLE, DESC, BASE+HUB, active_nav='howto',
                  breadcrumbs=[('Home','/'),('How to Guide','/howto/'),('TP-Link Deco',HUB)],
                  schemas_json_ld=[schema])
    return head + f'''
  <main class="container rh-paths rh-hub">
    <span class="rh-kicker">Mesh Wi-Fi</span>
    <h1>{TITLE}</h1>
    <div class="rh-start">
      <p><strong>The whole home is offline</strong><br>Start at the main Deco connected to your modem or gateway. Check that cable and the modem’s internet light first.</p>
      <p><strong>Only one room is offline</strong><br>Try the same phone next to the main Deco. If it works there, check the affected satellite’s light and connection in the app.</p>
    </div>
    {AFTER}
    <h2>What’s happening on your network?</h2>
    <div id="deco-controls" hidden>
      <div class="rh-row">
        <label class="sr-only" for="deco-search">Search Deco guides</label>
        <input type="search" id="deco-search" placeholder="Try blinking red or Ethernet" autocomplete="off">
        <button type="button" id="deco-clear">Clear filters</button>
      </div>
      <div class="rh-row rh-filters" role="group" aria-label="Filter by symptom">
{filters}
      </div>
      <p class="rh-hint" id="deco-results" role="status" aria-live="polite"></p>
    </div>
    <div class="rh-grid">
{chr(10).join(cards)}
    </div>
    <section class="rh-end">
      <h2>Looking for Deco settings?</h2>
      <p>Use the Deco app for setup and Wi-Fi changes. For browser access, check whether your model supports it and whether
      <a href="/ip/192-168-68-1/">192.168.68.1</a> is still its address. In access point mode, look in the main router’s connected-device list.</p>
      <div class="rh-row"><a href="/brands/tp-link/#deco-app">Get the Deco app</a>
      <a href="/brands/tp-link/#deco-models">Find your Deco model</a> <a href="/howto/">All troubleshooting guides</a></div>
    </section>
  </main>
''' + footer()


def pilot(s, ip):
    if 'data-rh-actions' in s:
        return s
    xfinity = ip == '10.0.0.1'
    if xfinity:
        intro = 'Connect to your home Xfinity network. If your gateway uses 10.0.0.1, check that Admin Tool access is enabled before you open it.'
        label, anchor = 'Open Xfinity Admin Tool', 'check-gateway-ip'
        extra = '''<p class="rh-hint">On supported gateways, open the Xfinity app and choose <strong>WiFi → View WiFi equipment → Advanced settings → Admin Tool online access</strong>. Enable access and save. Use <strong>admin</strong> and your Admin Tool password.</p>'''
        app = ' <a data-rh-event="app" href="https://www.xfinity.com/support/articles/admin-tool-access" rel="nofollow noopener noreferrer" target="_blank">Xfinity app instructions</a>'
        help_links = '<a href="/isp/xfinity-gateway-login-admin-access/#default-gateway-credentials">Password rejected</a> <a href="/howto/lpb-piso-wifi-10-0-0-1/">Using Piso WiFi?</a>'
    else:
        intro = 'Connect to your own router’s Wi-Fi or Ethernet. If its management address is 192.168.0.1, open it below. Check that you recognize the router before entering your admin password.'
        label, anchor = 'Open 192.168.0.1', 'confirm-gateway-ip'
        extra = ''
        app = ''
        help_links = '<a href="/howto/no-default-router-admin-password/">Password rejected</a> <a href="/howto/192-168-0-1-opens-wrong-router/">Wrong router</a>'
    block = f'''
          <div class="rh-paths rh-access" data-rh-actions data-ip-quick-actions="{ip}">
            <p>{intro}</p>
            <div class="rh-row">
              <a class="rh-primary" data-rh-event="open" href="http://{ip}/" target="_blank" rel="nofollow noopener noreferrer" aria-label="{label} (opens a new tab)">{label}</a>
              <button type="button" class="copy-btn" hidden data-rh-event="copy" data-copy="{ip}" aria-label="Copy IP {ip}">Copy IP</button>
              <a data-rh-event="gateway" href="#{anchor}">Find my gateway</a>{app}
            </div>
            {extra}
            <p class="rh-hint">Use this link only if your model supports local HTTP access. Follow the official app or HTTPS instructions if required. Stop at an unexpected security warning.</p>
            <div class="rh-row rh-next"><a href="#troubleshooting">Page won’t open</a> {help_links}</div>
          </div>
          {AFTER}
          <p style="font-size:.9rem;color:var(--text-secondary)">By <a href="/authors/vikas-behl/">Vikas Behl</a> · Documentation reference · Updated <time datetime="{DATE}">December 31, 2026</time></p>
        </header>'''
    # Retain the full profile below the recovery guidance.
    byline = re.search(r'<div class="byline-meta-card".*?(?=\s*</header>)',s,re.S)[0]
    s = re.sub(r'<div class="post-meta-top"[^>]*>.*?</div>\s*','',s,count=1,flags=re.S)
    s = once(s, r'(?<=</h1>).*?<aside aria-label="Quick Summary".*?</aside>', block)
    s = s.replace('</article>',byline+'\n      </article>',1)
    return updated(re.sub(r'(?m)^ +$', '', s))


def updated(s):
    s = re.sub(r'("dateModified":\s*")[0-9T:+Z.-]+(")', r'\g<1>'+DATE+r'\2', s)
    return re.sub(r'<time datetime="[\d-]+" class="byline-date">[^<]+</time>',
                  f'<time datetime="{DATE}" class="byline-date">December 31, 2026</time>',s)


# The title, search snippet and first decision must all describe the same equipment.
REWRITES = {
    '192.168.2.1': (
        '192.168.2.1 Login for Bell and Belkin Routers',
        'Find the 192.168.2.1 sign-in page for your Bell Home Hub, Giga Hub or Belkin router. Check the model to see where to look for the administrator password.',
        'Which name is on the unit?',
        '<strong>Bell</strong> — Check the Home Hub or Giga Hub model before looking for the password. '
        '<strong>Belkin</strong> — Connect to the Belkin network and confirm the router’s current address.'),
    '192.168.8.1': (
        '192.168.8.1 Login for GL.iNet or Huawei',
        'Open 192.168.8.1 on a GL.iNet travel router or Huawei mobile gateway. Find the correct network, admin password and first check if hotel Wi-Fi gets in the way.',
        'Travel router or mobile gateway?',
        '<strong>GL.iNet</strong> — Join the travel router’s own network. If the hotel page appears instead, '
        '<a href="/howto/gl-inet-beryl-ax-192-168-8-1-hotel-wifi/">check the hotel Wi-Fi connection</a>. '
        '<strong>Huawei</strong> — Connect to the hotspot and read the web address on its label.'),
    '192.168.10.1': (
        '192.168.10.1 TRENDnet Login and Model Check',
        'Check whether your TRENDnet TEW-827DRU or TEW-829DRU uses 192.168.10.1. Locate the admin password and confirm the gateway if a different device answers.',
        'Check the TRENDnet model',
        'Look for <strong>TEW-827DRU</strong> or <strong>TEW-829DRU</strong> on the case. '
        'For another model, <a href="/find-router-ip/">find the current gateway</a> and check the manual before signing in.'),
    '192.168.11.1': (
        '192.168.11.1 Buffalo AirStation Login and AP Mode',
        'Find a Buffalo AirStation at 192.168.11.1 in router mode. If it works as an access point, find its assigned address and check the model’s setup card.',
        'Find the AirStation in its current mode',
        'If the AirStation routes your network, compare your gateway with <strong>192.168.11.1</strong>. '
        'If another router assigns addresses, <a href="/howto/access-router-in-access-point-mode/">look up the access point</a> in that router’s device list.'),
    '192.168.12.1': (
        '192.168.12.1 T-Mobile Gateway Login and App Help',
        'Check which T-Mobile gateway settings open at 192.168.12.1, how the Nokia 5G21 differs and where to change Wi-Fi settings when the browser only shows status.',
        'What can your gateway change?',
        'A status screen can mean the connection worked. Check your model on the label. If Wi-Fi controls are missing, '
        '<a href="/isp/t-mobile-5g-gateway-login-admin-access/">check the T-Mobile app and model instructions</a>.'),
    '192.168.31.1': (
        '192.168.31.1 Xiaomi Router Setup and Sign-In',
        'Set up a Xiaomi router or sign back in at 192.168.31.1. Check when the AC1200 setup name works and which password to use on a configured network.',
        'First setup or returning owner?',
        '<strong>First setup</strong> — Connect to the Xiaomi network shown on the router. '
        '<strong>Already set up</strong> — Join your current network and use the administrator password you chose.'),
    '192.168.88.1': (
        '192.168.88.1 MikroTik Login with WebFig or WinBox',
        'Find the right MikroTik LAN port, confirm whether your model uses 192.168.88.1 and choose WebFig or WinBox using the instructions for your hardware.',
        'Choose a MikroTik access method',
        'Check the quick guide for the LAN port before plugging in. <strong>WebFig</strong> runs in your browser. '
        'If the guide specifies <strong>WinBox</strong>, use that application to connect as directed.'),
    '192.168.178.1': (
        '192.168.178.1 FRITZ!Box Login and Address Help',
        'Open your FRITZ!Box using fritz.box or 192.168.178.1 in router mode. Find the assigned address if another router manages your home network in IP client mode.',
        'Locate the FRITZ!Box interface',
        'On your home network, try <strong>fritz.box</strong> for a FRITZ!Box in router mode. '
        'In <strong>IP client mode</strong>, look up the FRITZ!Box in the main router’s connected devices.'),
    '10.0.0.138': (
        '10.0.0.138 – Which Telstra Modem Address Works?',
        'Check whether 10.0.0.138 still applies to your Telstra modem. Identify your Smart Modem generation and find its current login address before signing in.',
        'Match your modem generation',
        'An older guide may point to <strong>10.0.0.138</strong>. If the label says Smart Modem, '
        '<a href="/isp/telstra-smart-modem-login-admin-access/">identify your Telstra model</a> before trying a legacy address.'),
    '192.168.3.1': (
        '192.168.3.1 Huawei Home Router Login and Setup',
        'Check if 192.168.3.1 is the address of your Huawei home router. Follow first setup or sign in again and find the separate route for a mobile hotspot.',
        'Identify the Huawei device',
        'For a home Wi-Fi router, join its network and check the address printed on its base. '
        'If your mobile hotspot lists <a href="/ip/192-168-8-1/">192.168.8.1</a>, follow the cellular gateway instructions instead.'),
}
HOTSPOT = ('192.168.128.1 – ZTE Hotspot or Meraki Go?',
           'Sign in to the Sprint ZTE MF975S Pocket Wi-Fi at 192.168.128.1. For Meraki Go, look up the actual address of your device before opening local status.')


def metadata(s, title, desc, h1=True):
    old_title = re.search('<title>(.*?)</title>',s)[1]
    old_desc = re.search('<meta name="description" content="(.*?)">',s)[1]
    s = s.replace(old_title,escape(title)).replace(old_desc,escape(desc))
    for old,new in [(old_title,title),(old_desc,desc)]:
        s = s.replace(json.dumps(unescape(old),ensure_ascii=False),json.dumps(new,ensure_ascii=False))
    s = re.sub(r'"headline": "[^"]+"', lambda _: '"headline": '+json.dumps(title,ensure_ascii=False),s,count=1)
    if h1:
        s = re.sub(
            r'(<h1\b[^>]*>).*?</h1>', lambda m:m[1]+escape(title)+'</h1>',s,count=1,flags=re.S)
    return s


def rewrite(s, ip):
    if ip == '192.168.128.1':
        return updated(metadata(s,*HOTSPOT))
    title,desc,label,lead = REWRITES[ip]
    if 'data-rh-decision' in s or 'data-rh-actions' in s:
        return s
    s = metadata(s,title,desc)
    # Keep model-specific documentation, sources and recovery instructions below the lead.
    s = once(s,r'<!-- Intent-Matching Intro -->.*?(?=<!-- Quick Answer Box)',f'''<p data-rh-decision style="font-size:1.08rem;line-height:1.65;margin:.7rem 0">{lead}</p>
      {AFTER}
      ''')
    s = s.replace('Diagnostic Verdict &amp; Resolution',escape(label))
    return updated(s)


def stores(deco):
    name, ios, android = ('Deco','tp-link-deco/id1186159417','tpm5') if deco else ('Tether','tp-link-tether/id599496594','tether')
    return (f'<a href="https://apps.apple.com/us/app/{ios}" rel="nofollow noopener noreferrer">{name} for iOS</a> · '
            f'<a href="https://play.google.com/store/apps/details?id=com.tplink.{android}" rel="nofollow noopener noreferrer">{name} for Android</a>')


BRAND_DESC = 'Choose TP-Link Deco, Archer or a range extender. Find the right app for iOS or Android, check browser support and open setup help for your exact model.'


def brand(s):
    if 'id="deco-app"' in s:
        return s
    s = metadata(s, 'TP-Link Router Login, Deco and Extender Setup', BRAND_DESC)
    s = once(s, r'(?<=</h1>).*?(?=<!-- Brand Models Table -->)', f'''
      <p>Check the product family, model and hardware version on the label. They determine which app or browser instructions apply.</p>
      <section class="rh-paths" aria-label="Choose your TP-Link product">
        <div class="rh-grid">
          <div class="rh-card" id="tether-app">
            <strong>Archer router</strong>
            <p>Use your local administrator password. If you’re setting up a new router, follow its password prompt.</p>
            <p><a href="#archer-models">Find an Archer model</a> · <a href="/ip/192-168-0-1/">Check 192.168.0.1</a></p>
            <p><a href="https://www.tp-link.com/us/tether/product-list/" rel="nofollow noopener">Check Tether compatibility</a></p>
            <p>{stores(False)}</p>
          </div>
          <div class="rh-card" id="deco-app">
            <strong>Deco mesh</strong>
            <p>Use the Deco app for setup. If the network is missing, check the account that owns it.</p>
            <p><a href="#deco-models">Find a Deco model</a> · <a href="/ip/192-168-68-1/">Check browser access</a></p>
            <p><a href="{HUB}">Troubleshoot Deco by symptom</a></p>
            <p>{stores(True)}</p>
          </div>
          <div class="rh-card">
            <strong>Range extender</strong>
            <p>For a new extender, check the setup network on the label. A paired extender may have a different address.</p>
            <a href="/extenders/tplinkrepeater-net/">Open the setup guide</a>
            <a href="/howto/find-extender-ip-after-setup/">Find the current IP</a>
            <a href="/howto/tp-link-extender-not-working/">Fix a failed connection</a>
          </div>
        </div>
      </section>
      ''')
    s = s.replace('<th>Username</th>','<th>Management</th>').replace('<th>Password</th>','<th>Sign-in</th>')
    seen = set()
    def row(m):
        tr = m[0]
        family = next((f for f in ('deco','archer','omada') if '/routers/tp-link-'+f+'-' in tr),None)
        if family is None:
            return tr
        method, login = {'deco':('Deco app','Owner account'), 'archer':('Browser or supported Tether','Setup password'),
                         'omada':('Controller or standalone','Configured admin account')}[family]
        if family not in seen:
            tr = tr.replace('<tr>',f'<tr id="{family}-models" style="scroll-margin-top:5rem">',1)
            seen.add(family)
        cells = re.findall('<td>.*?</td>',tr,re.S)
        if len(cells) == 5:
            tr = tr.replace(cells[2],'<td>'+method+'</td>',1).replace(cells[3],'<td>'+login+'</td>',1)
        return tr
    s = re.sub('<tr>.*?</tr>',row,s,flags=re.S)
    s = once(s,r'<!-- Brand Firmware, App & Subnet Workflow -->.*?(?=<!-- Related Guides, Gateway IPs)', '''<h2 style="margin:2rem 0 .65rem">Before updating firmware</h2>
      <p>Match the hardware version and purchase region to the support page for the exact model.
      For Deco, check the update option in the Deco app. For a router, follow the
      <a href="/howto/tp-link-router-security-update/">TP-Link firmware guide</a>.</p>
      ''')
    return updated(s)


def model(s, row):
    if 'data-rh-model' in s:
        return s
    slug = row['slug']
    name = 'TP-Link ' + row['model_name']
    deco = slug.startswith('tp-link-deco-')
    omada = slug.startswith('tp-link-omada-')
    if deco:
        first = 'Install the Deco app, sign in with your TP-Link ID and follow the prompts to add the main unit.'
        returning = ('Select the existing network in the Deco app. For a supported browser interface, '
                     'confirm the current address and use the owner’s TP-Link ID password.')
        help_links = f'<a href="{HUB}">Troubleshoot Deco by symptom</a> · <a href="/howto/tp-link-deco-app-not-working/">Network missing in the app</a>'
        method = 'Owner TP-Link ID'
        recovery = ('If another router assigns addresses, check its device list for the Deco. '
                    'For a supported browser, see <a href="/howto/access-tp-link-deco-without-app/">Deco web access</a> '
                    'and <a rel="nofollow noopener" href="https://www.tp-link.com/us/support/faq/2641/">TP-Link’s sign-in instructions</a>.')
    elif omada:
        first = 'Check the hardware version and choose the standalone or controller setup in the ER605 installation guide.'
        returning = 'For an adopted gateway, use the managing controller. For standalone operation, check the current LAN address and use the configured administrator account.'
        help_links = '<a href="/find-router-ip/">Find the gateway address</a>'
        method = 'Configured admin account'
        recovery = 'Confirm which controller manages the gateway before trying a local sign-in. Ask the network administrator if you do not manage it.'
    else:
        first = 'Join the Archer network and open the address listed in your hardware guide. Follow the setup wizard to create a local admin password if prompted.'
        returning = 'Use the admin password you set or the linked TP-Link ID if the sign-in screen requests it. Check your exact hardware version for Tether support.'
        help_links = '<a href="/ip/192-168-0-1/">Check 192.168.0.1</a> · <a href="/howto/no-default-router-admin-password/">No admin password on the label?</a>'
        method = 'Router admin or linked account'
        recovery = ('If a different router opens, <a href="/howto/192-168-0-1-opens-wrong-router/">identify the device first</a>. '
                    'For an Archer used as an access point, <a href="/howto/access-router-in-access-point-mode/">find its assigned address</a>.')
    title = name+' Setup and Sign-In'
    desc = f'Find setup and sign-in instructions for {name}. Check your hardware version, choose the right management method and troubleshoot access.'
    s = metadata(s,title,desc)
    s = once(s,r'(?<=</h1>).*?(?=<!-- Hardware Specs Grid -->)',f'''
      <div class="answer-box" data-rh-model style="line-height:1.65">
        <p>Match the model and hardware version on the label to the <a href="#official-companion-app-and-documentation">manufacturer’s guide</a>.</p>
        <p style="margin-top:.7rem"><strong>First setup</strong> — {first}</p>
        <p style="margin:.7rem 0"><strong>Sign in again</strong> — {returning}</p>
        <p>{help_links}</p>
      </div>
      ''')
    s = once(s, r'<span class="spec-item-label">Fallback IP</span>.*?(?=<span class="spec-item-label">Default SSID Pattern)',f'''<span class="spec-item-label">Sign-in method</span>
          <span class="spec-item-val">{method}</span>
        </div>
        <div class="spec-item">
          ''')
    s = once(s, r'<!-- Credentials & Upstream Conflict Resolution -->.*?(?=<!-- Factory Reset Procedure -->)',f'''<h2 id="password-lookup-and-resolving-subnet-conflicts" style="font-size:1.4rem;margin:2rem 0 .6rem">Sign-in and address help</h2>
      <p>{recovery}</p>
      ''')
    s = re.sub(r'"text": "The default username is [^"]+"',lambda m: '"text": '+json.dumps(returning,ensure_ascii=False),s)
    s = re.sub(r'"text": "The factory default IP address [^"]+"',lambda m: '"text": '+json.dumps(
        'Check whether '+row['default_ip']+' is still the device address. '+returning,ensure_ascii=False),s)
    s = re.sub(r'(>Default Admin::</td>\s*<td[^>]*>)[^<]+',lambda m:m[1]+method,s)
    s = s.replace('Default Admin::','Sign-in:').replace('Password Lookup & Resolving Subnet Conflicts','Sign-in and address help')
    if deco:
        s = once(s,r'<div class="hardware-diagram-card">.*?(?=<h2 id="password-lookup)', '')
        s = once(s,r'<!-- Factory Reset Procedure -->.*?(?=<!-- Official Resources -->)',f'''<h2 id="how-to-factory-reset-{row['slug']}" style="font-size:1.4rem;margin:2rem 0 .6rem">Before a factory reset</h2>
      <p>{row['reset_instructions']} <a href="https://www.tp-link.com/us/support/faq/1457/" rel="nofollow noopener">Review the reset and reboot options</a> before you proceed.</p>
      <h2 id="led-indicator-diagnostic-cheat-sheet" style="font-size:1.4rem;margin:2rem 0 .6rem">Check the status light</h2>
      <p>Note which unit is affected and whether the light is steady or pulsing.
      <a href="/howto/tp-link-deco-red-light/">Check a red light on the main Deco or satellite</a>.</p>
      ''')
        # Keep previously published deep links, including the speed class.
        reset_id = re.search(r'href="#(how-to-factory-reset-[^"]+)"',s)
        if reset_id:
            s = s.replace('id="how-to-factory-reset-'+slug+'"','id="'+reset_id[1]+'"')
        s = re.sub(r'("name": "How do I reset[^"]+".*?"text": )"[^"]+"',lambda m:m[1]+json.dumps(row['reset_instructions'],ensure_ascii=False),s,flags=re.S)
        s = re.sub(r'As a <strong>[^\n]+', 'Check your hardware revision before choosing a port. For a wired satellite, see <a href="/howto/tp-link-deco-ethernet-backhaul/">how to confirm Ethernet backhaul</a>.',s)
        s = s.replace('LED Indicator Diagnostic Cheat-Sheet','Check the status light')
    download = '<p>Follow the ER605 guide for your region and hardware version.</p>' if omada else '<p>'+stores(deco)+'</p>'
    if not deco and not omada:
        download = '<p><a href="https://www.tp-link.com/us/tether/product-list/" rel="nofollow noopener">Check Tether compatibility</a></p>'+download
    manual = row['official_manual_url'] if not omada else 'https://www.tp-link.com/us/support/download/er605/'
    s = once(s, r'(?<=id="official-companion-app-and-documentation">).*?(?=<div class="byline-meta-card")', f'''Official support and documentation</h2>
      <div style="margin:1rem 0 2rem;line-height:1.9">
        {download}
        <p><a href="{manual}" rel="nofollow noopener">Check hardware versions and manuals</a></p>
      </div>
      ''')
    s = s.replace('Official Companion App & Documentation','Official support and documentation')
    s = re.sub(r'Verified and maintained by <strong>Vikas Behl</strong>[^\n]*',
               'This reference uses manufacturer documentation. Match the version on your label before following a procedure.',s)
    s = re.sub(r'<span class="byline-role">Reviewed by</span>.*?Hardware Verified</span>',
               '<span class="byline-role">Guide type</span><span class="byline-status">Documentation reference</span>',s,flags=re.S)
    return updated(s)


ROLES = {
    '192.168.100.1': 'Modem status', '192.168.1.2': 'Assigned device',
    '192.168.1.250': 'Extender setup', '192.168.68.1': 'Deco app',
    '192.168.4.1': 'eero app', '192.168.86.1': 'Google Home',
    '192.168.112.1': 'AmpliFi settings', '192.168.212.1': 'Multy setup',
    '192.168.128.1': 'ZTE hotspot', '10.0.1.1': 'AirPort Utility',
    '10.0.0.1': 'Xfinity gateway', '192.168.12.1': 'T-Mobile gateway',
    '10.0.0.138':'Legacy modem', '10.10.10.1':'Confirm address',
    '192.168.8.1':'Travel router or hotspot',
}


def ipdir(s, gateways):
    if 'data-rh-roles' in s:
        return s
    s = once(s, r'Most users searching for a router IP .*?instant diagnostic resolution\.', '''<span data-rh-roles>Choose the address that matches your task. Your gateway, modem and connected devices can each have a different local address.</span><br>
        <a href="/find-router-ip/">Router login</a> · <a href="/ip/192-168-100-1/">Modem status</a> ·
        <a href="/ip/192-168-68-1/">Deco mesh</a> · <a href="/ip/192-168-1-2/">Assigned device</a> ·
        <a href="/ip/192-168-1-250/">Extender setup</a>''')
    s = s.replace('Auto-Detect Router Gateway','Check the gateway').replace('Cisco Meraki Go (GX20, GX50)','Sprint ZTE MF975S Pocket Wi-Fi')
    for item in gateways:
        ip = item['ip']
        marker = f'<a href="/ip/{item["slug"]}/">{ip}</a>'
        if marker not in s:
            continue
        start = s.index(marker)
        end = s.index('</a>', start+len(marker))
        part = s[start:end]
        if ip in REWRITES:
            part = re.sub(r'(<p [^>]*>)[^<]+</p>', lambda m:m[1]+escape(item['brands'])+'</p>',part,count=1)
        label = ROLES.get(ip,'Router login')
        part = re.sub(r'Credentials: <span>[^<]*</span>',label,part)
        part = part.replace('Explore &amp; Fix &rarr;',f'Guide <span class="sr-only">for {ip}</span> &rarr;')
        s = s[:start]+part+s[end:]
    # Group the existing cards, retaining one destination per address.
    start = s.index('    <!-- Complete IP Cards Grid -->')
    end = s.index('  </main>', start)
    groups = {key:[] for key in ('Router and gateway logins', 'Modems and hotspots',
                                  'Mesh systems and apps', 'Extenders and assigned addresses')}
    cards = re.findall(r'        <div class="card"[^>]*>.*?\n        </div>',s[start:end],re.S)
    if len(cards) != len(gateways):
        raise ValueError('Unexpected gateway card count: '+str(len(cards)))
    for card in cards:
        ip = re.search(r'<a href="/ip/[^"]+/">([.0-9]+)</a>',card)[1]
        if ip in ('192.168.100.1','192.168.128.1','192.168.8.1','10.0.0.138'):
            key = 'Modems and hotspots'
        elif ip in ('192.168.4.1','192.168.68.1','192.168.86.1','192.168.112.1','192.168.212.1','10.0.1.1'):
            key = 'Mesh systems and apps'
        elif ip in ('192.168.1.2','192.168.1.250'):
            key = 'Extenders and assigned addresses'
        else:
            key = 'Router and gateway logins'
        groups[key].append(card)
    body = []
    for title,items in groups.items():
        body.append(f'    <h2 style="margin:2rem 0 .9rem;font-size:1.4rem">{title}</h2>')
        body.append('    <div class="grid-3" style="display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,300px),1fr));gap:1.25rem">')
        body.extend(items)
        body.append('    </div>')
    return s[:start]+'\n'.join(body)+'\n'+s[end:]


def howto(s):
    if HUB in s:
        return s
    s = s.replace('Find out whether a red Deco points to the internet feed or a satellite link, and what to check before you reset anything.',
                  'Is your Deco blinking red or staying solid red? Check the main unit and each satellite before you consider a reset.')
    row = f'<tr><td>My Deco shows a red light, drops Wi-Fi or won’t pair.</td><td><a href="{HUB}">Choose a Deco symptom</a></td></tr>'
    s = s.replace('<tbody>','<tbody>'+row,1)
    mark = 'Wi-Fi, mesh and extenders</h3>'
    i = s.index('<tbody>',s.index(mark))+len('<tbody>')
    return s[:i]+f'<tr><td><a href="{HUB}">TP-Link Deco troubleshooting</a></td><td>Choose a guide by symptom and affected unit.</td></tr>'+s[i:]


def home(s):
    if HUB not in s:
        s = s.replace('Look up my model</a>',f'''Look up my model</a>
        <a class="quick-ip-tag" href="/howto/">Fix a connection problem</a>
        <a class="quick-ip-tag" href="{HUB}">Troubleshoot Deco</a>''',1)
    return s


def hubs(s, section):
    if 'data-rh-start' in s:
        return s
    if section == 'routers':
        s = re.sub(r'(<div class="card router-model-card" data-brand="cisco" data-model="cisco meraki go gx[^"]+".*?)Default Gateway: [^\n]+',
                   lambda m: m[1].replace('192.168.128.1','')+'Find the hardware IP in the Meraki Go app.',s,flags=re.S)
        s = s.replace('Model-specific setup sheets, factory default passwords, physical reset button durations, and LED diagnostic cheat-sheets.',
                      'Read the model and hardware version on the label. Search below for setup, sign-in and recovery instructions.').replace('verified router models','router models')
        s = re.sub(r'(<a href="/ip/192-168-68-1/"><strong>192.168.68.1</strong></a>) &bull; Pass: <code>[^<]+</code>',
                   r'\1 &bull; <a href="/brands/tp-link/#deco-app">Deco app</a>',s)
        s = re.sub(r'(/routers/tp-link-(?:archer|omada)-[^"]+/".{0,1500}?) &bull; Pass: <code>[^<]+</code>',r'\1 &bull; Use your configured account',s,flags=re.S)
    if section == 'tools':
        s = s.replace('Instant, client-side networking utilities engineered for real-life utility. 100% private: no data or passwords ever leave your browser.',
                      'Choose a tool for your task. The address your router uses at home can differ from the public address a website sees.')
    links = {
        'routers':[('First setup','/howto/access-my-router-settings-page/'),('Find my gateway','/find-router-ip/'),('Forgot admin password','/howto/no-default-router-admin-password/')],
        'isp':[('Find the local gateway','/find-router-ip/'),('No internet access','/howto/access-router-settings-without-internet/'),('Can’t sign in','/tools/router-login-troubleshooter/')],
        'extenders':[('Set up a new extender','/howto/install-wifi-extender/'),('Find a paired extender','/howto/find-extender-ip-after-setup/'),('Fix weak coverage','/howto/wifi-slow-in-one-room/')],
        'tools':[('Fix router login','/tools/router-login-troubleshooter/'),('Find a local gateway','/find-router-ip/'),('Check a public IP','/tools/ip-address-checker/')],
    }[section]
    nav = ' · '.join(f'<a href="{href}">{label}</a>' for label,href in links)
    return s.replace('</h1>','</h1>\n      <p data-rh-start style="margin:.65rem 0 1rem;line-height:1.9">'+nav+'</p>\n',1)


def back(s):
    if HUB in s:
        return s
    link = f'<p style="margin:1.3rem 0"><a href="{HUB}">Browse all TP-Link Deco fixes by symptom</a></p>'
    if '<section id="choose-the-right-tool">' in s:
        return s.replace('<section id="choose-the-right-tool">',link+'\n      <section id="choose-the-right-tool">',1)
    return s.replace('</article>',link+'\n      </article>',1)


MERAKI_HELP = 'https://documentation.meraki.com/Go/Operate_and_Maintain/User_Guides/Local_Status_Page_for_Meraki_Go_Hardware'


def meraki(s, row):
    """A GX local status page needs the actual device address, not a generic login."""
    if 'data-rh-gx' in s:
        return s
    name = row['model_name']
    s = metadata(s, name+' Local Status and Address Help',
                 f'Find your {name} in the Meraki Go app and open its local status page. Check the hardware address and local password before changing any settings.')
    answers = iter(['Find the current hardware IP in the Meraki Go app, or use my.meraki.com on the local network.',
                    'For a local password prompt, follow Cisco’s local status instructions for your configured device.',
                    'Check Cisco’s model instructions before resetting. A factory reset is unnecessary for looking up the current address.'])
    s = re.sub(r'("acceptedAnswer": \{\s*"@type": "Answer",\s*"text": )"[^"]+"',
               lambda m:m[1]+json.dumps(next(answers)),s,count=3)
    s = once(s,r'(?<=</h1>).*?(?=<div class="byline-meta-card")',f'''
      <div class="answer-box" data-rh-gx>
        <p>Connect to the network served by your {name}. In the Meraki Go app, select the gateway under Hardware and check its current IP address.</p>
        <p style="margin-top:.65rem">Type that address into the browser’s address bar. Cisco also documents <strong>my.meraki.com</strong> for local status. Confirm the device before entering a password.</p>
      </div>
      <h2 id="hardware-configuration-and-specifications">Identify your gateway</h2>
      <p>Match the model and serial number to the unit in your app. This device is a {escape(row['hardware_type'].lower())}. The label on a connected access point identifies a different device.</p>
      <h2 id="hardware-architecture-and-deployment-notes">Check the local connection</h2>
      <p>Use the correct local network and confirm your computer has received an address. If you see another device’s page, return to the app and check the selected gateway.</p>
      <h2 id="password-lookup-and-resolving-subnet-conflicts">Local sign-in</h2>
      <p>The Configure and Ethernet tabs can prompt for a separate local password. Check the Local Password setting in the Meraki Go app and follow Cisco’s instructions below.</p>
      <h2 id="how-to-factory-reset-{row['slug']}">Before considering a reset</h2>
      <p>You can look up the current address without resetting the gateway. If another person manages it, ask them to confirm the settings first.</p>
      <h2 id="led-indicator-diagnostic-cheat-sheet">Check connection status</h2>
      <p>Compare the status shown in the app with the local status page. If local access works but internet access fails, check the gateway’s upstream connection.</p>
      <h2 id="official-companion-app-and-documentation">Cisco documentation</h2>
      <p><a href="{MERAKI_HELP}" rel="nofollow noopener">Open Cisco’s local status page instructions</a></p>
      ''')
    s = re.sub(r'<div class="byline-review-group">.*?</div>', '<div class="byline-review-group">Documentation reference</div>',s,count=1,flags=re.S)
    s = re.sub(r'Verified and maintained by <strong>Vikas Behl</strong>[^\n]*','Based on Cisco’s Meraki Go local status documentation.',s)
    s = re.sub(r'<tr>\s*<td[^>]*>Default (?:Admin|IP|Gateway)::</td>.*?</tr>','',s,flags=re.S)
    s = re.sub(r'<li><a href="/ip/[^"]+"[^>]*>&rarr; [^<]+(?:Login Guide|Fallback Guide)</a></li>','',s)
    s = s.replace('How to Factory Reset '+name,'Before considering a reset').replace('LED Indicator Diagnostic Cheat-Sheet','Check connection status')
    return updated(re.sub(r'(?m)^ +$','',s))


def gx_brand(s):
    return re.sub(r'(<tr>\s*<td><a href="/routers/cisco-meraki-go-gx[^"]+">.*?</td>).*?(?=<td><a href="/routers/cisco-meraki-go-gx)',
                  r'\1\n              <td>See app</td><td>Local status</td><td>Check local password</td>\n              ',s,flags=re.S)


def write(path, text):
    path.parent.mkdir(parents=True,exist_ok=True)
    if not path.exists() or path.read_text(encoding='utf-8') != text:
        path.write_text(text,encoding='utf-8')


def indexes(root, pages):
    public = root/'public'
    search = public/'data/search-index.json'
    entries = json.loads(search.read_text(encoding='utf-8'))
    names = {p:(unescape(re.search('<title>(.*?)</title>',s)[1]),
                unescape(re.search('<meta name="description" content="([^"]*)"',s)[1])) for p,s in pages.items()}
    if not any(e['url']==HUB for e in entries):
        entries.append(dict(url=HUB,category='Setup Guide',badge='Deco Troubleshooting',keywords='tp-link deco mesh troubleshoot by symptom'))
    for e in entries:
        path = e['url']
        # Layout-only changes keep the original search labels and descriptions.
        if path in names and (path in REWRITTEN or path in (HUB, '/ip/', '/ip/192-168-0-1/', '/ip/10-0-0-1/', '/ip/192-168-68-1/')
                              or path.startswith(('/routers/tp-link-','/brands/tp-link/'))):
            e['title'],e['snippet'] = names[path]
        if path.startswith('/routers/cisco-meraki-go-gx'):
            e['title'],e['snippet'] = names[path]
            e['keywords'] = e['keywords'].replace('192.168.128.1','local status')
        if path==HUB:
            e['badge']='Deco Troubleshooting'
        if path=='/ip/192-168-128-1/':
            e['keywords']='192.168.128.1 192-168-128-1 sprint zte mf975s pocket wifi hotspot meraki go actual address'
        for _,slug,_,_,terms in GUIDES:
            if path==url(slug) and terms not in e['keywords']:
                e['keywords'] += ' '+terms
    write(search,json.dumps(entries,indent=2))
    for directory_path in (root,public):
        for filename in ('llms.txt','llms-full.txt'):
            f = directory_path/filename
            s = f.read_text(encoding='utf-8')
            if BASE+HUB not in s:
                marker = next(line for line in s.splitlines() if BASE+url('tp-link-deco-red-light') in line)
                s = s.replace(marker,f'- [{TITLE}]({BASE}{HUB}): {DESC}\n'+marker)
            def correct(m):
                path = m[1]
                if path in names and (path.startswith(('/routers/tp-link-','/routers/cisco-meraki-go-gx')) or path=='/brands/tp-link/' or path in REWRITTEN):
                    title,desc = names[path]
                    return f'- [{title}]({BASE}{path}): {desc}'
                return m[0]
            write(f,re.sub(r'^- \[.*?\]\(https://routeriphub\.com(/[^)]+)\).*$',correct,s,flags=re.M))
    def dated(m):
        path = m[1]
        if path not in pages:
            return m[0]
        if '<lastmod>' not in m[0]:
            return m[0].replace('</loc>', '</loc>\n    <lastmod>'+DATE+'</lastmod>')
        return re.sub(r'<lastmod>([^<]+)</lastmod>',lambda t:'<lastmod>'+max(t[1],DATE)+'</lastmod>',m[0])
    for file in (public/'sitemaps').glob('*.xml'):
        s = file.read_text(encoding='utf-8')
        if file.name=='guides.xml' and BASE+HUB not in s:
            s = s.replace('  <url>', f'''  <url>
    <loc>{BASE}{HUB}</loc>
    <lastmod>{DATE}</lastmod>
    <changefreq>monthly</changefreq>
    <priority>0.8</priority>
  </url>
  <url>''',1)
        write(file,re.sub(r'<url>\s*<loc>https://routeriphub\.com(/[^<]*)</loc>.*?</url>',dated,s,flags=re.S))
    index = public/'sitemap.xml'
    s = index.read_text(encoding='utf-8')
    def group(m):
        children = (public/m[1].lstrip('/')).read_text(encoding='utf-8')
        latest = max(re.findall(r'<lastmod>([^<]+)</lastmod>',children),default='')
        if not latest:
            return m[0]
        return f'<sitemap>\n    <loc>{BASE}{m[1]}</loc>\n    <lastmod>{latest}</lastmod>\n  </sitemap>'
    write(index,re.sub(r'<sitemap>\s*<loc>https://routeriphub\.com(/sitemaps/[^<]+)</loc>.*?</sitemap>',group,s,flags=re.S))


def ip_path(ip):
    return '/ip/'+ip.replace('.','-')+'/'


REWRITTEN = {ip_path(ip) for ip in [*REWRITES,'192.168.128.1']}


def version_search(public, paths):
    # The browser caches app.js for a year. Tie both URLs to their actual files.
    script = sha256((public/'js/app.js').read_bytes()).hexdigest()[:12]
    index = sha256((public/'data/search-index.json').read_bytes()).hexdigest()[:12]
    for path in paths:
        f = public/path.strip('/')/'index.html'
        text = f.read_text(encoding='utf-8')
        write(f,re.sub(r'<script src="/js/app\.js[^"]*"(?: data-search-version="[^"]*")? defer></script>',
                       f'<script src="/js/app.js?v={script}" data-search-version="{index}" defer></script>',text,count=1))


def apply(root, header, footer):
    public = root/'public'
    pages = {}
    def get(path):
        return (public/path.strip('/')/'index.html').read_text(encoding='utf-8')
    gateways = json.loads((public/'data/gateways.json').read_text(encoding='utf-8'))
    rows = json.loads((public/'data/routers.json').read_text(encoding='utf-8'))
    pages[HUB] = assets(directory(header, footer),public)
    pages['/'] = home(get('/'))
    pages['/ip/'] = ipdir(get('/ip/'),gateways)
    pages['/howto/'] = howto(get('/howto/'))
    pages['/brands/cisco/'] = gx_brand(get('/brands/cisco/'))
    pages['/brands/tp-link/'] = assets(brand(get('/brands/tp-link/')),public,False)
    for section in ['isp','extenders','routers','tools']:
        path = '/'+section+'/'
        pages[path] = hubs(get(path),section)
    for ip in ['192.168.0.1','10.0.0.1']:
        path = ip_path(ip)
        pages[path] = assets(pilot(get(path),ip),public)
    for ip in [*REWRITES,'192.168.128.1']:
        path = ip_path(ip)
        pages[path] = rewrite(get(path),ip)
    for path in [ip_path('192.168.68.1'),*(url(g[1]) for g in GUIDES)]:
        pages[path] = back(get(path))
        if HUB not in pages[path]:
            raise ValueError('Missing Deco return link on '+path)
    from ip_first_actions import GUIDES as action_guides, render as first_actions
    for ip in action_guides:
        path = ip_path(ip)
        pages[path] = first_actions(ip, pages[path] if path in pages else get(path), public)
    for row in rows:
        if row['slug'].startswith('tp-link-'):
            path = '/routers/'+row['slug']+'/'
            pages[path] = model(get(path),row)
        elif row['slug'].startswith('cisco-meraki-go-gx'):
            path = '/routers/'+row['slug']+'/'
            pages[path] = meraki(get(path),row)
    for path,s in pages.items():
        write(public/path.strip('/')/'index.html',s)
    indexes(root,pages)
    version_search(public,pages)
    from spanish import generate as spanish_ip_guides
    spanish_ip_guides(public)


if __name__ == '__main__':
    import build_pseo_engine as build
    from generate_text_editions import generate
    root = Path(build.ROOT_DIR)
    build.export_datasets()
    apply(root,build.get_header,build.get_footer)
    generate(root)
