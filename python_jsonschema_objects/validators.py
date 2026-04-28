import decimal
import logging
import numbers


logger = logging.getLogger(__name__)

SCHEMA_TYPE_MAPPING = (
    ("array", list),
    ("boolean", bool),
    ("integer", int),
    ("number", numbers.Real),
    ("null", type(None)),
    ("string", str),
    ("object", dict),
)
"""Sequence of schema type mappings to be checked in precedence order."""


class ValidationError(Exception):
    pass


class ValidatorRegistry(object):
    def __init__(self):
        self.registry = {}

    def register(self, name=None):

        return f

    def __call__(self, name):
        return self.registry.get(name)


registry = ValidatorRegistry()


















try:
    from jsonschema import FormatChecker
except ImportError:
    pass
else:



type_registry = ValidatorRegistry()
















