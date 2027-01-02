"""Behavioral spec for the shared BR Utils exception hierarchy."""

from abc import ABC

import pytest
from br_utils_commons import (
    BrUtilsException,
    BrUtilsTypeError,
    CnpjCheckDigitsException,
    CnpjCheckDigitsInputInvalidException,
    CnpjCheckDigitsInputLengthException,
    CnpjCheckDigitsInputTypeError,
    CnpjCheckDigitsTypeError,
    CnpjFormatterException,
    CnpjFormatterInputLengthException,
    CnpjFormatterInputTypeError,
    CnpjFormatterOptionsForbiddenKeyCharacterException,
    CnpjFormatterOptionsHiddenRangeInvalidException,
    CnpjFormatterOptionsTypeError,
    CnpjFormatterTypeError,
    CnpjGeneratorException,
    CnpjGeneratorOptionPrefixInvalidException,
    CnpjGeneratorOptionsTypeError,
    CnpjGeneratorOptionTypeInvalidException,
    CnpjGeneratorTypeError,
    CnpjUtilsException,
    CnpjUtilsTypeError,
    CnpjValidatorException,
    CnpjValidatorInputTypeError,
    CnpjValidatorOptionsTypeError,
    CnpjValidatorOptionTypeInvalidException,
    CnpjValidatorTypeError,
    CpfCheckDigitsException,
    CpfCheckDigitsInputInvalidException,
    CpfCheckDigitsInputLengthException,
    CpfCheckDigitsInputTypeError,
    CpfCheckDigitsTypeError,
    CpfFormatterException,
    CpfFormatterInputLengthException,
    CpfFormatterInputTypeError,
    CpfFormatterOptionsForbiddenKeyCharacterException,
    CpfFormatterOptionsHiddenRangeInvalidException,
    CpfFormatterOptionsTypeError,
    CpfFormatterTypeError,
    CpfGeneratorException,
    CpfGeneratorOptionPrefixInvalidException,
    CpfGeneratorOptionsTypeError,
    CpfGeneratorTypeError,
    CpfUtilsException,
    CpfUtilsTypeError,
    CpfValidatorException,
    CpfValidatorInputTypeError,
    CpfValidatorTypeError,
)

PACKAGE_EXCEPTION_BASES = [
    (CnpjCheckDigitsException, CnpjUtilsException),
    (CnpjFormatterException, CnpjUtilsException),
    (CnpjGeneratorException, CnpjUtilsException),
    (CnpjValidatorException, CnpjUtilsException),
    (CpfCheckDigitsException, CpfUtilsException),
    (CpfFormatterException, CpfUtilsException),
    (CpfGeneratorException, CpfUtilsException),
    (CpfValidatorException, CpfUtilsException),
]

PACKAGE_TYPE_ERROR_BASES = [
    (CnpjCheckDigitsTypeError, CnpjUtilsTypeError),
    (CnpjFormatterTypeError, CnpjUtilsTypeError),
    (CnpjGeneratorTypeError, CnpjUtilsTypeError),
    (CnpjValidatorTypeError, CnpjUtilsTypeError),
    (CpfCheckDigitsTypeError, CpfUtilsTypeError),
    (CpfFormatterTypeError, CpfUtilsTypeError),
    (CpfGeneratorTypeError, CpfUtilsTypeError),
    (CpfValidatorTypeError, CpfUtilsTypeError),
]

CONCRETE_EXCEPTION_LEAVES = [
    (CnpjCheckDigitsInputLengthException, CnpjCheckDigitsException),
    (CnpjCheckDigitsInputInvalidException, CnpjCheckDigitsException),
    (CnpjFormatterInputLengthException, CnpjFormatterException),
    (CnpjFormatterOptionsHiddenRangeInvalidException, CnpjFormatterException),
    (CnpjFormatterOptionsForbiddenKeyCharacterException, CnpjFormatterException),
    (CnpjGeneratorOptionPrefixInvalidException, CnpjGeneratorException),
    (CnpjGeneratorOptionTypeInvalidException, CnpjGeneratorException),
    (CnpjValidatorOptionTypeInvalidException, CnpjValidatorException),
    (CpfCheckDigitsInputLengthException, CpfCheckDigitsException),
    (CpfCheckDigitsInputInvalidException, CpfCheckDigitsException),
    (CpfFormatterInputLengthException, CpfFormatterException),
    (CpfFormatterOptionsHiddenRangeInvalidException, CpfFormatterException),
    (CpfFormatterOptionsForbiddenKeyCharacterException, CpfFormatterException),
    (CpfGeneratorOptionPrefixInvalidException, CpfGeneratorException),
]

CONCRETE_TYPE_ERROR_LEAVES = [
    (CnpjCheckDigitsInputTypeError, CnpjCheckDigitsTypeError),
    (CnpjFormatterInputTypeError, CnpjFormatterTypeError),
    (CnpjFormatterOptionsTypeError, CnpjFormatterTypeError),
    (CnpjGeneratorOptionsTypeError, CnpjGeneratorTypeError),
    (CnpjValidatorInputTypeError, CnpjValidatorTypeError),
    (CnpjValidatorOptionsTypeError, CnpjValidatorTypeError),
    (CpfCheckDigitsInputTypeError, CpfCheckDigitsTypeError),
    (CpfFormatterInputTypeError, CpfFormatterTypeError),
    (CpfFormatterOptionsTypeError, CpfFormatterTypeError),
    (CpfGeneratorOptionsTypeError, CpfGeneratorTypeError),
    (CpfValidatorInputTypeError, CpfValidatorTypeError),
]

CNPJ_EXCEPTION_CLASSES = [
    CnpjUtilsException,
    CnpjCheckDigitsException,
    CnpjFormatterException,
    CnpjGeneratorException,
    CnpjValidatorException,
    CnpjCheckDigitsInputLengthException,
    CnpjCheckDigitsInputInvalidException,
    CnpjFormatterInputLengthException,
    CnpjFormatterOptionsHiddenRangeInvalidException,
    CnpjFormatterOptionsForbiddenKeyCharacterException,
    CnpjGeneratorOptionPrefixInvalidException,
    CnpjGeneratorOptionTypeInvalidException,
    CnpjValidatorOptionTypeInvalidException,
]

CNPJ_TYPE_ERROR_CLASSES = [
    CnpjUtilsTypeError,
    CnpjCheckDigitsTypeError,
    CnpjFormatterTypeError,
    CnpjGeneratorTypeError,
    CnpjValidatorTypeError,
    CnpjCheckDigitsInputTypeError,
    CnpjFormatterInputTypeError,
    CnpjFormatterOptionsTypeError,
    CnpjGeneratorOptionsTypeError,
    CnpjValidatorInputTypeError,
    CnpjValidatorOptionsTypeError,
]

CPF_EXCEPTION_CLASSES = [
    CpfUtilsException,
    CpfCheckDigitsException,
    CpfFormatterException,
    CpfGeneratorException,
    CpfValidatorException,
    CpfCheckDigitsInputLengthException,
    CpfCheckDigitsInputInvalidException,
    CpfFormatterInputLengthException,
    CpfFormatterOptionsHiddenRangeInvalidException,
    CpfFormatterOptionsForbiddenKeyCharacterException,
    CpfGeneratorOptionPrefixInvalidException,
]

CPF_TYPE_ERROR_CLASSES = [
    CpfUtilsTypeError,
    CpfCheckDigitsTypeError,
    CpfFormatterTypeError,
    CpfGeneratorTypeError,
    CpfValidatorTypeError,
    CpfCheckDigitsInputTypeError,
    CpfFormatterInputTypeError,
    CpfFormatterOptionsTypeError,
    CpfGeneratorOptionsTypeError,
    CpfValidatorInputTypeError,
]


def describe_br_utils_exception_root():
    def describe_when_inspecting_the_class():
        def it_extends_exception():
            assert issubclass(BrUtilsException, Exception)

        def it_extends_abc():
            assert issubclass(BrUtilsException, ABC)

        def it_is_not_a_type_error():
            assert not issubclass(BrUtilsException, TypeError)

        def it_allows_subclass_construction():
            class _TestException(BrUtilsException):
                pass

            exception = _TestException("some error")

            assert isinstance(exception, BrUtilsException)
            assert str(exception) == "some error"


def describe_br_utils_type_error_root():
    def describe_when_inspecting_the_class():
        def it_extends_type_error():
            assert issubclass(BrUtilsTypeError, TypeError)

        def it_extends_abc():
            assert issubclass(BrUtilsTypeError, ABC)

        def it_is_not_an_exception_root_subclass():
            assert not issubclass(BrUtilsTypeError, BrUtilsException)

        def it_allows_subclass_construction():
            class _TestTypeError(BrUtilsTypeError):
                pass

            error = _TestTypeError("some error")

            assert isinstance(error, BrUtilsTypeError)
            assert str(error) == "some error"


def describe_domain_roots():
    def describe_cnpj_exception_root():
        def it_extends_br_utils_exception():
            assert issubclass(CnpjUtilsException, BrUtilsException)

        def it_extends_abc():
            assert issubclass(CnpjUtilsException, ABC)

        def it_is_not_a_cpf_root_subclass():
            assert not issubclass(CnpjUtilsException, CpfUtilsException)

    def describe_cnpj_type_error_root():
        def it_extends_br_utils_type_error():
            assert issubclass(CnpjUtilsTypeError, BrUtilsTypeError)

        def it_extends_abc():
            assert issubclass(CnpjUtilsTypeError, ABC)

        def it_is_not_a_cpf_root_subclass():
            assert not issubclass(CnpjUtilsTypeError, CpfUtilsTypeError)

    def describe_cpf_exception_root():
        def it_extends_br_utils_exception():
            assert issubclass(CpfUtilsException, BrUtilsException)

        def it_extends_abc():
            assert issubclass(CpfUtilsException, ABC)

        def it_is_not_a_cnpj_root_subclass():
            assert not issubclass(CpfUtilsException, CnpjUtilsException)

    def describe_cpf_type_error_root():
        def it_extends_br_utils_type_error():
            assert issubclass(CpfUtilsTypeError, BrUtilsTypeError)

        def it_extends_abc():
            assert issubclass(CpfUtilsTypeError, ABC)

        def it_is_not_a_cnpj_root_subclass():
            assert not issubclass(CpfUtilsTypeError, CnpjUtilsTypeError)


def describe_package_exception_bases():
    @pytest.mark.parametrize(("package_base", "domain_root"), PACKAGE_EXCEPTION_BASES)
    def it_extends_its_domain_and_global_roots(package_base, domain_root):
        assert issubclass(package_base, domain_root)
        assert issubclass(package_base, BrUtilsException)
        assert issubclass(package_base, Exception)
        assert issubclass(package_base, ABC)
        assert not issubclass(package_base, BrUtilsTypeError)


def describe_package_type_error_bases():
    @pytest.mark.parametrize(("package_base", "domain_root"), PACKAGE_TYPE_ERROR_BASES)
    def it_extends_its_domain_and_global_roots(package_base, domain_root):
        assert issubclass(package_base, domain_root)
        assert issubclass(package_base, BrUtilsTypeError)
        assert issubclass(package_base, TypeError)
        assert issubclass(package_base, ABC)
        assert not issubclass(package_base, BrUtilsException)


def describe_concrete_exception_leaves():
    @pytest.mark.parametrize(("leaf", "package_base"), CONCRETE_EXCEPTION_LEAVES)
    def it_extends_its_package_base_and_global_root(leaf, package_base):
        assert issubclass(leaf, package_base)
        assert issubclass(leaf, BrUtilsException)
        assert issubclass(leaf, Exception)
        assert not issubclass(leaf, BrUtilsTypeError)
        assert ABC not in leaf.__bases__


def describe_concrete_type_error_leaves():
    @pytest.mark.parametrize(("leaf", "package_base"), CONCRETE_TYPE_ERROR_LEAVES)
    def it_extends_its_package_base_and_global_root(leaf, package_base):
        assert issubclass(leaf, package_base)
        assert issubclass(leaf, BrUtilsTypeError)
        assert issubclass(leaf, TypeError)
        assert not issubclass(leaf, BrUtilsException)
        assert ABC not in leaf.__bases__


def describe_cross_domain_isolation():
    @pytest.mark.parametrize("exception_class", CNPJ_EXCEPTION_CLASSES)
    def it_keeps_cnpj_exceptions_out_of_the_cpf_tree(exception_class):
        assert issubclass(exception_class, CnpjUtilsException)
        assert not issubclass(exception_class, CpfUtilsException)

    @pytest.mark.parametrize("type_error_class", CNPJ_TYPE_ERROR_CLASSES)
    def it_keeps_cnpj_type_errors_out_of_the_cpf_tree(type_error_class):
        assert issubclass(type_error_class, CnpjUtilsTypeError)
        assert not issubclass(type_error_class, CpfUtilsTypeError)

    @pytest.mark.parametrize("exception_class", CPF_EXCEPTION_CLASSES)
    def it_keeps_cpf_exceptions_out_of_the_cnpj_tree(exception_class):
        assert issubclass(exception_class, CpfUtilsException)
        assert not issubclass(exception_class, CnpjUtilsException)

    @pytest.mark.parametrize("type_error_class", CPF_TYPE_ERROR_CLASSES)
    def it_keeps_cpf_type_errors_out_of_the_cnpj_tree(type_error_class):
        assert issubclass(type_error_class, CpfUtilsTypeError)
        assert not issubclass(type_error_class, CnpjUtilsTypeError)


def describe_cross_package_catches():
    def describe_br_utils_exception():
        def it_catches_cnpj_and_cpf_exceptions():
            with pytest.raises(BrUtilsException):
                raise CnpjCheckDigitsInputLengthException("1", "1", 12, 14)

            with pytest.raises(BrUtilsException):
                raise CpfFormatterOptionsHiddenRangeInvalidException(
                    "hidden_start", 20, 0, 10
                )

    def describe_br_utils_type_error():
        def it_catches_cnpj_and_cpf_type_errors():
            with pytest.raises(BrUtilsTypeError):
                raise CnpjFormatterInputTypeError(123, "string")

            with pytest.raises(BrUtilsTypeError):
                raise CpfValidatorInputTypeError(123, "string")

    def describe_cnpj_domain_root():
        def it_catches_cnpj_formatter_generator_and_validator_errors():
            for error in (
                CnpjFormatterInputTypeError(123, "string"),
                CnpjGeneratorOptionsTypeError("prefix", 123, "string"),
                CnpjValidatorOptionsTypeError("type", 123, "string"),
            ):
                assert isinstance(error, CnpjUtilsTypeError)
                assert isinstance(error, BrUtilsTypeError)

            for exception in (
                CnpjFormatterException("some error"),
                CnpjGeneratorOptionPrefixInvalidException("12", "invalid"),
                CnpjValidatorOptionTypeInvalidException("boolean", ["numeric"]),
            ):
                assert isinstance(exception, CnpjUtilsException)
                assert isinstance(exception, BrUtilsException)

    def describe_cpf_domain_root():
        def it_catches_cpf_formatter_generator_and_validator_errors():
            for error in (
                CpfFormatterInputTypeError(123, "string"),
                CpfGeneratorOptionsTypeError("prefix", 123, "string"),
                CpfValidatorInputTypeError(123, "string"),
            ):
                assert isinstance(error, CpfUtilsTypeError)
                assert isinstance(error, BrUtilsTypeError)

            for exception in (
                CpfFormatterException("some error"),
                CpfGeneratorOptionPrefixInvalidException("12", "invalid"),
                CpfCheckDigitsInputInvalidException("123", "invalid"),
            ):
                assert isinstance(exception, CpfUtilsException)
                assert isinstance(exception, BrUtilsException)

    def describe_package_root_bases():
        def it_rejects_the_opposite_domain_catch():
            with pytest.raises(CnpjUtilsException):
                raise CnpjFormatterException("some error")

            with pytest.raises(CpfUtilsException):
                raise CpfFormatterException("some error")

            error = CnpjFormatterInputTypeError(123, "string")
            exception = CpfFormatterInputTypeError(123, "string")

            assert not isinstance(error, CpfUtilsTypeError)
            assert not isinstance(exception, CnpjUtilsTypeError)


def describe_exception_messages_and_attributes():
    def describe_check_digits_length_exceptions():
        def it_preserves_the_command_specific_wording():
            cnpj = CnpjCheckDigitsInputLengthException("1.2.3.4.5", "12345", 12, 14)
            cpf = CpfCheckDigitsInputLengthException("1.2.3.4.5", "12345", 9, 11)

            assert (
                str(cnpj)
                == 'CNPJ input "1.2.3.4.5" does not contain 12 to 14 characters. Got 5 in "12345".'
            )
            assert (
                str(cpf)
                == 'CPF input "1.2.3.4.5" does not contain 9 to 11 digits. Got 5 in "12345".'
            )

    def describe_formatter_length_exceptions():
        def it_summarizes_sequence_input():
            cnpj = CnpjFormatterInputLengthException(["12", "345"], "12345", 14)
            cpf = CpfFormatterInputLengthException(["123", "45"], "12345", 11)

            assert (
                str(cnpj)
                == 'CNPJ input sequence[2] does not contain 14 characters. Got 5 in "12345".'
            )
            assert (
                str(cpf)
                == 'CPF input sequence[2] does not contain 11 digits. Got 5 in "12345".'
            )

    def describe_formatter_options_type_errors():
        def it_keeps_dict_as_the_actual_type():
            cnpj = CnpjFormatterOptionsTypeError("hidden_key", {}, "string")
            cpf = CpfFormatterOptionsTypeError("hidden_key", {}, "string")

            assert cnpj.actual_type == "dict"
            assert cpf.actual_type == "dict"

    def describe_generator_and_validator_options_type_errors():
        def it_describes_dict_as_an_object():
            cnpj_generator = CnpjGeneratorOptionsTypeError("prefix", {}, "string")
            cpf_generator = CpfGeneratorOptionsTypeError("prefix", {}, "string")
            cnpj_validator = CnpjValidatorOptionsTypeError("type", {}, "string")

            assert cnpj_generator.actual_type == "object"
            assert cpf_generator.actual_type == "object"
            assert cnpj_validator.actual_type == "object"

    def describe_validator_input_type_errors():
        def it_keeps_dict_as_the_actual_type():
            cnpj = CnpjValidatorInputTypeError({}, "string")
            cpf = CpfValidatorInputTypeError({}, "string")

            assert cnpj.actual_type == "dict"
            assert cpf.actual_type == "dict"

    def describe_option_value_exceptions():
        def it_preserves_structured_attributes():
            hidden_range = CnpjFormatterOptionsHiddenRangeInvalidException(
                "hidden_start", 20, 5, 13
            )
            forbidden = CpfFormatterOptionsForbiddenKeyCharacterException(
                "dot_key", "å", ("å", "ë")
            )
            type_invalid = CnpjGeneratorOptionTypeInvalidException(
                "boolean", ("numeric", "alphabetic")
            )

            assert hidden_range.option_name == "hidden_start"
            assert hidden_range.actual_input == 20
            assert hidden_range.min_expected_value == 5
            assert hidden_range.max_expected_value == 13
            assert forbidden.forbidden_characters == ["å", "ë"]
            assert type_invalid.expected_values == ["numeric", "alphabetic"]
