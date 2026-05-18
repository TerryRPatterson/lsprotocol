# Copyright (c) Microsoft Corporation. All rights reserved.
# Licensed under the MIT License.

import hamcrest
import pytest

from lsprotocol import types as lsp


def _pos(line, char):
    return lsp.Position(line=line, character=char)


def _range(sl, sc, el, ec):
    return lsp.Range(start=_pos(sl, sc), end=_pos(el, ec))


def _loc(uri, sl, sc, el, ec):
    return lsp.Location(uri=uri, range=_range(sl, sc, el, ec))


@pytest.mark.parametrize(
    ("a", "b", "expected"),
    [
        (_loc("some_path", 1, 23, 4, 56), _loc("some_path", 1, 23, 4, 56), True),
        (_loc("some_path", 1, 23, 4, 56), _loc("some_path2", 1, 23, 4, 56), False),
        (_loc("some_path", 1, 23, 4, 56), _loc("some_path", 1, 23, 8, 91), False),
    ],
)
def test_location_equality(a, b, expected):
    hamcrest.assert_that(a == b, hamcrest.is_(expected))


def test_location_repr():
    a = _loc("some_path", 1, 23, 4, 56)
    hamcrest.assert_that(f"{a!r}", hamcrest.is_("some_path:1:23-4:56"))
