# Smart Plug Won’t Connect to 2.4 GHz Wi-Fi? Try These Checks

Canonical HTML: https://routeriphub.com/howto/smart-plug-wont-connect-2-4-ghz-wifi/

Wi-Fi & Mesh 3 min read • [All Setup Guides](https://routeriphub.com/howto/)


[Image: A person holds a phone beside a smart plug in a wall outlet and a home Wi-Fi router.]

Start setup near the router. Photo-style example generated with Google Flow.

**Quick answer:** Use the last step that worked to find the problem. If the app can’t see the plug, check its setup mode and your phone’s permissions. If the app finds it but it won’t join, confirm the 2.4 GHz network and password. If it works near the router, test coverage in the final room.

| Where setup stops | First check | What tells you it worked |
| --- | --- | --- |
| The app never finds the plug | Select the exact model and follow its Wi-Fi or Bluetooth setup prompt. | The app identifies the plug and asks which home network to use. |
| The app finds the plug, but setup fails after you select Wi-Fi | Confirm the 2.4 GHz network name and credentials. | The app finishes setup and can switch the plug on and off. |
| It pairs beside the router, then goes offline in its final outlet | Move it back to the working outlet and check again without re-pairing. | If it comes back online there, investigate the final outlet or Wi-Fi coverage. |

## The app can’t find the plug

Start with one plug near the router. Select its exact model in the manufacturer’s app and follow the setup prompt. If the app asks you to join a temporary network broadcast by the plug, join only the network you can verify came from your plug and return to the app. That temporary network can show **No Internet** while setup is working.

If the app asks for Bluetooth, keep the phone close and check the app’s Bluetooth permission. For a trusted app on iPhone or iPad, also check **Settings → Privacy & Security → Local Network** if local discovery fails. [TP-Link’s Tapo setup help](https://www.tp-link.com/us/support/faq/2875/) distinguishes the Wi-Fi and Bluetooth paths. Check your model’s light pattern before holding a button down.

[Image: Close-up of a side setup button on an example smart plug seated in a wall outlet]

Check your model for the button location and setup-light pattern. Photo-style example generated with Google Flow.

## The app finds the plug, but it won’t join 2.4 GHz

Check the Wi-Fi name and password you selected in the app. A phone that is already online may be using another band, so that alone doesn’t tell you whether the plug can join. If you have separate names for each band, choose the 2.4 GHz one. If one name covers all bands, try the ordinary setup first.

On eero, if the plug still won’t join, use **Settings → Troubleshooting → My device won’t connect → My device is 2.4 GHz only** in the eero app. Finish pairing while the higher bands are paused. [eero’s support guide](https://eero.zendesk.com/hc/en-us/articles/360049983772-How-do-I-temporarily-hide-the-5-and-6-GHz-bands) says they return automatically after ten minutes, or sooner if you cancel.

Still getting a join error? Check the password independently. Try connecting another device that doesn’t already have that Wi-Fi password saved, and if it joins the exact network you picked but the plug doesn’t, check the plug’s supported security settings and whether the router reports a client limit. Guest networks can have limits. Such a limit can reject new devices while the ones already connected still work. Use a password-protected compatible IoT network if your equipment supports it; don’t disable Wi-Fi security.

## The plug joined, then went offline

Move it back to the same outlet near the router and wait for it to reconnect. Tap the power control in the app and check whether the plug actually responds. If it works there but goes offline again when you move it back, first confirm the final outlet has power, then check whether Wi-Fi reaches that outlet with the door closed and the plug behind any furniture where you plan to use it. Keep the saved setup.

If the vendor app still controls it but your local hub can’t see it, the plug may already be online. Check whether it is on a [guest network](https://routeriphub.com/howto/guest-wifi-network-setup/) that blocks communication to the hub. Leave those protections in place and choose a network that supports the control method you need.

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
