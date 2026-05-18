# Copyright (c) Microsoft Corporation. All rights reserved.
# Licensed under the MIT License.

import json

from lsprotocol import types


def to_json(
    obj: types.MESSAGE_TYPES,
    method: str = None,
) -> str:
    """Converts a given LSP message object to JSON string."""
    return json.dumps(obj.model_dump(mode="json", by_alias=True))


def from_json(json_str: str, method: str = None) -> types.MESSAGE_TYPES:
    """Parses a given JSON string and returns an LSP message object."""
    obj = json.loads(json_str)

    if method is None:
        method = obj.get("method", None)

    if "result" in obj:
        if method is None:
            raise ValueError("`method` must not be None for response type objects.")
        obj_type = types.METHOD_TO_TYPES[method][1]
    elif "error" in obj:
        obj_type = types.ResponseErrorMessage
    else:
        obj_type = types.METHOD_TO_TYPES[method][0]
    return obj_type.model_validate(obj)
