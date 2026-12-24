# coding: utf-8
#

from unittest.mock import Mock

import pytest

from adbutils._proto import FileInfo
from adbutils.sync import Sync


@pytest.mark.parametrize("mode, exists", [
    (0o100644, True),  # file with mtime 0, stat() returns mtime=None
    (0o040755, True),
    (0, False),
])
def test_exists_without_mtime(monkeypatch, mode, exists):
    sync = Sync(Mock())
    monkeypatch.setattr(sync, "stat", lambda path: FileInfo(mode, 0, None, path))
    assert sync.exists("/apex/some/file") is exists
