"""The test run reaches the loopback address only."""

import socket

import pytest

_connect = socket.socket.connect


def _local_connect(sock, address):
    if isinstance(address, tuple) and address[0] not in (
        "127.0.0.1",
        "::1",
        "localhost",
    ):
        raise OSError(f"network is off in tests: {address[0]}")
    return _connect(sock, address)


@pytest.fixture(autouse=True)
def no_network(monkeypatch):
    monkeypatch.setattr(socket.socket, "connect", _local_connect)
