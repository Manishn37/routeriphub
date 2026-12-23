# IPTV Keeps Buffering? Check Your Router First

Canonical HTML: https://routeriphub.com/howto/iptv-keeps-buffering/

Wi-Fi & Mesh 6 min read • [All Setup Guides](https://routeriphub.com/howto/)


[Image: Living room television showing a live football match paused on a buffering spinner.]

If IPTV keeps buffering, try the same live channel on the same TV with an Ethernet cable running directly to your main router. If the picture clears, check the Wi-Fi connection at the TV. If your provider supplied a set-top box, first check which router port the box should use.

A speed test on your phone can look fine while the TV freezes. The phone may be using a different Wi-Fi band or connecting to a different mesh unit. Even the same channel can behave differently on two devices if one player automatically lowers the picture quality.

## Is it a TV app or a box from your internet provider?

The **IPTV/VLAN** setting in your router is for services that require special network settings. Leave it alone until you know how your TV service reaches the screen.

| How you watch | Where to start |
| --- | --- |
| An app on a smart TV, Fire TV, Apple TV or another streaming device | Test the device’s normal internet connection. An app that works over ordinary broadband generally needs no special IPTV port. |
| A box your internet provider connected to a specific router port | Check that cable and the port assignment. Your provider may deliver live TV over a separate network. |
| A provider box that also runs streaming apps | Compare a live channel with an on-demand program. Some boxes receive live channels and on-demand shows in different ways. |

If the trouble started when you replaced the router or moved a provider’s box, [check the assigned port first](https://routeriphub.com/howto/iptv-keeps-buffering/#check-the-port-on-a-provider-supplied-box).

## Test the same live channel over Ethernet

[Image: Blue Ethernet cable connecting a router LAN port directly to a streaming box.]

For the wired test, connect the streaming device directly to the main router.

Pick a channel that’s already freezing. If the player lets you choose picture quality, keep it the same during the comparison. Changing from automatic 4K playback to a lower resolution halfway through makes the result harder to interpret.

1. While the TV is on Wi-Fi, note the channel, the time and roughly how often the picture stops. Try another live channel in the same app.
2. Connect the TV or streaming player directly to a LAN port on the main router. In the device’s network settings, confirm it shows **Wired** or **Ethernet**.
3. Reopen the first channel. Watch long enough to cover the interval when you usually see a freeze. If it usually freezes every ten minutes, a minute of smooth video tells you very little.
4. If the stream improves, switch back to Wi-Fi and see whether the problem returns. That extra check helps rule out a brief improvement in the channel feed.

A cable plugged into a wireless mesh unit still leaves a Wi-Fi connection between that unit and the main router. If that’s your setup, [check the link between mesh units](https://routeriphub.com/howto/mesh-wifi-backhaul-optimization/) before ruling out Wi-Fi.

### What the result tells you

| What you see | Where to look next |
| --- | --- |
| Wired playback is smooth. The freezes return on Wi-Fi. | Test the signal near the TV and the placement of the nearest mesh unit. |
| One channel freezes on two devices. Other channels play normally. | Report the channel and time to the TV service. A problem with that feed is possible. |
| Every channel freezes on one TV. Another device plays the same stream smoothly. | Restart the player, check for app and system updates, then test again. |
| Different apps stall on multiple devices, even over Ethernet. | Pause large transfers and retest. If the problem continues, check the broadband connection. |

If your subscription allows only one stream, stop playback on the TV before opening the same channel on your phone. Keep the phone on home Wi-Fi for this comparison. Using mobile data changes two things at once.

## When the router is in another room

[Image: Streaming stick plugged into an HDMI port behind a wall-mounted television.]

Check Wi-Fi beside the streaming device, not just where you sit.

A streaming stick behind a wall-mounted TV can have a weaker signal than a phone on the sofa. Try the [two-spot Wi-Fi test](https://routeriphub.com/howto/wifi-slow-in-one-room/) with one reading beside the TV and another near the router. Use the same device for both readings.

If you have separate network names, try 5 GHz when the router is nearby. Across several walls, compare it with 2.4 GHz. Keep the connection that plays the same channel consistently. Google’s [Google TV troubleshooting guide](https://support.google.com/googletv/answer/10070482?hl=en) also covers wired connections and system updates.

If a cloud backup starts just as the match begins, pause it for one viewing test. A busy upload can [make other traffic wait](https://routeriphub.com/howto/internet-lags-when-uploading/). If the same problem returns most evenings even with transfers paused, compare [daytime and evening results over Ethernet](https://routeriphub.com/howto/why-is-my-internet-slow-at-night/).

## Check the port on a provider-supplied box

If live channels went blank after a router change but streaming apps still work, check the cable first. If the installer used a designated TV port, reconnect the box to that port.

| Router setting | When it matters |
| --- | --- |
| IPTV port or LAN assignment | Your provider uses a dedicated port for the box. Confirm the port number before moving the cable. |
| VLAN ID | Your provider separates TV from regular internet traffic. Get the correct ID from the provider. |
| IGMP Proxy or IGMP Snooping | Your provider uses multicast to deliver live channels. Ask which options and IGMP version your service requires. |

On supported TP-Link routers, the menu is **Advanced → Network → IPTV/VLAN**. The port numbers and VLAN values in [TP-Link’s IPTV setup example](https://www.tp-link.com/us/support/faq/1538/) illustrate one configuration. Copying those numbers can interrupt an otherwise working internet connection.

If the box runs through a powerline adapter or a separate network switch, temporarily bypass it. Run a cable from the assigned router port straight to the box. If the picture clears, reconnect one device at a time to find where the issue returns.

## Why does live TV buffer when replays work?

A live player has less video available ahead of what you’re watching. Reducing the delay between the broadcast and your screen leaves even less time to absorb a brief interruption. This can be noticeable during live sports.

On YouTube TV, open the three-dot menu during playback and choose **Broadcast Delay → Default**. Google [recommends Default to minimize interruptions](https://support.google.com/youtubetv/answer/7129766?hl=en). Other apps may use different names or offer no control over live delay.

## Frequently asked questions

### Should I buy a faster internet plan for IPTV?

First check what happens on a wired connection with other downloads paused. If the same channel still stalls while other streams play smoothly, a faster plan may change very little. If several devices struggle only when everyone streams together, compare your available speed with your services’ combined requirements.

### What if my TV has no Ethernet port?

If your player supports an Ethernet adapter, use it for the wired test. Otherwise, try the same program on a second device near the TV and then near the router. A location-dependent improvement is a useful clue, although it can’t rule out a fault in the TV itself.

### Should I call my internet provider or the TV service?

Call the TV service first if one channel freezes across devices. If several unrelated services also stall over Ethernet, contact your broadband provider. Give them the channel, local time, device, connection type and what happened when you switched channels. Those details help them check the right part of the connection.

*The menu examples were checked against Google and TP-Link documentation on December 23, 2026. The viewing comparisons are tests you can run at home.*

VB

Site Owner [Vikas Behl](https://routeriphub.com/authors/vikas-behl/) 12+ Yrs Exp

Senior Technical Support & Network Engineer

Sources Google and TP-Link support documentation

Updated Dec 23, 2026

### Default Gateway Directories & Subnets

Access login sheets and diagnostic consoles for major RFC 1918 private gateway subnets:

[192.168.1.1 Gateway Hub →](https://routeriphub.com/ip/192-168-1-1/)[192.168.0.1 Gateway Hub →](https://routeriphub.com/ip/192-168-0-1/)[10.0.0.1 Gateway Hub →](https://routeriphub.com/ip/10-0-0-1/)[192.168.1.254 Gateway Hub →](https://routeriphub.com/ip/192-168-1-254/)[All Gateway IPs Directory →](https://routeriphub.com/ip/)

### Router Manufacturer Portals

Browse factory default credentials, setup guides, and model databases by brand:

[Netgear Routers →](https://routeriphub.com/brands/netgear/)[TP-Link Routers →](https://routeriphub.com/brands/tp-link/)[ASUS Routers →](https://routeriphub.com/brands/asus/)[Linksys Routers →](https://routeriphub.com/brands/linksys/)[Cisco Routers →](https://routeriphub.com/brands/cisco/)[D-Link Routers →](https://routeriphub.com/brands/d-link/)[All Brand Hubs →](https://routeriphub.com/brands/)

### Free Networking Diagnostics & Tools

[Auto-Detect Gateway →](https://routeriphub.com/tools/detect-gateway/)[Subnet Calculator →](https://routeriphub.com/tools/subnet-calculator/)[Wi-Fi QR Code Generator →](https://routeriphub.com/tools/wifi-qr-code/)[Find Router IP →](https://routeriphub.com/find-router-ip/)

### Table of Contents

- [Is it a TV app or a box from your internet provider?](https://routeriphub.com/howto/iptv-keeps-buffering/#is-it-a-tv-app-or-a-box-from-your-internet-provider)
- [Test the same live channel over Ethernet](https://routeriphub.com/howto/iptv-keeps-buffering/#test-the-same-live-channel-over-ethernet)
- [When the router is in another room](https://routeriphub.com/howto/iptv-keeps-buffering/#when-the-router-is-in-another-room)
- [Check the port on a provider-supplied box](https://routeriphub.com/howto/iptv-keeps-buffering/#check-the-port-on-a-provider-supplied-box)
- [Why does live TV buffer when replays work?](https://routeriphub.com/howto/iptv-keeps-buffering/#why-does-live-tv-buffer-when-replays-work)
- [Frequently asked questions](https://routeriphub.com/howto/iptv-keeps-buffering/#frequently-asked-questions)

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

- [Why Your Router Keeps Restarting →](https://routeriphub.com/howto/router-keeps-restarting/)
- [ASUS Router App Not Working →](https://routeriphub.com/howto/asus-router-app-not-working/)
- [ASUS Router Speedtest →](https://routeriphub.com/howto/asus-router-speedtest-not-working/)
