#!/usr/bin/env python3
"""Recalcula las huellas SHA-256 de los <script> en línea de index.html y las
escribe en la política de seguridad (CSP) de la etiqueta <meta>.

Hay que ejecutarlo CADA VEZ que se cambie cualquier cosa dentro de un <script>
de index.html; si no, el navegador bloqueará el script y la app no arrancará.

Uso (desde la carpeta del repositorio):
    python3 herramientas/actualizar-csp.py          # actualiza index.html
    python3 herramientas/actualizar-csp.py --check  # solo comprueba (sale con 1 si no coincide)
"""
import base64, hashlib, pathlib, re, sys

RAIZ = pathlib.Path(__file__).resolve().parent.parent
HTML = RAIZ / "index.html"

# Política completa. {SCRIPTS} se sustituye por las huellas.
CSP = ("default-src 'none'; "
       "script-src 'self' {SCRIPTS}; "
       "style-src 'self' 'unsafe-inline'; "
       "img-src 'self'; "
       "font-src 'self'; "
       "connect-src 'self' https://api.github.com https://gist.githubusercontent.com https://habitica.com; "
       "worker-src 'self' blob:; "
       "manifest-src 'self'; "
       "base-uri 'none'; "
       "form-action 'none'; "
       "object-src 'none'")

META_RE = re.compile(r'<meta http-equiv="Content-Security-Policy" content="[^"]*">')


def huellas(html: str) -> list[str]:
    # Scripts en línea: <script> sin atributo src. El contenido se toma tal cual,
    # byte a byte, igual que hace el navegador.
    out = []
    for m in re.finditer(r"<script(?![^>]*\bsrc=)[^>]*>(.*?)</script>", html, re.S):
        h = base64.b64encode(hashlib.sha256(m.group(1).encode("utf-8")).digest()).decode()
        out.append(f"'sha256-{h}'")
    return out


def politica(html: str) -> str:
    return CSP.replace("{SCRIPTS}", " ".join(huellas(html)))


def main() -> int:
    html = HTML.read_text(encoding="utf-8")
    if not META_RE.search(html):
        print("No encuentro la etiqueta <meta http-equiv=\"Content-Security-Policy\"> en index.html")
        return 1
    nueva = f'<meta http-equiv="Content-Security-Policy" content="{politica(html)}">'
    actual = META_RE.search(html).group(0)
    if "--check" in sys.argv:
        if actual == nueva:
            print("CSP al día.")
            return 0
        print("La CSP NO coincide con los scripts. Ejecuta: python3 herramientas/actualizar-csp.py")
        return 1
    if actual == nueva:
        print("CSP ya estaba al día.")
    else:
        HTML.write_text(html.replace(actual, nueva, 1), encoding="utf-8")
        print("CSP actualizada:", ", ".join(huellas(html)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
