#Event sourcing + proyección derivada tipo CDC hacia una vista materializada.
#Relacionado con el capítulo 11 y capítulo 12.

from __future__ import annotations

from dataclasses import dataclass
from typing import Any


@dataclass
class Event:
    aggregate_id: str
    type: str
    payload: dict[str, Any]


class EventStore:
    def __init__(self) -> None:
        self.events: list[Event] = []

    def append(self, event: Event) -> None:
        self.events.append(event)


class CustomerProjection:
    def __init__(self) -> None:
        self.customers: dict[str, dict[str, Any]] = {}

    def apply(self, event: Event) -> None:
        customer = self.customers.setdefault(event.aggregate_id, {})
        if event.type == "CustomerCreated":
            customer.update(event.payload)
        elif event.type == "EmailChanged":
            customer["email"] = event.payload["email"]
        elif event.type == "CustomerDeactivated":
            customer["active"] = False


def main() -> None:
    store = EventStore()
    projection = CustomerProjection()

    events = [
        Event("cust-1", "CustomerCreated", {"name": "Gabriel", "email": "g@example.com", "active": True}),
        Event("cust-1", "EmailChanged", {"email": "gabriel@example.com"}),
        Event("cust-2", "CustomerCreated", {"name": "Ana", "email": "ana@example.com", "active": True}),
        Event("cust-2", "CustomerDeactivated", {}),
    ]

    print("--- Event log ---")
    for event in events:
        store.append(event)
        print(event)

    print("\n--- Proyección derivada (simulando CDC / materialized view) ---")
    for event in store.events:
        projection.apply(event)

    for customer_id, row in projection.customers.items():
        print(customer_id, "->", row)


if __name__ == "__main__":
    main()
