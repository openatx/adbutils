"""Fixed-size SYNC records can span socket reads."""
import datetime

import pytest

from adbutils import AdbConnection
from adbutils._proto import FileInfo


@pytest.fixture
def sync_with_short_reads(adb, monkeypatch):
    # TCP does not promise to return every byte requested by recv().
    recv = AdbConnection.recv
    monkeypatch.setattr(AdbConnection, "recv", lambda self, n: recv(self, min(3, n)))
    return adb.device(serial="123456").sync


def test_stat_reads_whole_header(sync_with_short_reads):
    assert sync_with_short_reads.stat("/short-reads") == FileInfo(
        0o100644, 12345, datetime.datetime.fromtimestamp(1700000000), "/short-reads"
    )


@pytest.mark.parametrize("path", ["/short-reads", "/short-done"])
def test_list_reads_whole_header(sync_with_short_reads, path):
    assert sync_with_short_reads.list(path) == [
        FileInfo(0o100644, 12345, datetime.datetime.fromtimestamp(1700000000), "sample.txt")
    ]
