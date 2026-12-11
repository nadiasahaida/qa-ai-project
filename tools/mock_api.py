"""Локальний мок JSONPlaceholder для офлайн-запуску API-тестів і CI.

Запуск: python tools/mock_api.py [порт]  (за замовчуванням 8800)
"""
import json
import sys
from http.server import BaseHTTPRequestHandler, HTTPServer

POSTS = {i: {"userId": (i - 1) // 10 + 1, "id": i,
             "title": f"post title {i}", "body": f"post body {i}"}
         for i in range(1, 101)}
USERS = {i: {"id": i, "name": f"User {i}", "email": f"user{i}@example.com"}
         for i in range(1, 11)}
STATE = {"next_id": 101}


class Handler(BaseHTTPRequestHandler):
    def _send(self, code, payload):
        body = json.dumps(payload).encode()
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def _read(self):
        length = int(self.headers.get("Content-Length", 0))
        return json.loads(self.rfile.read(length) or b"{}")

    def do_GET(self):
        parts = self.path.split("?")[0].strip("/").split("/")
        table = {"posts": POSTS, "users": USERS}.get(parts[0])
        if table is None:
            return self._send(404, {})
        if len(parts) == 1:
            return self._send(200, list(table.values()))
        key = int(parts[1]) if parts[1].isdigit() else -1
        if key in table:
            return self._send(200, table[key])
        return self._send(404, {})

    def do_POST(self):
        data = self._read()
        data["id"] = STATE["next_id"]
        STATE["next_id"] += 1
        self._send(201, data)

    def do_PUT(self):
        key = int(self.path.rstrip("/").split("/")[-1])
        if key not in POSTS:
            return self._send(404, {})
        self._send(200, {**self._read(), "id": key})

    def do_DELETE(self):
        self._send(200, {})

    def log_message(self, *args):
        pass


if __name__ == "__main__":
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 8800
    HTTPServer(("127.0.0.1", port), Handler).serve_forever()
