# How to Connect 2.4 GHz Smart Devices to TP-Link Deco

Canonical HTML: https://routeriphub.com/howto/connect-2-4-ghz-smart-devices-tp-link-deco/

Wi-Fi & Mesh 7 min read • [All Setup Guides](https://routeriphub.com/howto/)


Quick Answer

Try pairing your 2.4 GHz plug, bulb or camera on your usual Deco Wi-Fi first. If your setup app requires your phone to use 2.4 GHz and pairing fails, open **More → IoT Network** where available. Create a password-protected 2.4 GHz network, join it on your phone and retry pairing.

[Image: A phone, white mesh router and smart plug on a kitchen counter]

Start on your usual Wi-Fi; use a supported 2.4 GHz IoT network if your setup app needs it.

## Do you actually need a separate network?

A 2.4 GHz plug can often join a network that also broadcasts 5 GHz under the same name. Try your usual Wi-Fi first. A separate name helps when the setup app checks your phone’s band or keeps choosing the wrong network.

| What happens during setup | Best next step |
| --- | --- |
| The device pairs on your regular Wi-Fi | Keep it there. You’re done. |
| The setup app insists your phone must use 2.4 GHz | Join a dedicated 2.4 GHz IoT network on your phone. |
| Your Deco has no IoT Network option | Try the temporary band change below, if supported. |
| The device already appears online in Deco | Skip pairing for now. Check discovery and control in the device’s own app. |

[Image: Hands holding a phone beside a powered smart plug in a wall outlet]

Join the 2.4 GHz network on your phone and use the device maker’s pairing instructions.

## Create a 2.4 GHz IoT network in the Deco app

For example, if your home network is called *Maple*, use *Maple-Devices* for your smart devices. A distinct name lets you check at a glance which Wi-Fi your phone has joined.

1. Select your home network in the Deco app. Open **More → IoT Network** and turn it on.
2. Enter a new Wi-Fi name and a strong, unique password. Under **Security**, choose a protected mode the device supports. WPA2 is a common option for older equipment. Avoid **None**.
3. Open **Bands**, select **2.4 GHz** only and save. Look for the new name in your phone’s Wi-Fi list.
4. Join that network on the phone. Put the plug, bulb or camera into its manufacturer’s pairing mode and reopen its setup app.
5. When asked for home Wi-Fi, select *Maple-Devices* in this example. Enter the password you created for that network.

[TP-Link’s smart home setup guide](https://www.tp-link.com/us/support/faq/4420/) shows the menu and band options. App screens vary by model and firmware.

**Keep the new network on after pairing.** Your phone can return to the main network once setup succeeds if the device and local-control permissions allow it. Test control from the main network before relying on it. The smart device will continue looking for the Wi-Fi name you gave it.

## What if IoT Network is missing?

Check [**More → System → Update Deco**](https://www.tp-link.com/us/support/faq/1599/) when the network is stable; feature availability depends on model and firmware. Update only with stable power and internet. If your system still doesn’t offer an IoT network, [TP-Link documents a temporary 5 GHz switch](https://www.tp-link.com/us/support/faq/2718/) for devices that have trouble joining.

Wait until nobody needs an uninterrupted Wi-Fi connection. Note the current bands in **More → Wi-Fi Settings**. If the app lets you select 2.4 GHz alone on the main network, do so briefly. Leave the Wi-Fi name, password and security mode unchanged.

Reconnect your phone to that network and finish pairing. Restore the original bands as soon as setup finishes, even if it fails. The plug should still see its original 2.4 GHz network after 5 GHz comes back.

| If the phone keeps switching away | Try this |
| --- | --- |
| It jumps to the main Wi-Fi during IoT setup | Temporarily turn off auto-join for that saved network. Re-enable it afterward. |
| It uses cellular during setup | Turn off mobile data for the local pairing step, then restore it. |
| The device asks you to join its temporary Wi-Fi | Follow the device maker’s instructions. Switch back to the intended home network when the app prompts you. |

[Image: A lit table lamp connected to an indoor smart plug at a wall outlet]

Test a compatible lamp after moving the smart plug to its final outlet.

## Check that the device works where you’ll use it

A plug can pair on the kitchen counter and fail farther from the nearest unit. Move it to a suitable final outlet, wait for it to reconnect and try switching a compatible lamp on and off. Look for an actual response from the lamp.

| What you see | What it means |
| --- | --- |
| The plug never appears in Deco’s online devices | Check the band, password and [smart plug pairing indicators](https://routeriphub.com/howto/smart-plug-wont-connect-2-4-ghz-wifi/). |
| Deco lists it online, but Apple Home or Google Home can’t find it | Check local permissions and whether Device Isolation blocks access from your phone or hub. |
| A camera works at home but fails over cellular | The Wi-Fi pairing worked. Check the [camera’s remote access and app permissions](https://routeriphub.com/howto/tapo-camera-wifi-not-mobile-data/). |

## Frequently asked questions

### Does Deco’s IoT network isolate devices automatically?

A separate Wi-Fi name alone doesn’t guarantee isolation. TP-Link describes [Device Isolation](https://www.tp-link.com/us/support/faq/3968/) as a separate control. Isolated devices can reach the internet while communication with the main network is restricted. Decide whether the device needs local control before changing that protection. On supported models, check Security → Device Isolation and only change the affected device’s setting if appropriate to your network’s security policy.

### What if only one device keeps dropping after setup?

Check [which devices are currently connected](https://routeriphub.com/howto/see-who-is-connected-to-wifi/). Test the affected device near a working Deco, then return it to its usual location. If it fails only at the original spot, work on coverage there before re-pairing every device in the house. If it still fails close to Deco, review Fast Roaming and Beamforming under More → Advanced where supported. Note the current values, test one setting at a time and restore it if it makes no difference. Changes may affect other clients.

**How we checked this guide**

We checked the IoT network, band selection, firmware update and device isolation options in TP-Link’s support guides. We didn’t perform hands-on hardware tests.

VB

Site Owner [Vikas Behl](https://routeriphub.com/authors/vikas-behl/) 12+ Yrs Exp

Senior Technical Support & Network Engineer

Sources TP-Link support documentation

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

- [Do you actually need a separate network?](https://routeriphub.com/howto/connect-2-4-ghz-smart-devices-tp-link-deco/#do-you-actually-need-a-separate-network)
- [Create a 2.4 GHz IoT network in the Deco app](https://routeriphub.com/howto/connect-2-4-ghz-smart-devices-tp-link-deco/#create-a-24-ghz-iot-network-in-the-deco-app)
- [What if IoT Network is missing?](https://routeriphub.com/howto/connect-2-4-ghz-smart-devices-tp-link-deco/#what-if-iot-network-is-missing)
- [Check that the device works where you’ll use it](https://routeriphub.com/howto/connect-2-4-ghz-smart-devices-tp-link-deco/#check-that-the-device-works-where-youll-use-it)
- [Frequently asked questions](https://routeriphub.com/howto/connect-2-4-ghz-smart-devices-tp-link-deco/#frequently-asked-questions)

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

- [TP-Link Deco Slow Speed? Find the Bottleneck First →](https://routeriphub.com/howto/tp-link-deco-slow-speed/)
- [TP-Link Deco App Not Working? Fix Login and Setup Errors →](https://routeriphub.com/howto/tp-link-deco-app-not-working/)
- [TP-Link Deco Keeps Disconnecting? Find Which Unit Is Failing →](https://routeriphub.com/howto/tp-link-deco-keeps-disconnecting/)
