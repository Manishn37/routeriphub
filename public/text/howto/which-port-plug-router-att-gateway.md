# Which Port Do I Plug My Router Into on an AT&T Gateway?

Canonical HTML: https://routeriphub.com/howto/which-port-plug-router-att-gateway/

Resets & ISP Bridge 5 min read • [All Setup Guides](https://routeriphub.com/howto/)


Connect an **Ethernet LAN port on the AT&T gateway** to the **WAN or Internet port on your own router**. On a BGW320, use the blue 5Gb LAN port when both devices support a link above 1 Gbps. A yellow gigabit LAN port works for a standard gigabit connection. Leave the incoming fiber or ONT cable where it is.

## Correct Connection

```
AT&T gateway Ethernet LAN → Ethernet cable → your router WAN / Internet
```

The AT&T gateway still handles the connection to your internet service. The cable above connects your router to that gateway; it doesn’t replace the fiber or the gateway itself. If the AT&T connection already works, leave its incoming connection and power alone while seating the new Ethernet cable.

Make sure your router is in **router mode** for this diagram. If you’re adding Wi-Fi coverage and want the AT&T gateway to keep managing all devices, use your router’s documented [access-point mode](https://routeriphub.com/howto/two-routers-access-point-mode/). Its uplink port can differ from the router-mode port. Follow the app or manual rather than assuming every access point uses the same jack.

## Which AT&T Port to Use

The BGW320 has three yellow gigabit LAN ports and a blue LAN port labeled **5Gb**. Follow labels rather than resemblance: the red **ONT** jack can accept an Ethernet plug, but it is the gateway’s incoming WAN port. The [Nokia BGW320-505 product guide](https://fccid.io/2ADZRBGW320/User-Manual/User-Manual-4471406.pdf#page=38) shows these jacks separately. Check the label on your unit, particularly if its ports look different from a product photo.

| Your connection | AT&T gateway end | Your router end | What to check |
| --- | --- | --- | --- |
| BGW320 with gigabit service or a gigabit-only router | A yellow Ethernet LAN port | WAN / Internet | The router reports a link at 1 Gbps, if it shows a link-rate value. |
| BGW320 with faster service and a compatible router | Blue 5Gb Ethernet LAN port | The port assigned as multi-gig WAN | Check the actual negotiated rate. A port advertised at a higher maximum may not support every intermediate Ethernet speed. |
| BGW210 or another gateway | A port the model labels Ethernet LAN | WAN / Internet | Use your model’s manual to identify LAN ports and their speed. Don’t assume it has the BGW320’s blue port. |

A link rated at 1 Gbps normally delivers less than 1 Gbps of measured application traffic. That figure describes the cable between these two devices, not the speed of every device connected straight to the AT&T gateway. With a 2.5 Gbps WAN link, for example, a single connection behind your router can’t use a full 5 Gbps of service. Check the router’s WAN **and** LAN capabilities if one wired computer needs multi-gig speeds.

### Do Not Plug Your Router Into These Sockets

- The **fiber/SFP** bay or **red ONT** port is for the connection coming into the gateway. Don’t unplug or move the existing service cable.
- The **phone** jack is for voice service. It doesn’t hand off internet service to your router.
- A **USB** connector and the power input also aren’t network ports. Use an Ethernet jack labeled LAN.

## How to Connect Your Router (Step-by-Step)

### Check That the Gateway Works

Before changing anything, open a known-working site from a device connected to the AT&T gateway. If that connection already fails, a second router won’t restore it. Resolve the gateway or service problem first. Write down which mode your personal router is in if you may need to undo the setup.

### Connect Ethernet Cable to AT&T Gateway LAN

Choose an unused LAN port and push in the connector until it clicks. Use a known-good Ethernet cable rated for the speeds and distance in your setup. For a multi-gig plan on BGW320, start with the blue jack, then measure the link rather than assuming that buying a different cable will fix it.

### Connect Opposite End to Router WAN/Internet Port

Look for **WAN**, **Internet** or a globe icon. On hardware with a configurable WAN/LAN jack, the label alone isn’t enough: select the intended port in the router’s setup screen. Leave the rest of the router’s LAN ports available for your own wired devices.

### If Needed, Restart the AT&T Gateway First

A reboot isn’t required just to insert a cable. If a link or lease won’t come up and you choose to reboot, expect service to pause for everyone using it. Restart the gateway first and wait for its service indicator to reach the normal state documented for that model. Don’t use the factory-reset button.

### Power On Your Third-Party Router

If it was already on, check its WAN status before rebooting it. In a normal setup behind this gateway the router’s WAN should obtain addressing automatically. On a BGW320, a lit Ethernet link indicator shows a connected device; it doesn’t prove that your router has an address or that internet service is up. If the personal router’s WAN IPv4 remains zero, [diagnose a missing WAN address](https://routeriphub.com/howto/router-wan-ip-0-0-0-0/) before changing modes.

### Connect Your Device and Test Access

Join the personal router’s Wi-Fi by name or plug the test computer into one of its LAN ports. Open two websites and check the personal router’s WAN page. If websites load but the WAN IPv4 address is in the gateway’s private LAN range, that’s a working connection behind another router. It’s a separate question whether you want to change that routing arrangement.

## Avoid Double NAT: When IP Passthrough Helps

If both boxes are routing, traffic from your personal router’s LAN may be translated twice. This is called double NAT. Everyday browsing can work under double NAT, so a working setup doesn’t need to change just because two boxes are connected.

| What you want | Configuration worth considering |
| --- | --- |
| More Wi-Fi coverage with one home network | Keep the AT&T gateway routing and use the other unit’s supported access-point mode. |
| A separate network for your own router and no need for incoming access | Router mode can work behind the gateway without changing passthrough. Ensure the two LAN subnets differ. |
| Personal router handles your network and needs the gateway-assigned WAN IPv4 address | On a supported model, consider IP Passthrough to the router’s WAN interface. Keep the personal router’s firewall on. |

Double NAT can complicate some inbound connections or games. It does not automatically break every VPN, game or smart-home device. IP Passthrough is also not the same as removing the AT&T gateway or bridging every downstream device. It hands the gateway-assigned WAN address to the selected device; other clients can still use the gateway’s private network.

## How to Enable IP Passthrough on an AT&T Gateway

These steps apply to BGW210/BGW320 firmware with **Firewall → IP Passthrough**. If the control isn’t present, check your exact model with AT&T rather than substituting another model’s procedure. Do the change while you can still connect to the gateway directly, and note the current setting so you can roll it back.

### Connect to the AT&T Gateway

Use a gateway LAN port or its Wi-Fi. If the personal router is already connected, make sure you’re connected to the gateway itself for these changes, not just the router’s downstream Wi-Fi.

### Open the Gateway Management Page

On the gateway’s network, type [192.168.1.254](https://routeriphub.com/ip/192-168-1-254/) in the address bar using the local management address for your model. Confirm the screen belongs to your own AT&T gateway before entering anything. If that address doesn’t open, use the gateway’s label or [model login help](https://routeriphub.com/isp/att-fiber-gateway-login-admin-access/) rather than forcing a different address.

### Navigate to Firewall Settings

Open **Firewall** and then **IP Passthrough**. Don’t disable packet filters or your router’s firewall to get through these steps. AT&T documents a dedicated setting for the selected device.

### Authenticate with Device Access Code

If prompted, use the gateway’s **Device Access Code**, or the replacement you set. It isn’t necessarily the Wi-Fi password. Keep it private and don’t post a photo of the label when troubleshooting.

### Configure Passthrough Parameters

In **Allocation Mode**, choose **Passthrough**. In **Passthrough Mode**, choose **DHCPS-fixed**. Pick the personal router’s actual **WAN MAC address** for the Ethernet WAN port you’re using, then save the setting. Get the MAC from its Internet or WAN status page or the documentation for that port. The Wi-Fi or LAN MAC may be different, and guessing from the last character can select the wrong device.

The personal router’s Internet connection should be set to obtain its address via DHCP. The fixed choice on the gateway identifies the one device receiving the lease; it doesn’t mean you should manually type a static WAN address into your own router. See [AT&T’s model guidance](https://www.att.com/support/article/internet/KM1322413/).

### Decide Whether to Keep AT&T Gateway Wi-Fi

IP Passthrough doesn’t turn off the gateway’s Wi-Fi. Keep it on if devices still depend on it. If you intend to use only the personal router’s network, move those devices first and confirm you can reach the gateway by Ethernet before disabling its Wi-Fi. This is a separate choice, not a passthrough requirement.

### Save Settings and Renew the Router’s WAN Lease

Follow any restart prompt from the gateway, let it reconnect, then renew the personal router’s WAN lease or restart that router. Check its WAN IPv4 address against the gateway’s broadband IPv4 address and open a website from the personal router’s network. That confirms the address and ordinary internet connection; it doesn’t guarantee any particular inbound service works.

If the setting interrupts service, reconnect directly to the AT&T gateway and restore the allocation mode you recorded. Save it and renew the router’s lease again. A factory reset isn’t needed to reverse this change.

## Common Mistakes to Avoid

**Overlapping LAN subnets.** If the personal router’s LAN and the AT&T gateway LAN are both using the same private subnet, the router may not know which side to reach. In router mode, put the personal LAN on a free private subnet using its own setup guide. Changing that address will disconnect current clients briefly. If you just want one network, use access-point mode instead.

**Treating WAN link rate as a speed test.** The port status can show a 2.5 Gbps link while Wi-Fi or a downstream Ethernet port is slower. Check each link in the path. If the WAN status itself shows 100 Mbps unexpectedly, reseat the plug and try a known-good cable and port before changing firewall or IP settings.

**Mixing separate networks unintentionally.** Devices on AT&T Wi-Fi and devices behind the personal router can still reach the internet. They may not discover each other locally. For devices such as a phone and its printer, try joining both to the same LAN before troubleshooting the hardware.

## Troubleshooting Connection Issues

| What you see | First check | What to do next |
| --- | --- | --- |
| No Ethernet link | Check that both devices have power, both plugs click in, and the router jack is assigned to WAN. | Try a known-good cable; test an alternate LAN port. Don’t move the service cable. |
| Link is up but your router has no WAN address | Confirm its Internet type is DHCP and that the gateway already works directly. | Renew the router’s WAN lease and check that the two LAN subnets aren’t overlapping. |
| Personal router has a private WAN IPv4 and internet works | Check whether IP Passthrough was configured, and whether it was needed. | Leave a working setup alone if you only need everyday internet. If you configured passthrough, confirm the selected WAN MAC and renew the lease. |
| Speed stops near gigabit | Read both the negotiated WAN rate and the test computer’s wired link rate. | Check for a yellow gigabit gateway port, a gigabit-only router port or an intermediate switch. |
| Gateway works but a printer or local app can’t see a device | Check which Wi-Fi or LAN each device uses. | Put them on the same intended network before trying settings changes. |

If the gateway connection works by itself but fails through your router, keep the test on Ethernet until you know which step fails. A Wi-Fi device can remain attached to the wrong saved network even after you move the cable. Check the network name before attributing a speed result to the new router. For the first speed check, pause large downloads and compare a wired test behind the personal router with a wired test at the gateway. If either Ethernet adapter reports only 1 Gbps, that test cannot establish whether the service itself is delivering 2 or 5 Gbps.

## FAQs

### Which port do I plug into on an AT&T BGW320 gateway?

Connect a gateway Ethernet LAN port to your own router's WAN port. Use the blue 5Gb LAN port when you need and can negotiate more than gigabit. A yellow LAN port works for gigabit service or for a router with a gigabit WAN port.

### Can I plug my router into the green or fiber port on an AT&T gateway?

No. The phone connector and the optical connection aren't Ethernet LAN outputs. On a model with a separate red ONT Ethernet port, that jack is an incoming connection, not a port for your personal router.

### What is the blue Ethernet port on the AT&T BGW320?

It's the multi-gig Ethernet LAN port, labeled 5Gb on BGW320 hardware. It can give a compatible router more than a gigabit of wired link capacity. Actual throughput depends on what speed the ports negotiate and on the rest of the network.

### Why is my internet limited to 1 Gbps on an AT&T 2 Gig or 5 Gig plan?

Check the wired link rate in your router's WAN status. A yellow gigabit gateway port or gigabit-only router port explains a 1 Gbps link. If the WAN link is faster, look at the router's LAN port, the test device and any switch between them.

### Why do I need to enable IP Passthrough on my AT&T gateway?

You normally don't need it just to get online or extend Wi-Fi. Use it when your supported gateway needs to supply its WAN IPv4 address to your own router. If you only want more Wi-Fi coverage on the same network, access-point mode is usually the simpler fit.

### Will IP Passthrough turn off Wi-Fi on my AT&T gateway?

No. The gateway Wi-Fi settings are separate. Leave them enabled if devices still use them. If you decide to disable them, move those clients and arrange a wired way to manage the gateway first.

## The Bottom Line

Connect LAN on the AT&T gateway to WAN on your router. Confirm the link first, then the router’s WAN address, then that a client can browse. A BGW320’s blue 5Gb port is useful when both ends support multi-gig Ethernet. Change IP Passthrough only when you need the personal router to receive the WAN IPv4 address.

VB

Site Owner [Vikas Behl](https://routeriphub.com/authors/vikas-behl/) 12+ Yrs Exp

Senior Technical Support & Network Engineer

Sources Nokia and Humax BGW320 product guides and AT&T support documentation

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

- [Correct Connection](https://routeriphub.com/howto/which-port-plug-router-att-gateway/#correct-connection)
- [Which AT&T Port to Use](https://routeriphub.com/howto/which-port-plug-router-att-gateway/#which-att-port-to-use)
- [How to Connect Your Router (Step-b&hellip;](https://routeriphub.com/howto/which-port-plug-router-att-gateway/#how-to-connect-your-router)
- [Avoid Double NAT: Why IP Passthrou&hellip;](https://routeriphub.com/howto/which-port-plug-router-att-gateway/#avoid-double-nat)
- [How to Enable IP Passthrough on an&hellip;](https://routeriphub.com/howto/which-port-plug-router-att-gateway/#enable-ip-passthrough)
- [Common Mistakes to Avoid](https://routeriphub.com/howto/which-port-plug-router-att-gateway/#common-mistakes)
- [Troubleshooting Connection Issues](https://routeriphub.com/howto/which-port-plug-router-att-gateway/#troubleshooting)
- [Frequently Asked Questions](https://routeriphub.com/howto/which-port-plug-router-att-gateway/#faqs)
- [The Bottom Line](https://routeriphub.com/howto/which-port-plug-router-att-gateway/#bottom-line)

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

- [Router Factory Reset →](https://routeriphub.com/howto/30-second-hard-factory-reset/)
- [Fiber ONT Bridging →](https://routeriphub.com/howto/fiber-ont-bridge-mode-setup/)
- [IPv6 Gateway Discovery →](https://routeriphub.com/howto/ipv6-default-gateway-discovery/)

VB

[Vikas Behl](https://routeriphub.com/authors/vikas-behl/) Network Support Engineer • 12+ Yrs

Port labels and setup steps checked against product guides and AT&T support.
