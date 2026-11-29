import os
import sys
import shutil
import socket
import subprocess

COLORS = {
    "reset": "\033[0m",
    "bold": "\033[1m",
    "cyan": "\033[36m",
    "green": "\033[32m",
    "yellow": "\033[33m",
    "red": "\033[31m",
    "gray": "\033[90m",
}

MARKER = os.path.join(os.path.expanduser("~"), ".freeaimodels", "setupdone")

COMPONENTS = [
    {"key": "node", "name": "Node", "desc": "browser automation runtime", "download": "30 MB", "installed": "396 MB", "cmd": "apt-get install -y nodejs npm && npm install -g agent-browser"},
    {"key": "chrome", "name": "Chrome", "desc": "browser based providers", "download": "170 MB", "installed": "413 MB", "cmd": "agent-browser install"},
    {"key": "tor", "name": "Tor", "desc": "IP rotation and anonymity", "download": "10 MB", "installed": "75 MB", "cmd": "command -v docker >/dev/null 2>&1 || apt-get install -y docker.io; systemctl start docker 2>/dev/null; docker start tor-socks-proxy 2>/dev/null || docker run -d --name tor-socks-proxy -p 9150:9150 dperson/torproxy"},
]


def c(text, color):
    return COLORS[color] + text + COLORS["reset"]


def checkkey(key):
    if key == "tor":
        try:
            s = socket.create_connection(("127.0.0.1", 9150), timeout=3)
            s.close()
            return True
        except Exception:
            return False
    if key == "chrome":
        import glob
        return bool(glob.glob("/root/.agent-browser/browsers/chrome-*/chrome"))
    if key == "node":
        return shutil.which("node") is not None and shutil.which("agent-browser") is not None
    return False


def header():
    line = "=" * 56
    print(c(line, "cyan"))
    print(c("  freeAIModels Setup", "bold"))
    print(c(line, "cyan"))


def showlist(missing):
    print()
    for i, comp in enumerate(missing, 1):
        print("  " + c("[" + str(i) + "]", "yellow") + " " + c(comp["name"], "bold") + " - " + comp["desc"])
        print("      " + c("download " + comp["download"], "gray") + "  " + c("installed " + comp["installed"], "gray"))
    print()


def install(comp):
    print(c("installing " + comp["name"] + " ...", "yellow"))
    r = subprocess.run(comp["cmd"], shell=True)
    if r.returncode != 0:
        print(c("ERROR installing " + comp["name"] + " (code " + str(r.returncode) + ")", "red"))
        return False
    if checkkey(comp["key"]):
        print(c("OK " + comp["name"] + " ready", "green"))
        return True
    print(c("WARN " + comp["name"] + " installed but not detected", "yellow"))
    return True


def runsetup(force=False):
    try:
        sys.stdout.reconfigure(line_buffering=True)
    except Exception:
        pass
    if not force and os.path.exists(MARKER):
        return
    if getattr(sys, "frozen", False):
        pass
    missing = [comp for comp in COMPONENTS if not checkkey(comp["key"])]
    header()
    if not missing:
        print(c("All components are already installed.", "green"))
        markdone()
        return
    print(c("Optional components are missing. Select what to install.", "bold"))
    showlist(missing)

    total = len(missing)
    choice = input(c("Install all (" + str(total) + "), choose one by one (c), or skip (s)? ", "cyan")).strip().lower()

    if choice == "a":
        allsize = " + ".join(comp["download"] for comp in missing)
        print(c("Total download: " + allsize, "yellow"))
        if input(c("Proceed? (y/n) ", "cyan")).strip().lower() == "y":
            for comp in missing:
                install(comp)
        else:
            print(c("Cancelled.", "gray"))
    elif choice == "c":
        for comp in missing:
            ans = input(c("Install " + comp["name"] + " (" + comp["download"] + ")? (y/n) ", "cyan")).strip().lower()
            if ans == "y":
                install(comp)
            else:
                print(c("Skipped " + comp["name"], "gray"))
    else:
        print(c("Skipped all. You can run setup again with --setup.", "gray"))

    markdone()
    print()
    print(c("Setup complete.", "green"))


def markdone():
    try:
        os.makedirs(os.path.dirname(MARKER), exist_ok=True)
        open(MARKER, "w").write("done")
    except Exception:
        pass