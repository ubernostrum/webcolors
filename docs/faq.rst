.. _faq:

Frequently asked questions
==========================

The following notes answer common questions, and may be useful to you when
using ``webcolors``.


General
-------

What versions of Python are supported?
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Version |release| of ``webcolors`` supports and is tested on Python
3.11, 3.12, 3.13, 3.14, and 3.15.


How am I allowed to use this module?
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

The ``webcolors`` module is distributed under a `three-clause BSD license
<http://opensource.org/licenses/BSD-3-Clause>`_. This is an open-source license
which grants you broad freedom to use, redistribute, modify and distribute
modified versions of ``webcolors``. For details, see the file ``LICENSE`` in
the source distribution of ``webcolors``.

.. _three-clause BSD license: http://opensource.org/licenses/BSD-3-Clause


I found a bug or want to make an improvement!
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

The canonical development repository for ``webcolors`` is online at
<https://github.com/ubernostrum/webcolors>. Issues and pull requests can both
be filed there.


How closely does this module follow the standards?
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

As closely as is practical (see below regarding floating-point values), within
:ref:`the supported formats <support>`; the ``webcolors`` module was written
with the relevant standards documents close at hand. See :ref:`the conformance
documentation <conformance>` for details.


Design choices and technical details
------------------------------------


Why not use a more object-oriented design with classes for the colors?
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Representing color values with Python classes would introduce overhead for no
real gain. Real-world use cases tend to involve working directly with the
actual values, so settling on conventions for how to represent them as Python
types, and then offering a function-based interface, accomplishes everything
needed without the additional indirection layer of having to instantiate and
serialize a color-wrapping object.

Keeping a function-based interface also maintains consistency with Python's
built-in :mod:`colorsys` module which has the same style of interface for
converting amongst color spaces.

Note that if an object-oriented interface is desired, `the third-party
colormath module <https://pypi.org/project/colormath/>`_ does have a
class-based interface (and rightly so, as it offers a wider range of color
representation and manipulation options than ``webcolors``).


Why does ``webcolors`` prefer American spellings?
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Beginning in CSS 3, several color names were defined multiple times with
identical values, to support both American and British spelling variants for
``"gray"``/``"grey"``. These colors are: ``"darkgray"``/``"darkgrey"``,
``"darkslategray"``/``"darkslategrey"``, ``"dimgray"``/``"dimgrey"``,
``"gray"``/``"grey"``, ``"lightgray"``/``"lightgrey"``,
``"lightslategray"``/``"lightslategrey"``, ``"slategray"``/``"slategrey"``.

Using any of the conversions from names to other formats
(:func:`~webcolors.name_to_hex`, :func:`~webcolors.name_to_rgb`, or
:func:`~webcolors.name_to_rgb_percent`) will accept either spelling provided
the ``spec`` argument is :data:`~webcolors.CSS3` or :data:`~webcolors.CSS4`.

However, converting from other formats to a name requires choosing which
spelling to return, and should return the same choice each time. So
``webcolors`` chooses the ``gray`` variants, for consistency with HTML 4, CSS 1,
and CSS 2, each of which only allowed ``gray``.


Why aren't HSL values supported?
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

The :mod:`colorsys` module in the standard library contains functions for
converting between RGB, HSL, HSV and YIQ color systems, so you can convert
integer RGB triplets from ``webcolors`` to HSL triplets, or vice-versa, using
:mod:`colorsys`, without ``webcolors`` needing to provide its own conversion
functions.


Why aren't ``rgb_to_rgb_percent()`` and ``rgb_percent_to_rgb()`` precise?
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

This is due to limitations in the representation of floating-point numbers in
programming languages. Python, like many programming languages, uses `IEEE
floating-point <https://en.wikipedia.org/wiki/IEEE_754>`_, which is inherently
imprecise for some values. This imprecision only appears when converting
between integer and percentage ``rgb()`` triplets, as in
:func:`~webcolors.rgb_to_rgb_percent` and
:func:`~webcolors.rgb_percent_to_rgb`.

To work around this, some common values (255, 128, 64, 32, 16 and 0) are
handled as special cases, with hard-coded precise results. For all other
values, conversion to percentage ``rgb()`` triplet uses a standard Python
:class:`float`, rounding the result to two decimal places.

See :ref:`the conformance documentation <conformance>` for details on how this
affects testing.


Are alpha-channel constructs like ``rgba()`` supported?
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

While this decision may be re-evaluated in the future, ``webcolors``
currently does *not* support constructs which carry alpha-channel
information (such as the ``rgba()`` function introduced in CSS 3, or
the ``#RRGGBBAA`` and ``#RGBA`` constructs of the CSS Color Level 4
module).


What's the status of CSS Color Module Level 4 ("CSS 4") support?
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

As of ``webcolors`` |release|, there is support for the 148 named
colors of the Level 4 color module, and :data:`~webcolors.CSS4` is now
the default ``spec`` argument for color name lookups. There is *not*
support for the "system color" names or the ``currentcolor`` keyword,
since they do not have fixed values.

Support for other parts of the Level 4 color module is still in a
planning state; see `issue #18 in the GitHub repository
<https://github.com/ubernostrum/webcolors/issues/18>`_ for details and
updates.
