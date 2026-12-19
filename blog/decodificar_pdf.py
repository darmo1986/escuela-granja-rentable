#!/usr/bin/env python3
"""Sustituye los PDF de descargas/ por su versión decodificada desde .a85.

Los PDF binarios no se pueden subir al repositorio con las herramientas de
texto disponibles (se corrompen los bytes >127), así que la versión buena de
cada PDF viaja como texto ASCII85 en descargas/<nombre>.pdf.a85 y este paso,
ejecutado en el flujo de publicación antes de compilar con Jekyll, restaura
el binario exacto. Si no hay ningún .a85, no hace nada.
"""
import base64
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
DESCARGAS = RAIZ / "descargas"


def _restaurar(a85):
    destino = a85.with_suffix("")
    crudo = a85.read_bytes()
    datos = base64.a85decode(b"".join(crudo.split()), adobe=True)
    destino.write_bytes(datos)
    print(f"Restaurado {destino.relative_to(RAIZ)} ({len(datos)} bytes)")
    return 1


def main():
    restaurados = 0
    for a85 in sorted(DESCARGAS.glob("*.pdf.a85")):
        restaurados += _restaurar(a85)
    # Las fotos de las noticias viajan igual: img/blog/noticia-*.webp.a85
    for a85 in sorted((RAIZ / "img" / "blog").glob("noticia-*.webp.a85")):
        restaurados += _restaurar(a85)
    if not restaurados:
        print("Sin ficheros .a85: nada que restaurar.")


if __name__ == "__main__":
    main()
