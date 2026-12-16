# TP-Link Powerline Adapters Not Pairing? Try This Test

Canonical HTML: https://routeriphub.com/howto/tp-link-powerline-adapters-not-pairing/

Troubleshooting 4 min read • [All Setup Guides](https://routeriphub.com/howto/)


[Image: Two Powerline adapters plugged directly into wall outlets on opposite sides of a desk with a router.]

Start with both adapters plugged directly into outlets in the same room. Photo-style example generated with Google Flow.

**Quick answer:** Plug both adapters directly into wall outlets in the same room. Keep an Ethernet device awake and watch the Powerline light. If the light comes on there but goes out when you move one adapter, bring it back. If the light returns, try another outlet before pressing Pair again.

## Run the same-room test before you reset anything

1. Plug both adapters directly into working wall outlets. Leave power strips, extension cords, and surge protectors out of the test.
2. Connect one adapter to a **LAN** port on the router. Connect the other to a laptop or another Ethernet device you can keep awake. Confirm Ethernet is linked before you read the status lights.
3. Find the **Powerline** light in your adapter’s manual. The Power light only tells you that the adapter has power; the Ethernet light tells you whether that port has a wired connection. Neither confirms that the two adapters can see each other.

| Same-room result | What to do next |
|---|---|
| Powerline light comes on | The adapters can see each other. Move only the second adapter. |
| Powerline light stays dark | Check for standby and incompatible models before pressing Pair. |
| Powerline light is on, but a wired port shows no link | Reseat the cable at that end. Try a known-good cable or another LAN port. |

## It worked in the first room. Why did it stop when you moved it?

Keep the router-side adapter where it is. Move the second adapter to the outlet you actually want to use, with the same test device awake. If the Powerline light goes out, bring that adapter back to the original outlet without pressing Pair.

| What happens on the return trip | What it tells you |
|---|---|
| The light comes back | The pair can still connect. Try another direct wall outlet near the destination. This test doesn’t tell you which breaker or part of the wiring is involved. |
| The light stays off | You haven’t reproduced the original connection. Recheck the original outlet, cable, and test device before blaming the destination. |

If no useful outlet holds the link, look at wired Ethernet or a [Wi-Fi extender](https://routeriphub.com/howto/install-wifi-extender/) placed where it can still receive a strong signal from your router.

## No Powerline light, even in the same room?

Wake the device attached to the second adapter and confirm its Ethernet connection is active. On the **TL-PA8010P V1**, the Powerline light can go out in standby, while the Power light flashes roughly once every 15 seconds. That pattern is specific to this hardware revision. [TP-Link TL-PA8010P V1 setup guide](https://static.tp-link.com/resources/document/TL-PA8010P_KIT_V1_QIG.pdf)

[Image: Close-up of a Powerline adapter’s status indicators and the Ethernet cable plugged into its bottom port.]

Identify the Powerline and Ethernet indicators in your model’s manual before interpreting a light. Photo-style example generated with Google Flow.

If you’re mixing adapters, read both model labels before retrying:

| The two adapters | What to check |
|---|---|
| TP-Link PG2400P (G.hn) and a HomePlug AV or AV2 unit | They won’t pair. They use different powerline standards. |
| Two adapters documented as compatible | Use the Pair sequence for the exact models and hardware versions. Don’t guess how long to hold the button; a longer press can remove or reset the adapter on some models. |

[TP-Link PG2400P compatibility specs](https://www.tp-link.com/uk/home-networking/powerline/pg2400p-kit/)

## The Powerline light is on, but there’s no internet

Turn off Wi-Fi on your test laptop so it can’t hide a failed Ethernet connection. Check that the router-side adapter’s Ethernet link is up. Then use a known-good cable to connect the laptop directly to a router LAN port and open a website.

If the website won’t open directly, troubleshoot the router or its internet connection first. If it opens directly but fails through Powerline, repeat the same-room test and check the Ethernet link at both ends. If the laptop can [reach your router’s settings page](https://routeriphub.com/howto/access-my-router-settings-page/) through the adapters but websites won’t open, the local connection is passing traffic. That alone doesn’t confirm internet access.

If wired internet works through the remote adapter but its Wi-Fi doesn’t, check that extender’s network name and wireless settings. The wired test has already shown that the adapters can carry traffic.

## FAQs

### Does a red Powerline light mean pairing failed?

On the TL-PA8010P V1, red means the adapters can see each other, but the connection is poor. Try another direct wall outlet and see whether the signal improves before re-pairing. If you have a different hardware version, use its LED chart rather than assuming red means the same thing.

### Do I need to pair them again every time I move one?

Usually, no. If the adapter reconnects when you return it to the original outlet, the pair still works. Try another wall outlet near the destination before pressing Pair. Re-pairing won’t fix a link that fails only when you move the adapter.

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

- [Run the same-room test before you reset anything](https://routeriphub.com/howto/tp-link-powerline-adapters-not-pairing/#run-the-same-room-test)
- [It worked in the first room. Why did it stop when you moved it?](https://routeriphub.com/howto/tp-link-powerline-adapters-not-pairing/#move-only-the-second-adapter)
- [No Powerline light, even in the same room?](https://routeriphub.com/howto/tp-link-powerline-adapters-not-pairing/#before-pairing-check-the-labels-and-wake-the-test-device)
- [The Powerline light is on, but there’s no internet](https://routeriphub.com/howto/tp-link-powerline-adapters-not-pairing/#the-lights-are-on-but-the-laptop-is-offline)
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
