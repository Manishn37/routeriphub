# How to Separate 2.4 GHz and 5 GHz Wi-Fi Networks

Canonical HTML: https://routeriphub.com/howto/separate-2-4-ghz-and-5-ghz-wifi/

Wi-Fi & Mesh 5 min read • [All Setup Guides](https://routeriphub.com/howto/)


Turn off **Smart Connect** or the setting that combines Wi-Fi bands, then give 2.4 GHz and 5 GHz different network names. Save both names and check them on a dual-band phone. Some routers keep the same name on both bands even after you turn Smart Connect off.

[Image: Phone Wi-Fi list showing MapleHome and MapleHome-5 beside a home router]

Check whether both Wi-Fi names appear after saving.

Before splitting, check whether you use Wi-Fi 6E or Wi-Fi 7 with the 6 GHz band. [Apple’s compatibility guidance](https://support.apple.com/en-us/102285) recommends a shared name on all three bands. Separate names can limit compatibility on supported Apple devices; try the temporary setup option first if you only need to connect one accessory.

## Which band should keep the old name?

If you already have a dozen smart plugs on `MapleHome`, keep that name and password on 2.4 GHz. Rename only the 5 GHz band to `MapleHome-5`. You can move a handful of laptops and phones without setting up every plug again, provided the 2.4 GHz security and password stay compatible.

| What you want to keep connected | Name to leave alone | Change this one |
| --- | --- | --- |
| Existing 2.4 GHz lights and plugs | 2.4 GHz | Give 5 GHz a new name |
| Laptops that should stay on 5 GHz | 5 GHz | Give 2.4 GHz a new name and reconnect older devices |
| A single new accessory during setup | Both, if possible | Try a temporary 2.4 GHz setup option first |

If you only need to [pair one smart plug](https://routeriphub.com/howto/smart-plug-wont-connect-2-4-ghz-wifi/), try its setup instructions on the combined network first. A 2.4 GHz device can join a compatible 2.4 GHz radio even when your phone uses 5 GHz.

[Image: Router wireless settings showing Smart Connect off and separate MapleHome and MapleHome-5 names]

Keep the original name for the devices that need it. The pictured settings are for orientation.

## Change the names on a TP-Link router

1. Save a private copy of your existing Wi-Fi settings. Use Ethernet if you can, since saving may disconnect your phone.
2. [Open your router’s settings](https://routeriphub.com/howto/access-my-router-settings-page/). If a mesh system supplies the Wi-Fi, use its controls.
3. Find the wireless menu that matches your screen using [TP-Link’s model-specific paths](https://www.tp-link.com/us/support/faq/3085/). Turn off **Smart Connect** and leave both bands enabled.
4. Edit the **Network Name** or **SSID** for the band you chose. Keep strong security and passwords on both bands. Don’t downgrade security just to split the names.
5. Save and reopen the Wi-Fi list near the router. Join the new name and load a webpage.

| TP-Link web interface | Where to look |
| --- | --- |
| A Wi-Fi section in the main menu | **Wi-Fi → Main Network** |
| An Advanced tab with wireless controls | **Advanced → Wireless → Wireless Settings** |
| One name with no separate fields | Check whether your model or provider supports a split; on [some Xfinity gateways](https://routeriphub.com/howto/xfinity-wifi-settings-grayed-out/), controls may be unavailable. |

[Image: Wall smart plug and person using a laptop near a home router]

Keeping the 2.4 GHz name can avoid re-pairing compatible accessories.

## Only one name appears after saving

First read the two SSID fields again. A disabled Smart Connect switch and two identical names can still produce a single entry in your phone’s list. Confirm both radios are enabled and neither SSID is hidden. If the same Wi-Fi name appears twice, [compare each network before changing it](https://routeriphub.com/howto/wifi-name-showing-twice/).

| What you see | What to check |
| --- | --- |
| Both names on a laptop, one on a plug | A 2.4 GHz-only plug won’t list 5 GHz. |
| The second name appears only near the router | Test the same phone in both rooms before changing anything else. |
| The original name remains on an extender | Check the [extender’s wireless settings](https://routeriphub.com/howto/install-wifi-extender/) separately. |

### Do different Wi-Fi names keep devices apart?

Two names can still lead to the same home network. For visitors, use a [guest network with local access restricted](https://routeriphub.com/howto/guest-wifi-network-setup/) and test whether a guest device can reach your printer.

### Can I combine the bands again?

Yes, if your router supports it. Restore the original name and security settings and turn Smart Connect back on. Devices that saved only the temporary name may need to rejoin. With a compatible 6 GHz network, restoring the shared name can also restore the full compatibility described in Apple’s guidance above.

No hands-on hardware test results are claimed.

VB

Site Owner [Vikas Behl](https://routeriphub.com/authors/vikas-behl/) 12+ Yrs Exp

Senior Technical Support & Network Engineer

Sources TP-Link and Apple wireless support documentation

Updated Dec 30, 2026

### Default Gateway Directories & Subnets

Access login sheets and diagnostic consoles for major RFC 1918 private gateway subnets:

[192.168.1.1 Gateway Hub →](https://routeriphub.com/ip/192-168-1-1/)[192.168.0.1 Gateway Hub →](https://routeriphub.com/ip/192-168-0-1/)[10.0.0.1 Gateway Hub →](https://routeriphub.com/ip/10-0-0-1/)[192.168.1.254 Gateway Hub →](https://routeriphub.com/ip/192-168-1-254/)[All Gateway IPs Directory →](https://routeriphub.com/ip/)

### Router Manufacturer Portals

Browse factory default credentials, setup guides, and model databases by brand:

[Netgear Routers →](https://routeriphub.com/brands/netgear/)[TP-Link Routers →](https://routeriphub.com/brands/tp-link/)[ASUS Routers →](https://routeriphub.com/brands/asus/)[Linksys Routers →](https://routeriphub.com/brands/linksys/)[Cisco Routers →](https://routeriphub.com/brands/cisco/)[D-Link Routers →](https://routeriphub.com/brands/d-link/)[All Brand Hubs →](https://routeriphub.com/brands/)

### Free Networking Diagnostics & Tools

[Auto-Detect Gateway →](https://routeriphub.com/tools/detect-gateway/)[Subnet Calculator →](https://routeriphub.com/tools/subnet-calculator/)[Wi-Fi QR Code Generator →](https://routeriphub.com/tools/wifi-qr-code/)[Find Router IP →](https://routeriphub.com/find-router-ip/)

### Table of Contents

- [Which band should keep the old name?](https://routeriphub.com/howto/separate-2-4-ghz-and-5-ghz-wifi/#which-band-should-keep-the-old-name)
- [Change the names on a TP-Link router](https://routeriphub.com/howto/separate-2-4-ghz-and-5-ghz-wifi/#change-the-names-on-a-tp-link-router)
- [Only one name appears after saving](https://routeriphub.com/howto/separate-2-4-ghz-and-5-ghz-wifi/#only-one-name-appears-after-saving)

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

- [TP-Link Deco Wi-Fi 7 MLO Not Working? Fix Connection Drops →](https://routeriphub.com/howto/tp-link-deco-wifi-7-mlo-not-working/)
- [One Device Won’t Connect to Deco Wi-Fi? Check These Settings →](https://routeriphub.com/howto/one-device-wont-connect-deco-wifi/)
- [TP-Link Deco Access Point Mode Setup Without Double NAT →](https://routeriphub.com/howto/tp-link-deco-access-point-mode/)
