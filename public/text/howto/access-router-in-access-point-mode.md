# How to Access a Router in Access Point Mode

Canonical HTML: https://routeriphub.com/howto/access-router-in-access-point-mode/

Wi-Fi & Mesh 6 min read • [All Setup Guides](https://routeriphub.com/howto/)


Sign in to the main router and find the access point in its connected-device list. Open the IP beside its name, or use its known fixed address if you set one manually. The gateway shown on your phone is usually the main router’s address, not the access point’s.

[Image: Main home router and a separate access point on different shelves]

## Why the original address opens a different box

Suppose your upstairs router used to open at [192.168.1.1](https://routeriphub.com/ip/192-168-1-1/). You switched it to access point mode so the downstairs router could handle the whole network. Upstairs Wi-Fi still works, but typing the old number brings up the downstairs router. This is a common reason a [login address opens the wrong router](https://routeriphub.com/howto/192-168-0-1-opens-wrong-router/).

A working access point can provide Wi-Fi and have its own management address while normally connected clients use the downstairs router as their gateway.

| Device in this example | Current address | What you can do there |
| --- | --- | --- |
| Main router | `192.168.1.1` | See which devices have received addresses |
| Upstairs access point | `192.168.1.27` | Open the upstairs unit’s controls if it supports local management |
| Laptop upstairs | `192.168.1.83` | Use the browser to reach either device |

[Image: Phone’s network details showing the main router address while using an access point]

## Look up the access point from the main router

1. Note the access point’s model and location. If the label lists several MAC addresses, look for the one associated with the active connection.
2. Join the main network, not a guest network, and [open the main router’s settings](https://routeriphub.com/howto/access-my-router-settings-page/). Check the provider’s app if that’s where you manage connected devices.
3. Open **Clients**, **Network Map** or **Attached Devices**. Include wired connections. An access point linked by Ethernet can appear here even when all its users are on Wi-Fi.
4. Open the matching entry and copy its IPv4 address. Type it into a fresh browser tab using the connection method in the access point’s manual.
5. Confirm the page identifies the expected device before entering its admin credentials. If the dashboard shows an operating mode, check for **Access Point** or **AP**. Stop at an unfamiliar page or unexpected browser security warning; verify the model’s documented connection method.

If the number changes later, reserve the verified entry on the main router when it supports DHCP reservations. A reservation is useful for an access point that requests an address automatically.

## The access point is missing from DHCP Clients

A DHCP list shows devices that requested leases. Some older routers converted to access points keep the address you entered manually during [two-router setup](https://routeriphub.com/howto/two-routers-access-point-mode/).

| How you set it up | Where to look |
| --- | --- |
| Selected AP mode and accepted automatic addressing | Main router’s current leases and full client list |
| Manually changed the second router’s LAN IP | Installation notes, saved bookmarks or your configuration record |
| Added a satellite to a managed mesh system | The main system’s app or controller, under nodes or devices |

### What if I changed my main router?

An access point fixed at `192.168.1.2` can keep forwarding Wi-Fi traffic after the new router starts using [192.168.0.1](https://routeriphub.com/ip/192-168-0-1/). With a typical `255.255.255.0` mask, a laptop on the new network may be unable to open that old management address.

[Image: Laptop connected directly to an isolated access point during a documented local recovery procedure]

Check the old setup notes. If you know the access point’s previous fixed address, [TP-Link’s AP login recovery instructions](https://www.tp-link.com/us/support/faq/3622/) describe why a computer on a different subnet may need a temporary address on the access point’s subnet. This does not apply to every automatic-address or mesh setup.

For a manually configured AP that your model allows you to reach directly, use its documented recovery method. When direct Ethernet and a temporary IPv4 address are supported, first record the laptop’s current automatic or manual IP settings. Work on the isolated AP during a maintenance window: disconnect its uplink to the main router, connect your laptop to the AP’s supported LAN port and temporarily turn off laptop Wi-Fi. For the known old AP address of `192.168.1.2/24`, a different address such as `192.168.1.10` with mask `255.255.255.0` on the laptop can put both on the old subnet without changing the main router. You don't need a default gateway for this isolated local test.

Check the model and confirmed management address before changing anything. If you want to move the AP to the new subnet, use an unused address outside the new router’s DHCP range, following the AP manual, or adopt automatic addressing and use a reservation on the main router if both devices support that method. Restore the laptop’s original IP settings and Wi-Fi, reconnect the uplink, and verify the AP opens at its new or assigned address. If you don't know the old address, don't guess a static IP or reset a working AP; use the model's discovery method or ask its manufacturer.

## When the manufacturer has a different way in

| Equipment | Useful alternative |
| --- | --- |
| Supported ASUS access points | [ASUS Device Discovery](https://www.asus.com/us/support/faq/1037094/) can identify the unit and its current IP. ASUS also documents an AP-specific hostname instead of the ordinary router hostname for applicable models. |
| TP-Link access point with automatic addressing | Look for its current lease in the main router’s app or web interface. |
| TP-Link Deco in AP mode | Check the Deco app for the unit and the main router for address assignment. [Deco AP mode](https://www.tp-link.com/us/support/faq/1842/?app=deco) leaves IP assignment to the root router. |

## Frequently asked questions

### Why are the internet and DHCP menus missing?

Those tasks normally belong to the main router in this arrangement. If you’re trying to reserve a printer address or change the internet connection, open the main router. Leave the access point in its current mode to preserve the working Wi-Fi setup. For an ASUS AP that still won't open, [ASUS documents its AP-specific web access options](https://www.asus.com/us/support/faq/1051175/).

### Is the access point address the same as my default gateway?

Usually not in a network with a separate main router. The default gateway identifies the device routing traffic, while a browser-managed access point can have its own separate management address. Find the AP in the main router’s device list or use the fixed management address you previously assigned.

### Can I keep the same AP management address?

If the AP uses DHCP, make a reservation for its verified entry on the main router when supported. If the AP has a manually configured address, keep it on the correct subnet without conflicting with automatic assignments. Check the management page after reconnecting, then update your bookmark.

RouterIPHub independent reference. Checked against ASUS and TP-Link support documentation on December 27, 2026. The addresses are worked examples; no hands-on device tests are claimed.

*Photos are generated visual guides for the documented steps.*

VB

Site Owner [Vikas Behl](https://routeriphub.com/authors/vikas-behl/) 12+ Yrs Exp

Senior Technical Support & Network Engineer

Sources ASUS and TP-Link support documentation

Updated Dec 28, 2026

### Default Gateway Directories & Subnets

Access login sheets and diagnostic consoles for major RFC 1918 private gateway subnets:

[192.168.1.1 Gateway Hub →](https://routeriphub.com/ip/192-168-1-1/)[192.168.0.1 Gateway Hub →](https://routeriphub.com/ip/192-168-0-1/)[10.0.0.1 Gateway Hub →](https://routeriphub.com/ip/10-0-0-1/)[192.168.1.254 Gateway Hub →](https://routeriphub.com/ip/192-168-1-254/)[All Gateway IPs Directory →](https://routeriphub.com/ip/)

### Router Manufacturer Portals

Browse factory default credentials, setup guides, and model databases by brand:

[Netgear Routers →](https://routeriphub.com/brands/netgear/)[TP-Link Routers →](https://routeriphub.com/brands/tp-link/)[ASUS Routers →](https://routeriphub.com/brands/asus/)[Linksys Routers →](https://routeriphub.com/brands/linksys/)[Cisco Routers →](https://routeriphub.com/brands/cisco/)[D-Link Routers →](https://routeriphub.com/brands/d-link/)[All Brand Hubs →](https://routeriphub.com/brands/)

### Free Networking Diagnostics & Tools

[Auto-Detect Gateway →](https://routeriphub.com/tools/detect-gateway/)[Subnet Calculator →](https://routeriphub.com/tools/subnet-calculator/)[Wi-Fi QR Code Generator →](https://routeriphub.com/tools/wifi-qr-code/)[Find Router IP →](https://routeriphub.com/find-router-ip/)

### Table of Contents

- [Why the original address opens a different box](https://routeriphub.com/howto/access-router-in-access-point-mode/#why-the-original-address-opens-a-different-box)
- [Look up the access point from the main router](https://routeriphub.com/howto/access-router-in-access-point-mode/#look-up-the-access-point-from-the-main-router)
- [The access point is missing from DHCP Clients](https://routeriphub.com/howto/access-router-in-access-point-mode/#the-access-point-is-missing-from-dhcp-clients)
- [When the manufacturer has a different way in](https://routeriphub.com/howto/access-router-in-access-point-mode/#when-the-manufacturer-has-a-different-way-in)
- [Frequently asked questions](https://routeriphub.com/howto/access-router-in-access-point-mode/#frequently-asked-questions)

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

- [How to Check Modem Signal Levels at 192.168.100.1 →](https://routeriphub.com/howto/check-modem-signal-levels/)
- [Roku Won’t Connect to Hotel Wi-Fi? How to Sign In →](https://routeriphub.com/howto/roku-wont-connect-hotel-wifi/)
- [Travel eSIM Connected but No Internet? Check Data Settings →](https://routeriphub.com/howto/travel-esim-connected-no-internet/)
