#!/usr/bin/env python3
"""Scadenzario deterministico ISO, tarature, verifiche periodiche e formazione 81/08.

Usa solo la libreria standard Python.
Semaforo: SCADUTO (<0gg), ROSSO (<= soglia_rosso, default 30gg),
GIALLO (<= soglia_giallo, default 60gg), OK (> soglia_giallo).
Exit code: 0 = nessun elemento scaduto o rosso, 2 = scaduti o rossi rilevati, 1 = errore.
"""

from __future__ import annotations

import argparse
import csv
import datetime as dt
import json
import sys
from collections import Counter
from pathlib import Path


def parse_date(raw: str | None) -> dt.date:
    if raw is None or not raw.strip():
        raise ValueError("data_scadenza mancante")
    text = raw.strip().split(" ")[0].split("T")[0]
    for fmt in ("%Y-%m-%d", "%d/%m/%Y", "%d-%m-%Y", "%d.%m.%Y"):
        try:
            return dt.datetime.strptime(text, fmt).date()
        except ValueError:
            continue
    raise ValueError(f"Formato data non riconosciuto: {raw!r}")


def read_csv(path: Path) -> list[dict[str, str]]:
    content = path.read_text(encoding="utf-8-sig")
    sample = "\n".join(content.splitlines()[:15])
    try:
        delimiter = csv.Sniffer().sniff(sample, delimiters=";,\t").delimiter
    except csv.Error:
        delimiter = ";" if sample.count(";") >= sample.count(",") else ","
    reader = csv.DictReader(content.splitlines(), delimiter=delimiter)
    if not reader.fieldnames:
        raise ValueError(f"Intestazioni mancanti in {path}")
    return [
        {(k.strip() if k else ""): (v.strip() if v else "") for k, v in row.items()}
        for row in reader
        if any((v or "").strip() for v in row.values())
    ]


def classify(days_left: int, red_limit: int, amber_limit: int) -> str:
    if days_left < 0:
        return "SCADUTO"
    if days_left <= red_limit:
        return "ROSSO"
    if days_left <= amber_limit:
        return "GIALLO"
    return "OK"


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Controlla scadenze certificati ISO, tarature, verifiche e formazione."
    )
    parser.add_argument("--file", required=True, help="Percorso del file CSV scadenzario")
    parser.add_argument("--soglia-rosso", type=int, default=30, help="Soglia ROSSO in giorni")
    parser.add_argument("--soglia-giallo", type=int, default=60, help="Soglia GIALLO in giorni")
    parser.add_argument("--categoria", help="Filtra per categoria esatta (opzionale)")
    parser.add_argument("--solo-allerta", action="store_true", help="Mostra solo SCADUTO/ROSSO/GIALLO")
    parser.add_argument("--data-riferimento", help="Data riferimento YYYY-MM-DD (default oggi)")
    args = parser.parse_args()

    try:
        ref = parse_date(args.data_riferimento) if args.data_riferimento else dt.date.today()
        rows = read_csv(Path(args.file))
    except (OSError, ValueError) as exc:
        print(json.dumps({"errore": str(exc)}, ensure_ascii=False, indent=2), file=sys.stderr)
        return 1

    if args.soglia_rosso > args.soglia_giallo:
        print(
            json.dumps(
                {"errore": "soglia-rosso non può superare soglia-giallo"},
                ensure_ascii=False,
                indent=2,
            ),
            file=sys.stderr,
        )
        return 1

    items = []
    errors = []
    counts: Counter[str] = Counter()
    by_category: Counter[str] = Counter()

    for idx, row in enumerate(rows, start=2):
        categoria = (row.get("categoria") or "generale").strip()
        if args.categoria and categoria.lower() != args.categoria.strip().lower():
            continue
        elemento = row.get("elemento") or row.get("descrizione") or f"riga-{idx}"
        try:
            due = parse_date(row.get("data_scadenza"))
        except ValueError as exc:
            errors.append({"riga": idx, "elemento": elemento, "errore": str(exc)})
            continue
        days_left = (due - ref).days
        livello = classify(days_left, args.soglia_rosso, args.soglia_giallo)
        counts[livello] += 1
        if livello != "OK":
            by_category[categoria] += 1
        if args.solo_allerta and livello == "OK":
            continue
        items.append(
            {
                "livello": livello,
                "categoria": categoria,
                "elemento": elemento,
                "codice_matricola": row.get("codice_matricola", ""),
                "responsabile": row.get("responsabile", ""),
                "ente_fornitore": row.get("ente_fornitore", ""),
                "data_scadenza": due.isoformat(),
                "giorni_residui": days_left,
                "note": row.get("note", ""),
            }
        )

    items.sort(key=lambda item: (item["giorni_residui"], item["categoria"], item["elemento"]))
    payload = {
        "controllo": "scadenzario_iso",
        "data_riferimento": ref.isoformat(),
        "soglia_rosso_giorni": args.soglia_rosso,
        "soglia_giallo_giorni": args.soglia_giallo,
        "riepilogo": {
            "scaduti": counts["SCADUTO"],
            "rossi": counts["ROSSO"],
            "gialli": counts["GIALLO"],
            "ok": counts["OK"],
        },
        "allerte_per_categoria": dict(sorted(by_category.items())),
        "voci": items,
        "errori_lettura": errors,
    }
    print(json.dumps(payload, ensure_ascii=False, indent=2))
    has_critical = counts["SCADUTO"] > 0 or counts["ROSSO"] > 0 or bool(errors)
    return 2 if has_critical else 0


if __name__ == "__main__":
    raise SystemExit(main())
