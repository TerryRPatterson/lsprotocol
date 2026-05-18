# Copyright (c) Microsoft Corporation. All rights reserved.
# Licensed under the MIT License.

import hamcrest
import pytest

from lsprotocol import types as lsp

TEST_DATA = [
    {
        "id": 1,
        "result": [{"name": "test", "kind": 1, "location": {"uri": "test"}}],
        "jsonrpc": "2.0",
    },
    {
        "id": 1,
        "result": [
            {
                "name": "test",
                "kind": 1,
                "location": {
                    "uri": "test",
                    "range": {
                        "start": {"line": 1, "character": 1},
                        "end": {"line": 1, "character": 1},
                    },
                },
            }
        ],
        "jsonrpc": "2.0",
    },
    {
        "id": 1,
        "result": [{"name": "test", "kind": 1, "location": {"uri": "test"}, "data": 1}],
        "jsonrpc": "2.0",
    },
    {
        "id": 1,
        "result": [
            {
                "name": "test",
                "kind": 1,
                "location": {
                    "uri": "test",
                    "range": {
                        "start": {"line": 1, "character": 1},
                        "end": {"line": 1, "character": 1},
                    },
                },
                "deprecated": True,
            }
        ],
        "jsonrpc": "2.0",
    },
]


@pytest.mark.parametrize("data", TEST_DATA)
def test_workspace_symbols(data):
    obj = lsp.WorkspaceSymbolResponse.model_validate(data)
    hamcrest.assert_that(obj, hamcrest.instance_of(lsp.WorkspaceSymbolResponse))
    hamcrest.assert_that(
        obj.model_dump(mode="json", by_alias=True),
        hamcrest.is_(data),
    )
