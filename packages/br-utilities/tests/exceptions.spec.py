"""Behavioral spec for the ``br_utils`` re-exported exception hierarchy."""

from abc import ABC

import br_utils_commons
import cnpj_utils
import cpf_utils
import pytest
from br_utils import cnpj as br_utils_cnpj
from br_utils import cpf as br_utils_cpf
from br_utils_commons import (
    BrUtilsException,
    BrUtilsTypeError,
    CnpjUtilsException,
    CnpjUtilsTypeError,
    CpfUtilsException,
    CpfUtilsTypeError,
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

CNPJ_TYPE_ERROR_NAMES = [
    name for name in CNPJ_EXCEPTION_NAMES if name.endswith("TypeError")
]
CNPJ_DOMAIN_EXCEPTION_NAMES = [
    name for name in CNPJ_EXCEPTION_NAMES if not name.endswith("TypeError")
]
CPF_TYPE_ERROR_NAMES = [
    name for name in CPF_EXCEPTION_NAMES if name.endswith("TypeError")
]
CPF_DOMAIN_EXCEPTION_NAMES = [
    name for name in CPF_EXCEPTION_NAMES if not name.endswith("TypeError")
]


def describe_reexported_exceptions():
    @pytest.mark.parametrize("name", CNPJ_EXCEPTION_NAMES)
    def it_exports_the_same_cnpj_class_as_commons_and_cnpj_utils(name):
        assert name in br_utils_cnpj.__all__
        assert getattr(br_utils_cnpj, name) is getattr(br_utils_commons, name)
        assert getattr(br_utils_cnpj, name) is getattr(cnpj_utils, name)

    @pytest.mark.parametrize("name", CPF_EXCEPTION_NAMES)
    def it_exports_the_same_cpf_class_as_commons_and_cpf_utils(name):
        assert name in br_utils_cpf.__all__
        assert getattr(br_utils_cpf, name) is getattr(br_utils_commons, name)
        assert getattr(br_utils_cpf, name) is getattr(cpf_utils, name)


def describe_cnpj_hierarchy():
    @pytest.mark.parametrize("name", CNPJ_TYPE_ERROR_NAMES)
    def it_extends_the_cnpj_and_shared_type_error_roots(name):
        cls = getattr(br_utils_cnpj, name)

        assert issubclass(cls, CnpjUtilsTypeError)
        assert issubclass(cls, BrUtilsTypeError)
        assert issubclass(cls, TypeError)
        assert not issubclass(cls, CpfUtilsTypeError)

    @pytest.mark.parametrize("name", CNPJ_DOMAIN_EXCEPTION_NAMES)
    def it_extends_the_cnpj_and_shared_exception_roots(name):
        cls = getattr(br_utils_cnpj, name)

        assert issubclass(cls, CnpjUtilsException)
        assert issubclass(cls, BrUtilsException)
        assert issubclass(cls, Exception)
        assert not issubclass(cls, CpfUtilsException)

    def describe_package_bases():
        def it_exposes_abstract_package_bases():
            for cls in (
                br_utils_cnpj.CnpjFormatterTypeError,
                br_utils_cnpj.CnpjGeneratorTypeError,
                br_utils_cnpj.CnpjValidatorTypeError,
                br_utils_cnpj.CnpjFormatterException,
                br_utils_cnpj.CnpjGeneratorException,
                br_utils_cnpj.CnpjValidatorException,
            ):
                assert issubclass(cls, ABC)


def describe_cpf_hierarchy():
    @pytest.mark.parametrize("name", CPF_TYPE_ERROR_NAMES)
    def it_extends_the_cpf_and_shared_type_error_roots(name):
        cls = getattr(br_utils_cpf, name)

        assert issubclass(cls, CpfUtilsTypeError)
        assert issubclass(cls, BrUtilsTypeError)
        assert issubclass(cls, TypeError)
        assert not issubclass(cls, CnpjUtilsTypeError)

    @pytest.mark.parametrize("name", CPF_DOMAIN_EXCEPTION_NAMES)
    def it_extends_the_cpf_and_shared_exception_roots(name):
        cls = getattr(br_utils_cpf, name)

        assert issubclass(cls, CpfUtilsException)
        assert issubclass(cls, BrUtilsException)
        assert issubclass(cls, Exception)
        assert not issubclass(cls, CnpjUtilsException)

    def describe_package_bases():
        def it_exposes_abstract_package_bases():
            for cls in (
                br_utils_cpf.CpfFormatterTypeError,
                br_utils_cpf.CpfGeneratorTypeError,
                br_utils_cpf.CpfValidatorTypeError,
                br_utils_cpf.CpfFormatterException,
                br_utils_cpf.CpfGeneratorException,
                br_utils_cpf.CpfValidatorException,
            ):
                assert issubclass(cls, ABC)


def describe_cross_domain_catches():
    def describe_br_utils_type_error():
        def it_catches_type_errors_from_both_domains():
            errors = (
                br_utils_cnpj.CnpjFormatterInputTypeError(123, "string"),
                br_utils_cpf.CpfValidatorInputTypeError(123, "string"),
            )

            for error in errors:
                with pytest.raises(BrUtilsTypeError):
                    raise error

    def describe_br_utils_exception():
        def it_catches_exceptions_from_both_domains():
            exceptions = (
                br_utils_cnpj.CnpjGeneratorOptionPrefixInvalidException(
                    "12", "invalid"
                ),
                br_utils_cpf.CpfGeneratorOptionPrefixInvalidException("12", "invalid"),
            )

            for exception in exceptions:
                with pytest.raises(BrUtilsException):
                    raise exception

    def describe_domain_roots():
        def it_keeps_cross_domain_errors_separate():
            cnpj_error = br_utils_cnpj.CnpjFormatterInputTypeError(123, "string")
            cpf_error = br_utils_cpf.CpfValidatorInputTypeError(123, "string")

            with pytest.raises(CnpjUtilsTypeError):
                raise cnpj_error
            with pytest.raises(CpfUtilsTypeError):
                raise cpf_error

            assert not isinstance(cnpj_error, CpfUtilsTypeError)
            assert not isinstance(cpf_error, CnpjUtilsTypeError)
