#!/usr/bin/env python3
"""
Panopticon Privacy Law Website - Local Development Server

Simple HTTP server to run the website locally.

Usage:
    python server.py [port]

Default port: 8000
"""

import http.server
import socketserver
import sys
import os
from pathlib import Path

# Configuration
DEFAULT_PORT = 8000
DIRECTORY = Path(__file__).parent

class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(DIRECTORY), **kwargs)
    
    def end_headers(self):
        # Disable caching for development
        self.send_header('Cache-Control', 'no-store, no-cache, must-revalidate')
        self.send_header('Expires', '0')
        super().end_headers()

def main():
    # Get port from environment variable (Heroku) or command line or use default
    port = int(os.environ.get('PORT', DEFAULT_PORT))
    
    # Allow command line override
    if len(sys.argv) > 1:
        try:
            port = int(sys.argv[1])
        except ValueError:
            print(f"Invalid port, using: {port}")
    
    # Determine host: 0.0.0.0 for Heroku (when PORT env var exists), 127.0.0.1 for local
    host = "0.0.0.0" if os.environ.get('PORT') else "127.0.0.1"
    
    try:
        with socketserver.TCPServer((host, port), Handler) as httpd:
            print("\n" + "="*60)
            print("Panopticon Privacy Law - Server")
            print("="*60)
            print(f"Server running at: http://{host}:{port}")
            print(f"Serving files from: {DIRECTORY}")
            print("\nPress Ctrl+C to stop the server")
            print("="*60 + "\n")
            
            httpd.serve_forever()
            
    except KeyboardInterrupt:
        print("\n\nServer stopped.")
        sys.exit(0)
    except OSError as e:
        if "Address already in use" in str(e):
            print(f"\nError: Port {port} is already in use.")
            print(f"Try a different port: python server.py 8080")
        else:
            print(f"\nError: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
