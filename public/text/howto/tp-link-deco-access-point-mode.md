# TP-Link Deco Access Point Mode Setup Without Double NAT

Canonical HTML: https://routeriphub.com/howto/tp-link-deco-access-point-mode/

Wi-Fi & Mesh 7 min read • [All Setup Guides](https://routeriphub.com/howto/)


Quick Answer

Use TP-Link Deco in Access Point mode if your existing router will keep managing the home network. Connect the main Deco to that router by Ethernet, confirm the router assigns IP addresses, then choose **More → Advanced → Operation Mode → Access Point**. Save and let Deco restart.

[Image: Black existing home gateway and a white Deco-style mesh unit on a shelf, with an Ethernet cable from the existing gateway]

In Access Point mode, the existing router manages the network and the main Deco provides mesh coverage.

## Which box should be the router?

Look at what the main Deco plugs into. A provider gateway can act as a modem and a router in one box. If that gateway and Deco both translate your home devices' IPv4 addresses, traffic passes through two layers of network address translation, or double NAT.

Web browsing may work perfectly well this way. Problems are more noticeable with some games or services that need incoming connections. Changing modes solely to improve weak Wi-Fi in a bedroom is unlikely to help.

| What’s connected to the main Deco? | Recommended setup |
| --- | --- |
| A gateway or router that already assigns addresses and manages your home | Keep it routing and put Deco in Access Point mode. |
| A standalone modem or fiber terminal with no router behind it | Keep Deco in Router mode if it’s the only router. |
| A provider gateway already in bridge mode | Leave Deco routing unless another router takes over that role. |
| You need Deco’s parental controls or port forwarding | Consider keeping Deco as the router. Ask the provider about supported bridge options first. |

Don’t put both boxes into bridge or access point mode. Keep one box in charge of routing and assigning addresses. If you’re unsure which device does that today, check the provider’s gateway settings or ask the provider before changing either box. For other router brands, see our [two-router access point mode guide](https://routeriphub.com/howto/two-routers-access-point-mode/).

## What changes when Deco becomes an access point?

Your existing router becomes the place to manage IP addresses and internet rules. Deco continues to provide mesh Wi-Fi. TP-Link’s [feature comparison](https://www.tp-link.com/uk/support/faq/2399/) lists the controls that depend on operation mode.

| Task | Where to handle it after the switch |
| --- | --- |
| Change the Deco Wi-Fi name or password | Deco app |
| Assign a fixed address to a printer | Existing router’s DHCP reservations |
| Manage port forwarding, parental controls or traffic priorities | Existing router, if it supports those features |
| Check the Deco units, update firmware or manage supported roaming settings | Deco app |

Write down any address reservations or rules you depend on. They won’t automatically move to a different router. A printer configured with a manual address on the old network may need attention even if its Wi-Fi password hasn’t changed.

[Image: A hand holding a blue RJ45 Ethernet plug beside the Ethernet ports on a home gateway]

Use a LAN port on the existing router for the main Deco’s Ethernet uplink; check the port labels on your own router.

## Connect the main Deco and change the mode

Keep the cable from your router to the main Deco connected after setup. The satellite can use Wi-Fi.

1. Use a LAN port on the existing router for the Ethernet cable to the main Deco. Leave that cable in place. The main Deco can’t use the router’s Wi-Fi as its internet feed in this setup.
2. Confirm the existing router’s DHCP server is on. This is the service that hands out addresses. If you’re installing a new kit, complete initial setup in the Deco app first.
3. Update the app and check **More → System → Update Deco**. Finish any update before changing modes. Choose a time when a brief outage won’t interrupt a call.
4. Connect your phone to Deco Wi-Fi. Open **More → Advanced → Operation Mode**, select Access Point, tap Save and confirm Reboot.
5. When the units reconnect, reopen Operation Mode. It should now show Access Point. Rejoin the Wi-Fi on a phone or laptop so it requests fresh network settings.

TP-Link’s [setup walkthrough](https://www.tp-link.com/us/support/faq/1842/) uses an X60. Labels can vary by model. Satellites may use wireless links or Ethernet. In AP mode, a wired satellite can also connect to the existing router’s LAN. Use one path per wired unit and avoid cable loops. See our [Deco Ethernet backhaul guide](https://routeriphub.com/howto/tp-link-deco-ethernet-backhaul/) for connection checks.

## Verify that Deco stopped routing

[Find the default gateway](https://routeriphub.com/find-router-ip/) on a device using Deco Wi-Fi. Compare it with the LAN address of the router you kept. Then open that router’s device list and look for the phone or laptop you just reconnected.

Here's a worked example. Before the change, the phone used [192.168.68.1](https://routeriphub.com/ip/192-168-68-1/) as its Deco gateway. Afterward, the phone uses the provider router at [192.168.1.1](https://routeriphub.com/ip/192-168-1-1/). Deco itself may now have an address assigned by that router. Your numbers may differ, and the gateway value identifies the router, not necessarily your Deco.

| After the restart | What to check |
| --- | --- |
| The phone joins Wi-Fi but receives no usable address | Confirm DHCP is active on the existing router and check the cable feeding Deco. |
| Internet works but the old Deco address won’t open | [Find the access point's current address](https://routeriphub.com/howto/access-router-in-access-point-mode/) in the router’s client list. On some Deco models, browser management is limited or unavailable; use the app. |
| A printer disappears | Check its new address and update the saved printer entry on the computer if necessary. |

[Image: Home laptop with a Wi-Fi status window, a printer and a white mesh unit]

After switching modes, reconnect devices and check local services such as printing.

## Frequently asked questions

### Why does a console still report double NAT?

AP mode removes Deco’s routing layer. Your provider may still use carrier-grade NAT, or another router may be upstream. Ask the provider whether your gateway receives a public IPv4 address. TP-Link’s [WAN address checks](https://www.tp-link.com/us/support/faq/785/) explain why some inbound connections still fail. A private WAN address alone does not tell you which layer owns it.

### Can I keep my old Wi-Fi name?

Yes. If you leave the provider’s Wi-Fi on with the same name, it can be hard to tell which system your phone joined. While checking the setup, use distinct names or verify the phone appears as a connected client in the Deco app.

### How do I switch back?

If you need Deco to resume routing, return to Operation Mode, select Router and review the wiring before reconnecting satellites. In router mode, keep wired satellites downstream of the main Deco. TP-Link’s [Ethernet diagrams](https://www.tp-link.com/us/support/faq/1794/) show the difference. Confirm the intended router is supplying your gateway address.

## How we checked this guide

We checked the mode change, feature differences and Ethernet layouts in TP-Link’s setup guides. The address values are a worked example, not a device test. We didn’t perform hands-on hardware tests.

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

- [Which box should be the router?](https://routeriphub.com/howto/tp-link-deco-access-point-mode/#which-box-should-be-the-router)
- [What changes when Deco becomes an access point?](https://routeriphub.com/howto/tp-link-deco-access-point-mode/#what-changes-when-deco-becomes-an-access-point)
- [Connect the main Deco and change the mode](https://routeriphub.com/howto/tp-link-deco-access-point-mode/#connect-the-main-deco-and-change-the-mode)
- [Verify that Deco stopped routing](https://routeriphub.com/howto/tp-link-deco-access-point-mode/#verify-that-deco-stopped-routing)
- [Frequently asked questions](https://routeriphub.com/howto/tp-link-deco-access-point-mode/#frequently-asked-questions)
- [How we checked this guide](https://routeriphub.com/howto/tp-link-deco-access-point-mode/#how-we-checked-this-guide)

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

- [TP-Link Deco Keeps Restarting? Check Power and Boot Loops →](https://routeriphub.com/howto/tp-link-deco-keeps-restarting/)
- [How to Connect 2.4 GHz Smart Devices to TP-Link Deco →](https://routeriphub.com/howto/connect-2-4-ghz-smart-devices-tp-link-deco/)
- [TP-Link Deco Slow Speed? Find the Bottleneck First →](https://routeriphub.com/howto/tp-link-deco-slow-speed/)
