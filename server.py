from http.server import HTTPServer, BaseHTTPRequestHandler

class MatchaHandler(BaseHTTPRequestHandler):

    def do_GET(self):

        print("Someone requested:", self.path)

        if self.path == "/":
            response = "<h1>Welcome to Matcha!</h1>"

        elif self.path == "/profiles":
            response = "<h1>Profiles page</h1>"

        else:
            response = "<h1>404 - Page not found</h1>"

        self.send_response(200)
        self.send_header("Content-type", "text/html")
        self.end_headers()

        self.wfile.write(response.encode())


server = HTTPServer(("localhost", 8000), MatchaHandler)
print("Matcha server is running...")
server.serve_forever()