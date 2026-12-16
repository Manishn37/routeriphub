# TP-Link Deco Red Light: What to Check on Each Unit

Canonical HTML: https://routeriphub.com/howto/tp-link-deco-red-light/

Wi-Fi & Mesh 4 min read • [All Setup Guides](https://routeriphub.com/howto/)


[Image: A white mesh Wi-Fi unit with a red status light and a second unit farther down a hallway.]

Check which unit is red before changing anything. Generated example; LED position varies by model.

**Quick answer:** Check which Deco is red, then see whether a device can get online beside the main unit. If the main Deco is red and nothing loads, check the modem and Ethernet cable first. If the main unit works, test the red satellite’s connection. A light that cycles through startup needs a different check.

| What you see | What to check first |
| --- | --- |
| Main Deco is red and two devices can’t get online | ISP status and the cable feeding the main Deco |
| Main Deco works and only one satellite is red | The link between that satellite and the mesh |
| Lights return to normal, then the same unit starts up again | The power adapter and whether the unit is rebooting |
| Deco lights look normal, but only one device drops | The affected device’s connection |

## Read the light on the right Deco

Find the main unit in the Deco app. It’s usually the one wired to your modem, fiber box or ISP gateway. Test two devices beside it. If one of them is a phone, briefly turn off mobile data while it’s still on your home Wi-Fi so the phone can’t switch to cellular and make an internet outage look like a working Deco connection. Turn it back on afterward.

Read the LED chart for the model printed on the unit. A steady red light on a Deco M5 signals a general issue. A pulsing red light on an M4 means it has lost its link to the main Deco. Check your exact unit in [TP-Link’s Deco LED guide](https://www.tp-link.com/us/support/faq/1464/). On an M3W, read the **Signal** light separately from the **Power** light.

## Main Deco is red and the house is offline

1. Check your ISP’s outage status and look for a fault light on the modem or fiber box. If the box shows an optical fault, contact the provider. Leave the fiber cable alone.
2. Reseat the Ethernet cable where it meets the modem or gateway and the main Deco. Try a known-good cable in the same ports if needed. Reload a website near the main unit after each change.
3. Repeat the test upstream if you can. If your ISP gateway **still routes its own network**, connect to its own Wi-Fi and open the same site you tried on Deco; if the gateway works and Deco doesn’t, tell support exactly which connection failed and which Ethernet cable you tried. Skip this comparison on a plain modem or bridged gateway.

[Image: A hand seats a blue Ethernet cable in a mesh router port.]

Check the Ethernet cable at both the main Deco and the modem or gateway. Generated example; hardware varies by model.

## Only one satellite is red

Move a wireless satellite into the same room as a working Deco. Wait for it to reappear online in the app and see if a device can open a website nearby. If it works there, try a position closer to the working node than the original room. See the [mesh placement guide](https://routeriphub.com/howto/mesh-wifi-backhaul-optimization/) for what to change next.

For a wired satellite, try a known-good Ethernet cable. If a switch or wall run sits between the nodes, a short direct test following your Deco mode’s wiring layout can help isolate that path. If swapping two satellites makes the issue follow the same unit, save its model and hardware version for support.

[Image: Two mesh Wi-Fi units sit on separate tables in the same living room.]

Temporarily test the wireless satellite in the same room as a working Deco. Generated example; hardware varies by model.

## Red appears during a repeated startup cycle

Watch for a full cycle before changing settings. [TP-Link’s troubleshooting guide](https://www.tp-link.com/us/support/faq/2428/) gives off → yellow → red → white or green as one reboot pattern, with the final color depending on model. If that cycle repeats, check that the original power adapter is firmly seated and record what you see. Don’t interrupt a firmware update.

## FAQs

### Does a red Deco mean my ISP is down?

Not by itself. If the main unit is working and one satellite is red, focus on that satellite’s connection. If two devices near the main unit both fail, check the upstream box and ISP status before assuming the Deco hardware is faulty.

### Should I factory-reset a red Deco?

Leave the reset button alone while you run the checks above. A reset can erase settings or make you add the satellite again. It won’t repair an outage. Note the LED pattern, the affected unit and the check that made a difference before you call support.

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
