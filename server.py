#!/usr/bin/env python3
from http.server import HTTPServer, SimpleHTTPRequestHandler
import os

class CORSRequestHandler(SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header('Cross-Origin-Opener-Policy', 'same-origin')
        self.send_header('Cross-Origin-Embedder-Policy', 'require-corp')
        self.send_header('Cross-Origin-Resource-Policy', 'cross-origin')
        self.send_header('Cache-Control', 'no-cache')
        super().end_headers()

if __name__ == '__main__':
    port = 8001
    
    # Show current directory and files
    current_dir = os.getcwd()
    print(f"""
╔════════════════════════════════════════════╗
║  🚀 ONNX Runtime Web Server                ║
║  📡 http://localhost:{port}                 ║
║  ✅ COOP/COEP enabled                      ║
╚════════════════════════════════════════════╝

📁 Serving from: {current_dir}

📄 Available files:
""")
    
    # List HTML and ONNX files
    for file in os.listdir('.'):
        if file.endswith(('.html', '.onnx')):
            size = os.path.getsize(file) / (1024 * 1024)
            print(f"  • {file} ({size:.2f} MB)")
    
    print(f"\n🌐 Try: http://localhost:{port}/index.html\n")
    
    httpd = HTTPServer(('', port), CORSRequestHandler)
    
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\n\n👋 Shutting down...")