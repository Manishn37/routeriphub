# How to Fix Double NAT Without Replacing Your Router

Canonical HTML: https://routeriphub.com/howto/fix-double-nat/

Troubleshooting 5 min read • [All Setup Guides](https://routeriphub.com/howto/)


If your provider gateway and personal router both perform NAT, keep one in charge of routing. Put the personal router in access point mode if you mainly need better Wi-Fi. If you need the personal router’s routing features, check whether your provider supports bridge mode on its gateway.

[Image: White provider gateway and black personal router connected on a home shelf]

Identify the provider gateway and personal router before changing either operating mode.

## Confirm where the second router is

Follow the cable from your personal router’s WAN socket. If it ends at a box that also supplies Wi-Fi and assigns local addresses, open both dashboards. Compare the personal router’s WAN address with the provider gateway’s list of connected devices.

| Example screen | Address shown |
| --- | --- |
| Laptop’s default gateway | [192.168.1.1](https://routeriphub.com/ip/192-168-1-1/), the personal router |
| Personal router’s Internet IP | `10.0.0.22` |
| Provider gateway’s connected devices | Personal router at `10.0.0.22` |

This places the personal router inside the gateway’s network. Confirm both boxes have routing and NAT enabled. If the provider gateway already runs in bridge mode, ask about provider-side address sharing before changing the second box.

Double NAT can interfere with incoming connections and some games. If ordinary browsing works and your only complaint is weak Wi-Fi in one room, changing router modes may leave you with exactly the same coverage.

## Choose which box should keep routing

| What you depend on | Which change fits |
| --- | --- |
| Provider controls or provider-managed Wi-Fi accessories | Keep routing on the gateway. Use access point mode on the personal router if supported. |
| Personal router’s port rules, VPN or parental controls | Keep routing on the personal router. Ask about [gateway bridge mode or supported passthrough](https://routeriphub.com/howto/fiber-ont-bridge-mode-setup/). |
| A multi-unit Google Nest Wifi mesh | Google requires the primary unit to stay in router mode for mesh. Check the provider gateway first. |

Save the current configuration, take a photo of the cable connections and make sure you know how to undo the change. Check any provider TV or phone requirements first. **Change one box at a time.** Bridging both can leave the home without a router.

[Image: Laptop showing a generic Operation Mode setting with Access Point selected]

Use the supported access-point mode if the provider gateway should continue routing.

## Option 1. Keep the provider gateway in charge

1. Open the personal router’s **Operation Mode** menu and choose **Access Point** if supported.
2. Follow the model’s cabling prompt. The correct uplink socket can vary. Use the [two-router access point guide](https://routeriphub.com/howto/two-routers-access-point-mode/) if there’s no built-in mode.
3. Reconnect a laptop to the access point’s Wi-Fi and check its default gateway. It should now point to the provider gateway.
4. Look in the provider gateway’s client list for the access point’s new management address. Recreate any needed reservations on the router that now issues addresses.

## Option 2. Let your personal router handle the network

On supported Xfinity gateways, check [Admin Tool access](https://routeriphub.com/isp/xfinity-gateway-login-admin-access/) before you start. Xfinity says activated WiFi Extenders can prevent bridge mode, and gateway network controls become unavailable in this mode.

Open [10.0.0.1](https://routeriphub.com/ip/10-0-0-1/) on the home network. Under **Gateway → At a Glance**, review **Bridge Mode → Enable**. Confirm only when you’re ready for the gateway’s private Wi-Fi to shut down. Connect your personal router’s WAN port as the single device on the bridged gateway. On supported gateways, the separate Xfinity WiFi Home Hotspot can remain visible. Its presence alone does not mean bridge mode failed.

Keep an Ethernet cable handy. Xfinity requires a wired connection to the gateway to disable bridge mode again.

[Image: Person at a desk with a gateway bridge-mode panel and wired laptop]

Check the gateway’s own bridge-mode instructions and keep wired access for recovery; shown for orientation.

### How do I know it worked?

| Change | Check afterward |
| --- | --- |
| Personal router became an access point | Clients use the provider gateway for routing. |
| Provider gateway was bridged | The personal router receives its WAN address from the provider. It may still be a shared address. |

Run the same console network test or try the same remote connection that failed earlier. If your personal router still receives a shared or private WAN address, [check whether your internet provider uses CGNAT](https://routeriphub.com/howto/check-if-isp-uses-cgnat/). Local double NAT and provider CGNAT can coexist; removing one does not remove the other. If the original problem remains, check for provider restrictions. Turning off Wi-Fi alone leaves NAT running, and disabling a firewall isn’t a fix for double NAT.

## Sources

[Google double NAT guidance](https://support.google.com/googlehome/answer/6277579?hl=en) · [Nest Wifi bridge mode limitations](https://support.google.com/googlehome/answer/6240987) · [Xfinity bridge mode and recovery](https://www.xfinity.com/support/articles/wireless-gateway-enable-disable-bridge-mode) · [TP-Link access point features](https://www.tp-link.com/us/support/faq/2420/?app=deco)

No hands-on hardware test results are claimed.

VB

Site Owner [Vikas Behl](https://routeriphub.com/authors/vikas-behl/) 12+ Yrs Exp

Senior Technical Support & Network Engineer

Sources Google Nest, Xfinity and TP-Link router mode guidance

Updated Jan 1, 2027

### Default Gateway Directories & Subnets

Access login sheets and diagnostic consoles for major RFC 1918 private gateway subnets:

[192.168.1.1 Gateway Hub →](https://routeriphub.com/ip/192-168-1-1/)[192.168.0.1 Gateway Hub →](https://routeriphub.com/ip/192-168-0-1/)[10.0.0.1 Gateway Hub →](https://routeriphub.com/ip/10-0-0-1/)[192.168.1.254 Gateway Hub →](https://routeriphub.com/ip/192-168-1-254/)[All Gateway IPs Directory →](https://routeriphub.com/ip/)

### Router Manufacturer Portals

Browse factory default credentials, setup guides, and model databases by brand:

[Netgear Routers →](https://routeriphub.com/brands/netgear/)[TP-Link Routers →](https://routeriphub.com/brands/tp-link/)[ASUS Routers →](https://routeriphub.com/brands/asus/)[Linksys Routers →](https://routeriphub.com/brands/linksys/)[Cisco Routers →](https://routeriphub.com/brands/cisco/)[D-Link Routers →](https://routeriphub.com/brands/d-link/)[All Brand Hubs →](https://routeriphub.com/brands/)

### Free Networking Diagnostics & Tools

[Auto-Detect Gateway →](https://routeriphub.com/tools/detect-gateway/)[Subnet Calculator →](https://routeriphub.com/tools/subnet-calculator/)[Wi-Fi QR Code Generator →](https://routeriphub.com/tools/wifi-qr-code/)[Find Router IP →](https://routeriphub.com/find-router-ip/)

### Table of Contents

- [Confirm where the second router is](https://routeriphub.com/howto/fix-double-nat/#confirm-where-the-second-router-is)
- [Choose which box should keep routing](https://routeriphub.com/howto/fix-double-nat/#choose-which-box-should-keep-routing)
- [Option 1. Keep the provider gateway in charge](https://routeriphub.com/howto/fix-double-nat/#option-1-keep-the-provider-gateway-in-charge)
- [Option 2. Let your personal router handle the network](https://routeriphub.com/howto/fix-double-nat/#option-2-let-your-personal-router-handle-the-network)
- [Sources](https://routeriphub.com/howto/fix-double-nat/#sources)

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

- [How to Tell If Your Internet Provider Uses CGNAT →](https://routeriphub.com/howto/check-if-isp-uses-cgnat/)
- [How to Check Router System Logs After an Internet Outage →](https://routeriphub.com/howto/check-router-system-logs/)
- [Why Does My Router Show 0.0.0.0 as Its WAN IP? →](https://routeriphub.com/howto/router-wan-ip-0-0-0-0/)
