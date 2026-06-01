from http.server import HTTPServer, BaseHTTPRequestHandler

class CampusFlowHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-type", "text/html")
        self.end_headers()

        self.wfile.write(bytes("""
        <html>
        <head>
            <title>CampusFlow</title>
        </head>
        <body>
            <h1>Welcome to CampusFlow</h1>
            <p>Your student productivity platform.</p>
        </body>
        </html>
        """, "utf-8"))

server = HTTPServer(("localhost", 8000), CampusFlowHandler)

print("Server running on http://localhost:8000")

server.serve_forever()
