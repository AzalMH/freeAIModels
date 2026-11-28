import os
import sys
import hashlib

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def sha(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def main():
    out = os.path.join(ROOT, "SHA256SUMS")
    lines = []
    for name in sorted(os.listdir(ROOT)):
        p = os.path.join(ROOT, name)
        if os.path.isfile(p) and name not in ("SHA256SUMS",):
            lines.append(sha(p) + "  " + name)
    open(out, "w").write("\n".join(lines) + "\n")
    print("wrote", out, len(lines), "entries")


if __name__ == "__main__":
    main()