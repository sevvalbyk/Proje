class Memory:
    def __init__(self):
        self.cells = [0] * 256
        self.changed = set()

    def read(self, addr):
        return self.cells[addr & 0xFF]

    def write(self, addr, value, track_change=True):
        addr &= 0xFF
        val = value & 0xFF
        self.cells[addr] = val
        if track_change:
            self.changed.add(addr)

    def load_byte_initial(self, addr, value):
        self.cells[addr & 0xFF] = value & 0xFF

def is_valid_hex(text):
    if not text:
        return False
    return all(ch in "0123456789ABCDEFabcdef" for ch in text)


def parse_program_file(filepath, memory):
    errors = []
    try:
        with open(filepath, "r", encoding="utf-8") as f:
            lines = f.readlines()
    except OSError as exc:
        return [f"Line 0: cannot open file '{filepath}' ({exc})"]

    for line_no, raw_line in enumerate(lines, start=1):
        no_comment = raw_line.split(";", 1)[0].strip()
        if not no_comment:
            continue

        if ":" not in no_comment:
            errors.append(f"Line {line_no}: missing ':' in '{no_comment}'")
            continue

        addr_part, val_part = [p.strip() for p in no_comment.split(":", 1)]
        if len(addr_part) != 2 or not is_valid_hex(addr_part):
            errors.append(f"Line {line_no}: invalid address in '{no_comment}'")
            continue

        if len(val_part) not in (2, 4) or not is_valid_hex(val_part):
            errors.append(f"Line {line_no}: invalid hex value '{no_comment}'")
            continue

        addr = int(addr_part, 16)
        if len(val_part) == 2:
            if addr > 0xFF:
                errors.append(f"Line {line_no}: address out of range '{no_comment}'")
                continue
            memory.load_byte_initial(addr, int(val_part, 16))
        else:
            if addr > 0xFE:
                errors.append(f"Line {line_no}: instruction out of range '{no_comment}'")
                continue
            hi_byte = int(val_part[:2], 16)
            lo_byte = int(val_part[2:], 16)
            memory.load_byte_initial(addr, hi_byte)
            memory.load_byte_initial(addr + 1, lo_byte)
            def to_signed_8bit(byte_val):
    byte_val &= 0xFF
    return byte_val - 256 if byte_val >= 0x80 else byte_val


def format_output_f(byte_val, mode_x, decode_float8_fn=None):
    byte_val &= 0xFF
    if mode_x == 0:
        return f"{byte_val:02X}"
    if mode_x == 1:
        return str(to_signed_8bit(byte_val))
    if mode_x == 2:
        return chr(byte_val)
    if mode_x == 3:
        if decode_float8_fn is None:
            return "0"
        return str(decode_float8_fn(byte_val))
    raise ValueError(f"Invalid OUTPUT mode X={mode_x}")


def execute_role_a_opcode(opcode, r, s, xy, regs, memory, output_lines, decode_float8_fn=None):
    if opcode == 0x1:
        regs[r] = memory.read(xy)
        return f"R{r:X}={regs[r]:02X}"

    if opcode == 0x2:
        regs[r] = xy & 0xFF
        return f"R{r:X}={regs[r]:02X}"

    if opcode == 0x3:
        memory.write(xy, regs[r])
        return f"[{xy:02X}]={regs[r]:02X}"

    if opcode == 0xD:
        addr = regs[s]
        regs[r] = memory.read(addr)
        return f"R{r:X}={regs[r]:02X}"

    if opcode == 0xE:
        addr = regs[s]
        memory.write(addr, regs[r])
        return f"[{addr:02X}]={regs[r]:02X}"

    if opcode == 0xF:
        mode_x = xy & 0xF
        line = format_output_f(regs[r], mode_x, decode_float8_fn)
        output_lines.append(line)
        return f"output: {line}"

    return None
            

    return errors


