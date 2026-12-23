# Tapo Camera Works on Wi-Fi but Not on Mobile Data

Canonical HTML: https://routeriphub.com/howto/tapo-camera-wifi-not-mobile-data/

Wi-Fi & Mesh 6 min read • [All Setup Guides](https://routeriphub.com/howto/)


[Image: Phone displaying Tapo camera controls beside a powered indoor Wi-Fi camera and router.]

Keep the camera connected to your router. Switch only the phone you use to view it.

If your Tapo camera works on home Wi-Fi but won’t load on mobile data, turn off Wi-Fi on **your phone only**. Leave the camera connected at home. Open a website, then start a fresh Live View in Tapo. If the website loads, check whether Tapo itself can use cellular data.

You can run this test while standing beside the camera. That makes it easy to tell a live picture from the last image the app saved.

## Test the same camera on two connections

Use the same phone, Tapo account and camera throughout. Keep the video quality unchanged for this first comparison.

1. Connect the phone to the camera’s home Wi-Fi. Turn off mobile data briefly so it can’t take over if Wi-Fi drops.
2. Open the camera in Tapo. Move a hand through its field of view and check that you see the movement on your phone.
3. Close Live View. Turn mobile data back on and turn off Wi-Fi in the phone’s settings. Check that the phone shows a cellular connection and can load a new webpage.
4. Open the same camera again. Repeat the movement test. If video fails, note the exact message or whether you see a spinning circle.

| What happened | What to check next |
| --- | --- |
| The website and Tapo both fail on mobile data | Start with the phone’s cellular service. Changing camera settings won’t restore the phone’s internet access. |
| The website works, but Tapo only streams on home Wi-Fi | Check Tapo’s mobile data permission, then try a third connection. |
| Neither Wi-Fi nor mobile data shows live video | Check camera power, the home network and whether you selected the right camera in the app. |
| The stream opens on both, then pauses on mobile data | Look for a **Continue** prompt. A pause after playback starts has a different cause from a stream that never opens. |

## Check whether your phone lets Tapo use mobile data

A phone can open websites and receive messages while one app is restricted to Wi-Fi. Check the setting for **Tapo** specifically.

[Image: Phone showing the cellular data setting for the Tapo app beside a Wi-Fi camera.]

Find the Tapo app in your phone’s cellular settings and allow mobile data.

| Phone | Where to look |
| --- | --- |
| iPhone | Open **Settings → Cellular** or **Mobile Data**. Scroll to the apps, tap **Show All** if needed and turn on Tapo. |
| Samsung Galaxy | Open **Settings → Connections → Data usage → Allowed networks for apps**. Choose **Tapo → Mobile data or Wi-Fi** if the option is available. |
| Other Android phones | Open Tapo’s app info and look for mobile data or network access settings. Menu names vary. If you only see a background data switch, leave it alone for this test with Tapo open. |

[Apple](https://support.apple.com/en-us/109323) and [Samsung](https://www.samsung.com/us/support/answer/ANS10002914/) show how to check these controls. After a change, leave Wi-Fi off, close the camera view and reopen it. If the live picture now moves, you can stop here.

## Try Wi-Fi away from home

Connect the same phone to a trusted Wi-Fi network away from the camera, such as a friend’s home network. You can also use a second phone’s hotspot. **Only the viewing phone changes networks.** The camera stays on its usual connection.

[Image: Two smartphones with a mobile hotspot enabled on one and a security camera view on the other.]

Connect the viewing phone to a second phone’s hotspot; leave the camera on its usual home network.

This extra check matters because a Tapo camera can show live video over the local network even if the home internet connection is down. A successful view from a different network confirms that the camera can send video outside your home at that moment.

| Result on the other Wi-Fi network | Next step |
| --- | --- |
| Live View works there but fails on your phone’s mobile data | Recheck the app’s data settings and try cellular service in another location. If another carrier works, record that detail for support. |
| Live View fails on both remote connections | Check the camera’s access to the internet at home and whether other Tapo cameras also fail remotely. |
| Video loads slowly or freezes on both | Lower the video quality once. If that helps, compare the camera’s Wi-Fi signal and your home upload activity. |

## When the camera works only inside your home

First check a website from a phone on the camera’s home Wi-Fi with mobile data off. If that fails too, follow the [Wi-Fi connected but no internet checks](https://routeriphub.com/howto/wifi-connected-no-internet-android-iphone/) before touching the camera.

If home Live View works but remote views fail, test one viewing phone at a time. If you use other viewers or an NVR, stop those streams briefly and retry. If the home connection works, open your [router’s settings](https://routeriphub.com/howto/access-my-router-settings-page/) and find the camera in its device list. Look for a paused device, a schedule or an access rule that blocks its internet connection. A phone on the same network may have different permissions.

Check the account and **Home** selected in Tapo if the camera disappears from the device list entirely. If the camera is there, update the Tapo app and check **Me → Firmware Update** when you’re at home. Keep the camera powered during an update.

If you use a personal VPN, compare one remote viewing attempt with it paused, then reconnect it. Restore the phone’s normal Wi-Fi and VPN settings after testing. Leave managed security settings alone. You don’t need to open inbound router ports or expose the camera directly to the internet for these checks.

### When a lower video quality works

Open the camera’s settings and look for **Network Connection** or **Device Info → Wi-Fi Network**. On supported models, tapping the Wi-Fi icon shows the signal reading, called RSSI.

[TP-Link rates readings below −70 dBm as poor](https://www.tp-link.com/us/support/faq/3261/). For example, −76 dBm is weaker than −58 dBm. The phone’s signal bars tell you little about the signal at a camera mounted outside a brick wall.

If the camera’s signal looks good but video breaks up during a cloud backup, pause the backup and retry at the original quality. Remote viewing uses your home connection’s upload capacity. The [upload lag test](https://routeriphub.com/howto/internet-lags-when-uploading/) can help you check that pattern.

## What to send TP-Link if Live View still fails

Record the camera model, firmware version, phone model, Tapo app version and the time of the failed attempt. Include the error message and the results for home Wi-Fi, mobile data and the other Wi-Fi network.

A useful example is “Live View works on my home Wi-Fi and a second home network. It spins on mobile data, although websites open.” This gives support a specific result to investigate without sharing camera footage, passwords or a home address.

## Frequently asked questions

### Do I need Tapo Care to watch my camera away from home?

No. TP-Link includes Live View [with and without Tapo Care](https://www.tp-link.com/in/support/faq/2945/). A cloud recording plan won’t fix a phone that blocks cellular access for Tapo. Check whether you can open a fresh live stream before troubleshooting saved clips.

### Why does Tapo ask me to continue watching?

TP-Link applies a [time limit to continuous remote viewing](https://www.tp-link.com/us/support/faq/2720/). If you see live video and later get a **Continue** prompt, tap it to resume. If the stream never opens or shows **Try Again** immediately, use the connection tests above.

### Should I reset the camera if it works on home Wi-Fi?

Leave it connected while you compare the phone’s networks. Resetting the camera can force you to set it up again and won’t change a cellular restriction on the phone. If both remote tests still fail, follow [TP-Link’s remote viewing checks](https://www.tp-link.com/us/support/faq/2746/) or contact support.

*Checked against TP-Link, Apple and Samsung documentation on December 23, 2026. The signal readings and support message are examples. No camera was tested.*

VB

Site Owner [Vikas Behl](https://routeriphub.com/authors/vikas-behl/) 12+ Yrs Exp

Senior Technical Support & Network Engineer

Sources TP-Link Tapo, Apple and Samsung support documentation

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

- [Test the same camera on two connections](https://routeriphub.com/howto/tapo-camera-wifi-not-mobile-data/#test-the-same-camera-on-two-connections)
- [Check whether your phone lets Tapo use mobile data](https://routeriphub.com/howto/tapo-camera-wifi-not-mobile-data/#check-whether-your-phone-lets-tapo-use-mobile-data)
- [Try Wi-Fi away from home](https://routeriphub.com/howto/tapo-camera-wifi-not-mobile-data/#try-wi-fi-away-from-home)
- [When the camera works only inside your home](https://routeriphub.com/howto/tapo-camera-wifi-not-mobile-data/#when-the-camera-works-only-inside-your-home)
- [What to send TP-Link if Live View still fails](https://routeriphub.com/howto/tapo-camera-wifi-not-mobile-data/#what-to-send-tp-link-if-live-view-still-fails)
- [Frequently asked questions](https://routeriphub.com/howto/tapo-camera-wifi-not-mobile-data/#frequently-asked-questions)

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

- [Android Auto Works With USB but Not Wirelessly →](https://routeriphub.com/howto/android-auto-works-usb-not-wireless/)
- [HP Printer Offline After a Router Change? Check This First →](https://routeriphub.com/howto/hp-printer-offline-after-router-change/)
- [IPTV Keeps Buffering? Check Your Router First →](https://routeriphub.com/howto/iptv-keeps-buffering/)
