# Copyright (c) Microsoft Corporation. All rights reserved.
# Licensed under the MIT License.

import hamcrest
import pytest

from lsprotocol import types as lsp


def _pos(line, char):
    return lsp.Position(line=line, character=char)


def _range(sl, sc, el, ec):
    return lsp.Range(start=_pos(sl, sc), end=_pos(el, ec))


@pytest.mark.parametrize(
    ("a", "b", "expected"),
    [
        (_range(1, 23, 4, 56), _range(1, 23, 4, 56), True),
        (_range(1, 23, 4, 56), _range(1, 23, 4, 57), False),
        (_range(1, 23, 4, 56), _range(1, 23, 7, 56), False),
    ],
)
def test_range_equality(a, b, expected):
    hamcrest.assert_that(a == b, hamcrest.is_(expected))


def test_range_repr():
    a = _range(1, 23, 4, 56)
    hamcrest.assert_that(f"{a!r}", hamcrest.is_("1:23-4:56"))
