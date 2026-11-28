import subprocess
import time

SOCKSPROXY = "socks5://127.0.0.1:9150"
MAXRETRY = 4


def rotate():
    try:
        subprocess.run(["docker", "restart", "tor-socks-proxy"], timeout=60, capture_output=True)
        time.sleep(3)
        return True
    except Exception:
        return False


def proxies():
    return {"http": SOCKSPROXY, "https": SOCKSPROXY}


def shouldrotate(status):
    return status in (403, 402, 429)