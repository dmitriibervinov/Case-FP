import re

from pymorphy3 import MorphAnalyzer


morph = MorphAnalyzer()

lemma_cache = {}


def lemmatize_text(
    text: str,
) -> str:

    words = re.findall(
        r"\w+",
        text.lower(),
    )

    lemmas = []

    for word in words:

        if word not in lemma_cache:

            lemma_cache[word] = (
                morph.parse(word)[0]
                .normal_form
            )

        lemmas.append(
            lemma_cache[word]
        )

    return " ".join(
        lemmas
    )