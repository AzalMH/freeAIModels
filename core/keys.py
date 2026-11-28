import hmac


def checkauth(req, key):
    if not key:
        return True
    q = req.query_params.get("key") or req.query_params.get("apikey") or ""
    if q and hmac.compare_digest(q, key):
        return True
    auth = req.headers.get("authorization", "")
    if auth.startswith("Bearer ") and hmac.compare_digest(auth[7:], key):
        return True
    return False