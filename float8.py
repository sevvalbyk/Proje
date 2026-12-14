class FloatOverflowError(Exception):
    pass


def unpack_float8(byte_val: int) -> tuple[int, int, int]:
    b = byte_val & 0xFF
    sign = (b >> 7) & 0x1
    exp_raw = (b >> 4) & 0x7
    mant = b & 0xF
    real_exp = exp_raw - 4
    return sign, real_exp, mant


def pack_float8(sign: int, real_exp: int, mant: int) -> int:
    if mant == 0 or real_exp < -4:
        return 0x00
    if real_exp > 3:
        raise FloatOverflowError("FLOAT OVERFLOW")

    exp_raw = real_exp + 4
    return ((sign & 0x1) << 7) | ((exp_raw & 0x7) << 4) | (mant & 0xF)


def decode_float8(byte_val: int) -> float:
    b = byte_val & 0xFF
    if b == 0x00:
        return 0.0

    sign, real_exp, mant = unpack_float8(b)
    magnitude = (mant / 16.0) * (2.0 ** real_exp)
    return -magnitude if sign else magnitude


def align_operands(b1: int, b2: int, pad: int = 8) -> tuple[int, int]:
    s1, e1, m1 = unpack_float8(b1)
    s2, e2, m2 = unpack_float8(b2)

    v1 = m1 << pad
    v2 = m2 << pad

    if e1 > e2:
        v2 >>= (e1 - e2)
        exp = e1
    elif e2 > e1:
        v1 >>= (e2 - e1)
        exp = e2
    else:
        exp = e1

    signed1 = -v1 if s1 else v1
    signed2 = -v2 if s2 else v2
    return signed1 + signed2, exp


def normalize_and_pack(total: int, exp: int, pad: int = 8) -> int:
    if total == 0:
        return 0x00

    sign = 1 if total < 0 else 0
    mag = -total if total < 0 else total

    target_msb = pad + 3
    current_msb = mag.bit_length() - 1

    if current_msb > target_msb:
        diff = current_msb - target_msb
        mag >>= diff
        exp += diff
    elif current_msb < target_msb:
        diff = target_msb - current_msb
        mag <<= diff
        exp -= diff

    mant4 = (mag >> pad) & 0xF
    if mant4 == 0:
        return 0x00

    return pack_float8(sign, exp, mant4)


def add_float8(a_byte: int, b_byte: int) -> int:
    a = a_byte & 0xFF
    b = b_byte & 0xFF

    if a == 0x00:
        return b
    if b == 0x00:
        return a

    total, exp = align_operands(a, b, pad=8)
    return normalize_and_pack(total, exp, pad=8)


def encode_float8(value: float) -> int:
    if value == 0.0:
        return 0x00

    sign = 1 if value < 0 else 0
    mag = abs(value)

    exp = 3
    while (mag / (2.0 ** (exp - 4))) >= 16.0:
        exp += 1
        if exp > 3:
            raise FloatOverflowError("FLOAT OVERFLOW")

    while (mag / (2.0 ** (exp - 4))) < 8.0:
        exp -= 1
        if exp < -4:
            return 0x00

    mant = int(mag / (2.0 ** (exp - 4))) & 0xF
    return pack_float8(sign, exp, mant)