#!/usr/bin/env python3
"""
Simple HTTP Server for SR Store Frontend
This serves the HTML files to avoid CORS issues.
"""

import http.server
import socketserver
import webbrowser
import threading
import time
import os

class CustomHTTPRequestHandler(http.server.SimpleHTTPRequestHandler):
    def end_headers(self):
        # Add CORS headers
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, PUT, DELETE, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type, Authorization')
        super().end_headers()
    
    def do_OPTIONS(self):
        self.send_response(200)
        self.end_headers()
    
    def do_GET(self):
        # Redirect root path to products.html
        if self.path == '/' or self.path == '':
            self.send_response(302)
            self.send_header('Location', '/products.html')
            self.end_headers()
            return
        
        # Handle all other requests normally
        super().do_GET()

def start_file_server(port=8000):
    """Start the file server"""
    try:
        with socketserver.TCPServer(("", port), CustomHTTPRequestHandler) as httpd:
            print(f"✅ File server started at http://localhost:{port}")
            print(f"📁 Serving files from: {os.getcwd()}")
            print("🌐 Available pages:")
            print(f"   • http://localhost:{port}/ - Products catalog (DEFAULT)")
            print(f"   • http://localhost:{port}/products.html - Products catalog")
            print(f"   • http://localhost:{port}/login.html - Login page")
            print(f"   • http://localhost:{port}/index.html - Welcome page")
            print(f"   • http://localhost:{port}/admin_dashboard.html - Admin dashboard")
            print("\n⚠️  Make sure the Flask API server is also running on port 5000!")
            print("   Run 'python app.py' in another terminal or use start_server.bat")
            print("\n🛑 Press Ctrl+C to stop the server")
            print("="*60)
            
            # Auto-open browser after a short delay
            def open_browser():
                time.sleep(2)
                webbrowser.open(f'http://localhost:{port}/products.html')
            
            threading.Thread(target=open_browser, daemon=True).start()
            
            httpd.serve_forever()
    except KeyboardInterrupt:
        print("\n🛑 File server stopped")
    except OSError as e:
        if "Address already in use" in str(e):
            print(f"❌ Port {port} is already in use. Trying port {port + 1}...")
            start_file_server(port + 1)
        else:
            print(f"❌ Error starting server: {e}")

if __name__ == '__main__':
    print("🌐 SR Store File Server")
    print("="*30)
    start_file_server()