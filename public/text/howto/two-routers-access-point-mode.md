# How to Connect Two Routers Together (Access Point Mode)

Canonical HTML: https://routeriphub.com/howto/two-routers-access-point-mode/

Wi-Fi & Mesh 5 min read • [All Setup Guides](https://routeriphub.com/howto/)


Use the second router’s built-in **Access Point (AP) Mode** if it has one, and connect the Ethernet cable to the port its manual specifies. If there’s no AP mode, use a manual LAN-to-LAN setup only if the second router lets you change its LAN address and turn off its DHCP server. Leave the main router in charge.

The cable alone doesn’t determine how the second box behaves. A WAN port in **router mode** normally puts clients behind a second router; the same port can be the correct uplink on a model that repurposes it in **AP mode**. Check the mode setting before moving cables. For TP-Link mesh equipment, use the [Deco access point mode guide](https://routeriphub.com/howto/tp-link-deco-access-point-mode/).

## Access Point Configuration Steps

| What the second router supports | Which instructions to use | Uplink from the main router |
| --- | --- | --- |
| Built-in AP mode | Enable the mode and follow the setup wizard | Main router LAN → the AP port specified for your model |
| No AP mode, but editable LAN address and DHCP settings | Configure the second router manually before joining the networks | Main router LAN → secondary router LAN |
| Neither option is documented or available | Stop and check the exact model or use a dedicated access point | Don’t connect two routers with conflicting LAN settings |

1. **Set up the second router separately.** First check the [main router’s current address](https://routeriphub.com/find-router-ip/). If you need the manual method, also find its subnet mask and DHCP range in its settings. Then connect a laptop to a LAN port on the second router, leaving the Ethernet link between routers unplugged. Temporarily turn off the laptop’s Wi-Fi if it’s still connected to the main router. Confirm you’ve opened the second router’s settings before changing anything.
2. **Look for built-in AP mode.** Select it if your model supports it. The [ASUS AP-mode instructions](https://www.asus.com/support/faq/1015009/) show one example: let the main router assign an address, then connect to the supported WAN or LAN uplink on the AP. Do not apply the manual address and DHCP steps below on top of the built-in setup unless the model instructions call for them. After connecting, check that the settings page reports **Access Point Mode**.
3. **Manual only: give Router 2 its own LAN address.** Follow the manual path in [TP-Link’s AP setup guide](https://www.tp-link.com/us/support/faq/1384/) for supported devices. Use a free address on Router 1’s subnet but outside its automatic address pool. For example, with Router 1 at `192.168.1.1/24` and a pool of `192.168.1.100` to `192.168.1.254`, you could use [`192.168.1.2`](https://routeriphub.com/ip/192-168-1-2/) for Router 2 **if it isn’t already assigned or reserved**. Write it down. You may have to reconnect and open the new address after saving.
4. **Manual only: turn off DHCP on Router 2.** Disable its **DHCP Server** before connecting both routers. Leave DHCP enabled on Router 1. If your laptop loses its connection to Router 2 at this point, that doesn’t mean the setting failed: no device on the isolated cable is handing out new addresses. After making the uplink, reconnect the laptop so the main router can give it a fresh lease.
5. **Give the access point a Wi-Fi name.** A different name makes the first connection test easy: you can tell exactly which unit the phone joined. You can use the same name, password and compatible security settings later, but devices decide when to switch; matching names won’t add mesh roaming. If you set 2.4 GHz channels manually, avoid using the same busy channel on nearby access points.
6. **Connect one Ethernet uplink.** With built-in AP mode, use the designated port in the model guide. With the manual setup, run an Ethernet cable between one **LAN** port on each router and leave the secondary WAN/Internet port unused. Read the printed port labels rather than relying on color.

## Verifying Zero Double NAT

Start with a client on the second router’s Wi-Fi. In the client’s network details, check the IP, subnet and **Router** or **Default Gateway** field. In the example above, the client should receive an address in the main subnet and show `192.168.1.1` as its gateway. The secondary access point has its own management address, which isn’t the client’s gateway. If your gateway changes between rooms, [compare the address on each network](https://routeriphub.com/howto/router-ip-address-keeps-changing/). See what to do when [the gateway opens the wrong router](https://routeriphub.com/howto/192-168-0-1-opens-wrong-router/). To log in to the secondary unit after setup, [find its AP management address](https://routeriphub.com/howto/access-router-in-access-point-mode/).

| What you see | What to check next |
| --- | --- |
| The client gets an address from the main network and lists Router 1 as gateway | Load a fresh webpage over Wi-Fi. For a phone, briefly turn off mobile data so it can’t mask a failed Wi-Fi connection. |
| The client still lists Router 2 as gateway on a different subnet | Recheck the operating mode, the selected uplink port and, for manual conversion, whether Router 2’s DHCP server is disabled. Reconnect the client before reading the address again. |
| Internet works, but the old Router 2 login address no longer opens | Look up the AP in Router 1’s connected devices if it uses automatic addressing. For manual setup, use the address you assigned. The gateway field normally points to Router 1, not to the AP. |

If your mask is different from the example, use the [subnet calculator](https://routeriphub.com/tools/subnet-calculator/) to check the address range. Local printing and casting can still depend on guest-network isolation or device settings. This check tells you whether the second box is acting as a separate router. It does not prove that an upstream ISP gateway or carrier network isn’t using NAT. If you intentionally need a separate routing subnet, follow the [LAN address change and rollback steps](https://routeriphub.com/howto/change-router-lan-ip-address/).

## FAQs

### Which port do I plug the Ethernet cable into on the second router?

Use the model’s documented uplink in built-in AP mode. Some devices, including the ASUS example, permit WAN or LAN. With manual conversion, connect LAN on the main router to LAN on the second router, leaving the second router’s WAN port empty.

### Why must I disable DHCP on the second router?

In a manual LAN-to-LAN setup, the two boxes share one network. If both assign addresses, some devices can receive the wrong gateway or other settings. Keep the main router’s DHCP server enabled. In built-in AP mode, follow the model instructions rather than manually disabling features the mode already handles.

## The Bottom Line

Choose built-in AP mode when your model supports it and follow its uplink instructions. For a manual conversion, use an unused address in the main subnet, disable the secondary DHCP server and connect LAN-to-LAN. Confirm the client can browse and uses the main router as gateway; save the AP’s separate address for future changes.

VB

Site Owner [Vikas Behl](https://routeriphub.com/authors/vikas-behl/) 12+ Yrs Exp

Senior Technical Support & Network Engineer

Sources ASUS and TP-Link access-point setup documentation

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

- [Access Point Configuration Steps](https://routeriphub.com/howto/two-routers-access-point-mode/#access-point-configuration-steps)
- [Verifying Zero Double NAT](https://routeriphub.com/howto/two-routers-access-point-mode/#verifying-zero-double-nat)
- [Frequently Asked Questions](https://routeriphub.com/howto/two-routers-access-point-mode/#faqs)
- [The Bottom Line](https://routeriphub.com/howto/two-routers-access-point-mode/#bottom-line)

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

- [Windows Wi-Fi: No Internet →](https://routeriphub.com/howto/wifi-connected-no-internet-windows/)
- [Install a WiFi Extender →](https://routeriphub.com/howto/install-wifi-extender/)
- [Change Tenda WiFi Password →](https://routeriphub.com/howto/change-tenda-wifi-password-without-previous-password/)

VB

[Vikas Behl](https://routeriphub.com/authors/vikas-behl/) Network Support Engineer • 12+ Yrs

Setup methods checked against ASUS and TP-Link documentation.
