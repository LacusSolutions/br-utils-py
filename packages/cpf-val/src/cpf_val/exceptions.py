"""Exception hierarchy for the ``cpf_val`` package.

This module re-exports the ``cpf_val`` exception classes defined in
:mod:`br_utils_commons.exceptions`. The package bases extend
:class:`~br_utils_commons.CpfUtilsTypeError` and
:class:`~br_utils_commons.CpfUtilsException`, which extend the shared
:class:`~br_utils_commons.BrUtilsTypeError` and
:class:`~br_utils_commons.BrUtilsException` roots.
"""

from br_utils_commons import (
    CpfValidatorException,
    CpfValidatorInputTypeError,
    CpfValidatorTypeError,
)

__all__ = [
    "CpfValidatorException",
    "CpfValidatorInputTypeError",
    "CpfValidatorTypeError",
]
