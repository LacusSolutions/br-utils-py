"""Exception hierarchy for the ``cnpj_fmt`` package.

This module re-exports the ``cnpj_fmt`` exception classes defined in
:mod:`br_utils_commons.exceptions`. The package bases extend
:class:`~br_utils_commons.CnpjUtilsTypeError` and
:class:`~br_utils_commons.CnpjUtilsException`, which extend the shared
:class:`~br_utils_commons.BrUtilsTypeError` and
:class:`~br_utils_commons.BrUtilsException` roots.
"""

from br_utils_commons import (
    CnpjFormatterException,
    CnpjFormatterInputLengthException,
    CnpjFormatterInputTypeError,
    CnpjFormatterOptionsForbiddenKeyCharacterException,
    CnpjFormatterOptionsHiddenRangeInvalidException,
    CnpjFormatterOptionsTypeError,
    CnpjFormatterTypeError,
)

__all__ = [
    "CnpjFormatterException",
    "CnpjFormatterInputLengthException",
    "CnpjFormatterInputTypeError",
    "CnpjFormatterOptionsForbiddenKeyCharacterException",
    "CnpjFormatterOptionsHiddenRangeInvalidException",
    "CnpjFormatterOptionsTypeError",
    "CnpjFormatterTypeError",
]
