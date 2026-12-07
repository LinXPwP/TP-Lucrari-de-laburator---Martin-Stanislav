import argparse
import json
import socket


def recon(tinta):
    raport = {"tinta": tinta, "A": [], "AAAA": []}
    try:
        for familie, _, _, _, adresa in socket.getaddrinfo(tinta, None):
            cheie = "A" if familie == socket.AF_INET else "AAAA"
            if adresa[0] not in raport[cheie]:
                raport[cheie].append(adresa[0])
    except socket.gaierror as e:
        raport["eroare"] = str(e)
    return raport


def main():
    p = argparse.ArgumentParser()
    p.add_argument("tinta")
    p.add_argument("--json", action="store_true")
    a = p.parse_args()
    r = recon(a.tinta)
    print(json.dumps(r, indent=2) if a.json else r)


if __name__ == "__main__":
    main()
