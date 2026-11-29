import os
import sys
import subprocess

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "build"))
from fingerprint import fingerprint


def main():
    fp = fingerprint()
    info = os.path.join(ROOT, "core", "buildinfo.py")
    open(info, "w").write("SOURCEHASH = " + repr(fp) + "\n")
    print("source fingerprint", fp)

    sep = " "
    cmd = [
        sys.executable, "-m", "PyInstaller",
        "--onefile", "--noconfirm", "--clean",
        "--name", "unifiedgateway",
        "--collect-all", "engine",
        "--collect-all", "litprinter",
        "--hidden-import", "primp",
        "--hidden-import", "curl_cffi",
        os.path.join(ROOT, "core", "server.py"),
    ]
    r = subprocess.run(cmd, cwd=ROOT)
    print("pyinstaller rc", r.returncode)
    if r.returncode == 0:
        print("binary at", os.path.join(ROOT, "dist", "unifiedgateway"))


if __name__ == "__main__":
    main()