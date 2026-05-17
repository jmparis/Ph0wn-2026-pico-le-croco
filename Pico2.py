import itertools

TARGET = 0xe4653cb78b354928
TEXT = b"deckhand"

# Quelques constantes magiques souvent utilisées
MAGICS = [
    0x9E3779B97F4A7C15,  # golden ratio 64-bit
    0xBF58476D1CE4E5B9,
    0x94D049BB133111EB,
    0x2545F4914F6CDD1D,
    0xD6E8FEB86659FD93,
    0xA0761D6478BD642F,
    0xE7037ED1A0B428DB,
    0x8EBC6AF09C88C6E3,
]

def rol(x, r):
    return ((x << r) | (x >> (64 - r))) & 0xFFFFFFFFFFFFFFFF

def ror(x, r):
    return ((x >> r) | (x << (64 - r))) & 0xFFFFFFFFFFFFFFFF

def brute_force():
    for seed in MAGICS + [0, 1, 0xFFFFFFFFFFFFFFFF]:
        for const in MAGICS:
            for rot in [1, 3, 5, 7, 11, 13, 17, 23, 29]:
                h = seed

                for b in TEXT:
                    # On teste plusieurs combinaisons simples
                    candidates = [
                        (h ^ b) * const,
                        (h + b) * const,
                        (h ^ (b * const)),
                        rol(h ^ b, rot),
                        ror(h + b, rot),
                        rol(h * const, rot) ^ b,
                        ror(h * const, rot) + b,
                    ]

                    # On garde tout modulo 2^64
                    h = candidates[0] & 0xFFFFFFFFFFFFFFFF

                if h == TARGET:
                    print("FOUND!")
                    print(f"seed={seed:016x}, const={const:016x}, rot={rot}")
                    return

    print("No match found.")

if __name__ == "__main__":
    brute_force()