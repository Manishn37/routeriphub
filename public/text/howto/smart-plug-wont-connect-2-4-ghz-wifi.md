# Smart Plug Won’t Connect to 2.4 GHz Wi-Fi? Try These Checks

Canonical HTML: https://routeriphub.com/howto/smart-plug-wont-connect-2-4-ghz-wifi/

Wi-Fi & Mesh 3 min read • [All Setup Guides](https://routeriphub.com/howto/)


[Image: A person holds a phone beside a smart plug in a wall outlet and a home Wi-Fi router.]

Start setup near the router. Photo-style example generated with Google Flow.

**Quick answer:** Check where setup stopped before changing the router. If the app can’t find the plug, check setup mode and phone permissions. If it finds the plug but pairing fails, verify the 2.4 GHz network and password. If the plug only works near the router, test the final outlet and Wi-Fi coverage.

| Where setup stops | First check | What tells you it worked |
| --- | --- | --- |
| The app never finds the plug | Select the exact model and follow its Wi-Fi or Bluetooth setup prompt. | The app identifies the plug and asks which home network to use. |
| The app finds the plug, but setup fails after you select Wi-Fi | Confirm the 2.4 GHz network name and credentials. | The app finishes setup and the plug responds to an on/off command. |
| It pairs beside the router, then goes offline in its final outlet | Move it back to the working outlet without re-pairing. | If it reconnects there, check outlet power and Wi-Fi coverage in the final room. |
| The vendor app works, but a local hub can’t see the plug | Check the networks the plug and hub are connected to. | The hub discovers or controls the plug on a network that allows local communication. |

## The app can’t find the plug

Start with one plug near the router and select its exact model in the manufacturer’s app. If the app asks you to join a temporary Wi-Fi network broadcast by the plug, verify the name against the app or manual, join it, then go straight back to the app. **No Internet** is normal on that temporary network. If your phone switches away from it before the app finds the plug, rejoin it and try the discovery step again.

For Bluetooth setup, keep the phone close and check Bluetooth permission for the app. For a trusted app on iPhone or iPad, check **Settings → Privacy & Security → Local Network** if local discovery fails. [TP-Link’s Tapo setup help](https://www.tp-link.com/us/support/faq/2875/) distinguishes these setup paths. Look up your exact model’s setup light before holding the button down: a long press that resets one plug isn’t a general pairing instruction.

[Image: Close-up of a side setup button on an example smart plug seated in a wall outlet]

Check your model for the button location and setup-light pattern. Photo-style example generated with Google Flow.

## The app finds the plug, but it won’t join 2.4 GHz

Check the Wi-Fi name and password inside the app. A phone that’s already online may be using 5 or 6 GHz, so its connection doesn’t prove the plug can join. If the bands have separate names, pick the 2.4 GHz name. If they share one name, try normal setup before changing the router. If separate names are necessary, use the [Wi-Fi band-splitting steps](https://routeriphub.com/howto/separate-2-4-ghz-and-5-ghz-wifi/). For Deco systems, see [how to connect 2.4 GHz smart devices](https://routeriphub.com/howto/connect-2-4-ghz-smart-devices-tp-link-deco/).

On eero, open **Settings → Troubleshooting → My device won’t connect → My device is 2.4 GHz only** and finish pairing while the higher bands are paused. [eero’s support guide](https://eero.zendesk.com/hc/en-us/articles/360049983772-How-do-I-temporarily-hide-the-5-and-6-GHz-bands) says they return after ten minutes, or sooner if you cancel. Once they’re back, send an on/off command from the app and confirm the plug still responds. You shouldn’t need to leave the higher bands paused.

If the same error comes back, try the exact Wi-Fi name and password on another device that hasn’t saved those credentials. A successful connection checks the credentials, but it doesn’t prove that the plug supports the router’s security mode. Compare the plug’s documented security requirements with the router settings, and check whether the selected network has hit a device limit. Some guest networks reject new devices while those already connected keep working. If you need a separate compatible IoT network, keep it password-protected. Don’t remove Wi-Fi security to get through setup.

## The plug joined, then went offline

Move the plug back to the outlet where setup worked and give it time to reconnect. Tap the power control in the app and check for a physical response or relay click if your model makes one. If it works there, check that the final outlet has power before blaming Wi-Fi. Test in the actual location with the door closed and any furniture back in place. Keep the saved setup for both tests so you’re only changing the location.

If the vendor app still controls the plug but a local hub can’t find it, don’t pair it again yet. An app that controls the plug through the vendor’s cloud can work even when a hub on your home network can’t reach it. If they’re on different networks, check whether the [guest network](https://routeriphub.com/howto/guest-wifi-network-setup/) blocks access to your home network. If both are on the same guest network, check whether it blocks devices on that network from talking to each other. Those are separate settings on some routers. Keep the protections in place and choose a network that supports the kind of control your hub needs.

## FAQs

### Does my phone have to stay on 2.4 GHz?

Usually no. Follow the app’s instructions during pairing. Afterward, the plug stays on its supported band while your phone can normally use another band on the same home network. A phone on a separate guest network may not be able to control a plug locally.

### Do I need to reset my router after changing the Wi-Fi password?

No. The plug still has its old Wi-Fi details saved. Update the network in the approved app if the model offers that option, or put the plug into its documented setup mode again. Keep the router and other devices working while you reconnect the plug.

VB

Site Owner [Vikas Behl](https://routeriphub.com/authors/vikas-behl/) 12+ Yrs Exp

Senior Technical Support & Network Engineer

Sources TP-Link Tapo and eero support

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

- [The app can’t find the plug](https://routeriphub.com/howto/smart-plug-wont-connect-2-4-ghz-wifi/#the-app-can-t-find-the-plug)
- [The app finds the plug, but it won&hellip;](https://routeriphub.com/howto/smart-plug-wont-connect-2-4-ghz-wifi/#the-app-finds-the-plug-but-it-won-t-join-2-4-ghz)
- [The plug joined, then went offline](https://routeriphub.com/howto/smart-plug-wont-connect-2-4-ghz-wifi/#the-plug-joined-then-went-offline)
- [Frequently Asked Questions](https://routeriphub.com/howto/smart-plug-wont-connect-2-4-ghz-wifi/#faqs)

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
- [TP-Link Deco Red Light →](https://routeriphub.com/howto/tp-link-deco-red-light/)
- [Windows Wi-Fi: No Internet →](https://routeriphub.com/howto/wifi-connected-no-internet-windows/)
