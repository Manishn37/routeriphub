# How to Tell If Your Internet Provider Uses CGNAT

Canonical HTML: https://routeriphub.com/howto/check-if-isp-uses-cgnat/

Troubleshooting 5 min read • [All Setup Guides](https://routeriphub.com/howto/)


Compare the WAN IPv4 address on the router closest to your internet provider with the public IPv4 address a website sees. If the WAN address falls between `100.64.0.0` and `100.127.255.255` and the public address differs, carrier-grade NAT is likely. Ask your provider to confirm it for your line.

[Image: Laptop displaying WAN IPv4 address 100.72.8.14 beside a router]

Look for the active WAN IPv4 address on the router nearest your provider; interface labels vary.

## Find the two addresses that matter

Carrier-grade network address translation, or CGNAT, lets an internet provider share one public IPv4 address among multiple customers. You can browse and stream normally, yet incoming connections to a home server can fail even with a correct forwarding rule.

1. Use a device on your home network. For this comparison, avoid mobile data, a VPN or any browser relay that changes the address websites see. Use another personal device if a work VPN must stay on.
2. [Open your router’s settings](https://routeriphub.com/howto/access-my-router-settings-page/) and find **Internet**, **WAN** or **Connection Status**. Write down the active WAN IPv4 address privately.
3. If your router plugs into a provider gateway that also routes traffic, open that gateway’s status page. Use its internet-facing address for the comparison. A [second router in access point mode](https://routeriphub.com/howto/two-routers-access-point-mode/) usually has no separate internet connection to check.
4. From the same connection, search for “what is my IPv4 address” and open an IPv4 lookup. If the router has multiple WAN connections, confirm the lookup uses the same active WAN you are inspecting. Compare the two addresses immediately. An IPv6 result with colons won’t answer this question.

| Readout | Use it for this comparison? |
| --- | --- |
| Phone’s IP or default gateway | No. These describe your home connection. |
| Provider gateway’s Internet IPv4 | Yes, when it’s the outermost router. |
| External site’s IPv4 result | Yes. This is the address the site receives. |

[Image: Laptop displaying a masked public IPv4 lookup beside a blank notebook]

Compare your own complete IPv4 readings privately; the public address shown here is masked.

## What does your WAN address tell you?

| WAN IPv4 result | What to check |
| --- | --- |
| `100.64.0.0` through `100.127.255.255` | This is shared address space under RFC 6598. A different external result strongly suggests upstream translation. |
| `10.x.x.x`, `172.16.x.x` through `172.31.x.x` or `192.168.x.x` | Check for another router at home first. Providers can also use private ranges. |
| A public IPv4 that matches the lookup | Conventional CGNAT is unlikely on that path. Check the application and firewall. |
| No WAN IPv4 appears | Ask whether the provider delivers IPv4 over IPv6 or hides the WAN details. |

Only part of the range beginning with 100 is reserved for sharing. For example, `100.128.0.1` falls outside that block. A changing public address also tells you little about CGNAT on its own.

[Image: Separate home provider gateway and mesh router connected by Ethernet]

If both boxes route, compare the provider-facing address rather than assuming the mesh WAN proves CGNAT.

## Two homes, two different answers

| What you find | Likely explanation |
| --- | --- |
| Your mesh router gets `192.168.1.20`. The provider gateway has a public IPv4 matching the lookup. | Check for two routers doing NAT at home. |
| The provider gateway itself gets `100.72.8.14`. The lookup shows a different public address. | Ask the provider about CGNAT before changing home router settings. |

A home can have both local double NAT and provider CGNAT. Removing the extra NAT layer at home does not remove the provider’s layer. If both of your own routing boxes perform NAT, [choose which router should keep routing](https://routeriphub.com/howto/fix-double-nat/).

Starlink documents CGNAT as its default IPv4 configuration. Check the policy on your actual plan before assuming that a different router would change the result.

### What should I ask my ISP?

“Does my connection use shared IPv4 or CGNAT? Can I get a public IPv4 address that accepts incoming connections? Is there a monthly charge, and are any inbound ports filtered?”

A dynamic public IPv4 may be enough if your service can track address changes. Ask about static addressing only if you need the number to stay fixed.

### Will port forwarding fix this?

A [port forwarding rule on your router](https://routeriphub.com/howto/port-forwarding-gaming-servers/) can’t create a matching rule on the provider’s equipment. For [PS5 Remote Play problems away from home](https://routeriphub.com/howto/ps5-remote-play-works-home-not-away/), test the app from another network too. A failed session by itself can’t identify CGNAT.

## Sources

[IANA IPv4 address registry](https://www.iana.org/assignments/iana-ipv4-special-registry/iana-ipv4-special-registry.xhtml) · [RFC 6598 shared address space](https://www.rfc-editor.org/rfc/rfc6598.html) · [TP-Link CGNAT guidance](https://www.tp-link.com/us/blog/3007/what-is-cgnat-how-to-fix-site-to-site-vpn-behind-it/) · [Starlink IP policies](https://starlink.com/ws/support/article/1192f3ef-2a17-31d9-261a-a59d215629f4)

No hands-on hardware test results are claimed.

VB

Site Owner [Vikas Behl](https://routeriphub.com/authors/vikas-behl/) 12+ Yrs Exp

Senior Technical Support & Network Engineer

Sources RFC 6598, IANA, TP-Link and Starlink network documentation

Updated Jan 1, 2027

### Default Gateway Directories & Subnets

Access login sheets and diagnostic consoles for major RFC 1918 private gateway subnets:

[192.168.1.1 Gateway Hub →](https://routeriphub.com/ip/192-168-1-1/)[192.168.0.1 Gateway Hub →](https://routeriphub.com/ip/192-168-0-1/)[10.0.0.1 Gateway Hub →](https://routeriphub.com/ip/10-0-0-1/)[192.168.1.254 Gateway Hub →](https://routeriphub.com/ip/192-168-1-254/)[All Gateway IPs Directory →](https://routeriphub.com/ip/)

### Router Manufacturer Portals

Browse factory default credentials, setup guides, and model databases by brand:

[Netgear Routers →](https://routeriphub.com/brands/netgear/)[TP-Link Routers →](https://routeriphub.com/brands/tp-link/)[ASUS Routers →](https://routeriphub.com/brands/asus/)[Linksys Routers →](https://routeriphub.com/brands/linksys/)[Cisco Routers →](https://routeriphub.com/brands/cisco/)[D-Link Routers →](https://routeriphub.com/brands/d-link/)[All Brand Hubs →](https://routeriphub.com/brands/)

### Free Networking Diagnostics & Tools

[Auto-Detect Gateway →](https://routeriphub.com/tools/detect-gateway/)[Subnet Calculator →](https://routeriphub.com/tools/subnet-calculator/)[Wi-Fi QR Code Generator →](https://routeriphub.com/tools/wifi-qr-code/)[Find Router IP →](https://routeriphub.com/find-router-ip/)

### Table of Contents

- [Find the two addresses that matter](https://routeriphub.com/howto/check-if-isp-uses-cgnat/#find-the-two-addresses-that-matter)
- [What does your WAN address tell you?](https://routeriphub.com/howto/check-if-isp-uses-cgnat/#what-does-your-wan-address-tell-you)
- [Two homes, two different answers](https://routeriphub.com/howto/check-if-isp-uses-cgnat/#two-homes-two-different-answers)
- [Sources](https://routeriphub.com/howto/check-if-isp-uses-cgnat/#sources)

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

- [How to Check Router System Logs After an Internet Outage →](https://routeriphub.com/howto/check-router-system-logs/)
- [Why Does My Router Show 0.0.0.0 as Its WAN IP? →](https://routeriphub.com/howto/router-wan-ip-0-0-0-0/)
- [How to Fix an IP Address Conflict on Your Home Network →](https://routeriphub.com/howto/fix-ip-address-conflict/)
