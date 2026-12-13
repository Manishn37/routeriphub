"""Model-specific management routes for IPs shared by app-managed systems."""

from html import escape
from urllib.parse import urljoin

EDITED = "2026-12-13"

GUIDES = {
    "192.168.4.1": {
        "title": "192.168.4.1: Change eero Settings in the App",
        "desc": "Seeing 192.168.4.1 on an eero network? Find the right eero app settings for Wi-Fi and check whether the gateway on your device belongs to another router.",
        "answer": "If you have an eero and want to change your Wi-Fi name or password, open the eero app. Seeing 192.168.4.1 under Gateway tells you where your device sends traffic. You don’t need to open that address in a browser to manage eero Wi-Fi.",
        "tasks": [
            ("Change the Wi-Fi name or password", "Open the eero app, choose the correct network, then go to Settings and Wi-Fi name &amp; password. Save the change and reconnect devices that used the previous credentials."),
            ("Check which device is offline", "Open the eero app and check your network and device status. If a phone is online but one laptop isn’t, troubleshoot that device before restarting the whole network."),
            ("Manage a separate ISP router", "Check which Wi-Fi network you joined. If the ISP router remains in charge of your network, follow its model’s own app or login instructions for settings it controls."),
        ],
        "checks": [
            "If the network is missing from the app, make sure you signed into the account that owns or manages it. Ask the owner or ISP if the hardware was supplied by them.",
            "If your gateway address differs from 192.168.4.1, that does not mean your eero failed. Another device can provide routing when the eero is in bridge mode, for example.",
            "If you can’t open a browser page at the address, switch to the app before considering any reset.",
        ],
        "source": "https://prod.eero.com/support/articles/what-can-i-do-in-the-settings-tab",
        "brand": ("/brands/eero/", "eero model guides"),
        "extra": "Does seeing 192.168.4.1 prove that the network is an eero?|No. A private IP can be used by different hardware. Match the network and physical model before following eero-specific instructions.",
    },
    "192.168.86.1": {
        "title": "192.168.86.1: Google and Nest Wifi App Settings",
        "desc": "Use Google Home to manage Nest Wifi or Google Wifi when 192.168.86.1 appears as your gateway. Find the right Wi-Fi settings and check who manages it.",
        "answer": "For Nest Wifi and Google Wifi, use the Google Home app to change the network’s Wi-Fi password. The address 192.168.86.1 may show as your gateway, but opening it in a browser is not the route Google documents for changing that setting.",
        "tasks": [
            ("Change the Wi-Fi password", "Open Google Home, select the home that contains your Wi-Fi network, then open Wi-Fi settings. Follow Google’s password-change instructions and reconnect devices after saving."),
            ("Look up your network devices", "In Google Home, choose your Wi-Fi network. Select a device to check whether the app identifies it. If you have multiple homes, switch to the correct one first."),
            ("Manage a different router", "If your ISP router is also active, make sure you’re connected to the network you meant to manage. Use that router’s own manual for settings controlled by it."),
        ],
        "checks": [
            "If your Wi-Fi controls are missing, check the selected home and account. A guest using the network does not automatically have permission to manage it.",
            "If you see a different gateway in network settings, confirm which unit is routing. The address alone does not identify the brand.",
            "Keep the old network password handy until you have confirmed your devices can rejoin. Avoid resetting the network just because the address has no settings screen.",
        ],
        "source": "https://support.google.com/googlehome/answer/6273434",
        "brand": ("/brands/google-nest/", "Google Nest model guides"),
        "extra": "Will my devices disconnect if I change the password?|Yes. Devices using the previous Wi-Fi password will need the new one before they can rejoin.",
    },
    "10.0.1.1": {
        "title": "10.0.1.1: Manage Apple AirPort in AirPort Utility",
        "desc": "Use AirPort Utility when 10.0.1.1 is your Apple AirPort’s gateway address. Find your base station, update Wi-Fi settings, and check why it does not appear.",
        "answer": "If you’re managing an Apple AirPort Extreme, Express or Time Capsule, start in AirPort Utility when you see 10.0.1.1. For changing the base station’s Wi-Fi settings, Apple documents the utility, not signing into 10.0.1.1 in a browser.",
        "tasks": [
            ("Change the AirPort Wi-Fi name or password", "On Mac, open AirPort Utility, select your base station, choose Edit, then Wireless. Update the name or password and apply the change. Connected devices may need to rejoin."),
            ("Check you chose the right AirPort", "When more than one base station appears, match the unit name or location. The base station’s management password may differ from the password you use to join Wi-Fi."),
            ("Manage a non-Apple device", "Do not treat 10.0.1.1 as an Apple identifier. If the hardware is from another vendor, use the management method for that exact model."),
        ],
        "checks": [
            "Join the same local network as the base station, then reopen AirPort Utility. Guest Wi-Fi or a different network may keep the utility from seeing it.",
            "If another router is in charge of your network, the AirPort may not be your device’s default gateway. Look for the base station in the utility instead of repeatedly opening the remembered address.",
            "If the utility asks for a password you do not have, identify the model and use Apple’s recovery guidance before resetting it.",
        ],
        "source": "https://support.apple.com/guide/aputility/aprt5cf0b0ae/mac",
        "brand": ("/ip/", "gateway IP directory"),
        "extra": "What if I’m not using Apple AirPort hardware?|Check the model on its label. Another device can use 10.0.1.1, and its documented management method may be different.",
    },
    "192.168.112.1": {
        "title": "192.168.112.1: AmpliFi App or Web Interface?",
        "desc": "Find out when to use the AmpliFi app or web interface if your gateway is 192.168.112.1. Change Wi-Fi settings and check which device manages the network.",
        "answer": "If your AmpliFi network shows 192.168.112.1 as its gateway, open the AmpliFi app to change the Wi-Fi name or password. AmpliFi also documents a web interface for initial setup and certain advanced settings. Which route to use depends on the task and your hardware.",
        "tasks": [
            ("Change the Wi-Fi name or password", "Use the AmpliFi app, select the router, and open its wireless settings. After you save, reconnect clients with the updated network details."),
            ("Use a documented web-only or advanced option", "On the local network, follow AmpliFi’s web-interface instructions for the exact option. Check the hardware you’re connecting to before entering management credentials."),
            ("Manage a mesh point", "Select the network and check the devices in the AmpliFi app. If you’re trying to manage a satellite, start in the network’s app rather than assuming its address is the router’s gateway."),
        ],
        "checks": [
            "If opening the address fails, check whether you are on the main AmpliFi network or a guest or upstream network. Check the current gateway before assuming the address stayed the same.",
            "If Wi-Fi works but management login does not, make sure you are using the AmpliFi administrator credentials, which can differ from the Wi-Fi password.",
            "If you see a browser privacy warning while using the web interface, stop and confirm the access method with AmpliFi’s official documentation before entering information.",
        ],
        "source": "https://help.amplifi.com/hc/en-us/articles/220773308-Changing-the-Wi-Fi-Network-Name-and-Password",
        "source2": ("https://help.amplifi.com/hc/en-us/articles/220978907-Does-AmpliFi-have-a-web-interface", "AmpliFi web-interface instructions"),
        "brand": ("/brands/ubiquiti/", "Ubiquiti model guides"),
        "extra": "Is the AmpliFi web interface the same as the mobile app?|No. AmpliFi documents different workflows. Use the app for its documented Wi-Fi name and password steps and the web interface where the relevant instructions call for it.",
    },
    "192.168.68.1": {
        "title": "192.168.68.1: TP-Link Deco App and Web Access",
        "desc": "Use the Deco app for Wi-Fi settings and learn when 192.168.68.1 or tplinkdeco.net opens the limited browser interface on a compatible TP-Link Deco system.",
        "answer": "Use the Deco app to change your TP-Link Deco Wi-Fi name or password. If you need a browser-only diagnostic or maintenance option documented for your model, try its local web management page. Seeing 192.168.68.1 does not mean all app settings are in the browser.",
        "tasks": [
            ("Change the Wi-Fi name or password", "Open the Deco app, select your network, and open Wi-Fi settings. Use the account that manages the network. Reconnect devices when you save a changed password."),
            ("Use the Deco browser interface", "For compatible models, join the Deco network and follow TP-Link’s web instructions at tplinkdeco.net or 192.168.68.1. Use the Deco owner’s TP-Link ID if prompted. Available controls depend on the model and firmware."),
            ("Find a Deco in Access Point mode", "Check the Deco app and, if needed, your upstream router’s connected-device list. The upstream router can control addressing, so do not assume the remembered Deco address is still the current one."),
        ],
        "checks": [
            "If the app does not show the network, confirm the account and network first. If you did not set up the system, ask the owner to grant access.",
            "If the app works but the browser page is missing, check your hardware revision and firmware against TP-Link’s guidance. A missing browser control is not proof that Wi-Fi is broken.",
            "If you reach an unexpected login page or browser warning, stop before entering credentials and confirm that you are on your own network and are using the official method for the model.",
        ],
        "source": "https://www.tp-link.com/us/support/faq/2641/",
        "source2": ("https://www.tp-link.com/us/support/faq/1593/", "TP-Link’s Deco app guide"),
        "brand": ("/brands/tp-link/", "TP-Link model guides"),
        "extra": "Is the Deco app password the same as my Wi-Fi password?|No. The TP-Link account manages the Deco network. The Wi-Fi password is what client devices use to connect to that network.",
    },
}

def render_app_ip(ip, get_header, get_footer):
    g = GUIDES[ip]
    slug = ip.replace(".", "-")
    canonical = f"https://routeriphub.com/ip/{slug}/"
    title, desc = g["title"], g["desc"]
    source2 = f' · <a href="{escape(g["source2"][0])}">{escape(g["source2"][1])}</a>' if g.get("source2") else ""
    tasks = "".join(f"<h3>{escape(heading)}</h3><p>{text}</p>" for heading, text in g["tasks"])
    checks = "".join(f"<li>{escape(step)}</li>" for step in g["checks"])
    faqs = [
        (f"Do I need to open {ip} to change Wi-Fi?", g["answer"]),
        ("How do I check which device manages my network?", "Confirm the Wi-Fi network you joined. Check its gateway address in your device’s network settings and match the equipment to the model label. A gateway IP alone does not tell you the manufacturer."),
        tuple(g["extra"].split("|", 1)),
        ("Should I reset the router if the address won’t open?", "No. Verify the device, account and documented management path first. A factory reset can erase Wi-Fi or provider settings."),
    ]
    faq_html = "".join(f"<h3>{escape(q)}</h3><p>{escape(a)}</p>" for q, a in faqs)
    brand_url, brand_label = g["brand"]
    content = f"""
  <main class="container" style="padding-top: 1.5rem; padding-bottom: 3.5rem;">
    <article class="content-container">
      <h1>{escape(title)}</h1>
      <p>Updated <time datetime="{EDITED}">December 13, 2026</time></p>
      <div class="verdict-box">
        <h2>Quick answer</h2>
        <p>{escape(g["answer"])}</p>
      </div>
      <section id="choose-the-right-tool">
        <h2>Which tool should you open?</h2>
        {tasks}
      </section>
      <section id="if-you-cannot-connect">
        <h2>If you can’t manage the device</h2>
        <ul>{checks}</ul>
        <p>If you’re not sure which gateway you’re connected to, <a href="/find-router-ip/">check your active router address</a>. For a different device, browse the <a href="{escape(brand_url)}">{escape(brand_label)}</a>.</p>
      </section>
      <section id="faqs">
        <h2>Frequently asked questions</h2>
        {faq_html}
      </section>
      <p>Manufacturer references: <a href="{escape(g["source"])}">Official setup and settings instructions</a>{source2}.</p>
    </article>
</main>
"""
    schema = {
        "@type": "TechArticle", "headline": title, "description": desc,
        "mainEntityOfPage": canonical, "dateModified": EDITED,
        "publisher": {"@type": "Organization", "name": "RouterIPHub", "url": urljoin(canonical, "/")},
    }
    faq_schema = {
        "@type": "FAQPage",
        "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs],
    }
    return get_header(title, desc, canonical, active_nav="ip",
                      breadcrumbs=[("Home", "/"), ("IP Directory", "/ip/"), (ip, canonical)],
                      schemas_json_ld=[schema, faq_schema], og_type="article") + content + get_footer()
