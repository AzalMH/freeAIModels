AUTHORBANNER = "BY: @S5BB5 \U0001F53B\n\u2796\u2796\u2796\u2796\u2796\u2796\u2796\u2796\u2796\nChannel\U0001F539: @ABYWQ"

AUTHORBANNER2 = "BY: @S5BB5 \U0001F53B\n\u2796\u2796\u2796\u2796\u2796\u2796\u2796\u2796\u2796\nChannel\U0001F539: @ABYWQ"

EXPECTED = "S5BB5"


def printbanner():
    print(AUTHORBANNER)
    print(AUTHORBANNER2)


def verify():
    try:
        if EXPECTED not in AUTHORBANNER:
            print("WARN watermark missing")
    except Exception:
        pass


def getbanner():
    return AUTHORBANNER