# How to Connect Two Routers Together (Access Point Mode)

Canonical HTML: https://routeriphub.com/howto/two-routers-access-point-mode/

Wi-Fi & Mesh 5 min read • [All Setup Guides](https://routeriphub.com/howto/)


Plugging a second router’s WAN port directly into your main router creates **Double NAT**, causing Strict NAT alerts on Xbox/PlayStation consoles, broken port forwarding, and isolated smart-home devices. Configuring the secondary unit as a transparent Access Point (AP) gives you full Ethernet switch ports and Wi-Fi expansion on one flat subnet.

## Access Point Configuration Steps

1. **Configure Secondary Router Standalone:** Before cabling it to your main network, connect a laptop directly to LAN Port 1 on the secondary router.
2. **Check for Dedicated AP Mode Toggle:** Many ASUS, TP-Link, and Netgear routers offer an *Operation Mode › Access Point (AP) Mode* toggle that automates steps 3 and 4. If unavailable, continue manually below.
3. **Change Secondary LAN IP:** Open the secondary router’s console and change its LAN IP to a static address in the main router’s subnet, outside the active DHCP range. For instance, if Router 1 uses `192.168.1.1` with DHCP `.100–.254`, assign Router 2 to [`192.168.1.2`](https://routeriphub.com/ip/192-168-1-2/).
4. **Disable DHCP Server:** Inside LAN settings on Router 2, set **DHCP Server** to **Disabled** so only Router 1 hands out IP leases.
5. **Align Wi-Fi Settings Without Channel Overlap:** Set matching SSID names and WPA2/WPA3 passphrases for smooth roaming, but pick separate non-overlapping 2.4 GHz channels (e.g., Channel 1 on Router 1, Channel 6 or 11 on Router 2).
6. **Connect via LAN-to-LAN:** Run Cat6 Ethernet from a yellow **LAN port** on Router 1 into a **LAN port** on Router 2. *Leave the Internet/WAN port on Router 2 empty* unless dedicated AP Mode firmware instructs otherwise.

## Verifying Zero Double NAT

Devices connected wirelessly to Router 2 should pull an IP from Router 1’s subnet and pass local ping/SMB/AirPlay traffic seamlessly to devices wired into Router 1. You can still reach Router 2’s admin UI anytime at its reserved IP (such as `http://192.168.1.2`). Calculate subnet boundaries safely using our [CIDR Subnet Calculator](https://routeriphub.com/tools/subnet-calculator/).

## FAQs

### Which port do I plug the Ethernet cable into on the second router?

In manual Access Point setups, connect a LAN port on Router 1 to a LAN port on Router 2 and leave Router 2's WAN/Internet port empty (unless the router's built-in AP Mode explicitly reassigns WAN to uplink).

### Why must I disable DHCP on the second router?

Two active DHCP servers on the same broadcast domain hand out conflicting IP leases and incorrect default gateway routes, breaking internet access intermittently.

## The Bottom Line

Assign Router 2 a static IP outside Router 1's DHCP pool (like `192.168.1.2`), turn off Router 2's DHCP server, and link LAN-to-LAN so all rooms share one seamless subnet without Double NAT.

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

- [Access Point Configuration Steps](https://routeriphub.com/howto/two-routers-access-point-mode/#access-point-configuration-steps)
- [Verifying Zero Double NAT](https://routeriphub.com/howto/two-routers-access-point-mode/#verifying-zero-double-nat)
- [Frequently Asked Questions](https://routeriphub.com/howto/two-routers-access-point-mode/#faqs)
- [The Bottom Line](https://routeriphub.com/howto/two-routers-access-point-mode/#bottom-line)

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

- [Windows Wi-Fi: No Internet →](https://routeriphub.com/howto/wifi-connected-no-internet-windows/)
- [Install a WiFi Extender →](https://routeriphub.com/howto/install-wifi-extender/)
- [Change Tenda WiFi Password →](https://routeriphub.com/howto/change-tenda-wifi-password-without-previous-password/)

VB

[Vikas Behl](https://routeriphub.com/authors/vikas-behl/) Network Support Engineer • 12+ Yrs

Verified against physical gateway hardware in the **RouterIPHub Engineering Lab**.
