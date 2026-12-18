# Linksys MX4300 (LN1301): Router Setup and Login

**Quick answer:** Connect to the MX4300 over Wi-Fi or Ethernet and open `https://192.168.1.1` if it still uses its factory address. For first sign-in, use the default Wi-Fi password on the bottom label. Use your saved admin password if you’ve changed it. The LN1301 is a standalone router; it does not use the Linksys app or work as a Velop mesh node.

## Hardware Configuration & Specifications

Check the model printed on the bottom before using these steps. They apply to the MX4300 marked **LN1301**, not just any Linksys tower-shaped router. The Wi-Fi name and password printed on the label are for your individual unit.

| Item | What to check |
| --- | --- |
| Official model | Linksys MX4300 (LN1301) |
| Wi-Fi | Tri-band Wi-Fi 6; Linksys quotes up to 4.2 Gbps across its radios. This is a combined rating, not the speed of a device or internet line. |
| Factory management address | `https://192.168.1.1`; use the current address if it was changed |
| Factory admin password | Use the default Wi-Fi password on the bottom label. The documented web login asks for a password, not a universal username/password pair. |
| Wired ports | One gigabit Internet port and three gigabit Ethernet ports |
| USB port | Reserved; don’t buy a drive expecting it to work as shared storage |
| Setup and management | Plug-and-Play on a supported connection, or the local web dashboard; no Linksys app or mesh support |

## Hardware Architecture & Deployment Notes

### Connect it as your main router

1. Connect the modem’s Ethernet output to the MX4300’s **Internet** port, not one of the three Ethernet ports meant for your devices.
2. Power on the MX4300. With an internet service that supplies its connection settings automatically, the router can start Plug-and-Play setup. A blinking white light indicates setup is in progress.
3. When the light turns solid blue, connect a device to the Wi-Fi name on the bottom label. Try loading a public website. If you’re using a phone, briefly disable mobile data for that check so you know the router is carrying the traffic.

### If your connection needs manual settings

Use manual setup if your provider requires PPPoE or a fixed WAN IP. Have the exact values from your provider ready. Once signed in, go to **Connectivity → Internet Settings → Edit**, select the connection type your provider uses, and save the settings. When the dashboard shows **Connected**, verify by loading a page from a device on the MX4300’s network. Don’t copy internet settings from another provider.

## Password Lookup & Resolving Subnet Conflicts

### Credential behavior

First connect to the MX4300, enter the confirmed local address in the browser’s address bar and check that the page belongs to your router. At factory settings, the default Wi-Fi password printed on the label also works for the admin login. If you changed the admin password, signing in with the label password may fail even if you can join the network over Wi-Fi.

When the right login screen opens but the password fails, try the **Reset password** link on that screen. Follow the prompts and have the recovery key from the label to hand. This is a different step from erasing the router with the physical Reset button. Don’t enter the key into a search result or a login page you can’t verify.

### If another router already uses 192.168.1.1

You may be opening the upstream gateway rather than the MX4300. Connect a computer to one of the MX4300’s LAN ports and briefly turn off the computer’s Wi-Fi. Check its current [router or default gateway address](/find-router-ip/), then confirm the expected device appears before signing in. Don’t assume this model automatically moves to `192.168.0.1`.

If both boxes are routing, there may be two layers of NAT. Before replacing the upstream gateway or changing its mode, check whether it also handles provider-managed phone or TV service. Getting the right local sign-in page doesn’t by itself establish that the upstream box can be removed.

## How to Factory Reset the Linksys MX4300 (LN1301)

Reset only after checking the connection, the current address and the password recovery option. Make sure you can restore the internet settings and Wi-Fi configuration first. Linksys says to hold the recessed Reset button until the top light goes red, fades, then flashes bright red again. That takes about 15 seconds on this model. Release it at the documented light cue and let the router restart. A solid purple light indicates it’s ready for setup.

After setup, check both the local dashboard and a public website. If the provider requires PPPoE or a static WAN IP, re-enter the provider settings before treating a red light as a hardware fault.

## LED Indicator Diagnostic Cheat-Sheet

The LN1301 has one top status indicator. Don’t diagnose it using another Velop model’s WPS or mesh-node chart.

| Top light | What to do |
| --- | --- |
| Blinking blue | The unit is starting. Give it time to finish before changing settings. |
| Blinking white | Plug-and-Play is running. Wait for the result before trying manual setup. |
| Solid purple | Ready for setup. If the dashboard and a device both confirm the internet works, Linksys notes that Plug-and-Play may simply not have run on the upstream network. |
| Solid blue | The router reports an internet connection. If one device still can’t browse, troubleshoot that device’s connection first. |
| Solid red | Check the modem and the cable to the router’s Internet port. Confirm your provider’s WAN connection type if the cabling is right. |

## Official Documentation

- [Linksys MX4300 (LN1301) support and model FAQ](https://support.linksys.com/kb/article/1012-en/) covers specs, the factory login, reset and feature support.
- [Linksys manual Internet setup](https://support.linksys.com/kb/article/1015-en/) shows the dashboard path for PPPoE, static WAN settings, and automatic configuration.

**Site owner:** [Vikas Behl](/authors/vikas-behl/), Senior Technical Support & Network Engineer.
**Verification:** Checked against Linksys’s model documentation, including its [top-light reference](https://support.linksys.com/kb/article/1013-en/). This page does not claim hands-on testing.
