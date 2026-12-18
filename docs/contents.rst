.. module:: webcolors

.. _contents:


API reference
=============

The contents of the ``webcolors`` module fall into five categories:

1. :ref:`A set of (optional) data types <data-types>` for representing color values.

2. :ref:`Constants for representing web specifications. <spec-constants>`

3. :ref:`Normalization functions <normalization-functions>` which sanitize input in
   various formats prior to conversion or output.

4. :ref:`Conversion functions <conversion-functions>` between each method of specifying colors.

5. :ref:`Implementations of HTML color algorithms. <html5-algorithms>`

See :ref:`the documentation regarding conventions <conventions>` for
information regarding the types and representation of various color formats in
``webcolors``.

All conversion functions which involve color names take an optional
argument to determine the specification from which to draw color
names. See :ref:`the set of specification identifiers
<spec-constants>` for valid values. If you do not supply this
argument, the default will be :data:`CSS4`.

All conversion functions, when faced with identifiably invalid color
values, or with a request to name a color which has no name in the
requested specification, or with an invalid specification identifier,
will raise :exc:`ValueError`.

.. admonition:: **Imports and submodules**

   The public, supported API of ``webcolors`` is exported from its top-level
   module, ``webcolors``. Although the codebase is internally organized into
   several submodules for easier maintenance, the existence, names, and
   organization of these submodules is *not* part of ``webcolors``' supported
   API and cannot be relied upon.

   For example: although :func:`normalize_hex` is actually implemented in a
   submodule named ``webcolors._normalization``, it must always be referred to
   as ``webcolors.normalize_hex``, **never** as
   ``webcolors._normalization.normalize_hex``.


.. _data-types:

Data types
----------

Integer and percentage ``rgb()`` triplets, and HTML5 simple colors, can be
passed to functions in ``webcolors`` as plain 3-:class:`tuple` of the
appropriate data type. But the following :class:`~typing.NamedTuple` instances
are also provided to represent these types more richly, and functions in
``webcolors`` which return triplets or simple colors will return instances of
these:

.. autoclass:: IntegerRGB
.. autoclass:: PercentRGB
.. autoclass:: HTML5SimpleColor

Additionally, to aid in type annotations, the following type aliases are
defined, and used throughout this module:

.. autodata:: IntTuple
.. autodata:: PercentTuple


.. _spec-constants:

Constants
---------

The following constants are available for indicating the specification from
which to draw color name choices, in functions which can work with multiple
specifications.

.. data:: CSS2

   Represents the CSS Level 2 specification.

.. data:: CSS21

   Represents the CSS Level 2 Revision 1 ("CSS 2.1") specification.

.. data:: CSS3

   Represents the CSS Color Module Level 3 specification.

.. data:: CSS4

   Represents the CSS Color Module Level 4 specification.

.. data:: HTML4

   Represents the HTML 4 specification.

For type-checking purposes, the following type is also defined:

.. data:: NamedColorSet

   A :data:`typing.Literal` consisting of the above
   specification-identifying constants. All functions in ``webcolors``
   which accept an argument that selects a set of color names to use
   are annotated as accepting this type.


.. _informative-functions:

Informative functions
---------------------

.. autofunction:: names


.. _normalization-functions:

Normalization functions
-----------------------

.. autofunction:: normalize_hex
.. autofunction:: normalize_integer_triplet
.. autofunction:: normalize_percent_triplet


.. _conversion-functions:
.. _convert-from-name:

Conversions from color names to other formats
---------------------------------------------

.. autofunction:: name_to_hex
.. autofunction:: name_to_rgb
.. autofunction:: name_to_rgb_percent


.. _convert-from-hex:

Conversions from hexadecimal color values to other formats
----------------------------------------------------------

.. autofunction:: hex_to_name
.. autofunction:: hex_to_rgb
.. autofunction:: hex_to_rgb_percent


.. _convert-from-integer:

Conversions from integer ``rgb()`` triplets to other formats
------------------------------------------------------------

.. autofunction:: rgb_to_name
.. autofunction:: rgb_to_hex
.. autofunction:: rgb_to_rgb_percent


.. _convert-from-percent:

Conversions from percentage ``rgb()`` triplets to other formats
---------------------------------------------------------------

.. autofunction:: rgb_percent_to_name
.. autofunction:: rgb_percent_to_hex
.. autofunction:: rgb_percent_to_rgb


.. _html5-algorithms:

HTML5 color algorithms
----------------------

.. warning:: HTML5 is a "living standard", which means it can and sometimes does change
      significantly over time. Older versions of HTML5 included all three of the
      algorithms implemented below, but newer versions have retained only the legacy
      color parsing algorithm and removed the simple color parsing and serialization
      algorithms.

.. autofunction:: html5_parse_simple_color
.. autofunction:: html5_serialize_simple_color
.. autofunction:: html5_parse_legacy_color
