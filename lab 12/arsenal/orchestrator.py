import argparse
from arsenal.unelte.amprenta import Amprenta
from arsenal.unelte.codare import Codare
from arsenal.unelte.lungime import Lungime


def ruleaza_tot(tinta):
    unelte = [Amprenta(tinta), Codare(tinta), Lungime(tinta)]
    raport = {}
    for u in unelte:
        try:
            raport[u.nume] = u.ruleaza()
        except Exception as e:
            raport[u.nume] = f"eroare: {e}"
    return raport


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("tinta")
    args = parser.parse_args()
    for nume, rezultat in ruleaza_tot(args.tinta).items():
        print(f"{nume}: {rezultat}")


if __name__ == "__main__":
    main()
