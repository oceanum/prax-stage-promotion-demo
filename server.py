"""Minimal HTTP demo server for PRAX stage promotion tutorial.

Serves a simple HTML page showing app version, environment, and request count.
The feature/verbose-logging branch adds DEBUG-level request logging.
"""

import http.server
import os
import json
import sys

VERSION = os.environ.get("APP_VERSION", "0.0.0")
ENVIRONMENT = os.environ.get("APP_ENV", "unknown")
DEBUG = os.environ.get("DEBUG", "").lower() in ("1", "true", "yes")
PORT = int(os.environ.get("PORT", "8080"))


class DemoHandler(http.server.BaseHTTPRequestHandler):
    request_count = 0

    def log_request_details(self):
        if DEBUG:
            print(
                f"[DEBUG] {self.command} {self.path} "
                f"from {self.client_address[0]}:{self.client_address[1]} "
                f"(request #{DemoHandler.request_count})",
                flush=True,
            )

    def do_GET(self):
        DemoHandler.request_count += 1
        self.log_request_details()

        if self.path == "/healthz":
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            self.wfile.write(json.dumps({
                "status": "ok",
                "version": VERSION,
                "environment": ENVIRONMENT,
                "debug": DEBUG,
            }).encode())
            return

        if self.path == "/version":
            self.send_response(200)
            self.send_header("Content-Type", "text/plain")
            self.end_headers()
            self.wfile.write(f"{VERSION}\n".encode())
            return

        self.send_response(200)
        self.send_header("Content-Type", "text/html")
        self.end_headers()
        self.wfile.write(f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>PRAX Stage Demo</title>
    <style>
        body {{
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
            max-width: 600px;
            margin: 60px auto;
            padding: 0 20px;
            background: #f5f5f5;
            color: #333;
        }}
        .card {{
            background: white;
            border-radius: 8px;
            padding: 30px;
            box-shadow: 0 2px 8px rgba(0,0,0,0.1);
        }}
        h1 {{ margin-top: 0; color: #1a73e8; }}
        .env-badge {{
            display: inline-block;
            padding: 4px 12px;
            border-radius: 12px;
            font-size: 0.8em;
            font-weight: 600;
            text-transform: uppercase;
        }}
        .env-dev {{ background: #e3f2fd; color: #1565c0; }}
        .env-staging {{ background: #fff3e0; color: #e65100; }}
        .env-prod {{ background: #e8f5e9; color: #2e7d32; }}
        .meta {{ margin-top: 20px; color: #666; font-size: 0.9em; }}
    </style>
</head>
<body>
    <div class="card">
        <h1>🦐 PRAX Stage Demo</h1>""" + ("""
        <div style="background: #fff3e0; border: 1px solid #ff9800; border-radius: 4px; padding: 8px 12px; margin-bottom: 16px; font-size: 0.85em;">
            ⚠️ DEBUG MODE — verbose logging enabled
        </div>""" if DEBUG else "") + f"""
        <p>Welcome! This app is running in
            <span class="env-badge env-{ENVIRONMENT}">{ENVIRONMENT}</span>.
        </p>
        <p class="meta">
            Version: {VERSION}<br>
            Request #{DemoHandler.request_count}
        </p>
        <p style="margin-top: 20px; font-size: 0.85em; color: #999;">
            Endpoints: <a href="/healthz">/healthz</a> | <a href="/version">/version</a>
        </p>
    </div>
</body>
</html>
""".encode())


if __name__ == "__main__":
    server = http.server.HTTPServer(("0.0.0.0", PORT), DemoHandler)
    print(f"[INFO] PRAX Demo v{VERSION} starting on port {PORT} (env={ENVIRONMENT})", flush=True)
    request_count = 0
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\n[INFO] Shutting down", flush=True)
        server.server_close()
