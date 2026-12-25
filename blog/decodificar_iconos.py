#!/usr/bin/env python3
"""Restaura y valida los iconos de marca antes de compilar el sitio.

Los favicons se mantienen como binarios reales en el repositorio y también
como ASCII85 para el flujo de publicación. La restauración exige ambas fuentes
y solo escribe bytes cuyos SHA-256 coinciden con los activos aprobados.
Los banners ASCII85 siguen siendo opcionales.
"""
import base64
import hashlib
from pathlib import Path
import sys

RAIZ = Path(__file__).resolve().parents[1]

# Huellas fijadas de los archivos aprobados que deben llegar a Pages.
SHA256_ASSETS_MARCA_PUBLICADOS = {
    "favicon.ico": "27bb0257ac2d66a7c8a6548588140ee9c4b60f0bf8e9cc4ad35064765e7b00ee",
    "img/favicon.png": "0e3cebe0b13012ae2d327f3fb966d0382930e997595a050a98bd788b1e5cd0e8",
    "img/app/icono.webp": "561fdfe7457493449dc5bdde72f27ef7121943a599a593b252ba94e79a3ab9c4",
    "img/app/destacada.jpg": "6db29bdb0707979d31e469e67eb82b6a89cce31a98bd8efb4ff4d06d0ec0f9ae",
    "img/app/destacada.webp": "3baf3979d4bd031d380e1107d2222d868531c2a8bc009ffa8ddb0b73022930f0",
}

FUENTES_FAVICON = (
    ("favicon.ico.a85", "favicon.ico"),
    ("img/favicon.png.a85", "img/favicon.png"),
)


def _decodificar(raiz, fuente_rel):
    fuente = raiz / fuente_rel
    if not fuente.is_file():
        raise FileNotFoundError(f"Falta la fuente de icono obligatoria: {fuente_rel}")
    try:
        return base64.a85decode(b"".join(fuente.read_bytes().split()), adobe=True)
    except Exception as exc:
        raise ValueError(f"No se pudo decodificar {fuente_rel}: {exc}") from exc


def restaurar_iconos(raiz=RAIZ):
    """Valida todas las fuentes obligatorias antes de escribir archivos."""
    raiz = Path(raiz)
    pendientes = []

    for fuente_rel, destino_rel in FUENTES_FAVICON:
        datos = _decodificar(raiz, fuente_rel)
        obtenido = hashlib.sha256(datos).hexdigest()
        esperado = SHA256_ASSETS_MARCA_PUBLICADOS[destino_rel]
        if obtenido != esperado:
            raise ValueError(
                f"SHA-256 no aprobado para {destino_rel}: {obtenido}; esperado {esperado}"
            )
        pendientes.append((destino_rel, datos))

    # Algunos banners también viajan como ASCII85; si existen, se restauran.
    carpeta_banners = raiz / "img" / "banners"
    if carpeta_banners.is_dir():
        for fuente in sorted(carpeta_banners.glob("*.webp.a85")):
            datos = _decodificar(raiz, fuente.relative_to(raiz).as_posix())
            destino_rel = fuente.relative_to(raiz).with_suffix("").as_posix()
            pendientes.append((destino_rel, datos))

    restaurados = []
    for destino_rel, datos in pendientes:
        destino = raiz / destino_rel
        destino.parent.mkdir(parents=True, exist_ok=True)
        destino.write_bytes(datos)
        restaurados.append((destino_rel, len(datos)))
    return restaurados


def main():
    for ruta, bytes_escritos in restaurar_iconos():
        print(f"Restaurado {ruta} ({bytes_escritos} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
