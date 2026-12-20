# Ethernet Stuck at 100 Mbps? Check Your Link Speed

Canonical HTML: https://routeriphub.com/howto/ethernet-stuck-at-100-mbps/

Wi-Fi & Mesh 4 min read • [All Setup Guides](https://routeriphub.com/howto/)


[Image: A blue Ethernet cable plugged into a router LAN port.]

If your computer keeps testing around 95 Mbps on a 500 Mbps plan, check its Ethernet link speed before calling your internet provider. A reading of 100 Mbps points to a limit on that local wired connection. A reading of 1 Gbps rules out that particular link, so check the rest of the path next.

## First, make sure the test is using Ethernet

Plug the computer into a LAN port on the main router. A short, known-good Cat 5e or Cat 6 cable is useful here because you can temporarily leave out any wall jack, powerline adapter or switch. Leave the router’s internet cable connected. Turn off Wi-Fi on the computer for this test and check that it can still reach the internet. If it can’t, fix the wired connection before comparing download speeds.

Use the same speed-test server for both runs if you have a choice, and pause big downloads you control. Restore Wi-Fi when finished.

## Find the link speed in Windows 11

Open **Settings → Network & internet → Ethernet**. On newer Windows 11 builds, look for **Link speed (Receive/Transmit)** in the Ethernet details. If you can’t find it there, press **Windows + R**, enter `ncpa.cpl`, press Enter, and double-click the connected **Ethernet** adapter. Look for **Speed** in the status window. If you see multiple Ethernet adapters, disconnect and reconnect the test cable to identify the active one.

[Image: Windows Ethernet settings showing 100 Mbps receive and transmit link speed.]

Example screen: the link speed is 100 Mbps in each direction.

A number such as **100 Mbps** or **1.0 Gbps** tells you what the computer negotiated with the device on the other end of the cable. It’s not the speed you bought from your internet provider. The speed test is usually below the link rate because some capacity goes to carrying the traffic itself. That’s why a result around 95 Mbps is a useful clue, not proof on its own.

| Link speed and result | What to check next |
| --- | --- |
| 100 Mbps, with tests around 95 Mbps | Replace the cable, then try another gigabit-capable LAN port. Check the link speed after each change. |
| 1 Gbps or more, but tests still near 95 Mbps | The computer’s wired link is not capped at 100 Mbps. Check the router’s internet-facing link and any equipment between the router and the provider. |
| Direct connection is fast, but your usual path is slow | Reconnect the wall jack, switch or adapter one at a time. The first change that brings back the slow result narrows the search. |

## Check link speed on macOS or Linux

- **macOS:** With Wi-Fi off for the test, run `route -n get default` in Terminal. Note the `interface:` value, then run `ifconfig en0`, replacing `en0` with that value. On an active wired interface, the `media:` line can show `100baseTX` (100 Mbps) or `1000baseT` (1 Gbps).
- **Linux:** With Wi-Fi off, run `ip route show default` and note the interface after `dev`. If it’s your physical Ethernet interface, run `ethtool enp3s0`, replacing `enp3s0` with that interface. Look for `Speed: 100Mb/s` or `Speed: 1000Mb/s`. You may need to install `ethtool` first.

The gateway value identifies the router, not the link speed. If the default route points to a VPN or virtual interface, identify the physical wired adapter instead. If the adapter doesn’t report a rate, check the port status on the device at the other end of the cable, if it has that option.

## Change one thing at a time

1. **Try a cable you know has reached gigabit speeds before.** Keep the same router port. If the reading rises to **1.0 Gbps**, repeat the speed test. The original cable or its connection was a likely cause. Take a look at both plugs and the wall jack if there is one. A loose plug or damaged contact can prevent a gigabit link from coming up. If it works with a short cable directly to the router but drops to 100 Mbps at the wall jack, focus on the jack or the cable run through the wall.
2. **Try another LAN port.** Check the specs for both the router port and the computer’s Ethernet or USB adapter. Some equipment supports only 100 Mbps. A new cable can’t turn a 100 Mbps port into a gigabit one. Leave **Speed & Duplex** on **Auto Negotiation** if your adapter exposes that setting. The two ports need to agree on a rate. Forcing gigabit won’t fix a damaged cable or a port limited to 100 Mbps, and it can leave you without a link.
3. **If the computer shows 1 Gbps but the test is still slow, check upstream.** If your router shows the negotiated WAN speed, check that it’s faster than 100 Mbps. A gigabit link from the computer to the router doesn’t prove the router has a gigabit link to your modem or fiber box.

## When to contact your internet provider

If the computer and router’s relevant links are faster than 100 Mbps, run a second wired test at a different time or on another device if available. Tell the provider your plan speed, the download test results, when you tested and whether you were wired directly to the main router. Don’t factory-reset a working router just to diagnose a speed ceiling.

If wired speeds are normal but wireless speeds are low, use the [Wi-Fi troubleshooting guides](https://routeriphub.com/howto/) to isolate the wireless side. If you need to find your router’s settings first, start with the [router IP directory](https://routeriphub.com/ip/).

**Sources:** [Microsoft’s Ethernet troubleshooting](https://support.microsoft.com/en-au/windows/experience/connectivity-networking/fix-ethernet-connection-problems-in-windows) and [TP-Link’s guide to router port and link speeds](https://www.tp-link.com/us/support/faq/2435/).

VB

Site Owner [Vikas Behl](https://routeriphub.com/authors/vikas-behl/) 12+ Yrs Exp

Senior Technical Support & Network Engineer

Sources Microsoft Support and TP-Link documentation

Updated Dec 21, 2026

### Default Gateway Directories & Subnets

Access login sheets and diagnostic consoles for major RFC 1918 private gateway subnets:

[192.168.1.1 Gateway Hub →](https://routeriphub.com/ip/192-168-1-1/)[192.168.0.1 Gateway Hub →](https://routeriphub.com/ip/192-168-0-1/)[10.0.0.1 Gateway Hub →](https://routeriphub.com/ip/10-0-0-1/)[192.168.1.254 Gateway Hub →](https://routeriphub.com/ip/192-168-1-254/)[All Gateway IPs Directory →](https://routeriphub.com/ip/)

### Router Manufacturer Portals

Browse factory default credentials, setup guides, and model databases by brand:

[Netgear Routers →](https://routeriphub.com/brands/netgear/)[TP-Link Routers →](https://routeriphub.com/brands/tp-link/)[ASUS Routers →](https://routeriphub.com/brands/asus/)[Linksys Routers →](https://routeriphub.com/brands/linksys/)[Cisco Routers →](https://routeriphub.com/brands/cisco/)[D-Link Routers →](https://routeriphub.com/brands/d-link/)[All Brand Hubs →](https://routeriphub.com/brands/)

### Free Networking Diagnostics & Tools

[Auto-Detect Gateway →](https://routeriphub.com/tools/detect-gateway/)[Subnet Calculator →](https://routeriphub.com/tools/subnet-calculator/)[Wi-Fi QR Code Generator →](https://routeriphub.com/tools/wifi-qr-code/)[Find Router IP →](https://routeriphub.com/find-router-ip/)

### Table of Contents

- [First, make sure the test is using&hellip;](https://routeriphub.com/howto/ethernet-stuck-at-100-mbps/#first-make-sure-the-test-is-using-ethernet)
- [Find the link speed in Windows 11](https://routeriphub.com/howto/ethernet-stuck-at-100-mbps/#find-the-link-speed-in-windows-11)
- [Check link speed on macOS or Linux](https://routeriphub.com/howto/ethernet-stuck-at-100-mbps/#check-link-speed-on-macos-or-linux)
- [Change one thing at a time](https://routeriphub.com/howto/ethernet-stuck-at-100-mbps/#change-one-thing-at-a-time)
- [When to contact your internet prov&hellip;](https://routeriphub.com/howto/ethernet-stuck-at-100-mbps/#when-to-contact-your-internet-provider)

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

- [Beryl AX Hotel Wi-Fi Login →](https://routeriphub.com/howto/gl-inet-beryl-ax-192-168-8-1-hotel-wifi/)
- [TP-Link Deco Red Light →](https://routeriphub.com/howto/tp-link-deco-red-light/)
- [Smart Plug 2.4 GHz Wi-Fi →](https://routeriphub.com/howto/smart-plug-wont-connect-2-4-ghz-wifi/)
