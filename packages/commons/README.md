![br-utils-commons for Python](https://br-utils.vercel.app/img/cover_commons.jpg)

# BR Utils Commons

[![PyPI Version](https://img.shields.io/pypi/v/br-utils-commons)](https://pypi.org/project/br-utils-commons)
[![PyPI Downloads](https://img.shields.io/pypi/dm/br-utils-commons)](https://pypi.org/project/br-utils-commons)
[![Python Version](https://img.shields.io/pypi/pyversions/br-utils-commons)](https://www.python.org/)
[![Test Status](https://img.shields.io/github/actions/workflow/status/LacusSolutions/br-utils-py/ci.yml?label=ci/cd)](https://github.com/LacusSolutions/br-utils-py/actions)
[![Last Update Date](https://img.shields.io/github/last-commit/LacusSolutions/br-utils-py)](https://github.com/LacusSolutions/br-utils-py)
[![Project License](https://img.shields.io/github/license/LacusSolutions/br-utils-py)](https://github.com/LacusSolutions/br-utils-py/blob/main/LICENSE)

Reusable utilities library for BR Utils Python packages.

## Python Support

| ![Python 3.10](https://img.shields.io/badge/Python-3.10-3776AB?logo=python&logoColor=white) | ![Python 3.11](https://img.shields.io/badge/Python-3.11-3776AB?logo=python&logoColor=white) | ![Python 3.12](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white) | ![Python 3.13](https://img.shields.io/badge/Python-3.13-3776AB?logo=python&logoColor=white) | ![Python 3.14](https://img.shields.io/badge/Python-3.14-3776AB?logo=python&logoColor=white) |
|--- | --- | --- | --- | --- |
| Passing ✔ | Passing ✔ | Passing ✔ | Passing ✔ | Passing ✔ |

## Features

- **Type description**: Python-native type labels for error messages (`NoneType`, `dict`, `tuple`, built-ins, lists)
- **Random sequences**: Generate numeric, alphabetic, or alphanumeric sequences of any length
- **Exception hierarchy**: Shared `BrUtilsException` and `BrUtilsTypeError` roots, CPF/CNPJ domain bases, package bases, and all concrete exception classes for BR Utils packages
- **Zero dependencies**: No external runtime packages required

## Installation

```bash
$ pip install br-utils-commons
```

## Import

```python
from br_utils_commons import (
    BrUtilsException,
    BrUtilsTypeError,
    CnpjUtilsException,
    CnpjUtilsTypeError,
    CpfUtilsException,
    CpfUtilsTypeError,
    SequenceType,
    describe_type,
    generate_random_sequence,
)
```

## Quick Start

```python
describe_type(None)           # 'NoneType'
describe_type("hello")        # 'string'
describe_type(42)             # 'integer number'
describe_type(3.14)           # 'float number'
describe_type(float("nan"))   # 'NaN'
describe_type({})             # 'dict'
describe_type([1, 2, 3])      # 'number[]'
describe_type([1, "a", 2])    # '(number | string)[]'
describe_type((1, 2))         # 'number tuple'

generate_random_sequence(10, "numeric")       # e.g. '9956000611'
generate_random_sequence(6, "alphabetic")   # e.g. 'AXQMZB'
generate_random_sequence(8, "alphanumeric") # e.g. '8ZFB2K09'
```

## API

All functions are implemented in [`src/br_utils_commons/`](src/br_utils_commons/) and covered by tests in [`tests/`](tests/).

### `describe_type(value) -> str`

Describes the type of a value for error messages.

| Input | Result |
|--------|--------|
| `None` | `'NoneType'` |
| `str` | `'string'` |
| `bool` | `'boolean'` |
| `int` | `'integer number'` |
| `float` (finite) | `'float number'` |
| `float('nan')` | `'NaN'` |
| `float('inf')` / `float('-inf')` | `'Infinity'` |
| `complex` | `'complex number'` |
| `dict` | `'dict'` |
| `set` / `frozenset` | `'set'` / `'frozenset'` |
| `bytes` / `bytearray` | `'bytes'` / `'bytearray'` |
| callable | `'function'` |
| class (`int`, `str`, …) | `'type'` |
| custom class instance | `'object'` |
| `[]` | `'Array (empty)'` |
| `[1, 2, 3]` | `'number[]'` |
| `[1, 'a', 2]` | `'(number | string)[]'` |
| `()` | `'tuple (empty)'` |
| `(1, 2)` | `'number tuple'` |

### `generate_random_sequence(size: int, sequence_type: SequenceType) -> str`

Generates a random character sequence of the given length and type.

- **`size`**: Length of the sequence (e.g. `10`).
- **`sequence_type`**: One of:
  - **`'numeric'`**: digits `0-9`
  - **`'alphabetic'`**: uppercase letters `A-Z`
  - **`'alphanumeric'`**: digits and uppercase letters `0-9A-Z`

### Exception hierarchy

All custom exceptions and type errors from the CPF and CNPJ packages are
defined in `br_utils_commons.exceptions` and re-exported by their original
packages. The tree has two parallel roots, both subclassing `ABC` to document
abstract intent without blocking construction:

```text
BrUtilsException (Exception, ABC)
├── CnpjUtilsException (ABC)
│   ├── CnpjCheckDigitsException (ABC)
│   ├── CnpjFormatterException (ABC)
│   ├── CnpjGeneratorException (ABC)
│   └── CnpjValidatorException (ABC)
└── CpfUtilsException (ABC)
    ├── CpfCheckDigitsException (ABC)
    ├── CpfFormatterException (ABC)
    ├── CpfGeneratorException (ABC)
    └── CpfValidatorException (ABC)

BrUtilsTypeError (TypeError, ABC)
├── CnpjUtilsTypeError (ABC)
│   ├── CnpjCheckDigitsTypeError (ABC)
│   ├── CnpjFormatterTypeError (ABC)
│   ├── CnpjGeneratorTypeError (ABC)
│   └── CnpjValidatorTypeError (ABC)
└── CpfUtilsTypeError (ABC)
    ├── CpfCheckDigitsTypeError (ABC)
    ├── CpfFormatterTypeError (ABC)
    ├── CpfGeneratorTypeError (ABC)
    └── CpfValidatorTypeError (ABC)
```

Concrete classes live in `br_utils_commons`, extend their package base, and
are re-exported unchanged from the component packages:

- **CNPJ (`cnpj_dv`)**: `CnpjCheckDigitsInputTypeError` (extends `CnpjCheckDigitsTypeError`); `CnpjCheckDigitsInputLengthException`, `CnpjCheckDigitsInputInvalidException` (extend `CnpjCheckDigitsException`).
- **CNPJ formatter (`cnpj_fmt`)**: `CnpjFormatterInputTypeError`, `CnpjFormatterOptionsTypeError` (extend `CnpjFormatterTypeError`); `CnpjFormatterInputLengthException`, `CnpjFormatterOptionsHiddenRangeInvalidException`, `CnpjFormatterOptionsForbiddenKeyCharacterException` (extend `CnpjFormatterException`).
- **CNPJ generator (`cnpj_gen`)**: `CnpjGeneratorOptionsTypeError` (extends `CnpjGeneratorTypeError`); `CnpjGeneratorOptionPrefixInvalidException`, `CnpjGeneratorOptionTypeInvalidException` (extend `CnpjGeneratorException`).
- **CNPJ validator (`cnpj_val`)**: `CnpjValidatorInputTypeError`, `CnpjValidatorOptionsTypeError` (extend `CnpjValidatorTypeError`); `CnpjValidatorOptionTypeInvalidException` (extends `CnpjValidatorException`).
- **CPF (`cpf_dv`)**: `CpfCheckDigitsInputTypeError` (extends `CpfCheckDigitsTypeError`); `CpfCheckDigitsInputLengthException`, `CpfCheckDigitsInputInvalidException` (extend `CpfCheckDigitsException`).
- **CPF formatter (`cpf_fmt`)**: `CpfFormatterInputTypeError`, `CpfFormatterOptionsTypeError` (extend `CpfFormatterTypeError`); `CpfFormatterInputLengthException`, `CpfFormatterOptionsHiddenRangeInvalidException`, `CpfFormatterOptionsForbiddenKeyCharacterException` (extend `CpfFormatterException`).
- **CPF generator (`cpf_gen`)**: `CpfGeneratorOptionsTypeError` (extends `CpfGeneratorTypeError`); `CpfGeneratorOptionPrefixInvalidException` (extends `CpfGeneratorException`).
- **CPF validator (`cpf_val`)**: `CpfValidatorInputTypeError` (extends `CpfValidatorTypeError`).

Catch by domain or across domains with the shared roots:

```python
from br_utils_commons import BrUtilsTypeError, CnpjUtilsException
from cnpj_fmt import CnpjFormatter
from cnpj_gen import CnpjGenerator

try:
    CnpjFormatter().format(12345)
except BrUtilsTypeError:
    ...  # any CPF or CNPJ type error

try:
    CnpjGenerator().generate({"prefix": "000000000000"})
except CnpjUtilsException:
    ...  # any CNPJ data/business-rule exception
```

Each concrete class keeps its structured attributes (`actual_input`,
`actual_type`, `expected_type`, `option_name`, `evaluated_input`,
`expected_length`, `min_expected_length`, `max_expected_length`,
`min_expected_value`, `max_expected_value`, `forbidden_characters`,
`expected_values`, `reason`) and message format from the component packages.

### Exports summary

| Export | Description |
|--------|-------------|
| `describe_type` | Type description for error messages |
| `generate_random_sequence` | Random sequence generation |
| `SequenceType` | Literal type: `'alphabetic' \| 'alphanumeric' \| 'numeric'` |
| `BrUtilsException` | Shared root for all BR Utils domain exceptions |
| `BrUtilsTypeError` | Shared root for all BR Utils type errors |
| `CnpjUtilsException` | CNPJ domain exception root |
| `CnpjUtilsTypeError` | CNPJ domain type error root |
| `CpfUtilsException` | CPF domain exception root |
| `CpfUtilsTypeError` | CPF domain type error root |
| `CnpjCheckDigitsException` | Base exception for `cnpj-dv` |
| `CnpjCheckDigitsInputInvalidException` | Invalid CNPJ check-digits input |
| `CnpjCheckDigitsInputLengthException` | CNPJ check-digits input length failure |
| `CnpjCheckDigitsInputTypeError` | CNPJ check-digits input type failure |
| `CnpjCheckDigitsTypeError` | Base type error for `cnpj-dv` |
| `CnpjFormatterException` | Base exception for `cnpj-fmt` |
| `CnpjFormatterInputLengthException` | CNPJ formatter input length failure |
| `CnpjFormatterInputTypeError` | CNPJ formatter input type failure |
| `CnpjFormatterOptionsForbiddenKeyCharacterException` | Disallowed CNPJ formatter key character |
| `CnpjFormatterOptionsHiddenRangeInvalidException` | Invalid CNPJ hidden range |
| `CnpjFormatterOptionsTypeError` | CNPJ formatter option type failure |
| `CnpjFormatterTypeError` | Base type error for `cnpj-fmt` |
| `CnpjGeneratorException` | Base exception for `cnpj-gen` |
| `CnpjGeneratorOptionPrefixInvalidException` | Invalid CNPJ generator prefix |
| `CnpjGeneratorOptionTypeInvalidException` | Invalid CNPJ generator type option |
| `CnpjGeneratorOptionsTypeError` | CNPJ generator option type failure |
| `CnpjGeneratorTypeError` | Base type error for `cnpj-gen` |
| `CnpjValidatorException` | Base exception for `cnpj-val` |
| `CnpjValidatorInputTypeError` | CNPJ validator input type failure |
| `CnpjValidatorOptionTypeInvalidException` | Invalid CNPJ validator type option |
| `CnpjValidatorOptionsTypeError` | CNPJ validator option type failure |
| `CnpjValidatorTypeError` | Base type error for `cnpj-val` |
| `CpfCheckDigitsException` | Base exception for `cpf-dv` |
| `CpfCheckDigitsInputInvalidException` | Invalid CPF check-digits input |
| `CpfCheckDigitsInputLengthException` | CPF check-digits input length failure |
| `CpfCheckDigitsInputTypeError` | CPF check-digits input type failure |
| `CpfCheckDigitsTypeError` | Base type error for `cpf-dv` |
| `CpfFormatterException` | Base exception for `cpf-fmt` |
| `CpfFormatterInputLengthException` | CPF formatter input length failure |
| `CpfFormatterInputTypeError` | CPF formatter input type failure |
| `CpfFormatterOptionsForbiddenKeyCharacterException` | Disallowed CPF formatter key character |
| `CpfFormatterOptionsHiddenRangeInvalidException` | Invalid CPF hidden range |
| `CpfFormatterOptionsTypeError` | CPF formatter option type failure |
| `CpfFormatterTypeError` | Base type error for `cpf-fmt` |
| `CpfGeneratorException` | Base exception for `cpf-gen` |
| `CpfGeneratorOptionPrefixInvalidException` | Invalid CPF generator prefix |
| `CpfGeneratorOptionsTypeError` | CPF generator option type failure |
| `CpfGeneratorTypeError` | Base type error for `cpf-gen` |
| `CpfValidatorException` | Base exception for `cpf-val` |
| `CpfValidatorInputTypeError` | CPF validator input type failure |
| `CpfValidatorTypeError` | Base type error for `cpf-val` |

## Contribution & Support

We welcome contributions! Please see our [Contributing Guidelines](https://github.com/LacusSolutions/br-utils-py/blob/main/CONTRIBUTING.md) for details. If you find this project helpful, please consider:

- ⭐ Starring the repository
- 🤝 Contributing to the codebase
- 💡 [Suggesting new features](https://github.com/LacusSolutions/br-utils-py/issues)
- 🐛 [Reporting bugs](https://github.com/LacusSolutions/br-utils-py/issues)

## License

This project is licensed under the MIT License - see the [LICENSE](https://github.com/LacusSolutions/br-utils-py/blob/main/LICENSE) file for details.

## Changelog

See [CHANGELOG](./CHANGELOG.md) for a list of changes and version history.

---

Made with ❤️ by [Lacus Solutions](https://github.com/LacusSolutions)
