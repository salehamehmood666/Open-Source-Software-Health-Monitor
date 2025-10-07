#!/usr/bin/env python3
"""
Simple test to verify your browser can access localhost
"""

import http.server
import socketserver
import webbrowser
import time
from threading import Timer

PORT = 8888

html_content = """
<!DOCTYPE html>
<html>
<head>
    <title>Browser Test - SUCCESS!</title>
    <style>
        body {
            font-family: Arial, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            display: flex;
            justify-content: center;
            align-items: center;
            height: 100vh;
            margin: 0;
        }
        .container {
            background: white;
            padding: 50px;
            border-radius: 20px;
            box-shadow: 0 10px 50px rgba(0,0,0,0.3);
            text-align: center;
            max-width: 600px;
        }
        h1 {
            color: #28a745;
            font-size: 48px;
            margin: 0;
        }
        .checkmark {
            font-size: 80px;
            color: #28a745;
            margin: 20px 0;
        }
        p {
            color: #666;
            font-size: 18px;
            line-height: 1.6;
        }
        .next-steps {
            background: #f8f9fa;
            padding: 20px;
            border-radius: 10px;
            margin-top: 20px;
        }
        .next-steps h2 {
            color: #667eea;
            font-size: 24px;
        }
        code {
            background: #e9ecef;
            padding: 5px 10px;
            border-radius: 5px;
            font-family: monospace;
        }
    </style>
</head>
<body>
    <div class="container">
        <div class="checkmark">✅</div>
        <h1>SUCCESS!</h1>
        <p><strong>Your browser CAN access localhost!</strong></p>
        <p>If you can see this page, your browser and network are working correctly.</p>
        
        <div class="next-steps">
            <h2>Next Step:</h2>
            <p>Go back to your terminal and press <strong>Ctrl+C</strong> to stop this test.</p>
            <p>Then run the Streamlit app with:</p>
            <p><code>./START_HERE.sh</code></p>
        </div>
    </div>
</body>
</html>
"""

class MyHandler(http.server.SimpleHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header('Content-type', 'text/html')
        self.end_headers()
        self.wfile.write(html_content.encode())
    
    def log_message(self, format, *args):
        pass  # Suppress logs

def open_browser():
    webbrowser.open(f'http://localhost:{PORT}')

print("=" * 60)
print("  BROWSER TEST")
print("=" * 60)
print()
print(f"✅ Starting test server on port {PORT}...")
print()
print(f"🌐 Opening browser to: http://localhost:{PORT}")
print()
print("   If you see a green checkmark and 'SUCCESS!' message,")
print("   your browser is working correctly!")
print()
print("🛑 Press Ctrl+C to stop this test")
print()
print("=" * 60)
print()

# Open browser after 2 seconds
Timer(2, open_browser).start()

# Start server
with socketserver.TCPServer(("", PORT), MyHandler) as httpd:
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\n\n✅ Test complete! Your browser works with localhost.")
        print("   Now you can run the Streamlit app.\n")

