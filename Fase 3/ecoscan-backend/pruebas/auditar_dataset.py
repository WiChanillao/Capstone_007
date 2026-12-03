#!/usr/bin/env python3
"""Audita un dataset YOLO exportado de Roboflow sin modificarlo.

El objetivo es detectar, antes de entrenar, los problemas que más afectan al
`mAP@50` y a la comparación valid/test:

* desbalance de clases e instancias por partición;
* etiquetas vacías, corruptas o fuera de rango;
* cajas pequeñas (estándar MS-COCO sobre 640 px);
* duplicados exactos y casi duplicados **entre** train/valid/test (fuga de
  información que infla la validación);
* tamaño y relación de aspecto de las imágenes.

Uso:
    python auditar_dataset.py --dataset "C:\\datasets\\capstone-s2mpp-v1"
    python auditar_dataset.py --dataset ... --salida informe_dataset.md
    python auditar_dataset.py --dataset ... --json informe_dataset.json

El dataset no se modifica. Las imágenes no se suben a ningún servicio.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import statistics
from collections import Counter, defaultdict
from pathlib import Path
from typing import Iterable, Optional

EXTENSIONES = {".jpg", ".jpeg", ".png", ".webp", ".bmp"}
SPLITS = ("train", "valid", "test")
TAMANO_COCO = 640


def _clases_desde_yaml(ruta: Path) -> dict[int, str]:
    """Lee `names` de data.yaml sin exigir PyYAML (formato de Roboflow)."""
    if not ruta.exists():
        return {}
    texto = ruta.read_text(encoding="utf-8", errors="replace")
    try:
        import yaml  # type: ignore

        datos = yaml.safe_load(texto) or {}
        nombres = datos.get("names")
        if isinstance(nombres, list):
            return {i: str(n) for i, n in enumerate(nombres)}
        if isinstance(nombres, dict):
            return {int(k): str(v) for k, v in nombres.items()}
    except Exception:
        pass

    # Respaldo sin PyYAML: `names: [a, b]` o bloque `names:\n  0: a`.
    clases: dict[int, str] = {}
    for linea in texto.splitlines():
        limpia = linea.strip()
        if limpia.startswith("names:") and "[" in limpia:
            contenido = limpia.split("[", 1)[1].rsplit("]", 1)[0]
            for i, nombre in enumerate(contenido.split(",")):
                clases[i] = nombre.strip().strip("'\"")
            return clases
        if ":" in limpia and limpia.split(":", 1)[0].strip().isdigit():
            clave, valor = limpia.split(":", 1)
            clases[int(clave)] = valor.strip().strip("'\"")
    return clases


def _imagenes(carpeta: Path) -> list[Path]:
    if not carpeta.is_dir():
        return []
    return sorted(p for p in carpeta.iterdir() if p.suffix.lower() in EXTENSIONES)


def _etiquetas(ruta: Path) -> tuple[list[tuple], int]:
    """Devuelve [(clase, xc, yc, w, h, es_poligono)] y filas inválidas."""
    registros, invalidas = [], 0
    if not ruta.exists():
        return registros, invalidas
    for linea in ruta.read_text(encoding="utf-8", errors="replace").splitlines():
        partes = linea.split()
        if not partes:
            continue
        try:
            valores = [float(x) for x in partes]
        except ValueError:
            invalidas += 1
            continue
        if len(valores) == 5:
            clase, xc, yc, w, h = valores
            poligono = False
        elif len(valores) >= 7 and len(valores) % 2 == 1:
            xs, ys = valores[1::2], valores[2::2]
            x0, x1 = max(0.0, min(xs)), min(1.0, max(xs))
            y0, y1 = max(0.0, min(ys)), min(1.0, max(ys))
            clase, xc, yc, w, h = valores[0], (x0 + x1) / 2, (y0 + y1) / 2, x1 - x0, y1 - y0
            poligono = True
        else:
            invalidas += 1
            continue
        if not (0 <= xc <= 1 and 0 <= yc <= 1 and 0 < w <= 1 and 0 < h <= 1):
            invalidas += 1
            continue
        registros.append((int(clase), xc, yc, w, h, poligono))
    return registros, invalidas


def _sha256(ruta: Path) -> str:
    digest = hashlib.sha256()
    with ruta.open("rb") as archivo:
        for bloque in iter(lambda: archivo.read(1024 * 1024), b""):
            digest.update(bloque)
    return digest.hexdigest()


def _hash_promedio(ruta: Path) -> Optional[int]:
    """aHash de 64 bits; None si Pillow no está disponible o la imagen falla."""
    try:
        from PIL import Image
    except ImportError:
        return None
    try:
        with Image.open(ruta) as imagen:
            gris = imagen.convert("L").resize((8, 8))
            if hasattr(gris, "get_flattened_data"):
                pixeles = list(gris.get_flattened_data())
            else:
                pixeles = list(gris.getdata())
        # Una imagen casi uniforme produce un aHash trivial y falsos positivos.
        if max(pixeles) - min(pixeles) < 8:
            return None
        promedio = sum(pixeles) / len(pixeles)
        bits = 0
        for pixel in pixeles:
            bits = (bits << 1) | (1 if pixel >= promedio else 0)
        return bits
    except Exception:
        return None


def _hamming(a: int, b: int) -> int:
    return (a ^ b).bit_count()


def _formato_pct(parte: int, total: int) -> str:
    return f"{100 * parte / total:.1f}%" if total else "0.0%"


def auditar(dataset: Path, distancia: int = 6, max_pares: int = 40) -> dict:
    clases = _clases_desde_yaml(dataset / "data.yaml")
    resumen: dict = {
        "dataset": str(dataset),
        "clases": {str(k): v for k, v in sorted(clases.items())},
        "splits": {},
        "duplicados_exactos": [],
        "casi_duplicados_entre_splits": [],
        "hallazgos": [],
    }

    hashes: dict[Path, str] = {}
    ahash: dict[Path, int] = {}
    split_de: dict[Path, str] = {}

    for split in SPLITS:
        imagenes = _imagenes(dataset / split / "images")
        etiquetas_dir = dataset / split / "labels"
        instancias = 0
        invalidas = 0
        poligonos = 0
        sin_etiqueta = 0
        vacias = 0
        por_clase: Counter = Counter()
        areas: list[float] = []
        ratios: list[float] = []
        tamanos: list[tuple[int, int]] = []
        clases_fuera = 0

        for imagen in imagenes:
            split_de[imagen] = split
            hashes[imagen] = _sha256(imagen)
            valor = _hash_promedio(imagen)
            if valor is not None:
                ahash[imagen] = valor
            etiqueta = etiquetas_dir / (imagen.stem + ".txt")
            if not etiqueta.exists():
                sin_etiqueta += 1
                continue
            registros, malas = _etiquetas(etiqueta)
            invalidas += malas
            if not registros:
                vacias += 1
                continue
            instancias += len(registros)
            for clase, _xc, _yc, w, h, poligono in registros:
                por_clase[clases.get(clase, str(clase))] += 1
                if clases and clase not in clases:
                    clases_fuera += 1
                areas.append(w * h * TAMANO_COCO * TAMANO_COCO)
                ratios.append(w / h if h else 0)
                poligonos += int(poligono)
            try:
                from PIL import Image

                with Image.open(imagen) as img:
                    tamanos.append(img.size)
            except Exception:
                pass

        def _bucket(limite_inferior: float, limite_superior: float) -> int:
            return sum(1 for a in areas if limite_inferior <= a <= limite_superior)

        resumen["splits"][split] = {
            "imagenes": len(imagenes),
            "imagenes_sin_etiqueta": sin_etiqueta,
            "etiquetas_vacias": vacias,
            "instancias": instancias,
            "filas_invalidas": invalidas,
            "poligonos_convertibles": poligonos,
            "clases_fuera_de_data_yaml": clases_fuera,
            "instancias_por_clase": dict(por_clase),
            "cajas_pequenas_lt32": _bucket(0, 32 ** 2),
            "cajas_medianas_32_96": _bucket(32 ** 2 + 1, 96 ** 2),
            "cajas_grandes_gt96": _bucket(96 ** 2 + 1, float("inf")),
            "area_mediana_px": round(statistics.median(areas), 1) if areas else None,
            "ratio_mediano_w_h": round(statistics.median(ratios), 3) if ratios else None,
            "ancho_mediano": round(statistics.median([t[0] for t in tamanos]), 1) if tamanos else None,
            "alto_mediano": round(statistics.median([t[1] for t in tamanos]), 1) if tamanos else None,
        }

    # Duplicados exactos (incluye copias de oversampling dentro de train).
    por_hash: dict[str, list[Path]] = defaultdict(list)
    for imagen, digest in hashes.items():
        por_hash[digest].append(imagen)
    for digest, grupo in por_hash.items():
        if len(grupo) > 1:
            resumen["duplicados_exactos"].append({
                "sha256": digest,
                "archivos": [str(p.relative_to(dataset)) for p in grupo],
                "splits": sorted({split_de[p] for p in grupo}),
            })
    resumen["duplicados_exactos"].sort(key=lambda g: (-len(g["archivos"]), g["archivos"][0]))

    # Casi duplicados solo entre particiones distintas: es la fuga que importa.
    rutas = list(ahash)
    pares = []
    for i, a in enumerate(rutas):
        for b in rutas[i + 1:]:
            if split_de[a] == split_de[b]:
                continue
            distancia_actual = _hamming(ahash[a], ahash[b])
            if distancia_actual <= distancia:
                pares.append({
                    "distancia": distancia_actual,
                    "a": str(a.relative_to(dataset)),
                    "split_a": split_de[a],
                    "b": str(b.relative_to(dataset)),
                    "split_b": split_de[b],
                })
    pares.sort(key=lambda p: p["distancia"])
    resumen["casi_duplicados_entre_splits"] = pares[:max_pares]
    resumen["casi_duplicados_total"] = len(pares)
    resumen["umbral_hamming"] = distancia

    # Hallazgos accionables (no inventan métricas: solo describen lo observado).
    train = resumen["splits"].get("train", {})
    valid = resumen["splits"].get("valid", {})
    test = resumen["splits"].get("test", {})
    if resumen["duplicados_exactos"]:
        cruzados = [g for g in resumen["duplicados_exactos"] if len(g["splits"]) > 1]
        if cruzados:
            resumen["hallazgos"].append(
                f"{len(cruzados)} grupo(s) de imágenes idénticas aparecen en más de una partición: "
                "elimínalos o reasigna el grupo antes de dividir."
            )
    if pares:
        resumen["hallazgos"].append(
            f"{len(pares)} par(es) de imágenes casi idénticas cruzan train/valid/test "
            f"(Hamming ≤ {distancia}). Revisa si son fotogramas de la misma sesión y "
            "usa un split por grupo, no aleatorio."
        )
    if valid.get("imagenes", 0) and valid.get("imagenes", 0) < 100:
        resumen["hallazgos"].append(
            f"Validación pequeña ({valid['imagenes']} imágenes, {valid['instancias']} instancias): "
            "reporta intervalos de confianza y no ajustes hiperparámetros contra ella."
        )
    if train.get("instancias_por_clase"):
        conteo = train["instancias_por_clase"]
        menor = min(conteo, key=conteo.get)
        mayor = max(conteo, key=conteo.get)
        if conteo[mayor] and conteo[menor] / conteo[mayor] < 0.6:
            resumen["hallazgos"].append(
                f"Desbalance en train: {menor} tiene {conteo[menor]} instancias frente a "
                f"{conteo[mayor]} de {mayor}. Prioriza fotos reales de {menor}; duplicar "
                "con volteo no agrega información nueva."
            )
    for split in SPLITS:
        datos = resumen["splits"].get(split, {})
        if datos.get("filas_invalidas"):
            resumen["hallazgos"].append(
                f"{split}: {datos['filas_invalidas']} fila(s) de etiqueta inválidas; corrígelas "
                "antes de entrenar (coordenadas fuera de 0..1, cajas vacías o formato mixto)."
            )
        if datos.get("imagenes_sin_etiqueta"):
            resumen["hallazgos"].append(
                f"{split}: {datos['imagenes_sin_etiqueta']} imagen(es) sin archivo .txt. "
                "Si son fondos/negativos, déjalas con un .txt vacío y úsalas como hard negatives; "
                "si no, elimínalas."
            )
    if not resumen["hallazgos"]:
        resumen["hallazgos"].append("Sin alertas automáticas; revisa igualmente una muestra visual por clase.")

    return resumen


def _markdown(datos: dict) -> str:
    lineas = [
        "# Auditoría del dataset",
        "",
        f"Dataset: `{datos['dataset']}`",
        "",
        "## Resumen por partición",
        "",
        "| Split | Imágenes | Sin etiqueta | Vacías | Instancias | Filas inválidas | Polígonos |",
        "|---|---:|---:|---:|---:|---:|---:|",
    ]
    for split in SPLITS:
        d = datos["splits"].get(split)
        if not d:
            continue
        lineas.append(
            f"| {split} | {d['imagenes']} | {d['imagenes_sin_etiqueta']} | "
            f"{d['etiquetas_vacias']} | {d['instancias']} | {d['filas_invalidas']} | "
            f"{d['poligonos_convertibles']} |"
        )
    lineas += ["", "## Instancias por clase", "", "| Split | Clase | Instancias |", "|---|---|---:|"]
    for split in SPLITS:
        d = datos["splits"].get(split)
        if not d:
            continue
        for clase, total in sorted(d["instancias_por_clase"].items(), key=lambda x: -x[1]):
            lineas.append(f"| {split} | {clase} | {total} |")

    lineas += ["", "## Geometría de las cajas (train)", ""]
    train = datos["splits"].get("train", {})
    if train:
        lineas.append(
            f"- Área mediana: {train['area_mediana_px']} px² sobre 640×640; "
            f"ratio W/H mediano: {train['ratio_mediano_w_h']}."
        )
        lineas.append(
            f"- Pequeñas (<32²): {train['cajas_pequenas_lt32']}; "
            f"medianas (32²–96²): {train['cajas_medianas_32_96']}; "
            f"grandes (>96²): {train['cajas_grandes_gt96']}."
        )
        lineas.append(
            f"- Resolución mediana: {train['ancho_mediano']}×{train['alto_mediano']} px."
        )

    lineas += ["", "## Duplicados exactos", ""]
    if datos["duplicados_exactos"]:
        for grupo in datos["duplicados_exactos"]:
            lineas.append(
                f"- `{grupo['sha256'][:12]}…` en {', '.join(grupo['splits'])}: "
                + ", ".join(f"`{a}`" for a in grupo["archivos"])
            )
    else:
        lineas.append("No se encontraron imágenes con el mismo SHA-256.")

    lineas += ["", "## Casi duplicados entre particiones", ""]
    if datos["casi_duplicados_entre_splits"]:
        lineas.append("| Hamming | A | Split | B | Split |")
        lineas.append("|---:|---|---|---|---|")
        for par in datos["casi_duplicados_entre_splits"]:
            lineas.append(
                f"| {par['distancia']} | `{par['a']}` | {par['split_a']} | "
                f"`{par['b']}` | {par['split_b']} |"
            )
        if datos.get("casi_duplicados_total", 0) > len(datos["casi_duplicados_entre_splits"]):
            lineas.append(
                f"\nSe muestran {len(datos['casi_duplicados_entre_splits'])} de "
                f"{datos['casi_duplicados_total']} pares."
            )
    else:
        lineas.append("No se detectaron casi duplicados entre particiones con el umbral usado.")

    lineas += ["", "## Hallazgos y acciones", ""]
    lineas += [f"- {hallazgo}" for hallazgo in datos["hallazgos"]]
    lineas += [
        "",
        "> Este informe no calcula mAP. El mAP se mide con `best.pt` y el split de test",
        "> congelado; no uses la validación para elegir el modelo final.",
        "",
    ]
    return "\n".join(lineas)


def main() -> int:
    parser = argparse.ArgumentParser(description="Audita un dataset YOLO sin modificarlo.")
    parser.add_argument("--dataset", required=True, help="Carpeta con train/valid/test y data.yaml.")
    parser.add_argument("--salida", help="Ruta del informe Markdown (opcional).")
    parser.add_argument("--json", dest="json_salida", help="Ruta del informe JSON (opcional).")
    parser.add_argument("--distancia", type=int, default=6, help="Umbral Hamming para casi duplicados (0-64).")
    parser.add_argument("--max-pares", type=int, default=40, help="Máximo de pares a listar.")
    args = parser.parse_args()

    dataset = Path(args.dataset).expanduser().resolve()
    if not (dataset / "train" / "images").is_dir():
        parser.error(f"No existe {dataset / 'train' / 'images'}. Indica la carpeta exportada de Roboflow.")

    datos = auditar(dataset, distancia=max(0, min(args.distancia, 64)), max_pares=max(1, args.max_pares))
    markdown = _markdown(datos)
    print(markdown)

    if args.salida:
        Path(args.salida).write_text(markdown, encoding="utf-8")
        print(f"\nInforme Markdown guardado en {args.salida}")
    if args.json_salida:
        Path(args.json_salida).write_text(json.dumps(datos, ensure_ascii=False, indent=2), encoding="utf-8")
        print(f"Informe JSON guardado en {args.json_salida}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
