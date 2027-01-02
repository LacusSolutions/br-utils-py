"""Shared exception hierarchy for BR Utils packages.

The tree has two parallel roots:

- :class:`BrUtilsException` (extends :class:`Exception`) for invalid data and
  business-rule failures. Domain roots :class:`CnpjUtilsException` and
  :class:`CpfUtilsException` group each document family; package bases such as
  :class:`CnpjFormatterException` extend their domain root.
- :class:`BrUtilsTypeError` (extends :class:`TypeError`) for incorrect API
  usage. Domain roots :class:`CnpjUtilsTypeError` and
  :class:`CpfUtilsTypeError` mirror the same structure for type errors.

Base classes subclass :class:`ABC` to document abstract intent without adding
abstract methods that would block subclass construction. Concrete exceptions
live under their package base and keep the same names, attributes, and
messages they expose from their component packages.
"""

from __future__ import annotations

import json
from abc import ABC
from collections.abc import Sequence
from typing import Any

from .describe_type import describe_type


def _format_actual_input(actual_input: Any) -> str:
    """Format the original input for inclusion in an exception message."""
    if isinstance(actual_input, str):
        return f'"{actual_input}"'

    return json.dumps(actual_input, separators=(",", ":"), ensure_ascii=False)


def _describe_actual_type(value: Any) -> str:
    """Return a basic type label for ``describe_type`` error messages."""
    actual_type = describe_type(value)

    if actual_type == "dict":
        return "object"

    return actual_type


def _format_length_exception_input(actual_input: Any) -> str:
    """Summarize the original input for length-exception messages."""
    if isinstance(actual_input, str):
        return f'"{actual_input}"'

    if isinstance(actual_input, Sequence):
        return f"sequence[{len(actual_input)}]"

    return repr(actual_input)


class BrUtilsException(Exception, ABC):
    """Base class for all BR Utils domain exceptions.

    Concrete exceptions extend the CPF or CNPJ domain root
    (:class:`CpfUtilsException` or :class:`CnpjUtilsException`). Subclassing
    :class:`ABC` documents the abstract intent without blocking construction.
    """


class BrUtilsTypeError(TypeError, ABC):
    """Base class for all BR Utils type errors.

    Concrete type errors extend the CPF or CNPJ domain root
    (:class:`CpfUtilsTypeError` or :class:`CnpjUtilsTypeError`). Subclassing
    :class:`ABC` documents the abstract intent without blocking construction.
    """


class CnpjUtilsException(BrUtilsException, ABC):
    """Base exception for all CNPJ-related BR Utils exceptions."""


class CnpjUtilsTypeError(BrUtilsTypeError, ABC):
    """Base type error for all CNPJ-related BR Utils type errors."""


class CpfUtilsException(BrUtilsException, ABC):
    """Base exception for all CPF-related BR Utils exceptions."""


class CpfUtilsTypeError(BrUtilsTypeError, ABC):
    """Base type error for all CPF-related BR Utils type errors."""


class CnpjCheckDigitsTypeError(CnpjUtilsTypeError, ABC):
    """Base error for all ``cnpj-dv`` type-related errors.

    Extends :class:`CnpjUtilsTypeError` and serves as the base for all type
    validation errors in the CNPJ check digits calculation. Stores
    ``actual_input``, ``actual_type``, and ``expected_type``.
    """

    def __init__(
        self,
        actual_input: Any,
        actual_type: str,
        expected_type: str,
        message: str,
    ) -> None:
        super().__init__(message)
        self.actual_input = actual_input
        self.actual_type = actual_type
        self.expected_type = expected_type


class CnpjCheckDigitsInputTypeError(CnpjCheckDigitsTypeError):
    """Error raised when the input provided to the CNPJ check digits
    calculation is not of the expected type (``str`` or ``list[str]``).

    The error message includes both the actual type of the input and the
    expected type.
    """

    def __init__(self, actual_input: Any, expected_type: str) -> None:
        actual_type = describe_type(actual_input)

        super().__init__(
            actual_input,
            actual_type,
            expected_type,
            f"CNPJ input must be of type {expected_type}. Got {actual_type}.",
        )


class CnpjCheckDigitsException(CnpjUtilsException, ABC):
    """Base exception for all ``cnpj-dv`` rules-related errors.

    Extends :class:`CnpjUtilsException` and serves as the base for all
    non-type-related errors in the CNPJ check digits calculation. It is
    suitable for validation errors, range errors, and other business logic
    exceptions that are not strictly type-related.
    """

    def __init__(self, message: str) -> None:
        super().__init__(message)


class CnpjCheckDigitsInputLengthException(CnpjCheckDigitsException):
    """Error raised when the input (after optional processing) does not
    have the required length to calculate the check digits.

    A valid CNPJ input must contain between 12 and 14 alphanumeric
    characters. The error message distinguishes between the original
    input and the evaluated one (which strips punctuation characters).
    """

    def __init__(
        self,
        actual_input: str | list[str],
        evaluated_input: str,
        min_expected_length: int,
        max_expected_length: int,
    ) -> None:
        fmt_actual_input = _format_actual_input(actual_input)
        fmt_evaluated_input = (
            f"{len(evaluated_input)}"
            if actual_input == evaluated_input
            else f'{len(evaluated_input)} in "{evaluated_input}"'
        )

        super().__init__(
            f"CNPJ input {fmt_actual_input} does not contain "
            f"{min_expected_length} to {max_expected_length} characters. "
            f"Got {fmt_evaluated_input}."
        )
        self.actual_input = actual_input
        self.evaluated_input = evaluated_input
        self.min_expected_length = min_expected_length
        self.max_expected_length = max_expected_length


class CnpjCheckDigitsInputInvalidException(CnpjCheckDigitsException):
    """Exception raised when the CNPJ input contains invalid character
    sequences, like all digits are repeated.

    This is a business logic exception and it is highly recommended that
    users of the library catch it and handle it appropriately.
    """

    def __init__(self, actual_input: str | list[str], reason: str) -> None:
        fmt_actual_input = _format_actual_input(actual_input)

        super().__init__(f"CNPJ input {fmt_actual_input} is invalid. {reason}")
        self.actual_input = actual_input
        self.reason = reason


class CnpjFormatterTypeError(CnpjUtilsTypeError, ABC):
    """Base error for all ``cnpj-fmt`` type-related errors.

    Extends :class:`CnpjUtilsTypeError` and serves as the base for all type
    validation errors in the CNPJ formatter. Stores the actual input, actual
    type, and expected type.
    """

    def __init__(
        self,
        actual_input: Any,
        actual_type: str,
        expected_type: str,
        message: str,
    ) -> None:
        super().__init__(message)
        self.actual_input = actual_input
        self.actual_type = actual_type
        self.expected_type = expected_type


class CnpjFormatterInputTypeError(CnpjFormatterTypeError):
    """Error raised when the input provided to the CNPJ formatter is not
    of the expected type (``str`` or a sequence of ``str``).

    The error message includes both the actual input type and the
    expected type.
    """

    def __init__(self, actual_input: Any, expected_type: str) -> None:
        actual_type = describe_type(actual_input)
        super().__init__(
            actual_input,
            actual_type,
            expected_type,
            f"CNPJ input must be of type {expected_type}. Got {actual_type}.",
        )


class CnpjFormatterOptionsTypeError(CnpjFormatterTypeError):
    """Error raised when a specific option in the formatter configuration
    has an invalid type.

    The error message includes the option name, the actual input type
    and the expected type.
    """

    def __init__(
        self,
        option_name: str,
        actual_input: Any,
        expected_type: str,
    ) -> None:
        actual_type = describe_type(actual_input)
        super().__init__(
            actual_input,
            actual_type,
            expected_type,
            f'CNPJ formatting option "{option_name}" must be of type '
            f"{expected_type}. Got {actual_type}.",
        )
        self.option_name = option_name


class CnpjFormatterException(CnpjUtilsException, ABC):
    """Base exception for all ``cnpj-fmt`` rules-related errors.

    Extends :class:`CnpjUtilsException` and serves as the base for all
    non-type-related errors in the CNPJ formatter and its dependencies. It is
    suitable for validation errors, range errors, and other business logic
    exceptions that are not strictly type-related.
    """


class CnpjFormatterInputLengthException(CnpjFormatterException):
    """Exception raised when the CNPJ string input (after optional
    processing) does not have the required length.

    A valid CNPJ must contain exactly 14 alphanumeric characters. The
    error message distinguishes between the original input and the
    evaluated one (which strips punctuation characters).
    """

    def __init__(
        self,
        actual_input: str | Sequence[str],
        evaluated_input: str,
        expected_length: int,
    ) -> None:
        fmt_actual_input = _format_length_exception_input(actual_input)
        fmt_evaluated_input = (
            f"{len(evaluated_input)}"
            if actual_input == evaluated_input
            else f'{len(evaluated_input)} in "{evaluated_input}"'
        )
        super().__init__(
            f"CNPJ input {fmt_actual_input} does not contain "
            f"{expected_length} characters. Got {fmt_evaluated_input}."
        )
        self.actual_input = actual_input
        self.evaluated_input = evaluated_input
        self.expected_length = expected_length


class CnpjFormatterOptionsHiddenRangeInvalidException(CnpjFormatterException):
    """Exception raised when ``hidden_start`` or ``hidden_end`` option
    values are outside the valid range for CNPJ formatting.

    The valid range bounds are between 0 and 13 (inclusive),
    representing the indices of the 14-character CNPJ string. The error
    message includes the option name, the actual input value, and the
    expected range bounds.
    """

    def __init__(
        self,
        option_name: str,
        actual_input: int,
        min_expected_value: int,
        max_expected_value: int,
    ) -> None:
        super().__init__(
            f'CNPJ formatting option "{option_name}" must be an integer '
            f"between {min_expected_value} and {max_expected_value}. "
            f"Got {actual_input}."
        )
        self.option_name = option_name
        self.actual_input = actual_input
        self.min_expected_value = min_expected_value
        self.max_expected_value = max_expected_value


class CnpjFormatterOptionsForbiddenKeyCharacterException(CnpjFormatterException):
    """Exception raised when a character is not allowed to be used as a
    key character on options.
    """

    def __init__(
        self,
        option_name: str,
        actual_input: str,
        forbidden_characters: Sequence[str],
    ) -> None:
        quoted = '", "'.join(forbidden_characters)
        super().__init__(
            f'Value "{actual_input}" for CNPJ formatting option '
            f'"{option_name}" contains disallowed characters '
            f'("{quoted}").'
        )
        self.option_name = option_name
        self.actual_input = actual_input
        self.forbidden_characters = list(forbidden_characters)


class CnpjGeneratorTypeError(CnpjUtilsTypeError, ABC):
    """Base error for all ``cnpj-gen`` type-related errors.

    Extends :class:`CnpjUtilsTypeError` and serves as the base for all type
    validation errors in the CNPJ generator. Stores ``actual_input``,
    ``actual_type``, and ``expected_type``.
    """

    def __init__(
        self,
        actual_input: Any,
        actual_type: str,
        expected_type: str,
        message: str,
    ) -> None:
        super().__init__(message)
        self.actual_input = actual_input
        self.actual_type = actual_type
        self.expected_type = expected_type


class CnpjGeneratorOptionsTypeError(CnpjGeneratorTypeError):
    """Error raised when a generator option has an invalid type.

    The error message includes the ``option_name``, ``actual_type``,
    and ``expected_type``.
    """

    def __init__(
        self,
        option_name: str,
        actual_input: Any,
        expected_type: str,
    ) -> None:
        actual_type = _describe_actual_type(actual_input)

        super().__init__(
            actual_input,
            actual_type,
            expected_type,
            f'CNPJ generator option "{option_name}" must be of type '
            f"{expected_type}. Got {actual_type}.",
        )
        self.option_name = option_name


class CnpjGeneratorException(CnpjUtilsException, ABC):
    """Base exception for all ``cnpj-gen`` rules-related errors.

    Extends :class:`CnpjUtilsException` and serves as the base for all
    non-type-related errors in the CNPJ generator and its dependencies.
    Suitable for validation errors, range errors, and other business logic
    exceptions that are not type-related.
    """


class CnpjGeneratorOptionPrefixInvalidException(CnpjGeneratorException):
    """Exception raised when the ``prefix`` option is invalid.

    Carries ``actual_input`` and ``reason``. This is a business logic
    exception; callers should catch it and handle it appropriately.
    """

    def __init__(self, actual_input: str, reason: str) -> None:
        super().__init__(
            f'CNPJ generator option "prefix" with value "{actual_input}" is invalid. {reason}'
        )
        self.actual_input = actual_input
        self.reason = reason


class CnpjGeneratorOptionTypeInvalidException(CnpjGeneratorException):
    """Exception raised when the ``type`` option is not allowed.

    Carries ``actual_input`` and ``expected_values``. This is a business logic
    exception; callers should catch it and handle it appropriately.
    """

    def __init__(
        self,
        actual_input: str,
        expected_values: list[str] | tuple[str, ...],
    ) -> None:
        quoted = '", "'.join(expected_values)

        super().__init__(
            f'CNPJ generator option "type" accepts only the following values: '
            f'"{quoted}". Got "{actual_input}".'
        )
        self.actual_input = actual_input
        self.expected_values = list(expected_values)


class CnpjValidatorTypeError(CnpjUtilsTypeError, ABC):
    """Base error class for all ``cnpj-val`` type-related errors.

    Extends :class:`CnpjUtilsTypeError` and serves as the base for all type
    validation errors in the CNPJ validator.
    """

    def __init__(
        self,
        actual_input: Any,
        actual_type: str,
        expected_type: str,
        message: str,
    ) -> None:
        super().__init__(message)
        self.actual_input = actual_input
        self.actual_type = actual_type
        self.expected_type = expected_type


class CnpjValidatorInputTypeError(CnpjValidatorTypeError):
    """Error raised when the CNPJ validator input has an invalid type.

    The input must be a ``str`` or a sequence of ``str``. The error message
    includes both the actual input type and the expected type.
    """

    def __init__(self, actual_input: Any, expected_type: str) -> None:
        actual_type = describe_type(actual_input)
        super().__init__(
            actual_input,
            actual_type,
            expected_type,
            f"CNPJ input must be of type {expected_type}. Got {actual_type}.",
        )


class CnpjValidatorOptionsTypeError(CnpjValidatorTypeError):
    """Error raised when a validator option has an invalid type.

    The error message includes the option name, the actual input type, and the
    expected type.
    """

    def __init__(
        self,
        option_name: str,
        actual_input: Any,
        expected_type: str,
    ) -> None:
        actual_type = _describe_actual_type(actual_input)
        super().__init__(
            actual_input,
            actual_type,
            expected_type,
            f'CNPJ validator option "{option_name}" must be of type '
            f"{expected_type}. Got {actual_type}.",
        )
        self.option_name = option_name


class CnpjValidatorException(CnpjUtilsException, ABC):
    """Base exception for all ``cnpj-val`` rules-related errors.

    Extends :class:`CnpjUtilsException` and serves as the base for all
    non-type-related errors in the CNPJ validator and its dependencies. It is
    suitable for validation errors, range errors, and other business logic
    exceptions that are not strictly type-related.
    """


class CnpjValidatorOptionTypeInvalidException(CnpjValidatorException):
    """Exception raised when the ``type`` option value is not allowed.

    This is a business logic exception; it is highly recommended that users of
    the library catch it and handle it appropriately.
    """

    def __init__(
        self,
        actual_input: str,
        expected_values: list[str] | tuple[str, ...],
    ) -> None:
        quoted = '", "'.join(expected_values)
        super().__init__(
            f'CNPJ validator option "type" accepts only the following values: '
            f'"{quoted}". Got "{actual_input}".'
        )
        self.actual_input = actual_input
        self.expected_values = list(expected_values)


class CpfCheckDigitsTypeError(CpfUtilsTypeError, ABC):
    """Base error for all ``cpf-dv`` type-related errors.

    Extends :class:`CpfUtilsTypeError` and serves as the base for all type
    validation errors in the CPF check digits calculation. Stores
    ``actual_input``, ``actual_type``, and ``expected_type``.
    """

    def __init__(
        self,
        actual_input: Any,
        actual_type: str,
        expected_type: str,
        message: str,
    ) -> None:
        super().__init__(message)
        self.actual_input = actual_input
        self.actual_type = actual_type
        self.expected_type = expected_type


class CpfCheckDigitsInputTypeError(CpfCheckDigitsTypeError):
    """Error raised when the input provided to the CPF check digits
    calculation is not of the expected type (``str`` or ``list[str]``).

    The error message includes both the actual type of the input and the
    expected type.
    """

    def __init__(self, actual_input: Any, expected_type: str) -> None:
        actual_type = describe_type(actual_input)

        super().__init__(
            actual_input,
            actual_type,
            expected_type,
            f"CPF input must be of type {expected_type}. Got {actual_type}.",
        )


class CpfCheckDigitsException(CpfUtilsException, ABC):
    """Base exception for all ``cpf-dv`` rules-related errors.

    Extends :class:`CpfUtilsException` and serves as the base for all
    non-type-related errors in the CPF check digits calculation. It is
    suitable for validation errors, range errors, and other business logic
    exceptions that are not strictly type-related.
    """

    def __init__(self, message: str) -> None:
        super().__init__(message)


class CpfCheckDigitsInputLengthException(CpfCheckDigitsException):
    """Error raised when the input (after optional processing) does not have
    the required length to calculate the check digits.

    A valid CPF input must contain between 9 and 11 numeric characters. The
    error message distinguishes between the original input and the evaluated
    one (which strips punctuation characters).
    """

    def __init__(
        self,
        actual_input: str | list[str],
        evaluated_input: str,
        min_expected_length: int,
        max_expected_length: int,
    ) -> None:
        fmt_actual_input = _format_actual_input(actual_input)
        fmt_evaluated_input = (
            f"{len(evaluated_input)}"
            if actual_input == evaluated_input
            else f'{len(evaluated_input)} in "{evaluated_input}"'
        )

        super().__init__(
            f"CPF input {fmt_actual_input} does not contain "
            f"{min_expected_length} to {max_expected_length} digits. "
            f"Got {fmt_evaluated_input}."
        )
        self.actual_input = actual_input
        self.evaluated_input = evaluated_input
        self.min_expected_length = min_expected_length
        self.max_expected_length = max_expected_length


class CpfCheckDigitsInputInvalidException(CpfCheckDigitsException):
    """Exception raised when the CPF input contains invalid character
    sequences, like all digits are repeated.

    This is a business logic exception and it is highly recommended that users
    of the library catch it and handle it appropriately.
    """

    def __init__(self, actual_input: str | list[str], reason: str) -> None:
        fmt_actual_input = _format_actual_input(actual_input)

        super().__init__(f"CPF input {fmt_actual_input} is invalid. {reason}")
        self.actual_input = actual_input
        self.reason = reason


class CpfFormatterTypeError(CpfUtilsTypeError, ABC):
    """Base error for all ``cpf-fmt`` type-related errors.

    Extends :class:`CpfUtilsTypeError` and serves as the base for all type
    validation errors in the CPF formatter. Stores the actual input, actual
    type, and expected type.
    """

    def __init__(
        self,
        actual_input: Any,
        actual_type: str,
        expected_type: str,
        message: str,
    ) -> None:
        super().__init__(message)
        self.actual_input = actual_input
        self.actual_type = actual_type
        self.expected_type = expected_type


class CpfFormatterInputTypeError(CpfFormatterTypeError):
    """Error raised when the input provided to the CPF formatter is not
    of the expected type (``str`` or a sequence of ``str``).

    The error message includes both the actual input type and the
    expected type.
    """

    def __init__(self, actual_input: Any, expected_type: str) -> None:
        actual_type = describe_type(actual_input)
        super().__init__(
            actual_input,
            actual_type,
            expected_type,
            f"CPF input must be of type {expected_type}. Got {actual_type}.",
        )


class CpfFormatterOptionsTypeError(CpfFormatterTypeError):
    """Error raised when a specific option in the formatter configuration
    has an invalid type.

    The error message includes the option name, the actual input type
    and the expected type.
    """

    def __init__(
        self,
        option_name: str,
        actual_input: Any,
        expected_type: str,
    ) -> None:
        actual_type = describe_type(actual_input)
        super().__init__(
            actual_input,
            actual_type,
            expected_type,
            f'CPF formatting option "{option_name}" must be of type '
            f"{expected_type}. Got {actual_type}.",
        )
        self.option_name = option_name


class CpfFormatterException(CpfUtilsException, ABC):
    """Base exception for all ``cpf-fmt`` rules-related errors.

    Extends :class:`CpfUtilsException` and serves as the base for all
    non-type-related errors in the CPF formatter and its dependencies. It is
    suitable for validation errors, range errors, and other business logic
    exceptions that are not strictly type-related.
    """


class CpfFormatterInputLengthException(CpfFormatterException):
    """Exception raised when the CPF string input (after optional
    processing) does not have the required length.

    A valid CPF must contain exactly 11 digits. The error message
    distinguishes between the original input and the evaluated one (which
    strips punctuation characters).
    """

    def __init__(
        self,
        actual_input: str | Sequence[str],
        evaluated_input: str,
        expected_length: int,
    ) -> None:
        fmt_actual_input = _format_length_exception_input(actual_input)
        fmt_evaluated_input = (
            f"{len(evaluated_input)}"
            if actual_input == evaluated_input
            else f'{len(evaluated_input)} in "{evaluated_input}"'
        )
        super().__init__(
            f"CPF input {fmt_actual_input} does not contain "
            f"{expected_length} digits. Got {fmt_evaluated_input}."
        )
        self.actual_input = actual_input
        self.evaluated_input = evaluated_input
        self.expected_length = expected_length


class CpfFormatterOptionsHiddenRangeInvalidException(CpfFormatterException):
    """Exception raised when ``hidden_start`` or ``hidden_end`` option
    values are outside the valid range for CPF formatting.

    The valid range bounds are between 0 and 10 (inclusive), representing
    the indices of the 11-digit CPF string. The error message includes the
    option name, the actual input value, and the expected range bounds.
    """

    def __init__(
        self,
        option_name: str,
        actual_input: int,
        min_expected_value: int,
        max_expected_value: int,
    ) -> None:
        super().__init__(
            f'CPF formatting option "{option_name}" must be an integer '
            f"between {min_expected_value} and {max_expected_value}. "
            f"Got {actual_input}."
        )
        self.option_name = option_name
        self.actual_input = actual_input
        self.min_expected_value = min_expected_value
        self.max_expected_value = max_expected_value


class CpfFormatterOptionsForbiddenKeyCharacterException(CpfFormatterException):
    """Exception raised when a character is not allowed to be used as a
    key character on options.
    """

    def __init__(
        self,
        option_name: str,
        actual_input: str,
        forbidden_characters: Sequence[str],
    ) -> None:
        quoted = '", "'.join(forbidden_characters)
        super().__init__(
            f'Value "{actual_input}" for CPF formatting option '
            f'"{option_name}" contains disallowed characters '
            f'("{quoted}").'
        )
        self.option_name = option_name
        self.actual_input = actual_input
        self.forbidden_characters = list(forbidden_characters)


class CpfGeneratorTypeError(CpfUtilsTypeError, ABC):
    """Base error for all ``cpf-gen`` type-related errors.

    Extends :class:`CpfUtilsTypeError` and serves as the base for all type
    validation errors in the CPF generator. Stores ``actual_input``,
    ``actual_type``, and ``expected_type``.
    """

    def __init__(
        self,
        actual_input: Any,
        actual_type: str,
        expected_type: str,
        message: str,
    ) -> None:
        super().__init__(message)
        self.actual_input = actual_input
        self.actual_type = actual_type
        self.expected_type = expected_type


class CpfGeneratorOptionsTypeError(CpfGeneratorTypeError):
    """Error raised when a generator option has an invalid type.

    The error message includes the ``option_name``, ``actual_type``, and
    ``expected_type``.
    """

    def __init__(
        self,
        option_name: str,
        actual_input: Any,
        expected_type: str,
    ) -> None:
        actual_type = _describe_actual_type(actual_input)

        super().__init__(
            actual_input,
            actual_type,
            expected_type,
            f'CPF generator option "{option_name}" must be of type '
            f"{expected_type}. Got {actual_type}.",
        )
        self.option_name = option_name


class CpfGeneratorException(CpfUtilsException, ABC):
    """Base exception for all ``cpf-gen`` rules-related errors.

    Extends :class:`CpfUtilsException` and serves as the base for all
    non-type-related errors in the CPF generator and its dependencies.
    Suitable for validation errors, range errors, and other business logic
    exceptions that are not type-related.
    """


class CpfGeneratorOptionPrefixInvalidException(CpfGeneratorException):
    """Exception raised when the ``prefix`` option is invalid.

    Carries ``actual_input`` and ``reason``. This is a business logic
    exception; callers should catch it and handle it appropriately.
    """

    def __init__(self, actual_input: str, reason: str) -> None:
        super().__init__(
            f'CPF generator option "prefix" with value "{actual_input}" is invalid. {reason}'
        )
        self.actual_input = actual_input
        self.reason = reason


class CpfValidatorTypeError(CpfUtilsTypeError, ABC):
    """Base error class for all ``cpf-val`` type-related errors.

    Extends :class:`CpfUtilsTypeError` and serves as the base for all type
    validation errors in the CPF validator.
    """

    def __init__(
        self,
        actual_input: Any,
        actual_type: str,
        expected_type: str,
        message: str,
    ) -> None:
        super().__init__(message)
        self.actual_input = actual_input
        self.actual_type = actual_type
        self.expected_type = expected_type


class CpfValidatorInputTypeError(CpfValidatorTypeError):
    """Error raised when the CPF validator input has an invalid type.

    The input must be a ``str`` or a sequence of ``str``. The error message
    includes both the actual input type and the expected type.
    """

    def __init__(self, actual_input: Any, expected_type: str) -> None:
        actual_type = describe_type(actual_input)
        super().__init__(
            actual_input,
            actual_type,
            expected_type,
            f"CPF input must be of type {expected_type}. Got {actual_type}.",
        )


class CpfValidatorException(CpfUtilsException, ABC):
    """Base exception for all ``cpf-val`` rules-related errors.

    Extends :class:`CpfUtilsException` and serves as the base for all
    non-type-related errors in the CPF validator and its dependencies. It is
    suitable for validation errors, range errors, and other business logic
    exceptions that are not strictly type-related.
    """


__all__ = [
    "BrUtilsException",
    "BrUtilsTypeError",
    "CnpjCheckDigitsException",
    "CnpjCheckDigitsInputInvalidException",
    "CnpjCheckDigitsInputLengthException",
    "CnpjCheckDigitsInputTypeError",
    "CnpjCheckDigitsTypeError",
    "CnpjFormatterException",
    "CnpjFormatterInputLengthException",
    "CnpjFormatterInputTypeError",
    "CnpjFormatterOptionsForbiddenKeyCharacterException",
    "CnpjFormatterOptionsHiddenRangeInvalidException",
    "CnpjFormatterOptionsTypeError",
    "CnpjFormatterTypeError",
    "CnpjGeneratorException",
    "CnpjGeneratorOptionPrefixInvalidException",
    "CnpjGeneratorOptionTypeInvalidException",
    "CnpjGeneratorOptionsTypeError",
    "CnpjGeneratorTypeError",
    "CnpjUtilsException",
    "CnpjUtilsTypeError",
    "CnpjValidatorException",
    "CnpjValidatorInputTypeError",
    "CnpjValidatorOptionTypeInvalidException",
    "CnpjValidatorOptionsTypeError",
    "CnpjValidatorTypeError",
    "CpfCheckDigitsException",
    "CpfCheckDigitsInputInvalidException",
    "CpfCheckDigitsInputLengthException",
    "CpfCheckDigitsInputTypeError",
    "CpfCheckDigitsTypeError",
    "CpfFormatterException",
    "CpfFormatterInputLengthException",
    "CpfFormatterInputTypeError",
    "CpfFormatterOptionsForbiddenKeyCharacterException",
    "CpfFormatterOptionsHiddenRangeInvalidException",
    "CpfFormatterOptionsTypeError",
    "CpfFormatterTypeError",
    "CpfGeneratorException",
    "CpfGeneratorOptionPrefixInvalidException",
    "CpfGeneratorOptionsTypeError",
    "CpfGeneratorTypeError",
    "CpfUtilsException",
    "CpfUtilsTypeError",
    "CpfValidatorException",
    "CpfValidatorInputTypeError",
    "CpfValidatorTypeError",
]
