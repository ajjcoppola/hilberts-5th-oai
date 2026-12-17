#!/usr/bin/env python3
"""Serve the hilberts-5th-oai v1.0-free-hs-launch bundle over local HTTP so every link, PDF, and MP4 works cleanly."""
import http.server
import os
import socketserver
import sys
from pathlib import Path

PORT = int(sys.argv[1]) if len(sys.argv) > 1 else 8766
os.chdir(Path(__file__).resolve().parent)

class QuietHandler(http.server.SimpleHTTPRequestHandler):
    extensions_map = {
        **http.server.SimpleHTTPRequestHandler.extensions_map,
        ".md": "text/plain; charset=utf-8",
        ".pdf": "application/pdf",
        ".mp4": "video/mp4",
    }

socketserver.TCPServer.allow_reuse_address = True
with socketserver.TCPServer(("127.0.0.1", PORT), QuietHandler) as httpd:
    print(f"Serving hilberts-5th-oai v1.0-free-hs-launch at http://127.0.0.1:{PORT}/", flush=True)
    httpd.serve_forever()
