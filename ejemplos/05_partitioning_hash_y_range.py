#Comparación entre particionamiento por rango y por hash, además de hot spots.
#Relacionado con el capítulo 6.

from __future__ import annotations

from collections import Counter
from hashlib import md5


NODES = ["nodo-a", "nodo-b", "nodo-c", "nodo-d"]


def range_partition(user_id: int) -> str:
    if user_id < 2500:
        return "nodo-a"
    if user_id < 5000:
        return "nodo-b"
    if user_id < 7500:
        return "nodo-c"
    return "nodo-d"


def hash_partition(user_id: int) -> str:
    digest = md5(str(user_id).encode("utf-8")).hexdigest()
    index = int(digest, 16) % len(NODES)
    return NODES[index]


def main() -> None:
    uniform_ids = list(range(1, 10_001))
    hot_ids = [9999] * 4000 + list(range(1, 6001))

    for name, ids in [("Distribución uniforme", uniform_ids), ("Con hot spot", hot_ids)]:
        print(f"\n=== {name} ===")
        range_counts = Counter(range_partition(user_id) for user_id in ids)
        hash_counts = Counter(hash_partition(user_id) for user_id in ids)

        print("Por rango:")
        for node in NODES:
            print(f"  {node}: {range_counts[node]}")

        print("Por hash:")
        for node in NODES:
            print(f"  {node}: {hash_counts[node]}")


if __name__ == "__main__":
    main()
