#Detección de conflictos concurrentes con vector clocks.
#Relacionado con los capítulos 5 y 9.

from __future__ import annotations

from dataclasses import dataclass
from typing import Dict


VectorClock = Dict[str, int]


@dataclass
class VersionedValue:
    value: str
    clock: VectorClock


def happens_before(a: VectorClock, b: VectorClock) -> bool:
    keys = set(a) | set(b)
    less_or_equal = all(a.get(k, 0) <= b.get(k, 0) for k in keys)
    strictly_less = any(a.get(k, 0) < b.get(k, 0) for k in keys)
    return less_or_equal and strictly_less


def relation(left: VersionedValue, right: VersionedValue) -> str:
    if happens_before(left.clock, right.clock):
        return "left_before_right"
    if happens_before(right.clock, left.clock):
        return "right_before_left"
    return "conflict"


def main() -> None:
    v1 = VersionedValue("email=old@example.com", {"A": 1})
    v2 = VersionedValue("email=new@example.com", {"A": 2})
    v3 = VersionedValue("email=otro@example.com", {"A": 1, "B": 1})
    v4 = VersionedValue("email=conflicto@example.com", {"A": 2, "B": 2})
    v5 = VersionedValue("email=branch-b@example.com", {"A": 1, "B": 2})

    print("v1 vs v2:", relation(v1, v2))
    print("v3 vs v4:", relation(v3, v4))
    print("v4 vs v5:", relation(v4, v5))
    print("v2 vs v5:", relation(v2, v5), "<- concurrentes, requieren resolución")


if __name__ == "__main__":
    main()
