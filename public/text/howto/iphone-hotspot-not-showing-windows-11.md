# iPhone Hotspot Not Showing on Windows 11? Try These Checks

Canonical HTML: https://routeriphub.com/howto/iphone-hotspot-not-showing-windows-11/

Wi-Fi & Devices 5 min read • [All Setup Guides](https://routeriphub.com/howto/)


If your iPhone hotspot is missing from the Windows 11 Wi-Fi list, open Personal Hotspot on the iPhone, enable Allow Others to Join and keep that screen open while Windows scans. If the network still doesn't appear, check whether your iPhone has the Maximize Compatibility option.

[Image: iPhone beside a Windows 11 laptop with the Wi-Fi network picker open]

## Make the iPhone hotspot visible

First, confirm mobile data works on your iPhone. Briefly turn Wi-Fi off and load a webpage over cellular data, if your plan permits. Turn Wi-Fi back on before setting up the hotspot.

Keep the devices close together and make sure Airplane Mode is off. Turn on Wi-Fi and Bluetooth on both devices.

1. On the iPhone, go to **Settings → Personal Hotspot** (or **Cellular → Personal Hotspot**) and enable **Allow Others to Join**.
2. Stay on that screen and note the device name and Wi-Fi password. The network's name is normally the iPhone's name; you can confirm it in **Settings → General → About → Name**.
3. On Windows 11, select the network, sound or battery icons in the taskbar to open Quick Settings. Open the available Wi-Fi networks.
4. Select the iPhone's name and enter the hotspot password displayed on the phone.

Once the name appears, the discovery problem is solved. Windows should show **Connected** after you join; open a fresh webpage to verify internet access separately.

## What if the iPhone's name is still missing?

Look for other networks in the Windows list. If your laptop can't see any Wi-Fi networks, focus on its Wi-Fi adapter first.

| What the Wi-Fi list shows | Next check |
| --- | --- |
| Other networks appear, iPhone does not | Hotspot settings and compatibility |
| No networks appear | Windows Wi-Fi adapter and airplane mode |
| iPhone appears but connection is rejected | Correct hotspot password and saved profile |
| Windows connects but websites fail | iPhone mobile data and carrier tethering allowance |

Apple's [Personal Hotspot troubleshooting guide](https://support.apple.com/en-us/119837) recommends enabling **Maximize Compatibility** if available. On iPhone 12 and later, that mode switches the hotspot to 2.4 GHz and WPA2-Personal security, which can help a client that cannot use the normal hotspot settings.

Try it temporarily and scan again in Windows. If your laptop now sees the phone, keep the compatibility setting only as long as needed; it can affect speed and security. That result suggests a compatibility problem, but doesn't tell you whether the frequency or security mode caused it. Check the laptop maker's Wi-Fi driver updates before trying the normal mode again.

[Image: iPhone Personal Hotspot settings with Allow Others to Join and Maximize Compatibility enabled]

## Try the hotspot on another device

If you have another phone or tablet, see whether it can discover and join the iPhone's hotspot. Temporarily turn off mobile data on that second device while testing websites so it can't use its own internet connection. Restore it afterward.

| Result | What it suggests |
| --- | --- |
| Neither device sees the hotspot | iPhone settings or hotspot availability |
| Tablet sees it, Windows doesn't | Laptop discovery or compatibility |
| Both devices join but cannot browse | Cellular connection or tethering |

If Personal Hotspot is unavailable or missing from Settings, confirm Cellular Data is enabled and ask whether your carrier permits tethering. Some school or business phones may have management restrictions.

If only Windows fails to detect networks, try the Network and Internet troubleshooter in the Windows **Get Help** app. See also [what to do if your Windows 11 Wi-Fi disconnects after sleep](https://routeriphub.com/howto/windows-11-wifi-disconnects-after-sleep/) if the adapter disappears when the laptop wakes up.

## Windows sees your iPhone but won't join

If the network is listed but Windows says the password is incorrect, check the current iPhone hotspot password. If you choose to change it, Apple requires at least eight ASCII characters; use a strong password with ordinary English letters, numbers and supported punctuation. Any connected clients will need the new password.

Open **Settings → Network & internet → Wi-Fi → Manage known networks** in Windows. If you're sure you know the current password, choose **Forget** for the iPhone's saved network, then reconnect to that hotspot. This removes the old connection profile for just that network.

If the connection succeeds but websites still will not load, check the phone's cellular connection again, then use our [Windows 11 connected-but-no-internet guide](https://routeriphub.com/howto/wifi-connected-no-internet-windows/).

### Try USB when you need to get online

Apple's [USB tethering instructions](https://support.apple.com/en-us/111785) require current Apple Devices or iTunes for Windows. You'll also need a data-capable USB cable.

Turn on Allow Others to Join and connect the iPhone to your Windows PC. If a Trust This Computer prompt appears, accept it only on a computer you trust. Check whether Windows gains internet access; if USB works but Wi-Fi still doesn't, continue troubleshooting wireless discovery.

Unplug the cable or turn off the hotspot when you're finished to prevent unintended cellular data use.

[Image: USB data cable connecting an iPhone to a Windows laptop]

## Frequently asked questions

### Does Personal Hotspot need a Wi-Fi router?

No. The iPhone shares its mobile data connection over its own Wi-Fi network. Your laptop connects directly to the phone, and the mobile carrier supplies internet access.

### Why is my hotspot visible on a Mac but not Windows?

Apple devices can use Instant Hotspot for compatible account arrangements. For a Windows connection, configure Allow Others to Join and look for the iPhone's Wi-Fi name. Compare the result with another non-Apple device if possible.

### Should I reset network settings on the iPhone?

Try the visibility and compatibility checks first. Restart both devices and check for available software updates when you have a working connection. Apple's Reset Network Settings option may erase saved Wi-Fi details and reset cellular, VPN and APN settings. Consult your administrator if the phone is managed. Don't reset merely because your laptop can't see the hotspot.

*Checked against official support documentation. Photos are generated visual guides for the documented steps; no hands-on device tests or measured results are claimed.*

VB

Site Owner [Vikas Behl](https://routeriphub.com/authors/vikas-behl/) 12+ Yrs Exp

Senior Technical Support & Network Engineer

Sources Apple and Microsoft support documentation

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

- [Make the iPhone hotspot visible](https://routeriphub.com/howto/iphone-hotspot-not-showing-windows-11/#make-the-iphone-hotspot-visible)
- [What if the iPhone's name is still missing?](https://routeriphub.com/howto/iphone-hotspot-not-showing-windows-11/#what-if-the-iphones-name-is-still-missing)
- [Try the hotspot on another device](https://routeriphub.com/howto/iphone-hotspot-not-showing-windows-11/#try-the-hotspot-on-another-device)
- [Windows sees your iPhone but won't join](https://routeriphub.com/howto/iphone-hotspot-not-showing-windows-11/#windows-sees-your-iphone-but-wont-join)
- [Frequently asked questions](https://routeriphub.com/howto/iphone-hotspot-not-showing-windows-11/#frequently-asked-questions)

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

- [Tapo Camera Works on Wi-Fi but Not on Mobile Data →](https://routeriphub.com/howto/tapo-camera-wifi-not-mobile-data/)
- [Android Auto Works With USB but Not Wirelessly →](https://routeriphub.com/howto/android-auto-works-usb-not-wireless/)
- [HP Printer Offline After a Router Change? Check This First →](https://routeriphub.com/howto/hp-printer-offline-after-router-change/)
