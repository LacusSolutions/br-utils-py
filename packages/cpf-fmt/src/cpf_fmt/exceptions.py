"""Exception hierarchy for the ``cpf_fmt`` package.

This module re-exports the ``cpf_fmt`` exception classes defined in
:mod:`br_utils_commons.exceptions`. The package bases extend
:class:`~br_utils_commons.CpfUtilsTypeError` and
:class:`~br_utils_commons.CpfUtilsException`, which extend the shared
:class:`~br_utils_commons.BrUtilsTypeError` and
:class:`~br_utils_commons.BrUtilsException` roots.
"""

from br_utils_commons import (
    CpfFormatterException,
    CpfFormatterInputLengthException,
    CpfFormatterInputTypeError,
    CpfFormatterOptionsForbiddenKeyCharacterException,
    CpfFormatterOptionsHiddenRangeInvalidException,
    CpfFormatterOptionsTypeError,
    CpfFormatterTypeError,
)

__all__ = [
    "CpfFormatterException",
    "CpfFormatterInputLengthException",
    "CpfFormatterInputTypeError",
    "CpfFormatterOptionsForbiddenKeyCharacterException",
    "CpfFormatterOptionsHiddenRangeInvalidException",
    "CpfFormatterOptionsTypeError",
    "CpfFormatterTypeError",
]
