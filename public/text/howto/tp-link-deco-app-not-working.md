# TP-Link Deco App Not Working? Fix Login and Setup Errors

Canonical HTML: https://routeriphub.com/howto/tp-link-deco-app-not-working/

Wi-Fi & Mesh 8 min read • [All Setup Guides](https://routeriphub.com/howto/)


Quick Answer

If the TP-Link Deco app isn’t working, open a website on a second device using Deco Wi-Fi. If the website loads, leave the mesh running. Check whether you’re stuck at sign-in, missing an existing network or trying to find a new Deco during setup.

[Image: Phone showing a generic sign-in error next to a white mesh Wi-Fi unit]

First distinguish an app sign-in error from an actual internet outage. Screen shown for orientation.

## What does the app say?

| What’s on your screen | Start here |
| --- | --- |
| Incorrect email or password | Verify your TP-Link ID. The Wi-Fi password won’t sign you in. |
| No internet connection at login | Try signing in over cellular data or another trusted Wi-Fi network. |
| Create a network, but yours already works | Check the account and selected network before creating anything. |
| We couldn’t find Deco | Follow the steps below for either a new unit or an existing network. |
| One unit shows offline | Check whether a device connected through that specific unit can browse. |

Two common suggestions sound contradictory. Switching to cellular can help you sign in to your account. During local setup, the same switch can take your phone away from the Deco you’re trying to find. Which screen you’re on determines which one to try.

## If you can’t sign in to your TP-Link ID

Try opening a new webpage on the phone itself. If it won’t load on Deco Wi-Fi, switch to cellular data and reopen the app. A successful login over cellular confirms that account sign-in works on that connection. Reconnect to the home mesh before trying local management.

If you see a password error on both connections, check the email address for an extra space or an old autofill entry. Use **Forgot Password?** on the sign-in screen if needed. [TP-Link’s login guide](https://www.tp-link.com/us/support/faq/3613/) also suggests reinstalling the current app if the connection and account checks pass.

Before uninstalling, make sure you can access the registered mailbox and any verification method you use. If another phone still manages the network, keep that session available while you fix this one.

### You’re signed in, but your home network is missing

This often comes up on a replacement phone. Compare the account shown on the old phone with the TP-Link ID on the new one. If several homes appear in the app, choose the network you want to manage.

A family member may have set up the mesh using their own email address. Ask the owner to add your TP-Link ID as a manager if you need access. [Owner and manager permissions differ](https://www.tp-link.com/us/support/faq/1444/), so missing controls alone don’t mean the app is broken.

## The app can’t find a new main Deco

Use these steps during initial setup. If your Wi-Fi already works, skip to the next section.

1. Power on just the intended main unit from the new kit. On models that use a pulsing blue light for setup, wait for that pattern. Check the quick-start card for your model.
2. Move your phone close to the unit. Follow the app’s instructions for your model. If it asks you to join a setup Wi-Fi network, find the default Deco_XXXX name on the unit’s label. Some models also use Bluetooth for discovery. If the phone warns that the network has no internet yet, stay connected for discovery.
3. Temporarily turn off cellular data. If you control the phone’s VPN and can pause it, do so for this local check. Leave required work security policies in place.
4. Return to the Deco app and retry discovery. Once the app identifies the unit and moves to internet setup, discovery has worked. Restore cellular data and the VPN when the local test is complete.

| Phone | Permission to check |
| --- | --- |
| iPhone | Open **Settings → Privacy & Security → Local Network**. Allow Deco if it’s listed. |
| Android | Open the Deco app’s permission settings. Check any nearby-device or location request the setup process shows. Names vary by Android version. |

[Apple explains local network access](https://support.apple.com/en-us/102229), and [TP-Link’s initial setup instructions](https://www.tp-link.com/us/support/faq/3661/) cover the connection checks. If the app finds the unit but can’t get online, check the Ethernet connection to the modem or gateway and your provider’s required internet settings.

[Image: Phone showing Wi-Fi settings beside a mesh unit and modem wired together]

During initial setup, keep your phone close to the Deco and follow your model’s discovery instructions.

[Image: iPhone Local Network screen with the Deco app toggle enabled]

Check Local Network access in iOS Settings when discovery fails; interface shown for orientation.

## The app can’t find a Deco that’s already working

Join the main Deco Wi-Fi on your phone. Turn off cellular data briefly and, if you manage your own VPN, pause it for the local check. Leave required work VPN settings alone. Open a fresh webpage and confirm it loads. If it does, tap **Try Again** in the app. Close the app fully, reopen it and pull down on the network map. [TP-Link documents this local access check](https://www.tp-link.com/us/support/faq/3430/). Restore mobile data and the VPN afterward.

When one unit still looks offline, tap it and choose **Check Again** if available. A phone in the bedroom might be using the hallway unit. Look in the connected client list before you decide that the bedroom unit is working.

| Result | What to do next |
| --- | --- |
| The app works on another phone with authorized access | Update the affected phone’s app and check its network permissions. |
| The map looks wrong on both phones, but browsing works | Follow [TP-Link’s offline status checks](https://www.tp-link.com/us/support/faq/1898/) and record which unit appears offline. |
| Both phones lose internet on Deco Wi-Fi | Check the [Deco status lights](https://routeriphub.com/howto/tp-link-deco-red-light/) and [which Deco is dropping the connection](https://routeriphub.com/howto/tp-link-deco-keeps-disconnecting/). |

## Can you manage Deco from a browser instead?

Some configured systems have a [local web dashboard](https://www.tp-link.com/us/support/faq/2641/). Try `tplinkdeco.net` or [192.168.68.1](https://routeriphub.com/ip/192-168-68-1/) if that’s the current Deco address. In Access Point mode the upstream router may assign a different address. Confirm the page belongs to your own Deco before entering the owner’s TP-Link ID password; stop if you see an unexpected browser privacy or certificate warning. The [Deco browser access guide](https://routeriphub.com/howto/access-tp-link-deco-without-app/) explains what you can do there.

## Frequently asked questions

### Will reinstalling the Deco app erase my Wi-Fi?

Uninstalling the app removes the phone’s copy. The configured mesh can keep running. Sign back in with the account that owns or manages it. Deleting a network inside the app or pressing a unit’s factory reset button has different consequences.

### What if the app keeps closing?

Update the app, restart the phone and try opening it before starting setup again. If it still closes, note the phone model, operating system, app version and last screen you saw. A short recording with personal details covered can help support reproduce the problem. Send it privately through a support case.

**How we checked this guide**

We checked the sign-in and discovery steps against TP-Link’s instructions and Apple’s guidance on local network access. We didn’t perform hands-on hardware tests.

VB

Site Owner [Vikas Behl](https://routeriphub.com/authors/vikas-behl/) 12+ Yrs Exp

Senior Technical Support & Network Engineer

Sources TP-Link Deco support documentation and Apple Local Network guidance

Updated Dec 30, 2026

### Default Gateway Directories & Subnets

Access login sheets and diagnostic consoles for major RFC 1918 private gateway subnets:

[192.168.1.1 Gateway Hub →](https://routeriphub.com/ip/192-168-1-1/)[192.168.0.1 Gateway Hub →](https://routeriphub.com/ip/192-168-0-1/)[10.0.0.1 Gateway Hub →](https://routeriphub.com/ip/10-0-0-1/)[192.168.1.254 Gateway Hub →](https://routeriphub.com/ip/192-168-1-254/)[All Gateway IPs Directory →](https://routeriphub.com/ip/)

### Router Manufacturer Portals

Browse factory default credentials, setup guides, and model databases by brand:

[Netgear Routers →](https://routeriphub.com/brands/netgear/)[TP-Link Routers →](https://routeriphub.com/brands/tp-link/)[ASUS Routers →](https://routeriphub.com/brands/asus/)[Linksys Routers →](https://routeriphub.com/brands/linksys/)[Cisco Routers →](https://routeriphub.com/brands/cisco/)[D-Link Routers →](https://routeriphub.com/brands/d-link/)[All Brand Hubs →](https://routeriphub.com/brands/)

### Free Networking Diagnostics & Tools

[Auto-Detect Gateway →](https://routeriphub.com/tools/detect-gateway/)[Subnet Calculator →](https://routeriphub.com/tools/subnet-calculator/)[Wi-Fi QR Code Generator →](https://routeriphub.com/tools/wifi-qr-code/)[Find Router IP →](https://routeriphub.com/find-router-ip/)

[Browse all TP-Link Deco fixes by symptom](https://routeriphub.com/howto/tp-link-deco-troubleshooting/)

### Table of Contents

- [What does the app say?](https://routeriphub.com/howto/tp-link-deco-app-not-working/#what-does-the-app-say)
- [If you can’t sign in to your TP-Link ID](https://routeriphub.com/howto/tp-link-deco-app-not-working/#if-you-cant-sign-in-to-your-tp-link-id)
- [The app can’t find a new main Deco](https://routeriphub.com/howto/tp-link-deco-app-not-working/#the-app-cant-find-a-new-main-deco)
- [The app can’t find a Deco that’s already working](https://routeriphub.com/howto/tp-link-deco-app-not-working/#the-app-cant-find-a-deco-thats-already-working)
- [Can you manage Deco from a browser instead?](https://routeriphub.com/howto/tp-link-deco-app-not-working/#can-you-manage-deco-from-a-browser-instead)
- [Frequently asked questions](https://routeriphub.com/howto/tp-link-deco-app-not-working/#frequently-asked-questions)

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

- [TP-Link Deco Keeps Disconnecting? Find Which Unit Is Failing →](https://routeriphub.com/howto/tp-link-deco-keeps-disconnecting/)
- [PLDT Home Wi-Fi Settings Missing After Login? →](https://routeriphub.com/howto/pldt-home-wifi-settings-missing/)
- [Xfinity Wi-Fi Settings Grayed Out at 10.0.0.1? →](https://routeriphub.com/howto/xfinity-wifi-settings-grayed-out/)
