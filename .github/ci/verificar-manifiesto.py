"""Verifica las huellas comprometidas antes de que el generador cambie los archivos."""
import hashlib
import json
from pathlib import Path
import sys

raiz = Path(sys.argv[1]).resolve()
datos = json.loads((raiz / ".github/ci/encargo22-referencias.json").read_text(encoding="utf-8"))
vistos = set()
for ruta, esperado, modo, procedencia in datos["rutas_delta"]:
    archivo = (raiz / ruta).resolve()
    if not archivo.is_relative_to(raiz) or not archivo.is_file() or archivo in vistos:
        raise ValueError(f"Ruta ausente, externa o repetida en el manifiesto: {ruta}")
    vistos.add(archivo)
    b = archivo.read_bytes()
    actual = hashlib.sha1(f"blob {len(b)}\0".encode() + b).hexdigest()
    if actual != esperado:
        raise ValueError(f"Contenido diferente del previsto en {ruta}, PR {procedencia}")
print(f"Manifiesto integrado: {len(vistos)} archivos cotejados antes de generar.")
