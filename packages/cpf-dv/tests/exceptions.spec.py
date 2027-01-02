"""Behavioral spec for the ``cpf-dv`` exception hierarchy.

Combines the shared cases of the JavaScript reference suite
(``js/packages/cpf-dv/tests/exceptions.spec.ts``) and the PHP reference suite
(``php/packages/cpf-dv/tests/Specs/Exceptions.spec.php``), following the rules
documented in ``AGENTS.md`` §5.

Python decisions (see ``AGENTS.md`` §8.4):
- Concrete class names are read through ``type(err).__name__`` instead of the
  JS ``name`` instance property / PHP ``getName()`` method.
- Exception messages are read through ``str(err)`` (the idiomatic Python way).
- Public attributes use ``snake_case`` to match the existing Python codebase.
"""

from abc import ABC

import br_utils_commons
from cpf_dv import (
    CpfCheckDigitsException,
    CpfCheckDigitsInputInvalidException,
    CpfCheckDigitsInputLengthException,
    CpfCheckDigitsInputTypeError,
    CpfCheckDigitsTypeError,
)


def describe_cpf_check_digits_type_error():
    def describe_when_instantiated_through_a_subclass():
        class _TestTypeError(CpfCheckDigitsTypeError):
            pass

        def it_is_an_instance_of_type_error():
            error = _TestTypeError(123, "number", "string", "some error")

            assert isinstance(error, TypeError)

        def it_is_an_instance_of_cpf_check_digits_type_error():
            error = _TestTypeError(123, "number", "string", "some error")

            assert isinstance(error, CpfCheckDigitsTypeError)

        def it_has_the_correct_name():
            error = _TestTypeError(123, "number", "string", "some error")

            assert type(error).__name__ == "_TestTypeError"

        def it_sets_the_actual_input_property():
            error = _TestTypeError(123, "number", "string", "some error")

            assert error.actual_input == 123

        def it_sets_the_actual_type_property():
            error = _TestTypeError(123, "number", "string", "some error")

            assert error.actual_type == "number"

        def it_sets_the_expected_type_property():
            error = _TestTypeError(123, "number", "string", "some error")

            assert error.expected_type == "string"

        def it_has_the_correct_message():
            error = _TestTypeError(123, "number", "string", "some error")

            assert str(error) == "some error"


def describe_cpf_check_digits_input_type_error():
    def describe_when_instantiated():
        def it_is_an_instance_of_type_error():
            error = CpfCheckDigitsInputTypeError(123, "string")

            assert isinstance(error, TypeError)

        def it_is_an_instance_of_cpf_check_digits_type_error():
            error = CpfCheckDigitsInputTypeError(123, "string")

            assert isinstance(error, CpfCheckDigitsTypeError)

        def it_has_the_correct_name():
            error = CpfCheckDigitsInputTypeError(123, "string")

            assert type(error).__name__ == "CpfCheckDigitsInputTypeError"

        def it_sets_the_actual_input_property():
            error = CpfCheckDigitsInputTypeError(123, "string")

            assert error.actual_input == 123

        def it_sets_the_actual_type_property():
            error = CpfCheckDigitsInputTypeError(123, "string")

            assert error.actual_type == "integer number"

        def it_sets_the_expected_type_property():
            error = CpfCheckDigitsInputTypeError(123, "string or string[]")

            assert error.expected_type == "string or string[]"

        def it_generates_a_message_describing_the_error():
            error = CpfCheckDigitsInputTypeError(123, "string[]")

            assert (
                str(error) == "CPF input must be of type string[]. Got integer number."
            )


def describe_cpf_check_digits_exception():
    def describe_when_instantiated_through_a_subclass():
        class _TestException(CpfCheckDigitsException):
            pass

        def it_is_an_instance_of_exception():
            exception = _TestException("some error")

            assert isinstance(exception, Exception)

        def it_is_an_instance_of_cpf_check_digits_exception():
            exception = _TestException("some error")

            assert isinstance(exception, CpfCheckDigitsException)

        def it_has_the_correct_name():
            exception = _TestException("some error")

            assert type(exception).__name__ == "_TestException"

        def it_has_the_correct_message():
            exception = _TestException("some error")

            assert str(exception) == "some error"


def describe_cpf_check_digits_input_length_exception():
    def describe_when_instantiated():
        def it_is_an_instance_of_exception():
            exception = CpfCheckDigitsInputLengthException("1.2.3.4.5", "12345", 12, 14)

            assert isinstance(exception, Exception)

        def it_is_an_instance_of_cpf_check_digits_exception():
            exception = CpfCheckDigitsInputLengthException("1.2.3.4.5", "12345", 12, 14)

            assert isinstance(exception, CpfCheckDigitsException)

        def it_has_the_correct_name():
            exception = CpfCheckDigitsInputLengthException("1.2.3.4.5", "12345", 12, 14)

            assert type(exception).__name__ == "CpfCheckDigitsInputLengthException"

        def it_sets_the_actual_input_property():
            exception = CpfCheckDigitsInputLengthException("1.2.3.4.5", "12345", 12, 14)

            assert exception.actual_input == "1.2.3.4.5"

        def it_sets_the_evaluated_input_property():
            exception = CpfCheckDigitsInputLengthException("1.2.3.4.5", "12345", 12, 14)

            assert exception.evaluated_input == "12345"

        def it_sets_the_min_expected_length_property():
            exception = CpfCheckDigitsInputLengthException("1.2.3.4.5", "12345", 12, 14)

            assert exception.min_expected_length == 12

        def it_sets_the_max_expected_length_property():
            exception = CpfCheckDigitsInputLengthException("1.2.3.4.5", "12345", 12, 14)

            assert exception.max_expected_length == 14

        def it_generates_a_message_describing_the_exception():
            exception = CpfCheckDigitsInputLengthException("1.2.3.4.5", "12345", 12, 14)

            assert (
                str(exception)
                == 'CPF input "1.2.3.4.5" does not contain 12 to 14 digits. Got 5 in "12345".'
            )


def describe_cpf_check_digits_input_invalid_exception():
    def describe_when_instantiated():
        def it_is_an_instance_of_exception():
            exception = CpfCheckDigitsInputInvalidException(
                "1.2.3.4.5", "repeated digits"
            )

            assert isinstance(exception, Exception)

        def it_is_an_instance_of_cpf_check_digits_exception():
            exception = CpfCheckDigitsInputInvalidException(
                "1.2.3.4.5", "repeated digits"
            )

            assert isinstance(exception, CpfCheckDigitsException)

        def it_has_the_correct_name():
            exception = CpfCheckDigitsInputInvalidException(
                "1.2.3.4.5", "repeated digits"
            )

            assert type(exception).__name__ == "CpfCheckDigitsInputInvalidException"

        def it_sets_the_actual_input_property():
            exception = CpfCheckDigitsInputInvalidException(
                "1.2.3.4.5", "repeated digits"
            )

            assert exception.actual_input == "1.2.3.4.5"

        def it_sets_the_reason_property():
            exception = CpfCheckDigitsInputInvalidException(
                "1.2.3.4.5", "repeated digits"
            )

            assert exception.reason == "repeated digits"

        def it_generates_a_message_describing_the_exception():
            exception = CpfCheckDigitsInputInvalidException(
                "1.2.3.4.5", "repeated digits"
            )

            assert str(exception) == 'CPF input "1.2.3.4.5" is invalid. repeated digits'


def describe_shared_exception_hierarchy():
    def describe_cpf_check_digits_type_error():
        def it_extends_the_shared_type_error_roots():
            assert issubclass(
                CpfCheckDigitsTypeError, br_utils_commons.CpfUtilsTypeError
            )
            assert issubclass(
                CpfCheckDigitsTypeError, br_utils_commons.BrUtilsTypeError
            )
            assert issubclass(CpfCheckDigitsTypeError, ABC)

        def it_is_reexported_from_commons():
            assert CpfCheckDigitsTypeError is br_utils_commons.CpfCheckDigitsTypeError

    def describe_cpf_check_digits_exception():
        def it_extends_the_shared_exception_roots():
            assert issubclass(
                CpfCheckDigitsException, br_utils_commons.CpfUtilsException
            )
            assert issubclass(
                CpfCheckDigitsException, br_utils_commons.BrUtilsException
            )
            assert issubclass(CpfCheckDigitsException, ABC)

        def it_is_reexported_from_commons():
            assert CpfCheckDigitsException is br_utils_commons.CpfCheckDigitsException

    def describe_concrete_exceptions():
        def it_extends_the_domain_roots():
            assert issubclass(
                CpfCheckDigitsInputTypeError, br_utils_commons.CpfUtilsTypeError
            )
            assert issubclass(
                CpfCheckDigitsInputLengthException, br_utils_commons.CpfUtilsException
            )
            assert issubclass(
                CpfCheckDigitsInputInvalidException, br_utils_commons.CpfUtilsException
            )

    def describe_exceptions_module():
        def it_reexports_the_same_classes():
            from cpf_dv import exceptions as exceptions_module

            assert exceptions_module.CpfCheckDigitsTypeError is CpfCheckDigitsTypeError
            assert (
                exceptions_module.CpfCheckDigitsInputTypeError
                is CpfCheckDigitsInputTypeError
            )
            assert exceptions_module.CpfCheckDigitsException is CpfCheckDigitsException
            assert (
                exceptions_module.CpfCheckDigitsInputLengthException
                is CpfCheckDigitsInputLengthException
            )
            assert (
                exceptions_module.CpfCheckDigitsInputInvalidException
                is CpfCheckDigitsInputInvalidException
            )
