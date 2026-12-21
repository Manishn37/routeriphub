# Windows 11 Wi-Fi Disconnects After Sleep?

Canonical HTML: https://routeriphub.com/howto/windows-11-wifi-disconnects-after-sleep/

Wi-Fi & Mesh 4 min read • [All Setup Guides](https://routeriphub.com/howto/)


[Image: Windows 11 network settings with Wi-Fi status Not connected highlighted.]

When Wi-Fi drops after your Windows 11 laptop wakes, press **Windows + A** before you restart. If the Wi-Fi controls are there and your network is listed, try reconnecting. If the Wi-Fi toggle has vanished, check whether Windows can still see the wireless adapter in Device Manager. Those two symptoms need different fixes.

## Leave it broken long enough to read one screen

Compare your laptop and phone on the same Wi-Fi. If the phone loads a page and the laptop doesn’t, leave the router alone for now. If both lose internet, check the shared connection first. And if Windows already says Connected but a site won’t load, use the [Windows 11 connected-with-no-internet guide](https://routeriphub.com/howto/wifi-connected-no-internet-windows/) instead of treating it as a missing adapter.

### The network name is there, but Windows won’t rejoin

Press **Windows + A**, open the network list next to the Wi-Fi button and select your home network. If the network offers **Connect automatically**, select it before connecting. Make sure a website loads, then put the laptop to sleep again and see whether it reconnects on its own.

If the network is listed but repeatedly fails to connect, have the Wi-Fi password ready. Open **Settings → Network & internet → Wi-Fi → Manage known networks**, forget only the affected network, then rejoin it. Don’t forget a managed work or school network without checking how to set it back up. If it only happens farther from the router, [test Wi-Fi in two locations](https://routeriphub.com/howto/wifi-slow-in-one-room/) before changing drivers.

### The Wi-Fi toggle is gone

Search Start for **Device Manager** and expand **Network adapters**. Look for the wireless adapter itself, often identified by Wi-Fi or Wireless in the name. Don’t change an Ethernet, Bluetooth or VPN entry. If it’s disabled, enable it. If there’s a warning, open **Properties → General** and note the message under **Device status**. If it’s missing entirely, restart once and see if it comes back. A visible entry after reboot doesn’t prove it’ll survive the next wake.

Check Windows Update for a relevant driver. If Windows Update doesn’t have one, use the laptop manufacturer’s support page for your exact model and Windows version. If this started right after a driver update, [Microsoft’s driver rollback steps](https://support.microsoft.com/en-us/windows/hardware/drivers/update-drivers-through-device-manager-in-windows) are worth trying if **Roll Back Driver** is available. Record the adapter name and driver version before changing anything.

## Try one power setting only if your adapter exposes it

In Device Manager, open the wireless adapter’s **Properties**. If there’s a **Power Management** tab with **Allow the computer to turn off this device to save power**, Microsoft lists clearing that box as a troubleshooting step. Note the old setting, change it, then repeat the same sleep-and-wake test. If nothing improves, restore it. Disabling power saving can affect battery life.

No Power Management tab? Skip this step. The setting isn’t exposed on every laptop or driver. You don’t need to edit the registry or disable Modern Standby to continue diagnosing a reconnection problem.

## Test the wake that usually fails

If it happens after closing the lid on battery, test with the lid and on battery again, not just while plugged in. Repeat once more with the same setup. The fix is useful only if Wi-Fi comes back on its own and a webpage opens after wake. If both runs fail, save the adapter model, driver version, Device status message if any, and whether the problem also happens on another Wi-Fi network. That gives laptop support more to work with than “the internet drops.”

### Is it normal to lose internet while a laptop is asleep?

Some laptops let Windows limit network activity during sleep, especially on battery. The distinction is what happens after wake: if the laptop repeatedly fails to reconnect or the Wi-Fi controls vanish, troubleshoot that behavior rather than expecting the laptop to stay online the whole time it sleeps.

### Should I reset the network?

Use [Microsoft’s Network reset instructions](https://support.microsoft.com/en-us/windows/experience/connectivity-networking/fix-wi-fi-connection-issues-in-windows) only after narrower checks. Network reset removes network adapters and their settings, then reinstalls the adapters with defaults after a restart. You may need to reconnect to Wi-Fi and set up VPN software or virtual switches again. It won’t tell you why an adapter disappeared after waking.

VB

Site Owner [Vikas Behl](https://routeriphub.com/authors/vikas-behl/) 12+ Yrs Exp

Senior Technical Support & Network Engineer

Sources Microsoft Support and Microsoft Learn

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

- [Leave it broken long enough to read one screen](https://routeriphub.com/howto/windows-11-wifi-disconnects-after-sleep/#leave-it-broken-long-enough-to-read-one-screen)
- [Try one power setting only if your adapter exposes it](https://routeriphub.com/howto/windows-11-wifi-disconnects-after-sleep/#try-one-power-setting-only-if-your-adapter-exposes-it)
- [Test the wake that usually fails](https://routeriphub.com/howto/windows-11-wifi-disconnects-after-sleep/#test-the-wake-that-usually-fails)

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

- [Internet Slow at Night →](https://routeriphub.com/howto/why-is-my-internet-slow-at-night/)
- [TP-Link Extender Not Working →](https://routeriphub.com/howto/tp-link-extender-not-working/)
- [Internet Lags When Uploading →](https://routeriphub.com/howto/internet-lags-when-uploading/)
