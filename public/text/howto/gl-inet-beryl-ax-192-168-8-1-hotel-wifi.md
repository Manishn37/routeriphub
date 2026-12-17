# GL.iNet Beryl AX: 192.168.8.1 Won’t Open on Hotel Wi‑Fi

Canonical HTML: https://routeriphub.com/howto/gl-inet-beryl-ax-192-168-8-1-hotel-wifi/

Wi-Fi & Mesh 4 min read • [All Setup Guides](https://routeriphub.com/howto/)


[Image: A compact blue travel router on a hotel desk.]

The Beryl’s local admin page and the hotel's Wi-Fi sign-in are two different pages. Generated photo example.

**Quick answer:** Join the Beryl AX’s own Wi-Fi and enter [192.168.8.1](https://routeriphub.com/ip/192-168-8-1/) in the browser address bar. The router’s admin page doesn’t need internet. If it won’t open, check the gateway on that connection or connect to the LAN port. If the admin page opens but websites don’t, troubleshoot the hotel sign-in separately.

| What you see | What to check next |
| --- | --- |
| Your phone shows the hotel’s network name | Switch to the Beryl’s main Wi-Fi. Confirm the name again before opening the admin page. |
| You’re on the Beryl’s Wi-Fi, but the page won’t load | Check the gateway for that connection. Try the Beryl’s LAN port if Wi-Fi still doesn’t work. |
| The admin page opens, but websites don’t | Check **Internet → Repeater** and complete the hotel’s sign-in. |
| The Beryl reports a LAN/WAN subnet conflict | Resolve the overlap and confirm the new local admin address before retrying the hotel login. |

## 1. Get into the Beryl AX without hotel internet

Start with the Wi-Fi name. Your phone may reconnect to the hotel’s network while the Beryl has no internet. If it warns that the Beryl connection has no internet, stay connected long enough to test the local admin page.

1. Join the main Wi-Fi of your **Beryl AX (GL-MT3000)**. Use the Wi-Fi name and password you set, or check the router’s label if you never changed them.
2. On iPhone, go to **Settings → Wi-Fi**, tap **ⓘ** beside the Beryl network, and look for **Router**. On Windows, run `ipconfig` and read **Default Gateway** under the adapter connected to the Beryl. In the Beryl’s normal Router mode, try that IPv4 address if you previously changed the default. [Find your router IP](https://routeriphub.com/find-router-ip/).
3. If Wi-Fi still leaves you guessing, plug a laptop into the Beryl’s **LAN** port and briefly turn off Wi-Fi on the laptop. Look for the IPv4 gateway under the Ethernet adapter and enter it in the browser. If Ethernet shows no gateway, confirm the cable is in the port labeled LAN and that the laptop reports an Ethernet connection before trying another address.

[Image: An Ethernet cable connects a compact blue travel router to a laptop.]

For a direct check, use the port labeled LAN on your own router. Generated photo example.

Look for the GL.iNet admin screen before you enter the administrator password. If a hotel login, an unfamiliar admin page, or a browser security warning appears, don’t enter the router password. Recheck the network name and gateway first.

If you previously switched the Beryl to **Access Point or WDS mode**, the gateway field may point to the upstream router, not the Beryl. On a network you manage, look for the Beryl’s assigned address in the upstream router’s device list. At a hotel, ask staff for help or check the Beryl’s documented way to return to Router mode on your own device. Don’t try to sign in to the hotel’s router.

## 2. The admin page works: now connect to hotel Wi-Fi

If the hotel allows travel routers, open **Internet → Repeater**, choose **Connect**, and select the network name the hotel gave you. Keep your phone or laptop on the Beryl’s Wi-Fi while completing the hotel’s sign-in. Once the portal accepts the code or terms, open a regular website from that same connection to check that you have internet.

If Repeater says it’s connected but websites won’t load, the Beryl may have joined the hotel’s Wi-Fi without completing the hotel’s sign-in. If the router offers **Login Mode for Public Hotspots**, GL.iNet documents this option on firmware 4.6 and later. Use it for the hotel sign-in only. GL.iNet says this mode changes DNS to automatic and pauses some services, so check that any VPN or custom DNS you rely on is back before using the connection for sensitive work. If the portal still doesn’t appear, ask the front desk how to authorize a travel router. [GL.iNet’s hotel hotspot guide](https://docs.gl-inet.com/router/en/4/faq/connect_to_a_hotspot_with_captive_portal/).

## 3. If it only fails after the Beryl joins the hotel network

Reconnect directly over LAN, with the laptop’s Wi-Fi off. If that brings the admin panel back, disconnect the hotel network under **Repeater**, then reopen the same verified address while the Beryl is offline. If the panel still opens, you’ve confirmed that the local connection works without the hotel. If the panel is still unreachable over LAN, keep your settings intact and use GL.iNet support before trying a reset.

If the Beryl reports a **LAN/WAN subnet conflict**, the hotel-side network and the Beryl’s local network overlap. Use **Change LAN Subnet** on your own Beryl and choose a range that doesn’t overlap the upstream network. For example, if the hotel uses `192.168.8.0/24` and doesn’t also use `192.168.10.0/24`, `192.168.10.1` is a possible new Beryl address. Simply changing the last number from `.1` to `.2` stays on the same `/24` network and won’t resolve the overlap.

After applying the change, reconnect to the Beryl and confirm **Router** or **Default Gateway** shows the new address. Open it and confirm the GL.iNet screen loads before retrying Repeater. An old bookmark won’t update itself. [GL.iNet’s subnet conflict instructions](https://docs.gl-inet.com/router/en/4/faq/how_to_resolve_a_subnet_conflict/).

## FAQs

### Which password do I use at 192.168.8.1?

Use the administrator password you created for your Beryl AX. The Wi-Fi password gets your device onto the Beryl’s network. The hotel code or room details belong only on the hotel’s verified sign-in page. During first-time setup, the Beryl asks you to create an admin password.

### Should I reset the Beryl if the hotel sign-in won’t appear?

Keep your settings for now. If you can open the Beryl’s admin page, check Repeater status and ask the hotel what its network requires. A reset erases saved settings and won’t fix an expired code or a hotel restriction on travel routers.

VB

Site Owner [Vikas Behl](https://routeriphub.com/authors/vikas-behl/) 12+ Yrs Exp

Senior Technical Support & Network Engineer

Sources GL.iNet hotspot and subnet conflict documentation

Updated Dec 17, 2026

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
