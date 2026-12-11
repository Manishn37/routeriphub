"""Reader-facing NETGEAR guide content, kept distinct by search intent."""
from html import escape

UPDATED = "2026-12-11"
IP_TITLE = "192.168.1.250 Not Working? Find Your NETGEAR Extender’s IP"
PORTAL_TITLE = "mywifiext.net Not Working? Open NETGEAR Extender Setup"
IP_DESC = "Find your NETGEAR extender’s current IP after setup, identify it in your router’s device list, and check when 192.168.1.250 applies before resetting."
PORTAL_DESC = "Open the NETGEAR extender setup portal on the correct Wi-Fi network. Fix mywifiext.net errors and find the right login or recovery option for your model."
IP_URL = "/ip/192-168-1-250/"
PORTAL_URL = "/extenders/mywifiext-net/"
LOGIN_KB = "https://kb.netgear.com/000060588/"
MESH_KB = "https://kb.netgear.com/000044735/Log-in-to-a-WiFi-Mesh-Extender-or-Nighthawk-Mesh-Extender"
MANUAL = "https://www.downloads.netgear.com/files/GDC/EXS27/EXS27_UM.pdf"

IP_BODY = f"""
<p>If <code>192.168.1.250</code> stopped opening after you set up a NETGEAR extender, look up its <strong>current address in your router’s connected-device list</strong>. Your extender can be working normally even though that address no longer opens its settings. On an extender you haven’t set up yet, use the address listed in the manual for the exact model.</p>
<h2>Find the extender’s current IP without resetting it</h2>
<ol>
<li><strong>Join your regular home network.</strong> Avoid the guest network, which may prevent your phone or computer from reaching other devices. Leave the extender powered on.</li>
<li><strong>Open your main router’s settings.</strong> If you don’t know its address, follow the <a href="/find-router-ip/">default gateway guide</a>. This first address opens the router, not the extender.</li>
<li><strong>Check Connected Devices, Attached Devices, or DHCP Clients.</strong> Look for the extender’s model or device name. If several names look alike, check the MAC address shown in your extender’s settings or on its label. Some models show more than one interface address, so a name or exact match is more useful than guessing from a partial address.</li>
<li><strong>Open the assigned address in your browser.</strong> Type the local IP from the device list directly into the browser’s address bar, using the scheme recommended by your extender’s manual. For example, if the router lists the extender at <code>192.168.1.42</code>, use that address, not <code>192.168.1.250</code>. Confirm the screen identifies your extender before entering its admin credentials.</li>
</ol>
<h2>When should you try 192.168.1.250?</h2>
<p>Only use it when your model documentation or network device list points to it. For example, the <a href="{MANUAL}">EXS18, EXS25, and EXS27 manual</a> describes a dynamically assigned IP by default and uses <code>192.168.1.250</code> as an example address. Don’t treat it as a universal factory IP or change your router’s address to match it. If your extender is new and you just want to pair it, use the <a href="{PORTAL_URL}">mywifiext.net setup guide</a>.</p>
<h2>What if the extender doesn’t appear in the device list?</h2>
<p>Check whether the extender is paired and has a working link to the router. If the link indicator shows a weak or missing connection, temporarily move the extender closer and refresh the router’s device list after it reconnects. If it isn’t paired, join its setup Wi-Fi as described in the manual and start there. A timeout alone doesn’t mean its password is wrong.</p>
<h2>Recover access before a factory reset</h2>
<p>If the settings page opens but sign-in fails, use the extender admin credentials you created during setup. The username may be an email address. Do not use the Wi-Fi password unless you deliberately made them the same. On models covered by <a href="{LOGIN_KB}">NETGEAR's extender login instructions</a>, select <strong>Username &amp; Password Help</strong> on the local sign-in screen and follow the prompts. Some models ask for the security answers you set during setup. If the link is missing or recovery fails, check the reset steps for your exact model. A factory reset erases pairing and settings, so use it only as a last resort.</p>
"""
IP_FAQ = (
    ("Is 192.168.1.250 my router’s default gateway?", "Not necessarily. Check your device’s gateway setting for the router address and the router’s connected-device list for the extender."),
    ("Why did the address stop working after setup?", "The router may have assigned the extender another address. Check the current device list rather than relying on a bookmark."),
    ("Can another device use 192.168.1.250?", "Yes. It is a private address, not a permanent identifier for NETGEAR devices. Confirm which device owns it before signing in."),
    ("Do I need to change my computer to a static IP?", "Usually not. Start with the router-assigned address. Use a temporary static IP only if your model’s documented recovery instructions call for it."),
    ("What if I forgot my extender admin login?", "If your model shows Username & Password Help on the local sign-in page, try that first. Your username may be the email address used during setup. Check your model manual if the link is missing. Reset only if recovery is unavailable or fails."),
    ("Can I keep the extender address from changing?", "If your router supports DHCP reservations, you can reserve the extender’s verified device address there. Make sure the reservation is for the extender, not another device."),
)

PORTAL_BODY = f"""
<p><strong>mywifiext.net opens NETGEAR extender setup only when your browser can reach the extender.</strong> It isn’t a general sign-in page you can open from outside your home network. If this is a first-time setup, start with the extender’s setup Wi-Fi and follow the address in the manual for your exact model.</p>
<h2>Open the setup page on the right network</h2>
<ol>
<li><strong>Power on the extender near the router.</strong> Wait until the model’s power indicator signals that it’s ready. On a first setup, your phone or computer may see a network named <code>NETGEAR_EXT</code>; confirm the setup network in your manual.</li>
<li><strong>Join the extender’s setup network.</strong> If the phone says the network has no internet, stay connected for setup. If it keeps switching to mobile data or another Wi-Fi network, temporarily turn off that automatic fallback.</li>
<li><strong>Type the local setup address in the browser bar.</strong> Follow the model’s documented address and scheme. Depending on the model and device, that can be <code>www.mywifiext.net</code> or <code>mywifiext.local</code>. If you see search results, use the address bar instead of the search box. If you see an unrelated login page, don’t enter credentials there.</li>
</ol>
<h2>If the extender is already paired</h2>
<p>Don’t look for <code>NETGEAR_EXT</code> if you previously changed the network name or enabled One WiFi Name. NETGEAR’s <a href="{MESH_KB}">mesh extender instructions</a> distinguish platforms and configurations: on supported models with One WiFi Name, Android users are directed to the extender’s assigned IP. If the hostname is unreliable, use the <a href="{IP_URL}">extender IP lookup guide</a> to find the address your router assigned.</p>
<h2>If the page opens but sign-in fails</h2>
<p>Use the extender admin credentials you created during setup; on some models the username is an email address. The router's Wi-Fi password is used for pairing, not for the extender admin sign-in. Do not assume <code>admin</code> and <code>password</code> work on your model. If the sign-in page offers <strong>Username &amp; Password Help</strong>, follow <a href="{LOGIN_KB}">NETGEAR's recovery instructions</a>. Check the manual for your exact model if the option is missing. Try recovery before a factory reset, which erases the setup.</p>
<h2>If mywifiext.net shows “not connected”</h2>
<p>Confirm the device is joined to the setup network, not a guest network or mobile hotspot. Temporarily disconnect a VPN if it blocks local traffic, then retry the model’s setup address. If the extender is paired and both devices are already on your home network, use the router-assigned address instead of repeatedly trying a hostname.</p>
"""
PORTAL_FAQ = (
    ("Is mywifiext.net an internet login portal?", "No. The setup address is meant for local extender access; you need a path to the extender from your device."),
    ("Does every NETGEAR extender use the same setup hostname?", "No. Check the guide for the exact model and device you are using. Some instructions use mywifiext.local instead."),
    ("Why does my phone say the extender Wi-Fi has no internet?", "An unpaired extender can broadcast its setup Wi-Fi before it has an upstream connection. Stay connected long enough to finish setup."),
    ("Should I sign in with my home Wi-Fi password?", "Not at the extender admin sign-in unless you deliberately set them to match. The setup wizard may ask separately for your router’s Wi-Fi password when pairing."),
    ("What if I forgot my extender admin login?", "If your model shows Username & Password Help on the local sign-in page, try that first. Your username may be the email address used during setup. Check your model manual if the link is missing. Reset only if recovery is unavailable or fails."),
    ("Do I need a factory reset if the hostname fails?", "Not usually. Check the network first, try the documented local hostname, or look up the extender’s assigned IP if it is already paired."),
)

def render_faqs(faqs):
    questions = "".join(f"<h3>{escape(q)}</h3><p>{escape(a)}</p>" for q, a in faqs)
    schema = {"@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
        for q, a in faqs
    ]}
    return "<h2>Frequently asked questions</h2>" + questions, schema
