#!/usr/bin/env python3
from __future__ import annotations
import os, threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

class H(BaseHTTPRequestHandler):
    def do_GET(self):
        body = b'Jarvis Telegram Bridge: OK\n' if self.path in ('/', '/health', '/status') else b''
        self.send_response(200 if body else 404)
        self.send_header('Content-Type', 'text/plain; charset=utf-8')
        self.send_header('Content-Length', str(len(body)))
        self.end_headers()
        if body: self.wfile.write(body)
    def log_message(self, *a): return

def run_bridge():
    import telegram_bridge
    telegram_bridge.main()

def main():
    threading.Thread(target=run_bridge, daemon=True).start()
    port = int(os.environ.get('PORT','10000'))
    ThreadingHTTPServer(('0.0.0.0', port), H).serve_forever()

if __name__ == '__main__': main()
