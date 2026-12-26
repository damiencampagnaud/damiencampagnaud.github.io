"""Présentation en local : python3 servir.py, puis http://localhost:8770"""
import os
import re
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path


class Page(SimpleHTTPRequestHandler):
    reste = None  # octets à envoyer pour une réponse partielle

    def end_headers(self):
        self.send_header("Cache-Control", "no-cache")  # un rechargement montre toujours la dernière version
        self.send_header("Accept-Ranges", "bytes")
        super().end_headers()

    def translate_path(self, path):
        # Les fiches PDF et les activités rangées à la racine du dépôt, à côté de v2/
        chemin = super().translate_path(path)
        if path.startswith(("/assets/pdf/", "/nouveaux-alleles/", "/apocalypse/")):
            return chemin.replace(str(self.directory), str(Path(self.directory).parent), 1)
        return chemin

    def send_head(self):
        # Les films se lisent par morceaux (Range), comme sur GitHub Pages : sans cela, on ne peut pas s'y déplacer
        chemin, m = self.translate_path(self.path), re.fullmatch(r"bytes=(\d*)-(\d*)", self.headers.get("Range", ""))
        if not m or not os.path.isfile(chemin) or not (m[1] or m[2]):
            return super().send_head()
        taille = os.path.getsize(chemin)
        debut = int(m[1]) if m[1] else max(0, taille - int(m[2]))
        fin = min(int(m[2]), taille - 1) if m[1] and m[2] else taille - 1
        if debut > fin:
            self.send_error(416)
            return None
        f = open(chemin, "rb")
        f.seek(debut)
        self.reste = fin - debut + 1
        self.send_response(206)
        self.send_header("Content-Type", self.guess_type(chemin))
        self.send_header("Content-Range", f"bytes {debut}-{fin}/{taille}")
        self.send_header("Content-Length", str(self.reste))
        self.end_headers()
        return f

    def copyfile(self, source, sortie):
        if self.reste is None:
            return super().copyfile(source, sortie)
        while self.reste > 0 and (bloc := source.read(min(65536, self.reste))):
            sortie.write(bloc)
            self.reste -= len(bloc)


class Serveur(ThreadingHTTPServer):
    request_queue_size = 128  # 5 par défaut : des images et des styles étaient refusés au chargement


Serveur(("127.0.0.1", 8770), partial(Page, directory=Path(__file__).parent)).serve_forever()
