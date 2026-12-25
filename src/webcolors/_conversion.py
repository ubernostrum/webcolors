"""
Functions which convert between various types of color values.

"""

# SPDX-License-Identifier: BSD-3-Clause

import decimal

from ._definitions import CSS4, _get_hex_to_name_map, _get_name_to_hex_map
from ._normalization import (
    normalize_hex,
    normalize_integer_triplet,
    normalize_percent_triplet,
)
from ._types import IntegerRGB, IntTuple, PercentRGB, PercentTuple

# Conversions from color names to other formats.
# --------------------------------------------------------------------------------


def name_to_hex(name: str, spec: str = CSS4) -> str:
    """
    Convert a color name to a normalized hexadecimal color value.

    The color name will be normalized to lower-case before being looked up.

    Examples:

    .. doctest::

        >>> name_to_hex("white")
        '#ffffff'
        >>> name_to_hex("navy")
        '#000080'
        >>> name_to_hex("goldenrod")
        '#daa520'
        >>> name_to_hex("goldenrod", spec=HTML4)
        Traceback (most recent call last):
            ...
        ValueError: "goldenrod" is not defined as a named color in html4.

    :param name: The color name to convert.
    :param spec: The specification from which to draw the list of color names. Default
       is :data:`CSS4`.
    :raises ValueError: when the given name has no definition in the given spec.

    """
    color_map = _get_name_to_hex_map(spec)
    if hex_value := color_map.get(name.lower()):
        return hex_value
    raise ValueError(f'"{name}" is not defined as a named color in {spec}.')


def name_to_rgb(name: str, spec: str = CSS4) -> IntegerRGB:
    """
    Convert a color name to a 3-:class:`tuple` of :class:`int` suitable for use in
    an ``rgb()`` triplet specifying that color.

    The color name will be normalized to lower-case before being looked up.

    Examples:

    .. doctest::

        >>> name_to_rgb("white")
        IntegerRGB(red=255, green=255, blue=255)
        >>> name_to_rgb("navy")
        IntegerRGB(red=0, green=0, blue=128)
        >>> name_to_rgb("goldenrod")
        IntegerRGB(red=218, green=165, blue=32)

    :param name: The color name to convert.
    :param spec: The specification from which to draw the list of color names. Default
       is :data:`CSS4`.
    :raises ValueError: when the given name has no definition in the given spec.

    """
    return hex_to_rgb(name_to_hex(name, spec=spec))


def name_to_rgb_percent(name: str, spec: str = CSS4) -> PercentRGB:
    """
    Convert a color name to a 3-:class:`tuple` of percentages suitable for use in an
    ``rgb()`` triplet specifying that color.

    The color name will be normalized to lower-case before being looked up.

    Examples:

    .. doctest::

        >>> name_to_rgb_percent("white")
        PercentRGB(red='100%', green='100%', blue='100%')
        >>> name_to_rgb_percent("navy")
        PercentRGB(red='0%', green='0%', blue='50%')
        >>> name_to_rgb_percent("goldenrod")
        PercentRGB(red='85.49%', green='64.71%', blue='12.5%')

    :param name: The color name to convert.
    :param spec: The specification from which to draw the list of color names. Default
       is :data:`CSS4`.
    :raises ValueError: when the given name has no definition in the given spec.

    """
    return rgb_to_rgb_percent(name_to_rgb(name, spec=spec))


# Conversions from hexadecimal color values to other formats.
# --------------------------------------------------------------------------------


def hex_to_name(hex_value: str, spec: str = CSS4) -> str:
    """
    Convert a hexadecimal color value to its corresponding normalized color name, if
    any such name exists.

    The hexadecimal value will be normalized before being looked up.

    .. note:: **Spelling variants**

       Some values representing named gray colors can map to either of two names in CSS
       3, because it supports both ``"gray"`` and ``"grey"`` spelling variants for those
       colors. This function will always return the variant spelled ``"gray"`` (such as
       ``"lightgray"`` instead of ``"lightgrey"``). CSS 3 also introduced ``"cyan"`` as
       an alias for ``"aqua"`` and ``"magenta"`` as an alias for ``"fuchsia"``. This
       function will always return ``"aqua"`` and ``"fuchisa"``. See :ref:`the
       documentation on name conventions <color-name-conventions>` for details.

    Examples:

    .. doctest::

        >>> hex_to_name("#ffffff")
        'white'
        >>> hex_to_name("#fff")
        'white'
        >>> hex_to_name("#000080")
        'navy'
        >>> hex_to_name("#daa520")
        'goldenrod'
        >>> hex_to_name("#daa520", spec=HTML4)
        Traceback (most recent call last):
            ...
        ValueError: "#daa520" has no defined color name in html4.

    :param hex_value: The hexadecimal color value to convert.
    :param spec: The specification from which to draw the list of color names. Default
       is :data:`CSS4`.
    :raises ValueError: when the given color has no name in the given spec, or when the
       supplied hex value is invalid.

    """
    color_map = _get_hex_to_name_map(spec)
    if name := color_map.get(normalize_hex(hex_value)):
        return name
    raise ValueError(f'"{hex_value}" has no defined color name in {spec}.')


def hex_to_rgb(hex_value: str) -> IntegerRGB:
    """
    Convert a hexadecimal color value to a 3-:class:`tuple` of :class:`int` suitable
    for use in an ``rgb()`` triplet specifying that color.

    The hexadecimal value will be normalized before being converted.

    Examples:

    .. doctest::

        >>> hex_to_rgb("#fff")
        IntegerRGB(red=255, green=255, blue=255)
        >>> hex_to_rgb("#000080")
        IntegerRGB(red=0, green=0, blue=128)

    :param hex_value: The hexadecimal color value to convert.
    :raises ValueError: when the supplied hex value is invalid.

    """
    int_value = int(normalize_hex(hex_value)[1:], 16)
    return IntegerRGB(int_value >> 16, int_value >> 8 & 0xFF, int_value & 0xFF)


def hex_to_rgb_percent(hex_value: str) -> PercentRGB:
    """
    Convert a hexadecimal color value to a 3-:class:`tuple` of percentages suitable
    for use in an ``rgb()`` triplet representing that color.

    The hexadecimal value will be normalized before being converted.

    Examples:

    .. doctest::

        >>> hex_to_rgb_percent("#ffffff")
        PercentRGB(red='100%', green='100%', blue='100%')
        >>> hex_to_rgb_percent("#000080")
        PercentRGB(red='0%', green='0%', blue='50%')

    :param hex_value: The hexadecimal color value to convert.
    :raises ValueError: when the supplied hex value is invalid.

    """
    return rgb_to_rgb_percent(hex_to_rgb(hex_value))


# Conversions from  integer rgb() triplets to other formats.
# --------------------------------------------------------------------------------


def rgb_to_name(rgb_triplet: IntTuple, spec: str = CSS4) -> str:
    """
    Convert a 3-:class:`tuple` of :class:`int`, suitable for use in an ``rgb()``
    color triplet, to its corresponding normalized color name, if any such name exists.

    To determine the name, the triplet will be converted to a normalized hexadecimal
    value.

    .. note:: **Spelling variants**

       Some values representing named gray colors can map to either of two names in CSS
       3, because it supports both ``"gray"`` and ``"grey"`` spelling variants for those
       colors. This function will always return the variant spelled ``"gray"`` (such as
       ``"lightgray"`` instead of ``"lightgrey"``). CSS 3 also introduced ``"cyan"`` as
       an alias for ``"aqua"`` and ``"magenta"`` as an alias for ``"fuchsia"``. This
       function will always return ``"aqua"`` and ``"fuchisa"``. See :ref:`the
       documentation on name conventions <color-name-conventions>` for details.

    Examples:

    .. doctest::

        >>> rgb_to_name((255, 255, 255))
        'white'
        >>> rgb_to_name((0, 0, 128))
        'navy'

    :param rgb_triplet: The ``rgb()`` triplet.
    :param spec: The specification from which to draw the list of color names. Default
       is :data:`CSS4`.
    :raises ValueError: when the given color has no name in the given spec.

    """
    return hex_to_name(rgb_to_hex(normalize_integer_triplet(rgb_triplet)), spec=spec)


def rgb_to_hex(rgb_triplet: IntTuple) -> str:
    """
    Convert a 3-:class:`tuple` of :class:`int`, suitable for use in an ``rgb()``
    color triplet, to a normalized hexadecimal value for that color.

    Examples:

    .. doctest::

        >>> rgb_to_hex((255, 255, 255))
        '#ffffff'
        >>> rgb_to_hex((0, 0, 128))
        '#000080'

    :param rgb_triplet: The ``rgb()`` triplet.

    """
    red, green, blue = normalize_integer_triplet(rgb_triplet)
    return f"#{red:02x}{green:02x}{blue:02x}"


_SPECIAL_PERCENT_VALUES = {
    0xEF: "93.75%",
    0xDF: "87.5%",
    0xCF: "81.25%",
    0xBF: "75%",
    0xAF: "68.75%",
    0x9F: "62.5%",
    0x8F: "56.25%",
    0x80: "50%",
    0x70: "43.75%",
    0x60: "37.5%",
    0x50: "31.25%",
    0x40: "25%",
    0x30: "18.75%",
    0x20: "12.5%",
    0x10: "6.25%",
}


def _integer_to_percent(value: int) -> str:
    """
    Convert an integer RGB color value to an equivalent percentage.

    """
    if result := _SPECIAL_PERCENT_VALUES.get(value):
        return result

    converted = (
        (decimal.Decimal(value) / 255 * 100)
        .quantize(decimal.Decimal("0.00"))
        .normalize()
    )
    integral = converted.to_integral_value()
    return f"{integral:.0f}%" if converted == integral else f"{converted}%"


def rgb_to_rgb_percent(rgb_triplet: IntTuple) -> PercentRGB:
    """
    Convert a 3-:class:`tuple` of :class:`int`, suitable for use in an ``rgb()``
    color triplet, to a 3-:class:`tuple` of percentages suitable for use in representing
    that color.

    This conversion requires making some choices, because for any given integer RGB
    value there are many real-numbered percentage values that could map back to it. The
    choices made here are as follows:

    * ``webcolors`` guarantees that the traditional "web-safe" hex values ``0x00``,
      ``0x33``, ``0x66``, etc. will convert to exactly ``0%``, ``20%``, ``40%``, etc.

    * Some values which behave counterintuitively in browsers are hard-coded. For
      example, direct arithmetic conversion of integer ``16`` would yield ``6.27%``, but
      a browser treats ``16`` as the canonical integer normalization of ``6.25%``. The
      same is true for other multiples of ``6.25%``, and these values are somewhat
      common in real-world use, so they have hard-coded precise results here.

    * For all other values, a direct arithmetic conversion is performed and rounded to
      at most two decimal places.

    Examples:

    .. doctest::

        >>> rgb_to_rgb_percent((255, 255, 255))
        PercentRGB(red='100%', green='100%', blue='100%')
        >>> rgb_to_rgb_percent((0, 0, 128))
        PercentRGB(red='0%', green='0%', blue='50%')
        >>> rgb_to_rgb_percent((16, 64, 191))
        PercentRGB(red='6.25%', green='25%', blue='75%')
        >>> rgb_to_rgb_percent((218, 165, 32))
        PercentRGB(red='85.49%', green='64.71%', blue='12.5%')

    :param rgb_triplet: The ``rgb()`` triplet.

    """
    return PercentRGB._make(
        map(_integer_to_percent, normalize_integer_triplet(rgb_triplet))
    )


# Conversions from percentage rgb() triplets to other formats.
# --------------------------------------------------------------------------------


def rgb_percent_to_name(rgb_percent_triplet: PercentTuple, spec: str = CSS4) -> str:
    """
    Convert a 3-:class:`tuple` of percentages, suitable for use in an ``rgb()``
    color triplet, to its corresponding normalized color name, if any such name exists.

    To determine the name, the triplet will be converted to a normalized hexadecimal
    value.

    .. note:: **Spelling variants**

       Some values representing named gray colors can map to either of two names in CSS
       3, because it supports both ``"gray"`` and ``"grey"`` spelling variants for those
       colors. This function will always return the variant spelled ``"gray"`` (such as
       ``"lightgray"`` instead of ``"lightgrey"``). CSS 3 also introduced ``"cyan"`` as
       an alias for ``"aqua"`` and ``"magenta"`` as an alias for ``"fuchsia"``. This
       function will always return ``"aqua"`` and ``"fuchisa"``. See :ref:`the
       documentation on name conventions <color-name-conventions>` for details.

    Examples:

    .. doctest::

        >>> rgb_percent_to_name(("100%", "100%", "100%"))
        'white'
        >>> rgb_percent_to_name(("0%", "0%", "50%"))
        'navy'
        >>> rgb_percent_to_name(("85.49%", "64.71%", "12.5%"))
        'goldenrod'

    :param rgb_percent_triplet: The ``rgb()`` triplet.
    :param spec: The specification from which to draw the list of color names. Default
        is :data:`CSS4`.
    :raises ValueError: when the given color has no name in the given spec.

    """
    return rgb_to_name(
        rgb_percent_to_rgb(normalize_percent_triplet(rgb_percent_triplet)),
        spec=spec,
    )


def rgb_percent_to_hex(rgb_percent_triplet: PercentTuple) -> str:
    """
    Convert a 3-:class:`tuple` of percentages, suitable for use in an ``rgb()``
    color triplet, to a normalized hexadecimal color value for that color.

    Examples:

    .. doctest::

        >>> rgb_percent_to_hex(("100%", "100%", "0%"))
        '#ffff00'
        >>> rgb_percent_to_hex(("0%", "0%", "50%"))
        '#000080'
        >>> rgb_percent_to_hex(("85.49%", "64.71%", "12.5%"))
        '#daa520'

    :param rgb_percent_triplet: The ``rgb()`` triplet.

    """
    return rgb_to_hex(
        rgb_percent_to_rgb(normalize_percent_triplet(rgb_percent_triplet))
    )


def _percent_to_integer(percent: str) -> int:
    """
    Internal helper for converting a percentage value to an integer between 0 and
    255 inclusive.

    """
    decimal_value = decimal.Decimal(percent.split("%")[0]) / 100 * 255
    # CSS Values and Units Level 4, section 5.2, states that when rounding to the
    # nearest integer, ties round toward positive infinity.
    return int(
        decimal_value.to_integral_value(
            rounding=(
                decimal.ROUND_HALF_UP
                if not decimal_value.is_signed()
                else decimal.ROUND_HALF_DOWN
            )
        )
    )


def rgb_percent_to_rgb(rgb_percent_triplet: PercentTuple) -> IntegerRGB:
    """
    Convert a 3-:class:`tuple` of percentages, suitable for use in an ``rgb()``
    color triplet, to a 3-:class:`tuple` of :class:`int` suitable for use in
    representing that color.

    Examples:

    .. doctest::

        >>> rgb_percent_to_rgb(("100%", "100%", "100%"))
        IntegerRGB(red=255, green=255, blue=255)
        >>> rgb_percent_to_rgb(("0%", "0%", "50%"))
        IntegerRGB(red=0, green=0, blue=128)
        >>> rgb_percent_to_rgb(("85.49%", "64.71%", "12.5%"))
        IntegerRGB(red=218, green=165, blue=32)

    :param rgb_percent_triplet: The ``rgb()`` triplet.

    """
    return IntegerRGB._make(
        map(
            _percent_to_integer,  # pylint: disable=protected-access
            normalize_percent_triplet(rgb_percent_triplet),
        )
    )
