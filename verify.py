import os
import sys
import hashlib

ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ROOT, "build"))
from fingerprint import fingerprint


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def main():
    src = fingerprint()
    print("source fingerprint   ", src)

    expected = None
    pub = os.path.join(ROOT, "SOURCEHASH")
    if os.path.exists(pub):
        expected = open(pub).read().strip()
        print("published SOURCEHASH ", expected)

    info = os.path.join(ROOT, "core", "buildinfo.py")
    if os.path.exists(info):
        ns = {}
        exec(open(info).read(), ns)
        embedded = ns.get("SOURCEHASH")
        print("embedded in binary   ", embedded)
        if embedded != src:
            print("FAIL embedded fingerprint does not match source")
            sys.exit(1)

    if expected and expected != src:
        print("FAIL source does not match published SOURCEHASH")
        sys.exit(1)

    binary = os.path.join(ROOT, "dist", "unifiedgateway")
    if os.path.exists(binary):
        print("binary sha256        ", sha256(binary))

    print("OK source matches")


if __name__ == "__main__":
    main()