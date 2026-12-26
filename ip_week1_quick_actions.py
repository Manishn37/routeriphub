"""Scoped, idempotent December 25 IP-guide usability and accuracy update."""
from html import escape
from pathlib import Path
import re

DATE = "2026-12-25"
DISPLAY_DATE = "December 25, 2026"

# These are the ten leading IP landing pages in the 3-month Bing report.
# A link is only presented for documented local HTTP (never a probe or redirect).
CONFIG = {
    "192-168-1-1": ("Open IP", "Use this only on your own network when 192.168.1.1 is your confirmed router address and your model supports HTTP. Follow its documented HTTPS or app setup instead if required.", '<a href="#check-gateway-ip">Check your gateway</a>'),
    "192-168-100-1": ("Open IP: modem status", "Use this on your own network only when your modem or ONT manual documents this HTTP address. A standalone cable modem status page does not manage a separate Wi-Fi router.", '<a href="#modem-or-router">Identify the modem or router</a>'),
    "192-168-1-254": ("Open IP: gateway", "Confirm the address on your own network and the model’s documented protocol before signing in. On AT&amp;T or BT equipment, use the appropriate access code or admin password.", '<a href="/find-router-ip/">Find your current gateway</a>'),
    "10-0-0-1": ("Open IP: Admin Tool", "For an Xfinity gateway, confirm 10.0.0.1 is its current local address and that the Admin Tool is enabled. Use the documented app setup if necessary.", '<a href="/howto/lpb-piso-wifi-10-0-0-1/">Looking for LPB Piso WiFi instead?</a>'),
    "192-168-0-1": ("Open IP", "Use this only on your own network when 192.168.0.1 is your confirmed router address and your model supports HTTP. Do not enter a password on an unfamiliar page.", '<a href="#confirm-gateway-ip">Check your gateway first</a>'),
    "192-168-2-1": ("Open IP: router or gateway", "Try 192.168.2.1 only if your own Belkin router or Bell gateway documents this management address and HTTP access. Check your model’s sign-in instructions.", '<a href="/find-router-ip/">Find your current gateway</a>'),
    "192-168-1-250": ("Open IP: extender setup", "Use this only if your own NETGEAR extender’s manual documents 192.168.1.250 for setup. After setup, the extender may have a different assigned address.", '<a href="/extenders/mywifiext-net/">NETGEAR extender setup</a> or use the current-IP steps below.'),
    "192-168-1-2": ("Open IP: assigned device", "This address is not a universal gateway. Open it only if you have confirmed that it belongs to your own secondary router, access point or other management device and HTTP access is documented.", '<a href="/find-router-ip/">Find your main gateway</a>'),
    "192-168-50-1": ("Open IP: ASUS router", "Use 192.168.50.1 on your own network when it is the router’s confirmed management address and its model supports HTTP. Some ASUS firmware uses documented HTTPS, a hostname or an app instead.", '<a href="/find-router-ip/">Find your current gateway</a> · <a href="/howto/asus-router-app-not-working/">ASUS Router app not working?</a>'),
    "192-168-8-1": ("Open IP: compatible router", "Use this only on your own supported GL.iNet or Huawei device when the documented management address is 192.168.8.1 over HTTP. Setup and passwords vary by model.", '<a href="/find-router-ip/">Find your current gateway</a> · <a href="/howto/gl-inet-beryl-ax-192-168-8-1-hotel-wifi/">Beryl AX hotel Wi-Fi troubleshooting</a>'),
}


def panel(slug):
    ip = slug.replace("-", ".")
    label, note, links = CONFIG[slug]
    # Reuse app.js delegated clipboard handler. Explicit user-driven link to
    # local device; no prefetch, fetch, auto-navigation, or insecure fallback.
    return f'''<div data-ip-quick-actions="{ip}" role="group" aria-label="Local IP actions" style="margin:1rem 0; padding:0.85rem; border:1px solid var(--border-color); border-radius:8px; background:var(--bg-card);">
          <p style="margin:0 0 0.65rem; line-height:1.55;">{note}</p>
          <div style="display:flex;flex-wrap:wrap;gap:0.5rem;align-items:center;">
            <a href="http://{ip}/" class="btn-primary" rel="nofollow noopener noreferrer" target="_blank" aria-label="{escape(label)} {ip} (opens a new tab)" style="max-width:100%;min-height:44px;white-space:normal;text-align:center;">{escape(label)}</a>
            <button type="button" class="btn-secondary copy-btn" data-copy="{ip}" aria-label="Copy IP {ip}" style="border:1px solid var(--border-color);padding:0.6rem 1rem;color:var(--text-primary);border-radius:var(--radius-md);min-height:44px;max-width:100%;font:inherit;font-weight:600;justify-content:center;">Copy IP</button>
          </div>
          <p style="margin:0.65rem 0 0; font-size:0.9rem; line-height:1.5;">{links}</p>
        </div>'''


def require_sub(text, pattern, replacement, flags=0):
    found = re.search(pattern, text, flags=flags)
    if not found:
        raise ValueError(f"Expected IP guide anchor not found: {pattern}")
    return text[:found.start()] + (replacement(found) if callable(replacement) else replacement) + text[found.end():]


def replace_once(text, old, new):
    if old not in text:
        raise ValueError("IP editorial claim not found: " + old[:80])
    return text.replace(old, new, 1)


def insert_panel(text, slug):
    if "data-ip-quick-actions=" in text:
        return text
    block = panel(slug)
    if slug in ("192-168-2-1", "192-168-8-1"):
        return require_sub(text, r'<div class="action-btn-group">\s*<button class="btn btn-secondary copy-btn" data-copy="' + re.escape(slug.replace("-", ".")) + r'">[^<]+</button>\s*<a href="/find-router-ip/"[^>]*>[^<]+</a>\s*</div>', block)
    if slug == "192-168-1-1":
        return require_sub(text, r'(<h2 id="quick-login-check">.*?</h2>\s*<p>.*?</p>)', lambda m: m[0]+"\n"+block, re.S)
    if slug == "192-168-1-250":
        return require_sub(text, r'(<h2[^>]*>Find the extender\s+in your router’s device list</h2>)', lambda m: block+"\n"+m[0])
    if slug == "192-168-50-1":
        return require_sub(text, r'(<section id="quick-answer"[^>]*>.*?)(</section>)', lambda m: m[1]+block+"\n        "+m[2], re.S)
    return require_sub(text, r'(<aside aria-label="Quick Summary"[^>]*>.*?)(</aside>)', lambda m: m[1]+block+"\n        "+m[2], re.S)


def accurate_claims(text, slug):
    # Remove an unsupported review attribution at both visible and structured
    # levels without changing author/publisher or unrelated FAQ schema.
    text = re.sub(r'\n      "reviewedBy": \{\n        "@type": "Organization",\n        "name": "RouterIPHub Technical Lab",.*?\n      \},', "", text, count=1, flags=re.S)
    text = text.replace('<span class="byline-role">Written &amp; Tested by</span>', '<span class="byline-role">Site Owner</span>')
    text = text.replace('&bull; Hardware Verified December 2026', '&bull; Reference guide')
    text = re.sub(r'<span class="byline-role">Reviewed by</span>\s*<a href="/about/" class="byline-name">RouterIPHub Technical Lab</a>\s*<span class="byline-status">(?:&#10003; Hardware Verified|Reference guide)</span>',
                 '<span class="byline-role">Guide type</span>\n          <span class="byline-status">Documentation reference</span>', text, count=1)
    text = re.sub(r'Verified and maintained by <strong>Vikas Behl</strong> and the RouterIPHub Technical Testing Lab\. Tested .*?under (?:controlled )?lab conditions\.',
                  'Maintained by <strong>Vikas Behl</strong>. This reference uses documented device-management guidance; no hands-on hardware test results are claimed.', text)
    if slug == "192-168-0-1":
        text = require_sub(text, r"Don't guess blindly\. Plenty of people hammer .*?Check what IP your device actually sees:", """Check your actual gateway before trying a default. An overlapping WAN and LAN address range can cause a conflict when a router is connected behind another router or modem. Some models or firmware may change the LAN address; others require you to change it manually. The replacement address is not guaranteed to be <a href="/ip/192-168-1-1/"><code>192.168.1.1</code></a>. Check what IP your device actually sees:""", re.S) if "Don't guess blindly. Plenty of people hammer" in text else text
        text = require_sub(text,r'<code>192\.168\.0\.1</code> is the first usable host IP inside the .*?&rdquo;', '<code>192.168.0.1</code> is a private IPv4 address within the <code>192.168.0.0/16</code> range reserved by RFC 1918. It is commonly used in a <code>/24</code> subnet, but the actual subnet mask depends on your settings. These addresses can be reused on separate private networks. A local dashboard may still open without internet access if your device can reach the router.',re.S) if "is the first usable host IP inside the" in text else text
        text = text.replace("No. They sit on separate /24 local subnets (192.168.0.x vs. 192.168.1.x), and a router listens on only one of them unless a WAN-LAN IP conflict forces a TP-Link unit to shift subnets automatically.", "No. They are distinct private addresses. They fall in different subnets with a /24 mask, but check your actual subnet mask and the router's configured management address.")
        text = text.replace("No. They sit on separate <code>/24</code> local subnets (<code>192.168.0.x</code> vs. <code>192.168.1.x</code>), and a router listens on only one of them unless a WAN-LAN IP conflict forces a TP-Link unit to shift subnets automatically.", "No. They are distinct private addresses. They fall in different subnets with a <code>/24</code> mask, but check your actual subnet mask and the router's configured management address.")
    if slug == "192-168-1-254":
        text = text.replace("What 192.168.1.254 Actually Is (and Why ISPs Pick <code>.254</code>)", "What 192.168.1.254 Actually Is")
        # Some live sidebar labels preserve the original heading wording; leave
        # IDs intact and correct the same heading text everywhere it occurs.
        text = text.replace("What 192.168.1.254 Actually Is (and Why ISPs Pick .254)", "What 192.168.1.254 Actually Is")
        text = require_sub(text,r'<code>192\.168\.1\.254</code> is the highest usable host IP inside the .*?&rdquo;', '<code>192.168.1.254</code> is a private IPv4 address in the <code>192.168.0.0/16</code> range reserved by RFC 1918. With the common <code>/24</code> mask it is the highest usable host address in that particular subnet, but the actual network mask and management IP depend on configuration. Several ISP gateways document it as their default. A local management page may still open without an internet connection if the gateway and local connection are working.',re.S) if "is the highest usable host IP inside the" in text else text
        text = text.replace("No. Both live inside the 192.168.1.0/24 subnet, yet ISP gateways intentionally take .254 at the top of the range so they won't collide with consumer routers sitting at .1.", "No. They are distinct private addresses. With a /24 mask they are on the same subnet, but the actual network and management address depend on the gateway's configuration.")
        text = text.replace("No. Both live inside the <code>192.168.1.0/24</code> subnet, yet ISP gateways intentionally take <code>.254</code> at the top of the range so they won't collide with consumer routers sitting at <code>.1</code>.", "No. They are distinct private addresses. With a <code>/24</code> mask they are on the same subnet, but the actual network and management address depend on the gateway's configuration.")
    if slug == "192-168-1-2":
        text = text.replace("(a completely separate subnet)", "(a different address; check the actual subnet mask)")
    return text


def apply_page(text, slug):
    text = accurate_claims(insert_panel(text, slug), slug)
    if slug == "192-168-1-250":
        from netgear_extender_guides import IP_UPDATED
        date = IP_UPDATED
    else:
        date = DATE
    # Fixed editorial date: future rebuilds must not pretend to update this content.
    text = re.sub(r'("dateModified": ")[^"]+(")', rf'\g<1>{date}\g<2>', text, count=1)
    text = re.sub(r'(<time datetime=")[^"]+(" class="byline-date">)[^<]+(</time>)', rf'\g<1>{DATE}\g<2>{DISPLAY_DATE}\g<3>', text, count=1)
    if slug == "192-168-1-250":
        text = re.sub(r'(· Updated <time datetime=")[^"]+(">)[^<]+(</time>)', rf'\g<1>{date}\g<2>{date}\g<3>', text, count=1)
    return text


def apply_releases(public):
    public = Path(public)
    for slug in CONFIG:
        page = public / "ip" / slug / "index.html"
        source = page.read_text(encoding="utf-8")
        result = apply_page(source, slug)
        if result != source:
            page.write_text(result, encoding="utf-8")
