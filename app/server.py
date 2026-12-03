
import json
import os
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

PORT = int(os.environ.get("PORT", "8094"))
MESSAGE = os.environ.get("APP_MESSAGE", "readings service is running")


class Handler(BaseHTTPRequestHandler):
    def _json(self, payload, status=200):
        body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        if self.path == "/healthz":
            return self._json({"status": "ok", "service": "readings"})
        if self.path == "/readings":
            return self._json({
                "service": "readings",
                "status": "ok",
                "message": MESSAGE,
                "readings": [
                    {"sensor": "temperature", "value": 100, "unit": "тугрик"},
                    {"sensor": "humidity", "value": 45, "unit": "%"},
                    {"sensor": "power", "value": 0.82, "unit": "kW"}
                ]
            })
        return self._json({"error": "not found", "path": self.path}, 404)

    def log_message(self, fmt, *args):
        print("%s - %s" % (self.address_string(), fmt % args), flush=True)


if __name__ == "__main__":
    print(f"Starting readings on :{PORT}", flush=True)
    ThreadingHTTPServer(("0.0.0.0", PORT), Handler).serve_forever()
