#Log append-only, compacción simple e índices en memoria.
#Inspirado en el ejemplo de `db_set` / `db_get` del capítulo 3.

from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path
from typing import Any


BASE_DIR = Path(__file__).resolve().parents[1]
DATA_DIR = BASE_DIR / "data"
LOG_PATH = DATA_DIR / "append_only_db.log"
COMPACTED_PATH = DATA_DIR / "append_only_db.compacted.log"


@dataclass
class AppendOnlyKV:
    path: Path

    def __post_init__(self) -> None:
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.path.touch(exist_ok=True)
        self.index: dict[str, int] = {}
        self._rebuild_index()

    def _rebuild_index(self) -> None:
        self.index.clear()
        with self.path.open("rb") as fh:
            while True:
                offset = fh.tell()
                line = fh.readline()
                if not line:
                    break
                key, _ = json.loads(line)
                self.index[key] = offset

    def set(self, key: str, value: Any) -> None:
        record = json.dumps([key, value], ensure_ascii=False)
        with self.path.open("a", encoding="utf-8") as fh:
            offset = fh.tell()
            fh.write(record + "\n")
        self.index[key] = offset

    def get(self, key: str) -> Any | None:
        offset = self.index.get(key)
        if offset is None:
            return None
        with self.path.open("r", encoding="utf-8") as fh:
            fh.seek(offset)
            line = fh.readline()
        _, value = json.loads(line)
        return value

    def compact(self, destination: Path) -> None:
        latest: dict[str, Any] = {}
        with self.path.open("r", encoding="utf-8") as fh:
            for line in fh:
                key, value = json.loads(line)
                latest[key] = value

        with destination.open("w", encoding="utf-8") as fh:
            for key, value in latest.items():
                fh.write(json.dumps([key, value], ensure_ascii=False) + "\n")


def main() -> None:
    db = AppendOnlyKV(LOG_PATH)
    db.set("42", {"ciudad": "Guatemala", "atracciones": ["Oakland"]})
    db.set("7", {"ciudad": "Peten", "atracciones": ["Tikal", "Flores"]})
    db.set("42", {"ciudad": "Guatemala", "atracciones": ["Mi natal Cayalá", "La Linea"]})

    print("--- Lecturas usando índice en memoria ---")
    print("clave=42 ->", db.get("42"))
    print("clave=7  ->", db.get("7"))
    print("clave=99 ->", db.get("99"))

    print("\n--- Contenido del log append-only ---")
    print(LOG_PATH.read_text(encoding="utf-8"))

    db.compact(COMPACTED_PATH)
    print("--- Log compactado ---")
    print(COMPACTED_PATH.read_text(encoding="utf-8"))


if __name__ == "__main__":
    main()
