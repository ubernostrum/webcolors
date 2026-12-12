"""
Conformance tests which do not require an internet connection or HTML parsing
libraries, and so can be run as part of the normal test suite of webcolors.

For tests which extract the relevant values, during the test run, from the online
standards documents (and so require both an internet connection and an HTML parsing
library), see the file ``definitions.py`` in this directory.

"""

# SPDX-License-Identifier: BSD-3-Clause

import pytest

import webcolors

# The mappings of color names to values below are used for conformance testing; while
# the main webcolors module makes use of alphabetized, normalized mappings to hex
# values, the mappings below are the definitions in precisely the form they take in the
# relevant standards documents (they were produced via automated extraction from the
# HTML of those documents, to avoid the possibility of human copy/paste error).

# HTML 4 colors: http://www.w3.org/TR/html401/types.html#h-6.5
HTML4_COLOR_DEFINITIONS = {
    "Black": "#000000",
    "Silver": "#C0C0C0",
    "Gray": "#808080",
    "White": "#FFFFFF",
    "Maroon": "#800000",
    "Red": "#FF0000",
    "Purple": "#800080",
    "Fuchsia": "#FF00FF",
    "Green": "#008000",
    "Lime": "#00FF00",
    "Olive": "#808000",
    "Yellow": "#FFFF00",
    "Navy": "#000080",
    "Blue": "#0000FF",
    "Teal": "#008080",
    "Aqua": "#00FFFF",
}

# CSS 2 is identical to HTML 4; CSS 2.1 is CSS 2 + "orange",
CSS21_COLOR_DEFINITIONS = {"orange": "#FFA500", **HTML4_COLOR_DEFINITIONS}

# SVG colors (which CSS 3 adopted):
# http://www.w3.org/TR/SVG/types.html#ColorKeywords
SVG_COLOR_DEFINITIONS = {
    "aliceblue": (240, 248, 255),
    "antiquewhite": (250, 235, 215),
    "aqua": (0, 255, 255),
    "aquamarine": (127, 255, 212),
    "azure": (240, 255, 255),
    "beige": (245, 245, 220),
    "bisque": (255, 228, 196),
    "black": (0, 0, 0),
    "blanchedalmond": (255, 235, 205),
    "blue": (0, 0, 255),
    "blueviolet": (138, 43, 226),
    "brown": (165, 42, 42),
    "burlywood": (222, 184, 135),
    "cadetblue": (95, 158, 160),
    "chartreuse": (127, 255, 0),
    "chocolate": (210, 105, 30),
    "coral": (255, 127, 80),
    "cornflowerblue": (100, 149, 237),
    "cornsilk": (255, 248, 220),
    "crimson": (220, 20, 60),
    "cyan": (0, 255, 255),
    "darkblue": (0, 0, 139),
    "darkcyan": (0, 139, 139),
    "darkgoldenrod": (184, 134, 11),
    "darkgray": (169, 169, 169),
    "darkgreen": (0, 100, 0),
    "darkgrey": (169, 169, 169),
    "darkkhaki": (189, 183, 107),
    "darkmagenta": (139, 0, 139),
    "darkolivegreen": (85, 107, 47),
    "darkorange": (255, 140, 0),
    "darkorchid": (153, 50, 204),
    "darkred": (139, 0, 0),
    "darksalmon": (233, 150, 122),
    "darkseagreen": (143, 188, 143),
    "darkslateblue": (72, 61, 139),
    "darkslategray": (47, 79, 79),
    "darkslategrey": (47, 79, 79),
    "darkturquoise": (0, 206, 209),
    "darkviolet": (148, 0, 211),
    "deeppink": (255, 20, 147),
    "deepskyblue": (0, 191, 255),
    "dimgray": (105, 105, 105),
    "dimgrey": (105, 105, 105),
    "dodgerblue": (30, 144, 255),
    "firebrick": (178, 34, 34),
    "floralwhite": (255, 250, 240),
    "forestgreen": (34, 139, 34),
    "fuchsia": (255, 0, 255),
    "gainsboro": (220, 220, 220),
    "ghostwhite": (248, 248, 255),
    "gold": (255, 215, 0),
    "goldenrod": (218, 165, 32),
    "gray": (128, 128, 128),
    "grey": (128, 128, 128),
    "green": (0, 128, 0),
    "greenyellow": (173, 255, 47),
    "honeydew": (240, 255, 240),
    "hotpink": (255, 105, 180),
    "indianred": (205, 92, 92),
    "indigo": (75, 0, 130),
    "ivory": (255, 255, 240),
    "khaki": (240, 230, 140),
    "lavender": (230, 230, 250),
    "lavenderblush": (255, 240, 245),
    "lawngreen": (124, 252, 0),
    "lemonchiffon": (255, 250, 205),
    "lightblue": (173, 216, 230),
    "lightcoral": (240, 128, 128),
    "lightcyan": (224, 255, 255),
    "lightgoldenrodyellow": (250, 250, 210),
    "lightgray": (211, 211, 211),
    "lightgreen": (144, 238, 144),
    "lightgrey": (211, 211, 211),
    "lightpink": (255, 182, 193),
    "lightsalmon": (255, 160, 122),
    "lightseagreen": (32, 178, 170),
    "lightskyblue": (135, 206, 250),
    "lightslategray": (119, 136, 153),
    "lightslategrey": (119, 136, 153),
    "lightsteelblue": (176, 196, 222),
    "lightyellow": (255, 255, 224),
    "lime": (0, 255, 0),
    "limegreen": (50, 205, 50),
    "linen": (250, 240, 230),
    "magenta": (255, 0, 255),
    "maroon": (128, 0, 0),
    "mediumaquamarine": (102, 205, 170),
    "mediumblue": (0, 0, 205),
    "mediumorchid": (186, 85, 211),
    "mediumpurple": (147, 112, 219),
    "mediumseagreen": (60, 179, 113),
    "mediumslateblue": (123, 104, 238),
    "mediumspringgreen": (0, 250, 154),
    "mediumturquoise": (72, 209, 204),
    "mediumvioletred": (199, 21, 133),
    "midnightblue": (25, 25, 112),
    "mintcream": (245, 255, 250),
    "mistyrose": (255, 228, 225),
    "moccasin": (255, 228, 181),
    "navajowhite": (255, 222, 173),
    "navy": (0, 0, 128),
    "oldlace": (253, 245, 230),
    "olive": (128, 128, 0),
    "olivedrab": (107, 142, 35),
    "orange": (255, 165, 0),
    "orangered": (255, 69, 0),
    "orchid": (218, 112, 214),
    "palegoldenrod": (238, 232, 170),
    "palegreen": (152, 251, 152),
    "paleturquoise": (175, 238, 238),
    "palevioletred": (219, 112, 147),
    "papayawhip": (255, 239, 213),
    "peachpuff": (255, 218, 185),
    "peru": (205, 133, 63),
    "pink": (255, 192, 203),
    "plum": (221, 160, 221),
    "powderblue": (176, 224, 230),
    "purple": (128, 0, 128),
    "red": (255, 0, 0),
    "rosybrown": (188, 143, 143),
    "royalblue": (65, 105, 225),
    "saddlebrown": (139, 69, 19),
    "salmon": (250, 128, 114),
    "sandybrown": (244, 164, 96),
    "seagreen": (46, 139, 87),
    "seashell": (255, 245, 238),
    "sienna": (160, 82, 45),
    "silver": (192, 192, 192),
    "skyblue": (135, 206, 235),
    "slateblue": (106, 90, 205),
    "slategray": (112, 128, 144),
    "slategrey": (112, 128, 144),
    "snow": (255, 250, 250),
    "springgreen": (0, 255, 127),
    "steelblue": (70, 130, 180),
    "tan": (210, 180, 140),
    "teal": (0, 128, 128),
    "thistle": (216, 191, 216),
    "tomato": (255, 99, 71),
    "turquoise": (64, 224, 208),
    "violet": (238, 130, 238),
    "wheat": (245, 222, 179),
    "white": (255, 255, 255),
    "whitesmoke": (245, 245, 245),
    "yellow": (255, 255, 0),
    "yellowgreen": (154, 205, 50),
}

# CSS Color Module Level 4 is CSS 3 + "rebeccapurple":
# https://www.w3.org/TR/css-color-4/#changes-from-3
CSS4_COLOR_DEFINITIONS = {"rebeccapurple": (102, 51, 153), **SVG_COLOR_DEFINITIONS}


@pytest.mark.parametrize(
    ["color", "hex_value"],
    HTML4_COLOR_DEFINITIONS.items(),
    ids=HTML4_COLOR_DEFINITIONS.keys(),
)
def test_html4_definition_conformance(color: str, hex_value: str):
    """
    Compare the results of name-to-hex conversion to the canonical hex values
    provided in the HTML 4 specification.

    """
    assert webcolors.normalize_hex(hex_value) == webcolors.name_to_hex(
        color, spec=webcolors.HTML4
    )


@pytest.mark.parametrize(
    ["color", "hex_value"],
    CSS21_COLOR_DEFINITIONS.items(),
    ids=CSS21_COLOR_DEFINITIONS.keys(),
)
def test_css21_definition_conformance(color: str, hex_value: str):
    """
    Compare the results of name-to-hex conversion to the canonical hex values
    provided in the CSS 2.1 specification.

    """
    assert webcolors.normalize_hex(hex_value) == webcolors.name_to_hex(
        color, spec=webcolors.CSS21
    )


@pytest.mark.parametrize(
    ["color", "triplet"],
    SVG_COLOR_DEFINITIONS.items(),
    ids=SVG_COLOR_DEFINITIONS.keys(),
)
def test_svg_definition_conformance(color: str, triplet: webcolors.IntTuple):
    """
    Compare the results of name-to-rgb-triplet conversion to the
    canonical triplet values provided in the SVG specification, which
    is the ultimate source of CSS3's named colors.

    """
    assert triplet == webcolors.name_to_rgb(color, spec=webcolors.CSS3)


@pytest.mark.parametrize(
    ["color", "triplet"],
    CSS4_COLOR_DEFINITIONS.items(),
    ids=CSS4_COLOR_DEFINITIONS.keys(),
)
def test_css4_definition_conformance(color: str, triplet: webcolors.IntTuple):
    """
    Compare the results of name-to-rgb-triplet conversion to the canonical
    triplet values provided in the CSS Color Module Level 4.

    """
    assert triplet == webcolors.name_to_rgb(color, spec=webcolors.CSS4)
