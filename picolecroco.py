import binascii
import struct

# -----------------------------
#  FNV-1a 64
# -----------------------------
def fnv1a_64(data: bytes) -> int:
    h = 0xcbf29ce484222325
    for b in data:
        h ^= b
        h = (h * 0x100000001b3) & 0xFFFFFFFFFFFFFFFF
    return h

# -----------------------------
#  FNV-1 64
# -----------------------------
def fnv1_64(data: bytes) -> int:
    h = 0xcbf29ce484222325
    for b in data:
        h = (h * 0x100000001b3) & 0xFFFFFFFFFFFFFFFF
        h ^= b
    return h

# -----------------------------
#  CRC64 ECMA
# -----------------------------
def crc64_ecma(data: bytes) -> int:
    poly = 0x42F0E1EBA9EA3693
    crc = 0xFFFFFFFFFFFFFFFF
    for b in data:
        crc ^= (b << 56)
        for _ in range(8):
            if crc & (1 << 63):
                crc = ((crc << 1) ^ poly) & 0xFFFFFFFFFFFFFFFF
            else:
                crc = (crc << 1) & 0xFFFFFFFFFFFFFFFF
    return crc

# -----------------------------
#  CRC64 ISO
# -----------------------------
def crc64_iso(data: bytes) -> int:
    poly = 0xD800000000000000
    crc = 0xFFFFFFFFFFFFFFFF
    for b in data:
        crc ^= (b << 56)
        for _ in range(8):
            if crc & (1 << 63):
                crc = ((crc << 1) ^ poly) & 0xFFFFFFFFFFFFFFFF
            else:
                crc = (crc << 1) & 0xFFFFFFFFFFFFFFFF
    return crc

# -----------------------------
#  DJB2 64-bit
# -----------------------------
def djb2_64(data: bytes) -> int:
    h = 5381
    for b in data:
        h = ((h * 33) ^ b) & 0xFFFFFFFFFFFFFFFF
    return h

# -----------------------------
#  SDBM 64-bit
# -----------------------------
def sdbm_64(data: bytes) -> int:
    h = 0
    for b in data:
        h = (b + (h << 6) + (h << 16) - h) & 0xFFFFFFFFFFFFFFFF
    return h

# -----------------------------
#  Jenkins one-at-a-time (64-bit)
# -----------------------------
def jenkins_64(data: bytes) -> int:
    h = 0
    for b in data:
        h = (h + b) & 0xFFFFFFFFFFFFFFFF
        h = (h + (h << 10)) & 0xFFFFFFFFFFFFFFFF
        h ^= (h >> 6)
    h = (h + (h << 3)) & 0xFFFFFFFFFFFFFFFF
    h ^= (h >> 11)
    h = (h + (h << 15)) & 0xFFFFFFFFFFFFFFFF
    return h

# -----------------------------
#  SplitMix64 (seed = sum of bytes)
# -----------------------------
def splitmix64(data: bytes) -> int:
    z = sum(data) & 0xFFFFFFFFFFFFFFFF
    z = (z + 0x9E3779B97F4A7C15) & 0xFFFFFFFFFFFFFFFF
    z = (z ^ (z >> 30)) * 0xBF58476D1CE4E5B9 & 0xFFFFFFFFFFFFFFFF
    z = (z ^ (z >> 27)) * 0x94D049BB133111EB & 0xFFFFFFFFFFFFFFFF
    z ^= (z >> 31)
    return z

# -----------------------------
#  Test all functions
# -----------------------------
def test_all(text: str):
    data = text.encode()
    funcs = {
        "FNV1a_64": fnv1a_64,
        "FNV1_64": fnv1_64,
        "CRC64_ECMA": crc64_ecma,
        "CRC64_ISO": crc64_iso,
        "DJB2_64": djb2_64,
        "SDBM_64": sdbm_64,
        "Jenkins_64": jenkins_64,
        "SplitMix64": splitmix64,
    }

    for name, f in funcs.items():
        h = f(data)
        print(f"{name:12} → {h:016x}")

# Exemple d'utilisation
test_all("deckhand")