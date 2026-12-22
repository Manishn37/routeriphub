# ASUS RT-AX88U (AX6000) Setup: Complete Installation and Configuration Guide

Canonical HTML: https://routeriphub.com/routers/asus-rt-ax88u/

ASUS RT-AX88U setup takes about 15 minutes. Connect your modem to the WAN port, power on the router, join its Wi-Fi, then open `http://www.asusrouter.com` or `http://192.168.50.1` and follow the Quick Internet Setup wizard. Change the admin password before you finish.

[Image: ASUS RT-AX88U AX6000 dual-band Wi-Fi 6 router hardware setup with 4 external beamforming antennas]

ASUS RT-AX88U AX6000 dual-band Wi-Fi 6 router hardware setup with four gold-accented external antennas on workstation desk.

### Quick Setup Snapshot (USA Deployment)

- **Default Gateway Address:** [192.168.50.1](https://routeriphub.com/ip/192-168-50-1/) or [router.asus.com](http://router.asus.com) (Older firmware may respond on [192.168.1.1](https://routeriphub.com/ip/192-168-1-1/)).
- **Factory credentials:** The [ASUS RT-AX88U manual](https://dlcdnets.asus.com/pub/ASUS/wireless/RT-AX88U/E14778_RT-AX88U_UM_web.pdf#page=14) documents `admin` / `admin` in the factory state. If Quick Internet Setup opens, follow it. Use the admin login you created on an already configured router.
- **Default Wi-Fi SSIDs:** `ASUS_XX` (2.4GHz) and `ASUS_XX_5G` (5GHz) broadcast unencrypted out-of-the-box until initial pairing.
- **Broadband Compatibility:** Supports all major US ISPs including Comcast Xfinity, Charter Spectrum, Cox, AT&T Fiber ([IP Passthrough](https://routeriphub.com/howto/fiber-ont-bridge-mode-setup/)), Verizon Fios, and CenturyLink PPPoE with VLAN 201 tagging.

## What is the RT-AX88U?

The RT-AX88U is a dual-band Wi-Fi 6 router rated AX6000. It delivers up to 1,148Mbps on 2.4GHz and 4,804Mbps on 5GHz, both 4x4. Those are link rates, so your real speed will be lower.

| Spec | RT-AX88U |
| --- | --- |
| Wi-Fi standard | Wi-Fi 6 (802.11ax), dual-band |
| Speed rating | AX6000 (1148 + 4804Mbps) |
| WAN port | 1 x Gigabit |
| LAN ports | 8 x Gigabit |
| USB | 2 x USB 3.1 Gen 1 |
| Processor and RAM | 1.8GHz quad-core, 1GB RAM |

The eight LAN ports are the main draw. They suit a home with a NAS, several desktops and a switch. There is no 2.5G port, so every wired link tops out at 1Gbps.

Do not confuse it with the RT-AX88U Pro. The Pro adds dual 2.5G ports and a 2.0GHz processor, but it cuts the LAN count to five.

[Image: ASUS RT-AX88U rear diagram from left: USB, WAN, eight LAN ports, WPS, reset, DC input and power.]

Rear panel of the original ASUS RT-AX88U, not the Pro. The single WAN port sits to the left of the eight LAN ports. Simplified illustration, not to scale.

**Lifecycle Notice & End of Life (EOL) Advisory:**

ASUS lists the RT-AX88U as end of life. The support page says its firmware, utilities and manual will no longer be updated. The router still works, but expect no new features and plan for that when you judge long-term security. If you need ongoing security patches, consider third-party community firmware such as AsusWRT-Merlin (check legacy branch availability) or isolate IoT devices on dedicated guest VLANs.

## What you need before you start

Gather these items first.

- **A modem or fiber ONT with an active internet plan.** Compatible with DOCSIS 3.1 cable modems (Arris Surfboard, Netgear Nighthawk CM series, Motorola) and Gigabit fiber optical network terminals.
- **A phone with the ASUS Router app, or a computer with a browser.** For mobile configuration, install the ASUS Router app from the Apple App Store or Google Play Store. For web setup, any modern browser (Chrome, Edge, Safari, Firefox) works seamlessly.
- **ISP login details if your line uses PPPoE.** Common on CenturyLink, Frontier DSL, and certain regional fiber providers. Most US cable providers (Xfinity, Spectrum) use Automatic IP (DHCP) and do not need credentials.
- **An Ethernet cable for the modem link.** Ensure you use a Cat6 or Cat5e RJ-45 cable to sustain full gigabit throughput between the modem and the blue WAN port.
- **An open, central spot.** Keep it off the floor and away from microwaves, metal cabinets, cordless phone base stations, and thick masonry walls that attenuate 5GHz signals.

Attach all four antennas before you power on. Tilt them for the best spread across the house. For a single-story ranch home or sprawling apartment, keep all four antennas pointing straight up at 90 degrees. For a two-story or three-story home, tilt the two outer antennas at 45-degree angles to project radio waves vertically toward upper and lower floors.

## Install the router

Follow these steps in order.

1. **Power off the modem.** Unplug its power cord from the wall outlet. If your modem has a built-in battery backup for VoIP phone service, remove the battery or press the pinhole battery-disconnect button for 15 seconds to ensure the MAC table clears.
2. **Connect the modem to the router's blue WAN port with an Ethernet cable.** Snap the RJ-45 connector firmly into the dedicated blue Gigabit WAN port on the back of the RT-AX88U until you hear an audible click.
3. **Connect the power adapter and switch the router on.** Insert the barrel connector into the DC-IN jack, plug the power brick into an AC surge protector, and press the Power button on the rear panel.
4. **Turn the modem back on and wait about two minutes.** Allow the modem to finish its downstream/upstream channel bonding handshake with your ISP headend before continuing.
5. **Join the router's default Wi-Fi from your phone or computer, or plug a computer into any LAN port.** Look for the factory network names `ASUS_XX` or `ASUS_XX_5G` on your device's Wi-Fi list. Alternatively, connect a patch cable into LAN port 1 through 8.

**Modem Connection Troubleshooting:** If the internet light stays off, restart the modem first, then the router. Cable-modem users sometimes need their ISP to register a new device. Major US cable operators like Comcast Xfinity and Charter Spectrum lock their connection to the MAC address of the previous router. A complete 5-minute power cycle of the cable modem forces it to bind to the RT-AX88U's WAN MAC address. If you use the Xfinity App, you can also initiate an automated modem reboot or re-provisioning signal.

## Log in and run the setup wizard

ASUS lets you open the settings page in two ways. Enter the router's LAN IP, such as `http://192.168.50.1`, or use `http://www.asusrouter.com`. Current ASUS firmware uses `192.168.50.1`. Older units and firmware often use `192.168.1.1`. If one address fails, try the other.

[Image: ASUS RT-AX88U bottom product barcode label displaying default 192.168.50.1 gateway IP and admin login credentials]

Product specification label on router underside showing factory default gateway 192.168.50.1, default SSID schema, serial number, and hardware revision.

ASUS says some models print the default username and password on a label. The default login is `admin` for both when no label exists. On a fresh router, the Quick Internet Setup wizard usually opens by itself and asks you to set a new login.

1. **Open the address in a browser.** Type `http://192.168.50.1` or `http://router.asus.com` directly into the address bar at the top of your browser window (do not type it into Google or Bing search boxes).
2. **Let the wizard detect your connection type.** Click "Create a New Network". The AsusWRT Quick Internet Setup (QIS) engine will query the WAN interface to determine whether your connection is Automatic IP (DHCP), PPPoE, or Static IP.
3. **Enter ISP details if it asks, as on PPPoE lines.** If your provider requires PPPoE authentication, enter your ISP username and password. For CenturyLink fiber customers, click "Special Requirement from ISP" and set 802.1Q VLAN ID to `201` on the WAN port.
4. **Set the Wi-Fi name and password.** Input your desired Wireless Network Name (SSID) for both the 2.4GHz and 5GHz bands, followed by a robust WPA2/WPA3 pre-shared key.
5. **Create a new router username and password.** Define an administrative account name other than default `admin` and assign a strong management password.

**Security Warning:** Do not keep `admin` / `admin`. Public lists publish it for this model. Leaving default credentials active exposes your router to automated credential stuffing attacks and botnet infiltration if remote management or WAN web access is inadvertently enabled.

If the page shows a certificate warning, that is normal for a local address. Some users report trouble when a browser forces HTTPS, so type `http://` explicitly. Modern web browsers like Chrome and Safari automatically try HTTPS first, which triggers an SSL warning (e.g. `NET::ERR_CERT_AUTHORITY_INVALID`) because the router uses a self-signed local certificate. Click "Advanced" and choose "Proceed to 192.168.50.1 (unsafe)" to continue into the AsusWRT dashboard.

## Configure Wi-Fi settings

Good settings matter more than the speed rating. Take five minutes here.

- **Network name.** Pick a unique SSID that hides your name and address. Avoid identifying information such as "Smith-Family-Apartment-3B" that invites targeted attacks.
- **Security.** Use WPA3-Personal if every device supports it. Otherwise choose WPA2/WPA3. WPA3 provides robust Protection Against Offline Dictionary Attacks via Simultaneous Authentication of Equals (SAE). Older smart home plugs (2.4GHz) may require WPA2-Personal (AES) to establish a handshake.
- **Password.** Use 14 or more characters combining upper and lowercase letters, numerals, and special characters.
- **Band steering.** Turn on Smart Connect for one shared name, or split the bands if an older gadget will not join. Smart Connect automatically directs dual-band clients between 2.4GHz and 5GHz based on signal RSSI and channel load. If legacy 2.4GHz smart devices struggle during setup, disable Smart Connect and configure discrete SSIDs (e.g., `HomeNet_2G` and `HomeNet_5G`).
- **Guest network.** Enable it for visitors and smart-home devices. Go to *Guest Network* in the AsusWRT sidebar, enable a dedicated guest SSID, and ensure "Access Intranet" is toggled **OFF** so guest devices cannot probe your primary PCs, NAS storage, or printer.

The router supports 160MHz channels and 1024-QAM on the 5GHz band, which gives its top speeds at short range. Use 5GHz for laptops, consoles and TVs near the router. Use 2.4GHz for far rooms. In the United States, enabling 160MHz bandwidth utilizes Dynamic Frequency Selection (DFS) channels (channels 52 to 144). If you live near an airport or Doppler weather radar station, the router may temporarily switch off 160MHz channels upon detecting radar pulses; if you experience dropped connections, set 5GHz channel bandwidth to 20/40/80 MHz.

Wire anything stationary. The eight LAN ports make this easy, and cables remove interference. Desktop towers, gaming consoles (PlayStation 5, Xbox Series X), Apple TV 4K streaming boxes, and smart TVs deliver noticeably lower latency and zero packet loss over Cat6 Ethernet, leaving wireless airtime free for smartphones, tablets, and laptops.

**USB 3.0 Interference Toggle:** If you connect an external hard drive to the front or rear USB 3.1 ports for AiDisk or Samba sharing, open *Wireless → Professional → 2.4GHz* and verify that **Reducing USB 3.0 Interference** is enabled. Unshielded USB 3.0 data transfer generates broadband RF noise around 2.5GHz that degrades 2.4GHz Wi-Fi range.

## Update the firmware

Update right after setup. ASUS's support page lists firmware 3.0.0.4.388_24386 as the newest release, with earlier builds below it. Check the page for the exact current file.

ASUS also recommends a factory-default reset after some firmware installs. One release note says the reset activates every new security adjustment. Major kernel and driver updates frequently modify internal NVRAM variable structures; failing to perform a clean reset after flashing can lead to sporadic Wi-Fi disconnects or ghost configuration values.

1. **Download the firmware for the RT-AX88U from the ASUS support site and unzip it.** Confirm the downloaded file ends in `.trx` or `.w`. Never attempt to flash firmware intended for the RT-AX88U Pro or RT-AC88U onto the RT-AX88U.
2. **Log in to the router.** Open `http://192.168.50.1` in your browser and enter your administrative credentials.
3. **Open Administration, then Firmware Upgrade.** Navigate to the left navigation menu, click *Administration*, and select the *Firmware Upgrade* tab across the top header.
4. **Choose the file and click Upload.** Under the "Manual firmware update" section, click "Choose File", select the extracted `.trx` binary on your local computer, and press "Upload".
5. **Wait until the router restarts.** The flashing process takes approximately 3 to 5 minutes. The Power and Wi-Fi LEDs will flash while writing the flash memory.

**Critical Update Precaution:** Do not unplug the router during the update. Power interruptions while writing to the flash ROM can corrupt the bootloader partition. If an update fails, ASUS offers a **Rescue Mode** that uploads firmware through a special recovery state. To enter Rescue Mode: power off the router, hold down the rear Reset button, turn on the power switch while continuing to hold Reset until the Power LED blinks slowly, assign static IP `192.168.1.10` to your PC Ethernet adapter, and run the official ASUS Firmware Restoration Utility to flash the stock image.

## Factory reset

A reset erases your Wi-Fi settings, port rules and passwords. Use it when you are locked out or after a firmware release that recommends it.

[Image: Hardware factory reset procedure on ASUS RT-AX88U using rear pinhole button and paperclip]

Pressing the recessed Reset button with an unfolded paperclip while powered on to initiate NVRAM wipe.

1. **Keep the router powered on.** Ensure the Power LED on the front display panel is illuminated solid white or blue.
2. **Find the small Reset hole on the back panel.** The recessed Reset button is located next to the DC power jack and power switch.
3. **Hold the button with a paper clip until the power light blinks.** Insert an unfolded paperclip or SIM ejector tool into the hole, press firmly until you feel the tactile microswitch click, and hold it continuously for 5 to 10 seconds until the Power LED starts blinking slowly.
4. **Release it and wait for the router to restart.** Remove the paperclip. The router will wipe its NVRAM storage partition and automatically reboot into out-of-the-box factory defaults (takes roughly 2 minutes).
5. **Run setup again from the login step.** Connect to the open `ASUS_XX` Wi-Fi broadcast or plug into LAN 1, open `http://192.168.50.1`, and complete the Quick Internet Setup wizard.

**Hardware WPS Hard Reset Alternative:** If the standard reset pinhole fails to clear corrupted settings, perform an ASUS Hard Factory Reset (WPS Method): Turn the router OFF with the power switch. Press and hold the **WPS** button on the front/side panel. While holding WPS down, power the router ON. Continue holding the WPS button until the Power LED turns on, flashes, and turns off (about 10-15 seconds). Release WPS, power cycle the router once more, and wait for normal initialization.

After a reset, the router returns to its default IP. Write down your ISP login details first.

## Frequently Asked Questions (FAQ)

What is the default login for the RT-AX88U?

ASUS gives `admin` for both username and password when no label states otherwise. The setup wizard prompts you to change it.

What is the router's IP address?

Most current firmware uses [192.168.50.1](https://routeriphub.com/ip/192-168-50-1/). Some older listings show [192.168.1.1](https://routeriphub.com/ip/192-168-1-1/). You can also access the management portal via [http://router.asus.com](http://router.asus.com) or [http://www.asusrouter.com](http://www.asusrouter.com).

Does the RT-AX88U have a 2.5G port?

No. It has one Gigabit WAN port and eight Gigabit LAN ports. The RT-AX88U Pro adds 2.5G. Every individual wired port on the original RT-AX88U is rated at 10/100/1000 Mbps.

Does it support Wi-Fi 6E?

No. It is a dual-band Wi-Fi 6 router operating exclusively on the 2.4GHz and 5GHz radio bands. It does not possess a 6GHz transceiver. For 6GHz Wi-Fi 6E support, ASUS manufactures models such as the GT-AXE11000 or RT-AXE7800.

Is the RT-AX88U still supported?

ASUS lists it as end of life, so it gets no further firmware updates. While your existing hardware will continue routing traffic, security vulnerabilities discovered after the final official build (3.0.0.4.388_24386) will not receive vendor patches.

### Table of Contents

- [→ What is the RT-AX88U?](https://routeriphub.com/routers/asus-rt-ax88u/#what-is)
- [→ What You Need Before You Start](https://routeriphub.com/routers/asus-rt-ax88u/#what-you-need)
- [→ Install the Router](https://routeriphub.com/routers/asus-rt-ax88u/#install-the-router)
- [→ Log In & Run Setup Wizard](https://routeriphub.com/routers/asus-rt-ax88u/#login-and-setup)
- [→ Configure Wi-Fi Settings](https://routeriphub.com/routers/asus-rt-ax88u/#configure-wifi)
- [→ Update the Firmware](https://routeriphub.com/routers/asus-rt-ax88u/#update-firmware)
- [→ Factory Reset Procedure](https://routeriphub.com/routers/asus-rt-ax88u/#factory-reset)
- [→ Frequently Asked Questions](https://routeriphub.com/routers/asus-rt-ax88u/#faq)

### Hardware Specs

- Model:; RT-AX88U (AX6000)
- Wi-Fi Standard:; Wi-Fi 6 (802.11ax)
- Max Speed:; AX6000 (4804 + 1148M)
- Default Gateway:; [192.168.50.1](https://routeriphub.com/ip/192-168-50-1/)
- LAN Ports:; 8 x Gigabit (RJ-45)
- USB Ports:; 2 x USB 3.1 Gen 1
- CPU:; 1.8 GHz Quad-Core
- RAM:; 1 GB DDR3

### Related ASUS Resources

- [→ ASUS Default Router Passwords](https://routeriphub.com/brands/asus/)
- [→ 192.168.50.1 Gateway Guide](https://routeriphub.com/ip/192-168-50-1/)
- [→ 192.168.1.1 Gateway Guide](https://routeriphub.com/ip/192-168-1-1/)

### Editorial Verification

Verified and maintained by **Vikas Behl** and the RouterIPHub Technical Testing Lab. Tested on ASUS RT-AX88U (AX6000) hardware under controlled lab conditions.
