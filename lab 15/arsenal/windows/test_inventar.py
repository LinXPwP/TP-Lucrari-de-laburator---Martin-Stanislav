from arsenal.windows.inventar import Proces


def test_proces():
    assert Proces(1, "x.exe", "dev", r"C:\Users\dev\Temp\x.exe").suspect()
    assert not Proces(2, "x.exe", "SYSTEM", r"C:\Windows\System32\x.exe").suspect()
