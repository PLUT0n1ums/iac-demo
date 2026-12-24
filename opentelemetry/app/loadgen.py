import time, urllib.request
while True:
    for path in ("/", "/order"):
        try:
            urllib.request.urlopen("http://app:8000" + path, timeout=5)
        except Exception:
            pass
    time.sleep(1)
