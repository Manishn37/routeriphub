"""Contextual return links for published IP troubleshooting guides."""
from pathlib import Path

LINKS = []

def apply(public):
    public = Path(public)
    for target, path, old, new in LINKS:
        if not (public / target.strip("/") / "index.html").is_file():
            continue
        page = public / path.strip("/") / "index.html"
        if not page.is_file():
            continue
        s = page.read_text(encoding="utf-8")
        if new not in s and old in s:
            page.write_text(s.replace(old,new,1),encoding="utf-8")

LINKS += [('/howto/open-192-168-1-1-on-phone/',
  '/ip/192-168-1-1/',
  'Make sure the phone is connected to your main Wi-Fi, then check the gateway in the network details.',
  'Make sure the phone is connected to your main Wi-Fi, then check the gateway in the network details. Follow the <a '
  'href="/howto/open-192-168-1-1-on-phone/">iPhone and Android router-login steps</a>.'),
 ('/howto/open-192-168-1-1-on-phone/',
  '/find-router-ip/',
  'The address shown next to <strong>Router</strong> is your gateway IP.',
  'The address shown next to <strong>Router</strong> is your gateway IP. See <a '
  'href="/howto/open-192-168-1-1-on-phone/">how to open the router page on your phone</a>.'),
 ('/howto/open-192-168-1-1-on-phone/',
  '/howto/why-is-192-168-1-1-not-working/',
  'Enter the verified IPv4 address directly.',
  'Enter the verified IPv4 address directly. See the <a href="/howto/open-192-168-1-1-on-phone/">phone-specific '
  'steps</a> if you are using iPhone or Android.')]

LINKS += [('/howto/192-168-0-1-opens-wrong-router/',
  '/ip/192-168-0-1/',
  'Confirm the router’s identity and use the app if your model is managed there.',
  'Confirm the router’s identity and use the app if your model is managed there. If <a '
  'href="/howto/192-168-0-1-opens-wrong-router/">192.168.0.1 opens the wrong router</a>, find the intended device’s '
  'current address.'),
 ('/howto/192-168-0-1-opens-wrong-router/',
  '/howto/two-routers-access-point-mode/',
  'The secondary access point has its own management address, which isn’t the client’s gateway.',
  'The secondary access point has its own management address, which isn’t the client’s gateway. See what to do when <a '
  'href="/howto/192-168-0-1-opens-wrong-router/">the gateway opens the wrong router</a>.'),
 ('/howto/192-168-0-1-opens-wrong-router/',
  '/howto/access-my-router-settings-page/',
  'If it belongs to a different router, connect to the right network or use the separately assigned management address '
  'for the device you want.',
  'If it belongs to a different router, connect to the right network or use the separately assigned management address '
  'for the device you want. Follow <a href="/howto/192-168-0-1-opens-wrong-router/">these wrong-router login '
  'checks</a>.')]

LINKS += [('/howto/access-cable-modem-behind-router/',
  '/ip/192-168-100-1/',
  'Some cable modems show status without signing in. Others require a separate management login.',
  'Some cable modems show status without signing in. Others require a separate management login. If the modem sits '
  'behind a separate router, follow the <a href="/howto/access-cable-modem-behind-router/">cable modem access '
  'steps</a>.'),
 ('/howto/access-cable-modem-behind-router/',
  '/howto/router-keeps-restarting/',
  'Record the internet status shown there and the lights on the modem or fiber box.',
  'Record the internet status shown there and the lights on the modem or fiber box. For a standalone cable modem, see '
  '<a href="/howto/access-cable-modem-behind-router/">how to reach its status page behind a router</a>.')]

LINKS += [('/ip/192-168-1-250/', '/find-router-ip/', 'The address shown next to <strong>Router</strong> is your gateway IP.', 'The address shown next to <strong>Router</strong> is your gateway IP. It identifies your main router, not necessarily a secondary device. See <a href="/ip/192-168-1-250/">how to find the NETGEAR extender’s current IP</a>.')]

LINKS += [('/howto/asus-router-ip-address-changed/',
  '/ip/192-168-50-1/',
  'The gateway address alone may take you to the main router instead of the ASUS.',
  'The gateway address alone may take you to the main router instead of the ASUS. See <a '
  'href="/howto/asus-router-ip-address-changed/">how to find the ASUS router’s current IP address</a>.'),
 ('/howto/asus-router-ip-address-changed/',
  '/howto/asus-router-app-not-working/',
  'Check that list again if its address changes.',
  'Check that list again if its address changes. If the usual ASUS address no longer opens, <a '
  'href="/howto/asus-router-ip-address-changed/">find the router’s current IP address</a>.')]

LINKS += [('/howto/check-modem-signal-levels/',
  '/ip/192-168-100-1/',
  'Your ISP can confirm which channels should be present on your service.',
  'Your ISP can confirm which channels should be present on your service. For worked downstream, SNR and upstream '
  'examples, see <a href="/howto/check-modem-signal-levels/">how to check modem signal levels</a>.'),
 ('/howto/check-modem-signal-levels/',
  '/howto/access-cable-modem-behind-router/',
  '<a href="/ip/192-168-100-1/#signal-levels">192.168.100.1\nmodem signal guide</a>',
  '<a href="/howto/check-modem-signal-levels/">192.168.100.1 modem signal guide</a>')]

LINKS += [('/howto/router-login-works-on-phone-not-computer/',
  '/howto/open-192-168-1-1-on-phone/',
  'Check the saved address and try a fresh tab in the working\nbrowser.',
  'Check the saved address and try a fresh tab in the working\n'
  'browser. If the phone opens the page but the computer does not, see <a '
  'href="/howto/router-login-works-on-phone-not-computer/">how to isolate a computer-only login problem</a>.'),
 ('/howto/router-login-works-on-phone-not-computer/',
  '/howto/why-is-192-168-1-1-not-working/',
  'Check the original browser’s settings for this address, not the router.',
  'Check the original browser’s settings for this address, not the router. If only your phone works, <a '
  'href="/howto/router-login-works-on-phone-not-computer/">compare its browser and gateway with your computer</a>.')]

LINKS += [('/howto/192-168-0-1-vs-192-168-1-1/',
  '/ip/192-168-0-1/',
  'The replacement address is not guaranteed to be <a href="/ip/192-168-1-1/"><code>192.168.1.1</code></a>.',
  'The replacement address is not guaranteed to be <a href="/ip/192-168-1-1/"><code>192.168.1.1</code></a>. See <a '
  'href="/howto/192-168-0-1-vs-192-168-1-1/">how to choose between those two default addresses</a>.'),
 ('/howto/192-168-0-1-vs-192-168-1-1/',
  '/ip/192-168-1-1/',
  'start with that address rather than trying both at random.',
  'start with that address rather than trying both at random. See <a href="/howto/192-168-0-1-vs-192-168-1-1/">how '
  'these two common gateway addresses differ</a>.')]

LINKS += [('/howto/access-router-in-access-point-mode/',
  '/howto/two-routers-access-point-mode/',
  'See what to do when <a href="/howto/192-168-0-1-opens-wrong-router/">the gateway opens the wrong router</a>.',
  'See what to do when <a href="/howto/192-168-0-1-opens-wrong-router/">the gateway opens the wrong router</a>. To log '
  'in to the secondary unit after setup, <a href="/howto/access-router-in-access-point-mode/">find its AP management '
  'address</a>.'),
 ('/howto/access-router-in-access-point-mode/',
  '/howto/access-my-router-settings-page/',
  'Look for that other device in the main router’s connected-device list or in the manufacturer’s app.',
  'Look for that other device in the main router’s connected-device list or in the manufacturer’s app. For a fixed or '
  'previously assigned address, see <a href="/howto/access-router-in-access-point-mode/">how to access a router in '
  'access point mode</a>.'),
 ('/howto/access-router-in-access-point-mode/',
  '/howto/192-168-0-1-opens-wrong-router/',
  'with a manually assigned address may be absent, even while it’s\nworking.',
  'with a manually assigned address may be absent, even while it’s\n'
  'working. See <a href="/howto/access-router-in-access-point-mode/">how to recover access to an AP with a fixed '
  'address</a>.')]

LINKS += [('/howto/find-extender-ip-after-setup/',
  '/extenders/',
  'If it already works and you just need to sign in, find its current IP address in your main router’s connected '
  'devices.',
  'If it already works and you just need to sign in, find its current IP address in your main router’s connected '
  'devices. For a mixed-brand network or similar device entries, <a '
  'href="/howto/find-extender-ip-after-setup/">identify your extender’s current IP after setup</a>.'),
 ('/howto/find-extender-ip-after-setup/',
  '/ip/192-168-1-250/',
  'If you can’t find the expected screen, check the <a href="/extenders/">extender login directory</a>.',
  'If you can’t find the expected screen, check the <a href="/extenders/">extender login directory</a>. For another '
  'brand or mixed-brand network, use <a href="/howto/find-extender-ip-after-setup/">the cross-brand extender IP lookup '
  'steps</a>.'),
 ('/howto/find-extender-ip-after-setup/',
  '/howto/install-wifi-extender/',
  'If it doesn’t, look for the extender’s current IP address in your router’s connected-device list.',
  'If it doesn’t, look for the extender’s current IP address in your router’s connected-device list. See <a '
  'href="/howto/find-extender-ip-after-setup/">how to tell similar extender entries apart</a>.')]

LINKS += [('/howto/access-router-settings-without-internet/',
  '/howto/access-my-router-settings-page/',
  'Some provider apps or cloud-managed systems may require internet for their own sign-in.</p>',
  'Some provider apps or cloud-managed systems may require internet for their own sign-in.</p>\n'
  '<p>For an outage, use the <a href="/howto/access-router-settings-without-internet/">router settings without '
  'internet guide</a> to collect local status information before restarting.</p>'),
 ('/howto/access-router-settings-without-internet/',
  '/howto/wifi-connected-no-internet-android-iphone/',
  'Look for an Internet/WAN status or model-specific diagnostics.',
  'Look for an Internet/WAN status or model-specific diagnostics. Follow <a '
  'href="/howto/access-router-settings-without-internet/">these local router-access checks during an outage</a> before '
  'changing settings.'),
 ('/howto/access-router-settings-without-internet/',
  '/howto/router-keeps-restarting/',
  'try opening the router’s local page during the outage.',
  'try opening the router’s local page during the outage. See <a '
  'href="/howto/access-router-settings-without-internet/">how to reach router settings without internet service</a>.')]

LINKS += [('/howto/router-ip-address-keeps-changing/',
  '/find-router-ip/',
  'The address shown next to <strong>Router</strong> is your gateway IP. It identifies your main router, not '
  'necessarily a secondary device.',
  'The address shown next to <strong>Router</strong> is your gateway IP. It identifies your main router, not '
  'necessarily a secondary device. If the address changes, <a href="/howto/router-ip-address-keeps-changing/">compare '
  'the gateway, client and public IP</a> before changing settings.'),
 ('/howto/router-ip-address-keeps-changing/',
  '/ip/192-168-1-1/',
  'See <a href="/howto/192-168-0-1-vs-192-168-1-1/">how these two common gateway addresses differ</a>.',
  'See <a href="/howto/192-168-0-1-vs-192-168-1-1/">how these two common gateway addresses differ</a>, or <a '
  'href="/howto/router-ip-address-keeps-changing/">check which IP actually changed</a> if your old bookmark stops '
  'working.'),
 ('/howto/router-ip-address-keeps-changing/',
  '/howto/two-routers-access-point-mode/',
  'The secondary access point has its own management address, which isn’t the client’s gateway.',
  'The secondary access point has its own management address, which isn’t the client’s gateway. If your gateway '
  'changes between rooms, <a href="/howto/router-ip-address-keeps-changing/">compare the address on each network</a>.')]

LINKS += [('/howto/access-tp-link-deco-without-app/',
  '/ip/192-168-68-1/',
  'Available controls depend on the model and firmware.</p><h3>Find a Deco in Access Point mode</h3>',
  'Available controls depend on the model and firmware. See <a href="/howto/access-tp-link-deco-without-app/">Deco '
  'browser access, owner login and system log checks</a> if the app is unavailable.</p><h3>Find a Deco in Access Point '
  'mode</h3>'),
 ('/howto/access-tp-link-deco-without-app/',
  '/howto/tp-link-deco-red-light/',
  'Note the LED pattern, the affected unit and the check that made a difference before you call support.</p>',
  'Note the LED pattern, the affected unit and the check that made a difference before you call support. A configured '
  'Deco with a supported browser interface may let you <a href="/howto/access-tp-link-deco-without-app/">save a system '
  'log without the app</a>.</p>'),
 ('/howto/access-tp-link-deco-without-app/',
  '/howto/access-my-router-settings-page/',
  'Look for that other device in the main router’s connected-device list or in the manufacturer’s app.',
  'Look for that other device in the main router’s connected-device list or in the manufacturer’s app. For a supported '
  'TP-Link mesh device, see <a href="/howto/access-tp-link-deco-without-app/">the Deco browser management checks</a>.')]

LINKS += [('/howto/wireless-settings-192-168-1-1/',
  '/howto/access-my-router-settings-page/',
  'You don’t have to change anything to confirm that you’re on the right device.',
  'You don’t have to change anything to confirm that you’re on the right device. Find the <a '
  'href="/howto/wireless-settings-192-168-1-1/">wireless settings menu and match the network name</a> before '
  'editing.'),
 ('/howto/wireless-settings-192-168-1-1/',
  '/howto/change-wifi-password/',
  'Leave other settings alone unless you need to change them.',
  'Leave other settings alone unless you need to change them. If you can’t find the menu, see <a '
  'href="/howto/wireless-settings-192-168-1-1/">where wireless settings are on 192.168.1.1 routers</a>.')]

LINKS += [('/howto/192-168-1-1-admin-password-incorrect/',
  '/ip/192-168-1-1/',
  'If the password still fails, move to recovery instead of guessing.',
  'If the password still fails, move to recovery instead of guessing. Follow the <a '
  'href="/howto/192-168-1-1-admin-password-incorrect/">rejected admin password recovery checks</a>.'),
 ('/howto/192-168-1-1-admin-password-incorrect/',
  '/howto/no-default-router-admin-password/',
  'Give each a distinct name in your password manager so you can tell them apart the next time you need to '
  'change a setting.',
  'Give each a distinct name in your password manager so you can tell them apart the next time you need to '
  'change a setting. For an existing router that rejects its password, follow the <a '
  'href="/howto/192-168-1-1-admin-password-incorrect/">saved login and recovery steps</a>.'),
 ('/howto/192-168-1-1-admin-password-incorrect/',
  '/howto/access-my-router-settings-page/',
  'Trying a guessed credential doesn’t tell you whether you’re on the correct device or whether someone '
  'changed its password.',
  'Trying a guessed credential doesn’t tell you whether you’re on the correct device or whether someone '
  'changed its password. See the <a href="/howto/192-168-1-1-admin-password-incorrect/">admin password '
  'rejected troubleshooting guide</a>.')]

LINKS += [('/howto/see-who-is-connected-to-wifi/',
  '/howto/access-my-router-settings-page/',
  '<li>Connected Devices</li>',
  '<li><a href="/howto/see-who-is-connected-to-wifi/">Connected Devices: find active Wi-Fi clients</a></li>'),
 ('/howto/see-who-is-connected-to-wifi/',
  '/ip/192-168-1-1/',
  'check the main router’s device list if the access point received its address automatically.',
  'check the main router’s device list if the access point received its address automatically. Learn how to '
  '<a href="/howto/see-who-is-connected-to-wifi/">identify devices in the connected-client list</a>.')]

LINKS += [('/howto/linksys-e5600-cve-2026-160180/',
  '/brands/linksys/',
  'check for signed firmware patches inside the web UI or <strong>Linksys App</strong>.',
  'check for signed firmware patches inside the web UI or <strong>Linksys App</strong>.  For E5600 owners, '
  'see <a href="/howto/linksys-e5600-cve-2026-160180/">CVE-2026-160180 and support status</a>.'),
 ('/howto/linksys-e5600-cve-2026-160180/',
  '/howto/check-router-security-updates/',
  'Those steps reduce exposure; they don’t replace security patches.',
  'Those steps reduce exposure; they don’t replace security patches.  The <a '
  'href="/howto/linksys-e5600-cve-2026-160180/">Linksys E5600 security notice</a> shows why an up-to-date '
  'unsupported router may still need replacing.')]

LINKS += [('/howto/gl-inet-cve-2026-160464-160465/',
  '/brands/gl-inet/',
  'check for signed firmware patches inside the web UI or <strong>GL.iNet App</strong>.',
  'check for signed firmware patches inside the web UI or <strong>GL.iNet App</strong>.  Check the <a '
  'href="/howto/gl-inet-cve-2026-160464-160465/">four older GL.iNet models affected by the December security '
  'alerts</a>.'),
 ('/howto/gl-inet-cve-2026-160464-160465/',
  '/howto/gl-inet-router-security-update-cve-2026-156901/',
  'An update prompt alone is no reason to erase your settings or change passwords.',
  'An update prompt alone is no reason to erase your settings or change passwords.  For older 3.x devices, '
  'see the <a href="/howto/gl-inet-cve-2026-160464-160465/">separate December GL.iNet advisory</a>.')]

LINKS += [('/howto/tp-link-mediatek-wifi-firmware-update/',
  '/brands/tp-link/',
  'for your exact model and region.',
  'for your exact model and region.  See the <a '
  'href="/howto/tp-link-mediatek-wifi-firmware-update/">MediaTek security firmware lookup</a> for affected '
  'variants.'),
 ('/howto/tp-link-mediatek-wifi-firmware-update/',
  '/howto/tp-link-router-security-update/',
  'explains how to distinguish the newest available firmware from ongoing manufacturer support.',
  'explains how to distinguish the newest available firmware from ongoing manufacturer support.  For '
  'CVE-2026-79062, use the <a href="/howto/tp-link-mediatek-wifi-firmware-update/">model and firmware '
  'lookup</a>.')]

LINKS += [('/howto/xfinity-wifi-settings-grayed-out/',
  '/ip/10-0-0-1/',
  'A factory reset can erase the Admin Tool password, Wi-Fi settings, Bridge Mode, and custom network rules.',
  'A factory reset can erase the Admin Tool password, Wi-Fi settings, Bridge Mode, and custom network rules. '
  'If settings are grayed out, check <a href="/howto/xfinity-wifi-settings-grayed-out/">which Xfinity '
  'gateway Wi-Fi controls are managed automatically</a> first.'),
 ('/howto/xfinity-wifi-settings-grayed-out/',
  '/isp/xfinity-gateway-login-admin-access/',
  '<a href="https://www.xfinity.com/support/articles/wifi-change-admin-tool">See Xfinity’s Wi-Fi settings '
  'instructions</a>.',
  '<a href="https://www.xfinity.com/support/articles/wifi-change-admin-tool">See Xfinity’s Wi-Fi settings '
  'instructions</a>. If channel controls are unavailable, see <a '
  'href="/howto/xfinity-wifi-settings-grayed-out/">Xfinity Wi-Fi settings grayed out</a>.')]

LINKS += [('/howto/att-device-access-code-not-working/',
  '/ip/192-168-1-254/',
  'A factory reset can erase Wi-Fi settings, port forwards, IP Passthrough and a changed access code.',
  'A factory reset can erase Wi-Fi settings, port forwards, IP Passthrough and a changed access code. If you '
  'have AT&T equipment, try the <a href="/howto/att-device-access-code-not-working/">Device Access Code '
  'rejection checks</a> first.'),
 ('/howto/att-device-access-code-not-working/',
  '/isp/att-fiber-gateway-login-admin-access/',
  'Access codes are case-sensitive.</p>',
  'Access codes are case-sensitive. For more recovery options, see <a '
  'href="/howto/att-device-access-code-not-working/">what to do if your AT&T Device Access Code is '
  'rejected</a>.</p>')]

LINKS += [('/howto/access-huawei-fiber-router-settings/',
  '/ip/192-168-100-1/',
  'A standalone cable modem status page does not manage a separate Wi-Fi router.',
  'A standalone cable modem status page does not manage a separate Wi-Fi router. For a Huawei optical '
  'network terminal, see <a href="/howto/access-huawei-fiber-router-settings/">how to access '
  'provider-supported Huawei fiber settings</a>.'),
 ('/howto/access-huawei-fiber-router-settings/',
  '/howto/fiber-ont-bridge-mode-setup/',
  'Leave the optical connection alone.',
  'Leave the optical connection alone. Before changing modes, <a '
  'href="/howto/access-huawei-fiber-router-settings/">identify the Huawei ONT’s available local settings</a> '
  'if that is your equipment.')]

LINKS += [('/howto/bell-home-hub-speed-test/',
  '/ip/192-168-2-1/',
  'find the password under Modem Management on the front display.',
  'find the password under Modem Management on the front display. For connection performance, see <a '
  'href="/howto/bell-home-hub-speed-test/">the Bell Home Hub speed-test guide</a>.'),
 ('/howto/bell-home-hub-speed-test/',
  '/howto/wifi-slow-in-one-room/',
  'not necessarily a slow internet plan.',
  'not necessarily a slow internet plan. On supported Bell equipment, you can <a '
  'href="/howto/bell-home-hub-speed-test/">compare the built-in modem test with your device</a>.')]

LINKS += [('/howto/pldt-home-wifi-settings-missing/',
  '/routers/pldt/',
  'Make sure you are editing the wireless-network password, not the administrator-account password.',
  'Make sure you are editing the wireless-network password, not the administrator-account password. If the '
  'option is absent, check <a href="/howto/pldt-home-wifi-settings-missing/">why PLDT Wi-Fi settings can be '
  'missing after login</a>.'),
 ('/howto/pldt-home-wifi-settings-missing/',
  '/howto/change-wifi-password/',
  'where wireless settings are on 192.168.1.1 routers</a>.',
  'where wireless settings are on 192.168.1.1 routers</a>. On PLDT equipment, see <a '
  'href="/howto/pldt-home-wifi-settings-missing/">missing Wi-Fi controls after login</a>.')]

LINKS += [('/howto/change-router-lan-ip-address/',
  '/howto/two-routers-access-point-mode/',
  'It does not prove that an upstream ISP gateway or carrier network isn’t using NAT.',
  'It does not prove that an upstream ISP gateway or carrier network isn’t using NAT. If you intentionally '
  'need a separate routing subnet, follow the <a href="/howto/change-router-lan-ip-address/">LAN address '
  'change and rollback steps</a>.'),
 ('/howto/change-router-lan-ip-address/',
  '/howto/router-ip-address-keeps-changing/',
  'identified the correct device.',
  'identified the correct device. For a planned change, follow the <a '
  'href="/howto/change-router-lan-ip-address/">LAN IP address guide</a>.')]

LINKS += [('/howto/tp-link-deco-keeps-disconnecting/',
  '/howto/tp-link-deco-red-light/',
  'A unit that keeps restarting needs a power check first.',
  'A unit that keeps restarting needs a power check first.  For intermittent dropouts, <a '
  'href="/howto/tp-link-deco-keeps-disconnecting/">find which Deco is dropping the connection</a>.'),
 ('/howto/tp-link-deco-keeps-disconnecting/',
  '/howto/tp-link-deco-ethernet-backhaul/',
  'The Wi-Fi icon on your phone doesn’t tell you how that second link works.',
  'The Wi-Fi icon on your phone doesn’t tell you how that second link works.  If connections also drop, <a '
  'href="/howto/tp-link-deco-keeps-disconnecting/">check which Deco unit is failing</a>.'),
 ('/howto/tp-link-deco-keeps-disconnecting/',
  '/ip/192-168-68-1/',
  'if the app is unavailable.',
  'if the app is unavailable.  If the mesh keeps dropping, <a '
  'href="/howto/tp-link-deco-keeps-disconnecting/">isolate the affected Deco unit</a>.')]

LINKS += [('/howto/tp-link-deco-app-not-working/',
  '/howto/access-tp-link-deco-without-app/',
  'setup requires the Deco app, and available browser controls vary by\nmodel.',
  'setup requires the Deco app, and available browser controls vary by\n'
  'model.  If the phone app is the problem, <a href="/howto/tp-link-deco-app-not-working/">check Deco login '
  'and app discovery</a>.'),
 ('/howto/tp-link-deco-app-not-working/',
  '/howto/tp-link-deco-keeps-disconnecting/',
  'If your app doesn’t show the linked unit, record the test by room. You can still narrow down the problem, '
  'but hold off on blaming a particular Deco.',
  'If your app doesn’t show the linked unit, record the test by room. You can still narrow down the problem, '
  'but hold off on blaming a particular Deco.  See <a href="/howto/tp-link-deco-app-not-working/">Deco app '
  'login and discovery troubleshooting</a>.'),
 ('/howto/tp-link-deco-app-not-working/',
  '/ip/192-168-68-1/',
  'Use the account that manages the network. Reconnect devices when you save a changed password.',
  'Use the account that manages the network. Reconnect devices when you save a changed password.  If you '
  'can’t sign in, see <a href="/howto/tp-link-deco-app-not-working/">how to fix the Deco app</a>.')]

LINKS += [('/howto/tp-link-deco-slow-speed/',
  '/howto/wifi-slow-in-one-room/',
  'Leave the band settings unchanged while you compare.',
  'Leave the band settings unchanged while you compare.  For a Deco mesh, <a '
  'href="/howto/tp-link-deco-slow-speed/">compare wired and nearby Wi-Fi speeds first</a>.'),
 ('/howto/tp-link-deco-slow-speed/',
  '/howto/tp-link-deco-ethernet-backhaul/',
  'Use the same test server if you can.',
  'Use the same test server if you can.  For a full comparison, follow the <a '
  'href="/howto/tp-link-deco-slow-speed/">three-test Deco speed guide</a>.')]

LINKS += [('/howto/connect-2-4-ghz-smart-devices-tp-link-deco/',
  '/howto/smart-plug-wont-connect-2-4-ghz-wifi/',
  'If they share one name, try normal setup before changing the router.',
  'If they share one name, try normal setup before changing the router.  For Deco systems, see <a '
  'href="/howto/connect-2-4-ghz-smart-devices-tp-link-deco/">how to connect 2.4 GHz smart devices</a>.'),
 ('/howto/connect-2-4-ghz-smart-devices-tp-link-deco/',
  '/howto/see-who-is-connected-to-wifi/',
  'Start with a device you recognize.',
  'Start with a device you recognize.  If a Deco smart device never joins, <a '
  'href="/howto/connect-2-4-ghz-smart-devices-tp-link-deco/">check its 2.4 GHz setup</a>.')]

LINKS += [('/howto/tp-link-deco-keeps-restarting/',
  '/howto/router-keeps-restarting/',
  'Your own restart will reset the timer.',
  'Your own restart will reset the timer.  For TP-Link mesh systems, <a '
  'href="/howto/tp-link-deco-keeps-restarting/">check whether a Deco is actually restarting</a>.'),
 ('/howto/tp-link-deco-keeps-restarting/',
  '/howto/tp-link-deco-red-light/',
  'A unit that keeps restarting needs a power check first.',
  'A unit that keeps restarting needs a power check first.  See <a '
  'href="/howto/tp-link-deco-keeps-restarting/">Deco power and boot-loop troubleshooting</a>.')]

LINKS += [('/howto/tp-link-deco-access-point-mode/',
  '/howto/two-routers-access-point-mode/',
  'Check the mode setting before moving cables.',
  'Check the mode setting before moving cables.  For TP-Link mesh equipment, use the <a '
  'href="/howto/tp-link-deco-access-point-mode/">Deco access point mode guide</a>.'),
 ('/howto/tp-link-deco-access-point-mode/',
  '/ip/192-168-68-1/',
  'do not assume the remembered Deco address is still the current one.',
  'do not assume the remembered Deco address is still the current one.  See <a '
  'href="/howto/tp-link-deco-access-point-mode/">how to set Deco up in Access Point mode</a>.')]

LINKS += [('/howto/one-device-wont-connect-deco-wifi/',
  '/howto/wifi-connected-no-internet-windows/',
  'Leave the router’s reset button alone, and save Windows Network reset for last.',
  'Leave the router’s reset button alone, and save Windows Network reset for last.  If only one client fails '
  'on a Deco system, check <a href="/howto/one-device-wont-connect-deco-wifi/">Deco device-specific Wi-Fi '
  'settings</a>.'),
 ('/howto/one-device-wont-connect-deco-wifi/',
  '/howto/wifi-connected-no-internet-android-iphone/',
  'Use the results below to decide whether to work on the phone, the Wi-Fi, or the internet connection.',
  'Use the results below to decide whether to work on the phone, the Wi-Fi, or the internet connection.  '
  'Deco owners can also <a href="/howto/one-device-wont-connect-deco-wifi/">compare the working and failing '
  'devices</a>.')]

LINKS += [('/howto/tp-link-deco-wifi-7-mlo-not-working/',
  '/howto/wifi-7-6ghz-setup-guide/',
  'The band has to be available for that device and region.',
  'The band has to be available for that device and region.  For Wi-Fi 7 Deco models, <a '
  'href="/howto/tp-link-deco-wifi-7-mlo-not-working/">check MLO compatibility separately</a>.'),
 ('/howto/tp-link-deco-wifi-7-mlo-not-working/',
  '/howto/one-device-wont-connect-deco-wifi/',
  'If the password is correct, check the security modes listed in the device manual.',
  'If the password is correct, check the security modes listed in the device manual.  For devices using '
  'Wi-Fi 7 MLO, <a href="/howto/tp-link-deco-wifi-7-mlo-not-working/">compare the regular and MLO '
  'networks</a>.')]

LINKS += [('/howto/router-login-connection-not-private/',
  '/howto/access-my-router-settings-page/',
  'Recheck the network, the exact address and the model documentation.',
  'Recheck the network, the exact address and the model documentation. Read the <a '
  'href="/howto/router-login-connection-not-private/">router login privacy warning and certificate '
  'checks</a> before entering credentials.'),
 ('/howto/router-login-connection-not-private/',
  '/howto/why-is-192-168-1-1-not-working/',
  'stop and check the address, network and manufacturer’s instructions before entering credentials.',
  'stop and check the address, network and manufacturer’s instructions before entering credentials. Use the '
  '<a href="/howto/router-login-connection-not-private/">browser privacy warning guide</a> to distinguish '
  'this from a local HTTP label.')]

LINKS += [('/howto/separate-2-4-ghz-and-5-ghz-wifi/',
  '/howto/smart-plug-wont-connect-2-4-ghz-wifi/',
  'If they share one name, try normal setup before changing the router.',
  'If they share one name, try normal setup before changing the router. If separate names are necessary, use '
  'the <a href="/howto/separate-2-4-ghz-and-5-ghz-wifi/">Wi-Fi band-splitting steps</a>.'),
 ('/howto/separate-2-4-ghz-and-5-ghz-wifi/',
  '/howto/wireless-settings-192-168-1-1/',
  'leave the radio, channel and security mode alone.',
  'leave the radio, channel and security mode alone. If the goal is separate names, follow the dedicated <a '
  'href="/howto/separate-2-4-ghz-and-5-ghz-wifi/">2.4 GHz and 5 GHz Wi-Fi guide</a>.')]

LINKS += [('/howto/reserve-ip-address-on-router/',
  '/howto/router-ip-address-keeps-changing/',
  'lease. Reserving an address there will not give you a fixed public\nIP.',
  'lease. Reserving an address there will not give you a fixed public\n'
  'IP. Follow the <a href="/howto/reserve-ip-address-on-router/">device IP reservation and '
  'lease-verification steps</a>.'),
 ('/howto/reserve-ip-address-on-router/',
  '/howto/hp-printer-offline-after-router-change/',
  'remove the old printer entry</a>.',
  'remove the old printer entry</a>. Once printing works, consider <a '
  'href="/howto/reserve-ip-address-on-router/">reserving the printer’s current IP</a> on the router.')]

LINKS += [('/howto/unknown-devices-on-router/',
  '/howto/see-who-is-connected-to-wifi/',
  'A matching current IP and Wi-Fi address give you a much better identification than the word “Unknown.”',
  'A matching current IP and Wi-Fi address give you a much better identification than the word “Unknown.” '
  'For unfamiliar entries and older device records, see <a href="/howto/unknown-devices-on-router/">why a '
  'router shows unknown connected devices</a>.'),
 ('/howto/unknown-devices-on-router/',
  '/howto/change-wifi-password/',
  'rather than handing out the main password.',
  'rather than handing out the main password. If a new name prompted the change, <a '
  'href="/howto/unknown-devices-on-router/">identify the unfamiliar device</a> first.')]

LINKS += [('/howto/block-device-from-wifi/',
  '/howto/see-who-is-connected-to-wifi/',
  'Afterward, check the active list again before drawing conclusions from old saved entries.',
  'Afterward, check the active list again before drawing conclusions from old saved entries. To pause a '
  'known device or deny its network access, see <a href="/howto/block-device-from-wifi/">how to block a '
  'device</a>.'),
 ('/howto/block-device-from-wifi/',
  '/howto/unknown-devices-on-router/',
  'Check shared passwords and temporarily pause that entry if safe to do so.',
  'Check shared passwords and temporarily pause that entry if safe to do so. See <a '
  'href="/howto/block-device-from-wifi/">how to choose a device control</a>.')]

LINKS += [('/howto/fix-ip-address-conflict/',
  '/howto/reserve-ip-address-on-router/',
  'Make sure the router can reserve that address without a conflict before switching the printer to DHCP.',
  'Make sure the router can reserve that address without a conflict before switching the printer to DHCP. If '
  'two devices already claim the same number, <a href="/howto/fix-ip-address-conflict/">resolve the IP '
  'address conflict first</a>.'),
 ('/howto/fix-ip-address-conflict/',
  '/howto/router-ip-address-keeps-changing/',
  'rely on just to test this theory.',
  'rely on just to test this theory. If two devices report the same address simultaneously, use the <a '
  'href="/howto/fix-ip-address-conflict/">IP conflict troubleshooting guide</a> instead.')]

LINKS += [('/howto/router-wan-ip-0-0-0-0/',
  '/howto/which-port-plug-router-att-gateway/',
  'it doesn’t prove that your router has an address or that internet service is up.',
  'it doesn’t prove that your router has an address or that internet service is up. If the personal router’s '
  'WAN IPv4 remains zero, <a href="/howto/router-wan-ip-0-0-0-0/">diagnose a missing WAN address</a> before '
  'changing modes.'),
 ('/howto/router-wan-ip-0-0-0-0/',
  '/howto/fiber-ont-bridge-mode-setup/',
  'Avoid a factory reset just to undo a single change.',
  'Avoid a factory reset just to undo a single change. If the new router never obtains an IPv4 address, '
  'follow the <a href="/howto/router-wan-ip-0-0-0-0/">missing WAN IP checks</a> before changing more '
  'settings.')]

LINKS += [('/howto/check-router-system-logs/',
  '/howto/router-keeps-restarting/',
  'Save the uptime reading and any log entries around the outage.',
  'Save the uptime reading and any log entries around the outage. For clock and log checks, <a '
  'href="/howto/check-router-system-logs/">save and read the system log</a>.'),
 ('/howto/check-router-system-logs/',
  '/howto/access-tp-link-deco-without-app/',
  'which room lost Wi-Fi.',
  'which room lost Wi-Fi. Use <a href="/howto/check-router-system-logs/">the router event-sequence '
  'checks</a> for interpreting the log.')]

LINKS += [('/howto/wifi-name-showing-twice/',
  '/howto/separate-2-4-ghz-and-5-ghz-wifi/',
  'Confirm both radios are enabled and neither SSID is hidden.',
  'Confirm both radios are enabled and neither SSID is hidden. If the same Wi-Fi name appears twice, <a '
  'href="/howto/wifi-name-showing-twice/">compare each network before changing it</a>.'),
 ('/howto/wifi-name-showing-twice/',
  '/howto/install-wifi-extender/',
  '<p>Use a separate name during setup if you want to tell the two connections apart. A shared name is '
  'convenient later, but doesn’t guarantee roaming.',
  '<p>Use a separate name during setup if you want to tell the two connections apart. A shared name is '
  'convenient later, but doesn’t guarantee roaming. If two names look alike, <a '
  'href="/howto/wifi-name-showing-twice/">identify the actual Wi-Fi network</a> first.')]

LINKS += [('/howto/check-if-isp-uses-cgnat/',
  '/howto/port-forwarding-gaming-servers/',
  'Don’t try to clear the problem by opening more ports or disabling the firewall.',
  'Don’t try to clear the problem by opening more ports or disabling the firewall. Use the <a '
  'href="/howto/check-if-isp-uses-cgnat/">WAN and public IPv4 comparison</a> to check whether upstream '
  'translation is likely.'),
 ('/howto/check-if-isp-uses-cgnat/',
  '/howto/fiber-ont-bridge-mode-setup/',
  'Neither setting promises a public IP, and the ISP’s equipment and service rules still apply.',
  'Neither setting promises a public IP, and the ISP’s equipment and service rules still apply. For a shared '
  'or private WAN address, <a href="/howto/check-if-isp-uses-cgnat/">check for provider CGNAT</a> before '
  'changing modes.')]

LINKS += [('/howto/fix-double-nat/',
  '/howto/port-forwarding-gaming-servers/',
  'Check which box performs routing before adding a second rule.',
  'Check which box performs routing before adding a second rule. See <a href="/howto/fix-double-nat/">how to '
  'remove local double NAT</a> while preserving needed router features.'),
 ('/howto/fix-double-nat/',
  '/howto/check-if-isp-uses-cgnat/',
  'Removing the extra NAT layer at home does not remove the provider’s layer.',
  'Removing the extra NAT layer at home does not remove the provider’s layer. If both of your own routing '
  'boxes perform NAT, <a href="/howto/fix-double-nat/">choose which router should keep routing</a>.')]
