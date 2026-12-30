# TP-Link Deco Slow Speed? Find the Bottleneck First

Canonical HTML: https://routeriphub.com/howto/tp-link-deco-slow-speed/

Wi-Fi & Mesh 8 min read • [All Setup Guides](https://routeriphub.com/howto/)


Quick Answer

To find out why your TP-Link Deco is slow, compare a wired test at the main Deco with Wi-Fi tests beside it and in the slow room. Keep the test device and server the same where possible. The first consistent drop points to the link worth checking before buying new equipment.

[Image: A white mesh node with a yellow Ethernet lead connected to a laptop]

Start with a wired test at the main Deco. The illustration shows the test connection, not a particular speed result.

## Why does the Deco app say 900 Mbps when my phone gets 90?

On supported models and main-unit hardware/firmware versions, **Test Internet Speed** in the Deco app measures the internet connection reaching the main unit. Your phone has another link to cross. If you’re upstairs, the connection between the main unit and the satellite is part of the trip too.

[TP-Link explains what its built-in test measures](https://www.tp-link.com/us/support/faq/1462/). If your model doesn’t have that button, a laptop plugged into the main unit gives you a useful starting point. The app’s built-in tool uses a third-party speed test that may collect your IP address, as described in the app’s privacy notice.

## Run three speed tests in the same session

Pause cloud backups and large downloads. Pick one speed test service and, if possible, one server. Run each test twice, one at a time. Record upload as well as download if your problem is a frozen video call.

| Test | How to run it | What it checks |
| --- | --- | --- |
| A. Main Deco, wired | Plug into a spare LAN port and switch off the laptop’s Wi-Fi. | The internet connection through the main unit, cable and laptop adapter. |
| B. Main Deco, wireless | Unplug Ethernet, turn Wi-Fi back on and test beside the main unit. | How much changes when you use Wi-Fi on that device. |
| C. Slow room | Take the same device there. Check which Deco it joins, then repeat. | What changes with location and the route through the mesh. |

If you only have a phone, use it for B and C with mobile data off. Leave A blank in the worksheet if you have no wired test. The supported app’s internet test is a useful separate baseline, but its server or test device can differ. Two Wi-Fi readings alone can’t tell you how much speed your provider delivered. Turn mobile data back on after testing.

**Speed worksheet**
 Use Mbps throughout. Compare A with B, then B with C. The larger drop tells you where to repeat the test. If you have only a phone, compare B with C.

| Location | First reading | Second reading |
| --- | --- | --- |
| A · Wired, if available | ______ | ______ |
| B · Wi-Fi by the main Deco | ______ | ______ |
| C · Wi-Fi in the far room | ______ | ______ |

[Image: A person using a laptop beside a mesh node, with the Ethernet lead disconnected]

Repeat the test near the main Deco with Wi-Fi enabled and the Ethernet lead unplugged.

## Read your results like a connection map

Imagine a home with a 500 Mbps download plan. These example readings show how slow Wi-Fi in a back bedroom can have different causes.

| A · Wired | B · Nearby | C · Far room | Where to start |
| --- | --- | --- | --- |
| 94 | 91 | 86 | Check for a 100 Mbps Ethernet link in the shared path. |
| 475 | 86 | 79 | Compare a second Wi-Fi device beside the main Deco. |
| 475 | 408 | 47 | Check the far room’s satellite and its connection back to the main unit. |

### All three tests stop near 90 to 95 Mbps

If every device stops just under 100 Mbps on a faster plan, look at the Ethernet path before moving satellites. A 100 Mbps link in the shared path can limit everything downstream. Read the negotiated link speed before blaming the cable; the readings are a clue, not proof.

Check the laptop’s [Ethernet link speed](https://routeriphub.com/howto/ethernet-stuck-at-100-mbps/). If that link is already gigabit, inspect the other cable between the provider’s box and the main Deco; if the hardware offers Ethernet link status, verify its negotiated rate too. Replace one cable at a time with a known-good Cat 5e or better cable and repeat A.

Check the exact model on the bottom label, too. For example, the [Deco X55 U.S. hardware 1.30 and 1.32 specifications](https://static.tp-link.com/upload/product-overview/2026/202612/20261210/Deco%20X55%28US%291.30%261.32_Datasheet.pdf#page=4) list gigabit Ethernet ports. A computer connected through one of those ports can’t verify the full speed of a 2 Gbps plan.

### Ethernet is fast, but Wi-Fi is slow beside the main unit

Open the Deco app’s client list and tap the test device. Check the band and the linked Deco where available. A laptop that’s still using a distant satellite makes B a poor test of the main unit.

Compare a second device in the same spot. If only the laptop is slow, look at its Wi-Fi adapter, driver and any VPN. Leave work-managed security settings alone. If both are slow, check **More → QoS** where available. If the app has a QoS bandwidth setting that still lists the speed of an older plan, it may limit the new connection.

Save your current priorities before testing a temporary QoS change. Repeat the same test and restore the settings if nothing improves. [TP-Link’s main Deco speed guide](https://www.tp-link.com/us/support/faq/3670/) covers other causes.

### Only the far room is slow

Start with the [two-location Wi-Fi test](https://routeriphub.com/howto/wifi-slow-in-one-room/) if the device stays on the main Deco. If it joins a satellite, tap that satellite on the map. Check whether the connection back to the main unit is wireless or Ethernet.

For a wireless link, move the satellite toward the main unit and test again from the original seat. For a wired link, use the [Deco Ethernet backhaul guide](https://routeriphub.com/howto/tp-link-deco-ethernet-backhaul/) if the app still shows Wi-Fi.

[Image: A white mesh node on a shelf just outside a bedroom with a laptop on the desk]

Compare the same device in the slow room and check which Deco it connects to.

## Is upgrading the mesh likely to help?

| Before spending money | What would justify a change? |
| --- | --- |
| A stays slow even with suitable cables and ports. | Confirm the speed at your provider’s gateway first, using a spare LAN port if available and the provider’s supported test method. Don’t unplug a fiber line or disturb settings on a modem or ONT. A new satellite can’t increase the speed arriving there. |
| Only one old device is slow. | Check its adapter limits. A faster mesh can still be held back by that device. |
| C improves dramatically with a temporary wired link. | Consider running Ethernet to the satellite before replacing the mesh. |

## Frequently asked questions

### Why does Deco slow down only at night?

Repeat A and C during a busy evening and again when the house is quiet. If A also falls, check household uploads and the provider connection. If A holds steady while C drops, investigate activity and interference around the satellite.

### Can a speed test miss the reason my calls freeze?

Yes. A short download test can look fine between interruptions. Note whether anyone else loses internet at the same time and whether your device switches units. A brief dropout during a call deserves a connection check even when the next speed test looks good.

**How we checked this guide**

We compared TP-Link’s explanation of its speed test with the listed ports on the X55. The numbers are worked examples. We didn’t perform hands-on hardware tests.

VB

Site Owner [Vikas Behl](https://routeriphub.com/authors/vikas-behl/) 12+ Yrs Exp

Senior Technical Support & Network Engineer

Sources TP-Link support documentation

Updated Dec 30, 2026

### Default Gateway Directories & Subnets

Access login sheets and diagnostic consoles for major RFC 1918 private gateway subnets:

[192.168.1.1 Gateway Hub →](https://routeriphub.com/ip/192-168-1-1/)[192.168.0.1 Gateway Hub →](https://routeriphub.com/ip/192-168-0-1/)[10.0.0.1 Gateway Hub →](https://routeriphub.com/ip/10-0-0-1/)[192.168.1.254 Gateway Hub →](https://routeriphub.com/ip/192-168-1-254/)[All Gateway IPs Directory →](https://routeriphub.com/ip/)

### Router Manufacturer Portals

Browse factory default credentials, setup guides, and model databases by brand:

[Netgear Routers →](https://routeriphub.com/brands/netgear/)[TP-Link Routers →](https://routeriphub.com/brands/tp-link/)[ASUS Routers →](https://routeriphub.com/brands/asus/)[Linksys Routers →](https://routeriphub.com/brands/linksys/)[Cisco Routers →](https://routeriphub.com/brands/cisco/)[D-Link Routers →](https://routeriphub.com/brands/d-link/)[All Brand Hubs →](https://routeriphub.com/brands/)

### Free Networking Diagnostics & Tools

[Auto-Detect Gateway →](https://routeriphub.com/tools/detect-gateway/)[Subnet Calculator →](https://routeriphub.com/tools/subnet-calculator/)[Wi-Fi QR Code Generator →](https://routeriphub.com/tools/wifi-qr-code/)[Find Router IP →](https://routeriphub.com/find-router-ip/)

[Browse all TP-Link Deco fixes by symptom](https://routeriphub.com/howto/tp-link-deco-troubleshooting/)

### Table of Contents

- [Why does the Deco app say 900 Mbps when my phone gets 90?](https://routeriphub.com/howto/tp-link-deco-slow-speed/#why-does-the-deco-app-say-900-mbps-when-my-phone-gets-90)
- [Run three speed tests in the same session](https://routeriphub.com/howto/tp-link-deco-slow-speed/#run-three-speed-tests-in-the-same-session)
- [Read your results like a connection map](https://routeriphub.com/howto/tp-link-deco-slow-speed/#read-your-results-like-a-connection-map)
- [Is upgrading the mesh likely to help?](https://routeriphub.com/howto/tp-link-deco-slow-speed/#is-upgrading-the-mesh-likely-to-help)
- [Frequently asked questions](https://routeriphub.com/howto/tp-link-deco-slow-speed/#frequently-asked-questions)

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

- [TP-Link Deco App Not Working? Fix Login and Setup Errors →](https://routeriphub.com/howto/tp-link-deco-app-not-working/)
- [TP-Link Deco Keeps Disconnecting? Find Which Unit Is Failing →](https://routeriphub.com/howto/tp-link-deco-keeps-disconnecting/)
- [PLDT Home Wi-Fi Settings Missing After Login? →](https://routeriphub.com/howto/pldt-home-wifi-settings-missing/)
