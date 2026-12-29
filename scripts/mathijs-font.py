"""Builds the Mathijs font from the site's own Open Sans file.

    pip install fonttools brotli skia-pathops
    python scripts/mathijs-font.py

Writes public/fonts/mathijs.woff2 (website) and mathijs.ttf (computers).

Open Sans ExtraBold with the logo's spacing and its folded M. Writing "Mathijs"
gives the logo, with the M in colour. Every other M takes the text colour; the
stylistic set ss01 colours those too. Palette 0 is for light backgrounds and
palette 1 for dark ones.
"""

from pathlib import Path

import pathops
from fontTools.colorLib.builder import buildCOLR, buildCPAL
from fontTools.feaLib.builder import addOpenTypeFeaturesFromString
from fontTools.fontBuilder import FontBuilder
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont

FONTS = Path(__file__).resolve().parent.parent / 'public' / 'fonts'

# The M on a grid where the capital height is 100, y pointing down
JOIN = 32 * 46 / 60
OUTLINE = [(0, 0), (60, 46), (120, 0), (120, 100), (88, 100), (88, 60), (60, 84), (32, 60), (32, 100), (0, 100)]
LEFT = [
    [(0, 0), (32, JOIN), (0, 52)],
    [(32, JOIN), (32, 60), (0, 52)],
    [(0, 52), (32, 60), (0, 100)],
    [(32, 60), (32, 100), (0, 100)],
    [(32, JOIN), (60, 46), (32, 60)],
    [(60, 46), (60, 84), (32, 60)],
]
FACETS = LEFT + [[(120 - x, y) for x, y in facet] for facet in LEFT]
WARM = ['FFB938', 'FF8A1F', 'FF6A1F', 'E8402F', 'F4453F', 'D6246E']
ON_LIGHT = WARM + ['4A35C4', '6A2BC9', '38229C', '2F1C8C', 'A32BC4', 'C4249F']
ON_DARK = WARM + ['7F6BFF', '8A45EA', '6A55EE', '5741D6', 'B53CDA', 'D633AE']

SIDE = 11  # space left of the M, as for an H
NEXT = 129  # start of the letter after the M
TRACKING = -0.02  # em

FEATURES = """
@LETTER = [A B C D E F G H I J K L M N O P Q R S T U V W X Y Z
           a b c d e f g h i j k l m n o p q r s t u v w x y z];
lookup COLOUR { sub M by M.colour; } COLOUR;
feature calt {
    ignore sub @LETTER M' a t h i j s;
    ignore sub M' a t h i j s @LETTER;
    sub M' lookup COLOUR a t h i j s;
} calt;
feature ss01 { sub M by M.colour; } ss01;
"""


def path(points):
    result = pathops.Path()
    pen = result.getPen()
    pen.moveTo(points[0])
    for point in points[1:]:
        pen.lineTo(point)
    pen.closePath()
    return result


def add_features(font):
    """Append FEATURES to the font's GSUB; feaLib alone would replace the table."""
    old = font['GSUB'].table
    addOpenTypeFeaturesFromString(font, FEATURES, tables=['GSUB'])
    new = font['GSUB'].table
    offset = len(old.LookupList.Lookup)
    for lookup in new.LookupList.Lookup:
        for subtable in lookup.SubTable:
            chains = list(getattr(subtable, 'SubstLookupRecord', None) or [])
            for ruleset in getattr(subtable, 'ChainSubRuleSet', None) or []:
                chains += [r for rule in (ruleset.ChainSubRule if ruleset else []) for r in rule.SubstLookupRecord]
            for ruleset in getattr(subtable, 'ChainSubClassSet', None) or []:
                chains += [r for rule in (ruleset.ChainSubClassRule if ruleset else []) for r in rule.SubstLookupRecord]
            for record in chains:
                record.LookupListIndex += offset
    old.LookupList.Lookup += new.LookupList.Lookup
    old.LookupList.LookupCount = len(old.LookupList.Lookup)

    records = old.FeatureList.FeatureRecord
    added = new.FeatureList.FeatureRecord
    for record in added:
        record.Feature.LookupListIndex = [i + offset for i in record.Feature.LookupListIndex]
    merged = sorted(records + added, key=lambda record: record.FeatureTag)
    place = {id(record): i for i, record in enumerate(merged)}
    for script in old.ScriptList.ScriptRecord:
        systems = [script.Script.DefaultLangSys] + [r.LangSys for r in script.Script.LangSysRecord]
        for system in filter(None, systems):
            used = [records[i] for i in system.FeatureIndex] + added
            system.FeatureIndex = sorted(place[id(record)] for record in used)
            system.FeatureCount = len(system.FeatureIndex)
    old.FeatureList.FeatureRecord = merged
    old.FeatureList.FeatureCount = len(merged)
    font['GSUB'].table = old


def main():
    font = instantiateVariableFont(TTFont(FONTS / 'open-sans-latin-wght-normal.woff2'), {'wght': 800})
    for tag in ('STAT', 'fpgm', 'prep', 'cvt ', 'DSIG'):
        if tag in font:
            del font[tag]
    font['glyf'].removeHinting()

    metrics = font['hmtx'].metrics
    tracking = round(TRACKING * font['head'].unitsPerEm)
    for name, (advance, bearing) in metrics.items():
        if advance:
            metrics[name] = (advance + tracking, bearing)

    scale = font['OS/2'].sCapHeight / 100

    def add(name, shape):
        pen = TTGlyphPen(None)
        for contour in shape.contours:
            points = [(round((SIDE + x) * scale), round((100 - y) * scale))
                      for verb, point in contour.segments for x, y in point]
            points = [p for i, p in enumerate(points) if p != points[i - 1]]
            pen.moveTo(points[0])
            for point in points[1:]:
                pen.lineTo(point)
            pen.closePath()
        glyph = pen.glyph()
        font['glyf'][name] = glyph
        glyph.recalcBounds(font['glyf'])
        metrics[name] = (round((SIDE + NEXT) * scale), glyph.xMin)

    outline = path(OUTLINE)
    add('M', outline)
    add('M.colour', outline)
    layers = []
    for i, facet in enumerate(FACETS):
        # Let neighbours overlap a little, so no background shows between them
        edge = path(facet)
        edge.stroke(0.6, pathops.LineCap.BUTT_CAP, pathops.LineJoin.MITER_JOIN, 2)
        grown = pathops.op(path(facet), edge, pathops.PathOp.UNION)
        add(f'M.facet{i + 1:02}', pathops.op(grown, outline, pathops.PathOp.INTERSECTION))
        layers.append((f'M.facet{i + 1:02}', i))
    font.setGlyphOrder(font['glyf'].glyphOrder)

    def rgba(colours):
        return [tuple(int(c[i:i + 2], 16) / 255 for i in (0, 2, 4)) + (1.0,) for c in colours]

    font['COLR'] = buildCOLR({'M.colour': layers}, version=0)
    font['CPAL'] = buildCPAL([rgba(ON_LIGHT), rgba(ON_DARK)])
    add_features(font)

    copyright_line = font['name'].getDebugName(0)
    font['name'].names = []
    FontBuilder(font=font).setupNameTable({
        'copyright': f'{copyright_line}. Changed for Mathijs: new M, spacing and name.',
        'familyName': 'Mathijs',
        'styleName': 'Regular',
        'uniqueFontIdentifier': 'Mathijs-Regular-1.000',
        'fullName': 'Mathijs',
        'version': 'Version 1.000',
        'psName': 'Mathijs-Regular',
        'licenseDescription': 'This Font Software is licensed under the SIL Open Font License, Version 1.1.',
        'licenseInfoURL': 'https://openfontlicense.org',
    })
    font['OS/2'].usWeightClass = 800
    font['OS/2'].fsSelection = font['OS/2'].fsSelection & ~0b100001 | 0b1000000
    font['head'].macStyle = 0
    font['head'].fontRevision = 1.0

    font.flavor = None
    font.save(FONTS / 'mathijs.ttf')
    font.flavor = 'woff2'
    font.save(FONTS / 'mathijs.woff2')


if __name__ == '__main__':
    main()
