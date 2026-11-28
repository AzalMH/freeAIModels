def sanitizeerror(text):
    low = (text or "").lower()
    if not low:
        return "upstream error"
    if "channel_not_found" in low or "no suitable channel" in low:
        return "model unavailable"
    return "upstream error"


def sanitizeexc(exc):
    return "internal server error"


def sanitizedetail(detail):
    return "http error occurred"