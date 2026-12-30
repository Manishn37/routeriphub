# Wi-Fi Connected but No Internet: Windows 11 Fixes

Canonical HTML: https://routeriphub.com/howto/wifi-connected-no-internet-windows/

Wi-Fi & Mesh 7 min read • [All Setup Guides](https://routeriphub.com/howto/)


[Image: Person working on a laptop beside a Wi-Fi router at a wooden desk.]

**Quick answer:** Try two unrelated websites on a phone connected to the same Wi-Fi, with mobile data off. If they load on the phone but not on your Windows 11 PC, check the PC’s gateway, then test a public IP and DNS. If neither device can browse, try Ethernet before changing Windows settings.

Start with the checks below. Leave the router’s reset button alone, and save Windows Network reset for last. If only one client fails on a Deco system, check [Deco device-specific Wi-Fi settings](https://routeriphub.com/howto/one-device-wont-connect-deco-wifi/).

## What does “No internet, secured” mean?

Windows has joined a protected Wi-Fi network, but its internet check hasn’t passed. The PC can still be connected to the router while the router has lost its upstream connection. A guest network waiting for sign-in or a work proxy blocking the Windows check can show the same warning, so see whether two unrelated websites actually fail.

### Quick triage reference

| What You See | What to Check Next |
| --- | --- |
| Phone works on the same Wi-Fi; PC does not. | Start with [the PC’s address and gateway](https://routeriphub.com/howto/wifi-connected-no-internet-windows/#check-gateway). |
| Phone fails on Wi-Fi but works on mobile data. | [Test Ethernet on the main router](https://routeriphub.com/howto/wifi-connected-no-internet-windows/#all-devices-offline) before calling the provider. |
| Wi-Fi IPv4 starts with `169.254.` and has no IPv4 gateway. | Start with the local address lease. Check the address lease first if browsing also fails. IPv6 may still work. |
| A numeric IP accepts TCP on port 443, but DNS queries time out. | [Compare DNS resolvers](https://routeriphub.com/howto/wifi-connected-no-internet-windows/#check-dns) before touching Windows network reset. |
| Two websites work despite the warning icon. | [Check for a captive portal or a blocked Windows probe](https://routeriphub.com/howto/wifi-connected-no-internet-windows/#status-only). |

## 1. Check whether the PC can reach its router

Open **Windows Terminal** and choose a **PowerShell** tab. Run [`ipconfig`](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/ipconfig). Read the section for your active Wi-Fi adapter; ignore adapter blocks marked disconnected and don’t use the gateway from an Ethernet or VPN adapter.

```
ipconfig
```

- **`169.254.x.x` with no IPv4 default gateway:** On a network that uses DHCP, this combination usually means Windows didn’t obtain an IPv4 lease. It doesn’t rule out usable IPv6. If websites still load, don’t assume the entire connection is down or set a static address to get rid of the warning. Rejoin the right Wi-Fi near the main router. If the network uses automatic addressing, try `ipconfig /renew "Wi-Fi"` (replace `Wi-Fi` with your adapter name if different). **Verify:** Run `ipconfig` again. The Wi-Fi adapter should show an IPv4 address outside `169.254.x.x` and a populated IPv4 Default Gateway. If either is missing and browsing still fails, compare another device on the same network before changing anything else.
- **A local IPv4 address and a gateway:** Ping the listed gateway. The example below uses `192.168.1.1`; substitute the address Windows actually shows.

```
ping -n 4 192.168.1.1
```

Replies confirm that this PC can reach the router over the local network. A timeout alone doesn’t prove your Wi-Fi is broken; a router can ignore pings. Try the usual local management page on a router you own. Enter the actual gateway in the browser’s address bar, not the search field. Confirm you see the expected router login or status page before entering credentials. If that also fails, see whether another device can reach it from the same Wi-Fi.

If reconnecting doesn’t help and only this PC is affected, save the Wi-Fi password, then open **Settings → Network & internet → Wi-Fi → Manage known networks**. Forget the network and rejoin it. **Verify:** Confirm Windows shows **Connected** on the intended network. Rerun `ipconfig` to check the Wi-Fi IPv4 address and Default Gateway, then retry the gateway test.

## 2. Test an internet address without DNS

Run the following [PowerShell connectivity test](https://learn.microsoft.com/en-us/powershell/module/nettcpip/test-netconnection). It opens a TCP connection to [Cloudflare’s public resolver on port 443](https://developers.cloudflare.com/1.1.1.1/encryption/dns-over-https/) using its numeric address. It doesn’t perform a DNS query or prove your browser can load a page.

```
Test-NetConnection 1.1.1.1 -Port 443
```

### Verify the test actually used Wi-Fi

On a PC with more than one connection, list the physical adapters first. Compare the wireless adapter’s `Name` with the TCP test’s `InterfaceAlias`. A laptop may use a label such as `Wi-Fi 2`. If the TCP result omits the adapter details, add `-InformationLevel Detailed` to the command.

```
Get-NetAdapter -Physical | Format-Table Name, InterfaceDescription, Status
```

If the result shows Ethernet or a VPN path, it doesn’t confirm Wi-Fi. On a personal device, unplug Ethernet and temporarily disconnect a personal VPN if it’s safe to do so. Repeat the TCP test, confirm the wireless `InterfaceAlias` and compare the reported `SourceAddress` with the Wi-Fi IPv4 address from `ipconfig`. Reconnect the VPN afterward. Leave managed VPN settings alone.

`-InterfaceAlias` isn’t an input to this TCP test. Microsoft documents `-ConstrainInterface` for [route diagnostics](https://learn.microsoft.com/en-us/powershell/module/nettcpip/test-netconnection?view=windowsserver2025-ps), a separate mode that can’t be combined with `-Port`.

- **`TcpTestSucceeded : True`:** This PC reached at least one internet endpoint over IPv4. Interpret that success only for the adapter shown in `InterfaceAlias`.
- **`TcpTestSucceeded : False`:** This endpoint didn’t respond over that path. It could be blocked on a managed or captive network, so treat a failed test as a clue. On home Wi-Fi, compare another device or a wired connection. If normal browsing works, don’t troubleshoot based on a single failed TCP test. If it fails, compare the PC on a trusted phone hotspot that you’ve confirmed has mobile internet. Note that the hotspot test may use mobile data.

| What the comparison shows | Where to look next |
| --- | --- |
| PC works on the hotspot; another device works on home Wi-Fi. | Inspect the PC’s saved home network and DHCP lease. The PC can still connect on a different network. |
| PC fails on both, but other devices browse on those networks. | Focus on the PC. Start with Get Help and check whether the issue affects every app or only the browser. |
| Other devices also fail at home; the PC works on the hotspot. | Test the main router over Ethernet before troubleshooting the PC further. |

## 3. Compare DNS without changing any settings

On your own home network, look up the same public name twice. The first [`nslookup`](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/nslookup) uses the default DNS server shown in its output. The second queries Cloudflare at `1.1.1.1` for that lookup only. Skip the second query on a managed network that requires its own DNS.

```
nslookup www.microsoft.com
nslookup www.microsoft.com 1.1.1.1
```

**Example:** The TCP test passes, the first lookup repeatedly reports `DNS request timed out`, and the second returns addresses. That points to the configured resolver or the path to it. Check the `Server` and `Address` lines before making a change; `Server: Unknown` alone isn’t a DNS failure if the requested name resolves.

If the PC has an old manual DNS entry and your home network normally supplies DNS automatically, restore **Automatic (DHCP)** under **DNS server assignment** in the Wi-Fi network’s properties. Retest the first lookup. If several devices fail through the same router-provided resolver, check the router’s DNS settings or ask the provider before changing every device.

If both queries resolve but only your browser fails, try another browser or app. A browser’s Secure DNS can use a different resolver from the one shown by the command. Extensions, proxies, or VPNs can also affect one app differently. Start by comparing browsers, rather than changing the router’s DNS for everyone. If the second lookup times out, the network may block direct public DNS; that result alone doesn’t justify changing the resolver.

## If every device is offline, try Ethernet before calling the ISP

Plug a computer into a **LAN** port on the main router, switch Wi-Fi off on that computer, and try two websites. If they load, the router still has an internet path. Reconnect close to the main router and, if your router or app shows the connected mesh node, confirm you’re testing the main unit instead of the extender that keeps dropping.

If Ethernet fails too, use mobile data to check the provider’s outage page. On your router, look for the Internet or WAN status, and check the WAN cable if you have a separate modem or fiber ONT. A private WAN address can be normal behind another router or on a provider’s shared network. A WAN status of disconnected, or no WAN address on a connection that normally has one, is stronger evidence.

Restart the equipment using the provider’s instructions. With a separate modem and router, power on the modem first. **Verify:** Wait for the modem’s Online/Internet indicator to reach its normal steady state, as described by the provider, before powering the router back on. Once the router reports its WAN connection is up, retry the same two websites from Ethernet and Wi-Fi. If both connections still fail, give support the outage start time, the wired-test result, and the WAN status. Don’t factory-reset the equipment.

## If websites work but Windows still says “No internet”

Check for a sign-in or terms page on hotel or public Wi-Fi. Use the network name and sign-in instructions provided by the venue. Otherwise, test another browser and a couple of unrelated sites; if they work, the warning may reflect a failed [Windows connectivity probe](https://learn.microsoft.com/en-us/windows-server/networking/ncsi/ncsi-troubleshooting-guide) instead of an outage.

On a work or school PC, send the result to IT. Don’t disable the probe or bypass security controls to clear an icon. On a personal PC that fails on several known-good networks, use **Get Help** and the Windows network troubleshooter. Save [Network reset](https://support.microsoft.com/en-us/windows/experience/connectivity-networking/fix-wi-fi-connection-issues-in-windows) for last. The Windows 11 path is **Settings → Network & internet → Advanced network settings → Network reset**. It reinstalls network adapters and restores their defaults. Have the Wi-Fi password handy, and check what you need to reconnect a VPN or rebuild a virtual switch before proceeding. It doesn’t reset your router.

Related guides: [Find your router’s IP address](https://routeriphub.com/find-router-ip/) · [Troubleshoot Wi-Fi on Android or iPhone](https://routeriphub.com/howto/wifi-connected-no-internet-android-iphone/).

## FAQs

### Why does my phone have internet when my Windows 11 PC doesn’t?

If mobile data is off and your phone can load two websites on the same Wi-Fi, the router’s internet connection is working for that phone. On the PC, check its Wi-Fi address and gateway first. If those are fine, check which adapter Windows used and whether DNS resolves.

### Does a 169.254 address mean my internet provider is down?

On a network that uses DHCP, a 169.254 IPv4 address usually points to a missing IPv4 lease on the local network. A home router can still give out local addresses during an ISP outage, and some networks can still carry IPv6 traffic despite an IPv4 problem. Rejoin Wi-Fi near the main router and compare the PC’s default gateway and address with another connected device.

### Will switching to 1.1.1.1 fix Wi-Fi with no internet?

It can help when the PC can reach an internet IP but its configured DNS resolver fails. Compare answers from both resolvers first. A different DNS server won’t give the PC a missing gateway, restore a lost broadband connection, or complete a hotel Wi-Fi sign-in.

## The Bottom Line

Verify the local gateway before testing a public IP. A successful TCP test followed by repeated lookup failures makes DNS a good next check. One failed endpoint alone isn’t enough to call it an outage. If two devices and a wired connection all fail, check WAN status and give your provider those results.

VB

Site Owner [Vikas Behl](https://routeriphub.com/authors/vikas-behl/) 12+ Yrs Exp

Senior Technical Support & Network Engineer

Sources Microsoft Support, Microsoft Learn, and Cloudflare documentation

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

- [What does “No internet, secured” m&hellip;](https://routeriphub.com/howto/wifi-connected-no-internet-windows/#quick-diagnostic-table)
- [1. Check whether the PC can reach&hellip;](https://routeriphub.com/howto/wifi-connected-no-internet-windows/#check-gateway)
- [2. Test an internet address withou&hellip;](https://routeriphub.com/howto/wifi-connected-no-internet-windows/#check-internet-route)
- [3. Compare DNS without changing an&hellip;](https://routeriphub.com/howto/wifi-connected-no-internet-windows/#check-dns)
- [If every device is offline, try Et&hellip;](https://routeriphub.com/howto/wifi-connected-no-internet-windows/#all-devices-offline)
- [If websites work but Windows still&hellip;](https://routeriphub.com/howto/wifi-connected-no-internet-windows/#status-only)
- [Frequently Asked Questions](https://routeriphub.com/howto/wifi-connected-no-internet-windows/#faqs)
- [The Bottom Line](https://routeriphub.com/howto/wifi-connected-no-internet-windows/#bottom-line)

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

- [Install a WiFi Extender →](https://routeriphub.com/howto/install-wifi-extender/)
- [Change Tenda WiFi Password →](https://routeriphub.com/howto/change-tenda-wifi-password-without-previous-password/)
- [Change Wi-Fi Password →](https://routeriphub.com/howto/change-wifi-password/)
