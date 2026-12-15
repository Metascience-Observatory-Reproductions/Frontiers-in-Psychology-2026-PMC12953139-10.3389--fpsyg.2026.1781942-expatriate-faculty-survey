"""Where each column of survey_data_550.xlsx sits in the seed-888 stream.

Runs the same program as replay.py and, after each step, finds how many 32-bit words of the
Mersenne Twister have been used (by locating the next word in the plain word stream of
RandomState(888)). A double from random_sample or a normal-pair attempt uses 2 words.
"""

import numpy as np

N = 550
WORDS = np.random.RandomState(888).randint(0, 2**32, size=200000, dtype=np.uint64)


def used(rng):
    probe = np.random.RandomState()
    probe.set_state(rng.get_state())
    nxt = probe.randint(0, 2**32, dtype=np.uint64)
    hits = np.where(WORDS == nxt)[0]
    return int(hits[0])


rng = np.random.RandomState(888)
steps = []
start = used(rng)
nationality = np.array([1] * 275 + [2] * 275)
rng.shuffle(nationality)
steps.append(("Nationality (shuffle of 275 x 1, 275 x 2)", start, used(rng)))
start = used(rng)
rng.choice([1, 2], N, p=[0.48, 0.52])
steps.append(("Gender (choice, p = 0.48/0.52)", start, used(rng)))
start = used(rng)
rng.normal(39, 6, N)
steps.append(("Age (normal 39, 6)", start, used(rng)))
start = used(rng)
rng.choice([1, 2, 3], N, p=[0.05, 0.40, 0.55])
steps.append(("Edu (choice)", start, used(rng)))
start = used(rng)
years = rng.choice([1, 2, 3, 4], N, p=[0.15, 0.30, 0.35, 0.20])
steps.append(("Years (choice)", start, used(rng)))
start = used(rng)
rng.normal(2 + 0.3 * years, 1)
steps.append(("Language (normal 2 + 0.3 x Years, 1)", start, used(rng)))
start = used(rng)
rng.choice([1, 2, 3, 4], N, p=[0.40, 0.30, 0.25, 0.05])
steps.append(("Rank (choice)", start, used(rng)))
for name, n_items in [("Cultural adaptation Q8-Q17", 10), ("Perceived incentives Q18-Q25", 8),
                      ("Job satisfaction Q26-Q42", 17)]:
    start = used(rng)
    rng.normal(0, 1, N * (n_items + 1))
    steps.append((f"{name} (latent + {n_items} item noises)", start, used(rng)))

print(f"{'column':52s} 32-bit words used")
for name, a, b in steps:
    print(f"{name:52s} {a:>6d}-{b - 1:<6d} ({b - a} words)")
print(f"\ntotal: {steps[-1][2]} words, used in the order above")
