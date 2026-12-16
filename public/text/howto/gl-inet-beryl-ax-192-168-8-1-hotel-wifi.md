# GL.iNet Beryl AX: 192.168.8.1 Won’t Open on Hotel Wi‑Fi

Canonical HTML: https://routeriphub.com/howto/gl-inet-beryl-ax-192-168-8-1-hotel-wifi/

Wi-Fi & Mesh 4 min read • [All Setup Guides](https://routeriphub.com/howto/)


[Image: A compact blue travel router on a hotel desk.]

The Beryl’s local admin page and the hotel's Wi-Fi sign-in are two different pages. Generated photo example.

**Quick answer:** Connect your phone or laptop to the Beryl AX’s own Wi-Fi and open [192.168.8.1](https://routeriphub.com/ip/192-168-8-1/) in the browser’s address bar. The admin page works without internet. If it still won’t open, check the gateway address for the Beryl connection. Once the admin page loads, tackle the hotel login separately.

| What you see | What to check next |
| --- | --- |
| Your phone shows the hotel’s network name | Switch to the Beryl’s main Wi-Fi. |
| You’re on the Beryl’s Wi-Fi, but the page won’t load | Check the gateway for that connection, then try the Beryl’s LAN port if needed. |
| The admin page opens, but websites don’t | Check **Internet → Repeater** and complete the hotel’s sign-in. |
| The Beryl reports a LAN/WAN subnet conflict | Resolve the overlap before retrying the hotel login. |

## 1. Get into the Beryl AX without hotel internet

Start with the Wi-Fi name. A phone can switch back to the hotel's network when the Beryl loses internet, so confirm the name in Settings before you retry.

1. Join the main Wi-Fi of your **Beryl AX (GL-MT3000)**. Use the name and password you set, or the label on your router if you never changed them.
2. On iPhone, go to **Settings → Wi-Fi**, tap **ⓘ** beside the Beryl network, and look for **Router**. On Windows, check the **IPv4 Default Gateway** for the active adapter. In the Beryl’s normal router mode, that’s the address to try if you’ve changed the default. [Find your router IP](https://routeriphub.com/find-router-ip/).
3. Still stuck? Connect your laptop to the Beryl’s **LAN** port and temporarily turn off Wi-Fi on the laptop. Check its Ethernet gateway again, then open that address.

[Image: An Ethernet cable connects a compact blue travel router to a laptop.]

For a direct check, use the port labeled LAN on your own router. Generated photo example.

The GL.iNet sign-in screen is your checkpoint. Use the Beryl admin password you created. If you see an unexpected sign-in page or security warning, stop and verify the network and address before entering anything.

## 2. The admin page works: now connect to hotel Wi-Fi

If the hotel permits travel routers, open **Internet → Repeater → Connect** and select the network name the hotel gave you. Keep your phone or laptop on the Beryl’s Wi-Fi while completing the hotel’s sign-in page. When you’re done, open a normal website on that same connection to confirm internet access.

If Repeater shows it’s connected but websites still won’t load, check whether the hotel expects you to accept terms or enter an access code. Ask the front desk how to authorize the router if the page never appears. [GL.iNet’s hotel hotspot guide](https://docs.gl-inet.com/router/en/4/faq/connect_to_a_hotspot_with_captive_portal/).

## 3. If it only fails after the Beryl joins the hotel network

Try the direct LAN connection first. If it gets you back into the admin panel, disconnect the hotel network under **Repeater**, then reload the same verified local address while the Beryl is offline to see whether the panel stays reachable without the hotel connection. Still locked out over LAN? Leave your settings intact and check with GL.iNet support.

If the Beryl shows a **LAN/WAN subnet conflict**, the two networks are using overlapping address ranges. Use the router’s **Change LAN Subnet** prompt on your own Beryl and choose a range that doesn’t overlap the hotel network. After applying, reconnect and check that the **Router** or **Default Gateway** field shows the new address. Your old bookmark won’t follow the change. [GL.iNet’s subnet conflict instructions](https://docs.gl-inet.com/router/en/4/faq/how_to_resolve_a_subnet_conflict/).

## FAQs

### Which password do I use at 192.168.8.1?

Use the administrator password you created for your Beryl AX. The Wi-Fi password gets your device onto the Beryl’s network. The hotel code or room details belong only on the hotel’s verified sign-in page. During first-time setup, the Beryl asks you to create an admin password.

### Should I reset the Beryl if the hotel sign-in won’t appear?

Keep your settings for now. If you can open the Beryl’s admin page, check Repeater status and ask the hotel what its network requires. A reset erases saved settings and won’t fix an expired code or a hotel restriction on travel routers.

VB

Site Owner [Vikas Behl](https://routeriphub.com/authors/vikas-behl/) 12+ Yrs Exp

Senior Technical Support & Network Engineer

Sources GL.iNet hotspot and subnet conflict documentation

Updated Dec 16, 2026

### Default Gateway Directories & Subnets

Access login sheets and diagnostic consoles for major RFC 1918 private gateway subnets:

[192.168.1.1 Gateway Hub →](https://routeriphub.com/ip/192-168-1-1/)[192.168.0.1 Gateway Hub →](https://routeriphub.com/ip/192-168-0-1/)[10.0.0.1 Gateway Hub →](https://routeriphub.com/ip/10-0-0-1/)[192.168.1.254 Gateway Hub →](https://routeriphub.com/ip/192-168-1-254/)[All Gateway IPs Directory →](https://routeriphub.com/ip/)

### Router Manufacturer Portals

Browse factory default credentials, setup guides, and model databases by brand:

[Netgear Routers →](https://routeriphub.com/brands/netgear/)[TP-Link Routers →](https://routeriphub.com/brands/tp-link/)[ASUS Routers →](https://routeriphub.com/brands/asus/)[Linksys Routers →](https://routeriphub.com/brands/linksys/)[Cisco Routers →](https://routeriphub.com/brands/cisco/)[D-Link Routers →](https://routeriphub.com/brands/d-link/)[All Brand Hubs →](https://routeriphub.com/brands/)

### Free Networking Diagnostics & Tools

[Auto-Detect Gateway →](https://routeriphub.com/tools/detect-gateway/)[Subnet Calculator →](https://routeriphub.com/tools/subnet-calculator/)[Wi-Fi QR Code Generator →](https://routeriphub.com/tools/wifi-qr-code/)[Find Router IP →](https://routeriphub.com/find-router-ip/)

### Table of Contents

- [1. Get into the Beryl AX without h&hellip;](https://routeriphub.com/howto/gl-inet-beryl-ax-192-168-8-1-hotel-wifi/#1-get-into-the-beryl-ax-without-hotel-internet)
- [2. The admin page works: now conne&hellip;](https://routeriphub.com/howto/gl-inet-beryl-ax-192-168-8-1-hotel-wifi/#2-the-admin-page-works-now-connect-to-hotel-wi-fi)
- [3. If it only fails after the Bery&hellip;](https://routeriphub.com/howto/gl-inet-beryl-ax-192-168-8-1-hotel-wifi/#3-if-it-only-fails-after-the-beryl-joins-the-hotel-network)
- [Frequently Asked Questions](https://routeriphub.com/howto/gl-inet-beryl-ax-192-168-8-1-hotel-wifi/#faqs)

### Top Gateway Logins

- [Netgear / Asus / Linksys 192.168.1.1](https://routeriphub.com/ip/192-168-1-1/)
- [TP-Link / D-Link 192.168.0.1](https://routeriphub.com/ip/192-168-0-1/)
- [Xfinity xFi / Comcast 10.0.0.1](https://routeriphub.com/ip/10-0-0-1/)
- [AT&T Fiber (BGW) 192.168.1.254](https://routeriphub.com/ip/192-168-1-254/)
- [Sagemcom / Bell 192.168.2.1](https://routeriphub.com/ip/192-168-2-1/)

### Diagnostic Tools

- [Wi-Fi QR Code Generator →](https://routeriphub.com/tools/wifi-qr-code/)
- [CIDR Subnet Calculator →](https://routeriphub.com/tools/subnet-calculator/)
- [Find My Router Gateway IP →](https://routeriphub.com/find-router-ip/)
- [DNS Propagation Checker →](https://routeriphub.com/tools/dns-propagation/)

### Related Guides

- [TP-Link Deco Red Light →](https://routeriphub.com/howto/tp-link-deco-red-light/)
- [Smart Plug 2.4 GHz Wi-Fi →](https://routeriphub.com/howto/smart-plug-wont-connect-2-4-ghz-wifi/)
- [Windows Wi-Fi: No Internet →](https://routeriphub.com/howto/wifi-connected-no-internet-windows/)
