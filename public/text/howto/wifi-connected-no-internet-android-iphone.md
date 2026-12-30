# Wi-Fi Connected but No Internet on Android & iPhone

Canonical HTML: https://routeriphub.com/howto/wifi-connected-no-internet-android-iphone/

Wi-Fi & Mesh 8 min read • [All Setup Guides](https://routeriphub.com/howto/)


If your Android or iPhone is connected to Wi-Fi but pages won’t load, test a second device on the same network first. If both fail, check the router or internet provider. If only your phone fails, reconnect it and check its network settings. On hotel or airport Wi-Fi, finish the sign-in before changing anything.

[Image: A hand holds a smartphone with a blank screen beside a home Wi-Fi router.]

Test another device on the same Wi-Fi before changing router settings.

## Quick Diagnostic Table

The Wi-Fi symbol tells you the phone joined a network. It doesn’t prove the network can reach the internet. Use the results below to decide whether to work on the phone, the Wi-Fi, or the internet connection. Deco owners can also [compare the working and failing devices](https://routeriphub.com/howto/one-device-wont-connect-deco-wifi/).

| What happens | What it narrows down | Try this next |
| --- | --- | --- |
| Only this phone fails on home Wi-Fi | The phone or its connection to this particular network needs a closer look. | Test the phone on another known-working Wi-Fi network. Check the saved connection before changing the router. |
| Two devices on the same home Wi-Fi can’t load two unrelated sites | It’s less likely that one app or one phone is the cause. | Check your gateway status and provider outage information. |
| Home Wi-Fi fails, but a wired computer works | The internet reaches at least one wired device; the wireless path or network settings may differ. | Check the Wi-Fi network name, signal and guest settings before touching WAN settings. |
| A hotel, airport or café network shows “No internet” | A sign-in, time limit or device limit may apply. | Look for the network’s sign-in prompt and confirm the network with staff. |
| One website fails, but other pages open | The whole connection isn’t down. | Try the same address on another device. Check the site or browser before changing DNS. |
| The problem started just after you changed VPN, DNS or router settings | The last change gives you a specific, reversible test. | Restore that one setting where authorized, then retry the same pages. |

## First Steps

Open Wi-Fi settings and check the exact network name. You may be on a guest network, an extender’s separately named network, or a remembered hotspot rather than your usual home Wi-Fi. Stand near the router for the first test so an unreliable signal at the edge of coverage doesn’t confuse the result.

Open two unrelated websites in a fresh browser tab. An app that still shows messages or photos may be displaying content it already loaded. If the phone can switch to cellular, briefly turn off mobile data while testing if you can do so without interrupting anything important, then restore it. Do the same on the second phone, or use a Wi-Fi-only laptop. This makes a successful test mean the **Wi-Fi** worked.

### Turn Wi-Fi Off and On

On Android, open **Settings** and find **Internet** or **Wi-Fi**. On a Pixel, start at **Network & internet → Internet**; other phones can use a different menu name. On iPhone, open **Settings → Wi-Fi** and use the switch there. Turn Wi-Fi off, turn it back on and select the intended network if it doesn’t reconnect by itself.

Check that the phone shows the expected network name, then reload both test pages. You don’t need to wait an exact number of seconds. If the phone repeatedly joins a different network, choose manually and resolve that mix-up first.

### Restart Your Phone

If a second device works on the same Wi-Fi and toggling Wi-Fi didn’t help, restart your phone using its normal power controls. For Android, use the power menu or your model’s documented restart method; the side-button combination isn’t the same on every device. For iPhone, use the normal shutdown and startup steps for your model. A normal restart does not erase your settings.

After the phone starts, rejoin the network and try the same pages. If the phone works now, stop rather than changing DNS or clearing all your network settings. If the phone works everywhere except this Wi-Fi, keep the next checks specific to that network.

### Finish Public Wi-Fi Sign-in

On public Wi-Fi, wait for the sign-in screen after joining. If it doesn’t appear, open the Wi-Fi details and look for the sign-in option or ask the venue for the official network name and login instructions. On iPhone, the network’s info button may offer **Join Network**. If you selected **Without Internet** earlier, reconnect and finish the network’s welcome screen.

Use only the network and sign-in page you expect. If the portal asks for unexpected sensitive information or the browser warns that the page isn’t safe, stop and ask the venue instead of bypassing the warning. If other visitors can get online but yours expires after a few minutes, ask whether the venue limits the number of devices per room, ticket or account.

## Restart the Router

Restart the router if more than one device is affected, or if you’ve narrowed the issue to your own home Wi-Fi. Check the provider’s outage page first using cellular data if available. While an outage is confirmed, restarting repeatedly won’t bring the line back.

Use the equipment’s documented restart control, or its power cable if the provider’s instructions call for that. This temporarily affects everyone on the network, including devices that might rely on it for calls or monitoring. If there is a separate modem or fiber unit, check the provider’s instructions for what to restart and in what order. Don’t disconnect the fiber cable or press a recessed Reset button.

Wait for the normal **service-ready state for your model**. Some equipment has a single status light; others report internet or broadband status separately. Check the label or device manual instead of assuming a particular color always means connected. Once service looks ready, test the same two pages on two devices. If nothing changed, write down what the device reports rather than restarting again.

## Forget and Reconnect to Wi-Fi

Forget **only the affected network** if the phone can’t reconnect properly after a restart or after its password changed. Check that you have the correct Wi-Fi password first. On school or office Wi-Fi, ask the administrator before removing a connection that uses a profile or certificate.

### Forget Network on Android

1. In **Settings**, open **Internet** or **Wi-Fi**.
2. Select the affected saved network. Look for **Forget** in its details or in the saved-network list.
3. Choose the network again, enter the correct password and confirm the phone rejoins.
4. Try the same two websites. If the phone won’t join at all, check the password or sign-in instructions before troubleshooting internet access.

### Forget Network on iPhone

1. Go to **Settings → Wi-Fi** and tap the info button next to the affected network.
2. Choose **Forget This Network**, if available, and confirm.
3. Select the same network again and enter the Wi-Fi password. Check for a network sign-in prompt if this is a public hotspot.
4. Look for the checkmark beside the expected network and retest the sites. The checkmark alone doesn’t confirm internet access.

## Check Other Devices

For the cleanest comparison, use the same network name, the same two sites, and roughly the same location. A laptop connected to the main network can work while your phone is on a guest network with different restrictions. Likewise, a phone that automatically switches to mobile data can make an outage look like a Wi-Fi problem affecting only one device.

| Comparison | How to interpret it |
| --- | --- |
| Another device works on the same SSID, and your phone works on a different Wi-Fi network | Focus on the phone’s relationship with the original network: saved credentials, the guest network, a connection limit, or a recent setting change. |
| Your phone fails on two unrelated Wi-Fi networks that work for other devices | Phone settings, software or hardware are stronger candidates. Work through the device checks and use manufacturer support if it persists. |
| Two devices fail over both home Wi-Fi and direct wired LAN | Contact your provider or check the gateway’s service status. This result does not by itself tell you whether it’s a modem, line, or account issue. |
| Direct wired LAN works but multiple Wi-Fi devices fail | Check the router’s wireless status, SSID and access point or mesh connection. Don’t change the internet connection type just because Wi-Fi is failing. |

## Fix DNS Settings

DNS translates names such as your bank’s website into network addresses. A failed lookup is one possible reason pages don’t open. A captive portal, a browser-specific issue, a broken upstream connection or a VPN that isn’t connected can look similar. Don’t switch DNS servers just because the phone says “No internet.”

First, confirm the problem affects more than one hostname. If you recently changed DNS on your own phone, restore the previous known-working setting, try the same addresses, and see whether the error changes. If every device fails on the same Wi-Fi, test the gateway or service before editing each phone.

### Change DNS on Android

On a supported Android phone, search **Settings** for **Private DNS**. For Pixel, look under **Network & internet**. If you entered a custom provider hostname and the issue began afterward, note what was there and switch to **Automatic** for a short comparison on your own device. A provider hostname field expects a hostname, not a raw IPv4 address.

Open the same two sites again. If Automatic works, that points to a difference in how your custom resolver is reached, not necessarily a fault on the router. If nothing changes, return to the configuration you intended to use. Don’t override managed or work DNS settings. Ask the administrator if the options are controlled or the failed names are private services.

### Change DNS on iPhone

For a personal Wi-Fi network, open **Settings → Wi-Fi** and tap the info button beside the affected network. If **Configure DNS** is available and someone set it to **Manual**, make a note of the current entries and compare with **Automatic**. This control is for the selected Wi-Fi network; it isn’t the same as a DNS app, VPN or work profile that manages the device more broadly.

Try the two addresses again after saving. If only one site fails on multiple devices and networks, a local DNS change is less likely to be useful. For a computer on the same connection, the [DNS cache guide](https://routeriphub.com/howto/how-to-flush-dns-cache/) explains how to distinguish a stale local lookup from an upstream one.

## Reset Network Settings

Save this for a phone that keeps failing after the targeted checks. It’s broader than forgetting one network. Make sure you can reconnect to important Wi-Fi networks and restore any settings you rely on. On a managed phone, ask the administrator before running a reset. You should not have to erase all content or factory-reset the router for this step.

| Phone | What to expect |
| --- | --- |
| iPhone | Apple says **Reset Network Settings** removes saved Wi-Fi networks and passwords and resets cellular, VPN and APN settings. Note any settings you’ll need to restore. |
| Android | The reset menus and what they reset vary by device. A combined Wi-Fi/Bluetooth reset can remove saved networks and pairings. A mobile network reset may be separate. Read the confirmation on your model. |

On iPhone, open **Settings → General → Transfer or Reset iPhone → Reset → Reset Network Settings**. Don’t pick **Erase All Content and Settings**. On Android, search Settings for **Reset options** and check the specific choice related to Wi-Fi. If the screen lists more settings than you intend to clear, stop and check the device’s support instructions.

After the reset finishes, reconnect to a trusted network, enter its password and test in the browser before restoring an optional custom DNS setting or personal VPN. If the phone still fails on several known-working networks, contact Apple or the Android phone maker instead of trying another reset.

## Check Router Settings

Use this section after the second-device check points toward the network. Confirm the router’s normal power and internet status in its app, on its screen or through its model-specific indicators. On a separate gateway and router, check that the Ethernet connection to the router’s WAN/Internet port is seated. Leave provider fiber or coax connections alone unless support instructs you otherwise.

For a settings check, [find the router address the device reports](https://routeriphub.com/find-router-ip/) and open the expected management screen before entering credentials. If the gateway address happens to be [192.168.1.1](https://routeriphub.com/ip/192-168-1-1/), that usually reaches a local device and does not prove the internet is up. Look for an Internet/WAN status or model-specific diagnostics. Follow [these local router-access checks during an outage](https://routeriphub.com/howto/access-router-settings-without-internet/) before changing settings. If a change you just made caused the outage, undo that one change if you know the previous value.

If your phone connects to one Wi-Fi network on the router but not another, compare the names, or move closer to the primary access point and test again. A restricted guest network, a paused device in a parental-control app, or an offline mesh node can affect some devices while the gateway is up. Don’t disable security or [factory reset the router](https://routeriphub.com/howto/30-second-hard-factory-reset/) as a first response to one phone’s connection problem.

## Check VPN and DNS separately

A VPN connection and a DNS setting are different checks. If a problem began after changing either one, compare a single change at a time on a network you trust. A work VPN may intentionally block traffic when it can’t connect. Don’t disable a required VPN, profile or protection; ask your IT administrator.

### On Android

Check the VPN app or Android’s VPN settings first. On your personal phone, if you normally use a VPN you control, reconnect it and see whether the browser works. If its settings allow a short comparison without it on a trusted network, restore it immediately after testing. Check **Private DNS** separately, especially if you entered a custom hostname shortly before the failure.

### On iPhone

Check whether a VPN app or installed profile is managing the connection. If it’s a personal VPN and you can test without it safely, compare on your trusted Wi-Fi, then re-enable it. Don’t delete work or school profiles to troubleshoot a home connection. Apply the per-network DNS check separately so you know which change, if any, affected the result.

## Update Your Phone

If the issue follows the phone across networks, check for software updates using a connection that works. On iPhone, look under **Settings → General → Software Update**. On Android, search Settings for **System update** or **Software update** and follow the device maker’s instructions. Don’t start a large update over cellular without checking your data plan. After installing any available update, reconnect and run the same comparison.

If pages are slow rather than completely unavailable, try near the main router and then where you usually use the phone. A failure that reliably appears only farther away is a different problem from a failure right beside the router. Note whether the phone is on a mesh node or extender and whether the issue follows that node. If a wired device works and Wi-Fi works beside the main router, the internet feed is probably not the first thing to change.

If one browser or app alone is broken, test another browser, then check the affected app’s own settings or service status. Don’t clear all browsing data or reset the phone to repair one site until you’ve checked whether the same site fails elsewhere.

## When to Contact Your Internet Provider

Contact the provider when at least two devices on your home network consistently fail, especially if a wired test also fails or the gateway reports it can’t connect. Share the gateway model, the status it shows, approximately when the problem started and whether a normal restart changed anything. Never include your router password or a full device-label photo in a public support post.

If the same phone fails on unrelated networks that work for other devices, contact the phone maker instead. If only a hotel or workplace network fails, ask that network’s operator. [Apple’s Wi-Fi troubleshooting guidance](https://support.apple.com/en-us/111786) and [Google’s Pixel Wi-Fi guide](https://support.google.com/pixelphone/answer/6183600) both use second-network testing to narrow down the problem.

## Frequently Asked Questions

Use these answers to distinguish a failed Wi-Fi connection, an internet outage and a change to the phone’s network settings.

## FAQs

### Why does my phone say Connected without internet or No internet connection?

The phone has joined Wi-Fi but hasn’t confirmed internet access. The network may require sign-in, have an upstream outage, or block the phone’s connectivity check. Try two sites and a second device on the same network to narrow it down.

### Will resetting network settings delete my photos, messages, or apps?

The network-only reset does not erase those items. It does remove or reset network settings, and the exact effects depend on the phone and reset option. Read the confirmation and make sure you haven’t selected a full phone erase.

### Why does Wi-Fi work on my laptop or TV but not on my phone?

First make sure they’re using the same network name. Then test your phone on a different known-working Wi-Fi network. That distinction is more useful than changing router settings when everyone else can get online.

### How do I know if the Wi-Fi problem is my phone or my router?

Try the same sites on a second device on the same Wi-Fi. If both fail, try a wired device where possible. If only the phone fails, see whether it works on another network before assuming the phone itself needs repair.

### Why do apps like WhatsApp work on Wi-Fi but web browsers will not open pages?

The app might show cached content, use cellular data, or reach a different service that still works. With cellular temporarily off, compare two unrelated sites and verify the app can fetch something new. Browser-only failures don’t prove a DNS outage.

### What is the difference between Android Private DNS and iPhone Manual DNS?

Android Private DNS is a device setting that can specify an encrypted DNS provider by hostname. Manual DNS in iPhone Wi-Fi settings applies to the selected network. Apps, VPNs and installed profiles may use separate settings.

## The Bottom Line

Use the second-device test before you start changing settings. When both devices fail, check the home connection or finish the public network’s sign-in. When one phone fails, start with reconnecting it. Save network resets and router changes for cases where the simpler checks point to them.

VB

Site Owner [Vikas Behl](https://routeriphub.com/authors/vikas-behl/) 12+ Yrs Exp

Senior Technical Support & Network Engineer

Sources Apple Support and Google Pixel/Android Help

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

- [Quick Diagnostic Table](https://routeriphub.com/howto/wifi-connected-no-internet-android-iphone/#quick-diagnostic-table)
- [First Steps](https://routeriphub.com/howto/wifi-connected-no-internet-android-iphone/#first-steps)
- [Restart the Router](https://routeriphub.com/howto/wifi-connected-no-internet-android-iphone/#restart-the-router)
- [Forget and Reconnect to Wi-Fi](https://routeriphub.com/howto/wifi-connected-no-internet-android-iphone/#forget-and-reconnect-to-wi-fi)
- [Check Other Devices](https://routeriphub.com/howto/wifi-connected-no-internet-android-iphone/#check-other-devices)
- [Fix DNS Settings](https://routeriphub.com/howto/wifi-connected-no-internet-android-iphone/#fix-dns-settings)
- [Reset Network Settings](https://routeriphub.com/howto/wifi-connected-no-internet-android-iphone/#reset-network-settings)
- [Check Router Settings](https://routeriphub.com/howto/wifi-connected-no-internet-android-iphone/#check-router-settings)
- [Check VPN and DNS separately](https://routeriphub.com/howto/wifi-connected-no-internet-android-iphone/#check-vpn-and-dns-separately)
- [Update Your Phone](https://routeriphub.com/howto/wifi-connected-no-internet-android-iphone/#update-your-phone)
- [When to Contact Your Internet Prov&hellip;](https://routeriphub.com/howto/wifi-connected-no-internet-android-iphone/#when-to-contact-your-internet-provider)
- [Frequently Asked Questions](https://routeriphub.com/howto/wifi-connected-no-internet-android-iphone/#frequently-asked-questions)
- [Frequently Asked Questions](https://routeriphub.com/howto/wifi-connected-no-internet-android-iphone/#faqs)
- [The Bottom Line](https://routeriphub.com/howto/wifi-connected-no-internet-android-iphone/#bottom-line)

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

VB

[Vikas Behl](https://routeriphub.com/authors/vikas-behl/) Network Support Engineer • 12+ Yrs

Phone and network troubleshooting steps checked against Apple and Google support.
