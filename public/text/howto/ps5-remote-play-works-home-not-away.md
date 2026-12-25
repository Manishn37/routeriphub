# PS5 Remote Play Works at Home but Not Away? Check NAT Type

Canonical HTML: https://routeriphub.com/howto/ps5-remote-play-works-home-not-away/

Gaming & Network 6 min read • [All Setup Guides](https://routeriphub.com/howto/)


If PS Remote Play connects to your PS5 on home Wi-Fi but fails away from home, try a second internet connection with the console still on. Check the Remote Play app’s mobile data setting and NAT Type. Test remote wake-up separately before making any router changes.

[Image: PS5 and controller with a phone used for Remote Play.]

## Make three connection tests

Use the same paired phone or tablet, account and console for each test. Start with the PS5 powered on and connected to the internet so that a failed wake-up does not interfere.

| Connection | What to record |
| --- | --- |
| Phone on the PS5’s home Wi-Fi | Whether Remote Play launches normally |
| Phone on mobile data, with Wi-Fi off | Whether the app connects or displays an error |
| Phone on another trusted Wi-Fi | Whether the problem follows the mobile network |

Check that the phone can load a fresh webpage before each test. In the Remote Play app, tap the settings icon and enable **Mobile Data → Use Mobile Data** if you plan to use cellular service. Turn Wi-Fi off for that test; Sony notes that the app keeps using Wi-Fi when connected to it. Watch your data allowance, and restore Wi-Fi afterwards.

If only mobile data fails, but another remote Wi-Fi connection works, investigate the phone’s mobile data permissions and carrier before changing anything on your home router. If both remote tests fail, you still need to check the home console and connection.

[Image: Phone with Wi-Fi switched off for a mobile-data Remote Play test.]

## Can the PS5 wake up when you are away?

Test this while you're still at home.

1. On PS5, open **Settings → System → Remote Play** and check that **Enable Remote Play** is on for your user.
2. Go to **Settings → System → Power Saving → Features Available in Rest Mode**.
3. Turn on **Stay Connected to the Internet** and **Enable Turning on PS5 from Network** if you want remote wake-up.
4. Put the console in rest mode, then connect from your phone.

Sony’s [mobile Remote Play setup guide](https://www.playstation.com/en-us/support/games/playstation-remote-play-on-mobile-devices/) confirms that you need the same PlayStation account on the console and app. The guide also recommends checking the connection near your console before leaving home, particularly if you haven't signed in for a while.

A console that is fully switched off cannot wake through Remote Play. If your mobile connection works with the PS5 on but fails when it's in rest mode, fix the network wake-up settings first. If possible, repeat the rest-mode test on mobile data before leaving home.

## Read the NAT Type in the Remote Play app

In the phone app, go to **Settings → NAT Type**. Check while connected to the home network, then while connected to each network that has been causing problems.

NAT (Network Address Translation) allows devices on a network to share a connection address, but network restrictions can interfere with connections made from outside. Sony warns that NAT Type 3, or an unavailable NAT reading, may prevent a Remote Play connection.

| NAT reading | How to use it |
| --- | --- |
| Type 2 and local connection works | Check external connections and console reachability; Type 2 alone does not guarantee Remote Play |
| Type 3 on mobile data only | Ask the mobile carrier about restrictions affecting Remote Play |
| Type 3 on multiple remote networks | Check the restricted networks and the PS5's home connection |
| No reading or test fails | Confirm internet access on the phone, restart the app and retry |

A NAT reading belongs to the network or device where you measure it. It does not identify every router involved or prove that a particular port is blocked. There is no need to force the console to use NAT Type 1.

### Check the PS5’s own connection

On the PS5, open **Settings → Network → Connection Status → Test Internet Connection**. Save the result, including the NAT Type and estimated upload and download speeds. If the console has no internet connection, resolve that before troubleshooting remote access.

If you have an ISP gateway and a second personal router, check which device routes traffic. Use our [router IP lookup](https://routeriphub.com/find-router-ip/) to find the current gateway. Our [access point mode guide](https://routeriphub.com/howto/two-routers-access-point-mode/) explains one way to extend Wi-Fi using a single primary router. Keep existing settings until you know which device handles your network.

Sony’s [Remote Play troubleshooting guide](https://www.playstation.com/en-in/support/games/ps4-remote-play-connection-troubleshooting/) identifies UDP port 8572 as the connection port. If the tests point to a network restriction, ask your ISP, carrier or router manufacturer about the supported options. This is not a reason to enable DMZ or forward unrelated ports. If your provider uses shared address translation, local port changes may not resolve the restriction.

## When it connects but the picture stutters

| Connection check | Sony’s guidance |
| --- | --- |
| Upload and download | At least 5 Mbps in both directions |
| Recommended performance | At least 15 Mbps in both directions |

These figures are for Remote Play, not a guarantee that streaming will be smooth on every connection. Latency and congestion can still cause stuttering.

The PS5 sends video through your home internet connection, so upload bandwidth at home is important. Try a wired connection between the console and router. Pause large home uploads; if gameplay improves, run our [upload lag test](https://routeriphub.com/howto/internet-lags-when-uploading/) to investigate further.

## Frequently asked questions

### Can Remote Play work over 5G?

Yes, on supported mobile devices and networks with mobile data enabled for the app. Carrier restrictions, connection quality and NAT can affect the result. Try another trusted internet connection to narrow down the failure.

### Why can I connect only when my PS5 is turned on?

Check the PS5’s rest-mode network and remote wake settings. Start with the powered-on console until normal remote access works, then test waking from rest mode. A fully shut-down console is not available for Remote Play.

### What if the app can't sign in to PlayStation?

Check PlayStation’s current service status, make sure the phone has internet access, and restart the app. Use the same account you use on the console. An account or service outage may look like a network problem, so don't start forwarding router ports to fix a sign-in error.

### Should I forward ports first?

No. Compare networks and check the NAT Type on both devices. If the results point to a network restriction, consult the provider or manufacturer. Keep firewall protection in place.

*Checked against official support documentation. Photos are generated visual guides for the documented steps; no hands-on device tests or measured results are claimed.*

VB

Site Owner [Vikas Behl](https://routeriphub.com/authors/vikas-behl/) 12+ Yrs Exp

Senior Technical Support & Network Engineer

Sources PlayStation support documentation

Updated Dec 25, 2026

### Default Gateway Directories & Subnets

Access login sheets and diagnostic consoles for major RFC 1918 private gateway subnets:

[192.168.1.1 Gateway Hub →](https://routeriphub.com/ip/192-168-1-1/)[192.168.0.1 Gateway Hub →](https://routeriphub.com/ip/192-168-0-1/)[10.0.0.1 Gateway Hub →](https://routeriphub.com/ip/10-0-0-1/)[192.168.1.254 Gateway Hub →](https://routeriphub.com/ip/192-168-1-254/)[All Gateway IPs Directory →](https://routeriphub.com/ip/)

### Router Manufacturer Portals

Browse factory default credentials, setup guides, and model databases by brand:

[Netgear Routers →](https://routeriphub.com/brands/netgear/)[TP-Link Routers →](https://routeriphub.com/brands/tp-link/)[ASUS Routers →](https://routeriphub.com/brands/asus/)[Linksys Routers →](https://routeriphub.com/brands/linksys/)[Cisco Routers →](https://routeriphub.com/brands/cisco/)[D-Link Routers →](https://routeriphub.com/brands/d-link/)[All Brand Hubs →](https://routeriphub.com/brands/)

### Free Networking Diagnostics & Tools

[Auto-Detect Gateway →](https://routeriphub.com/tools/detect-gateway/)[Subnet Calculator →](https://routeriphub.com/tools/subnet-calculator/)[Wi-Fi QR Code Generator →](https://routeriphub.com/tools/wifi-qr-code/)[Find Router IP →](https://routeriphub.com/find-router-ip/)

### Table of Contents

- [Make three connection tests](https://routeriphub.com/howto/ps5-remote-play-works-home-not-away/#make-three-connection-tests)
- [Can the PS5 wake up when you are away?](https://routeriphub.com/howto/ps5-remote-play-works-home-not-away/#can-the-ps5-wake-up-when-you-are-away)
- [Read the NAT Type in the Remote Play app](https://routeriphub.com/howto/ps5-remote-play-works-home-not-away/#read-the-nat-type-in-the-remote-play-app)
- [When it connects but the picture stutters](https://routeriphub.com/howto/ps5-remote-play-works-home-not-away/#when-it-connects-but-the-picture-stutters)
- [Frequently asked questions](https://routeriphub.com/howto/ps5-remote-play-works-home-not-away/#frequently-asked-questions)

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

- [TP-Link Router Security Update: Check Your Firmware →](https://routeriphub.com/howto/tp-link-router-security-update/)
- [TP-Link Archer AX12 Security Update: Check Your Firmware →](https://routeriphub.com/howto/tp-link-archer-ax12-security-update/)
- [How to Update GL.iNet Beryl AX Firmware Safely →](https://routeriphub.com/howto/update-gl-inet-beryl-ax-firmware/)
