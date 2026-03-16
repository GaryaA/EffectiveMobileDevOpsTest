from http.server import HTTPServer, BaseHTTPRequestHandler, os

class CustomHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == '/':
            self.send_response(200)
            self.send_header('Content-type', 'text/plain; charset=utf-8')
            self.end_headers()
            self.wfile.write(b'Hello from Effective Mobile!')
        else:
            self.send_error(404, 'Not Found')

def run_server(host='0.0.0.0', port=None):
    if port is None:
        port = int(os.getenv('PORT', 8080))
    server_address = (host, port)
    httpd = HTTPServer(server_address, CustomHandler)
    print(f'Server running on http://{host}:{port}/')
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print('\nServer stopped.')

if __name__ == '__main__':
    run_server()
