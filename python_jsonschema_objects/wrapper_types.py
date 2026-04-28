import collections
import logging


from python_jsonschema_objects import util
from python_jsonschema_objects.util import lazy_format as fmt
from python_jsonschema_objects.validators import ValidationError, registry

logger = logging.getLogger(__name__)


class ArrayWrapper(collections.abc.MutableSequence):
    """A wrapper for array-like structures.

    This implements all of the array like behavior that one would want,
    with a dirty-tracking mechanism to avoid constant validation costs.
    """


    def __len__(self):
        return len(self.data)


    def __delitem__(self, index):
        self.data.pop(index)
        self.mark_or_revalidate()


    def __setitem__(self, index, value):
        self.data[index] = value
        self.mark_or_revalidate()

    def __getitem__(self, idx):
        return self.typed_elems[idx]

    def __eq__(self, other):
        if isinstance(other, ArrayWrapper):
            return self.for_json() == other.for_json()
        else:
            return self.for_json() == other

    def __init__(self, ary):
        """Initialize a wrapper for the array

        Args:
            ary: (list-like, or ArrayWrapper)
        """

        """ Marks whether or not the underlying array has been modified """
        self._dirty = True

        """ Holds a typed copy of the array """
        self._typed = None

        if isinstance(ary, (list, tuple, collections.abc.Sequence)):
            self.data = ary
        else:
            raise TypeError("Invalid value given to array validator: {0}".format(ary))

        logger.debug(fmt("Initializing ArrayWrapper {} with {}", self, ary))


    def __repr__(self):
        return "<%s=%s>" % (self.__class__.__name__, str(self.data))







    def validate_items(self):
        """Validates the items in the backing array, including
        performing type validation.

        Sets the _typed property and clears the dirty flag as a side effect

        Returns:
            The typed array
        """
        pass

    @staticmethod
    def create(name, item_constraint=None, **addl_constraints):
        """Create an array validator based on the passed in constraints.

        If item_constraint is a tuple, it is assumed that tuple validation
        is being performed. If it is a class or dictionary, list validation
        will be performed. Classes are assumed to be subclasses of ProtocolBase,
        while dictionaries are expected to be basic types ('string', 'number', ...).

        addl_constraints is expected to be key-value pairs of any of the other
        constraints permitted by JSON Schema v4.
        """
        pass
