# How to Change Router DNS Settings

Canonical HTML: https://routeriphub.com/howto/change-router-dns/

Security & DNS 4 min read • [All Setup Guides](https://routeriphub.com/howto/)


To change router DNS, open the router’s settings and look for DNS under **Internet/WAN** or **LAN/DHCP**. The first changes the resolver the router uses upstream; the second can tell clients which resolver to use directly. Save your current settings first, change one setting, then test a device on your network.

## Recommended Public DNS Resolvers

Use both addresses from one provider and one filtering option. A device might use the second address even if the first is reachable. Mixing a filtering resolver with an unfiltered one makes the result inconsistent.

| Resolver | IPv4 pair | Why you might choose it |
| --- | --- | --- |
| Cloudflare standard | `1.1.1.1`, `1.0.0.1` | Unfiltered public DNS. Cloudflare’s Families options use different addresses. |
| Google Public DNS | `8.8.8.8`, `8.8.4.4` | General-purpose public DNS with DNSSEC validation. |
| Quad9 recommended | `9.9.9.9`, `149.112.112.112` | Blocks domains that Quad9’s threat feeds classify as malicious. |
| AdGuard DNS default | `94.140.14.14`, `94.140.15.15` | Blocks some ad and tracker domains. It won’t block everything or remove ads that share an address with content you use. |

There isn’t a fastest option for every network. DNS can affect how quickly a name lookup finishes, but it doesn’t raise the speed of your internet plan or fix weak Wi-Fi. A filtering resolver may also block a site or service you expect to use. For a first comparison, test on one device before changing settings for everyone.

On a network that uses both IPv4 and IPv6, your clients can learn IPv6 DNS separately. Use the resolver’s documented IPv6 pair if your router offers a corresponding setting, rather than putting an IPv4 address into an IPv6 field. Don’t turn off IPv6 just to make the test fit. [Google Public DNS setup documentation](https://developers.google.com/speed/public-dns/docs/using) shows how settings differ by device and IP version.

## How to Apply Custom DNS on Your Router

### 1. Choose whether to change the router or one device

If only one phone or browser has a problem, first check that device. A router change is useful when you administer the network and want a common setting for devices that use automatic DNS. If the whole network went offline suddenly, [check the connection first](https://routeriphub.com/howto/wifi-connected-no-internet-android-iphone/). A new resolver won’t restore a disconnected line.

### 2. Find the right DNS controls

Open the [router settings page](https://routeriphub.com/howto/access-my-router-settings-page/) from your own network. Confirm you reached the expected router before signing in. If your router actually uses [192.168.1.1](https://routeriphub.com/ip/192-168-1-1/), open that address directly; otherwise use the address shown on your device. Record the current DNS mode and addresses, or save a private copy of the relevant settings. Then check the model instructions. [TP-Link’s DNS guide](https://www.tp-link.com/us/support/faq/1712/) separates its wireless-router Internet setting from DHCP settings on its DSL modem routers.

| Setting | What it can change | What you might see on a client |
| --- | --- | --- |
| Internet/WAN DNS | The router’s upstream resolver, if it provides DNS to clients. | The client may still show the router’s LAN address as DNS. That can be normal if the router forwards lookups. |
| LAN/DHCP DNS | The DNS servers handed to clients as they receive or renew a lease. | A client set to automatic DNS may show the provider’s IP addresses after reconnecting. |
| Device or browser DNS | Resolver for that device or browser, according to its own settings. | The client or app may continue using its custom DNS, even after a router change. |

If your printer or server uses a private hostname, keep local name resolution in mind. Pointing clients straight to public DNS can stop names supplied by the router or network from resolving. Test any local service you depend on before rolling the change out.

### 3. Enter the pair and apply

Choose manual DNS in the **DNS** control, enter both addresses and save. Don’t switch the whole WAN connection to static IP just to make DNS fields editable. Address fields take numbers; an encrypted DNS feature may instead ask for a hostname or HTTPS endpoint. Use it only if your router and chosen resolver support the same protocol. Typing a public resolver’s IP into a regular DNS field doesn’t encrypt the connection.

### 4. Verify from one client

Reconnect one device that uses automatic network settings or renew its lease as the device maker recommends. Check its DNS setting, then open two unrelated websites. If you changed WAN DNS and the client still lists the router, check the upstream DNS value in the router rather than treating that display as a failure. A manual lookup against a specific server checks that server; it doesn’t prove the browser is using it.

Browser Secure DNS, a VPN, or a per-device DNS profile can override the router setting. Compare the app or device you actually use. If one website still opens an outdated address, the [DNS cache guide](https://routeriphub.com/howto/how-to-flush-dns-cache/) explains when clearing a local cache helps. There’s no need to flush every device automatically.

### 5. Roll back if normal sites stop loading

Return the setting to its previous automatic or custom value, save, and reconnect the test device. If a local hostname broke after a LAN/DHCP edit, restore the previous DHCP DNS setting first. Check how the provider supplies DNS if your gateway does not expose the setting. Don’t factory-reset the router or change how the gateway connects just to undo a DNS edit.

## FAQs

### Does changing router DNS affect local devices like 192.168.1.1?

A numeric IP such as 192.168.1.1 doesn’t need a DNS lookup. A local device name can still depend on the router or a local DNS server. Test names and network services you use before applying public DNS to all clients.

### Why does my ISP router grey out the DNS settings?

Some provider-managed gateways restrict those controls. Check the model’s documentation or ask the provider whether the setting is available. If you only need a different resolver on one device you manage, try the device’s settings rather than changing the gateway’s operating mode.

## The Bottom Line

Choose whether the router or the devices should make lookups, enter one matching resolver pair, and test. Write down the old setting so you can undo the change if public sites or local device names stop working.

VB

Site Owner [Vikas Behl](https://routeriphub.com/authors/vikas-behl/) 12+ Yrs Exp

Senior Technical Support & Network Engineer

Sources TP-Link and official Cloudflare, Google, Quad9 and AdGuard resolver documentation

Updated Dec 18, 2026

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

Router settings and DNS addresses checked against vendor and resolver documentation.
