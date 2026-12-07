import argparse
import json
from pathlib import Path


def enumereaza(folder):
    d = Path(folder)
    def linii(nume):
        with open(d / nume, encoding="utf-8") as f:
            return [l.strip() for l in f if l.strip()
                    and not l.lstrip().startswith("#")]

    suid = sorted(set(linii("suid.txt")))
    sudo = linii("sudo.txt")
    cron = linii("crontab.txt")
    baza = set(linii("baza_suid.txt"))
    risc_suid = [p for p in suid if Path(p).name in {"python3", "awk"}]
    risc_sudo = [l for l in sudo if "NOPASSWD:" in l]
    utilizatori = sorted({l.split(":", 1)[0].strip() for l in sudo}
                         | {l.split(maxsplit=6)[5] for l in cron})
    return {"suid": suid, "sudo": sudo, "cron": cron,
            "risc_suid": risc_suid, "risc_sudo": risc_sudo,
            "risc_cron": [l for l in cron if l.split(maxsplit=6)[5] == "root"
                          and l.split(maxsplit=6)[6].startswith(
                              ("/tmp/", "/home/"))],
            "utilizatori": utilizatori,
            "suid_noi": sorted(set(suid) - baza)}


def main():
    p = argparse.ArgumentParser()
    p.add_argument("folder")
    r = enumereaza(p.parse_args().folder)
    for k in ("suid", "sudo", "cron"):
        print(f"{k}: {len(r[k])} gasite, {len(r['risc_' + k])} cu risc mare")
    print("utilizatori implicati:", ", ".join(r["utilizatori"]))
    with open("enum.json", "w", encoding="utf-8") as f:
        json.dump(r, f, indent=2, ensure_ascii=False)
    print("Raport salvat in enum.json")


if __name__ == "__main__":
    main()
