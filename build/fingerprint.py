import os
import hashlib

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DIRS = ["core", "providers", "engine"]
SKIP = ("__pycache__", ".pyc", ".so", ".pem", "buildinfo.py")


def filehash(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def fingerprint():
    items = []
    for d in DIRS:
        base = os.path.join(ROOT, d)
        for name in sorted(os.listdir(base)):
            p = os.path.join(base, name)
            if os.path.isdir(p):
                for root, dirs, files in os.walk(p):
                    dirs[:] = sorted(x for x in dirs if x not in SKIP)
                    for fn in sorted(files):
                        if fn.endswith(SKIP):
                            continue
                        fp = os.path.join(root, fn)
                        rel = os.path.relpath(fp, ROOT)
                        items.append(rel + ":" + filehash(fp))
            else:
                if name.endswith(SKIP):
                    continue
                rel = os.path.relpath(p, ROOT)
                items.append(rel + ":" + filehash(p))
    items.sort()
    h = hashlib.sha256()
    for it in items:
        h.update(it.encode())
    return h.hexdigest()


if __name__ == "__main__":
    print(fingerprint())