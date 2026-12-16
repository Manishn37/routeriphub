# TP-Link Deco Red Light: What to Check on Each Unit

Canonical HTML: https://routeriphub.com/howto/tp-link-deco-red-light/

Wi-Fi & Mesh 4 min read • [All Setup Guides](https://routeriphub.com/howto/)


[Image: A white mesh Wi-Fi unit with a red status light and a second unit farther down a hallway.]

Check which unit is red before changing anything. Generated example; LED position varies by model.

Check which Deco is red before unplugging anything. A red light on the main unit points you toward the internet connection or the cable feeding it. If the main Deco still gets online and only an upstairs or bedroom unit is red, troubleshoot that satellite’s connection to the mesh instead.

| What you see | First check |
| --- | --- |
| Main Deco is red and multiple devices cannot get online | Check the modem or fiber box and the Ethernet cable feeding the main unit. |
| Only a satellite is pulsing red and the main Deco works | Check the satellite’s link to the mesh. Confirm the LED meaning for your model. |
| A steady red light on one unit | Check which unit it is and whether internet still works near the main Deco. Steady red can mean a general fault. |

## First, find the main Deco

The main unit is the one connected by Ethernet to your modem, fiber box, or ISP gateway. You can also identify it in the Deco app. Check which unit is red and whether the light is steady or pulsing. Then try opening a website on two devices near the main unit. If you’re testing on a phone, turn off mobile data briefly so it can’t hide a Wi-Fi failure.

The exact light patterns depend on the model. On many Decos, a pulsing red light on a satellite means it has lost contact with the mesh. If your app and LED seem to disagree, check TP-Link’s [Deco LED guide](https://www.tp-link.com/us/support/faq/1464/) against the model on the label.

## Main Deco is red and nothing gets online

1. **Check the upstream box.** Look for an internet or optical fault light on your modem or fiber box and check for an ISP outage. A red optical alarm is a reason to contact your provider, not to reset the mesh.
2. **Check the Ethernet cable.** Reseat both ends of the cable between the main Deco and the upstream box. If nothing changes, try a known-good cable in the same ports. Don’t move the fiber cable or change bridge settings.
3. **Compare with the ISP gateway if it still acts as a router.** If its own Wi-Fi or another LAN port also has no internet, tell your ISP both tests failed. If the gateway works and Deco doesn’t, note what the Deco app reports and contact TP-Link with the Deco model and firmware version.

[Image: A hand seats a blue Ethernet cable in a mesh router port.]

Check the Ethernet cable at both the main Deco and the modem or gateway. Generated example; hardware varies by model.

## Only a satellite is red

For a **wireless satellite**, bring it into the room with a working Deco and wait for it to reconnect. If it comes back online, try an outlet between that working unit and the problem room. A satellite can broadcast Wi-Fi in a room yet still have a weak connection back to the rest of the mesh. See our [mesh node placement guide](https://routeriphub.com/howto/mesh-wifi-backhaul-optimization/) for layout ideas.

[Image: Two mesh Wi-Fi units sit on separate tables in the same living room.]

Temporarily test the wireless satellite in the same room as a working Deco. Generated example; hardware varies by model.

For a **wired satellite**, reseat its Ethernet cable and try a known-good one. If a wall jack or switch is between the units, temporarily test with a short cable and no intermediary, following the wiring layout for your Deco’s operating mode. If you own two satellites, swap their locations: a problem that stays in the room points to placement or cabling; a problem that follows the same unit is worth reporting to TP-Link. See its [Deco troubleshooting guide](https://www.tp-link.com/us/support/faq/2428/).

## FAQs

### Does red always mean my ISP is down?

No. A disconnected satellite may affect only its part of the home. The main Deco and a second device are better checks for a whole-home outage.

### Should I factory-reset the red Deco?

Not as a first step. Resetting can erase settings or require adding a satellite back to the mesh; it won’t repair an outage or a damaged cable.

### What if the light turns red only briefly?

If it returns to normal and internet works, note when it happens. If it keeps cycling through startup and interrupts service, report the LED sequence and the affected unit to TP-Link.

## The Bottom Line

If several devices lose internet near the main Deco, check the upstream connection and Ethernet cable. If only one satellite is red, test its link to the mesh first. Leave a factory reset for later.

VB

Site Owner [Vikas Behl](https://routeriphub.com/authors/vikas-behl/) 12+ Yrs Exp

Senior Technical Support & Network Engineer

Sources TP-Link Deco LED and troubleshooting documentation

Updated Dec 16, 2026

### Default Gateway Directories & Subnets

Access login sheets and diagnostic consoles for major RFC 1918 private gateway subnets:

[192.168.1.1 Gateway Hub →](https://routeriphub.com/ip/192-168-1-1/)[192.168.0.1 Gateway Hub →](https://routeriphub.com/ip/192-168-0-1/)[10.0.0.1 Gateway Hub →](https://routeriphub.com/ip/10-0-0-1/)[192.168.1.254 Gateway Hub →](https://routeriphub.com/ip/192-168-1-254/)[All Gateway IPs Directory →](https://routeriphub.com/ip/)

### Router Manufacturer Portals

Browse factory default credentials, setup guides, and model databases by brand:

[Netgear Routers →](https://routeriphub.com/brands/netgear/)[TP-Link Routers →](https://routeriphub.com/brands/tp-link/)[ASUS Routers →](https://routeriphub.com/brands/asus/)[Linksys Routers →](https://routeriphub.com/brands/linksys/)[Cisco Routers →](https://routeriphub.com/brands/cisco/)[D-Link Routers →](https://routeriphub.com/brands/d-link/)[All Brand Hubs →](https://routeriphub.com/brands/)

### Free Networking Diagnostics & Tools

[Auto-Detect Gateway →](https://routeriphub.com/tools/detect-gateway/)[Subnet Calculator →](https://routeriphub.com/tools/subnet-calculator/)[Wi-Fi QR Code Generator →](https://routeriphub.com/tools/wifi-qr-code/)[Find Router IP →](https://routeriphub.com/find-router-ip/)

### Table of Contents

- [First, find the main Deco](https://routeriphub.com/howto/tp-link-deco-red-light/#first-find-the-main-deco)
- [Main Deco is red and nothing gets&hellip;](https://routeriphub.com/howto/tp-link-deco-red-light/#main-deco-is-red-and-nothing-gets-online)
- [Only a satellite is red](https://routeriphub.com/howto/tp-link-deco-red-light/#only-a-satellite-is-red)
- [Frequently Asked Questions](https://routeriphub.com/howto/tp-link-deco-red-light/#faqs)
- [The Bottom Line](https://routeriphub.com/howto/tp-link-deco-red-light/#bottom-line)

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

- [Smart Plug 2.4 GHz Wi-Fi →](https://routeriphub.com/howto/smart-plug-wont-connect-2-4-ghz-wifi/)
- [Windows Wi-Fi: No Internet →](https://routeriphub.com/howto/wifi-connected-no-internet-windows/)
- [Install a WiFi Extender →](https://routeriphub.com/howto/install-wifi-extender/)
