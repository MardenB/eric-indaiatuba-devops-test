import json
import random
import time
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import urlparse, parse_qs
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

with open(os.path.join(BASE_DIR, "cloud_payload.json"), "r") as f:
    CLOUD_DATA = json.load(f)["instances"]

with open(os.path.join(BASE_DIR, "cmdb_payload.json"), "r") as f:
    CMDB_DATA = json.load(f)["virtual_machines"]

PAGE_SIZE = 2

class MockAPIHandler(BaseHTTPRequestHandler):
    def _send_response(self, data, status_code=200):
        self.send_response(status_code)
        self.send_header('Content-type', 'application/json')
        self.end_headers()
        self.wfile.write(json.dumps(data).encode('utf-8'))

    def do_GET(self):
        parsed_path = urlparse(self.path)
        query = parse_qs(parsed_path.query)
        
        time.sleep(0.5)

        if random.random() < 0.10:
            return self._send_response({"error": "Internal Server Error. Please Try Again."}, 500)
            
        try:
            page = int(query.get('page', ['1'])[0])
        except ValueError:
            return self._send_response({"error": "Invalid page parameter"}, 400)

        start_idx = (page - 1) * PAGE_SIZE
        end_idx = start_idx + PAGE_SIZE

        if parsed_path.path == '/api/v1/cloud/instances':
            dataset = CLOUD_DATA
            key = "instances"
        elif parsed_path.path == '/api/v1/cmdb/vms':
            dataset = CMDB_DATA
            key = "virtual_machines"
        else:
            return self._send_response({"error": "Not Found"}, 404)

        paginated_data = dataset[start_idx:end_idx]
        has_next = end_idx < len(dataset)
        
        response = {
            key: paginated_data,
            "meta": {
                "page": page,
                "has_next": has_next
            }
        }
        return self._send_response(response)

def run(server_class=HTTPServer, handler_class=MockAPIHandler, port=5050):
    server_address = ('', port)
    httpd = server_class(server_address, handler_class)
    print(f'Starting mock API on port {port}...')
    print(f'Endpoints available:\n  1) http://localhost:{port}/api/v1/cloud/instances\n  2) http://localhost:{port}/api/v1/cmdb/vms\n')
    httpd.serve_forever()

if __name__ == '__main__':
    run()
