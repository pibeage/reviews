"""Loopback transport integration with a temporary trusted test certificate."""
from http.server import BaseHTTPRequestHandler, HTTPServer
import os
from pathlib import Path
import shutil
import ssl
import subprocess
import tempfile
from threading import Thread
import unittest
from unittest.mock import patch
from urllib.error import HTTPError

from reviews.engine import collect
from reviews.sources import FeedSource


@unittest.skipUnless(shutil.which("openssl"), "requires openssl CLI")
class Transport(unittest.TestCase):
    def test_https(self):
        calls = []
        fixture = Path(__file__).resolve().parents[1] / "examples" / "synthetic.json"

        class Handler(BaseHTTPRequestHandler):
            def do_GET(self):
                calls.append(self.path)
                self.send_response(int(self.path[1:]))
                self.send_header("Content-Type", "application/json")
                self.send_header("Location", "/200")
                self.end_headers()
                if self.path == "/200":
                    self.wfile.write(fixture.read_bytes())

        with tempfile.TemporaryDirectory() as tmp:
            cert, key = Path(tmp)/"cert.pem", Path(tmp)/"key.pem"
            subprocess.run(["openssl", "req", "-x509", "-newkey", "rsa:2048", "-nodes",
                            "-days", "1", "-subj", "/CN=localhost", "-addext",
                            "subjectAltName=IP:127.0.0.1", "-out", str(cert), "-keyout", str(key)],
                           check=True, capture_output=True)
            ctx = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
            ctx.load_cert_chain(cert, key)
            with HTTPServer(("127.0.0.1", 0), Handler) as server:
                server.socket = ctx.wrap_socket(server.socket, server_side=True)
                thread = Thread(target=server.serve_forever, daemon=True)
                thread.start()
                url = f"https://127.0.0.1:{server.server_port}"
                try:
                    with patch.dict(os.environ, SSL_CERT_FILE=str(cert), no_proxy="127.0.0.1"):
                        stats = collect(FeedSource(url+"/200"), Path(tmp)/"db", "synthetic", "demo", "b1")
                        self.assertEqual(stats["inserted"], 2)
                        for code in (302, 403, 429):
                            with self.assertRaises(HTTPError) as error:
                                FeedSource(f"{url}/{code}").fetch()
                            self.assertEqual(error.exception.code, code)
                            error.exception.close()
                    self.assertEqual(calls, ["/200", "/302", "/403", "/429"])
                finally:
                    server.shutdown()
                    thread.join()
