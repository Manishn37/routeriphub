# How to Find Your Router IP Address on Any Device

Canonical HTML: https://routeriphub.com/find-router-ip/

[Home](https://routeriphub.com/) › Diagnostics › **Find Router IP**


Quick Command Summary

To find your router IP: on **Windows**, run `ipconfig` in CMD and check *Default Gateway*. On **macOS**, run `route -n get default | grep gateway` in Terminal. On **iOS**, tap Settings &gt; Wi-Fi &gt; (i) icon &gt; *Router*. On **Android**, view Network Details &gt; *Gateway*.

## 1. Find Router IP on Windows 11 & Windows 10

Windows refers to your router's IP as the **Default Gateway**.

### Method A: Via Command Prompt (Fastest)

1. Press Win + R, type `cmd`, and press Enter.
2. Type the following command and hit Enter:
   ```
   ipconfig
   ```
3. Scroll to your active connection (e.g. *Wireless LAN adapter Wi-Fi* or *Ethernet adapter*).
4. Look for the line that reads **Default Gateway** (e.g., `192.168.1.1` or `192.168.0.1`).

### Method B: Via PowerShell 1-Liner

```
Get-NetRoute -DestinationPrefix '0.0.0.0/0' | Select-Object -ExpandProperty NextHop
```

## 2. Find Router IP on macOS (Sonoma, Sequoia, Ventura)

### Method A: Via Terminal

1. Open Terminal by pressing Cmd + Space, typing `Terminal`, and hitting Enter.
2. Execute this command:
   ```
   route -n get default | grep gateway
   ```
3. Your terminal will output: `gateway: 192.168.1.1` (or your local subnet gateway).

### Method B: Via System Settings

1. Click the **Apple Logo** in the top-left corner &gt; **System Settings**.
2. Select **Wi-Fi** in the sidebar.
3. Click the **Details...** button next to your connected network.
4. Select the **TCP/IP** tab. Read the IP next to **Router**.

## 3. Find Router IP on iPhone and iPad (iOS)

1. Open the **Settings** app on your iPhone or iPad.
2. Tap **Wi-Fi**.
3. Ensure you are connected to the network, then tap the blue **(i)** info icon to the right of the network name.
4. Scroll down to the **IPv4 Address** section.
5. The address shown next to **Router** is your gateway IP. It identifies your main router, not necessarily a secondary device. If the address changes, [compare the gateway, client and public IP](https://routeriphub.com/howto/router-ip-address-keeps-changing/) before changing settings. See [how to find the NETGEAR extender’s current IP](https://routeriphub.com/ip/192-168-1-250/). See [how to open the router page on your phone](https://routeriphub.com/howto/open-192-168-1-1-on-phone/).

## 4. Find Router IP on Android

1. Open **Settings** &gt; **Network & Internet** (or **Connections**).
2. Tap **Wi-Fi** or **Internet**.
3. Tap the **gear icon** next to your active network name.
4. Scroll down or expand **Advanced**. Locate the **Gateway** entry.
5. *Tip:* If the gateway field is not displayed, tap the pencil edit icon, switch IP Settings from **DHCP** to **Static**, and note the pre-filled Gateway address.

## 5. Find Router IP on Linux

Open a terminal window and run either of the following commands:

```
ip route show default | awk '{print $3}'
```

VB

Written & Tested by [Vikas Behl](https://routeriphub.com/authors/vikas-behl/) 12+ Yrs Exp

Senior Technical Support & Network Engineer

Reviewed by [RouterIPHub Technical Lab](https://routeriphub.com/about/) ✓ Hardware Verified

Last Updated November 2026

### Related Diagnostic Guides & Resources

Looking for additional configuration support? Explore our verified [Router Models Directory (252 Models)](https://routeriphub.com/routers/), [192.168.1.1 Gateway Setup](https://routeriphub.com/ip/192-168-1-1/), [192.168.0.1 Gateway Setup](https://routeriphub.com/ip/192-168-0-1/), [10.0.0.1 Admin Login](https://routeriphub.com/ip/10-0-0-1/).
