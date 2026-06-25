from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import urlparse
import json
import os

ROOT_DIR = os.path.dirname(os.path.abspath(__file__))


class SiteHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        parsed = urlparse(self.path)
        path = parsed.path

        if path in ("/", "/index", "/index.html"):
            self.serve_html("index.html")
            return

        if path.startswith("/page/"):
            page_name = path[len("/page/"):].strip("/")
            if not page_name:
                self.serve_html("index.html")
                return
            if not page_name.endswith(".html"):
                page_name += ".html"
            self.serve_html(page_name)
            return

        if path.startswith("/api/"):
            self.handle_api(path)
            return

        if path.startswith("/"):
            relative_path = path.lstrip("/")
            file_path = os.path.join(ROOT_DIR, relative_path)
            if os.path.isfile(file_path):
                self.serve_file(file_path)
                return

        self.send_json({"message": "Not found"}, status=404)

    def handle_api(self, path):
        if path == "/api/company":
            self.send_json({
                "name": "SADEWIN SOLUTIONS LIMITED",
                "email": "SADEWINLIMITED7@GMAIL.COM",
                "tagline": "Helping clients find, secure, and register land and property in Kenya.",
                "location": "Bungoma, Bungoma South, Moi Avenue Street, Beadon House",
                "postal_address": "P.O. Box 000, 50102 - Mumias",
                "services": [
                    {
                        "title": "Property & Land Solutions",
                        "description": "Assistance in finding and securing land and property opportunities across Kenya."
                    },
                    {
                        "title": "Property Registration",
                        "description": "Professional support for registering properties and ensuring legal ownership processes are handled properly."
                    },
                    {
                        "title": "Western Region & Nationwide Coverage",
                        "description": "Serving clients in the Western Region and across Kenya with dependable property guidance."
                    }
                ]
            })
            return

        if path == "/api/services":
            self.send_json([
                {
                    "title": "Property & Land Solutions",
                    "description": "Assistance in finding and securing land and property opportunities across Kenya."
                },
                {
                    "title": "Property Registration",
                    "description": "Professional support for registering properties and ensuring legal ownership processes are handled properly."
                },
                {
                    "title": "Western Region & Nationwide Coverage",
                    "description": "Serving clients in the Western Region and across Kenya with dependable property guidance."
                }
            ])
            return

        if path == "/api/lands":
            self.send_json([
                {"title": "Uasin Gishu", "details": "100 acres around Matunda, Kiminini."},
                {"title": "Trans Nzoia", "details": "30 acres around Matisi, Liyabo, Kitale."},
                {"title": "Nairobi", "details": "30 acres near Daystar, Nairobi."},
                {"title": "Trans Nzoia", "details": "1000 acres near Matisi, Trans Nzoia."},
                {"title": "Bungoma", "details": "10 acres in Bungoma CBD."},
                {"title": "Bungoma", "details": "4 acres at Matisi, Bungoma."},
                {"title": "Bungoma Town", "details": "0.15 acres in Bungoma Town."},
                {"title": "Bungoma", "details": "17 acres of rocky land in Bungoma, good for quarry near Buema area."},
                {"title": "Bungoma", "details": "100 hectares near Bungoma Deb with houses generating KES 30,000/month."},
                {"title": "Near Sikusi", "details": "12 acres at Nakitumba near Sikusi."}
            ])
            return

        if path == "/api/contacts":
            self.send_json([
                {"name": "Saul Owoko", "phone": "0711 289 367", "email": "SADEWINLIMITED7@GMAIL.COM"},
                {"name": "Winstone Ekakoro", "phone": "0713 731 373", "email": "SADEWINLIMITED7@GMAIL.COM"},
                {"name": "Denis Otieno", "phone": "0718 516 073", "email": "SADEWINLIMITED7@GMAIL.COM"}
            ])
            return

        self.send_json({"message": "Endpoint not found"}, status=404)

    def serve_html(self, filename):
        self.serve_file(os.path.join(ROOT_DIR, filename), content_type="text/html; charset=utf-8")

    def serve_file(self, file_path, content_type=None):
        try:
            with open(file_path, "rb") as fh:
                content = fh.read()
        except FileNotFoundError:
            self.send_json({"message": "File not found"}, status=404)
            return

        if content_type is None:
            if file_path.endswith(".css"):
                content_type = "text/css; charset=utf-8"
            elif file_path.endswith(".js"):
                content_type = "application/javascript; charset=utf-8"
            elif file_path.endswith(".json"):
                content_type = "application/json; charset=utf-8"
            else:
                content_type = "text/plain; charset=utf-8"

        self.send_response(200)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(content)))
        self.end_headers()
        self.wfile.write(content)

    def send_json(self, payload, status=200):
        body = json.dumps(payload).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


if __name__ == "__main__":
    host = "0.0.0.0"
    port = 8000
    server = HTTPServer((host, port), SiteHandler)
    print(f"SADEWIN backend running at http://{host}:{port}")
    server.serve_forever()
