import json, os, sys
from http.server import BaseHTTPRequestHandler

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from kb_assistant import answer


class handler(BaseHTTPRequestHandler):
    def _send(self, code, payload):
        body = json.dumps(payload).encode()
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(body)

    def do_POST(self):
        try:
            n = int(self.headers.get("Content-Length", 0))
            question = json.loads(self.rfile.read(n) or b"{}").get("question", "").strip()
            if not question or len(question) > 500:
                return self._send(400, {"error": "Question must be 1-500 characters."})
            self._send(200, answer(question))
                except Exception:
                    import traceback
                    traceback.print_exc()
                    self._send(500, {"error": "Something went wrong. Please raise a ticket."})
