# Copyright (c) Microsoft Corporation. All rights reserved.
# Licensed under the MIT License.

# These constants define the valid ranges for LSP integer types.
# Validation is handled by pydantic via Annotated types (Integer/Uinteger)
# in the generated types module.

INTEGER_MIN_VALUE = -(2**31)
INTEGER_MAX_VALUE = 2**31 - 1

UINTEGER_MIN_VALUE = 0
UINTEGER_MAX_VALUE = 2**31 - 1
