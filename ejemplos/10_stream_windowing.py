#Ventanas de tiempo sobre un flujo de eventos.
#Relacionado con el capítulo 11.

from __future__ import annotations

from collections import defaultdict
from dataclasses import dataclass
from datetime import datetime, timedelta


@dataclass
class Event:
    ts: datetime
    user_id: str
    action: str


def tumbling_window_start(ts: datetime, size_minutes: int) -> datetime:
    minute_bucket = (ts.minute // size_minutes) * size_minutes
    return ts.replace(minute=minute_bucket, second=0, microsecond=0)


def main() -> None:
    events = [
        Event(datetime(2025, 3, 1, 10, 0, 10), "u1", "click"),
        Event(datetime(2025, 3, 1, 10, 1, 5), "u2", "click"),
        Event(datetime(2025, 3, 1, 10, 4, 59), "u1", "view"),
        Event(datetime(2025, 3, 1, 10, 5, 1), "u3", "click"),
        Event(datetime(2025, 3, 1, 10, 6, 0), "u1", "click"),
    ]

    counts: dict[tuple[datetime, str], int] = defaultdict(int)
    size_minutes = 5

    for event in events:
        window = tumbling_window_start(event.ts, size_minutes)
        counts[(window, event.action)] += 1

    print("Conteos por ventana tumbling de 5 minutos:")
    for (window, action), total in sorted(counts.items()):
        end = window + timedelta(minutes=size_minutes)
        print(f"{window.time()} - {end.time()} | {action}: {total}")


if __name__ == "__main__":
    main()
