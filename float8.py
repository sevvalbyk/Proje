def decode_float8(byte_val: int) -> float:
    byte_val &= 0xFF
    if byte_val == 0:
        return 0.0

    sign = (byte_val >> 7) & 1
    exp_bits = (byte_val >> 4) & 0x7
    mant_bits = byte_val & 0xF

    real_exp = exp_bits - 4
    mantissa = mant_bits / 16.0

    if real_exp >= 0:
        value = mantissa * (1 << real_exp)
    else:
        value = mantissa / (1 << (-real_exp))

    return -value if sign else value


class FloatOverflowError(Exception):
    pass


def encode_float8(value: float) -> int:
    if value == 0.0:
        return 0x00

    sign = 1 if value < 0 else 0
    mag = abs(value)

    exp = 0
    while mag >= 1.0:
        mag /= 2.0
        exp += 1
    while mag < 0.5:
        mag *= 2.0
        exp -= 1

    if exp > 3:
        raise FloatOverflowError("FLOAT OVERFLOW")
    if exp < -4:
        return 0x00

    mant_bits = int(mag * 16)
    if mant_bits > 0x0F:
        mant_bits = 0x0F

    exp_bits = exp + 4
    return ((sign & 1) << 7) | ((exp_bits & 0x7) << 4) | (mant_bits & 0xF)


def add_float8(byte_s: int, byte_t: int) -> int:
    val_s = decode_float8(byte_s)
    val_t = decode_float8(byte_t)
    total = val_s + val_t
    return encode_float8(total)