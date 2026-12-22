"""ASUS Web GUI login evidence; model-specific, not hands-on testing."""

FAQ = "https://www.asus.com/support/faq/1005263/"
QIS = "https://www.asus.com/us/support/faq/1044663/"
BASE = "https://dlcdnets.asus.com/pub/ASUS/wireless/"
EVIDENCE = {
    "rt-ax88u": ("factory", "RT-AX88U/E14778_RT-AX88U_UM_web.pdf#page=14"),
    "rt-ax86u": ("mixed", "RT-AX86U/E17317_RT-AX86U_UM_web_092120.pdf#page=18"),
    "rt-ax86u-pro": ("setup", "RT-AX86U_Pro/E23427_RT-AX86U_PRO_UM_v2_WEB.pdf#page=19"),
    "rt-ax88u-pro": ("setup", "RT-AX88U%20Pro/E23428_RT-AX88U_PRO_UM_v2_WEB.pdf#page=18"),
    "rt-ax58u": ("original", "RT-AX58U/E16133_RT-AX58U_UM_1119.pdf#page=14"),
    "rt-ax55": ("factory", "RT-AX55/E18121_RT-AX55_UM.pdf#page=15"),
    "rt-ax53u": ("factory", "RT-AX53U/E20292_RT-AX53U_UM_v2_WEB.pdf#page=14"),
    "rt-ax68u": ("factory", "RT-AX68U/E18941_RT-AX68U_UM.pdf#page=14"),
    "rt-ax82u": ("mixed", "RT-AX82U/E17523_RT-AX82U_UM_web.pdf#page=18"),
    "rt-ax89x": ("factory", "RT-AX89X/E15929_RT-AX89X_Manual.pdf#page=15"),
    "rt-ax92u": ("factory", "RT-AX92U/S15762_RT-AX92U_UM_WEB.pdf#page=14"),
    "rog-rapture-gt-ax11000": ("setup", "GT-AX11000/E23420_GT-AX11000_UM_v3_WEB.pdf#page=20"),
    "rog-rapture-gt-ax11000-pro": ("mixed", "GT-AX11000%20Pro/E22826_GT-AX11000_PRO_UM_WEB.pdf"),
    "rog-rapture-gt-ax6000": ("setup", "GT-AX6000/E23422_GT-AX6000_UM_v2_WEB.pdf#page=20"),
    "rog-rapture-gt-axe11000": ("setup", "GT-AXE11000/E23423_GT-AXE11000_UM_v2_WEB.pdf#page=20"),
    "rog-rapture-gt-axe16000": ("setup", "GT-AXE16000/E23424_GT-AXE16000_UM_v2_WEB.pdf#page=20"),
    "rog-rapture-gt6": ("setup", "GT6/E26249_ROG_Rapture_GT6_UM_v3_WEB.pdf#page=20"),
    "tuf-gaming-ax4200": ("mixed", "TUF-AX4200/E22389_TUF-AX4200_UM_WEB.pdf"),
    "rog-rapture-gt-be98": ("setup", "GT-BE98/E23335_GT-BE98_UM_WEB.pdf#page=20"),
    "tuf-gaming-ax5400": ("mixed", "TUF-AX5400/E22790_TUF-AX5400_UM_WEB.pdf"),
    "tuf-gaming-ax3000": ("original", "TUF-AX3000/E16964_TUF-AX3000_UM_WEB.pdf#page=14"),
    "zenwifi-xt8": ("setup", "ZenWiFi_XT8/E23786_ZenWiFi_AX_XT8_UM_v3_WEB.pdf#page=17"),
    "zenwifi-xt9": ("setup", "ZenWiFi_XT9/E23445_ZenWiFi_XT9_UM_V2_WEB.pdf#page=18"),
    "zenwifi-pro-xt12": ("setup", "ZenWIFI%20Pro%20XT12/E22786_ZenWiFi_Pro_XT12_UM_WEB.pdf#page=18"),
    "zenwifi-pro-et12": ("setup", "ZenWiFi%20Pro%20ET12/E22785_ZenWiFi_Pro_ET12_UM_WEB.pdf#page=18"),
    "zenwifi-bq16": ("setup", "ZenWiFi_BQ16/E23764_ZenWiFi_BQ16_UM_0423.pdf#page=18"),
    "rt-ac68u": ("v3", "RT-AC68U/NA8104_RT-AC68U_QSG_v2.pdf#page=14"),
    "rt-ac86u": ("factory", "RT-AC86U/E15867_RT-AC86U_UM_v4_WEB.pdf#page=113"),
}


def lookup(slug):
    mode, path = EVIDENCE.get(slug.removeprefix("asus-"), ("unknown", ""))
    return mode, (path if path.startswith("https://") else BASE + path) if path else FAQ


def fields(slug):
    mode, _ = lookup(slug)
    return {
        "factory": ("admin", "admin"),
        "original": ("admin (original model)", "admin (original model)"),
        "v3": ("admin (V3 manual)", "admin (V3 manual)"),
        "mixed": ("Use setup username", "Use setup password"),
        "setup": ("Set during setup", "Set during setup"),
        "setup_password": ("admin (if unchanged)", "Set during setup"),
        "unknown": ("Check setup screen or admin label", "Check setup screen or admin label"),
    }[mode]


def guidance(slug):
    mode, _ = lookup(slug)
    msg = {
        "factory": "The cited ASUS manual lists admin/admin for the documented factory state.",
        "original": "The cited ASUS manual lists admin/admin for the original model. Check the hardware revision on the router before using this guidance.",
        "v3": "The cited ASUS V3 guide lists admin/admin in the factory state. Check the hardware revision on the router before using this guidance.",
        "mixed": "ASUS describes logging in with the username and password created in Quick Internet Setup. Its troubleshooting appendix also lists a factory pair, so follow the setup screen and the manual for your revision.",
        "setup": "The cited ASUS manual says to sign in with the username and password created in Quick Internet Setup.",
        "setup_password": "The cited ASUS manual describes using admin if unchanged and the password created in Quick Internet Setup.",
        "unknown": "A model-specific factory pair is not confirmed. Follow Quick Internet Setup if it opens. Use the label only if it explicitly gives a router admin login.",
    }[mode]
    if slug == "asus-rt-ax58u":
        msg += " The V2 guide describes signing in with the credentials created during setup."
    return msg + " On an already configured router, use the admin login chosen during setup; the Wi-Fi key is separate."
