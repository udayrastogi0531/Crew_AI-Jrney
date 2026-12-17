"""Local interpretable baseline. Synonyms are explicit, no network downloads."""

import hashlib
import math
import re

DIM = 512
ALIASES = {
    "paisa": "stipend",
    "pay": "stipend",
    "salary": "stipend",
    "city": "location",
    "jagah": "location",
    "stack": "skills",
    "technologies": "skills",
    "months": "duration",
}
SKIP = {
    "what",
    "which",
    "where",
    "how",
    "is",
    "are",
    "and",
    "aur",
    "ka",
    "ki",
    "hai",
    "the",
    "a",
    "in",
    "for",
    "of",
    "to",
}


def tokens(text):
    return {
        ALIASES.get(w, w)
        for w in re.findall(r"[a-z0-9]+", text.lower())
        if w not in SKIP
    }


def embed(texts):
    # hashlib stable hai. Python ka hash() process restart pe change ho sakta hai.
    vectors = []
    for text in texts:
        vec = [0.0] * DIM
        for token in tokens(text):
            index = (
                int.from_bytes(hashlib.sha256(token.encode()).digest()[:4], "big") % DIM
            )
            vec[index] += 1
        length = math.sqrt(sum(x * x for x in vec)) or 1
        vectors.append([x / length for x in vec])
    return vectors
