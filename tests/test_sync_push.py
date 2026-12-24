# coding: utf-8
#

import pytest

import adbutils
from adbutils.errors import AdbConnectionError


def test_push_error_has_message_from_device(adb: adbutils.AdbClient):
    """A refused push must report the reason sent by adbd, not only "FAIL"."""
    d = adb.device(serial="123456")
    with pytest.raises(adbutils.AdbError) as exc_info:
        d.sync.push(b"x" * 5000, "/system/readonly.txt")

    assert exc_info.value.args == (
        "couldn't create file: Read-only file system",
        "/system/readonly.txt",
    )


def test_push_error_reply_is_truncated(adb: adbutils.AdbClient):
    """A connection lost after FAIL is a connection error, not an empty message."""
    d = adb.device(serial="123456")
    with pytest.raises(AdbConnectionError):
        d.sync.push(b"x" * 5000, "/system/truncated.txt")
