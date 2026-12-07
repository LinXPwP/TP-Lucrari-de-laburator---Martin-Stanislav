from pathlib import Path
from arsenal.privesc.enum import enumereaza
from arsenal.privesc.diferenta import diferenta

MISIUNE = Path(__file__).resolve().parents[1] / "misiune"


def test_enum():
    r = enumereaza(MISIUNE)
    assert len(r["suid"]) == 6
    assert len(r["risc_suid"]) == 2
    assert len(r["risc_sudo"]) == 1


def test_diferenta():
    assert diferenta(MISIUNE) == ["/usr/bin/awk", "/usr/bin/python3"]
