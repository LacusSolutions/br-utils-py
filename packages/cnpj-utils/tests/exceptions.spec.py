"""Behavioral spec for the ``cnpj-utils`` re-exported exception hierarchy."""

from abc import ABC

import br_utils_commons
import cnpj_fmt
import cnpj_gen
import cnpj_utils
import cnpj_val
import pytest
from br_utils_commons import (
    BrUtilsException,
    BrUtilsTypeError,
    CnpjUtilsException,
    CnpjUtilsTypeError,
    CpfUtilsException,
    CpfUtilsTypeError,
)
from cnpj_utils import (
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
    CnpjValidatorException,
    CnpjValidatorInputTypeError,
    CnpjValidatorOptionsTypeError,
    CnpjValidatorOptionTypeInvalidException,
    CnpjValidatorTypeError,
)

CNPJ_EXCEPTION_NAMES = [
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
    "CnpjValidatorException",
    "CnpjValidatorInputTypeError",
    "CnpjValidatorOptionTypeInvalidException",
    "CnpjValidatorOptionsTypeError",
    "CnpjValidatorTypeError",
]

COMPONENT_EXPORTS = [
    ("CnpjFormatterException", cnpj_fmt),
    ("CnpjFormatterInputLengthException", cnpj_fmt),
    ("CnpjFormatterInputTypeError", cnpj_fmt),
    ("CnpjFormatterOptionsForbiddenKeyCharacterException", cnpj_fmt),
    ("CnpjFormatterOptionsHiddenRangeInvalidException", cnpj_fmt),
    ("CnpjFormatterOptionsTypeError", cnpj_fmt),
    ("CnpjFormatterTypeError", cnpj_fmt),
    ("CnpjGeneratorException", cnpj_gen),
    ("CnpjGeneratorOptionPrefixInvalidException", cnpj_gen),
    ("CnpjGeneratorOptionTypeInvalidException", cnpj_gen),
    ("CnpjGeneratorOptionsTypeError", cnpj_gen),
    ("CnpjGeneratorTypeError", cnpj_gen),
    ("CnpjValidatorException", cnpj_val),
    ("CnpjValidatorInputTypeError", cnpj_val),
    ("CnpjValidatorOptionTypeInvalidException", cnpj_val),
    ("CnpjValidatorOptionsTypeError", cnpj_val),
    ("CnpjValidatorTypeError", cnpj_val),
]

PACKAGE_TYPE_ERROR_BASES = [
    CnpjFormatterTypeError,
    CnpjGeneratorTypeError,
    CnpjValidatorTypeError,
]

PACKAGE_EXCEPTION_BASES = [
    CnpjFormatterException,
    CnpjGeneratorException,
    CnpjValidatorException,
]

CONCRETE_TYPE_ERRORS = [
    (CnpjFormatterInputTypeError, CnpjFormatterTypeError),
    (CnpjFormatterOptionsTypeError, CnpjFormatterTypeError),
    (CnpjGeneratorOptionsTypeError, CnpjGeneratorTypeError),
    (CnpjValidatorInputTypeError, CnpjValidatorTypeError),
    (CnpjValidatorOptionsTypeError, CnpjValidatorTypeError),
]

CONCRETE_EXCEPTIONS = [
    (CnpjFormatterInputLengthException, CnpjFormatterException),
    (CnpjFormatterOptionsHiddenRangeInvalidException, CnpjFormatterException),
    (CnpjFormatterOptionsForbiddenKeyCharacterException, CnpjFormatterException),
    (CnpjGeneratorOptionPrefixInvalidException, CnpjGeneratorException),
    (CnpjGeneratorOptionTypeInvalidException, CnpjGeneratorException),
    (CnpjValidatorOptionTypeInvalidException, CnpjValidatorException),
]

TYPE_ERROR_CASES = [
    (CnpjFormatterInputTypeError, (123, "string")),
    (CnpjFormatterOptionsTypeError, ("hidden", 123, "boolean")),
    (CnpjGeneratorOptionsTypeError, ("prefix", 123, "string")),
    (CnpjValidatorInputTypeError, (123, "string")),
    (CnpjValidatorOptionsTypeError, ("type", 123, "string")),
]

EXCEPTION_CASES = [
    (CnpjFormatterInputLengthException, ("short", "short", 14)),
    (
        CnpjFormatterOptionsHiddenRangeInvalidException,
        ("hidden_start", 20, 0, 13),
    ),
    (
        CnpjFormatterOptionsForbiddenKeyCharacterException,
        ("dot_key", "x", ["x"]),
    ),
    (CnpjGeneratorOptionPrefixInvalidException, ("12", "invalid")),
    (CnpjGeneratorOptionTypeInvalidException, ("boolean", ["numeric"])),
    (CnpjValidatorOptionTypeInvalidException, ("boolean", ["numeric"])),
]


def describe_reexported_exceptions():
    @pytest.mark.parametrize("name", CNPJ_EXCEPTION_NAMES)
    def it_exports_the_same_class_as_commons(name):
        assert name in cnpj_utils.__all__
        assert getattr(cnpj_utils, name) is getattr(br_utils_commons, name)

    @pytest.mark.parametrize(("name", "component"), COMPONENT_EXPORTS)
    def it_exports_the_same_class_as_its_component_package(name, component):
        assert getattr(cnpj_utils, name) is getattr(component, name)


def describe_domain_roots():
    def describe_cnpj_utils_type_error():
        def it_extends_the_shared_type_error_roots():
            assert issubclass(CnpjUtilsTypeError, BrUtilsTypeError)
            assert issubclass(CnpjUtilsTypeError, TypeError)
            assert issubclass(CnpjUtilsTypeError, ABC)
            assert not issubclass(CnpjUtilsTypeError, CpfUtilsTypeError)

    def describe_cnpj_utils_exception():
        def it_extends_the_shared_exception_roots():
            assert issubclass(CnpjUtilsException, BrUtilsException)
            assert issubclass(CnpjUtilsException, Exception)
            assert issubclass(CnpjUtilsException, ABC)
            assert not issubclass(CnpjUtilsException, CpfUtilsException)


def describe_package_bases():
    @pytest.mark.parametrize("package_base", PACKAGE_TYPE_ERROR_BASES)
    def it_extends_the_cnpj_type_error_roots(package_base):
        assert issubclass(package_base, CnpjUtilsTypeError)
        assert issubclass(package_base, BrUtilsTypeError)
        assert issubclass(package_base, ABC)
        assert not issubclass(package_base, CpfUtilsTypeError)

    @pytest.mark.parametrize("package_base", PACKAGE_EXCEPTION_BASES)
    def it_extends_the_cnpj_exception_roots(package_base):
        assert issubclass(package_base, CnpjUtilsException)
        assert issubclass(package_base, BrUtilsException)
        assert issubclass(package_base, ABC)
        assert not issubclass(package_base, CpfUtilsException)


def describe_concrete_type_errors():
    @pytest.mark.parametrize(("leaf", "package_base"), CONCRETE_TYPE_ERRORS)
    def it_extends_its_package_base_and_shared_roots(leaf, package_base):
        assert issubclass(leaf, package_base)
        assert issubclass(leaf, CnpjUtilsTypeError)
        assert issubclass(leaf, BrUtilsTypeError)
        assert issubclass(leaf, TypeError)
        assert not issubclass(leaf, BrUtilsException)
        assert not issubclass(leaf, CpfUtilsTypeError)


def describe_concrete_exceptions():
    @pytest.mark.parametrize(("leaf", "package_base"), CONCRETE_EXCEPTIONS)
    def it_extends_its_package_base_and_shared_roots(leaf, package_base):
        assert issubclass(leaf, package_base)
        assert issubclass(leaf, CnpjUtilsException)
        assert issubclass(leaf, BrUtilsException)
        assert issubclass(leaf, Exception)
        assert not issubclass(leaf, BrUtilsTypeError)
        assert not issubclass(leaf, CpfUtilsException)


def describe_cross_package_catches():
    @pytest.mark.parametrize(("error_class", "args"), TYPE_ERROR_CASES)
    def it_catches_type_errors_from_all_components(error_class, args):
        error = error_class(*args)

        with pytest.raises(CnpjUtilsTypeError):
            raise error
        with pytest.raises(BrUtilsTypeError):
            raise error

        assert not isinstance(error, CpfUtilsTypeError)

    @pytest.mark.parametrize(("exception_class", "args"), EXCEPTION_CASES)
    def it_catches_exceptions_from_all_components(exception_class, args):
        exception = exception_class(*args)

        with pytest.raises(CnpjUtilsException):
            raise exception
        with pytest.raises(BrUtilsException):
            raise exception

        assert not isinstance(exception, CpfUtilsException)
