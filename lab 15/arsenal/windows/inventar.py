import argparse
import json
from dataclasses import dataclass
from pathlib import Path


@dataclass
class Proces:
    pid: int
    nume: str
    user: str
    cale: str

    def suspect(self):
        cale = self.cale.lower()
        return "\\temp\\" in cale or "\\roaming\\" in cale


class Inventar:
    def __init__(self, procese):
        self.procese = procese

    @classmethod
    def din_json(cls, cale):
        with open(cale, encoding="utf-8") as f:
            return cls([Proces(**p) for p in json.load(f)])

    def suspecte(self):
        return [p for p in self.procese if p.suspect()]


@dataclass
class Eveniment:
    id: int
    nivel: str
    sursa: str
    cont: str
    mesaj: str

    def alarma(self):
        return self.nivel.lower() in {"warning", "critical"}


def citeste_evenimente(cale):
    with open(cale, encoding="utf-8") as f:
        return [Eveniment(**e) for e in json.load(f)]


def main():
    p = argparse.ArgumentParser()
    p.add_argument("folder")
    d = Path(p.parse_args().folder)
    inv = Inventar.din_json(d / "procese.json")
    sus = inv.suspecte()
    print(f"Procese: {len(inv.procese)} | suspecte: {len(sus)}")
    for x in sus:
        print(f"  [{x.pid}] {x.nume} ({x.user}) {x.cale}")
    ev = citeste_evenimente(d / "evenimente.json")
    alarme = [e for e in ev if e.alarma()]
    print(f"Evenimente: {len(ev)} | alarma: {len(alarme)}")
    for e in alarme:
        print(f"  {e.id} [{e.nivel}] {e.cont}: {e.mesaj}")


if __name__ == "__main__":
    main()
