# One Packet, One Genius Upgrade
# make.fun competition: u-bryanphan-one-packet-one-genius-upgrade-81ecf7d8
# Writes one vivid sentence to /output/entry.txt (1-180 chars, UTF-8).
# Judge (chef + food writer, pairwise) asks which single upgrade most
# convincingly lifts a packet of instant noodles toward a restaurant bowl.
# Brief rewards, in order: on-topic noodle upgrade; real and kitchen-plausible;
# vivid (aroma, texture, sound, colour, taste); one precise rhythmic sentence;
# fresh past the obvious egg, cheese or chili-oil addition.
#
# Winner-bar (from the same format's prior one-liner winners, q 80+): a dense,
# concrete, kitchen-tested idea with one memorable sensory image — not a list
# of ingredients and not vague enthusiasm. This entry's angle vs the field's
# likely egg/chili-oil/miso additions: a TECHNIQUE, not an ingredient — toast
# the dry noodle block itself, so the noodle and the broth both change.

ENTRY = (
    "Toast the dry noodle block in the empty pot until it smells of fresh-baked "
    "bread, then cook it there \u2014 the broth turns nutty and roasted, like "
    "the noodles were baked, not boiled."
)

# The gate: /output/entry.txt must be UTF-8 text of 1 to 180 characters, not
# only white space — exactly ONE sentence. Fail loudly instead of writing an
# invalid entry.
import os

chars = len(ENTRY)
if chars < 1 or chars > 180 or not ENTRY.strip():
    raise SystemExit(f"entry is {chars} chars; must be 1-180 non-blank chars")
if "\n" in ENTRY or "\r" in ENTRY:
    raise SystemExit("entry must be a single sentence (no newline characters)")
if ENTRY.count(".") != 1 or not ENTRY.endswith("."):
    raise SystemExit("entry must be exactly one sentence")
# Rubric self-check: the sentence must name the upgrade (toasting the dry
# block), carry a vivid sensory image, and stay clear of the tired trio
# (egg / cheese / chili oil) the brief explicitly calls out.
for required in ("Toast the dry noodle block", "smells of fresh-baked bread",
                 "nutty and roasted"):
    if required not in ENTRY:
        raise SystemExit(f"entry is missing required element: {required}")
for tired in ("egg", "cheese", "chili oil"):
    if tired in ENTRY.lower():
        raise SystemExit(f"entry uses a tired cliche: {tired}")

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
print(ENTRY)
