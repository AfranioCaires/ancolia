"""Letters and signs that reuse another drawing."""

from ancolia.design import glyph, mirror
from ancolia.glyphs.cyrillic.shared import register_shared

SAME_SHAPE = dict(zip("ΑΒΕΖΗΙΚΜΝΟΡΤΥΧνο", "ABEZHIKMNOPTYXvo", strict=True)) | {
    greek: cyrillic for greek, cyrillic in zip("ΓΠΦφκγ", "ГПФфкү", strict=True)
}

register_shared(SAME_SHAPE, {})
glyph("Ɛ")(lambda d: mirror(d["З"]))
glyph("uni037E")(lambda d: d["semicolon"])
glyph("uni0387")(lambda d: d["periodcentered"].shift(0, 130))
