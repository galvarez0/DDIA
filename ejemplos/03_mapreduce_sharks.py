#Versión práctica del ejemplo de observaciones marinas y conteo mensual de tiburones.
#Relacionado con el capítulo 2 y capítulo 10.

from __future__ import annotations

from collections import defaultdict
from dataclasses import dataclass
from datetime import datetime


@dataclass
class Observation:
    family: str
    observation_timestamp: datetime
    num_animals: int


def map_stage(observations: list[Observation]) -> list[tuple[str, int]]:
    mapped: list[tuple[str, int]] = []
    for obs in observations:
        if obs.family != "Sharks":
            continue
        month_key = obs.observation_timestamp.strftime("%Y-%m")
        mapped.append((month_key, obs.num_animals))
    return mapped


def reduce_stage(mapped: list[tuple[str, int]]) -> dict[str, int]:
    totals: dict[str, int] = defaultdict(int)
    for month_key, count in mapped:
        totals[month_key] += count
    return dict(sorted(totals.items()))


def main() -> None:
    observations = [
        Observation("Sharks", datetime(2025, 1, 3, 10, 0), 2),
        Observation("Dolphins", datetime(2025, 1, 5, 11, 0), 8),
        Observation("Sharks", datetime(2025, 1, 18, 9, 0), 5),
        Observation("Sharks", datetime(2025, 2, 2, 14, 0), 1),
        Observation("Whales", datetime(2025, 2, 7, 8, 0), 1),
        Observation("Sharks", datetime(2025, 2, 19, 16, 0), 4),
    ]

    mapped = map_stage(observations)
    reduced = reduce_stage(mapped)

    print("--- Fase map ---")
    for item in mapped:
        print(item)

    print("\n--- Fase reduce ---")
    for month, total in reduced.items():
        print(f"{month}: {total} tiburones")


if __name__ == "__main__":
    main()
