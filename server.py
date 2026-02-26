from http.server import BaseHTTPRequestHandler, HTTPServer
import urllib.parse
import socket

HOST = "localhost"
PORT = 8000


def check_port(ip, port):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(2)

    try:
        s.connect((ip, int(port)))
        s.close()
        return True
    except:
        return False


class MyServer(BaseHTTPRequestHandler):

    def do_GET(self):
        with open("index.html", "r") as f:
            html = f.read()

        self.send_response(200)
        self.send_header("Content-type", "text/html")
        self.end_headers()
        self.wfile.write(html.encode())

    def do_POST(self):
        content_length = int(self.headers["Content-Length"])
        post_data = self.rfile.read(content_length)
        data = urllib.parse.parse_qs(post_data.decode())

        ip = data["ip"][0]
        port = data["port"][0]

        if check_port(ip, port):
            result = f"Port {port} is OPEN on {ip}"
        else:
            result = f"Port {port} is CLOSED on {ip}"

        with open("index.html", "r") as f:
            html = f.read()

        html = html.replace("{{ result }}", result)

        self.send_response(200)
        self.send_header("Content-type", "text/html")
        self.end_headers()
        self.wfile.write(html.encode())


if __name__ == "__main__":
    server = HTTPServer((HOST, PORT), MyServer)
    print(f"Server running on http://{HOST}:{PORT}")
    server.serve_forever()