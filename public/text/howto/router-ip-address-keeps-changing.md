# Why Does My Router’s IP Address Keep Changing?

Canonical HTML: https://routeriphub.com/howto/router-ip-address-keeps-changing/

Network Access 6 min read • [All Setup Guides](https://routeriphub.com/howto/)


Check where you saw the address change. Your provider can assign a different internet address while your router's local login stays the same. If the **Default Gateway** itself changes, check which network you joined and whether another router or access point is involved.

[Image: Phone Wi-Fi details showing a device IP and router address on a home network]

## Which address changed?

A public IP checker, a Wi-Fi settings screen and a router dashboard can show different addresses at the same moment. Compare the same field on the same connection each time.

| Where you saw it | What the number belongs to | Why it can change |
| --- | --- | --- |
| Public IP checker | The internet connection visible to that website | A new provider assignment, cellular connection or VPN server |
| WAN or Internet IP | The internet-facing side of your router | A lease from the ISP or another gateway |
| Router or Default Gateway | The next router your device uses to reach other networks | A different network, new equipment or a LAN configuration change |
| IP Address in your phone's Wi-Fi details | The phone | A new local address assigned by DHCP |

For example, suppose your laptop's IPv4 address changes from `192.168.1.24` to `192.168.1.58`. If the gateway still reads [192.168.1.1](https://routeriphub.com/ip/192-168-1-1/), the router's login address stayed the same. Your laptop received a different address on the same network.

## Run a before-and-after check

1. While the connection works, record your Wi-Fi name or Ethernet connection. [Find the current gateway](https://routeriphub.com/find-router-ip/) and write it down. On Windows, for example, open Command Prompt and type `ipconfig`; read **Default Gateway** for the connected adapter.
2. If your router has a management dashboard, record its LAN IP and its WAN IPv4 address, if both are visible.
3. If the change appeared on a website, check your [public IP address](https://routeriphub.com/tools/ip-address-checker/) using the same device. Note whether a VPN or cellular data is active.
4. When the problem happens again, repeat those checks before rebooting. Compare IPv4 with IPv4, using the same adapter and connection. Keep full addresses and screenshots private.

| What changed between checks | What to investigate |
| --- | --- |
| Only the address seen by websites | Check your VPN, connection type and whether the provider shares public addresses. |
| The WAN address changed but the gateway stayed the same | Ask whether your provider assigns dynamic addresses. If you have two routers, the upstream one may issue the WAN lease. |
| The gateway changed as well | Check the Wi-Fi name, Ethernet dock, mesh operating mode and any recent router replacement. |

[Image: Example before-and-after notes showing the same gateway and two different device addresses]

The two readings need not match. Unless the router is directly connected to the internet with a public IPv4 address, a WAN address can be private or shared by the provider. For example, [RFC 6598](https://datatracker.ietf.org/doc/html/rfc6598) reserves the range `100.64.0.0/10` for provider shared address space. If the WAN reading is in that range and the public IPv4 differs, ask the ISP whether it uses carrier-grade NAT (CGNAT).

## The login address changes when I move rooms

Check the gateway near the main router, then again in the room where the bookmark fails. A phone can switch between two routers that broadcast the same Wi-Fi name. If one gives you `192.168.1.1` and the other gives you [192.168.0.1](https://routeriphub.com/ip/192-168-0-1/), check whether both are running as separate routers on different networks.

In a home set up as one network, moving between access points usually leaves the main gateway unchanged. If the second unit's own settings page moves, look for its current lease on the main router. The [two-router setup guide](https://routeriphub.com/howto/two-routers-access-point-mode/) explains the difference.

If the gateway alternates on one wired connection with no changes to the network, check for a second DHCP server. Record which gateway appears each time and confirm the network layout before turning off DHCP anywhere. In particular, do not disable the server your working devices rely on just to test this theory. If two devices report the same address simultaneously, use the [IP conflict troubleshooting guide](https://routeriphub.com/howto/fix-ip-address-conflict/) instead.

[Image: Two separate routers in nearby rooms where a device may join different networks]

## How to keep the right address stable

| What needs a consistent address | Option to consider |
| --- | --- |
| A printer, extender or access point | Reserve the device's IP on the router that assigns its lease. |
| A public IPv4 address required by a work allowlist | Ask the ISP whether it provides a static public IPv4 address. |
| A bookmark for the main router | Confirm the router's current LAN address and save it once you have identified the correct device. For a planned change, follow the [LAN IP address guide](https://routeriphub.com/howto/change-router-lan-ip-address/). |

A DHCP reservation is for a device on your local network. On supported NETGEAR routers, for instance, the [address reservation settings](https://kb.netgear.com/25722/What-is-address-reservation-and-how-do-I-set-it-up-on-my-NETGEAR-router) are under **ADVANCED → Setup → LAN Setup**; the exact label can vary by model. After saving a reservation, check the device's address the next time it requests a lease. Reserving an address there will not give you a fixed public IP. Follow the [device IP reservation and lease-verification steps](https://routeriphub.com/howto/reserve-ip-address-on-router/).

## Frequently asked questions

### Does restarting always give me a new IP?

No. A dynamic address can be issued again. A restart can interrupt your connection without changing the public address at all. If the connection works, there's little reason to restart the router just to test the number.

### Why does the WAN IP differ from a public IP checker?

Another router or your provider may translate addresses before traffic reaches the internet. A VPN can also change what a website sees. If you're troubleshooting a work service or remote access, tell support which address changed, where you read it and whether you used the same connection.

### If my phone’s IP changes, do I have to reconnect my other devices?

Usually no. If the phone has a different local address but the same working gateway, other devices can continue using the network. Only revisit their settings if they rely on a fixed address or if their own connectivity fails.

RouterIPHub independent reference. Checked against Microsoft, IETF, NETGEAR and Google support documentation on December 27, 2026. Address readings are worked examples; no hands-on device tests are claimed.

*Photos are generated visual guides for the documented steps.*

VB

Site Owner [Vikas Behl](https://routeriphub.com/authors/vikas-behl/) 12+ Yrs Exp

Senior Technical Support & Network Engineer

Sources Microsoft, IETF, NETGEAR and Google support documentation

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

- [Which address changed?](https://routeriphub.com/howto/router-ip-address-keeps-changing/#which-address-changed)
- [Run a before-and-after check](https://routeriphub.com/howto/router-ip-address-keeps-changing/#run-a-before-and-after-check)
- [The login address changes when I move rooms](https://routeriphub.com/howto/router-ip-address-keeps-changing/#the-login-address-changes-when-i-move-rooms)
- [How to keep the right address stable](https://routeriphub.com/howto/router-ip-address-keeps-changing/#how-to-keep-the-right-address-stable)
- [Frequently asked questions](https://routeriphub.com/howto/router-ip-address-keeps-changing/#frequently-asked-questions)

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

- [192.168.0.1 vs 192.168.1.1: Which Should You Use? →](https://routeriphub.com/howto/192-168-0-1-vs-192-168-1-1/)
- [Router Login Works on Phone but Not Computer →](https://routeriphub.com/howto/router-login-works-on-phone-not-computer/)
- [ASUS Router IP Address Changed? How to Find It →](https://routeriphub.com/howto/asus-router-ip-address-changed/)
