import re
import unicodedata

_PERSIAN_DIGITS = "۰۱۲۳۴۵۶۷۸۹"
_TRANSLATION = str.maketrans({
    "ي": "ی",
    "ى": "ی",
    "ك": "ک",
    "ـ": None,  # Tatweel
    **dict(zip("0123456789", _PERSIAN_DIGITS)),
    **dict(zip("٠١٢٣٤٥٦٧٨٩", _PERSIAN_DIGITS)),
})


def normalize_persian(text: str) -> str:
    """Normalize a review before tokenization, keeping word-internal half-spaces."""
    text = unicodedata.normalize("NFKC", text).translate(_TRANSLATION)
    text = "".join(
        char for char in text
        if not (
            unicodedata.category(char).startswith("M")
            and unicodedata.name(char, "").startswith("ARABIC ")
        )
    )

    # Keep one ZWNJ between word characters. Drop stray ones at word boundaries.
    text = re.sub("\u200c+", "\u200c", text)
    text = re.sub(r"(?<!\w)\u200c|\u200c(?!\w)", "", text)
    return " ".join(text.split())


def tokenizer(text: str) -> list[str]:
    pass
