# Smart Plug Won’t Connect to 2.4 GHz Wi-Fi? Try These Checks

Canonical HTML: https://routeriphub.com/howto/smart-plug-wont-connect-2-4-ghz-wifi/

Wi-Fi & Mesh 3 min read • [All Setup Guides](https://routeriphub.com/howto/)


[Image: A person holds a phone beside a smart plug in a wall outlet and a home Wi-Fi router.]

Start setup near the router. Photo-style example generated with Google Flow.

If the setup app sees your smart plug but can’t connect it, start with the Wi-Fi band and password. If the app can’t find the plug at all, check setup mode first. Those are different problems, and neither calls for a router reset.

## The app can’t find the plug

Plug it into an outlet near the router and set up one new plug at a time. Check the model number on the plug, then select that model in the manufacturer’s app. Look up its setup light and follow the app’s instructions. Some models use Bluetooth to get started; others ask your phone to join a temporary Wi-Fi network broadcast by the plug. A temporary network showing “No Internet” isn’t necessarily a problem. If your phone keeps leaving it, turn off mobile data briefly and switch it back on after setup.

TP-Link’s [Tapo setup troubleshooting](https://www.tp-link.com/us/support/faq/2875/) covers setup and discovery issues. On iPhone or iPad, check **Settings → Privacy & Security → Local Network** for the trusted manufacturer app if it can’t find the plug. Use the guide for your exact model before holding down a button: a long press can erase existing settings.

[Image: Close-up of a side setup button on an example smart plug seated in a wall outlet]

Check your model for the button location and setup-light pattern. Photo-style example generated with Google Flow.

## The app sees the plug but can’t join your Wi-Fi

- **If your router has separate Wi-Fi names:** Select the 2.4 GHz network in the plug app. If your plug’s setup instructions ask you to join that network on your phone, do that before retrying. Enter the password for that exact network, not the router’s admin password.
- **If all the bands use one name:** Try normal setup first. A shared name doesn’t mean that 2.4 GHz is off. If the app can’t finish, see whether your router has a temporary 2.4 GHz setup option. On eero, open **Settings → Troubleshooting → My device won’t connect → My device is 2.4 GHz only**. Start the temporary pause, then retry setup before the timer ends. [eero’s instructions](https://eero.zendesk.com/hc/en-us/articles/360049983772-How-do-I-temporarily-hide-the-5-and-6-GHz-bands) say the higher bands return automatically after up to ten minutes; other devices may briefly reconnect.
- **If the plug keeps rejecting the right password:** Test that password by joining the same Wi-Fi on another device. Then check the plug’s security requirements if your network is WPA3-only. If your router and plug support it, use a password-protected IoT network with the compatible security setting. Don’t turn off Wi-Fi security or weaken your main network just for the plug.

Once it pairs, test it in the outlet you actually plan to use. If it works near the router but shows offline in that room, check coverage before pairing again.

Thinking of using guest Wi-Fi? Check how your [guest network](https://routeriphub.com/howto/guest-wifi-network-setup/) separates devices before pairing.

## FAQs

### Does my phone have to stay on 2.4 GHz?

Usually not. Some apps require it during setup. Afterward, your phone can normally use a different band on the same network.

### Can I put the plug on guest Wi-Fi?

It depends on the plug and how your guest network separates devices. Cloud control may work while local discovery or a local smart-home hub can’t reach it.

### Do I need to reset the router after changing my Wi-Fi password?

No. Update the plug’s saved network through its app, or follow its model-specific Wi-Fi setup procedure again.

## The Bottom Line

If the app can’t see the plug, check setup mode. If the plug appears but won’t join, verify the 2.4 GHz network and its password before changing router settings.

VB

Site Owner [Vikas Behl](https://routeriphub.com/authors/vikas-behl/) 12+ Yrs Exp

Senior Technical Support & Network Engineer

Sources TP-Link Tapo and eero support

Updated Dec 15, 2026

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
- [The app sees the plug but can’t jo&hellip;](https://routeriphub.com/howto/smart-plug-wont-connect-2-4-ghz-wifi/#the-app-sees-the-plug-but-can-t-join-your-wi-fi)
- [Frequently Asked Questions](https://routeriphub.com/howto/smart-plug-wont-connect-2-4-ghz-wifi/#faqs)
- [The Bottom Line](https://routeriphub.com/howto/smart-plug-wont-connect-2-4-ghz-wifi/#bottom-line)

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
