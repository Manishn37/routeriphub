# One Device Won’t Connect to Deco Wi-Fi? Check These Settings

Canonical HTML: https://routeriphub.com/howto/one-device-wont-connect-deco-wifi/

Wi-Fi & Mesh 8 min read • [All Setup Guides](https://routeriphub.com/howto/)


Quick Answer

When one device won’t connect to Deco Wi-Fi, try a second device on the same network in the same room. If it works, check where the first device stops. A missing Wi-Fi name, a rejected password and a connection with no internet each call for a different fix.

[Image: A smartphone and laptop showing Wi-Fi settings beside a white cylindrical mesh router.]

Compare another device in the same room before changing mesh settings.

## Start with the message on the device

| What you see | What to check first |
| --- | --- |
| Your Deco network doesn’t appear | Supported Wi-Fi bands and whether the network is visible |
| The password prompt keeps returning | The exact Wi-Fi name, saved password and security compatibility |
| The device stays on “Obtaining IP address” | Automatic IP settings and the router handing out addresses |
| Connected, no internet | Access controls and whether the device can reach the web |
| It joins, then drops when you move | The linked Deco and roaming behavior |

Keep the working phone connected. You may need it to open the Deco app. Avoid changing the household password while you’re still trying to fix a single device.

## The Wi-Fi name is missing

Open **More → Wi-Fi Settings** on the working phone. Compare the name displayed there with the list on the problem device. Check whether the main network is hidden and whether a band the device supports is enabled.

An older printer may see the main 2.4 GHz network and never show a separate 6 GHz network. If the printer lists several neighboring networks, its radio is at least scanning. If it lists nothing beside the main Deco, check the printer’s wireless mode before changing the mesh.

Try the device near the main Deco. If the network appears only there, [compare coverage in the two rooms](https://routeriphub.com/howto/wifi-slow-in-one-room/). A range problem can look like a missing network.

## The password works on other devices

A phone that’s already connected may be using a saved password. Check the current Wi-Fi password in the Deco app before removing the saved network on the failing device. Use the password for that specific Wi-Fi name. Your TP-Link account password signs you in to the app.

| Device | Remove just the saved Wi-Fi entry |
| --- | --- |
| iPhone or iPad | In **Settings → Wi-Fi**, tap the information button beside the network, or tap **Edit** to find saved networks, then choose **Forget This Network** if available. |
| Windows 11 | Open **Settings → Network & internet → Wi-Fi → Manage known networks**. Select the saved network and choose **Forget**. |
| Printer or TV | Use its wireless setup menu to select the network again. Check the manufacturer’s instructions before clearing other settings. |

Join again and manually enter the verified password. If you changed the router recently, old credentials can linger even when you reused the network name. [Apple](https://support.apple.com/en-us/102480) and [Microsoft](https://support.microsoft.com/en-us/windows/experience/connectivity-networking/fix-wi-fi-connection-issues-in-windows) document the saved-network controls. Apple notes that forgetting a network can also remove its saved credentials from your other devices on the same Apple Account using iCloud Keychain. Keep another working way to manage the Deco before doing this; you can also turn Wi-Fi off and back on first.

If the password is correct, check the security modes listed in the device manual. For devices using Wi-Fi 7 MLO, [compare the regular and MLO networks](https://routeriphub.com/howto/tp-link-deco-wifi-7-mlo-not-working/). An older printer that supports only WPA2 can’t join a WPA3-only network. If your model offers a separate protected IoT network, try it with a protected, compatible security mode, such as WPA2-Personal for a device that requires it. Leave the main network protected; don't create an open network. [TP-Link’s Deco app guide](https://static.tp-link.com/upload/manual/2025/202501/20250108/1910013892_Deco%20App%20User%20Guide_FW1.12.0.pdf#page=69) documents separate IoT band and security settings.

[Image: A person looking at the Wi-Fi network list on a smartphone beside a laptop.]

Check the exact saved network name and password before forgetting the entry.

### Check whether Deco is rejecting this particular device

On networks that support it, open **Security → Wi-Fi Access Control**. In Block List mode, check whether the device was blocked accidentally. In Allow List mode, only approved devices can join the protected network (guest access can have an exception). Have the network owner review the entry. Older firmware may instead offer a Block List menu.

Compare the Wi-Fi address the device uses for this network with the entry in Deco. An iPhone can use a [private Wi-Fi address](https://support.apple.com/en-us/102509) that differs from the one on the box. Verify that address before editing an access rule. You can leave privacy protection enabled. Recheck the current address after forgetting and rejoining a network because it may have changed.

[TP-Link’s access control guide](https://www.tp-link.com/us/support/faq/3833/) explains why the menu may be missing on mixed systems. All units need to support the feature.

## The device joins but doesn’t get online

Look in the device’s network details for an IP address and default gateway. If you previously assigned a manual IP on another network, write down the old values. On a personal device that normally uses DHCP, return IP assignment to automatic and reconnect. Leave a managed work/school device’s assigned settings alone and ask its administrator. If a Windows PC shows a 169.254.x.x IPv4 address without an IPv4 gateway and pages fail, it may not have received a DHCP lease; that alone doesn't rule out working IPv6.

| Comparison | What to try next |
| --- | --- |
| The device joins a protected guest network but fails on the main one | Compare the main network’s security mode and access rules. Guest Wi-Fi can limit local printer access. |
| One device has a valid IP and gateway, but its internet access is blocked | Ask the network owner to check any [Deco Family or Parental Controls profile](https://www.tp-link.com/us/support/faq/2996/) and time restrictions before changing router settings. |
| A Windows PC joins but websites won’t open | Follow the [Windows connected without internet checks](https://routeriphub.com/howto/wifi-connected-no-internet-windows/). |
| A phone joins but apps fail | If safe to do so, turn off cellular data briefly and try the [iPhone and Android connection checks](https://routeriphub.com/howto/wifi-connected-no-internet-android-iphone/). Turn cellular data back on after the test. |

## Try a roaming change only if simpler checks fail

Some client devices have trouble joining when Fast Roaming is enabled. In **More → Advanced → Fast Roaming**, note the original setting. If it’s on, choose a quiet time to turn it off for one test. Fast Roaming is a network-wide setting, so other devices can be affected. Try the same device in the same spot.

Restore the setting if it makes no difference. If disabling it consistently helps, check for an update to the client’s Wi-Fi driver or firmware. [TP-Link’s connection guide](https://www.tp-link.com/us/support/faq/2718/) describes this compatibility issue.

## Frequently asked questions

[Image: A hand operating the small control panel of a home printer.]

Check the printer’s own network details before changing the router.

### My printer is listed online. Why can’t I print?

The printer may have joined successfully while the computer still points to its old address, or the computer and printer may be on networks that cannot reach one another. Check the printer’s current network details against the computer’s saved entry. For an HP printer, use the [printer checks after a router change](https://routeriphub.com/howto/hp-printer-offline-after-router-change/).

### Should I factory reset the main Deco for one device?

Usually no. Try that device on another trusted network and see whether it can connect there. If it fails on both, contact the device maker with the exact error. If it fails only on Deco, include its model and the network settings you compared.

**How we checked this guide**

We checked TP-Link’s compatibility advice alongside Apple’s and Microsoft’s network settings instructions. We didn’t perform hands-on hardware tests.

VB

Site Owner [Vikas Behl](https://routeriphub.com/authors/vikas-behl/) 12+ Yrs Exp

Senior Technical Support & Network Engineer

Sources TP-Link support documentation and Apple/Microsoft device guidance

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

- [Start with the message on the device](https://routeriphub.com/howto/one-device-wont-connect-deco-wifi/#start-with-the-message-on-the-device)
- [The Wi-Fi name is missing](https://routeriphub.com/howto/one-device-wont-connect-deco-wifi/#the-wi-fi-name-is-missing)
- [The password works on other devices](https://routeriphub.com/howto/one-device-wont-connect-deco-wifi/#the-password-works-on-other-devices)
- [The device joins but doesn’t get online](https://routeriphub.com/howto/one-device-wont-connect-deco-wifi/#the-device-joins-but-doesnt-get-online)
- [Try a roaming change only if simpler checks fail](https://routeriphub.com/howto/one-device-wont-connect-deco-wifi/#try-a-roaming-change-only-if-simpler-checks-fail)
- [Frequently asked questions](https://routeriphub.com/howto/one-device-wont-connect-deco-wifi/#frequently-asked-questions)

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

- [TP-Link Deco Access Point Mode Setup Without Double NAT →](https://routeriphub.com/howto/tp-link-deco-access-point-mode/)
- [TP-Link Deco Keeps Restarting? Check Power and Boot Loops →](https://routeriphub.com/howto/tp-link-deco-keeps-restarting/)
- [How to Connect 2.4 GHz Smart Devices to TP-Link Deco →](https://routeriphub.com/howto/connect-2-4-ghz-smart-devices-tp-link-deco/)
