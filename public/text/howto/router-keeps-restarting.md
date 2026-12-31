# Why Does My Router Keep Restarting? Check Uptime First

Canonical HTML: https://routeriphub.com/howto/router-keeps-restarting/

Wi-Fi & Mesh 6 min read • [All Setup Guides](https://routeriphub.com/howto/)


[Image: A home Wi-Fi router beside a laptop displaying five minutes of system uptime.]

A short system uptime tells you when the router started, not why it restarted.

The next time the internet comes back, check your router’s system uptime before unplugging anything. A timer that reset around the outage suggests the router restarted. If it kept counting, the router may have stayed on while Wi-Fi, the modem, or the internet connection dropped. The distinction tells you what to check next.

## Catch the next dropout

Note the time on your phone when the connection drops. Check a second device if you can. Has it lost Wi-Fi, or is it still connected but unable to load a website? A wired computer is an especially useful comparison if one is already connected. Don’t reboot the router just to get a reading. Your own restart will reset the timer. For TP-Link mesh systems, [check whether a Deco is actually restarting](https://routeriphub.com/howto/tp-link-deco-keeps-restarting/).

When the network comes back, open the router’s settings from your home network. If you don’t know the address, [find your router’s settings page](https://routeriphub.com/howto/access-my-router-settings-page/). Look for System Uptime, Uptime, or a similar label under Status, Administration, or the system log. Use the main router for a whole-home outage. If only one mesh node dropped, check that node separately if your system shows its status.

## Which uptime should you read?

Two timers can sit on the same screen. System uptime counts from the router’s last start. The WAN timer tracks the internet connection or the link to the modem, depending on the model. It can start over while the router keeps running.

| Router | Where to look |
| --- | --- |
| **ASUS with ASUSWRT** | Open **System Log → General Log** and read **Uptime**. If [192.168.50.1](https://routeriphub.com/ip/192-168-50-1/) is your router’s current address, use it to reach the web interface. |
| **NETGEAR RAX50 and RAX50v2** | Open **Advanced → Internet Port → Show Statistics**. Read **System Up Time** above the table. The **Up Time** column belongs to individual ports. |

Menu names vary by model. On these Nighthawk models, the WAN port timer starts again when the port regains its link. The [NETGEAR manual](https://www.downloads.netgear.com/files/GDC/RAX50/RAX50_UM_EN.pdf#page=99) shows both timers. On ASUS, **System Time** is the clock, which can be wrong before it syncs; use **Uptime** and the time you noted on your phone.

## Did the restart line up with the outage?

Suppose your connection dropped at 8:14 p.m. and came back at 8:17 p.m. You open the settings at 8:20 p.m. and see five minutes of system uptime. Count back from the time you checked the settings. Five minutes before 8:20 is 8:15 p.m., right in the middle of the outage.

Now suppose the same screen shows five days of system uptime and five minutes on the WAN port. The router stayed up through the outage. The WAN link came back around 8:15 p.m. That helps narrow the checks, but it doesn’t tell you why the link dropped.

## What kept working when the internet dropped?

| What you noticed | What to check next |
| --- | --- |
| **System uptime started over during the outage** | Check for a reboot schedule or firmware update. If neither fits, check power and ventilation. |
| **Only the WAN timer started over** | Check that the modem cable is seated at both ends. Look for a disconnect at the same time in either device’s log. |
| **Ethernet kept working while Wi-Fi disappeared** | Check the Wi-Fi schedule. If it only happens in part of the house, [compare Wi-Fi in two locations](https://routeriphub.com/howto/wifi-slow-in-one-room/). |
| **One phone dropped while another device beside it stayed online** | Try reconnecting that phone. If it happens again, check whether the same phone drops on a different network. |
| **Only one mesh node went offline** | Check that unit’s power and connection to the main router. On a Deco system, [check which Deco unit has a red light](https://routeriphub.com/howto/tp-link-deco-red-light/). |

[Image: Ethernet cable plugged into a router’s WAN port beside the LAN ports]

If the WAN port timer restarted, check the cable between the router’s WAN port and the modem or fiber box.

Both timers can keep counting through an internet outage. If wired and wireless devices lose internet together, try opening the router’s local page during the outage. See [how to reach router settings without internet service](https://routeriphub.com/howto/access-router-settings-without-internet/). Record the internet status shown there and the lights on the modem or fiber box. For a standalone cable modem, see [how to reach its status page behind a router](https://routeriphub.com/howto/access-cable-modem-behind-router/).

## Why does my router restart at the same time every night?

Check the router’s clock and time zone, then compare the day and time of the outage with its reboot schedule. A Wi-Fi schedule can switch off the wireless signal while the router stays up. Ethernet can keep working through that kind of interruption.

| Example model | Reboot schedule |
| --- | --- |
| **ASUS ZenWiFi XT9** | ASUS Router app → Settings → System settings → Schedule Reboot |
| **TP-Link Archer AX20 V1** | Web interface → Advanced → System → Reboot → Reboot Schedule |
| **TP-Link Deco M5 (supported firmware)** | Deco app → More → System → Reboot Schedule |

If a schedule matches, save a screenshot and turn off that schedule for one cycle. Check whether uptime runs past the usual interruption. If it does, you can leave the schedule off or move it to a quieter time.

For a single overnight restart, check the firmware history. The router may have restarted to finish installing an update. Leave automatic security updates enabled.

## What to try if the restarts are random

Save the uptime reading and any log entries around the outage. For clock and log checks, [save and read the system log](https://routeriphub.com/howto/check-router-system-logs/). Then change one thing at a time.

1. Check the power supply. Use the original adapter or a replacement approved for your model. Stop using a damaged adapter or cable. If both look intact, check the plug and try a different wall outlet. Note the time you moved it so you can account for that restart.
2. Give the router room to cool. Clear the vents and move it off the modem or out of a closed cabinet. If it usually restarts during an evening of streaming, see whether it gets through a similar evening in the new spot.
3. Check the firmware. If power is stable, [look for a firmware update](https://routeriphub.com/howto/check-router-security-updates/) for your exact model and hardware revision. If the router keeps cycling through its startup lights and won’t stay on, skip the update and contact support. Losing power during installation can damage the firmware.

If this started the day you changed a setting, undo that one change if it’s safe to do so.

## Before you press Reset

A factory reset erases your settings. If your internet provider manages the gateway, ask whether its records show a restart or a line drop at the time you recorded. For a router you manage yourself, save what you’ll need to set it up again before considering a reset.

Here’s a sample message you can adapt.

Internet dropped on Ethernet and Wi-Fi from 8:14 to 8:17 p.m. At 8:20 p.m., the router showed five minutes of system uptime. I didn’t unplug it. No reboot was scheduled.

Add the date, time zone, router model and firmware version. If system uptime kept counting, include that reading instead.

## Frequently asked questions

### Can I tell what happened if I already unplugged the router?

Once you’ve unplugged the router, the current timer can’t tell you whether it also restarted earlier. Check for earlier events in any saved logs or your provider’s outage history. If there’s no record, capture the timer before unplugging anything the next time it happens.

### What if I can’t find system uptime?

Look for a startup entry in the system log. If you can’t find one, note whether the router’s lights repeat their normal startup sequence and whether a wired device drops at the same time. Those details give the support team a way to check your report against its logs.

### Does a short uptime mean I need a new router?

No. A short uptime tells you the router started recently. It can’t distinguish a brief power cut from a software crash. If it repeatedly restarts with a reliable power supply, clear vents and no matching schedule, send the outage notes to the manufacturer or your provider and ask about repair or replacement.

*Menu paths are based on ASUS, NETGEAR, and TP-Link documentation. The outage times are a worked example, not test results.*

VB

Site Owner [Vikas Behl](https://routeriphub.com/authors/vikas-behl/) 12+ Yrs Exp

Senior Technical Support & Network Engineer

Sources ASUS Support, the NETGEAR RAX50/RAX50v2 manual, and TP-Link model documentation

Updated Dec 22, 2026

### Default Gateway Directories & Subnets

Access login sheets and diagnostic consoles for major RFC 1918 private gateway subnets:

[192.168.1.1 Gateway Hub →](https://routeriphub.com/ip/192-168-1-1/)[192.168.0.1 Gateway Hub →](https://routeriphub.com/ip/192-168-0-1/)[10.0.0.1 Gateway Hub →](https://routeriphub.com/ip/10-0-0-1/)[192.168.1.254 Gateway Hub →](https://routeriphub.com/ip/192-168-1-254/)[All Gateway IPs Directory →](https://routeriphub.com/ip/)

### Router Manufacturer Portals

Browse factory default credentials, setup guides, and model databases by brand:

[Netgear Routers →](https://routeriphub.com/brands/netgear/)[TP-Link Routers →](https://routeriphub.com/brands/tp-link/)[ASUS Routers →](https://routeriphub.com/brands/asus/)[Linksys Routers →](https://routeriphub.com/brands/linksys/)[Cisco Routers →](https://routeriphub.com/brands/cisco/)[D-Link Routers →](https://routeriphub.com/brands/d-link/)[All Brand Hubs →](https://routeriphub.com/brands/)

### Free Networking Diagnostics & Tools

[Auto-Detect Gateway →](https://routeriphub.com/tools/detect-gateway/)[Subnet Calculator →](https://routeriphub.com/tools/subnet-calculator/)[Wi-Fi QR Code Generator →](https://routeriphub.com/tools/wifi-qr-code/)[Find Router IP →](https://routeriphub.com/find-router-ip/)

### Table of Contents

- [Catch the next dropout](https://routeriphub.com/howto/router-keeps-restarting/#catch-the-next-dropout)
- [Which uptime should you read?](https://routeriphub.com/howto/router-keeps-restarting/#which-uptime-should-you-read)
- [Did the restart line up with the outage?](https://routeriphub.com/howto/router-keeps-restarting/#did-the-restart-line-up-with-the-outage)
- [What kept working when the internet dropped?](https://routeriphub.com/howto/router-keeps-restarting/#what-kept-working-when-the-internet-dropped)
- [Why does my router restart at the same time every night?](https://routeriphub.com/howto/router-keeps-restarting/#why-does-my-router-restart-at-the-same-time-every-night)
- [What to try if the restarts are random](https://routeriphub.com/howto/router-keeps-restarting/#what-to-try-if-the-restarts-are-random)
- [Before you press Reset](https://routeriphub.com/howto/router-keeps-restarting/#before-you-press-reset)
- [Frequently asked questions](https://routeriphub.com/howto/router-keeps-restarting/#frequently-asked-questions)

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

- [ASUS Router App Not Working →](https://routeriphub.com/howto/asus-router-app-not-working/)
- [ASUS Router Speedtest →](https://routeriphub.com/howto/asus-router-speedtest-not-working/)
- [Windows 11 Wi-Fi After Sleep →](https://routeriphub.com/howto/windows-11-wifi-disconnects-after-sleep/)
