"""The test run reaches the loopback address only."""

import socket

import pytest
from site_project import build, copy_project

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


@pytest.fixture(scope="session")
def built_site(tmp_path_factory):
    """Build and assemble the whole site once, in a copy of the project."""
    return build(copy_project(tmp_path_factory.mktemp("site")))
