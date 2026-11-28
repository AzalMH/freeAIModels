import os
import sys
import json
import base64
from cryptography.fernet import Fernet
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def derivekey(passphrase):
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=32, salt=b"unifiedgateway", iterations=100000)
    return base64.urlsafe_b64encode(kdf.derive(passphrase))


def main():
    if len(sys.argv) < 2:
        print("usage: genclients.py clients.json")
        sys.exit(1)
    src = sys.argv[1]
    data = json.load(open(src))
    raw = os.environ.get("UNIFIEDKEY", "")
    if not raw:
        print("set UNIFIEDKEY env")
        sys.exit(1)
    f = Fernet(derivekey(raw.encode()))
    out = os.path.join(ROOT, "clients.conf.bin")
    open(out, "wb").write(f.encrypt(json.dumps(data).encode()))
    print("wrote", out)


if __name__ == "__main__":
    main()