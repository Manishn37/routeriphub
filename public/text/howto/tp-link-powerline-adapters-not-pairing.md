# TP-Link Powerline Adapters Not Pairing? Try This Test

Canonical HTML: https://routeriphub.com/howto/tp-link-powerline-adapters-not-pairing/

Troubleshooting 4 min read • [All Setup Guides](https://routeriphub.com/howto/)


[Image: Two Powerline adapters plugged directly into wall outlets on opposite sides of a desk with a router.]

Start with both adapters plugged directly into outlets in the same room. Photo-style example generated with Google Flow.

**Quick answer:** Plug both adapters straight into working wall outlets in the same room and check the Powerline light with an Ethernet device awake. If it comes on there but goes out when you move the second adapter, test the destination outlet. If it’s dark in both places, check standby and compatibility before re-pairing.

| What you see | What to check next |
| --- | --- |
| Powerline light is off and the attached device is asleep | Wake the device, confirm Ethernet is active, and check the light again. |
| Powerline lights stay off on both adapters in the same room | Confirm both adapters use compatible standards and follow their pairing instructions. |
| Powerline lights work in the first room but go out in the next | Bring the remote unit back to confirm the original link, then try a different destination outlet. |
| Powerline light is on, but Ethernet light is off | Check the cable and the attached device or router port. |

## Before pairing: check the labels and wake the test device

Start with the model numbers. TP-Link’s [PG2400P documentation](https://www.tp-link.com/uk/home-networking/powerline/pg2400p-kit/) confirms it uses G.hn, which won’t pair with HomePlug AV or AV2 adapters. A matching TP-Link logo doesn’t establish compatibility.

Keep the laptop or other Ethernet device awake as you check the lights. The [TL-PA8010P V1 quick-start guide](https://static.tp-link.com/resources/document/TL-PA8010P_KIT_V1_QIG.pdf) says its Powerline light can go dark in power-saving mode and the Power light blinks about once every 15 seconds. That pattern is for this revision. Check your own manual before deciding a dark light means the pair is gone.

[Image: Close-up of a Powerline adapter’s status indicators and the Ethernet cable plugged into its bottom port.]

Identify the Powerline and Ethernet indicators in your model’s manual before interpreting a light. Photo-style example generated with Google Flow.

## Run the same-room test

1. Put each adapter directly into a working wall outlet in the same room. Leave power strips, extension cords and surge protectors out of the test.
2. Connect the first adapter to a LAN port on the router. Connect an awake laptop or other Ethernet device to the second adapter and check that both Ethernet connections are up.
3. Wait for the Powerline indicators. If they’re already on, skip pairing. If they stay dark on compatible, awake adapters, use the Pair button sequence for those exact hardware versions. Avoid an improvised long press, which can remove an adapter from its network or reset it on some versions.

## Move only the second adapter

Keep the router-side adapter and cable where they are. Move the second adapter to the destination outlet and check the same light with your test device awake. If it goes dark, bring it back to the original outlet.

Does the light come back? The pair still works. If the same pair and the same awake laptop lose the link only when you change outlets, try another direct wall outlet in the destination area, because the test points to the electrical path without identifying a particular breaker or wiring defect. If no useful outlet works, consider a [Wi-Fi extender](https://routeriphub.com/howto/install-wifi-extender/) where it can still pick up a strong router signal.

## The lights are on, but the laptop is offline

Test the same laptop with a known-good cable directly on a router LAN port. If it can open a website there, move the laptop and cable back to the remote adapter. Turn off laptop Wi-Fi for the test and try the same site so you know the result came over Ethernet.

If wired access works but Wi-Fi from a Powerline extender doesn’t, check its wireless network name and settings. The electrical link has already passed the wired test.

## FAQs

### What does a red Powerline light mean?

On models such as the TL-PA8010P V1, red means the Powerline connection is poor. The units can still see each other. Use the LED chart for your hardware version, then repeat the same-room check or try another direct outlet before pairing again.

### Do I need to pair the adapters every time I move one?

Usually no. If they link in the first room and stop at the destination, try the original outlets again with the connected device awake. A working link in the original room tells you to focus on the outlet path before touching Pair.

VB

Site Owner [Vikas Behl](https://routeriphub.com/authors/vikas-behl/) 12+ Yrs Exp

Senior Technical Support & Network Engineer

Sources TP-Link PG2400P documentation and TL-PA8010P V1 setup guide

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

- [Before pairing: check the labels a&hellip;](https://routeriphub.com/howto/tp-link-powerline-adapters-not-pairing/#before-pairing-check-the-labels-and-wake-the-test-device)
- [Run the same-room test](https://routeriphub.com/howto/tp-link-powerline-adapters-not-pairing/#run-the-same-room-test)
- [Move only the second adapter](https://routeriphub.com/howto/tp-link-powerline-adapters-not-pairing/#move-only-the-second-adapter)
- [The lights are on, but the laptop&hellip;](https://routeriphub.com/howto/tp-link-powerline-adapters-not-pairing/#the-lights-are-on-but-the-laptop-is-offline)
- [Frequently Asked Questions](https://routeriphub.com/howto/tp-link-powerline-adapters-not-pairing/#faqs)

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

- [Fix Jio AirFiber Internet →](https://routeriphub.com/howto/jio-airfiber-connected-no-internet/)
- [Beryl AX Hotel Wi-Fi Login →](https://routeriphub.com/howto/gl-inet-beryl-ax-192-168-8-1-hotel-wifi/)
- [TP-Link Deco Red Light →](https://routeriphub.com/howto/tp-link-deco-red-light/)
