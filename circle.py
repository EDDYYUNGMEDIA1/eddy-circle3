import traceback

try:
    from circle import app
    app.run(host="127.0.0.1", port=5000, debug=False)
except BaseException:
    error = traceback.format_exc()
    print(error)

    from http.server import BaseHTTPRequestHandler, HTTPServer

    class Show(BaseHTTPRequestHandler):
        def do_GET(self):
            self.send_response(200)
            self.send_header("Content-Type", "text/plain; charset=utf-8")
            self.end_headers()
            self.wfile.write(error.encode())

    HTTPServer(("127.0.0.1", 5000), Show).serve_forever()
