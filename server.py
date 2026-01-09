#!/usr/bin/env python3
"""
Law Firm Website - Local Development Server

This script starts a simple HTTP server to run the law firm website locally.
Perfect for development and testing purposes.

Usage:
    python server.py [port]

Default port: 8000

Example:
    python server.py 8080
"""

import http.server
import socketserver
import sys
import os
import webbrowser
from pathlib import Path

# Default configuration
DEFAULT_PORT = 8000
DIRECTORY = Path(__file__).parent

class CustomHTTPRequestHandler(http.server.SimpleHTTPRequestHandler):
    """Custom request handler with better error messages and logging"""
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(DIRECTORY), **kwargs)
    
    def log_message(self, format, *args):
        """Custom log format with colors"""
        print(f"[{self.log_date_time_string()}] {format % args}")
    
    def end_headers(self):
        """Add custom headers for better development experience"""
        self.send_header('Cache-Control', 'no-store, no-cache, must-revalidate')
        self.send_header('Expires', '0')
        super().end_headers()


def find_available_port(start_port, max_attempts=10):
    """Find an available port starting from start_port"""
    port = start_port
    for _ in range(max_attempts):
        try:
            with socketserver.TCPServer(("", port), None) as s:
                return port
        except OSError:
            port += 1
    return None


def main():
    """Main function to start the development server"""
    
    # Get port from command line argument or use default
    port = DEFAULT_PORT
    if len(sys.argv) > 1:
        try:
            port = int(sys.argv[1])
        except ValueError:
            print(f"Invalid port number: {sys.argv[1]}")
            print(f"Using default port: {DEFAULT_PORT}")
            port = DEFAULT_PORT
    
    # Find available port if the specified one is busy
    available_port = find_available_port(port)
    if available_port is None:
        print(f"❌ Could not find an available port starting from {port}")
        sys.exit(1)
    
    if available_port != port:
        print(f"⚠️  Port {port} is busy, using port {available_port} instead")
    
    port = available_port
    
    # Create server
    handler = CustomHTTPRequestHandler
    
    try:
        with socketserver.TCPServer(("", port), handler) as httpd:
            server_url = f"http://localhost:{port}"
            
            # Print startup information
            print("\n" + "="*60)
            print("🏛️  Law Firm Website - Development Server")
            print("="*60)
            print(f"📁 Serving files from: {DIRECTORY}")
            print(f"🌐 Server running at: {server_url}")
            print("="*60)
            print("\n💡 Tips:")
            print("   - Press Ctrl+C to stop the server")
            print("   - Edit HTML/CSS/JS files and refresh browser to see changes")
            print("   - The browser should open automatically")
            print("\n" + "="*60 + "\n")
            
            # Try to open browser automatically
            try:
                webbrowser.open(server_url)
                print("✅ Browser opened automatically")
            except Exception as e:
                print(f"⚠️  Could not open browser automatically: {e}")
                print(f"   Please open {server_url} manually in your browser")
            
            print("\n🚀 Server is running... (press Ctrl+C to stop)\n")
            
            # Start serving
            httpd.serve_forever()
            
    except KeyboardInterrupt:
        print("\n\n👋 Shutting down server...")
        print("✅ Server stopped successfully\n")
        sys.exit(0)
    except Exception as e:
        print(f"\n❌ Error starting server: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
