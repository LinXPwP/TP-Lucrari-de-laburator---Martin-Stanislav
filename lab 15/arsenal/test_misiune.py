from pathlib import Path
from arsenal.orchestrator import ruleaza_misiune
from arsenal.forensics.amprente import tip

MISIUNE = Path(__file__).resolve().parent / "misiune"


def test_gif():
    assert tip(b"GIF89a") == "GIF"


def test_misiune():
    r = ruleaza_misiune(MISIUNE)
    assert set(r) == {"privesc", "aparare", "windows", "forensics"}
    assert r["aparare"] == [("198.51.100.23", 12)]
    assert len(r["windows"]) == 2
    assert any(f["tip"] == "GIF" for f in r["forensics"])
