import argparse
from pathlib import Path


def diferenta(folder):
    d = Path(folder)
    def citeste(nume):
        with open(d / nume, encoding="utf-8") as f:
            return {l.strip() for l in f if l.strip()}
    return sorted(citeste("suid.txt") - citeste("baza_suid.txt"))


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("folder")
    print(diferenta(p.parse_args().folder))
