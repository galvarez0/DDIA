#Simulación de líder-seguidor con retraso de replicación y lectura stale.
#Relacionado con el capítulo 5.

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any


@dataclass
class Follower:
    name: str
    store: dict[str, Any] = field(default_factory=dict)
    queue: list[tuple[str, Any]] = field(default_factory=list)

    def enqueue(self, key: str, value: Any) -> None:
        self.queue.append((key, value))

    def catch_up_one(self) -> None:
        if self.queue:
            key, value = self.queue.pop(0)
            self.store[key] = value

    def read(self, key: str) -> Any | None:
        return self.store.get(key)


@dataclass
class Leader:
    store: dict[str, Any] = field(default_factory=dict)
    followers: list[Follower] = field(default_factory=list)

    def write(self, key: str, value: Any) -> None:
        self.store[key] = value
        for follower in self.followers:
            follower.enqueue(key, value)

    def read(self, key: str) -> Any | None:
        return self.store.get(key)


def main() -> None:
    follower_a = Follower("replica-a")
    follower_b = Follower("replica-b")
    leader = Leader(followers=[follower_a, follower_b])

    leader.write("pedido:100", {"estado": "creado"})
    follower_a.catch_up_one()
    follower_b.catch_up_one()

    leader.write("pedido:100", {"estado": "pagado"})

    print("Lectura en líder:", leader.read("pedido:100"))
    print("Lectura en follower_a antes de sincronizar:", follower_a.read("pedido:100"))
    print("Lectura en follower_b antes de sincronizar:", follower_b.read("pedido:100"))

    follower_a.catch_up_one()
    follower_b.catch_up_one()

    print("\nDespués de aplicar el retraso de replicación:")
    print("Lectura en follower_a:", follower_a.read("pedido:100"))
    print("Lectura en follower_b:", follower_b.read("pedido:100"))


if __name__ == "__main__":
    main()
