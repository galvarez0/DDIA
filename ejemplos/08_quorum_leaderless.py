#Simulación de lecturas/escrituras con quórum en un sistema sin líder.
#Relacionado con el capítulo 5.

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any


@dataclass
class Replica:
    name: str
    value: Any = None
    version: int = 0
    available: bool = True

    def write(self, value: Any, version: int) -> bool:
        if not self.available:
            return False
        self.value = value
        self.version = version
        return True

    def read(self) -> tuple[int, Any] | None:
        if not self.available:
            return None
        return self.version, self.value


@dataclass
class LeaderlessStore:
    replicas: list[Replica] = field(default_factory=list)
    version: int = 0

    def write(self, value: Any, w: int) -> bool:
        self.version += 1
        acknowledgements = 0
        for replica in self.replicas:
            if replica.write(value, self.version):
                acknowledgements += 1
        return acknowledgements >= w

    def read(self, r: int) -> tuple[int, Any] | None:
        responses = [result for replica in self.replicas if (result := replica.read()) is not None]
        if len(responses) < r:
            return None
        return max(responses, key=lambda item: item[0])


def main() -> None:
    replicas = [Replica("r1"), Replica("r2"), Replica("r3")]
    store = LeaderlessStore(replicas)

    print("Escritura inicial con W=2:", store.write({"stock": 10}, w=2))
    print("Lectura con R=2:", store.read(r=2))

    replicas[2].available = False
    print("\nReplica r3 cae.")
    print("Escritura con W=2 mientras una réplica está caída:", store.write({"stock": 8}, w=2))
    print("Lectura con R=2:", store.read(r=2))

    replicas[2].available = True
    print("\nr3 vuelve, pero está desactualizada hasta ser reparada.")
    for replica in replicas:
        print(replica.name, "->", (replica.version, replica.value))


if __name__ == "__main__":
    main()
