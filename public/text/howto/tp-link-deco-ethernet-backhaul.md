# TP-Link Deco Slow Upstairs? Check Ethernet Backhaul

Canonical HTML: https://routeriphub.com/howto/tp-link-deco-ethernet-backhaul/

Wi-Fi & Mesh 4 min read • [All Setup Guides](https://routeriphub.com/howto/)


[Image: A white mesh Wi-Fi node connected to a wall Ethernet jack.]

Port position varies by mesh model.

If Wi-Fi works downstairs but crawls upstairs, open the Deco app’s network map, tap the upstairs unit, and check whether it connects by Ethernet or Wi-Fi. If you’ve already plugged in a cable but the app still shows Wi-Fi, test the wired path before changing settings or resetting anything.

## Check the upstairs Deco in the app

Open the Deco app and select your network. Open its network map, then tap the satellite unit upstairs, not the main Deco. Look for the connection to the rest of the mesh. The exact label and layout may vary with your model and app version.

This link between mesh units is called **backhaul**. Your phone can be connected to the upstairs Deco over Wi-Fi while the upstairs Deco itself connects back over Ethernet. The Wi-Fi icon on your phone doesn’t tell you how that second link works. If connections also drop, [check which Deco unit is failing](https://routeriphub.com/howto/tp-link-deco-keeps-disconnecting/).

| What the Deco app shows | What to do next |
| --- | --- |
| Ethernet | Test near the upstairs node and compare with the same device near the main Deco. |
| Wi-Fi and there’s no cable | Move the satellite closer to a working Deco and retest. An upstairs landing may get a better signal than the far corner of a bedroom. |
| Wi-Fi even though the cable is plugged in | Check where the cable leads, then try a known-good cable directly between the units. |
| Offline or a red light | Use the [Deco red-light checks](https://routeriphub.com/howto/tp-link-deco-red-light/) first. This test needs the upstairs node to be online. |

## If it’s wired but still shows Wi-Fi

First check how the system is configured. In the Deco app, go to **More → Advanced → Operation Mode** and note the current mode. You don’t need to switch modes for this test. [TP-Link’s Operation Mode guide](https://www.tp-link.com/us/support/faq/1842/) shows an example screen.

| Current mode | Where the upstairs cable should lead |
| --- | --- |
| Router mode | To a LAN port on the main Deco, or to a switch connected to that LAN port. Don’t wire the satellite to the ISP router or switch in front of the main Deco. |
| Access Point mode | To another Deco or to the main router’s LAN. The main Deco still needs a wired connection to the existing network. |

If that wiring looks right, temporarily bring the upstairs unit near the main Deco and connect the two with a short, known-good Ethernet cable. Keep the main Deco’s internet cable in place. Reopen the network map and confirm whether the satellite now shows **Ethernet**. For supported units already added to the mesh, the wired link comes up automatically. [TP-Link’s backhaul guide](https://www.tp-link.com/us/support/faq/1794/) covers this check.

[Image: Two mesh nodes linked directly by a blue Ethernet cable, with the main node’s separate uplink cable still connected.]

Keep the main unit’s internet cable connected and link the two nodes directly for this test.

If Ethernet appears on the short cable, reconnect one part of the original path at a time: the wall run, then the switch, as applicable. Check the app after each change. If the short cable still shows Wi-Fi, try another available LAN port. A port assigned to IPTV can’t be used for Deco backhaul. Check your exact model and hardware revision before changing a setting.

If the satellite stays on Ethernet with the short cable but drops back to Wi-Fi only when the switch is back in the path, try a different switch port or a known-compatible switch. TP-Link notes that some switches block the port during the changeover because of loop detection, or fail to pass the traffic Deco needs for backhaul. Check the switch vendor’s guidance before changing protections.

## If it already shows Ethernet but upstairs is still slow

Run the same speed test on the same device beside the main Deco and beside the upstairs unit. Use the same test server if you can. For a full comparison, follow the [three-test Deco speed guide](https://routeriphub.com/howto/tp-link-deco-slow-speed/). If the app shows which node your test device is connected to, verify that it has switched upstairs before comparing results.

If upstairs Wi-Fi is still slower and you have a laptop with Ethernet plus a free port on the satellite, run one more test by cable. Turn the laptop’s Wi-Fi off briefly to confirm it’s using the cable. If the wired test is faster, focus on the wireless link to your device. If the wired test is slow too, compare the wired result at the main Deco before blaming upstairs coverage.

Check the port speeds on both Deco models and any switch between them. Different Deco models can share a mesh, but a unit with 100 Mbps Ethernet ports, such as a Deco E4, can still limit the wired path. If your laptop link or speed test is consistently near that ceiling, use the [Ethernet link-speed checks](https://routeriphub.com/howto/ethernet-stuck-at-100-mbps/) to narrow it down.

## Frequently asked questions

### Do all my Decos need Ethernet?

No. A wired upstairs unit can share a mesh with unwired units. Check each satellite separately in the app.

### Does Ethernet backhaul turn off the upstairs Wi-Fi?

No. It changes the connection between the Deco units. Phones and other wireless devices can still join the upstairs Deco over Wi-Fi.

VB

Site Owner [Vikas Behl](https://routeriphub.com/authors/vikas-behl/) 12+ Yrs Exp

Senior Technical Support & Network Engineer

Sources TP-Link Deco support documentation

Updated Dec 21, 2026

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

- [Check the upstairs Deco in the app](https://routeriphub.com/howto/tp-link-deco-ethernet-backhaul/#check-the-upstairs-deco-in-the-app)
- [If it’s wired but still shows Wi-Fi](https://routeriphub.com/howto/tp-link-deco-ethernet-backhaul/#if-its-wired-but-still-shows-wi-fi)
- [If it already shows Ethernet but u&hellip;](https://routeriphub.com/howto/tp-link-deco-ethernet-backhaul/#if-it-already-shows-ethernet-but-upstairs-is-still-slow)
- [Frequently asked questions](https://routeriphub.com/howto/tp-link-deco-ethernet-backhaul/#frequently-asked-questions)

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

- [Wi-Fi Slow in One Room →](https://routeriphub.com/howto/wifi-slow-in-one-room/)
- [Ethernet Link Speed →](https://routeriphub.com/howto/ethernet-stuck-at-100-mbps/)
- [Beryl AX Hotel Wi-Fi Login →](https://routeriphub.com/howto/gl-inet-beryl-ax-192-168-8-1-hotel-wifi/)
