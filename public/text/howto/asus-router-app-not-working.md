# ASUS Router App Not Working? When to Try 192.168.50.1

Canonical HTML: https://routeriphub.com/howto/asus-router-app-not-working/

Wi-Fi & Mesh 5 min read • [All Setup Guides](https://routeriphub.com/howto/)


[Image: Phone showing Router offline beside a home Wi-Fi router.]

If the app shows the router as offline, test the router’s current address from the same phone.

When the ASUS Router app says your router is offline, check Router or Gateway in your phone’s Wi-Fi settings. If the ASUS is your main router and that field shows [192.168.50.1](https://routeriphub.com/ip/192-168-50-1/), open it in the same phone’s browser. Seeing the expected ASUS sign-in screen confirms the phone can reach the router. If you can also sign in, check app permissions next.

## Which address should you type?

Connect to your main home Wi-Fi. A guest network can let you browse the internet while blocking access to the router. If you just changed your Wi-Fi name in the app, join the new network before trying again.

| Phone | Where to find the router address |
| --- | --- |
| **iPhone or iPad** | Open Settings → Wi-Fi. Tap the ⓘ beside the connected network. Under IPv4 Address, read Router. |
| **Android** | Open Settings → Wi-Fi or Network & internet → Internet. Tap the gear beside the connected network. Look for Gateway under network details or Advanced. |

If IP Address says 192.168.50.23 and Router says 192.168.50.1, the address ending in 23 belongs to your phone. Use the one beside Router. Copy the gateway exactly, even if it doesn’t end in 1.

If Android hides the gateway, [find the router address on another device](https://routeriphub.com/howto/access-my-router-settings-page/) connected to the same Wi-Fi. Leave the phone’s IP settings alone.

## What happens when you open 192.168.50.1?

On the same phone, type `192.168.50.1` into the browser’s address bar, substituting your gateway if it differs. Check that the page belongs to your router before entering a password. A “Not secure” badge on a plain HTTP page means the connection is unencrypted. An unexpected full-page privacy or certificate warning is different: stop and verify that you reached your ASUS router before entering any password.

| What opens | What to do next |
| --- | --- |
| **The ASUS dashboard after you sign in** | Your phone can reach the router. Sign out and check the app permissions below. |
| **An ASUS sign-in page that rejects the password** | Check the router administrator login saved during setup. The Wi-Fi password may be different. |
| **Your internet provider’s settings page** | Don’t enter your ASUS password there. Check whether the ASUS is an access point. |
| **Nothing loads** | Try another device on the same Wi-Fi, then a laptop connected to a LAN port by Ethernet if available. |

If another device gets in, check the phone’s Wi-Fi name again. A personal VPN can block local connections. On trusted home Wi-Fi, pause it briefly, retry the page and turn it back on.

If no device reaches the page, confirm the ASUS is the main router. If it is and no firmware update is running, restart it once. Wait until Wi-Fi returns, then recheck the gateway. Leave the Reset button alone.

## The browser works. How do I reconnect the ASUS Router app?

Safari can open the router page even when the ASUS Router app lacks permission to find devices on your network.

| Phone | Permission to check |
| --- | --- |
| **iPhone or iPad** | Go to Settings → Privacy & Security → Local Network. Turn on ASUS Router. If it’s missing, reopen the app and try to add the router again. Watch for a permission prompt. |
| **Android** | Open Settings → Apps → ASUS Router → Permissions. If Nearby devices appears and is denied, allow it and retry. If the option is absent, skip this check; permissions vary by Android and app version. |

1. Reopen the app. If you’ve managed more than one ASUS router, open the side menu and select the one you’re connected to.
2. If the router is missing, tap + and choose [Manage a connected router](https://www.asus.com/support/faq/1042433/) if available. Skip new-router setup on an existing network.
3. Enter the router administrator username and password you used in the browser. Confirm the app shows the expected model and your current Wi-Fi name.

If it still won’t connect, update the app and restart the phone. In the browser, look for Administration → Firmware Upgrade to check for a router update.

## Why does the gateway open my provider’s router?

In [access point mode](https://routeriphub.com/howto/two-routers-access-point-mode/), the ASUS unit provides Wi-Fi while your provider’s box routes traffic. That’s why the phone’s gateway can open the provider’s page even when the Wi-Fi name says ASUS.

Open the main router’s connected-device list. Find the ASUS unit by model or device name and type its assigned address into your browser. If the ASUS sign-in page appears, you’ve found the access point. Check that list again if its address changes. If the usual ASUS address no longer opens, [find the router’s current IP address](https://routeriphub.com/howto/asus-router-ip-address-changed/).

## Frequently asked questions

### I forgot the four-digit app passcode. Do I need to reset the router?

No. The four-digit code unlocks the app on your phone. First confirm you can sign in through the browser with the router administrator password. For a forgotten app code, ASUS recommends [removing and reinstalling the app](https://www.asus.com/support/faq/1046102/). You may need to add your router again afterward.

### Why does the app work on home Wi-Fi but fail on mobile data?

The address 192.168.50.1 is local to your network. Typing it over mobile data won’t normally reach your home router. If you previously used remote access, check the app’s Remote Connection setting when you’re home and confirm your home internet is working.

### What if the ASUS Router app closes as soon as I open it?

Close and reopen the app, restart the phone and check the app store for updates. If the browser still opens your dashboard, use it for any settings you need now. Save the app version and phone model in case you need to report the crash.

### Why does my Wi-Fi password work on the phone but fail on the ASUS login page?

Joining Wi-Fi and signing in to the router are separate steps. Check your password manager for the router administrator login you saved during setup. If you can’t recover it, [check what you’ll need before a factory reset](https://routeriphub.com/howto/reset-router/). A reset erases internet settings your provider may require to reconnect.

*This guide draws on ASUS, Apple and Android support documentation. It includes no hands-on device test results.*

VB

Site Owner [Vikas Behl](https://routeriphub.com/authors/vikas-behl/) 12+ Yrs Exp

Senior Technical Support & Network Engineer

Sources ASUS Support, Apple Support and Android Help

Updated Dec 22, 2026

### Default Gateway Directories & Subnets

Access login sheets and diagnostic consoles for major RFC 1918 private gateway subnets:

[192.168.1.1 Gateway Hub →](https://routeriphub.com/ip/192-168-1-1/)[192.168.0.1 Gateway Hub →](https://routeriphub.com/ip/192-168-0-1/)[10.0.0.1 Gateway Hub →](https://routeriphub.com/ip/10-0-0-1/)[192.168.1.254 Gateway Hub →](https://routeriphub.com/ip/192-168-1-254/)[All Gateway IPs Directory →](https://routeriphub.com/ip/)

### Router Manufacturer Portals

Browse factory default credentials, setup guides, and model databases by brand:

[Netgear Routers →](https://routeriphub.com/brands/netgear/)[TP-Link Routers →](https://routeriphub.com/brands/tp-link/)[ASUS Routers →](https://routeriphub.com/brands/asus/)[Linksys Routers →](https://routeriphub.com/brands/linksys/)[Cisco Routers →](https://routeriphub.com/brands/cisco/)[D-Link Routers →](https://routeriphub.com/brands/d-link/)[All Brand Hubs →](https://routeriphub.com/brands/)

### Free Networking Diagnostics & Tools

[Auto-Detect Gateway →](https://routeriphub.com/tools/detect-gateway/)[Subnet Calculator →](https://routeriphub.com/tools/subnet-calculator/)[Wi-Fi QR Code Generator →](https://routeriphub.com/tools/wifi-qr-code/)[Find Router IP →](https://routeriphub.com/find-router-ip/)

### Table of Contents

- [Which address should you type?](https://routeriphub.com/howto/asus-router-app-not-working/#which-address-should-you-type)
- [What happens when you open 192.168.50.1?](https://routeriphub.com/howto/asus-router-app-not-working/#what-happens-when-you-open-192168501)
- [The browser works. How do I reconnect the ASUS Router app?](https://routeriphub.com/howto/asus-router-app-not-working/#the-browser-works-how-do-i-reconnect-the-asus-router-app)
- [Why does the gateway open my provider’s router?](https://routeriphub.com/howto/asus-router-app-not-working/#why-does-the-gateway-open-my-providers-router)
- [Frequently asked questions](https://routeriphub.com/howto/asus-router-app-not-working/#frequently-asked-questions)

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

- [ASUS Router Speedtest →](https://routeriphub.com/howto/asus-router-speedtest-not-working/)
- [Windows 11 Wi-Fi After Sleep →](https://routeriphub.com/howto/windows-11-wifi-disconnects-after-sleep/)
- [Internet Slow at Night →](https://routeriphub.com/howto/why-is-my-internet-slow-at-night/)
