#Ejemplo de pérdida de actualización y una versión corregida con locking.
#Relacionado con el capítulo 7.

from __future__ import annotations

import threading
import time
from dataclasses import dataclass, field


@dataclass
class BankAccount:
    balance: int = 100
    lock: threading.Lock = field(default_factory=threading.Lock)

    def deposit_without_lock(self, amount: int) -> None:
        current = self.balance
        time.sleep(0.01)
        self.balance = current + amount

    def deposit_with_lock(self, amount: int) -> None:
        with self.lock:
            current = self.balance
            time.sleep(0.01)
            self.balance = current + amount


def run_without_lock() -> int:
    account = BankAccount()
    threads = [threading.Thread(target=account.deposit_without_lock, args=(50,)) for _ in range(2)]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join()
    return account.balance


def run_with_lock() -> int:
    account = BankAccount()
    threads = [threading.Thread(target=account.deposit_with_lock, args=(50,)) for _ in range(2)]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join()
    return account.balance


def main() -> None:
    print("Saldo esperado si dos depósitos de 50 se aplican sobre 100: 200")
    print("Resultado sin control de concurrencia:", run_without_lock())
    print("Resultado con lock:", run_with_lock())


if __name__ == "__main__":
    main()
