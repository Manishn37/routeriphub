# How to Update GL.iNet Beryl AX Firmware Safely

Canonical HTML: https://routeriphub.com/howto/update-gl-inet-beryl-ax-firmware/

Router Security 6 min read • [All Setup Guides](https://routeriphub.com/howto/)


[Image: Compact blue travel router connected to power beside a laptop and luggage on a hotel desk.]

Connect to your Beryl AX, open [192.168.8.1](https://routeriphub.com/ip/192-168-8-1/) and go to **System → Upgrade**. Check that the model is **GL-MT3000**, then install the latest stable firmware. Keep the router plugged in through the reboot. Once it’s back, check the installed version and test the connection you’ll use on your trip.

Your laptop may switch back to the hotel Wi-Fi when the Beryl AX restarts. A website can load even while the travel router is still offline. Check the network name before you sign in again.

## Before you start, check the label and the power supply

[Image: USB-C power cable connected to a compact travel router beside its Ethernet ports.]

Leave the USB-C power cable connected until the router finishes restarting.

Look for **GL-MT3000** on the Beryl AX. The similar **GL-MT1300** code belongs to the original Beryl. If the code on the bottom of your router differs, stop here and look up the matching model in the [GL.iNet router guide](https://routeriphub.com/brands/gl-inet/).

Use the supplied power adapter if you have it. GL.iNet specifies [5 V, 3 A over USB-C](https://www.gl-inet.com/en-us/products/gl-mt3000/) for the Beryl AX. If the router is running from a laptop you’re about to pack away, move it to a reliable power source before you start.

| Your situation | Best way to update |
| --- | --- |
| Websites load when you connect through the Beryl AX. | Use Online Upgrade. The router downloads its own file. |
| You can open the admin page, but the hotel sign-in keeps expiring. | Download the official GL-MT3000 file over a reliable connection. Rejoin the Beryl AX and use Local Upgrade. |
| You can’t open the admin page. | Fix local access first. Both methods need a working local connection. |

If you changed the LAN address, use the current gateway shown on your device while connected to the Beryl AX. If the hotel sign-in page opens instead, follow the [Beryl AX hotel Wi-Fi login checks](https://routeriphub.com/howto/gl-inet-beryl-ax-192-168-8-1-hotel-wifi/).

### When to save your settings

If you’ve spent time configuring a VPN or custom network, back it up before a routine update. GL.iNet’s [backup instructions](https://docs.gl-inet.com/router/en/4/tutorials/how_to_upgrade_downgrade_router/) take you through **System → Advanced Settings → Go To LuCI**, then **System → Backup / Flash Firmware → Generate archive**. Keep the archive private and use it only with the firmware version that created it.

If you suspect unauthorized access, pause before updating. GL.iNet’s [recovery guidance](https://www.gl-inet.com/en-us/blogs/blog/glinet-security-notice-2026-11-20) covers preserving evidence and reinstalling with **Keep Settings** off. Restoring a suspect backup could bring unwanted changes back.

## How to update through the Beryl AX admin panel

1. Join the Beryl AX’s own Wi-Fi or plug a computer into its **LAN** port. Sign in with the router admin password.
2. Open **System → Upgrade → Online Upgrade**. Write down the installed firmware version so you can compare it after the reboot.
3. Review the version offered. Leave **Accept Preview Plan** off for a routine update. If you see a **Keep Settings** option, leave it on for a normal upgrade unless the release instructions say otherwise.
4. Start the upgrade. The admin page may stop responding and the Wi-Fi network may disappear. Leave the power connected while the router installs the firmware and restarts.
5. Rejoin the Beryl AX and return to **Online Upgrade**. The installed version should match the release you selected.

## Which GL-MT3000 file should you download?

[Image: Laptop showing GL-MT3000, Stable, and Download for Common Upgrade beside a travel router.]

Choose the GL-MT3000 Stable release marked Common Upgrade when using Local Upgrade.

For a manual update, open the [Beryl AX firmware downloads](https://dl.gl-inet.com/?model=mt3000) and select **Stable**. A single release can have two download buttons. The choice depends on how you plan to install it.

| Download label | When to use it |
| --- | --- |
| Download for Common Upgrade | Choose this file for Local Upgrade in the working admin panel. |
| Download for U-Boot | Reserve this file for a separate recovery procedure. |
| Common Upgrade and U-Boot | Some older releases use one file for both methods. Confirm the label includes Common Upgrade. |

Save the file on your computer. Connect back to the Beryl AX, open **System → Upgrade → Local Upgrade** and select it. Check the version shown, review **Keep Settings** and click **Install**. If the panel rejects the file, check the model and download type again before retrying.

## The update finished. Why is the hotel Wi-Fi still offline?

Open the router’s **Internet** page and check **Repeater**. Your laptop may have rejoined the Beryl AX while the router is still waiting for the hotel to assign it an address. Test each connection separately.

| What you see | What to check |
| --- | --- |
| You can reach the admin page, but Repeater is disconnected. | Select the hotel network again. Complete the hotel sign-in if prompted. |
| Websites load, but a work resource won’t open. | Check the VPN client status and confirm the expected profile is connected before you work. |
| A plug-in you installed is missing. | Once the router has internet access, open **Applications → Plug-ins** to trigger reinstallation of supported packages. |

GL.iNet’s [4.11.5 release notes](https://dl.gl-inet.com/release/router/release/mt3000/4.11.5) describe a fix for reconnecting to the same upstream Wi-Fi network and obtaining an IP address. The hotel can still require a new sign-in.

## Frequently asked questions

### Why does Online Upgrade say “Download Failed”?

First, make sure a device connected through the Beryl AX can open a website. If that works, open **System → Time Zone**, sync the router clock with your browser and try again. If the download still fails, use the manual method above.

### Can I update my Beryl AX without internet access?

Yes, if you already have the correct firmware file on your computer. Local Upgrade transfers it over your connection to the Beryl AX. Keep that connection active during the upload. You’ll need internet access later to check online services and reinstall extra packages.

### Do I need to reset the Beryl AX after an update?

A routine upgrade usually ends with an automatic reboot. Once you can sign in, check the installed version, internet access and any VPN you rely on. If those checks pass, there’s no reason to erase your configuration just because the firmware changed.

*Checked against GL.iNet’s firmware listings and support documentation on December 23, 2026. No physical router was tested.*

VB

Site Owner [Vikas Behl](https://routeriphub.com/authors/vikas-behl/) 12+ Yrs Exp

Senior Technical Support & Network Engineer

Sources GL.iNet Beryl AX firmware listings and support documentation

Updated Dec 23, 2026

### Default Gateway Directories & Subnets

Access login sheets and diagnostic consoles for major RFC 1918 private gateway subnets:

[192.168.1.1 Gateway Hub →](https://routeriphub.com/ip/192-168-1-1/)[192.168.0.1 Gateway Hub →](https://routeriphub.com/ip/192-168-0-1/)[10.0.0.1 Gateway Hub →](https://routeriphub.com/ip/10-0-0-1/)[192.168.1.254 Gateway Hub →](https://routeriphub.com/ip/192-168-1-254/)[All Gateway IPs Directory →](https://routeriphub.com/ip/)

### Router Manufacturer Portals

Browse factory default credentials, setup guides, and model databases by brand:

[Netgear Routers →](https://routeriphub.com/brands/netgear/)[TP-Link Routers →](https://routeriphub.com/brands/tp-link/)[ASUS Routers →](https://routeriphub.com/brands/asus/)[Linksys Routers →](https://routeriphub.com/brands/linksys/)[Cisco Routers →](https://routeriphub.com/brands/cisco/)[D-Link Routers →](https://routeriphub.com/brands/d-link/)[All Brand Hubs →](https://routeriphub.com/brands/)

### Free Networking Diagnostics & Tools

[Auto-Detect Gateway →](https://routeriphub.com/tools/detect-gateway/)[Subnet Calculator →](https://routeriphub.com/tools/subnet-calculator/)[Wi-Fi QR Code Generator →](https://routeriphub.com/tools/wifi-qr-code/)[Find Router IP →](https://routeriphub.com/find-router-ip/)

### Table of Contents

- [Before you start, check the label and the power supply](https://routeriphub.com/howto/update-gl-inet-beryl-ax-firmware/#before-you-start-check-the-label-and-the-power-supply)
- [How to update through the Beryl AX admin panel](https://routeriphub.com/howto/update-gl-inet-beryl-ax-firmware/#how-to-update-through-the-beryl-ax-admin-panel)
- [Which GL-MT3000 file should you download?](https://routeriphub.com/howto/update-gl-inet-beryl-ax-firmware/#which-gl-mt3000-file-should-you-download)
- [The update finished. Why is the hotel Wi-Fi still offline?](https://routeriphub.com/howto/update-gl-inet-beryl-ax-firmware/#the-update-finished-why-is-the-hotel-wi-fi-still-offline)
- [Frequently asked questions](https://routeriphub.com/howto/update-gl-inet-beryl-ax-firmware/#frequently-asked-questions)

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

- [TP-Link Archer AX12 Security Update: Check Your Firmware →](https://routeriphub.com/howto/tp-link-archer-ax12-security-update/)
- [GL.iNet Router Security Update →](https://routeriphub.com/howto/gl-inet-router-security-update-cve-2026-156901/)
- [Update Nighthawk Firmware →](https://routeriphub.com/howto/update-netgear-nighthawk-firmware/)
