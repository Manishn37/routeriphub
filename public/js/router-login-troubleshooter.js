(() => {
  "use strict";
  const form = document.getElementById("router-login-form");
  if (!form) return;
  const $ = (id) => document.getElementById(id);
  const devices = {
    iphone: "On iPhone or iPad: Settings → Wi-Fi → tap the info icon beside the connected network → Router.",
    android: "On Android: open Wi-Fi or Internet settings, tap the connected network, and look for Gateway or Router. If it isn't shown, use another device rather than setting a static IP.",
    windows: "On Windows: open Terminal or Command Prompt, run ipconfig, and read Default Gateway under your active Wi-Fi or Ethernet adapter.",
    mac: "On Mac: System Settings → Network → active connection → Details → TCP/IP → Router.",
    linux: "On Linux: run ip route show default in a terminal and check the route for the intended connection.",
    other: "Use the device's network details to find its Router or Default Gateway field, or check another connected device."
  };
  const roles = {
    main: ["Connect to your main home Wi-Fi or a LAN port; avoid a guest network.", "/routers/", "Find your router model"],
    isp: ["Confirm the provider's exact gateway or modem model. Some modem pages show connection status only, and some providers require their app.", "/isp/", "Find your provider's guide"],
    secondary: ["The default gateway might belong to the main router. Look for the secondary unit in its connected-device list and verify the assigned address using the exact model's instructions.", "/extenders/", "Find your extender or access point"],
    app: ["Identify the exact model and use the manufacturer's documented app if it doesn't offer browser administration.", "/routers/", "Check your model's management method"],
    unknown: ["Read the model label or provider app first; determine whether this is the main router, a secondary device, or a modem.", "/routers/", "Find the device model"]
  };
  const guides = {
    address: ["Confirm the current management address", "Do not assume the label's factory IP is still current.", "Open the confirmed management address in your browser if the model supports web management. For an app-only model, use the official app.", "You can identify the model and its own management address or documented app.", "/find-router-ip/", "Find router IP"],
    timeout: ["Check the local connection first", "A timeout doesn't prove the router is broken.", "Try the confirmed address with the model's documented scheme. Compare another device on the same network or a LAN connection. If a managed VPN or security policy blocks local access, ask the administrator rather than bypassing it.", "A second device or documented app can reach the intended router; if none can, check its power and connection before contacting support.", "/howto/access-my-router-settings-page/", "Troubleshoot a router page that won't open"],
    search: ["Use the browser address bar", "A search result is not your router's local settings page.", "Type the exact address or documented local URL into the address bar, not a search box. Check for typing errors, and use the documented HTTP or HTTPS scheme. If the page is unfamiliar, stop.", "The expected router login or status page appears, not a public search result.", "/howto/open-192-168-1-1-on-phone/", "See phone browser instructions"],
    wrong: ["Stop and identify the device", "Do not enter your administrator password on the wrong page.", "Compare the model on the page with the hardware label. For secondary equipment, use the main router's client list to locate the unit by its model or verified interface address.", "The model on the page or app matches your intended device.", "/howto/192-168-0-1-opens-wrong-router/", "Fix a wrong-router login"],
    warning: ["Stop at the unexpected browser warning", "Do not click through an unexpected privacy or certificate warning or enter a password.", "Confirm the connected network, exact address and documented management method. A plain HTTP 'Not secure' label is different from a full certificate warning; use HTTPS when documented. Contact the manufacturer or provider if you cannot verify the warning.", "You can verify the intended documented management route without bypassing an unexpected warning.", "/howto/access-my-router-settings-page/", "Check the router access steps"],
    password: ["Identify the administrator login", "The Wi-Fi password is not necessarily the router administrator password.", "Check your saved setup credentials or password manager and the exact model's instructions. Certain devices use a provider access code or a password created during setup. Use documented recovery; do not repeatedly guess or reset without a backup.", "You can sign in with the right administrator credential or have a documented recovery path.", "/howto/no-default-router-admin-password/", "Understand router admin passwords"],
    app: ["Check the documented management app", "Not all routers have a browser login page.", "Use the official app, check that the device is connected to the intended Wi-Fi, and check app permissions (local network or nearby devices when requested by the app). Where the model documents web management, compare access in a browser.", "The app identifies the expected model and network, or you have confirmed the supported management route.", "/howto/asus-router-app-not-working/", "Example: ASUS Router app troubleshooting"],
    nointernet: ["Separate local access from internet access", "A router's settings may work even when the internet is down.", "Stay connected to the intended Wi-Fi. Check whether another device can open the documented local router page and test a normal LAN connection if available. Check provider outage information if all devices are offline.", "Local settings are reachable, or you have determined that local access and internet access both fail.", "/howto/access-my-router-settings-page/", "Access router settings"]
  };
  form.addEventListener("submit", (event) => {
    event.preventDefault();
    const device = devices[$("login-device").value];
    const role = roles[$("login-router").value];
    const guide = guides[$("login-symptom").value];
    if (!device || !role || !guide) return;
    const [title, check, action, success, href, label] = guide;
    $("login-result-title").textContent = title;
    $("login-check").textContent = check;
    const steps = $("login-steps");
    steps.replaceChildren();
    for (const text of [role[0], device, action]) {
      const li = document.createElement("li"); li.textContent = text; steps.appendChild(li);
    }
    $("login-success").textContent = "Check your result: " + success;
    const links = $("login-links"); links.replaceChildren();
    for (const [url, name] of [[href, label], [role[1], role[2]]]) {
      const a = document.createElement("a"); a.href = url; a.className = "btn btn-secondary"; a.style.minHeight = "44px"; a.textContent = name + " →"; links.appendChild(a);
    }
    $("login-result").hidden = false;
    $("login-result").focus();
  });
  form.addEventListener("reset", () => {
    $("login-result").hidden = true;
    $("login-result-title").textContent = "";
    $("login-check").textContent = "";
    $("login-success").textContent = "";
    $("login-steps").replaceChildren();
    $("login-links").replaceChildren();
  });
})();
