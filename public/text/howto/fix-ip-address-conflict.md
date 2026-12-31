# How to Fix an IP Address Conflict on Your Home Network

Canonical HTML: https://routeriphub.com/howto/fix-ip-address-conflict/

Troubleshooting 5 min read • [All Setup Guides](https://routeriphub.com/howto/)


If two devices claim the same local IP address, first check whether either has a manually entered address. If that device doesn’t need a fixed IP, return it to automatic addressing so it can request a lease from your router. Check both devices while they’re online together to confirm the conflict has cleared.

[Image: Home office with printer, laptop and router and person reading a network report]

Two devices can conflict when both claim one IPv4 address on the same network.

## Why does it happen when the printer wakes up?

A printer set manually to `192.168.1.40` can work for months. While it’s switched off, your router may offer that same address to a laptop. The trouble starts when the printer comes back and both devices try to use it.

Check the printer’s own network report as well as the router’s DHCP list. A device with a manual IP may never have requested a lease, so you could miss it by looking at the lease table alone.

| Device in this example | Before | After moving the printer to DHCP |
| --- | --- | --- |
| Laptop | `192.168.1.40` automatic | `192.168.1.40` |
| Printer | `192.168.1.40` manual | `192.168.1.53` |
| Router | [192.168.1.1](https://routeriphub.com/ip/192-168-1-1/) | Unchanged |

The new printer address is an example. Let your router choose a free one. If software still points to the old number, [update the printer connection](https://routeriphub.com/howto/hp-printer-offline-after-router-change/) after the conflict clears.

[Image: Fictional printer network report showing manual IPv4 address 192.168.1.40]

Read the printer’s own IP assignment as well as the router client list.

## Check whether you really have a duplicate

| What matches | Is it a conflict? |
| --- | --- |
| Two active devices on the same home LAN report the same IPv4 address | Yes, if they’re using it at the same time. |
| Both devices show the same default gateway | That’s expected on a typical home network. |
| A public IP lookup shows the same result on two phones | They may share the same internet connection. |
| Two historical leases show the same address on different dates | The router can reuse an address after a lease ends. |

## Request a new address

Record any custom IP, subnet, gateway and DNS settings before editing them. If a work administrator manages the device, ask them before replacing a manual configuration.

1. Start with the device you can safely change. On a printer, look under **Network → IPv4** for **Automatic** or **DHCP**.
2. On a computer, use the steps below. If the connection already uses DHCP, leave it enabled.
3. Reconnect the affected device. Open its network details again and compare the IPv4 address with the other device’s address.
4. Repeat the task that failed while both are active. For the printer example, open a new website on the laptop while sending a test page.

| Computer | What to open |
| --- | --- |
| Windows 11 | **Settings → Network & internet → Wi-Fi → Manage known networks**. Select your network, then **IP assignment → Edit → Automatic (DHCP) → Save**. For a cable, select the active Ethernet network instead. |
| Mac | **System Settings → Network → active connection → Details → TCP/IP**. If the address was set manually and should be automatic, set **Configure IPv4** to **Using DHCP**. If it already uses DHCP, click **Renew DHCP Lease** instead. Click **OK**. |

Renewing a lease can return the same IP address. Check the actual address on both devices rather than assuming a renewal has fixed the conflict.

[Image: Mac laptop showing a TCP/IP settings panel with Configure IPv4 Using DHCP]

When appropriate for an unmanaged Mac, replace an unnecessary manual IP with Using DHCP.

### Why does the conflict keep returning?

Check for a second router handing out addresses on the same LAN, especially after installing a spare router. If it’s only extending coverage, review the [access point setup](https://routeriphub.com/howto/two-routers-access-point-mode/). Don’t disable DHCP on the only router issuing addresses.

For a printer that needs a predictable IP, [reserve its working address on the main router](https://routeriphub.com/howto/reserve-ip-address-on-router/) and leave the printer on automatic. Verify that the reservation uses the printer’s active network connection.

## Sources

[Microsoft IP assignment settings](https://support.microsoft.com/en-us/windows/experience/connectivity-networking/essential-network-settings-and-tasks-in-windows) · [Apple TCP/IP settings](https://support.apple.com/guide/mac-help/mh14129/mac) · [Apple DHCP lease renewal](https://support.apple.com/en-us/guide/mac-help/mchlp1545/mac) · [Apple IP conflict help](https://support.apple.com/en-in/guide/mac-help/mh27606/27/mac/27) · [Google DHCP reservations](https://support.google.com/googlehome/answer/6274660?hl=en) · [Apple DHCP server recommendations](https://support.apple.com/en-us/102766)

No hands-on hardware test results are claimed.

VB

Site Owner [Vikas Behl](https://routeriphub.com/authors/vikas-behl/) 12+ Yrs Exp

Senior Technical Support & Network Engineer

Sources Apple, Microsoft and TP-Link address configuration documentation

Updated Dec 31, 2026

### Default Gateway Directories & Subnets

Access login sheets and diagnostic consoles for major RFC 1918 private gateway subnets:

[192.168.1.1 Gateway Hub →](https://routeriphub.com/ip/192-168-1-1/)[192.168.0.1 Gateway Hub →](https://routeriphub.com/ip/192-168-0-1/)[10.0.0.1 Gateway Hub →](https://routeriphub.com/ip/10-0-0-1/)[192.168.1.254 Gateway Hub →](https://routeriphub.com/ip/192-168-1-254/)[All Gateway IPs Directory →](https://routeriphub.com/ip/)

### Router Manufacturer Portals

Browse factory default credentials, setup guides, and model databases by brand:

[Netgear Routers →](https://routeriphub.com/brands/netgear/)[TP-Link Routers →](https://routeriphub.com/brands/tp-link/)[ASUS Routers →](https://routeriphub.com/brands/asus/)[Linksys Routers →](https://routeriphub.com/brands/linksys/)[Cisco Routers →](https://routeriphub.com/brands/cisco/)[D-Link Routers →](https://routeriphub.com/brands/d-link/)[All Brand Hubs →](https://routeriphub.com/brands/)

### Free Networking Diagnostics & Tools

[Auto-Detect Gateway →](https://routeriphub.com/tools/detect-gateway/)[Subnet Calculator →](https://routeriphub.com/tools/subnet-calculator/)[Wi-Fi QR Code Generator →](https://routeriphub.com/tools/wifi-qr-code/)[Find Router IP →](https://routeriphub.com/find-router-ip/)

### Table of Contents

- [Why does it happen when the printer wakes up?](https://routeriphub.com/howto/fix-ip-address-conflict/#why-does-it-happen-when-the-printer-wakes-up)
- [Check whether you really have a duplicate](https://routeriphub.com/howto/fix-ip-address-conflict/#check-whether-you-really-have-a-duplicate)
- [Request a new address](https://routeriphub.com/howto/fix-ip-address-conflict/#request-a-new-address)
- [Sources](https://routeriphub.com/howto/fix-ip-address-conflict/#sources)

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

- [How to Run a Bell Home Hub Speed Test →](https://routeriphub.com/howto/bell-home-hub-speed-test/)
- [TP-Link Powerline Not Pairing →](https://routeriphub.com/howto/tp-link-powerline-adapters-not-pairing/)
- [Fix Jio AirFiber Internet →](https://routeriphub.com/howto/jio-airfiber-connected-no-internet/)
