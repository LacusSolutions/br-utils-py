"""Exception hierarchy for the ``cnpj_dv`` package.

This module re-exports the ``cnpj_dv`` exception classes defined in
:mod:`br_utils_commons.exceptions`. The package bases extend
:class:`~br_utils_commons.CnpjUtilsTypeError` and
:class:`~br_utils_commons.CnpjUtilsException`, which extend the shared
:class:`~br_utils_commons.BrUtilsTypeError` and
:class:`~br_utils_commons.BrUtilsException` roots.
"""

from br_utils_commons import (
    CnpjCheckDigitsException,
    CnpjCheckDigitsInputInvalidException,
    CnpjCheckDigitsInputLengthException,
    CnpjCheckDigitsInputTypeError,
    CnpjCheckDigitsTypeError,
)

__all__ = [
    "CnpjCheckDigitsException",
    "CnpjCheckDigitsInputInvalidException",
    "CnpjCheckDigitsInputLengthException",
    "CnpjCheckDigitsInputTypeError",
    "CnpjCheckDigitsTypeError",
]
