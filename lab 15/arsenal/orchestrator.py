import argparse
import json
import os
from dataclasses import asdict
from arsenal.privesc.enum import enumereaza
from arsenal.aparare.parse_auth import citeste_esecuri, pe_ip
from arsenal.aparare.detector import suspecti
from arsenal.windows.inventar import Inventar
from arsenal.forensics.amprente import scaneaza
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


def ruleaza_misiune(d):
    raport = {}
    try:
        raport["privesc"] = enumereaza(d)
    except Exception as e:
        raport["privesc"] = f"eroare: {e}"
    try:
        cale = os.path.join(d, "auth.log")
        raport["aparare"] = suspecti(pe_ip(citeste_esecuri(cale)))
    except Exception as e:
        raport["aparare"] = f"eroare: {e}"
    try:
        cale = os.path.join(d, "procese.json")
        raport["windows"] = [asdict(p) for p in Inventar.din_json(cale).suspecte()]
    except Exception as e:
        raport["windows"] = f"eroare: {e}"
    try:
        raport["forensics"] = scaneaza(os.path.join(d, "probe"))
    except Exception as e:
        raport["forensics"] = f"eroare: {e}"
    return raport


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("tinta")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    if os.path.isdir(args.tinta):
        raport = ruleaza_misiune(args.tinta)
        with open("raport_misiune.json", "w", encoding="utf-8") as f:
            json.dump(raport, f, indent=2, ensure_ascii=False)
        if args.json:
            print(json.dumps(raport, indent=2, ensure_ascii=False))
        else:
            print("Raport salvat in raport_misiune.json")
        return
    if args.json:
        print(json.dumps(ruleaza_tot(args.tinta), indent=2))
        return
    for nume, rezultat in ruleaza_tot(args.tinta).items():
        print(f"{nume}: {rezultat}")


if __name__ == "__main__":
    main()
