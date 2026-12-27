# How to Check Modem Signal Levels at 192.168.100.1

Canonical HTML: https://routeriphub.com/howto/check-modem-signal-levels/

Wi-Fi & Mesh 6 min read • [All Setup Guides](https://routeriphub.com/howto/)


[Image: Cable modem on a utility shelf beside a phone displaying its connection status]

Open [192.168.100.1](https://routeriphub.com/ip/192-168-100-1/) from your home network if your cable modem uses that address. Look for **Connection** or **Cable Connection**. Save the downstream power, signal-to-noise ratio and upstream power before you restart anything. Compare each reading with the limits for your exact modem.

## Find the signal table

[Image: The coaxial cable and Ethernet connection identify the standalone cable modem]

1. Check the model on the box connected to the coaxial cable. Start on the main home network if your modem supports access through a router.
2. Type the address from the modem’s manual into the browser. On a NETGEAR CM1000 or ARRIS SB8200, start with `http://192.168.100.1`.
3. Verify the model before entering credentials. If you see an unexpected page or certificate warning, confirm the connection method with the manufacturer first.
4. On the CM1000, select [Cable Connection](https://kb.netgear.com/30007/) from the BASIC home screen. On the SB8200, look for **Connection**. ARRIS documents that the login screen is unavailable on firmware older than 1.01.009.47; the Connection page opens instead.

A table with channel IDs and frequencies is the screen you want. If you see only Wi-Fi names or a list of phones, you may have opened the [router settings](https://routeriphub.com/howto/access-my-router-settings-page/) instead.

ARRIS recommends a direct Ethernet connection to the SB8200 when checking signal levels. If the modem is behind a separate router and the page won’t open, follow the [cable modem access steps](https://routeriphub.com/howto/access-cable-modem-behind-router/) before disturbing the household’s connection.

## What the readings tell you

| Field | Unit | What to record |
| --- | --- | --- |
| Downstream power | dBmV | The level arriving at the modem for each channel, including any minus sign |
| SNR, or signal-to-noise ratio | dB | The signal quality on that same channel |
| Upstream power | dBmV | The level the modem transmits toward the provider |
| Lock status | Locked or unlocked | Which channels are in use and which change during an outage |

Keep the modulation and frequency columns in your screenshot. An SNR reading on its own may be impossible to judge. If the modem lists DOCSIS 3.1 OFDM or OFDMA separately, retain those rows but don’t apply the conventional QAM limits below to them.

## How to read an ARRIS SB8200 example

[Image: Two example downstream channel readings with equal SNR and different power]

The [ARRIS SB8200 signal chart](https://arris.my.salesforce-sites.com/consumers/articles/knowledge/SB8200-Cable-Signal-Levels) lists downstream power from **−15 to +15 dBmV**. For a 256-QAM downstream channel, check the power and SNR together: the listed minimum SNR is 30 dB above −6 dBmV and 33 dB below −6 dBmV, within that power range. At exactly −6 dBmV the manufacturer’s ranges overlap; ask the provider about a borderline reading. For 64-QAM the chart gives a minimum SNR of 23.5 dB.

These figures are for the SB8200’s conventional QAM channels; the support chart does not specify separate hardware revisions. Verify the guidance for your own model and channel type. The values in the next table are worked examples, not measurements from a device.

| Example 256-QAM channel | ARRIS minimum SNR | How it compares |
| --- | --- | --- |
| Power +2 dBmV, SNR 31 dB | 30 dB | Within the listed range |
| Power −10 dBmV, SNR 31 dB | 33 dB | Below the listed minimum |

Both rows show 31 dB. If you only copied the SNR column, you’d miss why the second channel deserves attention. Read each channel across before looking for a pattern down the page.

### What about upstream power?

Count the active SC-QAM upstream channels first. ARRIS gives these ranges for the SB8200 in the same chart.

| Active SC-QAM upstream channels | Listed transmit power per channel |
| --- | --- |
| One | 45–61 dBmV |
| Two | 45–54 dBmV |
| Three or more | 45–51 dBmV |

For example, 53 dBmV falls within the two-channel range and exceeds the range for three or more. Ask your provider how to interpret a mixed SC-QAM and OFDMA connection. The table alone can’t tell you which channels your service should have.

## Capture the next dropout

Save one screenshot while the connection works. Refresh the modem page at least twice to see whether the readings vary. If service drops, note the time and capture the same rows again. Match the frequency as well as the channel ID in case the modem has reconnected on different channels.

If the page shows error counters, record how much they increase over the same length of time. A total collected over weeks is hard to compare with one collected just after a restart.

Check whether a wired device lost service too. If the whole house went offline, [check router uptime](https://routeriphub.com/howto/router-keeps-restarting/) and save any modem log entries near the outage. Hide serial numbers, MAC addresses and public IPs before sharing screenshots publicly.

If several readings are outside your model’s documented limits or channels disappear repeatedly, send the affected rows and outage timestamps to your cable provider. A screenshot cannot establish where the line fault is. Avoid a factory reset just to read the signal table; it may interrupt service and clear settings or useful diagnostic history.

## Frequently asked questions

### Is modem signal the same as Wi-Fi strength?

Your modem measures the cable connection from the provider. Wi-Fi bars show the wireless connection between your device and a nearby access point. If the kitchen TV buffers while a wired computer streams normally, test Wi-Fi near the TV before changing coaxial connections.

### Do good readings rule out a cable fault?

A reading taken after service recovers can miss a brief fault. Give your provider the outage time and ask whether its records show a loss of signal or a modem reconnection. If only one distant room has trouble, compare Wi-Fi near the router before assuming the cable line is at fault.

### Should I reset the modem when the readings are outside the range?

Record the signal table first. Check the model’s support instructions and look for a service outage. A restart may restore the connection, but a factory reset is a different step and may interrupt service or erase settings. Contact the cable provider if the readings remain outside the documented range.

*RouterIPHub independent reference. Based on ARRIS SB8200 and NETGEAR cable-modem support documentation checked December 27, 2026. The worked examples are hypothetical; no hands-on test or measured results are claimed.*

*Photos are generated visual guides for the documented steps.*

VB

Site Owner [Vikas Behl](https://routeriphub.com/authors/vikas-behl/) 12+ Yrs Exp

Senior Technical Support & Network Engineer

Sources ARRIS and NETGEAR support documentation

Updated Dec 27, 2026

### Default Gateway Directories & Subnets

Access login sheets and diagnostic consoles for major RFC 1918 private gateway subnets:

[192.168.1.1 Gateway Hub →](https://routeriphub.com/ip/192-168-1-1/)[192.168.0.1 Gateway Hub →](https://routeriphub.com/ip/192-168-0-1/)[10.0.0.1 Gateway Hub →](https://routeriphub.com/ip/10-0-0-1/)[192.168.1.254 Gateway Hub →](https://routeriphub.com/ip/192-168-1-254/)[All Gateway IPs Directory →](https://routeriphub.com/ip/)

### Router Manufacturer Portals

Browse factory default credentials, setup guides, and model databases by brand:

[Netgear Routers →](https://routeriphub.com/brands/netgear/)[TP-Link Routers →](https://routeriphub.com/brands/tp-link/)[ASUS Routers →](https://routeriphub.com/brands/asus/)[Linksys Routers →](https://routeriphub.com/brands/linksys/)[Cisco Routers →](https://routeriphub.com/brands/cisco/)[D-Link Routers →](https://routeriphub.com/brands/d-link/)[All Brand Hubs →](https://routeriphub.com/brands/)

### Free Networking Diagnostics & Tools

[Auto-Detect Gateway →](https://routeriphub.com/tools/detect-gateway/)[Subnet Calculator →](https://routeriphub.com/tools/subnet-calculator/)[Wi-Fi QR Code Generator →](https://routeriphub.com/tools/wifi-qr-code/)[Find Router IP →](https://routeriphub.com/find-router-ip/)

### Table of Contents

- [Find the signal table](https://routeriphub.com/howto/check-modem-signal-levels/#find-the-signal-table)
- [What the readings tell you](https://routeriphub.com/howto/check-modem-signal-levels/#what-the-readings-tell-you)
- [How to read an ARRIS SB8200 example](https://routeriphub.com/howto/check-modem-signal-levels/#how-to-read-an-arris-sb8200-example)
- [Capture the next dropout](https://routeriphub.com/howto/check-modem-signal-levels/#capture-the-next-dropout)
- [Frequently asked questions](https://routeriphub.com/howto/check-modem-signal-levels/#frequently-asked-questions)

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

- [Roku Won’t Connect to Hotel Wi-Fi? How to Sign In →](https://routeriphub.com/howto/roku-wont-connect-hotel-wifi/)
- [Travel eSIM Connected but No Internet? Check Data Settings →](https://routeriphub.com/howto/travel-esim-connected-no-internet/)
- [Android Hotspot Connected but No Internet? Check Mobile Data →](https://routeriphub.com/howto/android-hotspot-connected-no-internet/)
