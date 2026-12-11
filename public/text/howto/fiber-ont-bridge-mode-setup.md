# Fiber ONT Setup & ISP Gateway Bridge / IP Passthrough Guide

Canonical HTML: https://routeriphub.com/howto/fiber-ont-bridge-mode-setup/

Resets & ISP Bridge 5 min read • [All Setup Guides](https://routeriphub.com/howto/)


Optical fiber connections (AT&T Fiber, Verizon Fios, Google Fiber, CenturyLink Quantum) terminate at an **Optical Network Terminal (ONT)** or combo gateway. Using your own ASUS, Netgear, Ubiquiti, or TP-Link router behind a carrier box requires enabling IP Passthrough or Bridge Mode so your personal router gets the public IP directly.

| Fiber / ISP Provider | Common Hardware | Console IP | Recommended Bypass Method |
| --- | --- | --- | --- |
| [AT&T Fiber](https://routeriphub.com/isp/att-fiber-gateway-login-admin-access/) | BGW320-500 / BGW210 | [`192.168.1.254`](https://routeriphub.com/ip/192-168-1-254/) | **IP Passthrough (DHCPS-fixed):** Passes public IPv4 cleanly to your router’s WAN MAC address. |
| [Verizon Fios](https://routeriphub.com/isp/verizon-fios-gateway-login-admin-access/) | CR1000A / G3100 | [`192.168.1.1`](https://routeriphub.com/ip/192-168-1-1/) | **Direct ONT Ethernet:** Internet-only plans can plug Ethernet straight from the Nokia/Calix ONT into your own router. |
| [CenturyLink / Quantum](https://routeriphub.com/isp/centurylink-modem-login-admin-access/) | C4000XG / C5500XK | [`192.168.0.1`](https://routeriphub.com/ip/192-168-0-1/) | **Transparent Bridging + VLAN 201:** Requires setting 802.1Q VLAN ID `201` on your personal router’s WAN interface. |
| [Xfinity xFi](https://routeriphub.com/isp/xfinity-gateway-login-admin-access/) | XB6 / XB7 / XB8 | [`10.0.0.1`](https://routeriphub.com/ip/10-0-0-1/) | **Gateway Bridge Mode:** Toggle under *Gateway › At a Glance › Bridge Mode* (after enabling Admin Tool in Xfinity App). |

## How to Configure AT&T Fiber BGW320 IP Passthrough

1. Open [`http://192.168.1.254`](https://routeriphub.com/ip/192-168-1-254/) and navigate to **Firewall › IP Passthrough**.
2. Enter the Device Access Code printed on the rear/side label of the BGW320.
3. Set *Allocation Mode* to **Passthrough** and *Passthrough Mode* to **DHCPS-fixed**.
4. Choose your personal router’s MAC address from the Passthrough Fixed MAC Address dropdown and click **Save**.
5. Navigate to **Home Network › Wi-Fi** and turn off the BGW320 2.4 GHz and 5 GHz radios so they do not compete with your personal router.
6. Reboot your personal router; its WAN port should now lease your live public IPv4 address directly.

## FAQs

### What happens if I don't enable Bridge Mode when plugging in my own router?

Both routers perform Network Address Translation (Double NAT), which commonly breaks console multiplayer, self-hosted VPNs, and remote access while causing Wi-Fi channel interference if the ISP Wi-Fi stays enabled.

### Should I turn off Wi-Fi on the ISP gateway after enabling IP Passthrough?

Yes. Disabling the ISP box's built-in 2.4 GHz and 5 GHz radios prevents overlapping wireless interference and ensures devices only connect through your personal router.

## The Bottom Line

To use your own router cleanly behind ISP fiber or cable hardware, enable IP Passthrough or Bridge Mode inside the carrier gateway console and turn off the carrier box's Wi-Fi radios.

VB

Written & Tested by [Vikas Behl](https://routeriphub.com/authors/vikas-behl/) 12+ Yrs Exp

Senior Technical Support & Network Engineer

Reviewed by [RouterIPHub Technical Lab](https://routeriphub.com/about/) ✓ Hardware Verified

Updated Nov 11, 2026

### Default Gateway Directories & Subnets

Access login sheets and diagnostic consoles for major RFC 1918 private gateway subnets:

[192.168.1.1 Gateway Hub →](https://routeriphub.com/ip/192-168-1-1/)[192.168.0.1 Gateway Hub →](https://routeriphub.com/ip/192-168-0-1/)[10.0.0.1 Gateway Hub →](https://routeriphub.com/ip/10-0-0-1/)[192.168.1.254 Gateway Hub →](https://routeriphub.com/ip/192-168-1-254/)[All Gateway IPs Directory →](https://routeriphub.com/ip/)

### Router Manufacturer Portals

Browse factory default credentials, setup guides, and model databases by brand:

[Netgear Routers →](https://routeriphub.com/brands/netgear/)[TP-Link Routers →](https://routeriphub.com/brands/tp-link/)[ASUS Routers →](https://routeriphub.com/brands/asus/)[Linksys Routers →](https://routeriphub.com/brands/linksys/)[Cisco Routers →](https://routeriphub.com/brands/cisco/)[D-Link Routers →](https://routeriphub.com/brands/d-link/)[All Brand Hubs →](https://routeriphub.com/brands/)

### Free Networking Diagnostics & Tools

[Auto-Detect Gateway →](https://routeriphub.com/tools/detect-gateway/)[Subnet Calculator →](https://routeriphub.com/tools/subnet-calculator/)[Wi-Fi QR Code Generator →](https://routeriphub.com/tools/wifi-qr-code/)[Find Router IP →](https://routeriphub.com/find-router-ip/)

### Table of Contents

- [How to Configure AT&T Fiber BGW320&hellip;](https://routeriphub.com/howto/fiber-ont-bridge-mode-setup/#how-to-configure-atandt-fiber-bgw320-ip-passthrough)
- [Frequently Asked Questions](https://routeriphub.com/howto/fiber-ont-bridge-mode-setup/#faqs)
- [The Bottom Line](https://routeriphub.com/howto/fiber-ont-bridge-mode-setup/#bottom-line)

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

- [Router Factory Reset →](https://routeriphub.com/howto/30-second-hard-factory-reset/)
- [IPv6 Gateway Discovery →](https://routeriphub.com/howto/ipv6-default-gateway-discovery/)
- [AT&T Gateway Router Ports →](https://routeriphub.com/howto/which-port-plug-router-att-gateway/)

VB

[Vikas Behl](https://routeriphub.com/authors/vikas-behl/) Network Support Engineer • 12+ Yrs

Verified against physical gateway hardware in the **RouterIPHub Engineering Lab**.
