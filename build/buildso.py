import os
import sys
import subprocess

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def main():
    try:
        import Cython
    except Exception:
        print("SKIP cython not installed")
        return
    src = os.path.join(ROOT, "core", "clientsconf.py")
    setup = os.path.join(ROOT, "build", "setupso.py")
    r = subprocess.run([sys.executable, setup, "build_ext", "--inplace"], cwd=os.path.join(ROOT, "core"))
    print("buildso rc", r.returncode)


if __name__ == "__main__":
    main()