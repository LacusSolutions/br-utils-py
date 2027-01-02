"""Behavioral spec for the ``cpf-utils`` re-exported exception hierarchy."""

from abc import ABC

import br_utils_commons
import cpf_fmt
import cpf_gen
import cpf_utils
import cpf_val
import pytest
from br_utils_commons import (
    BrUtilsException,
    BrUtilsTypeError,
    CnpjUtilsException,
    CnpjUtilsTypeError,
    CpfUtilsException,
    CpfUtilsTypeError,
)
from cpf_utils import (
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
    CpfValidatorException,
    CpfValidatorInputTypeError,
    CpfValidatorTypeError,
)

CPF_EXCEPTION_NAMES = [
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
    "CpfValidatorException",
    "CpfValidatorInputTypeError",
    "CpfValidatorTypeError",
]

COMPONENT_EXPORTS = [
    ("CpfFormatterException", cpf_fmt),
    ("CpfFormatterInputLengthException", cpf_fmt),
    ("CpfFormatterInputTypeError", cpf_fmt),
    ("CpfFormatterOptionsForbiddenKeyCharacterException", cpf_fmt),
    ("CpfFormatterOptionsHiddenRangeInvalidException", cpf_fmt),
    ("CpfFormatterOptionsTypeError", cpf_fmt),
    ("CpfFormatterTypeError", cpf_fmt),
    ("CpfGeneratorException", cpf_gen),
    ("CpfGeneratorOptionPrefixInvalidException", cpf_gen),
    ("CpfGeneratorOptionsTypeError", cpf_gen),
    ("CpfGeneratorTypeError", cpf_gen),
    ("CpfValidatorException", cpf_val),
    ("CpfValidatorInputTypeError", cpf_val),
    ("CpfValidatorTypeError", cpf_val),
]

PACKAGE_TYPE_ERROR_BASES = [
    CpfFormatterTypeError,
    CpfGeneratorTypeError,
    CpfValidatorTypeError,
]

PACKAGE_EXCEPTION_BASES = [
    CpfFormatterException,
    CpfGeneratorException,
    CpfValidatorException,
]

CONCRETE_TYPE_ERRORS = [
    (CpfFormatterInputTypeError, CpfFormatterTypeError),
    (CpfFormatterOptionsTypeError, CpfFormatterTypeError),
    (CpfGeneratorOptionsTypeError, CpfGeneratorTypeError),
    (CpfValidatorInputTypeError, CpfValidatorTypeError),
]

CONCRETE_EXCEPTIONS = [
    (CpfFormatterInputLengthException, CpfFormatterException),
    (CpfFormatterOptionsHiddenRangeInvalidException, CpfFormatterException),
    (CpfFormatterOptionsForbiddenKeyCharacterException, CpfFormatterException),
    (CpfGeneratorOptionPrefixInvalidException, CpfGeneratorException),
]

TYPE_ERROR_CASES = [
    (CpfFormatterInputTypeError, (123, "string")),
    (CpfFormatterOptionsTypeError, ("hidden", 123, "boolean")),
    (CpfGeneratorOptionsTypeError, ("prefix", 123, "string")),
    (CpfValidatorInputTypeError, (123, "string")),
]

EXCEPTION_CASES = [
    (CpfFormatterInputLengthException, ("short", "short", 11)),
    (
        CpfFormatterOptionsHiddenRangeInvalidException,
        ("hidden_start", 20, 0, 10),
    ),
    (
        CpfFormatterOptionsForbiddenKeyCharacterException,
        ("dot_key", "x", ["x"]),
    ),
    (CpfGeneratorOptionPrefixInvalidException, ("12", "invalid")),
]


def describe_reexported_exceptions():
    @pytest.mark.parametrize("name", CPF_EXCEPTION_NAMES)
    def it_exports_the_same_class_as_commons(name):
        assert name in cpf_utils.__all__
        assert getattr(cpf_utils, name) is getattr(br_utils_commons, name)

    @pytest.mark.parametrize(("name", "component"), COMPONENT_EXPORTS)
    def it_exports_the_same_class_as_its_component_package(name, component):
        assert getattr(cpf_utils, name) is getattr(component, name)


def describe_domain_roots():
    def describe_cpf_utils_type_error():
        def it_extends_the_shared_type_error_roots():
            assert issubclass(CpfUtilsTypeError, BrUtilsTypeError)
            assert issubclass(CpfUtilsTypeError, TypeError)
            assert issubclass(CpfUtilsTypeError, ABC)
            assert not issubclass(CpfUtilsTypeError, CnpjUtilsTypeError)

    def describe_cpf_utils_exception():
        def it_extends_the_shared_exception_roots():
            assert issubclass(CpfUtilsException, BrUtilsException)
            assert issubclass(CpfUtilsException, Exception)
            assert issubclass(CpfUtilsException, ABC)
            assert not issubclass(CpfUtilsException, CnpjUtilsException)


def describe_package_bases():
    @pytest.mark.parametrize("package_base", PACKAGE_TYPE_ERROR_BASES)
    def it_extends_the_cpf_type_error_roots(package_base):
        assert issubclass(package_base, CpfUtilsTypeError)
        assert issubclass(package_base, BrUtilsTypeError)
        assert issubclass(package_base, ABC)
        assert not issubclass(package_base, CnpjUtilsTypeError)

    @pytest.mark.parametrize("package_base", PACKAGE_EXCEPTION_BASES)
    def it_extends_the_cpf_exception_roots(package_base):
        assert issubclass(package_base, CpfUtilsException)
        assert issubclass(package_base, BrUtilsException)
        assert issubclass(package_base, ABC)
        assert not issubclass(package_base, CnpjUtilsException)


def describe_concrete_type_errors():
    @pytest.mark.parametrize(("leaf", "package_base"), CONCRETE_TYPE_ERRORS)
    def it_extends_its_package_base_and_shared_roots(leaf, package_base):
        assert issubclass(leaf, package_base)
        assert issubclass(leaf, CpfUtilsTypeError)
        assert issubclass(leaf, BrUtilsTypeError)
        assert issubclass(leaf, TypeError)
        assert not issubclass(leaf, BrUtilsException)
        assert not issubclass(leaf, CnpjUtilsTypeError)


def describe_concrete_exceptions():
    @pytest.mark.parametrize(("leaf", "package_base"), CONCRETE_EXCEPTIONS)
    def it_extends_its_package_base_and_shared_roots(leaf, package_base):
        assert issubclass(leaf, package_base)
        assert issubclass(leaf, CpfUtilsException)
        assert issubclass(leaf, BrUtilsException)
        assert issubclass(leaf, Exception)
        assert not issubclass(leaf, BrUtilsTypeError)
        assert not issubclass(leaf, CnpjUtilsException)


def describe_cross_package_catches():
    @pytest.mark.parametrize(("error_class", "args"), TYPE_ERROR_CASES)
    def it_catches_type_errors_from_all_components(error_class, args):
        error = error_class(*args)

        with pytest.raises(CpfUtilsTypeError):
            raise error
        with pytest.raises(BrUtilsTypeError):
            raise error

        assert not isinstance(error, CnpjUtilsTypeError)

    @pytest.mark.parametrize(("exception_class", "args"), EXCEPTION_CASES)
    def it_catches_exceptions_from_all_components(exception_class, args):
        exception = exception_class(*args)

        with pytest.raises(CpfUtilsException):
            raise exception
        with pytest.raises(BrUtilsException):
            raise exception

        assert not isinstance(exception, CnpjUtilsException)
