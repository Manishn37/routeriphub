# How to Change Your Router’s LAN IP Address Safely

Canonical HTML: https://routeriphub.com/howto/change-router-lan-ip-address/

Login & Access 6 min read • [All Setup Guides](https://routeriphub.com/howto/)


Connect a computer to the router by Ethernet, record the current LAN address and DHCP range, then choose an unused private network that won’t overlap with the upstream router. Change the **LAN IP**, check the DHCP range and reconnect using the new gateway address. Expect a brief interruption.

[Image: Two home routers and a laptop connected with Ethernet cables]

Check which router needs a different LAN subnet before editing its settings.

## Do you need to change the router’s address?

If a printer keeps moving to a different IP, reserve the printer’s address on the router. If you want websites to see a different public address, changing your LAN IP won’t do that. If the address changed unexpectedly rather than as part of your plan, [compare the gateway and WAN readings](https://routeriphub.com/howto/router-ip-address-keeps-changing/) first. A common reason to change the LAN is a conflict between two routers.

For example, suppose a provider gateway uses [192.168.1.1](https://routeriphub.com/ip/192-168-1-1/) and the separate router plugged into it also uses that network on its home side. If both units need to stay in router mode, you can give the second router a different LAN range.

If you only want the second box to extend Wi-Fi, check the [access point setup guide](https://routeriphub.com/howto/two-routers-access-point-mode/) first. That setup usually leaves the main router in charge of addressing.

## Plan the change before you click Save

Make the change from home using a device you control. Pause calls and downloads. Save a configuration backup if your router supports it, then record the current settings somewhere you can read without internet access.

| Record this | Why it matters |
| --- | --- |
| Router LAN IP and subnet mask | You’ll need both to recognize the current network. |
| WAN address and upstream network | Choose a LAN range that doesn’t overlap with them. |
| Existing local forwarding rules and saved device addresses | Record dependencies so you can review them after the change. |
| DHCP pool and address reservations | Clients will need addresses that fit the new range. |
| Printers, cameras, access points and servers with fixed IPs | Manually assigned devices can remain on the old network. |

### Example for two home routers

This example assumes a subnet mask of `255.255.255.0` on both networks. The provider gateway keeps its original settings. First confirm that the proposed range is unused, including on any VPN network you need to reach.

| Setting | Before | After |
| --- | --- | --- |
| Provider gateway | `192.168.1.1` | `192.168.1.1` |
| Second router’s LAN IP | `192.168.1.1` | `192.168.20.1` |
| Second router’s DHCP pool | `192.168.1.100–199` | `192.168.20.100–199` |

Changing the second router to `192.168.1.2` would give it a different final number but leave the two address ranges overlapping with this mask. A different local network resolves that particular overlap.

[Image: Notepad with worked gateway change from 192.168.1.1 to 192.168.20.1 and mask 255.255.255.0]

Write down the old address and mask before making a planned change.

## Change the LAN address and reconnect

1. Plug the computer into a LAN port on the router you intend to change. Turn off the computer’s Wi-Fi temporarily. [Open the router’s settings](https://routeriphub.com/howto/access-my-router-settings-page/) and confirm the model before editing anything.
2. On supported [TP-Link routers](https://www.tp-link.com/us/support/faq/67/), open **Advanced → Network → LAN**. Older interfaces may show **Network → LAN**. On [ASUS](https://www.asus.com/us/support/faq/1011245/), go to **LAN → LAN IP**.
3. Enter the planned address in the LAN IP field. Leave the internet or WAN settings alone. Check the subnet mask and any proposed DHCP changes.
4. Follow the model’s prompts to save or apply. Some routers adjust the DHCP pool automatically. Others need a separate edit. If the interface rejects the new range, stop and check the model’s instructions before continuing.
5. Wait for the router to finish applying the change. If the computer normally gets its address automatically and still has the old lease, unplug and reconnect its Ethernet cable. Check the [current default gateway](https://routeriphub.com/find-router-ip/) again.
6. Open the new address and confirm the expected router model before signing in. Verify the new LAN address and DHCP pool, then test a website from a second device and a local dependency such as a printer or NAS. Restore Wi-Fi on the computer.

[Image: Windows command prompt showing sample default gateway 192.168.20.1 beside a printer]

Check the actual Default Gateway after reconnecting, then test a local device.

## The old page disappeared. What should I see now?

| Result | Next check |
| --- | --- |
| The computer shows the new gateway | Open that exact number in a fresh tab and replace your old bookmark. |
| The computer still shows the old gateway | Check the active adapter, automatic addressing and which router the cable reaches. |
| There’s no gateway | Wait for startup, reconnect and check whether another device receives an address. If none does, use the manufacturer’s local recovery instructions. |
| Internet works but the printer is missing | Update the printer’s fixed IP or reservation and check the computer’s saved printer address. |

### What else should I update?

[TP-Link’s Archer AX10 and AX1500 guide](https://www.tp-link.com/us/user-guides/archer-ax10%26ax1500_v1/chapter-12-customize-your-network-settings) warns that existing reservations and forwarding settings may need reconfiguration when the subnet changes. Review only existing rules you still need, saved local URLs and any settings that refer to old device addresses. Don’t enable new internet access to local devices. Test one affected device at a time. If you need to undo the change and can still sign in at the new address, restore the recorded LAN address and DHCP range together. Reconnect your computer and open the original address. Remember that this also brings back any overlap you started with.

*RouterIPHub editorial guidance based on manufacturer documentation; the address ranges above are a worked example, not a device test.*

VB

Site Owner [Vikas Behl](https://routeriphub.com/authors/vikas-behl/) 12+ Yrs Exp

Senior Technical Support & Network Engineer

Sources TP-Link and ASUS router documentation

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

- [Do you need to change the router’s address?](https://routeriphub.com/howto/change-router-lan-ip-address/#do-you-need-to-change-the-routers-address)
- [Plan the change before you click Save](https://routeriphub.com/howto/change-router-lan-ip-address/#plan-the-change-before-you-click-save)
- [Change the LAN address and reconnect](https://routeriphub.com/howto/change-router-lan-ip-address/#change-the-lan-address-and-reconnect)
- [The old page disappeared. What should I see now?](https://routeriphub.com/howto/change-router-lan-ip-address/#the-old-page-disappeared-what-should-i-see-now)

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

- [How to Access Huawei Fiber Router Settings →](https://routeriphub.com/howto/access-huawei-fiber-router-settings/)
- [AT&T Device Access Code Not Working? →](https://routeriphub.com/howto/att-device-access-code-not-working/)
- [192.168.1.1 Admin Password Incorrect? What to Try →](https://routeriphub.com/howto/192-168-1-1-admin-password-incorrect/)
