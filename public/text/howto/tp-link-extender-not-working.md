# TP-Link Extender Not Working? When to Use 192.168.0.254

Canonical HTML: https://routeriphub.com/howto/tp-link-extender-not-working/

Wi-Fi & Mesh 5 min read • [All Setup Guides](https://routeriphub.com/howto/)


[Image: TP-Link extender beside a phone showing No internet access on the extended Wi-Fi.]

If your TP-Link extender stopped working, connect your phone to the main router and open a webpage. If that works, check whether the extender still connects to the router. Use the extender’s current address if it’s paired; try `192.168.0.254` only when your model documents it as a setup address and you’re connected as directed.

## Find the point where the connection fails

A phone can show full Wi-Fi bars next to the extender even if the extender has lost its link to the router. The bars tell you about the phone’s connection. They don’t tell you whether the extender can reach the internet.

| What you see | What to try first |
| --- | --- |
| Internet fails beside the main router, too | Fix the main connection before changing the extender. |
| Main Wi-Fi works; extender reports no router connection | Move the extender closer, then check what changed on the router. |
| Extender shows a router connection, but your phone has no internet | Try a second device through the extender. Check the phone if only that phone fails; check the extender path if both fail. |
| Extended Wi-Fi works; only the settings page fails | Look up the extender’s current address. Leave the working connection alone. |

If the router and extender share a Wi-Fi name, that name alone won’t tell you which one your phone joined. To test the main router, briefly unplug the extender, reconnect beside the router, and load a page. Warn anyone using the extender first. Plug it back in before testing the extended connection.

## Did the Wi-Fi password change, or did the extender get moved?

If you moved the extender, take it back to an outlet nearer the router. Wait for it to start, then check the router connection in Tether on a supported model, or look up the signal light for your exact hardware version. If the link comes back there, try an outlet between that spot and the problem room before changing settings.

If you changed the router’s Wi-Fi name or password, a standalone extender may still be trying to join with the old details. If you can reach its settings, select the current home network and enter the new Wi-Fi password when asked for the router’s password. That’s separate from the password that opens the extender’s settings. If the router and extender are managed together in a mesh, check the router’s mesh device list first. Settings can sync on supported setups.

If you replaced the router entirely, follow [TP-Link’s recovery steps for a replacement router](https://www.tp-link.com/us/support/faq/3585/). For the models covered there, TP-Link directs you to reset and set up the extender again. Use the reset instructions for your own hardware revision. Don’t reset the main router.

## 192.168.0.254 won’t open: which address should you use?

On a paired extender, open your main router’s connected-device list from your regular home network. Look for an active extender entry. Match the model or the identifier shown in Tether when you can, then type that entry’s IP into the browser address bar. If a router or another product’s login opens, stop before entering credentials. Your phone’s “Router” or “Default Gateway” value usually points to the main router, not the extender.

A new or reset extender is different. TP-Link lists `192.168.0.254` as a default for models such as the RE305 V4. Join the setup network named in the model’s instructions before trying the address. If your phone says “No internet access,” make sure it stayed on the setup Wi-Fi. If it keeps using cellular instead, briefly turn off mobile data, rejoin the setup Wi-Fi and try again. Turn mobile data back on when you’re done. The local page can open before the extender has internet access.

[Image: Example TP-Link extender sign-in page with 192.168.0.254 in the browser address bar.]

Use the [TP-Link extender login guide](https://routeriphub.com/extenders/tplinkrepeater-net/) for the setup steps. A new unit may ask you to create a password rather than sign in, depending on the model and firmware.

If the extender no longer appears as active in the router’s list, an old entry doesn’t prove the link is working. Try the local connection documented for your model. If you still can’t reach management or restore the link after moving closer to the router, follow the model’s recovery steps. A factory reset clears the extender’s settings, so have your current Wi-Fi credentials ready.

## Check that the fix holds in the room that needs it

Before moving the extender back, confirm its status shows a connection to the main router and open a page through the extended network. Repeat at the outlet where you plan to leave it. If it works close to the router but drops at that outlet, try a closer socket and use the [two-spot Wi-Fi test](https://routeriphub.com/howto/wifi-slow-in-one-room/) to check whether the room still has a coverage problem.

### Why can I connect to the extender but still have no internet?

Your phone can join the extender even when the extender can’t reach the main router. Compare with the main router first. If the extender reports it is linked, but two devices still fail through it, follow [TP-Link’s connected-but-no-internet checks](https://www.tp-link.com/us/support/faq/2965/) rather than assuming the password is wrong.

### Should I reset if only the settings page won’t load?

No. If the extended Wi-Fi still works, check the extender’s current address or try Tether if your model supports it. Resetting removes a working configuration and makes you pair the extender again.

VB

Site Owner [Vikas Behl](https://routeriphub.com/authors/vikas-behl/) 12+ Yrs Exp

Senior Technical Support & Network Engineer

Sources TP-Link support and the RE305 V4 manual

Updated Dec 21, 2026

### Default Gateway Directories & Subnets

Access login sheets and diagnostic consoles for major RFC 1918 private gateway subnets:

[192.168.1.1 Gateway Hub →](https://routeriphub.com/ip/192-168-1-1/)[192.168.0.1 Gateway Hub →](https://routeriphub.com/ip/192-168-0-1/)[10.0.0.1 Gateway Hub →](https://routeriphub.com/ip/10-0-0-1/)[192.168.1.254 Gateway Hub →](https://routeriphub.com/ip/192-168-1-254/)[All Gateway IPs Directory →](https://routeriphub.com/ip/)

### Router Manufacturer Portals

Browse factory default credentials, setup guides, and model databases by brand:

[Netgear Routers →](https://routeriphub.com/brands/netgear/)[TP-Link Routers →](https://routeriphub.com/brands/tp-link/)[ASUS Routers →](https://routeriphub.com/brands/asus/)[Linksys Routers →](https://routeriphub.com/brands/linksys/)[Cisco Routers →](https://routeriphub.com/brands/cisco/)[D-Link Routers →](https://routeriphub.com/brands/d-link/)[All Brand Hubs →](https://routeriphub.com/brands/)

### Free Networking Diagnostics & Tools

[Auto-Detect Gateway →](https://routeriphub.com/tools/detect-gateway/)[Subnet Calculator →](https://routeriphub.com/tools/subnet-calculator/)[Wi-Fi QR Code Generator →](https://routeriphub.com/tools/wifi-qr-code/)[Find Router IP →](https://routeriphub.com/find-router-ip/)

### Table of Contents

- [Find the point where the connectio&hellip;](https://routeriphub.com/howto/tp-link-extender-not-working/#find-the-point-where-the-connection-fails)
- [Did the Wi-Fi password change, or&hellip;](https://routeriphub.com/howto/tp-link-extender-not-working/#did-the-wi-fi-password-change-or-did-the-extender-get-moved)
- [192.168.0.254 won’t open: which ad&hellip;](https://routeriphub.com/howto/tp-link-extender-not-working/#1921680254-wont-open-which-address-should-you-use)
- [Check that the fix holds in the ro&hellip;](https://routeriphub.com/howto/tp-link-extender-not-working/#check-that-the-fix-holds-in-the-room-that-needs-it)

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

- [Internet Lags When Uploading →](https://routeriphub.com/howto/internet-lags-when-uploading/)
- [Deco Ethernet Backhaul →](https://routeriphub.com/howto/tp-link-deco-ethernet-backhaul/)
- [Wi-Fi Slow in One Room →](https://routeriphub.com/howto/wifi-slow-in-one-room/)
