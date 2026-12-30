# TP-Link Deco Red Light: What to Check on Each Unit

Canonical HTML: https://routeriphub.com/howto/tp-link-deco-red-light/

Wi-Fi & Mesh 4 min read • [All Setup Guides](https://routeriphub.com/howto/)


[Image: A white mesh Wi-Fi unit with a red status light and a second unit farther down a hallway.]

Check which unit is red before changing anything. Generated example; LED position varies by model.

**Quick answer:** Check which Deco is red and try getting online beside the main unit. If two devices fail there, check the modem or gateway and its Ethernet connection to Deco. If the main unit works but one satellite is red, check that link. A unit that keeps restarting needs a power check first. See [Deco power and boot-loop troubleshooting](https://routeriphub.com/howto/tp-link-deco-keeps-restarting/). For intermittent dropouts, [find which Deco is dropping the connection](https://routeriphub.com/howto/tp-link-deco-keeps-disconnecting/).

| What you see | What to check first |
| --- | --- |
| Main Deco is red and two devices can't get online | Check the ISP's status and the Ethernet cable feeding the main Deco. |
| Main Deco works and only one satellite is red | Check how that satellite connects to the mesh: wirelessly or over Ethernet. |
| Lights return to normal, then the same unit starts up again | Check the original power adapter and record the startup pattern. |
| Deco lights look normal, but only one device drops | Try a second device in the same spot before changing the mesh. |

## Read the light on the right Deco

Find the main unit in the Deco app. In a typical setup it's the one wired to the modem, fiber box or ISP gateway. Test two devices near it. If one is a phone, briefly switch off mobile data so it can't hide a Wi-Fi outage by switching to cellular. Turn mobile data back on when you're done.

Read the label on the unit before interpreting its light. On a Deco M5, steady red indicates a problem but doesn't tell you its cause. On an M4, pulsing red means the unit has lost its connection to the main Deco. The M3W has separate Power and Signal indicators, so make a note of which is lit. Use [TP-Link's Deco LED guide](https://www.tp-link.com/us/support/faq/1464/) for your model.

## Main Deco is red and the house is offline

1. Check the provider's outage page and look for any fault light on the modem or fiber box. If the fiber box shows an optical fault, tell the provider what the light says. Leave the fiber cable connected.
2. Reseat the Ethernet cable between the upstream box and the main Deco. If nothing changes, try a known-good cable in the same ports. After each change, reload the same site on the device connected to Deco so you can tell what helped.
3. If your ISP gateway still runs its own Wi-Fi, connect a device to that network and try the same site with mobile data off. If it works on the gateway but fails on Deco, you've narrowed the fault to the Deco side or the cable between them. If both fail, tell the ISP what you checked. Skip the gateway Wi-Fi comparison for a plain modem or a gateway in bridge mode.

[Image: A hand seats a blue Ethernet cable in a mesh router port.]

Check the Ethernet cable at both the main Deco and the modem or gateway. Generated example; hardware varies by model.

## Only one satellite is red

For a wireless satellite, move it into the same room as a working Deco. Wait for the app to show it online again. If the app shows which Deco your test device is connected to, make sure it is using the satellite before trying a website. A successful test while still connected to the main unit doesn't prove the satellite is back.

If the satellite recovers in the same room, try a spot between that working node and the original room. Check that it stays online before putting everything back. The [mesh placement and backhaul guide](https://routeriphub.com/howto/mesh-wifi-backhaul-optimization/) explains how to choose a better spot.

For a wired satellite, try a known-good cable before blaming the unit. In Deco **Router mode**, wire a satellite on the LAN side of the main Deco, either directly or through a switch connected to that LAN. Don't connect it to the gateway ahead of the main Deco. In **Access Point mode**, a satellite can connect to the upstream router or another Deco. Check the app for the system's operating mode and follow that layout if you temporarily bypass a wall jack or switch.

If two compatible satellites can trade places without changing the wiring layout, see whether the fault follows the same unit or stays in the room. Write down the model and hardware version if the same unit drops in both spots.

[Image: Two mesh Wi-Fi units sit on separate tables in the same living room.]

Temporarily test the wireless satellite in the same room as a working Deco. Generated example; hardware varies by model.

## Red appears during a repeated startup cycle

Watch a full cycle before changing anything. [TP-Link's troubleshooting guide](https://www.tp-link.com/us/support/faq/2428/) shows one restart pattern that goes from off to yellow to red, then white or green, depending on the model. A single startup after power is restored is different from the same sequence repeating while the unit should be running.

Check that the original power adapter is firmly connected. If the light cycles again, note the sequence and whether the unit dropped offline in the app at the same time. If the app shows a firmware update in progress, leave the unit powered until the update finishes.

## FAQs

### Does a red Deco mean my ISP is down?

Not by itself. If the main unit is working and one satellite is red, focus on that satellite’s connection. If two devices near the main unit both fail, check the upstream box and ISP status before assuming the Deco hardware is faulty.

### Should I factory-reset a red Deco?

Leave the reset button alone while you run the checks above. A reset can erase settings or make you add the satellite again. It won’t repair an outage. Note the LED pattern, the affected unit and the check that made a difference before you call support. A configured Deco with a supported browser interface may let you [save a system log without the app](https://routeriphub.com/howto/access-tp-link-deco-without-app/).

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

[Browse all TP-Link Deco fixes by symptom](https://routeriphub.com/howto/tp-link-deco-troubleshooting/)

### Table of Contents

- [Read the light on the right Deco](https://routeriphub.com/howto/tp-link-deco-red-light/#read-the-light-on-the-right-deco)
- [Main Deco is red and the house is&hellip;](https://routeriphub.com/howto/tp-link-deco-red-light/#main-deco-is-red-and-the-house-is-offline)
- [Only one satellite is red](https://routeriphub.com/howto/tp-link-deco-red-light/#only-one-satellite-is-red)
- [Red appears during a repeated star&hellip;](https://routeriphub.com/howto/tp-link-deco-red-light/#red-appears-during-a-repeated-startup-cycle)
- [Frequently Asked Questions](https://routeriphub.com/howto/tp-link-deco-red-light/#faqs)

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
- [Smart Plug 2.4 GHz Wi-Fi →](https://routeriphub.com/howto/smart-plug-wont-connect-2-4-ghz-wifi/)
- [Windows Wi-Fi: No Internet →](https://routeriphub.com/howto/wifi-connected-no-internet-windows/)
