#!/usr/bin/env python3
"""CVForge launcher. Serves index.html (the whole app) on your own machine.

    python cvforge.py                 # then open http://127.0.0.1:8000
    python cvforge.py --host 0.0.0.0  # open it from a phone on the same Wi-Fi

No packages needed (Python 3.8+). You can also just double-click index.html:
the app runs fully inside the browser and works offline.
"""
import argparse, os, webbrowser
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer

a = argparse.ArgumentParser()
a.add_argument("--host", default="127.0.0.1")
a.add_argument("--port", type=int, default=8000)
a.add_argument("--no-open", action="store_true")
o = a.parse_args()
os.chdir(os.path.dirname(os.path.abspath(__file__)))

class H(SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass

url = "http://%s:%d/index.html" % ("127.0.0.1" if o.host == "0.0.0.0" else o.host, o.port)
print("CVForge running at", url, "(Ctrl+C to stop)")
if not o.no_open:
    try: webbrowser.open(url)
    except Exception: pass
try:
    ThreadingHTTPServer((o.host, o.port), H).serve_forever()
except KeyboardInterrupt:
    pass
