#!/usr/bin/env python3
"""Restaura los iconos binarios (favicon) desde su versión ASCII85.

Los binarios no se pueden subir al repositorio con las herramientas de
texto disponibles (se corrompen los bytes >127), así que el favicon nuevo
viaja como texto ASCII85 y este paso, ejecutado en el flujo de publicación
antes de compilar con Jekyll, restaura el binario exacto:

- img/favicon.png.a85 -> img/favicon.png
- favicon.ico.a85 -> favicon.ico

Si no hay ningún .a85, no hace nada.
"""
import base64
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]

OBJETIVOS = [
    RAIZ / "img" / "favicon.png.a85",
    RAIZ / "favicon.ico.a85",
]

# Los banners del menú y del carrusel principal viajan igual, como ASCII85.
_carpeta_banners = RAIZ / "img" / "banners"
if _carpeta_banners.is_dir():
    OBJETIVOS += sorted(_carpeta_banners.glob("*.webp.a85"))


def main():
    restaurados = 0
    for a85 in OBJETIVOS:
        if not a85.exists():
            continue
        destino = a85.with_suffix("")
        crudo = a85.read_bytes()
        datos = base64.a85decode(b"".join(crudo.split()), adobe=True)
        destino.write_bytes(datos)
        restaurados += 1
        print(f"Restaurado {destino.relative_to(RAIZ)} ({len(datos)} bytes)")
    if not restaurados:
        print("Sin ficheros .a85 de iconos: nada que restaurar.")


if __name__ == "__main__":
    main()
