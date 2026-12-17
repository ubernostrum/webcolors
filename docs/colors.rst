.. _colors:


An overview of colors on the web
================================

Colors on the web are typically specified in `the sRGB color space`_, where
each color is made up of a red component, a green component and a blue
component. This maps to the red, green and blue components of the pixels on a
computer display, and to the three sets of cone cells in an average
trichromatic human eye, whose peak responses are (roughly) to the wavelengths
of light associated with red, green and blue.

On the web, sRGB colors are specified in formats which describe the color as a
24-bit integer, where the first 8 bits provide the red value, the second 8 bits
the green value and the final 8 bits the blue value. This gives a total space
of 256 × 256 × 256 or 16,777,216 unique colors, though due to differences in
display technology not all of these colors may be clearly distinguishable on
any given physical display.

.. _the sRGB color space: http://www.w3.org/Graphics/Color/sRGB


HTML 4
------

HTML 4 defined `two ways to specify sRGB colors`_:

* The character ``#`` followed by three pairs of hexadecimal digits, specifying
  values for red, green and blue components in that order; for example,
  ``#0099cc``.

* A set of predefined color names which correspond to specific hexadecimal
  values; for example, ``blue``. HTML 4 defines sixteen such colors.

.. _two ways to specify sRGB colors: http://www.w3.org/TR/html401/types.html#h-6.5


CSS 1
-----

In `its description of color units`_, CSS 1 added three new ways to specify sRGB
colors:

* The character ``#`` followed by three hexadecimal digits, which is expanded
  into three hexadecimal pairs by repeating each digit; thus ``#09c`` is
  equivalent to ``#0099cc``.

* The string ``rgb``, followed by parentheses, between which are three base-10
  integers in the range 0..255, which are taken to be the values of the red,
  green and blue components in that order; for example, ``rgb(0, 153, 204)``.

* The same as above, except using percentages instead of numeric values; for
  example, ``rgb(0%, 60%, 80%)``.

CSS 1 also suggested a set of sixteen color names. These names were identical to the set
defined in HTML 4, but CSS 1 did not provide definitions of their values and stated that
they were taken from "the Windows VGA palette".

.. _its description of color units: http://www.w3.org/TR/CSS1/#color-units


CSS 2
-----

In its `section on colors`_, CSS 2 allowed the same methods of specifying colors as CSS
1, and defined and provided values for sixteen named colors, identical to the set found
in HTML 4.

CSS 2 also specified `a list of names of system colors`_. These had no fixed color
values, but would take on values from the operating system or other user interface, and
allowed elements to be styled using the same colors as the surrounding user
interface. These names are deprecated as of CSS 3.

The CSS 2.1 revision did not add any new methods of specifying sRGB colors, but did
define `one additional named color`_: ``orange``.

.. _section on colors: http://www.w3.org/TR/CSS2/syndata.html#color-units
.. _a list of names of system colors: http://www.w3.org/TR/CSS2/ui.html#system-colors
.. _one additional named color: https://www.w3.org/TR/CSS21/changes.html#q21.2


CSS Color Module Level 3
------------------------

CSS 3 began splitting the component parts of the specification into "modules". `The CSS
3 color module`_ adds one new way to specify colors:

* A hue-saturation-lightness triplet (HSL), using the construct ``hsl()``.

CSS 3 also adds support for variable opacity of colors, by allowing the specification of
alpha-channel information through the ``rgba()`` and ``hsla()`` constructs. These are
used similarly to the ``rgb()`` and ``hsl()`` constructs, except a fourth value is
supplied indicating the level of opacity from ``0.0`` (completely transparent) to
``1.0`` (completely opaque). Though not technically a color, the keyword ``transparent``
is also made available in lieu of a color value, and corresponds to ``rgba(0,0,0,0)``.

CSS 3 also defines a new set of 147 color names. This set is taken directly from `the
named colors defined for SVG (Scalable Vector Graphics)`_ markup, and is a superset of
the named colors defined in CSS 2.1.

.. _The CSS 3 color module: http://www.w3.org/TR/css3-color/
.. _the named colors defined for SVG (Scalable Vector Graphics): http://www.w3.org/TR/SVG11/types.html#ColorKeywords


CSS Color Module Level 4
------------------------

Continuing the process begun with CSS 3, there is no "CSS 4" specification, only
multiple CSS "modules" which now can be updated and versioned independently of each
other. For colors, `the CSS Color Module Level 4`_ is the key document. Although it has
not yet (as of the |release| version of ``webcolors``) reached the stage of a W3C
Recommendation, significant progress has been made on adoption by browser vendors.

The Level 4 version of the color module makes significant changes to ``rgb()`` syntax:

* A new syntactic variant, termed "`modern color function syntax`_", is introduced, which
  omits the commas between values. For example: ``rgb(0% 0% 100%)``.

* The "modern color function syntax" also allows a fourth value to be provided in
  ``rgb()``, to specify alpha-channel/opacity as in ``rgba()``, but requires a ``/``
  separator to precede it. For example: ``rgb(0% 0% 100% / 25%)``.

* The "modern color function syntax" also allows numeric and percentage values to be
  mixed; previously, they had to be all numeric or all percentage values. For example:
  ``rgb(255 0 100%)``.

* The previous comma-separated syntax and separate ``rgba()`` for specifying
  alpha-channel information are still supported but now referred to as "`legacy color
  function syntax`_".

* For both modern and legacy syntax, numeric color values are no longer required to be
  integers (as in CSS 2 and CSS 3), but now can be any real number value just as
  percentage values already could be (though implementations are not required to support
  arbitrary precision).

`Two new hexadecimal color formats`_ are introduced:

* 8-digit ``#RRGGBBAA``, where the final two digits supply the alpha-channel value.

* 4-digit ``#RGBA``, similar to the existing 3-digit form but with the fourth digit
  supplying the alpha-channel value. For example, ``#1234`` is equivalent to
  ``#11223344``, where ``44`` is the alpha-channel value.

`One new named color with a fixed value`_ is introduced: ``rebeccapurple``.

`A set of named colors without fixed values`_ is introduced, acting as "system color"
names which, as in CSS 2, are meant to take their values from corresponding components of
the surrounding user interface.

`A new color keyword without a fixed value`_ is introduced: ``currentcolor``, which acts
more as a pseudo-variable/shorthand for referring to the value of a CSS ``color``
property.

`A new keyword for a missing color component`_ is introduced: ``none``.

Similar to CSS 3's support for HSL, a number of new functions are introduced to support
CIELAB and Oklab color spaces and HWB-specified colors.

.. _the CSS Color Module Level 4: https://www.w3.org/TR/css-color-4/
.. _legacy color function syntax: https://www.w3.org/TR/css-color-4/#color-syntax-legacy
.. _modern color function syntax: https://www.w3.org/TR/css-color-4/#color-syntax-modern
.. _Two new hexadecimal color formats: https://www.w3.org/TR/css-color-4/#hex-notation
.. _One new named color with a fixed value: https://www.w3.org/TR/css-color-4/#changes-from-3
.. _A set of named colors without fixed values: https://www.w3.org/TR/css-color-4/#css-system-colors
.. _a new color keyword without a fixed value: https://www.w3.org/TR/css-color-4/#currentcolor-color
.. _A new keyword for a missing color component: https://www.w3.org/TR/css-color-4/#missing


HTML5
-----

HTML5 originally existed in two forms: a living document maintained by WHATWG, and a W3C
Recommendation. The W3C Recommendation has now been "retired" in favor of the WHATWG
living standard. This has the advantage of allowing the HTML5 standard to adapt more
quickly than a W3C document would, but has the disadvantage of causing references and
terminology to become out-of-date as the document evolves.

Early versions of HTML5 did not introduce any new methods of specifying colors, but did
simplify the description of colors and introduced some useful terminology:

* A set of three 8-bit numbers representing the red, blue and green components
  of an sRGB color was termed a "simple color".

* A seven-character string which begins with the character ``#``, followed by
  six ASCII hex digits (i.e., ``A-Fa-f0-9``), representing the red, green and
  blue components of an sRGB color, was a "valid simple color".

* A valid simple color expressed with only lowercase ASCII hex digits (i.e.,
  ``a-f0-9``) was a "valid lowercase simple color".

More recent versions of HTML5 have removed much of the section on colors and color
terminology, but these terms are still used in some parts of ``webcolors`` and its
documentation.

HTML5 also initially provided three algorithms related to colors:

1. An algorithm for parsing simple color values, which works on any string that
   is a valid simple color as defined above.

2. An algorithm for serializing simple color values, which will always produce
   a valid lowercase simple color.

3. `A legacy color-parsing algorithm`_, which will yield a simple color from a
   variety of inputs, including inputs which are valid simple colors, inputs
   which are valid for formats from other standards, and certain types of
   "junk" inputs which were common in real-world documents.

However, the simple color parsing and simple color serialization algorithms were later
removed from HTML5; only the legacy color parsing algorithm remains, and most color
parsing and serialization is now delegated to the CSS Color Module.

As of version |release| of ``webcolors``, all three algorithms are still implemented as
HTML5 specified them, but it is possible that future releases will deprecate the simple
color parsing and serialization algorithms.

.. _A legacy color-parsing algorithm: https://html.spec.whatwg.org/multipage/common-microsyntaxes.html#colours


.. _support:

What this module supports
-------------------------

Version |release| of ``webcolors`` supports the following methods of specifying sRGB
colors, and conversions between them:

* Six-digit hexadecimal

* Three-digit hexadecimal

* Integer ``rgb()`` triplet as specified by CSS 3

* Percentage ``rgb()`` triplet as specified by CSS 3

* The defined named colors of HTML 4, CSS 2, CSS 2.1, CSS 3, and CSS Color Level 4

Version |release| of ``webcolors`` **does not support**:

* The CSS 1 named colors, which did not have defined values

* The CSS 2 and Level 4 system colors, which do not have fixed values

* The Level 4 modifications to previous standards' ``rgb()`` and ``rgba()`` functions

* The ``transparent`` keyword, which denotes an effective lack of color

* The ``currentcolor`` keyword, which has no single fixed value

* The ``none`` keyword

* Opacity/alpha-channel information, whether specified in ``rgba()`` or in a Level 4
  ``rgb()``, or 4- or 8-digit hexadecimal value

* Colors specified in color spaces other than sRGB

If you need to convert between sRGB-specified colors and colors specified via other
means, consult the :mod:`colorsys` module in the Python standard library, which can
perform conversions amongst several common color systems.
