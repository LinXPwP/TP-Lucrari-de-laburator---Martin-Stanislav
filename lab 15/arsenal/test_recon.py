import socket
from arsenal.recon import recon


def test_recon(monkeypatch):
    def raspuns(*args):
        return [(socket.AF_INET, 1, 6, "", ("192.0.2.1", 0))]
    monkeypatch.setattr(socket, "getaddrinfo", raspuns)
    assert recon("example.com")["A"] == ["192.0.2.1"]
