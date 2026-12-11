# Privacy Policy

Canonical HTML: https://routeriphub.com/privacy/

Legal & Privacy


Effective Date: November 11, 2026 • Last Updated: November 12, 2026 • Applies to routeriphub.com

Plain-English Privacy Summary

RouterIPHub requires **no user accounts, sign-ups, or logins**. Interactive client tools (such as Wi-Fi QR Code generation, password generation, CIDR subnet math, and local gateway probing) run inside your browser without uploading your SSIDs, router passwords, or private LAN IP ranges to our servers. We use minimal analytics and an interaction-deferred support chat widget as detailed below.

## 1. Information We Do Not Collect

Our core mission is safe, read-only technical reference and local diagnostics. RouterIPHub does **not** ask for, collect, or store:

- **Credentials & Wi-Fi Keys:** Network names (SSIDs), Wi-Fi pre-shared keys, or generated passwords entered into the [Wi-Fi QR Code Generator](https://routeriphub.com/tools/wifi-qr-code/) or [Router Password Generator](https://routeriphub.com/tools/router-password-generator/) remain strictly in browser memory and are discarded when you close or refresh the tab.
- **Private Subnet & LAN Topologies:** Inputs entered into the [CIDR Subnet Calculator](https://routeriphub.com/tools/subnet-calculator/) or [Port Lookup](https://routeriphub.com/tools/port-checker/) execute locally in JavaScript.
- **Private Gateway Probes & WebRTC Checks:** The [Gateway Auto-Detector](https://routeriphub.com/tools/detect-gateway/) initializes WebRTC with an empty ICE server configuration (`iceServers: []`), so no external STUN or TURN server is contacted, and probes only standard private RFC 1918 router addresses directly inside your local network.
- **Personal Accounts or Payment Information:** RouterIPHub does not offer paid accounts, billing portals, or newsletter sign-ups.

## 2. Information Processed Automatically

When you browse any standard static website over HTTPS, limited technical metadata is processed to deliver pages reliably and prevent abuse:

- **Hosting & Edge Delivery Logs:** RouterIPHub is served over Vercel’s edge infrastructure. Standard HTTP request headers (public IP address, requested URL, HTTP status code, timestamp, referrer, and browser User-Agent) are processed ephemerally for TLS encryption, caching, and DDoS mitigation.
- **Local Browser Preferences:** Selecting Dark or Light theme writes a single non-identifying setting in browser `localStorage` under the key `theme`. No personal identifiers are stored there.

## 3. Third-Party Telemetry, Chat & Diagnostic APIs

To measure site reliability, understand broken search flows, and support optional live assistance, we integrate carefully scoped third-party services:

- **Google Tag Manager & Google Analytics:** Used for aggregated traffic measurement (page views, search queries inside the site filter, and page performance). Data is governed by Google’s Privacy Policy. You may block analytics scripts via browser privacy controls or the [Google Analytics Opt-out Browser Add-on](https://tools.google.com/dlpage/gaoptout).
- **Microsoft Clarity:** Used for aggregated performance telemetry and anonymous interaction insights (scroll depth, dead clicks, layout shifts) to identify broken UI elements. Clarity does not associate sessions with personal accounts. See the [Microsoft Privacy Statement](https://privacy.microsoft.com/en-us/privacystatement).
- **Live Chat Support (Tawk.to):** An optional customer troubleshooting chat script (`embed.tawk.to`) is deferred on initial page load and loads only after visitor interaction (scrolling, clicking, or keypress). If you initiate a conversation, messages and support session metadata are processed by Tawk.to under [Tawk.to’s Privacy Policy](https://www.tawk.to/privacy-policy/). **Important:** Never paste live router administrator passwords, Wi-Fi keys, or private ISP account credentials into any support chat.
- **Explicit User-Initiated Public Lookups:** When you click lookup or test buttons in the [IP Address Checker](https://routeriphub.com/tools/ip-address-checker/) or [DNS Propagation Checker](https://routeriphub.com/tools/dns-propagation/), your browser sends queries directly to external public resolver APIs (`ipwho.is`, `api.ipify.org`, Google Public DNS, Cloudflare DNS-over-HTTPS, Quad9, AdGuard DNS, and AliDNS). Private RFC 1918 addresses entered into the IP Address Checker are detected locally in your browser and never sent to external IP APIs.

## 4. Cookies & How to Control Tracking

RouterIPHub itself does not set advertising or cross-site retargeting cookies. Third-party analytics or chat providers listed in Section 3 may set cookies or session identifiers in your browser subject to your browser settings. You can clear cookies, enable Global Privacy Control (GPC), browse in private/incognito mode, or block third-party scripts at any time—our reference guides and client-side tools remain fully usable even when third-party telemetry scripts are blocked.

## 5. Data Sharing, Sale & Retention

RouterIPHub does **not sell**, rent, or trade personal data to data brokers, ad networks, or marketers (including as defined under the California Consumer Privacy Act / CPRA). If you email us hardware errata or feedback, we retain your correspondence only for as long as needed to verify and resolve the technical correction or comply with legal obligations.

## 6. Children’s Privacy

RouterIPHub is a general technical documentation site intended for network owners and administrators and is not directed at children under the age of 13 (or under 16 in jurisdictions such as the EEA/UK where higher consent thresholds apply). We do not knowingly collect personal information from children.

## 7. Your Privacy Rights (GDPR, UK GDPR & US State Laws)

Depending on your jurisdiction (including residents of the EEA, UK, Switzerland, California, and other US states with comprehensive privacy laws), you may have the right to request access to, correction of, restriction of, or deletion of personal data we hold directly, or object to processing and exercise rights without discrimination. Because we maintain no user accounts, most requests apply only to email correspondence sent to us or telemetry managed directly by third-party providers listed in Section 3.

## 8. External Links & Policy Updates

Guides include outbound links to router manufacturers, ISP portals, GitHub repositories, and third-party security references. We do not control the privacy practices of external websites. We may revise this Privacy Policy when our tools or third-party integrations change; updates take effect when posted on this page with an updated revision date.

### Privacy Inquiries

To exercise privacy rights or ask questions regarding telemetry and data handling, contact [editorial@routeriphub.com](mailto:editorial@routeriphub.com) or visit our [Contact page](https://routeriphub.com/contact/).
