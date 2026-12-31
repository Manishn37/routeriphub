# How to Reserve an IP Address for a Device on Your Router

Canonical HTML: https://routeriphub.com/howto/reserve-ip-address-on-router/

Login & Access 5 min read • [All Setup Guides](https://routeriphub.com/howto/)


Open the **DHCP Server** settings on the router that assigns your device its IP address and look for **Address Reservation**. Select the device, reserve its current local IP if the router allows it, and leave the device on automatic addressing. Reconnect it and check that the address on the device matches the saved reservation.

[Image: Home office with printer, laptop and Wi-Fi router]

Reserve a device address when an application needs the same local destination.

## Start with the device that needs a steady address

Say your printer works today at `192.168.1.42`. If your computer already sends jobs to that address, reserving it can save you a second job. Pick a different number and you may also have to update the printer port on the computer.

Print the printer’s network report or open its connection details. Compare the active connection with the router’s client list.

| Example field | What to record |
| --- | --- |
| Connection | Wi-Fi, even if the printer also has an Ethernet socket |
| IPv4 address | `192.168.1.42` in this example |
| MAC address | The full address for the active Wi-Fi connection |
| IP assignment | Automatic or DHCP |

A printer can have separate MAC addresses for Wi-Fi and Ethernet. A reservation for one connection won’t follow the printer when you switch to the other. For a phone, use the MAC shown for the actual connected network. On iOS 18 or later, [Apple’s Fixed private Wi-Fi address option](https://support.apple.com/en-us/102509) can keep the same private address on your trusted home network without switching privacy off. Forgetting the network or resetting network settings can change that address; check the current client entry if the rule stops matching.

[Image: Printer network configuration report showing example 192.168.1.42 and DHCP Automatic with MAC hidden]

Record the active connection’s address and MAC from your own device; the values shown are illustrative.

## Find the router that issues addresses

[Check the network gateway](https://routeriphub.com/find-router-ip/) and open its DHCP client list. If you use an additional [router in access point mode](https://routeriphub.com/howto/two-routers-access-point-mode/), the main router usually issues the addresses. Look for the printer’s current lease there. A Deco system running in access point mode, for example, does not provide Address Reservation; use its parent router, as [TP-Link documents](https://www.tp-link.com/us/support/faq/1842/?app=deco).

| Field or setting | What it controls |
| --- | --- |
| Address Reservation | Which local address the router offers to a particular device |
| LAN IP | The router’s own local address |
| Internet or WAN IP | The router’s upstream connection |

Leave the LAN and WAN addresses alone for this job. If your printer has a manual address, record it before changing anything. Make sure the router can reserve that address without a conflict before switching the printer to DHCP. If two devices already claim the same number, [resolve the IP address conflict first](https://routeriphub.com/howto/fix-ip-address-conflict/).

## Add the reservation

1. On [supported TP-Link routers](https://www.tp-link.com/us/support/faq/182/), open **Advanced → Network → DHCP Server → Address Reservation**. Some models show **Network** directly.
2. Choose **Add**. Select the connected device if offered, or enter its MAC address and the chosen IPv4 address.
3. Use an address in the local subnet that your router accepts. Check existing reservations and manually configured equipment before choosing a new number. Some models require the address to be inside the DHCP pool, while others enforce different rules; follow your router’s accepted range. Don’t assume every unused address in the subnet is available.
4. Save the entry and confirm **Status** or **Enable This Entry** is on. If the model requires a reboot, arrange a short interruption first.
5. Reconnect the device or renew its lease without forgetting its saved Wi-Fi network. Check its current IP on the device itself and send a test print.

If you use a supported Deco in router mode, the [Deco reservation guide](https://www.tp-link.com/us/support/faq/1795/) shows **More → Advanced → Address Reservation → +**. Choose **Select from Client** to reserve the current address. For Google Nest Wifi, see [Google’s reservation steps](https://support.google.com/googlehome/answer/6274660?hl=en).

[Image: Router DHCP Address Reservation table with Printer 192.168.1.42 enabled and MAC obscured]

Confirm the saved entry matches the device, then renew the lease.

## The rule saved but the address didn’t change

| Result | Next check |
| --- | --- |
| The old address remains | Check whether the device still has an active lease, uses a manual IP, or now has a different MAC address. |
| The router rejects the number | Check its permitted range and look for a duplicate reservation. |
| The address matches but printing fails | [Check the printer connection and saved port](https://routeriphub.com/howto/hp-printer-offline-after-router-change/). |

### Does a reservation open a port to the internet?

No. A reservation keeps a local destination predictable. [Port forwarding](https://routeriphub.com/howto/port-forwarding-gaming-servers/) is a separate setting. You can leave it off for ordinary home printing.

### How do I undo a reservation?

Disable or remove that one entry and let the device request a lease again. It may receive the same number by chance. Check that the reservation is gone from the table to confirm the change.

No hands-on hardware test results are claimed.

VB

Site Owner [Vikas Behl](https://routeriphub.com/authors/vikas-behl/) 12+ Yrs Exp

Senior Technical Support & Network Engineer

Sources TP-Link, Apple, Google and ASUS DHCP documentation

Updated Dec 30, 2026

### Default Gateway Directories & Subnets

Access login sheets and diagnostic consoles for major RFC 1918 private gateway subnets:

[192.168.1.1 Gateway Hub →](https://routeriphub.com/ip/192-168-1-1/)[192.168.0.1 Gateway Hub →](https://routeriphub.com/ip/192-168-0-1/)[10.0.0.1 Gateway Hub →](https://routeriphub.com/ip/10-0-0-1/)[192.168.1.254 Gateway Hub →](https://routeriphub.com/ip/192-168-1-254/)[All Gateway IPs Directory →](https://routeriphub.com/ip/)

### Router Manufacturer Portals

Browse factory default credentials, setup guides, and model databases by brand:

[Netgear Routers →](https://routeriphub.com/brands/netgear/)[TP-Link Routers →](https://routeriphub.com/brands/tp-link/)[ASUS Routers →](https://routeriphub.com/brands/asus/)[Linksys Routers →](https://routeriphub.com/brands/linksys/)[Cisco Routers →](https://routeriphub.com/brands/cisco/)[D-Link Routers →](https://routeriphub.com/brands/d-link/)[All Brand Hubs →](https://routeriphub.com/brands/)

### Free Networking Diagnostics & Tools

[Auto-Detect Gateway →](https://routeriphub.com/tools/detect-gateway/)[Subnet Calculator →](https://routeriphub.com/tools/subnet-calculator/)[Wi-Fi QR Code Generator →](https://routeriphub.com/tools/wifi-qr-code/)[Find Router IP →](https://routeriphub.com/find-router-ip/)

### Table of Contents

- [Start with the device that needs a steady address](https://routeriphub.com/howto/reserve-ip-address-on-router/#start-with-the-device-that-needs-a-steady-address)
- [Find the router that issues addresses](https://routeriphub.com/howto/reserve-ip-address-on-router/#find-the-router-that-issues-addresses)
- [Add the reservation](https://routeriphub.com/howto/reserve-ip-address-on-router/#add-the-reservation)
- [The rule saved but the address didn’t change](https://routeriphub.com/howto/reserve-ip-address-on-router/#the-rule-saved-but-the-address-didnt-change)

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

- [Router Login Page Shows “Your Connection Is Not Private” →](https://routeriphub.com/howto/router-login-connection-not-private/)
- [How to Change Your Router’s LAN IP Address Safely →](https://routeriphub.com/howto/change-router-lan-ip-address/)
- [How to Access Huawei Fiber Router Settings →](https://routeriphub.com/howto/access-huawei-fiber-router-settings/)
