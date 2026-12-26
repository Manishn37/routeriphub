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
    isp: ["Confirm the provider's exact gateway or modem model.", "/isp/", "Find your provider's guide"],
    secondary: ["Find the model label and determine whether the second unit is a router, access point or extender.", "/extenders/", "Find your extender or access point"],
    apponly: ["Confirm that the exact model documents app-only management. Join the model's intended network and use its official app on a supported device.", "/routers/", "Find your model"],
    meshweb: ["Confirm the exact mesh model and firmware support web management. Complete any required app setup, then connect to that mesh network.", "/ip/192-168-68-1/", "Example: Deco management address"],
    meshunknown: ["Identify the mesh model and firmware. Check whether it offers app-only management or also supports a local browser interface.", "/routers/", "Find the mesh model"],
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
  // The observed gateway identifies a routing device, not necessarily the device being managed.
  // Never prescribe the default-gateway browser route to a documented app-only model.
  function plan(roleKey, symptom, device, guide) {
    const [title, check, action, success, href, label] = guide;
    const alert = symptom === "warning" || symptom === "wrong";
    if (roleKey === "apponly") {
      const appSteps = {
        address: "Do not look for a browser login address; use the official app and select the router you own.",
        timeout: "A browser may not have a login page at all. Open the official app on a supported device and confirm the network and device status.",
        search: "Close the web search. Do not enter administrator credentials into a search result; open the official app instead.",
        wrong: "Close the unfamiliar page. Open the official app and select the intended router by its model or network name.",
        warning: "Close the browser page. Use the documented app; if the app itself gives an unexpected security warning, contact the manufacturer or provider.",
        password: "Use the documented app account or administrator recovery process, not the Wi-Fi password. A password prompt on an unrelated browser page is not the app login.",
        app: "Open the official app on a supported device. Verify the connected network and grant local network or nearby-device permission only when documented and needed.",
        nointernet: "Check whether the official app's management method requires internet access. If cloud sign-in is unavailable, check the connection and provider outage information rather than inventing a local login."
      };
      return [alert ? title : "Use the documented app", alert ? check : "An app-only model does not require a browser login or default gateway address.", "Use a supported phone or tablet if your current device cannot run the app.", appSteps[symptom], "The official app identifies the intended router, or you have confirmed the documented app recovery steps.", "/routers/", "Find the exact router model"];
    }
    if (roleKey === "unknown" || roleKey === "meshunknown") {
      const extra = {
        warning: "Close the unexpected warning. Verify the management method and address in the exact model documentation; contact support if the warning remains unfamiliar.",
        wrong: "Close the wrong page without entering a password. Compare its model with the hardware label.",
        password: "Do not guess. Use the documented administrator or app-account recovery only after identifying the intended device.",
        nointernet: "Check connection and provider status. A cloud-based app may need internet, whereas a documented local management page may work offline."
      };
      return [alert ? title : "Identify the documented management method", alert ? check : "A gateway address alone does not tell you whether this device supports browser management.", "Read the model label, identify its role, and check the manufacturer or provider instructions on a supported device.", extra[symptom] || "Use the official app if required. If the model supports browser access, use its documented current address; do not assume the visible gateway is the intended device.", "You know which model you own, its role, and whether it uses an app or a documented web interface.", "/routers/", "Find your model"];
    }
    if (roleKey === "meshweb") {
      const webSteps = {
        address: "Use the model's documented management address. For supported Deco after app setup, check its LAN IP in the Deco app if 192.168.68.1 is not current.",
        timeout: "Check firmware and model web-management support. Compare another device connected to the mesh network using the documented address.",
        search: "Type the exact documented web management address in the browser address bar, only after any required app setup. A supported Deco example is 192.168.68.1; check its current address.",
        wrong: "Close the wrong page. If an upstream router appears, verify the mesh's own assigned address or use the documented app.",
        warning: "Stop. Verify the mesh's model, address, and documented scheme before contacting support if the warning is unfamiliar; do not bypass it.",
        password: "Check the documented account or administrator login for the exact model. A supported Deco may use the owner TP-Link ID; follow the model's recovery process rather than guessing.",
        app: "Check the official app first. For web-capable mesh models after any required app setup, compare the documented browser interface as well.",
        nointernet: "Check whether the documented local web interface works while connected to the mesh. The official app may require internet for some features. Compare another device and provider status."
      };
      return [alert ? title : "Check the supported mesh management route", alert ? check : "Mesh does not mean app-only; web support varies by model and firmware.", "Confirm the model's current management address in its app or documentation. A gateway can belong to upstream equipment, not the mesh.", webSteps[symptom], "The documented mesh browser page or official app identifies the intended mesh system.", "/ip/192-168-68-1/", "Example: supported Deco login"];
    }
    if (roleKey === "secondary" || roleKey === "isp") {
      const secondary = roleKey === "secondary";
      const target = secondary ? "secondary device" : "provider's gateway or modem";
      const locate = secondary ? "Identify the second device's operating mode and assigned management address from the main router's connected-device list or its documented app; do not assume your default gateway is that device." : "Check the provider's model instructions. A modem's status address may be separate from your current default gateway, and the provider may require an app.";
      const routes = {
        address: "Open the confirmed management address only if web management is supported, or use the documented official app.",
        timeout: "Compare another device on the documented network or direct LAN connection where the model permits it. If the model is app-managed, check the official app instead.",
        search: "If the model supports browser management, enter its exact documented address in the address bar; otherwise use the official app.",
        wrong: "Close the wrong page. Verify the model and its own confirmed address or app. Do not enter a password on the main router's page unless it is the intended device.",
        warning: "Stop. Verify the device's model, network, address and documented scheme; contact support if the warning remains unfamiliar. Do not bypass it.",
        password: "Verify the intended model first. Follow its documented administrator, provider access-code or app-account recovery, not repeated guesses.",
        app: "Check the official app and its documented permissions if that is the device's management method. If browser management is supported, compare with its verified address.",
        nointernet: "Check local management using the documented route; an app may require internet. Compare the main router's connection and provider status."
      };
      return [title, check, locate, routes[symptom], "The documented management page or app identifies the intended " + target + ".", symptom === "wrong" || secondary ? "/howto/192-168-0-1-opens-wrong-router/" : "/isp/", symptom === "wrong" || secondary ? "Fix access to the wrong router" : "Find your provider's guide"];
    }
    return [title, check, device, action, success, href, label];
  }
  form.addEventListener("submit", (event) => {
    event.preventDefault();
    const device = devices[$("login-device").value];
    const roleKey = $("login-router").value;
    const symptom = $("login-symptom").value;
    const role = roles[roleKey];
    const guide = guides[symptom];
    if (!device || !role || !guide) return;
    const [title, check, routeStep, action, success, href, label] = plan(roleKey, symptom, device, guide);
    $("login-result-title").textContent = title;
    $("login-check").textContent = check;
    const steps = $("login-steps");
    steps.replaceChildren();
    for (const text of [role[0], routeStep, action]) {
      const li = document.createElement("li"); li.textContent = text; steps.appendChild(li);
    }
    $("login-success").textContent = "Check your result: " + success;
    const links = $("login-links"); links.replaceChildren();
    const contextual = href === role[1] ? ["/brands/", "Find manufacturer guidance"] : [role[1], role[2]];
    for (const [url, name] of [[href, label], contextual]) {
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
