"""Exception hierarchy for the ``cpf_dv`` package.

This module re-exports the ``cpf_dv`` exception classes defined in
:mod:`br_utils_commons.exceptions`. The package bases extend
:class:`~br_utils_commons.CpfUtilsTypeError` and
:class:`~br_utils_commons.CpfUtilsException`, which extend the shared
:class:`~br_utils_commons.BrUtilsTypeError` and
:class:`~br_utils_commons.BrUtilsException` roots.
"""

from br_utils_commons import (
    CpfCheckDigitsException,
    CpfCheckDigitsInputInvalidException,
    CpfCheckDigitsInputLengthException,
    CpfCheckDigitsInputTypeError,
    CpfCheckDigitsTypeError,
)

__all__ = [
    "CpfCheckDigitsException",
    "CpfCheckDigitsInputInvalidException",
    "CpfCheckDigitsInputLengthException",
    "CpfCheckDigitsInputTypeError",
    "CpfCheckDigitsTypeError",
]
