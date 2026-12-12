"""Serves the UI and the trained model. Put index.html + server.py in the jobguard folder, then: python server.py
Open http://localhost:8000  (no extra packages needed)."""
import json, os
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
os.chdir(os.path.dirname(os.path.abspath(__file__)))
from predict import assess

class H(BaseHTTPRequestHandler):
    def _send(self, code, body, ctype):
        self.send_response(code); self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(body))); self.end_headers(); self.wfile.write(body)
    def do_GET(self):
        if self.path in ("/", "/index.html"):
            self._send(200, open("index.html", "rb").read(), "text/html; charset=utf-8")
        else: self._send(404, b"not found", "text/plain")
    def do_POST(self):
        if self.path != "/api/analyze": return self._send(404, b"{}", "application/json")
        n = int(self.headers.get("Content-Length", 0))
        text = json.loads(self.rfile.read(n) or b"{}").get("text", "")[:20000]
        self._send(200, json.dumps(assess(text)).encode(), "application/json")
    def log_message(self, *a): pass

if __name__ == "__main__":
    print("JobGuard running at http://localhost:8000"); ThreadingHTTPServer(("", 8000), H).serve_forever()
