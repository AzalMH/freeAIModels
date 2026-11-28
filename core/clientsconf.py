import os
import json
import base64
from cryptography.fernet import Fernet
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC

CONFNAME = "clients.conf.bin"
KEYNAME = ".key"


def getkey():
    k = os.environ.get("UNIFIEDKEY", "")
    if k:
        return k.encode()
    p = os.path.join(os.path.dirname(os.path.dirname(__file__)), KEYNAME)
    if os.path.exists(p):
        return open(p, "rb").read().strip()
    return b""


def derivekey(passphrase):
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=32, salt=b"unifiedgateway", iterations=100000)
    return base64.urlsafe_b64encode(kdf.derive(passphrase))


def loadclients():
    raw = getkey()
    if not raw:
        return {}
    path = os.path.join(os.path.dirname(os.path.dirname(__file__)), CONFNAME)
    if not os.path.exists(path):
        return {}
    try:
        data = open(path, "rb").read()
        f = Fernet(derivekey(raw))
        return json.loads(f.decrypt(data).decode())
    except Exception:
        return {}