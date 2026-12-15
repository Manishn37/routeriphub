# fritz.repeater Not Working? Find Your FRITZ!Repeater’s IP

Canonical HTML: https://routeriphub.com/extenders/fritz-repeater-not-working/

Login & Access 5 min read • [All Setup Guides](https://routeriphub.com/howto/)


[Image: Two ways to open FRITZ!Repeater settings: select it in FRITZ!Box Mesh Overview, or find its current IP if using another router.]

For an already connected repeater, select it in the FRITZ!Box Mesh Overview. With another router, find the repeater in that router’s connected-device list and use its current IP.

If `fritz.repeater` won’t open after setup, start with the address the repeater uses now. On a FRITZ!Box mesh, open the repeater from **Home Network → Mesh**. On another router, find the repeater in the connected-device list and open the IP shown there. If devices connected through the repeater still have internet, the shortcut can be the only thing that’s broken. You shouldn’t have to reset the repeater to get its settings back.

## Check your connection and the browser address

Join the main home Wi-Fi or connect by Ethernet to the home network. Guest Wi-Fi may let you browse the web while blocking local settings pages. On a phone, double-check which Wi-Fi network you joined. Then type `http://fritz.repeater` in the browser’s address bar. Include `http://` so the browser opens an address instead of starting a search. Use the address only on your own network; a public search result asking for your device password isn’t the repeater.

If the name still doesn’t load, go straight to the Mesh Overview or assigned-IP check below. If the right device page opens but comes up blank or only partly loads, try a private window or a different browser before clearing your usual browser data. See [FRITZ’s interface troubleshooting guide](https://uk.fritz.com/service/knowledge-base/dok/FRITZ-Mesh-Set-4200/420_User-interface-of-FRITZ-Repeater-cannot-be-opened/) for more checks.

## Using a FRITZ!Box? Open the repeater from Mesh Overview

1. Open `http://fritz.box` or your FRITZ!Box’s current local IP. If your setup uses a different FRITZ! device as the Mesh Master, start with that device.
2. Go to **Home Network → Mesh** and find your repeater. If you have more than one, check the model and device label before choosing an entry.
3. Select the repeater’s name or link to open its settings. If it’s marked offline, check the connection first rather than repeatedly trying the link.

If the screen says FRITZ!Box after you open it, you’re still on the router. Follow the repeater’s entry from Mesh Overview to get to the right device. A router IP copied from your phone’s Wi-Fi details will generally take you to the router, too. It’s a starting point for finding the repeater, not the repeater’s own address. See the [official Mesh Overview steps](https://fritz.com/en/apps/knowledge-base/FRITZ-Box-7583-VDSL/412_Opening-the-user-interface-of-FRITZ-Repeater/).

## Using another router? Find the repeater’s assigned IP

Open the main router’s management page and look for **Connected Devices**, **Attached Devices**, or **DHCP Clients**. Find the repeater by name or match the device identifier against its label if the name is unclear. Enter the repeater’s listed IPv4 address in your browser with `http://` in front. For instance, if your router lists the repeater at `192.168.10.23`, enter `http://192.168.10.23`. Use the address on your own device list, not the example.

Some routers don’t turn device names into local addresses, so `fritz.repeater` can fail even while the IP opens normally. Use the assigned IP in that case. If you saved a bookmark before replacing the router or changing its network, look up the current IP again rather than assuming the bookmark still points to the repeater. Need to find the main router first? Start with [how to find your router’s IP address](https://routeriphub.com/find-router-ip/).

## Use 192.168.178.2 only when your model and setup match

[FRITZ lists 192.168.178.2 as a factory-settings address](https://fritz.com/en/apps/knowledge-base/fritz-wlan-repeater-n-g-int/412_Opening-the-user-interface-of-FRITZ-Repeater) for documented models including the 1200 AX and 2400. If yours is new or already at factory settings, follow the setup instructions for that exact model, join its setup network, and try the factory address if documented. Once it’s paired, use the address shown by the router. There’s no reason to reset a working unit just to make the factory address usable again.

## If the repeater is offline, fix the connection first

If neither Mesh Overview nor the router’s device list shows the repeater as online, check power and the link back to the router. For a wireless setup, try a socket nearer the router and check the connection indicator using the model’s manual. If it’s wired, check that the Ethernet cable is seated at both ends. Then refresh the device list and try its updated IP or Mesh link. If the repeater still doesn’t come online, use FRITZ’s setup instructions for your model and connection type. A factory reset erases the setup, so leave it until you’re ready to configure the repeater again.

## Common setup mistakes to avoid

- **Opening the router instead:** `fritz.box` opens the FRITZ!Box, not the repeater. Choose the repeater from Mesh Overview.
- **Reusing an old bookmark:** A router replacement or a different DHCP assignment can make the saved address stale. Look up the current IP first.
- **Resetting when only the shortcut fails:** If the assigned IP still opens settings, keep your current configuration. For other models, see the [Wi-Fi extender setup directory](https://routeriphub.com/extenders/).

## FAQs

### Why does typing fritz.repeater send me to a search engine?

Type the complete address http://fritz.repeater into the browser’s address bar while connected to your home network. If it still doesn’t open, try the repeater’s current IP.

### Why is my Wi-Fi working if fritz.repeater won’t open?

The repeater can keep passing traffic when the shortcut name fails. If its IP opens directly, you don’t need to change the Wi-Fi setup.

### Why did 192.168.178.2 stop working after I paired my repeater?

That’s a factory-settings address on certain models. Once paired, your network may assign the repeater a different address. Check the Mesh Overview or device list.

### Why does the default gateway open my router instead of my repeater?

The gateway is normally the router on your network. The repeater has a separate management address; look it up in the router interface.

### Should I reset my FRITZ!Repeater if it doesn’t appear online?

Check power and its wireless or Ethernet connection first. Follow the model-specific reconnect instructions. Reset only as a last resort, because you’ll need to set it up again.

## The Bottom Line

Use the FRITZ!Box Mesh Overview or the repeater’s listed IP after pairing. Keep the factory address for supported devices in factory settings.

RouterIPHub · Based on official support documentation

### Default Gateway Directories & Subnets

Access login sheets and diagnostic consoles for major RFC 1918 private gateway subnets:

[192.168.1.1 Gateway Hub →](https://routeriphub.com/ip/192-168-1-1/)[192.168.0.1 Gateway Hub →](https://routeriphub.com/ip/192-168-0-1/)[10.0.0.1 Gateway Hub →](https://routeriphub.com/ip/10-0-0-1/)[192.168.1.254 Gateway Hub →](https://routeriphub.com/ip/192-168-1-254/)[All Gateway IPs Directory →](https://routeriphub.com/ip/)

### Router Manufacturer Portals

Browse factory default credentials, setup guides, and model databases by brand:

[Netgear Routers →](https://routeriphub.com/brands/netgear/)[TP-Link Routers →](https://routeriphub.com/brands/tp-link/)[ASUS Routers →](https://routeriphub.com/brands/asus/)[Linksys Routers →](https://routeriphub.com/brands/linksys/)[Cisco Routers →](https://routeriphub.com/brands/cisco/)[D-Link Routers →](https://routeriphub.com/brands/d-link/)[All Brand Hubs →](https://routeriphub.com/brands/)

### Free Networking Diagnostics & Tools

[Auto-Detect Gateway →](https://routeriphub.com/tools/detect-gateway/)[Subnet Calculator →](https://routeriphub.com/tools/subnet-calculator/)[Wi-Fi QR Code Generator →](https://routeriphub.com/tools/wifi-qr-code/)[Find Router IP →](https://routeriphub.com/find-router-ip/)

### Table of Contents

- [Check your connection and the brow&hellip;](https://routeriphub.com/extenders/fritz-repeater-not-working/#check-your-connection-and-the-browser-address)
- [Using a FRITZ!Box? Open the repeat&hellip;](https://routeriphub.com/extenders/fritz-repeater-not-working/#using-a-fritz-box-open-the-repeater-from-mesh-overview)
- [Using another router? Find the rep&hellip;](https://routeriphub.com/extenders/fritz-repeater-not-working/#using-another-router-find-the-repeater-s-assigned-ip)
- [Use 192.168.178.2 only when your m&hellip;](https://routeriphub.com/extenders/fritz-repeater-not-working/#use-192-168-178-2-only-when-your-model-and-setup-match)
- [If the repeater is offline, fix th&hellip;](https://routeriphub.com/extenders/fritz-repeater-not-working/#if-the-repeater-is-offline-fix-the-connection-first)
- [Common setup mistakes to avoid](https://routeriphub.com/extenders/fritz-repeater-not-working/#common-setup-mistakes-to-avoid)
- [Frequently Asked Questions](https://routeriphub.com/extenders/fritz-repeater-not-working/#faqs)
- [The Bottom Line](https://routeriphub.com/extenders/fritz-repeater-not-working/#bottom-line)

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

- [Fix the TP-Link Modem Login →](https://routeriphub.com/howto/tplinkmodem-net-not-working/)
- [JioFi Hotspot Login →](https://routeriphub.com/howto/jiofi-local-html-login/)
- [ATTWiFiManager Login →](https://routeriphub.com/howto/attwifimanager-login/)
