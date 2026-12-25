# Android Hotspot Connected but No Internet? Check Mobile Data

Canonical HTML: https://routeriphub.com/howto/android-hotspot-connected-no-internet/

Wi-Fi & Devices 5 min read • [All Setup Guides](https://routeriphub.com/howto/)


If your laptop connects to an Android hotspot but cannot load websites, turn off Wi-Fi on the Android phone and open a new webpage using mobile data. If the phone cannot get online either, fix its cellular connection first. If it can, investigate tethering.

[Image: Android phone beside a Windows 11 laptop with the wireless network list open]

## Check the phone before changing the laptop

Keep mobile data on and turn off the phone's Wi-Fi. We're testing cellular sharing, not the Wi-Fi sharing option available on some Android models. If your phone is roaming, check that your plan permits data use before continuing.

Open two unrelated websites you haven't recently visited. On a dual-SIM phone, confirm which line is selected for mobile data. Check your carrier's app for any remaining allowance or service issue. If the phone struggles on other Wi-Fi networks too, compare its behavior using our [mobile connection checks](https://routeriphub.com/howto/wifi-connected-no-internet-android-iphone/).

| Test result | What to check next |
| --- | --- |
| Phone and laptop both fail | Cellular service, selected SIM or mobile data |
| Phone works, all hotspot clients fail | Hotspot settings and tethering plan |
| Phone and another client work, laptop fails | Laptop connection settings |
| Laptop cannot see the hotspot at all | Hotspot visibility and supported Wi-Fi band |

Avoid changing DNS or resetting Windows when the phone itself cannot browse. Re-enable the phone's Wi-Fi when you finish testing cellular service.

## Check whether tethering is permitted

The hotspot controls vary by manufacturer. For two common Android families, start here:

| Phone | Hotspot settings |
| --- | --- |
| Google Pixel | Settings → Network & internet → Hotspot & tethering → Wi-Fi hotspot |
| Samsung Galaxy | Settings → Connections → Mobile Hotspot and Tethering → Mobile Hotspot |

Google's [Pixel tethering instructions](https://support.google.com/pixelphone/answer/2812516?hl=en) require Data Saver to be off when using a Wi-Fi hotspot. If you're testing on a Pixel with Data Saver enabled, turn it off temporarily and restore it when you've finished tethering.

Confirm that the hotspot is on after switching off Wi-Fi, with the expected network name and a password. On the laptop, disconnect, reconnect to that hotspot and try loading a new page. If your hotspot turns itself off when idle, check its automatic shutoff setting where available.

Mobile data and tethering allowances can differ. In fact, [Samsung's hotspot troubleshooting guide](https://www.samsung.com/us/support/troubleshoot/TSG10013009/) notes that devices can still join the hotspot after a tethering allowance is exhausted without gaining internet access. Check the plan details with your carrier if every connected device still fails, even when the phone can browse. Avoid modifying APN settings or purchasing more data until you know what your current plan covers.

[Image: Pixel phone displaying its Wi-Fi hotspot controls]

## Compare another connection to the same phone

Try a second laptop or tablet if you have one. Disable mobile data on that second device (if equipped) while testing so it can't fall back to its own service. Restore the setting afterward.

If your phone and computer support USB tethering, test that connection with a data-capable USB cable. On Pixel, connect the phone and enable **USB tethering** under Hotspot & tethering. Google says Android USB tethering isn't supported on Mac computers.

On a compatible laptop, briefly disconnect other networks if needed to make sure the USB connection is the one you're testing.

| Comparison | What it suggests |
| --- | --- |
| USB tethering works, Wi-Fi hotspot does not | Investigate Wi-Fi hotspot and client settings |
| Neither tethering method works, phone browsing works | Check carrier policy and phone configuration |
| Another laptop works over Wi-Fi | Focus on the original client |

[Image: Android phone connected with a USB cable to a Windows laptop]

## When only the Windows laptop fails

In Windows 11, open **Settings → Network & internet → Wi-Fi → Manage known networks**. Choose **Forget** for the saved hotspot if you know its current password. Reconnect and test two unrelated websites.

If Windows shows No internet but those websites are working, don't treat the status icon alone as proof of an outage. If neither site opens, use our [Windows Wi-Fi troubleshooting guide](https://routeriphub.com/howto/wifi-connected-no-internet-windows/) to see whether the computer obtained a usable network address. A workplace VPN or managed network policy may also affect access. Consult your IT administrator before changing those settings.

If all clients fail and the phone's mobile data works, note the carrier, selected SIM, phone model, test times and whether USB tethering worked before asking your carrier for help. This gives support more to investigate than a hotspot icon.

## Frequently asked questions

### Why does the hotspot work on 4G but not 5G?

The hotspot can only share a working upstream connection. Compare the phone's browsing at the same location in each connection mode if your device and carrier permit a choice. If only tethering fails on one mode, ask the carrier about plan support. Restore the previous network preference after the test.

### Do I need to change the hotspot password?

Only if the connecting device has the wrong saved password or you need to secure the hotspot. A successful Wi-Fi connection followed by no internet usually needs another check. Keep password protection enabled.

### Will changing the hotspot frequency fix no internet?

A different Wi-Fi band may help if the laptop cannot discover or reliably connect to the hotspot. If the phone itself cannot open webpages over cellular data, changing the hotspot band won't restore cellular service.

### Is a Wi-Fi connection always shared through a phone's hotspot?

Some Android models, including supported Pixels and Galaxy devices, can share another Wi-Fi connection. Menu availability varies. To check whether cellular tethering works on your phone, switch off its Wi-Fi first as above. If you're trying to share an existing Wi-Fi connection instead, use the phone maker's instructions for that specific mode.

*Checked against official support documentation. Photos are generated visual guides for the documented steps; no hands-on device tests or measured results are claimed.*

VB

Site Owner [Vikas Behl](https://routeriphub.com/authors/vikas-behl/) 12+ Yrs Exp

Senior Technical Support & Network Engineer

Sources Google, Samsung and Microsoft support documentation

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

- [Check the phone before changing the laptop](https://routeriphub.com/howto/android-hotspot-connected-no-internet/#check-the-phone-before-changing-the-laptop)
- [Check whether tethering is permitted](https://routeriphub.com/howto/android-hotspot-connected-no-internet/#check-whether-tethering-is-permitted)
- [Compare another connection to the same phone](https://routeriphub.com/howto/android-hotspot-connected-no-internet/#compare-another-connection-to-the-same-phone)
- [When only the Windows laptop fails](https://routeriphub.com/howto/android-hotspot-connected-no-internet/#when-only-the-windows-laptop-fails)
- [Frequently asked questions](https://routeriphub.com/howto/android-hotspot-connected-no-internet/#frequently-asked-questions)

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

- [Kindle Won’t Connect to Wi-Fi? Check These Settings →](https://routeriphub.com/howto/kindle-wont-connect-to-wifi/)
- [Fire TV Stick Won’t Connect to Wi-Fi? Use Network Status →](https://routeriphub.com/howto/fire-tv-stick-wont-connect-to-wifi/)
- [iPhone Hotspot Not Showing on Windows 11? Try These Checks →](https://routeriphub.com/howto/iphone-hotspot-not-showing-windows-11/)
