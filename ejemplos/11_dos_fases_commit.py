#Simulación pedagógica de two-phase commit.
#Relacionado con el capítulo 9.

from __future__ import annotations

from dataclasses import dataclass


@dataclass
class Participant:
    name: str
    prepared: bool = False
    committed: bool = False
    should_vote_yes: bool = True

    def prepare(self) -> bool:
        self.prepared = self.should_vote_yes
        return self.prepared

    def commit(self) -> None:
        if self.prepared:
            self.committed = True

    def abort(self) -> None:
        self.prepared = False
        self.committed = False


class Coordinator:
    def __init__(self, participants: list[Participant]) -> None:
        self.participants = participants

    def run(self) -> str:
        votes = [participant.prepare() for participant in self.participants]
        if all(votes):
            for participant in self.participants:
                participant.commit()
            return "COMMIT"
        for participant in self.participants:
            participant.abort()
        return "ABORT"


def main() -> None:
    print("--- Caso exitoso ---")
    ok = Coordinator([Participant("db-pedidos"), Participant("db-pagos")])
    print("Resultado:", ok.run())
    for p in ok.participants:
        print(p)

    print("\n--- Caso con voto negativo ---")
    fail = Coordinator([Participant("db-pedidos"), Participant("db-pagos", should_vote_yes=False)])
    print("Resultado:", fail.run())
    for p in fail.participants:
        print(p)


if __name__ == "__main__":
    main()
