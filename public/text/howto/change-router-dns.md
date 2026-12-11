# How to Change Router DNS for Faster Browsing & Privacy

Canonical HTML: https://routeriphub.com/howto/change-router-dns/

Security & DNS 4 min read • [All Setup Guides](https://routeriphub.com/howto/)


Default ISP DNS resolvers are often slow under peak load, lack malware filtering, and log queried hostnames. Configuring custom DNS directly on your router pushes faster, cleaner name resolution automatically to every phone, smart TV, and console on your Wi-Fi network.

## Recommended Public DNS Resolvers

| DNS Provider | Primary IPv4 | Secondary IPv4 | Key Benefit |
| --- | --- | --- | --- |
| Cloudflare | `1.1.1.1` | `1.0.0.1` | Lowest anycast latency, 24h privacy purge |
| Google Public DNS | `8.8.8.8` | `8.8.4.4` | Global stability and DNSSEC validation |
| Quad9 | `9.9.9.9` | `149.112.112.112` | Automatic malicious domain & phishing blocking |
| AdGuard DNS | `94.140.14.14` | `94.140.15.15` | Network-wide ad & tracker domain blocking |

## How to Apply Custom DNS on Your Router

1. Open your [router settings page](https://routeriphub.com/howto/access-my-router-settings-page/) and navigate to **Internet**, **WAN**, or **Advanced › Network › DNS**. (Some ISP gateways restrict WAN DNS; check **LAN › DHCP Server** primary DNS instead.)
2. Switch DNS selection from *Get Automatically from ISP* to **Use These DNS Servers** (or *Manual*).
3. Type your chosen Primary DNS (such as `1.1.1.1`) and Secondary DNS (`1.0.0.1`). If your router supports **DNS-over-HTTPS (DoH)** or **DNS-over-TLS (DoT)**, enable it to encrypt queries from ISP snooping.
4. Save settings and flush OS DNS caches (`ipconfig /flushdns` on Windows or `sudo dscacheutil -flushcache` on macOS), or test live record responses using our [DNS Propagation Checker](https://routeriphub.com/tools/dns-propagation/).

## FAQs

### Does changing router DNS affect local devices like 192.168.1.1?

No. Local gateway IPs do not rely on external DNS, though if your router firmware uses custom local hostnames like routerlogin.net or tplinkwifi.net, configure custom DNS under the WAN/Internet tab rather than overriding LAN DHCP DNS if local domain interception occurs.

### Why does my ISP router grey out the DNS settings?

Some carrier-supplied gateways (Xfinity xFi, AT&T BGW320) lock WAN DNS fields; in that case configure DNS inside individual devices or attach your own personal router in Bridge/Passthrough mode.

## The Bottom Line

Set Primary and Secondary DNS under your router's WAN or DHCP Server settings to `1.1.1.1`/`1.0.0.1` for speed or `9.9.9.9` for malware filtering, then flush client caches.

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

- [Recommended Public DNS Resolvers](https://routeriphub.com/howto/change-router-dns/#recommended-public-dns-resolvers)
- [How to Apply Custom DNS on Your Ro&hellip;](https://routeriphub.com/howto/change-router-dns/#how-to-apply-custom-dns-on-your-router)
- [Frequently Asked Questions](https://routeriphub.com/howto/change-router-dns/#faqs)
- [The Bottom Line](https://routeriphub.com/howto/change-router-dns/#bottom-line)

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

- [Port Forwarding Guide →](https://routeriphub.com/howto/port-forwarding-gaming-servers/)
- [Guest Wi-Fi Setup →](https://routeriphub.com/howto/guest-wifi-network-setup/)
- [Flush DNS Cache →](https://routeriphub.com/howto/how-to-flush-dns-cache/)

VB

[Vikas Behl](https://routeriphub.com/authors/vikas-behl/) Network Support Engineer • 12+ Yrs

Verified against physical gateway hardware in the **RouterIPHub Engineering Lab**.
