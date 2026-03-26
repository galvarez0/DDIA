#Cálculo de media, mediana, p95 y p99 para mostrar por qué los percentiles importan.
#Relacionado con el capítulo 1.

from __future__ import annotations

import random
from statistics import mean, median


def percentile(values: list[float], p: float) -> float:
    if not values:
        raise ValueError("No hay datos")
    ordered = sorted(values)
    index = max(0, min(len(ordered) - 1, int(round((p / 100) * (len(ordered) - 1)))))
    return ordered[index]


def main() -> None:
    random.seed(42)
    response_times_ms = [random.uniform(80, 140) for _ in range(190)]
    response_times_ms += [random.uniform(700, 1600) for _ in range(10)]

    print("Solicitudes totales:", len(response_times_ms))
    print(f"Media:   {mean(response_times_ms):.2f} ms")
    print(f"Mediana: {median(response_times_ms):.2f} ms")
    print(f"p95:     {percentile(response_times_ms, 95):.2f} ms")
    print(f"p99:     {percentile(response_times_ms, 99):.2f} ms")

    print("\nInterpretación:")
    print("La media se ve moderada, pero p95 y p99 muestran la cola lenta.")
    print("Ese es el punto del libro: promediar puede esconder problemas reales de experiencia de usuario.")


if __name__ == "__main__":
    main()
