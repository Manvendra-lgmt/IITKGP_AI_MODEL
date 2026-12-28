"""Turn a novel into located passages, and a backstory into single claims."""
import re
from dataclasses import dataclass

# How the novels refer to each character in the dataset. Lower case.
ALIASES = {
    "Thalcave": ["thalcave", "patagonian"],
    "Jacques Paganel": ["paganel"],
    "Kai-Koumou": ["kai-koumou"],
    "Tom Ayrton/Ben Joyce": ["ayrton", "ben joyce", "quartermaster"],
    "Noirtier": ["noirtier"],
    "Faria": ["faria", "abbé"],
    # The Borough Treasurer (benchmark/)
    "Windle Bent": ["bent"],
    "Miss Pett": ["miss pett", "housekeeper"],
    "Christopher Pett": ["christopher pett", "nephew"],
    "Avice": ["avice", "miss harborough"],
    # The Mystery of the Barranca (benchmark/)
    "Robert Seyd": ["seyd"],
    "Billy Thornton": ["billy", "thornton"],
    "Sebastien Rocha": ["sebastien"],
    "Francesca García": ["francesca"],
    "Don Luis": ["don luis", "general"],
    "Caliban": ["caliban", "hunchback"],
    "Peters": ["peters", "agent"],
    "Carmelita": ["carmelita"],
}
CHAPTER = re.compile(r"^\s*chapter\s+([ivxlc]+|\d+)\.", re.I | re.M)
SENTENCE = re.compile(r"(?<=[.!?])[”\"’)]*\s+(?=[“\"‘A-Z])")
TITLES = re.compile(r"\b(M|MM|Mr|Mrs|Dr|St|Capt|Col|Gen|Mme|Mlle)\.\s")


@dataclass(frozen=True)
class Passage:
    chapter: int
    position: float  # 0 = start of the novel, 1 = end
    text: str


def aliases(character):
    """Known aliases, or a guess from the name for a new character."""
    return ALIASES.get(character) or [p.strip().lower() for p in character.split("/")]


def split_sentences(text):
    text = TITLES.sub(r"\1 ", re.sub(r"\s+", " ", text)).strip()
    return [s.strip() for s in SENTENCE.split(text) if s.strip()]


def load_passages(path, size=4, stride=2):
    """Overlapping windows of `size` sentences that never cross a chapter."""
    with open(path, encoding="utf-8") as f:
        text = f.read()
    text = re.split(r"\*\*\* ?START OF[^\n]*\n", text)[-1]
    text = re.split(r"\*\*\* ?END OF", text)[0]
    heads = list(CHAPTER.finditer(text)) or [re.match("", text)]
    passages = []
    for n, head in enumerate(heads):
        end = heads[n + 1].start() if n + 1 < len(heads) else len(text)
        body = text[head.end():end]
        if len(body) < 1000 and len(heads) > 1:  # a table-of-contents line, not a chapter
            continue
        number = passages[-1].chapter + 1 if passages else 1
        sentences = split_sentences(body)
        for i in range(0, max(1, len(sentences) - size + stride), stride):
            window = " ".join(sentences[i:i + size])
            if len(window) > 40:
                passages.append(Passage(number, round(head.end() / len(text), 4), window))
    return passages


def split_claims(backstory):
    """One claim per sentence or semicolon clause; fragments join the previous claim."""
    text = backstory.replace("**", "")
    parts = [p.strip() for s in split_sentences(text) for p in s.split(";")]
    claims = []
    for p in parts:
        if claims and len(p.split()) < 5:
            claims[-1] += "; " + p
        elif p:
            claims.append(p)
    return claims
