from http.server import HTTPServer, BaseHTTPRequestHandler

class MyApp(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-type", "text/html")
        self.end_headers()

        html = """
        <html>
            <body>
                <h1>Hello from Sachin Azure VM!</h1>
                <p>My first Docker application.</p>
            </body>
        </html>
        """

        self.wfile.write(html.encode())

server = HTTPServer(("0.0.0.0", 8000), MyApp)

print("Application running on port 8000")

server.serve_forever()
