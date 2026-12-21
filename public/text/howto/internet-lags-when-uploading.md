# Why Does My Internet Lag When I Upload?

Canonical HTML: https://routeriphub.com/howto/internet-lags-when-uploading/

Wi-Fi & Mesh 5 min read • [All Setup Guides](https://routeriphub.com/howto/)


[Image: Blue Ethernet cable connecting a laptop to a home router.]

If your internet lags when you upload files, run a bufferbloat test and compare idle ping with ping during an upload. Bufferbloat is extra delay caused by packets piling up in a queue. If ping spikes on Ethernet and drops when the upload stops, try limiting the app’s upload rate first.

## How to Run a Bufferbloat Test and Read the Results

1. **Pause other big transfers.** Stop backups, game updates and file transfers where you can. Let anyone using the connection know: the test can briefly interrupt calls or games. If you’re on a metered plan, remember that it transfers data both ways.
2. **Connect to the main router.** Plug a laptop into a LAN port on the main router rather than into a mesh satellite or extender. Turn off Wi-Fi on the laptop briefly so it uses the cable. If your wired speed unexpectedly tops out near 95 Mbps on a faster plan, [check the Ethernet link speed](https://routeriphub.com/howto/ethernet-stuck-at-100-mbps/) before using that run to set a router speed limit. If you only have Wi-Fi, start close to the main router and note that the result is wireless.
3. **Record all three latency numbers.** Run the [Waveform bufferbloat test](https://www.waveform.com/tools/bufferbloat). Keep its tab in front and close any heavy tabs. Note unloaded latency, the extra delay during download and upload, and the measured download and upload rates. Keep the numbers even if the tool gives you a letter grade. A plus sign means added delay, not the total.
4. **See if the pattern repeats.** Run the same test again. Then compare with your normal setup, changing one thing at a time. One spike can be noise; look for a jump that repeatedly lines up with a busy connection.

## Read the upload and download results separately

Say your idle latency is 23 ms and the tool shows **+117 ms during upload**. That’s about 140 ms while uploading. If download adds only 5 ms, the extra delay is mostly on upload. These are sample numbers to show how to read the report, not a pass/fail threshold.

| What you see | What to test next |
| --- | --- |
| Idle is steady; upload adds delay over Ethernet | Pause the backup that triggers the problem, or cap its upload rate. Retest before buying gear. |
| Download adds delay, but upload doesn’t | Check big downloads and game updates first. If you try router traffic shaping, tune the download side. |
| Only Wi-Fi shows the spike | Repeat near the main router. If it improves there, check the signal, interference or the mesh connection before changing internet settings. |
| Idle latency stays high or unstable over Ethernet with transfers paused | Try another nearby test endpoint. If it persists across endpoints and devices, record the time and ask your ISP to investigate. |

A large increase under load is consistent with packets waiting in a queue somewhere along the path. The test can’t tell you whether that queue is in your router, the modem or the provider’s equipment. A good download speed doesn’t rule it out. Megabits per second measure how much data moves; milliseconds measure how long a response takes.

## One upload gives you a cheaper experiment

If a backup or sync app reliably triggers the lag, start there. Pause the transfer and see whether the call or game recovers. Resume with an upload cap if the app supports it, or schedule the job outside calls.

Check the units. A backup app may ask for megabytes per second (MB/s), while the test reports megabits per second (Mbps). On a connection that repeatedly measures around **16 Mbps upload**, an app limit of **1 MB/s** caps that app at about **8 Mbps**. That’s a conservative example, not a setting every household should use.

The backup will finish later, but other devices have more room. A better result with the backup paused is expected. To see whether the cap helped, repeat the original call or game while the capped upload is still running.

## Try Smart Queue Management if several devices cause it

On a router you manage, look for Smart Queue Management (SQM) or a documented bandwidth-shaping feature. If you don’t know how to sign in, [find your router settings page](https://routeriphub.com/howto/access-my-router-settings-page/) before looking for the control. Some products put it under QoS, but a device-priority toggle alone doesn’t tell you whether it can control queues. CAKE and FQ-CoDel are names you may see on firmware that supports SQM.

Write down your old settings. If your router asks for upload and download rates, use speeds your connection can sustain, not the numbers on the plan. Following the router’s instructions, start the affected direction a little below the repeatable measured rate. This lets the router manage a queue at a rate slightly below the link’s capacity. For a connection whose speed varies, measure when the problem usually happens rather than tuning against the fastest result. The [Bufferbloat Project’s SQM guide](https://www.bufferbloat.net/projects/bloat/wiki/What_can_I_do_about_Bufferbloat/) explains the setup trade-off.

Run the same wired test again. Look for less added delay without losing more throughput than you can live with. If speed drops sharply and latency barely changes, restore the old settings. Check whether your model can shape traffic at your link speed, and whether any other devices connect straight to the ISP gateway and bypass the router doing the shaping. If your ISP locks those settings, stick with app limits first. There’s no need to factory reset the gateway or change its operating mode to run this test.

## What if the test looks fine, but the call still freezes?

Run it at the time the problem usually happens and on the device that drops the call. If the wired result stays stable but your laptop struggles upstairs, [compare Wi-Fi in two locations](https://routeriphub.com/howto/wifi-slow-in-one-room/). If only one call or game service misbehaves, try another service on the same connection before changing the whole network.

If you contact your ISP, give them the idle and loaded latency, upload and download rates, time of day, and whether the test ran over Ethernet. “Every upload adds delay on two wired devices” gives them a clearer starting point than “my internet is slow.”

### Can changing DNS fix bufferbloat?

It won’t shorten the packet queue that builds during an upload. A different DNS service may change how quickly a site name is looked up, but it won’t fix a repeatable jump between idle latency and latency under load.

### Do I need a faster internet plan?

Try capping the upload or shaping the connection first. A plan with more upload capacity may help if the household regularly needs more bandwidth at the same time, but traffic can still queue whenever a connection is full.

VB

Site Owner [Vikas Behl](https://routeriphub.com/authors/vikas-behl/) 12+ Yrs Exp

Senior Technical Support & Network Engineer

Sources Waveform and the Bufferbloat Project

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

- [How to Run a Bufferbloat Test and&hellip;](https://routeriphub.com/howto/internet-lags-when-uploading/#how-to-run-a-bufferbloat-test-and-read-the-results)
- [Read the upload and download resul&hellip;](https://routeriphub.com/howto/internet-lags-when-uploading/#read-the-upload-and-download-results-separately)
- [One upload gives you a cheaper exp&hellip;](https://routeriphub.com/howto/internet-lags-when-uploading/#one-upload-gives-you-a-cheaper-experiment)
- [Try Smart Queue Management if seve&hellip;](https://routeriphub.com/howto/internet-lags-when-uploading/#try-smart-queue-management-if-several-devices-cause-it)
- [What if the test looks fine, but t&hellip;](https://routeriphub.com/howto/internet-lags-when-uploading/#what-if-the-test-looks-fine-but-the-call-still-freezes)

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

- [Deco Ethernet Backhaul →](https://routeriphub.com/howto/tp-link-deco-ethernet-backhaul/)
- [Wi-Fi Slow in One Room →](https://routeriphub.com/howto/wifi-slow-in-one-room/)
- [Ethernet Link Speed →](https://routeriphub.com/howto/ethernet-stuck-at-100-mbps/)
