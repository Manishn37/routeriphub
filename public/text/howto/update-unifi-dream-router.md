# How to Update Your UniFi Dream Router Safely

Canonical HTML: https://routeriphub.com/howto/update-unifi-dream-router/

By RouterIPHub · Site owner Vikas Behl · Sources checked January 1, 2027

## Quick answer

Open **UniFi Site Manager → Update Manager**, select your Dream Router and look for the **UniFi OS** update. Before you start, save a current system backup and choose a time when everyone can briefly lose internet access. After the router restarts, sign in again and check the installed OS version.

[Image: White UniFi Dream Router and laptop displaying Update Manager]

Choose the official UniFi OS update for your console.

If you’re updating because of [Ubiquiti’s December 2026 security bulletin](https://routeriphub.com/howto/unifi-router-security-update-075/), the Dream Router needs **6.1.13 or later**. If UniFi offers a newer official version for your model, you can use it.

## 1. Make sure you can get back in locally

A remote session can drop when the router restarts. Take a minute to test local access while everything still works, especially if this is the only router at home.

1. Connect a laptop to a LAN port on the Dream Router, or join the main Wi-Fi network. Guest Wi-Fi may block access to router settings.
2. Type `unifi/` in the browser’s address bar. You can also enter the Dream Router’s actual local IP address.
3. Confirm that the site name and console model belong to your network. Sign in with the account you use to manage this console.

If your computer lists [192.168.1.1](https://routeriphub.com/ip/192-168-1-1/) as its gateway, that’s a useful starting point. If the page shows your internet provider’s modem, stop there. Check which Wi-Fi network you joined and look up the [UniFi Dream Router’s local address](https://routeriphub.com/routers/ubiquiti-unifi-dream-router/) before entering credentials.

If the browser shows an unfamiliar certificate warning, [check the address and warning details](https://routeriphub.com/howto/router-login-connection-not-private/) before continuing.

## 2. Save a backup you can reach during an outage


[Image: Laptop displaying a system configuration backup and download button]

Download a current backup before starting the update.

In **Settings → Control Plane → Backups**, look for the most recent system backup. Check its date against the last time you changed your Wi-Fi name, internet settings or network configuration. If yesterday’s backup predates a change you made this morning, take a fresh one.

A **System Config Backup** covers console, application and device settings. A Network-only backup has a narrower scope. Depending on your interface, you may find the manual system backup controls under **Control Plane → Console**.

Download an offline copy from Backups and keep it in a secure folder on your computer. Confirm the file is there. If you can’t manage cloud backups, ask the Cloud Gateway owner to check them. Ubiquiti ties those backups to the owner’s account.

## 3. Choose the Dream Router’s OS update

Open [UniFi Site Manager](https://unifi.ui.com/) in a browser or use the UniFi mobile app. In **Update Manager**, find the correct site and select the Dream Router console. Check the installed and offered versions side by side.

The update list can be confusing when several items are ready at once.

| Entry you see | What it updates |
|---|---|
| Dream Router / UniFi OS | The system software on the router. Choose this for an OS security fix. |
| UniFi Network | The application you use to manage network settings. |
| An individual switch or access point | Firmware on that particular device. |

To check your release channel or automatic update schedule, open **Settings → Control Plane → Updates** and select the console. For a home network, use the **Official** channel. If you manage the site locally, you can also check these settings without enabling remote management.

## 4. Start the update and leave the router powered on

Finish active calls and pause transfers that would be difficult to resume. If you’re updating a remote office, arrange for someone on site to be available in case the internet connection doesn’t return.

Start the console update and follow the confirmation prompts. The management page may disconnect and Wi-Fi may disappear as the router restarts. Even a laptop connected by Ethernet can lose its session during that restart.

**Leave the power connected.** If the browser stops responding, check the console’s display or status before doing anything else. Avoid starting a second update while the first is running.

## 5. Check the version and the connection separately


[Image: Laptop displaying updated UniFi OS alongside a router and connected phone]

After the restart, check the installed OS and test network access separately.

Once the router is back online, reopen the console and compare its installed OS version with the one you selected. Then check that your laptop can load a new website. On a phone, briefly turn off mobile data and open a page over Wi-Fi so the cellular connection can’t hide an internet problem. Turn mobile data back on after the test.

If you rely on a work VPN, guest network or local printer, test that service too. A working browser only confirms part of the setup.

## What if the update doesn’t go as planned?

### The update isn’t listed

Check the model, installed version and release channel. Ubiquiti rolls out some releases in stages. If the router is already on a newer official version, there’s no reason to install an older one. If it’s still below a security minimum, check the [model-specific release notes](https://routeriphub.com/howto/unifi-os-6-1-13/) and contact support if the update remains unavailable.

### The download fails before installation

Check that the console can reach the internet. If normal browsing works but the download repeatedly fails, ask the network administrator to check DNS and time synchronization. Ubiquiti specifically lists outbound UDP traffic on ports 53 and 123 in its troubleshooting guidance. No inbound port forwarding is needed for that check.

### The router is online locally but Site Manager says offline

Check the installed version locally first. Then look at the router’s internet connection and test a website from a connected device. If local access and browsing work, record the remote status message and time for support. A remote status message alone is a poor reason to erase a working configuration.

### The screen still says “Updating”

Keep power connected. If the status stays unchanged and the router remains unreachable, record what the display says, when the update began and the model. Contact Ubiquiti Support before attempting recovery or a reset.

## Official instructions

Ubiquiti documents [console updates and troubleshooting](https://help.ui.com/hc/en-us/articles/7605005245975-UniFi-Updates), [system and offline backups](https://help.ui.com/hc/en-us/articles/360008976393-Backups-and-Migration-in-UniFi) and [local sign-in options](https://help.ui.com/hc/en-us/articles/28457353760919-UniFi-Local-Management). Use the instructions for your console if its menus differ.

**How we checked this guide:** We checked Ubiquiti’s public documentation and release notes. We did not perform hands-on device tests.
