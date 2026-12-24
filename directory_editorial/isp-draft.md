---
title: ISP Router Login and Gateway Settings by Provider
description: Choose your internet provider to find your gateway login, check whether you need an app and see which password to use before you reset your equipment.
canonical: https://routeriphub.com/isp/
slug: /isp/
search_placeholder: Search by provider, model or gateway IP
publisher: RouterIPHub
draft: true
---

# ISP Router Login and Gateway Settings by Provider

Choose your internet provider and match the model on your equipment. For a local login, connect to the gateway’s own Wi-Fi or a LAN port. If the browser shows signal strength but no Wi-Fi settings, check whether your provider puts those controls in its app.

## Find your provider

The provider names below open RouterIPHub guides. Enter passwords only on your own gateway’s settings page or in the provider’s official app.

### United States

| Provider | Where to start |
| --- | --- |
| [Xfinity gateways](https://routeriphub.com/isp/xfinity-gateway-login-admin-access/) | For everyday Wi-Fi changes, start in the Xfinity app. On supported XB6, XB7, XB8 and XB10 gateways, if you need [10.0.0.1](https://routeriphub.com/ip/10-0-0-1/), check **WiFi → View WiFi equipment → Advanced settings → Admin Tool online access**. The app asks you to set a password the first time you enable it. Some older gateways, including XB3, lack this toggle. If you enabled access before February 2026, check the gateway label for its original admin password. |
| [AT&T Fiber](https://routeriphub.com/isp/att-fiber-gateway-login-admin-access/) | On a BGW320, open [192.168.1.254](https://routeriphub.com/ip/192-168-1-254/) from the home network. If the page asks for a **Device Access Code**, look for that wording on the gateway label. Use your saved code if you changed it. |
| [Verizon Fios](https://routeriphub.com/isp/verizon-fios-gateway-login-admin-access/) | For a Verizon Router using [192.168.1.1](https://routeriphub.com/ip/192-168-1-1/), look for the administrator password on the back. If you changed it, use the one you saved. |
| [Spectrum Advanced WiFi](https://routeriphub.com/isp/spectrum-router-login-admin-access/) | Open **My Spectrum** and sign in to your Spectrum account. If the browser only shows a device information page, check the app for Wi-Fi controls. |
| [T-Mobile 5G Home Internet](https://routeriphub.com/isp/t-mobile-5g-gateway-login-admin-access/) | On the Arcadyan KVD21, [192.168.12.1](https://routeriphub.com/ip/192-168-12-1/) shows connection status. To change the Wi-Fi name or password, open **T-Life**. |
| [CenturyLink modems](https://routeriphub.com/isp/centurylink-modem-login-admin-access/) | For a modem using [192.168.0.1](https://routeriphub.com/ip/192-168-0-1/), look for **Admin Username** and **Admin Password** on the sticker if you haven’t changed them. Check the model before applying these steps to Quantum Fiber equipment. |

### United Kingdom

| Provider | Where to start |
| --- | --- |
| [BT Smart Hub](https://routeriphub.com/isp/bt-smart-hub-manager-login-admin-access/) | Open Hub Manager at 192.168.1.254. You can view information before signing in. For changes, use your admin password or the original one on the hub if unchanged. |
| [Virgin Media Hub](https://routeriphub.com/isp/virgin-media-hub-login-admin-access/) | In router mode, start at 192.168.0.1 with the Hub’s **settings password**. If you already switched a supported Hub to modem mode, its settings move to [192.168.100.1](https://routeriphub.com/ip/192-168-100-1/). |
| [Sky Broadband](https://routeriphub.com/isp/sky-broadband-hub-login-admin-access/) | Match the hub first. For the Sky Broadband Hub, check 192.168.0.1. If you have a Sky Max or Gigafast+ Hub, start with the Wi-Fi controls in **My Sky**. |

### Australia

| Provider | Where to start |
| --- | --- |
| [Telstra Smart Modem](https://routeriphub.com/isp/telstra-smart-modem-login-admin-access/) | From a connected device, open `http://mymodem` or 192.168.0.1. Check the login instructions for your Smart Modem generation. |

## Why did the address open a different router?

Suppose you installed a mesh system and joined its Wi-Fi. Your phone’s **Router** field may now point to the mesh router. If you want to change the mesh Wi-Fi password, that’s the right equipment to check.

To reach the provider’s box, connect directly to its Wi-Fi if available, or use a LAN port if it’s still in router mode. [Check the gateway address again](https://routeriphub.com/find-router-ip/) and confirm the model on screen before signing in.

## Which password is it asking for?

| Where the prompt appears | What you need |
| --- | --- |
| Wi-Fi settings on a phone or TV | The current password for the network you selected. |
| A gateway page asking for an admin password or access code | The code or password for that gateway. Use the printed value only if it’s still current. |
| The provider’s app asks for an email or account ID | Your provider account. Use the app’s recovery option if you’ve forgotten the password. |

## Before you change gateway settings

### Do I need bridge mode to add another router?

First decide which device should manage your network. If you only want better coverage, [access point mode on the second router](https://routeriphub.com/howto/two-routers-access-point-mode/) may be enough. If you want the new router to handle routing, [check the options for your gateway](https://routeriphub.com/howto/fiber-ont-bridge-mode-setup/). T-Mobile’s home internet gateways don’t offer a bridge mode switch.

### Should I reset the gateway if I can’t sign in?

Check whether the password prompt belongs to the app or the gateway. A factory reset won’t recover an online account. For a forgotten local password, check the recovery instructions for the exact model. A reset can erase your Wi-Fi name, password and other settings.
