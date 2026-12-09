#!/usr/bin/env python3
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from pathlib import Path
import os, webbrowser
ROOT = Path(__file__).resolve().parent
os.chdir(ROOT)
HOST, PORT = '127.0.0.1', 8000
url = f'http://{HOST}:{PORT}/'
print('HSS COMBAT 3D running at', url)
print('Keep this terminal open. Press Ctrl+C to stop.')
try:
    webbrowser.open(url)
except Exception:
    pass
ThreadingHTTPServer((HOST, PORT), SimpleHTTPRequestHandler).serve_forever()
