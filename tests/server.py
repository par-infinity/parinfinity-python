"""A local stand-in for the API (127.0.0.1): the tests never reach the real one."""
import hashlib, hmac, json, threading, time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

KEY = "test-key"


class Server:
    def __init__(self):
        self.answers, self.calls = [], []
        outer = self

        class H(BaseHTTPRequestHandler):
            def _do(self):
                body = self.rfile.read(int(self.headers.get("Content-Length") or 0))
                outer.calls.append((self.command, self.path, dict(self.headers), body))
                a = outer.answers.pop(0) if len(outer.answers) > 1 else outer.answers[0]
                if a.get("delay"): time.sleep(a["delay"])
                raw = a["raw"] if "raw" in a else json.dumps(a.get("json", {})).encode()
                if a.get("drop"): self.connection.close(); return
                self.send_response(a.get("status", 200))
                self.send_header("Content-Type", a.get("type", "application/json"))
                self.send_header("Content-Length", str(len(raw)))
                sig = a.get("signature", hmac.new(KEY.encode(), raw, hashlib.sha256).hexdigest())
                if sig: self.send_header("X-Signature-SHA256", sig)
                for k, v in a.get("headers", {}).items(): self.send_header(k, v)
                self.end_headers(); self.wfile.write(raw)
            do_GET = do_POST = do_PATCH = do_DELETE = _do
            def log_message(self, *a): pass

        self.http = ThreadingHTTPServer(("127.0.0.1", 0), H)
        self.http.daemon_threads = True
        self.url = "http://127.0.0.1:%d/api/v1" % self.http.server_port
        threading.Thread(target=self.http.serve_forever, args=(0.02,), daemon=True).start()

    def close(self):
        self.http.shutdown(); self.http.server_close()
