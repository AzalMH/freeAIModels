import os
import sys
import glob
import socket
import shutil
import subprocess

CHROMEGLOB = "/root/.agent-browser/browsers/chrome-*/chrome"
VENV = "/tmp/llm4free/venv"
LIBS = ["fastapi", "uvicorn", "primp", "cryptography", "litprinter"]


def askinstall(name, cmd):
    ans = input("install " + name + "? (y/n) ").strip().lower()
    if ans != "y":
        print("skip " + name)
        return False
    print("installing " + name + " ...")
    r = subprocess.run(cmd, shell=True)
    if r.returncode != 0:
        print("ERROR installing " + name + " (code " + str(r.returncode) + ")")
        return False
    print("OK installed " + name)
    return True


def checktor():
    try:
        s = socket.create_connection(("127.0.0.1", 9150), timeout=3)
        s.close()
        return True
    except Exception:
        return False


def checkchrome():
    return bool(glob.glob(CHROMEGLOB))


def checknode():
    return shutil.which("node") is not None and shutil.which("agent-browser") is not None


def checkpython():
    return shutil.which("python3") is not None


def checkvenv():
    py = os.path.join(VENV, "bin", "python")
    if not os.path.exists(py):
        return False
    for lib in LIBS:
        r = subprocess.run([py, "-c", "import " + lib], capture_output=True)
        if r.returncode != 0:
            print("missing lib " + lib)
            return False
    return True


def main():
    if not checkpython():
        askinstall("python3", "apt-get update && apt-get install -y python3 python3-pip python3-venv")

    if not checkvenv():
        askinstall("venv libs", VENV + "/bin/pip install " + " ".join(LIBS))

    if not checknode():
        askinstall("node and agent-browser", "apt-get install -y nodejs npm && npm install -g agent-browser")

    if not checkchrome():
        askinstall("chrome", "agent-browser install")

    if not checktor():
        askinstall("tor", "docker start tor-socks-proxy || docker run -d --name tor-socks-proxy -p 9150:9150 dperson/torproxy")

    print("--- final check ---")
    print("python", checkpython())
    print("venv", checkvenv())
    print("node", checknode())
    print("chrome", checkchrome())
    print("tor", checktor())


if __name__ == "__main__":
    main()