import json
import threading
import unittest
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import parse_qsl, urlsplit

from google_serp_api import GoogleSerpApi


class ClientTest(unittest.TestCase):
    def setUp(self):
        test = self

        class Handler(BaseHTTPRequestHandler):
            def do_GET(self):
                test.sent = parse_qsl(urlsplit(self.path).query)
                self.send_response(200)
                self.end_headers()
                self.wfile.write(json.dumps({'requestMetadata': {'status': 'ok'}}).encode())

            def log_message(self, *args):
                pass

        server = HTTPServer(('127.0.0.1', 0), Handler)
        threading.Thread(target=server.serve_forever, daemon=True).start()
        self.addCleanup(server.server_close)
        self.addCleanup(server.shutdown)

        self.client = GoogleSerpApi('key')
        self.client.api_url = f'http://127.0.0.1:{server.server_port}/'

    def test_language_list_is_sent_in_the_form_the_api_accepts(self):
        self.client.getSearchResults({'q': 'coffee', 'lr': ['lang_en', 'lang_fr']})

        self.assertEqual(self.sent, [
            ('q', 'coffee'), ('lr[]', 'lang_en'), ('lr[]', 'lang_fr'), ('source', 'python_sdk'),
        ])



if __name__ == '__main__':
    unittest.main()
