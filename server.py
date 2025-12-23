#!/usr/bin/env python3
import http.server
import socketserver
import os

PORT = 56767
DIRECTORY = os.path.dirname(os.path.abspath(__file__))

class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=DIRECTORY, **kwargs)
    
    def log_message(self, format, *args):
        print(f"[{self.address_string()}] {format % args}")

os.chdir(DIRECTORY)

with socketserver.TCPServer(("127.0.0.1", PORT), Handler) as httpd:
    print(f"╔═══════════════════════════════════════════════╗")
    print(f"║  CatFun Server - Dark Web Museum Active      ║")
    print(f"╚═══════════════════════════════════════════════╝")
    print(f"\n🌐 Server running at: http://127.0.0.1:{PORT}")
    print(f"📁 Serving directory: {DIRECTORY}")
    print(f"\n⚠️  Press Ctrl+C to stop\n")
    
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\n\n🛑 Server stopped. The cats are disappointed.")
