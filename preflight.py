import os
import sys
import shutil
import subprocess
import socket

CHROMEGLOB = "/root/.agent-browser/browsers/chrome-*/chrome"
VENV = "/tmp/llm4free/venv"
LIBS = ["fastapi", "uvicorn", "primp", "cryptography", "litprinter"]


def ok(name, val, fix=""):
    mark = "OK" if val else "FAIL"
    print(mark, name)
    if not val and fix:
        print("FIX", fix)
    return val


def checktor():
    try:
        s = socket.create_connection(("127.0.0.1", 9150), timeout=3)
        s.close()
        return True
    except Exception:
        return False


def checkchrome():
    import glob
    return bool(glob.glob(CHROMEGLOB))


def checknode():
    return shutil.which("node") is not None and shutil.which("agent-browser") is not None


def checkvenv():
    py = os.path.join(VENV, "bin", "python")
    if not os.path.exists(py):
        return False
    for lib in LIBS:
        r = subprocess.run([py, "-c", "import " + lib], capture_output=True)
        if r.returncode != 0:
            print("MISSINGLIB", lib)
            return False
    return True


def main():
    results = []
    results.append(ok("tor", checktor(), "docker start tor-socks-proxy"))
    results.append(ok("chrome", checkchrome(), "agent-browser install"))
    results.append(ok("node", checknode(), "install node + agent-browser"))
    results.append(ok("venv", checkvenv(), "pip install fastapi uvicorn primp curl_cffi cryptography litprinter"))
    if all(results):
        print("PREFLIGHT OK")
        sys.exit(0)
    print("PREFLIGHT FAILED")
    sys.exit(1)


if __name__ == "__main__":
    main()