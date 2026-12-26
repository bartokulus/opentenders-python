from http.server import BaseHTTPRequestHandler
import json
from opentenders_api_client import OpenTenders

class handler(BaseHTTPRequestHandler):
    def do_GET(self):
        try:
            result = OpenTenders().get("tenders")
            self.send_response(200)
            self.send_header("Cache-Control","public, s-maxage=3600")
        except Exception:
            result = {"error":"Check OPENTENDERS_API_KEY and the API quota."}
            self.send_response(502)
        self.send_header("Content-Type","application/json")
        self.end_headers()
        self.wfile.write(json.dumps(result).encode())
