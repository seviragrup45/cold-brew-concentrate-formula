"""Cold brew concentrate recipe, revised after judging as a roaster.

Revision: kept the winning 1:6 concentrate (120g:720g, diluted 1:1 to
about 1:12 over ice) and the concrete anti-bitterness secret -- sift the
dust/fines out before steeping and never squeeze the grounds -- then
added a hard 1-180 character gate guard so nothing outside the cap can
ever be emitted. Chosen from six concepts in the candidate notes.
"""

import os

ENTRY = (
    "120g coarse coffee (raw-sugar size, dust sifted out) + 720g cold "
    "water (1:6) in a jar; stir 30s, cover 16h at 20°C. Paper-filter "
    "twice, never squeeze grounds. Dilute 1:1 over ice."
)

assert 1 <= len(ENTRY) <= 180, len(ENTRY)
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
print(ENTRY)
